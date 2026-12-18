"""Essais sur PC de la commande du relais RL1 (aucune carte nécessaire).

Extrait de radiateur-acova.yaml les blocs C++ « PILOTER_RELAIS », « COUPER_RELAIS », « SECURITES » et
« RELAIS_COLLE », les compile tels quels avec g++ derrière de faux composants ESPHome, puis joue des
scénarios. Usage : python -X utf8 test_relais.py [chemin du YAML]
"""
import pathlib
import re
import subprocess
import sys
import tempfile

YAML = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).parent.parent / "radiateur-acova.yaml"
texte = YAML.read_text(encoding="utf8")
subst = dict(re.findall(r'^  (\w+): "?([^"#\n]+?)"?\s*(?:#.*)?$', texte[texte.index("substitutions:"):texte.index("\nesphome:")], re.M))


def bloc(nom, **force):
    corps = re.search(rf"// >>> {nom}\b.*?\n(.*?)// <<< {nom}\b", texte, re.S)[1]
    return re.sub(r"\$\{(\w+)\}", lambda m: {**subst, **force}[m[1]], corps)


CPP = r"""
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
using std::isnan;
#define id(x) (x)
#define ESP_LOGI(...)
#define ESP_LOGW(...)
#define ESP_LOGE(...)
static uint32_t T = 0;
static uint32_t millis() { return T; }
struct Mesure { float state = NAN; };
struct Binaire { bool state = false, vu = false; void publish_state(bool b) { state = b; vu = true; } bool has_state() { return vu; } };
struct Sortie { bool on = false; void turn_on() { on = true; } void turn_off() { on = false; } };
struct Script { void (*f)(); int n = 0; void execute() { n++; if (f) f(); } };
struct Clim { float target_temperature = 19; };
static bool demande_chauffe, relais_ferme, defaut_actif, surchauffe, alerte_colle, colle_vu_corps;
static uint32_t relais_depuis, derniere_sonde;
static int cause_defaut, etat_code, nb_releves;
static float corps_min = NAN;
static Mesure temp_sonde, temp_amb, temp_corps, v_ctn_corps;
static Binaire chauffe, defaut;
static Sortie sortie_relais;
static Clim regulation;
static void f_piloter(); static void f_couper(); static void f_securites(); static void f_colle();
static Script piloter_relais{f_piloter}, appliquer{f_piloter}, alerter_relais_colle{nullptr};
static void f_piloter() { @PILOTER@ }
static void f_couper() { @COUPER@ }
static void f_securites() { @SECURITES@ }
static void f_colle() { @COLLE@ }

static int erreurs = 0, controles = 0;
static void verifie(bool ok, const char *quoi) { controles++; if (!ok) erreurs++; printf("  %s  %s\n", ok ? "OK   " : "ECHEC", quoi); }
static bool gel = false;          // la sonde ne publie plus
static void remise(uint32_t t0 = 0) {
  T = t0; demande_chauffe = relais_ferme = defaut_actif = surchauffe = alerte_colle = colle_vu_corps = false;
  relais_depuis = t0; derniere_sonde = t0; cause_defaut = etat_code = nb_releves = 0; corps_min = NAN;
  temp_sonde.state = temp_amb.state = 18; temp_corps.state = NAN; v_ctn_corps.state = 3.3f;
  chauffe = defaut = Binaire(); sortie_relais.on = false; regulation.target_temperature = 19; gel = false;
}
static void corps(float t) { temp_corps.state = t; v_ctn_corps.state = 1.5f; }
static void ambiance(float t) { temp_sonde.state = temp_amb.state = t; }
static bool incoherent = false;
static void seconde() {           // une seconde de programme
  T += 1000;
  if (!gel && T % 10000 < 1000) derniere_sonde = T;
  f_securites();
  if (T % 10000 < 1000) f_colle();
  if (sortie_relais.on != relais_ferme || (defaut_actif && sortie_relais.on)) incoherent = true;
}
static void attend(int s) { while (s-- > 0) seconde(); }
static int jusqua(bool etat, int max) { int s = 0; while (sortie_relais.on != etat && s < max) { seconde(); s++; } return s; }
static void chauffe_depuis(int s) { remise(); demande_chauffe = true; jusqua(true, 1000); attend(s); }

int main() {
  const bool IMMEDIAT = @IMMEDIAT@;
  char m[160];
  puts("Démarrage et durées minimales");
  remise(); demande_chauffe = true; int s = jusqua(true, 1000);
  snprintf(m, 160, "démarrage avec demande : relais ouvert %d s, puis fermé", s); verifie(s >= 299 && s <= 301, m);
  demande_chauffe = false; s = jusqua(false, 1000);
  snprintf(m, 160, "fin de demande aussitôt : relais maintenu %d s", s); verifie(s >= 299 && s <= 301, m);
  remise(); attend(86400); verifie(!sortie_relais.on && !defaut_actif, "24 h sans demande : relais jamais fermé");
  {
    remise(); srand(1); uint32_t dernier = 0, court = 0xffffffff; int n = 0; bool avant = false;
    for (int i = 0; i < 30 * 86400; i++) {
      if (rand() % 40 == 0) demande_chauffe = !demande_chauffe;
      seconde();
      if (sortie_relais.on != avant) { court = std::min(court, T - dernier); dernier = T; avant = sortie_relais.on; n++; }
    }
    snprintf(m, 160, "30 jours de demande aléatoire : %d commutations, intervalle mini %u s", n, (unsigned) (court / 1000));
    verifie(court >= 300000 && n > 100, m);
  }
  remise(0xffffffffu - 400000u); demande_chauffe = true; s = jusqua(true, 1000);
  demande_chauffe = false; int s2 = jusqua(false, 1000);
  snprintf(m, 160, "passage de millis() par zéro (49,7 jours) : %d s puis %d s", s, s2); verifie(s >= 299 && s <= 301 && s2 >= 299 && s2 <= 301, m);

  puts("Coupures de sécurité (30 s après la fermeture, donc avant les 5 min)");
  struct { const char *nom; float v; } cas[] = {{"sonde absente (NaN)", NAN}, {"sonde brute à -10 °C", -10}, {"sonde brute à -15 °C", -15}, {"sonde brute à 60 °C", 60}};
  for (auto &c : cas) {
    chauffe_depuis(30); ambiance(c.v); s = jusqua(false, 1000);
    ambiance(18); int r = jusqua(true, 1000);
    snprintf(m, 160, "%s : ouvert en %d s, reprise %d s après", c.nom, s, r); verifie(s <= 1 && r >= 299 && r <= 301, m);
  }
  chauffe_depuis(30); gel = true; s = jusqua(false, 1000);
  snprintf(m, 160, "sonde figée (plus de mesure) : ouvert en %d s", s); verifie(s <= 61, m);
  chauffe_depuis(30); corps(84.9f); attend(5); bool avant85 = sortie_relais.on; corps(85); s = jusqua(false, 1000);
  snprintf(m, 160, "corps à 84,9 °C : chauffe ; à 85 °C : ouvert en %d s", s); verifie(avant85 && s <= 1, m);
  corps(81); attend(1000); bool tenu = !sortie_relais.on; corps(NAN); v_ctn_corps.state = 3.3f; attend(1000); tenu = tenu && !sortie_relais.on;
  corps(79); s = jusqua(true, 1000); verifie(tenu && s <= 1, "surchauffe : maintenue à 81 °C et CTN perdue, levée à 79 °C");
  chauffe_depuis(30); temp_corps.state = NAN; v_ctn_corps.state = 0.01f; s = jusqua(false, 1000); verifie(s <= 1 && cause_defaut == 3, "CTN du corps en court-circuit : ouvert");
  chauffe_depuis(30); f_couper(); bool coupe = !sortie_relais.on; s = jusqua(true, 1000);
  snprintf(m, 160, "mise à jour ou redémarrage : coupé tout de suite, reprise %d s après", s); verifie(coupe && s >= 299, m);

  puts(IMMEDIAT ? "Mode Arrêt ou délestage (arret_immediat: true)" : "Mode Arrêt ou délestage (arret_immediat: false)");
  chauffe_depuis(30); etat_code = 2; s = jusqua(false, 1000);
  snprintf(m, 160, "30 s après la fermeture : ouvert en %d s", s); verifie(IMMEDIAT ? s <= 1 : (s >= 269 && s <= 271), m);
  attend(3600); verifie(!sortie_relais.on, "demande encore vraie en mode Arrêt : le relais ne se referme pas");
  chauffe_depuis(400); etat_code = 2; s = jusqua(false, 1000); verifie(s <= 1, "après 5 min de chauffe : ouvert tout de suite");

  puts("Relais collé");
  auto delai = [&](float corps0, float pente_corps_min, float amb0, float pente_amb_h, int duree_s) {   // relais ouvert, températures imposées
    for (int i = 0; i < duree_s; i++) {
      if (!isnan(corps0)) corps(corps0 + pente_corps_min * i / 60.0f);
      ambiance(amb0 + pente_amb_h * i / 3600.0f);
      seconde();
      if (alerte_colle) return i / 60;
    }
    return -1;
  };
  chauffe_depuis(1800); demande_chauffe = false; s = delai(50, 0.5f, 19.3f, 1, 7200);
  snprintf(m, 160, "corps qui monte de 0,5 °C/min : alerte %d min après l'ouverture", s); verifie(s >= 15 && s <= 25 && colle_vu_corps, m);
  chauffe_depuis(1800); demande_chauffe = false; s = delai(70, -0.3f, 19.3f, 0.3f, 7200); verifie(s == -1, "corps qui refroidit normalement : pas d'alerte");
  chauffe_depuis(1800); demande_chauffe = false; s = delai(18, 0.02f, 18, 1.2f, 6 * 3600); verifie(s == -1, "soleil, corps à la température de la pièce : pas d'alerte");
  chauffe_depuis(1800); demande_chauffe = false; s = delai(NAN, 0, 19.3f, 2.5f, 7200);
  snprintf(m, 160, "sans CTN du corps, pièce à +2,5 °C/h : alerte à %d min", s); verifie(s >= 15 && !colle_vu_corps, m);
  chauffe_depuis(1800); demande_chauffe = false; s = delai(NAN, 0, 19.3f, 0.8f, 8 * 3600); verifie(s == -1, "sans CTN du corps, réchauffement lent (0,8 °C/h) : pas d'alerte");
  chauffe_depuis(0); s = delai(40, 0.5f, 18, 1, 3600); verifie(s == -1 && sortie_relais.on, "relais fermé et corps qui monte : pas d'alerte");

  verifie(!incoherent, "à chaque seconde : GPIO23 = état mémorisé, et toujours 0 en défaut");
  printf("%d contrôles, %d échec(s)\n", controles, erreurs);
  return erreurs != 0;
}
"""

code = 0
with tempfile.TemporaryDirectory() as d:
    for immediat in ("false", "true"):
        src = CPP.replace("@PILOTER@", bloc("PILOTER_RELAIS", arret_immediat=immediat)).replace("@COUPER@", bloc("COUPER_RELAIS"))
        src = src.replace("@SECURITES@", bloc("SECURITES")).replace("@COLLE@", bloc("RELAIS_COLLE")).replace("@IMMEDIAT@", immediat)
        cpp, exe = pathlib.Path(d, "t.cpp"), pathlib.Path(d, f"t_{immediat}.exe")
        cpp.write_text(src, encoding="utf8")
        subprocess.run(["g++", "-std=gnu++20", "-O1", "-Wall", str(cpp), "-o", str(exe)], check=True)
        r = subprocess.run([str(exe)], capture_output=True)
        print(r.stdout.decode("utf8"))
        code |= r.returncode
sys.exit(code)
