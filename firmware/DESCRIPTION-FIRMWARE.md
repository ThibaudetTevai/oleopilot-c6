# Firmware natif ESP32-C6 du radiateur Acova TAQ-100-078-1 : fonctionnement, écran et connectivité

Ce document décrit le **firmware natif ESP-IDF** du dossier `firmware\`. Il couvre son architecture, l'interface (écran et page web) et la connectivité (USB, Wi-Fi, HTTP).

Ce firmware a été écrit, compilé et flashé le **13/12/2026** sur la carte de développement **Waveshare ESP32-C6-LCD-1.47**. Le document décrit l'état au **15/12/2026**.

> ⚠️ **Ne pas flasher ce firmware sur la carte du radiateur indice N.**
> - Il suit le brochage de l'**indice K** : triac `Q1` sur `GPIO20`, relais de **sécurité** `RL1` sur `GPIO23`.
> - Depuis l'indice N (15/12), il n'y a plus de triac : `RL1` alimente directement la résistance.
> - Or ce firmware ferme `RL1` dès que la sonde est valide. Sur l'indice N, la résistance chaufferait donc **en continu, sans régulation**.
>
> Voir le § 2.

Sommaire :
1. En bref
2. Situation au 15/12 : spec indice N et piste ESPHome
3. Architecture
4. Mesure de température
5. Régulation, sécurités et voyants
6. Interface de l'écran
7. Connectivité : USB, Wi-Fi, page web, API
8. Compilation, flash et sauvegardes
9. Conformité à la spécification
10. Limites connues et pistes
11. Essais réalisés

---

## 1. En bref

| | |
|---|---|
| **Carte cible** | Waveshare **ESP32-C6-LCD-1.47** : puce `ESP32-C6FH4`, 4 Mo de flash intégrée, écran IPS 1,47" ST7789 de 172 × 320, USB-C natif. Carte de développement, utilisée seule (pas encore de PCB) |
| **Brochage des entrées-sorties** | Spec **indice K** du 13/12 : sonde `GPIO0`, CTN du corps `GPIO1`, voyants `GPIO16`/`GPIO17`, triac `GPIO20`, relais `GPIO23` ([board_pins.h](main/board_pins.h)) |
| **Logiciel** | C natif, **ESP-IDF v5.4.1** et FreeRTOS (ni ESPHome, ni Arduino) |
| **Taille** | 971 840 octets ; il reste 54 % de libre dans la partition applicative de 2 Mo |
| **Fonctions** | température (DS18B20 ou CTN, détectée automatiquement), consigne de 7 à 28 °C, régulation tout-ou-rien, sécurités, écran en portrait, console USB, Wi-Fi avec page web et API JSON, mémorisation en NVS |
| **Pas encore fait** | potentiomètres MODE / TEMP, fil pilote, mise à jour par Wi-Fi (OTA), nom réseau `.local`, Home Assistant |
| **Essais du 13/12** | compilation sans avertissement, flash, console USB, Wi-Fi 6 à −49 dBm, page web et API, mémorisation après reflash |

---

## 2. Situation au 15/12 : spec indice N et piste ESPHome

Deux changements ont été faits le 15/12 dans une autre session.

1. **[SPEC-MATERIELLE-ESP32-C6.md](../esphome/SPEC-MATERIELLE-ESP32-C6.md) passe à l'indice N.**
   - Module `ESP32-C6-WROOM-1U-N8` (8 Mo) et écran ST7789 séparé (`J5`/`J6`).
   - **Relais de puissance de 16 A, sans triac**, avec une durée minimale de 5 min en marche comme à l'arrêt.
   - Détection d'un relais collé et connecteur de programmation `J2` (UART0).
2. **Firmware ESPHome de l'indice N** :
   - [radiateur-acova.yaml](../esphome/radiateur-acova.yaml) ;
   - sa variante d'essai sur la même carte Waveshare, [essais/carte-dev.yaml](../esphome/essais/carte-dev.yaml) (températures simulées, durées raccourcies) ;
   - un banc d'essai sur PC, [essais/test_relais.py](../esphome/essais/test_relais.py).

Ce firmware natif reste une **démonstration sur la carte de développement** : écran, console, Wi-Fi et page web. La carte de développement sert aux deux firmwares, et flasher l'un efface l'autre.

Le 15/12 à 20 h 52, la session ESPHome a sauvegardé la carte (§ 8.4) : la sauvegarde contient ce firmware natif. À 21 h, la carte ne répondait plus à `192.168.1.169`. Elle tourne donc probablement sous l'essai ESPHome.

**Brochage : ce firmware comparé à l'indice N**

| Fonction | Firmware natif (indice K, carte de développement) | Spec indice N (PCB, `WROOM-1U-N8`) |
|---|---|---|
| Écran : horloge SCLK / données MOSI | `GPIO7` / `GPIO6` | `GPIO6` / `GPIO7` (inversés) |
| Écran : sélection CS | `GPIO14` | `GPIO10` |
| Écran : DC / RST / rétroéclairage | `GPIO15` / `GPIO21` / `GPIO22` | identiques |
| Voyant vert / rouge | `GPIO16` / `GPIO17` | `GPIO11` / `GPIO20` |
| Triac `Q1` | `GPIO20` | **supprimé** (`GPIO20` devient le voyant rouge) |
| Relais `RL1` (`GPIO23`) | relais de **sécurité** : fermé tant qu'il n'y a pas de défaut | relais de **puissance** : c'est lui qui régule (au moins 5 min en marche comme à l'arrêt) |
| UART0 (`GPIO16`/`GPIO17`) | désactivé (broches prises par les voyants) | connecteur de programmation `J2` |
| Sonde, CTN du corps, MODE, TEMP, fil pilote | `GPIO0`, `GPIO1`, `GPIO2`, `GPIO3`, `GPIO18`/`GPIO19` | identiques |
| Flash | 4 Mo | 8 Mo |

La puce de la carte de développement n'a ni `GPIO10` ni `GPIO11`. C'est pourquoi `carte-dev.yaml` remet l'écran et le voyant vert sur les broches du Waveshare.

---

## 3. Architecture

```text
 Sonde J3 (GPIO0) ──┐                                      ┌──► Relais RL1 (GPIO23)
 CTN J4   (GPIO1) ──┴──► temp_sensor ──┐   ┌─ heater_ctrl ─┼──► Triac Q1 (GPIO20)
                                       │   │               └──► Voyants LD1 (GPIO16, GPIO17)
                                       ▼   ▼
 PC (USB-C)  ◄──► usb_console ◄─►  ┌──────────────────┐
 Navigateur  ◄──► web_server  ◄─►  │    app_state     │ ──► display_ui ──► écran ST7789 172×320
 Box Wi-Fi   ◄──► wifi_mgr    ◄─►  │ état + mutex/NVS │
                                   └──────────────────┘
```

Les modules ne s'appellent pas entre eux : chacun lit ou écrit l'état partagé `app_state`, protégé par un mutex. Deux exceptions : la console appelle `wifi_mgr` pour connecter ou oublier le réseau, et la tâche de mesure lui demande le RSSI.

| Fichier | Rôle |
|---|---|
| [main.c](main/main.c) | démarrage, puis deux tâches : mesures, et régulation avec l'écran |
| [board_pins.h](main/board_pins.h) | brochage et limites : consigne de 7 à 28 °C par pas de 0,5 ; plage brute de la sonde de −10 à +60 °C ; corps limité à 85 °C |
| [app_state.c](main/app_state.c) | état partagé (mutex), consigne et identifiants Wi-Fi en NVS |
| [temp_sensor.c](main/temp_sensor.c) | DS18B20 (1-Wire logiciel avec CRC), repli sur CTN, test de broche en l'air, CTN du corps |
| [heater_ctrl.c](main/heater_ctrl.c) | sécurités, séquence relais / triac, hystérésis, voyants |
| [display_ui.c](main/display_ui.c) | pilote ST7789, police 5 × 7, rendu de l'écran dans une image complète en mémoire |
| [wifi_mgr.c](main/wifi_mgr.c) | Wi-Fi en mode station, reconnexion, adresse IP et RSSI |
| [usb_console.c](main/usb_console.c) | console de commandes sur l'USB-C (USB Serial/JTAG) |
| [web_server.c](main/web_server.c) | page web embarquée et API JSON |

**Tâches**

| Tâche | Rythme | Priorité | Pile | Rôle |
|---|---|---|---|---|
| `ctrl_ui_task` | 250 ms | 6 | 4 Ko | sécurités, régulation, voyants ; écran toutes les 500 ms. **Surveillée par le watchdog (10 s)** |
| `sensor_task` | ≈ 1,5 s (≈ 2,3 s avec un DS18B20) | 5 | 4 Ko | lecture des sondes, RSSI |
| `usb_cli` | à chaque caractère reçu | 4 | 4 Ko | console USB |
| `httpd` (ESP-IDF) | à chaque requête | 5 | 6 Ko | serveur web |
| Wi-Fi et lwIP (ESP-IDF) | à chaque événement | — | — | connexion, DHCP, nouvel essai au bout de 5 s |

**Ordre de démarrage**
1. NVS, effacée puis recréée si elle est pleine ou d'une autre version.
2. `app_state_init` : relit la consigne (20,0 °C par défaut) et le SSID.
3. `heater_ctrl_init` : **sorties de puissance à 0 avant tout le reste** (`RL1` ouvert, `Q1` bloqué, voyants éteints).
4. `temp_sensor_init` : ADC1 (atténuation de 12 dB, étalonnage d'usine).
5. `display_ui_init` : écran, rétroéclairage, premier affichage.
6. `wifi_mgr_init`, `web_server_start`, `usb_console_start`.
7. Lancement de `sensor_task` et de `ctrl_ui_task`.

**Mémoire NVS** (gardée après une coupure de courant ou un reflash)

| Espace | Clé | Contenu | Écrit par |
|---|---|---|---|
| `radiateur` | `target_x10` | consigne × 10 (205 = 20,5 °C) | chaque changement de consigne (page web, console) |
| `wifi_cfg` | `ssid`, `pass` | identifiants Wi-Fi, **en clair** | `wifi`, `connect` ; effacés par `forget` |

---

## 4. Mesure de température

| | Sonde d'ambiance `J3` (`GPIO0`) | CTN du corps `J4` (`GPIO1`, en option) |
|---|---|---|
| Capteur | **DS18B20** en priorité, sinon **CTN 10 kΩ B3435** (12,17 kΩ à 20 °C) | CTN 10 kΩ B3950 |
| Lecture | DS18B20 : 1-Wire logiciel, conversion sur 12 bits (760 ms), CRC-8 ; CTN : résistance de rappel `R8` de 4,7 kΩ | résistance de rappel `R9` de 2,2 kΩ |
| Convertisseur | ADC1, atténuation de 12 dB, moyenne de 16 lectures, étalonnage d'usine | identique |
| Valeur acceptée | CRC correct, différente de 85,0 °C (valeur du DS18B20 à la mise sous tension), **plage brute de −10 à +60 °C** ; CTN : tension entre 0,15 et 3,12 V | tension entre 0,15 et 3,12 V |
| Considérée absente si | pas de réponse 1-Wire **et** CTN hors plage ou broche en l'air | broche en l'air ou tension hors plage. Sans CTN sur le PCB, l'entrée est à 3,3 V : la CTN est « absente », sans défaut |
| Effet | sonde invalide : **défaut**, chauffe coupée | corps à 85 °C ou plus : **défaut**, chauffe coupée |

- **Calcul de la CTN** (équation Bêta) : `R = Rrappel × V / (3,3 − V)`, puis `1/T = 1/298,15 + ln(R / 10 kΩ) / B`. Aucun décalage d'étalonnage n'est appliqué.
- **Test de broche en l'air** (ajouté le 13/12) :
  - la tension est mesurée avec le rappel interne vers la masse, puis vers le 3,3 V ;
  - si elle saute de plus de 0,8 V, rien n'est branché et la mesure est ignorée ;
  - sur le PCB, `R8` et `R9` tiennent la ligne : l'écart reste inférieur à 0,4 V.
  
  Ce test a supprimé les 45,7 °C fantômes affichés le 13/12 par la carte seule.

---

## 5. Régulation, sécurités et voyants

Il y a **défaut** si la sonde d'ambiance est invalide **ou** si le corps atteint 85 °C. La régulation ne dépend pas du Wi-Fi : elle continue sans réseau, avec la consigne mémorisée.

| Situation | Ce que fait le firmware (logique de l'indice K) |
|---|---|
| Défaut | coupe le triac `Q1`, attend 25 ms, puis **ouvre le relais `RL1`** |
| Pas de défaut | garde `Q1` bloqué, ferme `RL1` et attend 25 ms. Ensuite, seul le triac commute |
| Régulation | tout-ou-rien du triac : marche si T ≤ consigne − 0,2 °C, arrêt si T ≥ consigne + 0,2 °C, **au moins 5 s entre deux commutations** (optotriac au passage par zéro) |
| Plantage | le watchdog des tâches redémarre la carte au bout de 10 s. Pendant le redémarrage, la résistance `R14` ouvre le relais et `GPIO20` passe en haute impédance (triac bloqué) |

**Voyants `LD1`** (`GPIO16` vert, `GPIO17` rouge)

| Voyant | Allure | Signification |
|---|---|---|
| Vert | fixe | Wi-Fi connecté |
| Vert | 1 s allumé, 1 s éteint | connexion en cours, ou Wi-Fi perdu |
| Vert | éteint | Wi-Fi non configuré |
| Rouge | fixe | chauffe (triac passant) |
| Rouge | clignotement rapide (2 Hz) | défaut, chauffe coupée |
| Rouge | éteint | veille |

Sur la carte de développement, aucune LED n'est reliée à `GPIO16`/`GPIO17` : les voyants ne se voient qu'avec une LED et une résistance branchées sur ces broches. La LED RGB du module, sur `GPIO8`, n'est pas utilisée.

---

## 6. Interface de l'écran (172 × 320, portrait)

![Les six états de l'écran](doc/ecran-etats.png)

*Simulation pixel par pixel de `display_ui.c`, agrandie 2 fois, couleurs converties en RGB565. Générée par [doc/generer_apercus.py](doc/generer_apercus.py). Le SSID « Ma-Box-WiFi » est fictif.*

| Zone (lignes de pixels) | Contenu | Taille du texte | Couleurs |
|---|---|---|---|
| **1. Wi-Fi** (6 à 41) | pastille et état : `Wi-Fi OK`, `Connexion`, `Hors ligne` ou `Pas Wi-Fi` | ×2 (1,4 mm) | vert, ambre, rouge, gris |
| **2. Ambiante** (48 à 165) | `AMBIANTE`, la température, puis `Sonde : DS18B20`, `SONDE ABSENTE` ou `SURCHAUFFE CORPS!` | valeur ×5 (3,6 mm) ; libellés ×1 (0,7 mm) | blanc ; **orange** en chauffe ; `--.-` **rouge** sans sonde. Cadre orange en chauffe, rouge en défaut |
| **3. Consigne** (172 à 251) | `CONSIGNE`, sa valeur, puis la pastille `VEILLE`, `CHAUFFE` ou `DEFAUT` | valeur ×3 (2,2 mm) ; pastille ×2 | valeur cyan ; pastille bleue, orange ou rouge |
| **4. Réseau** (258 à 313) | connecté : `ADRESSE IP`, l'IP, puis le SSID et le RSSI ; sinon : `CONFIG WIFI USB`, `wifi <SSID> <MDP>`, puis le SSID enregistré ou `Port USB-C (CLI)` | IP ×2 (1,4 mm) ; le reste ×1 | IP cyan ; cadre cyan si connecté |

**Lisibilité**
- **Police** : bitmap 5 × 7 (ASCII), agrandie de ×1 à ×5 par blocs de pixels. Elle reste nette, sans flou.
  - Elle n'a pas de lettres accentuées, d'où `DEFAUT`.
  - Le caractère `~` est redessiné en `°`.
- **Tailles** : un pixel mesure environ 0,1 mm. La température et la consigne se lisent de loin ; les libellés en ×1 (0,7 mm) se lisent de près.
- **Température** : en ×5 jusqu'à 4 caractères (`21.4`), en ×4 au-delà (`-10.0`).
- **Adresse IP** : chasse serrée (11 px par chiffre, 5 px par point). La plus longue, `192.168.100.254`, occupe 147 px sur les 152 disponibles.
- **Fond très sombre et couleurs vives** : fort contraste sur la dalle IPS. Chaque couleur a un seul sens : vert = Wi-Fi bon, orange = chauffe, rouge = problème, cyan = consigne et réseau.

| Rôle | Couleur |
|---|---|
| Fond / cartes / bordures | `#0B1220` / `#141E30` / `#263854` |
| Texte / texte secondaire | `#F8FAFC` / `#94A3B8` |
| Consigne, IP, veille | cyan `#38BDF8` |
| Wi-Fi connecté | vert `#22C55E` |
| Connexion en cours, aide Wi-Fi | ambre `#F59E0B` |
| Chauffe | orange `#F97316` |
| Défaut, hors ligne | rouge `#EF4444` |

**Technique**
- ST7789 en SPI à 40 MHz (SPI2 avec DMA), décalage `x = 34`, couleurs inversées (dalle IPS), ordre RGB.
- Toute l'image est en mémoire (172 × 320 × 2 = 110 080 octets). Elle est redessinée et envoyée d'un bloc toutes les 500 ms (≈ 22 ms de transfert) : l'écran ne scintille pas.
- Rétroéclairage sur `GPIO22` en PWM (5 kHz, 8 bits), fixé à 220/255, soit environ 86 %.

---

## 7. Connectivité : USB, Wi-Fi, page web, API

**Mise en service** (carte **jamais** branchée sur le 230 V pendant ces opérations)
1. Brancher l'USB-C, puis `build.bat -p COM5 flash monitor`.
2. Dans la console, taper `wifi "<SSID>" "<mot de passe>"`.
3. Lire l'adresse IP en bas de l'écran, puis ouvrir `http://<IP>/` dans un navigateur.

### 7.1 USB-C : console série

| | |
|---|---|
| Liaison | USB Serial/JTAG intégré à l'ESP32-C6 (`GPIO12`/`GPIO13`), identifiant USB VID `303A`, PID `1001` |
| Sous Windows | « Périphérique série USB (COMx) » : **COM5** sur ce PC |
| Réglages | vitesse indifférente (USB natif), fin de ligne CR, LF ou CR+LF |
| Logiciels | `build.bat -p COM5 monitor` (Ctrl+] pour quitter), PuTTY, moniteur série d'Arduino… |
| À savoir | les messages du firmware (journal) s'affichent dans la même console |

| Commande | Effet |
|---|---|
| `wifi <SSID> [MDP]` | enregistre le réseau en NVS et s'y connecte. Sans mot de passe : réseau ouvert |
| `ssid <SSID>`, `pass [MDP]`, puis `connect` | la même chose en trois étapes |
| `temp <valeur>` | règle la consigne (bornée de 7 à 28 °C, arrondie à 0,5) |
| `status` | température et sonde, corps, consigne, chauffe, relais et triac, Wi-Fi, SSID, IP, RSSI |
| `forget` | efface les identifiants Wi-Fi |
| `help` ou `?` | affiche l'aide |

- Majuscules et minuscules indifférentes.
- Guillemets `"…"` ou `'…'` pour les espaces : `wifi "Ma Box" "mon mot de passe"`.
- Ligne de 159 caractères au plus. Limites effectives : SSID de 31 caractères, mot de passe de 63.
- Le mot de passe s'affiche pendant la frappe, mais jamais dans `status`.

Exemple (essai du 13/12, SSID remplacé) :

```text
> status
--- Etat Radiateur Acova ---
  Temperature : --.- C (DEFAUT / sonde absente)
  Consigne    : 20.0 C
  Chauffe     : DEFAUT SECURITE (RL1=OUVERT, Q1=OFF)
  Wi-Fi       : Connecte
  SSID        : Ma-Box-WiFi
  Adresse IP  : http://192.168.1.169/ (RSSI -49 dBm)
```

### 7.2 Wi-Fi

| | |
|---|---|
| Mode | station seule : pas de point d'accès propre ni de portail de configuration (on configure par l'USB) |
| Bande et norme | 2,4 GHz (l'ESP32-C6 n'a pas le 5 GHz) ; 802.11 b/g/n/ax (Wi-Fi 6) |
| Sécurité | WPA2-PSK testé. Avec un mot de passe, au minimum WPA-PSK ; sans mot de passe, réseau ouvert |
| Adresse | DHCP. Le nom d'hôte est celui d'ESP-IDF par défaut : `espressif` (c'est le nom qui apparaît dans la liste des appareils de la box) |
| Coupure | la carte ne redémarre pas et continue de réguler. Elle retente toutes les 5 s, sans fin ; l'écran alterne alors entre `Connexion` et `Hors ligne` |
| Mémoire | identifiants en NVS : reconnexion automatique après une coupure de courant ou un reflash |
| Retour visuel | bandeau du haut de l'écran, zone réseau (IP), voyant vert |
| Conseil | réserver l'IP dans la box (bail DHCP statique sur l'adresse MAC `e8:3d:c1:d2:d4:84` de la carte de développement) pour garder la même adresse |

### 7.3 Page web

![Page web embarquée](doc/page-web.png)

*Page servie par le firmware, ici avec des données fictives (capture générée par [doc/generer_apercus.py](doc/generer_apercus.py)).*

| | |
|---|---|
| Adresse | `http://<IP>/`, l'IP étant affichée en bas de l'écran (`http://192.168.1.169/` lors des essais) |
| Contenu | température actuelle (`--.-` sans sonde), température souhaitée, boutons **−** et **+** (pas de 0,5 °C), état (`En veille`, `En chauffe`, `Défaut sonde`), sonde, IP et RSSI |
| Mise à jour | toutes les 2 s ; après un clic, la page affiche aussitôt le nouvel état |
| Technique | une seule page (HTML, CSS et JavaScript) intégrée au firmware : aucun fichier externe ni accès à Internet. Prévue pour un téléphone (400 px de large au plus), thème sombre |

### 7.4 API HTTP (JSON)

| Méthode | Chemin | Effet | Réponse |
|---|---|---|---|
| GET | `/` | page web | HTML |
| GET | `/api/status` | lit l'état | JSON |
| POST | `/api/target?delta=0.5` | consigne + 0,5 °C (une valeur négative la baisse) | JSON de l'état mis à jour |
| POST | `/api/target?value=21.5` | impose une consigne (bornée et arrondie comme dans la console) | JSON de l'état mis à jour |

```json
{"temp":21.4,"temp_valid":true,"sensor":"DS18B20","target":21.0,"heating":false,"relay":true,
 "fault":false,"wifi_connected":true,"ssid":"Ma-Box-WiFi","ip":"192.168.1.169","rssi":-49}
```

| Champ | Sens |
|---|---|
| `temp`, `temp_valid` | température d'ambiance (°C, 1 décimale). À ignorer si `temp_valid` vaut `false` |
| `sensor` | `DS18B20`, `CTN 10k` ou `Absente` |
| `target` | consigne (°C) |
| `heating` / `relay` | triac passant (chauffe) / relais `RL1` fermé |
| `fault` | défaut de sécurité : sonde invalide ou corps à 85 °C ou plus |
| `wifi_connected`, `ssid`, `ip`, `rssi` | état du Wi-Fi (RSSI en dBm) |

```powershell
curl.exe http://192.168.1.169/api/status
curl.exe -X POST "http://192.168.1.169/api/target?delta=-0.5"
Invoke-RestMethod -Method Post "http://192.168.1.169/api/target?value=21"
```

### 7.5 Sécurité du réseau

- **Ni mot de passe ni chiffrement (HTTP).** N'importe quel appareil du réseau local peut changer la consigne, de même qu'une page web piégée ouverte sur un PC de la maison. La consigne reste bornée de 7 à 28 °C et les sécurités restent actives.
- **Identifiants Wi-Fi stockés en clair en NVS**, sans chiffrement. Ils sont lisibles avec la carte et un câble USB, et figurent aussi dans les sauvegardes de la flash (§ 8.4) : **ne pas partager ces fichiers**.
- **Aucun accès depuis Internet** : rien n'est ouvert sur la box.

---

## 8. Compilation, flash et sauvegardes

### 8.1 Commandes

```bat
:: Compiler (ESP-IDF v5.4.1 installé dans %USERPROFILE%\esp\v5.4.1)
build.bat build

:: Flasher puis ouvrir la console (carte débranchée du 230 V)
build.bat -p COM5 flash monitor
```

### 8.2 Réglages

| | |
|---|---|
| Script | [build.bat](build.bat) : active ESP-IDF v5.4.1 et son Python 3.11 (`idf5.4_py3.11_env`), puis lance `idf.py`. Sans argument : `set-target esp32c6` repart de zéro (compilation effacée, `sdkconfig` régénéré), puis compile tout. **Relance automatique** jusqu'à 3 essais si l'antivirus verrouille un fichier de ninja : la compilation reprend où elle s'est arrêtée |
| Dossiers sur G: | compilation dans `G:\Outils-ESPHome\build-firmware-natif`, cache ccache dans `G:\Outils-ESPHome\ccache`. Ils sont sur G: parce que C: est presque plein, et hors OneDrive parce qu'il verrouillait les fichiers de ninja |
| Configuration | [sdkconfig.defaults](sdkconfig.defaults) : cible `esp32c6`, flash de 4 Mo, console sur l'USB Serial/JTAG seulement (UART0 libre), FreeRTOS à 1 000 Hz, watchdog de 10 s qui redémarre la carte, journal au niveau INFO |
| Flash | 460 800 bauds : chargeur d'amorçage en `0x0`, table de partitions en `0x8000`, application en `0x10000`. La NVS n'est pas effacée : le Wi-Fi et la consigne sont gardés |

### 8.3 Partitions

Elles sont définies dans [partitions.csv](partitions.csv).

| Partition | Rôle | Adresse | Taille |
|---|---|---|---|
| `nvs` | réglages (NVS) | `0x9000` | 24 Kio |
| `phy_init` | étalonnage radio | `0xF000` | 4 Kio |
| `factory` | application | `0x10000` | 2 Mio, dont 971 840 octets occupés |
| (libre) | réservé à une future mise à jour par Wi-Fi (OTA) | `0x210000` | ≈ 1,9 Mio |

### 8.4 Sauvegardes de la flash

| Fichier | Contenu |
|---|---|
| [backup/esp32c6-original-4MB-20261213.bin](backup/esp32c6-original-4MB-20261213.bin) | **firmware d'origine**, lu le 13/12 avant le premier flash : les 4 Mo complets, SHA-256 `8262307B7A9B8B87ECF5D3ACE2F0A999065058DA185A2BA4C80F2E2C48481653`. C'est un programme **Arduino** livré avec la carte, probablement la démo de Waveshare : `arduino-lib-builder`, Arduino-ESP32 sur ESP-IDF v5.5.1, compilé le 30/09/2025. Partitions Arduino « Huge APP » : `nvs` 20 Kio, `otadata` 8 Kio, `app0` 3 Mio, `spiffs` 896 Kio, `coredump` 64 Kio |
| [backup/restaurer-origine.bat](backup/restaurer-origine.bat) | remet le firmware d'origine en réécrivant les 4 Mo à l'identique. Double-clic, ou `restaurer-origine.bat COM5` |
| `G:\Outils-ESPHome\sauvegardes\carte-dev-esp32c6-8Mo-20261215.bin` | lu le 15/12 à 20 h 52 par la session ESPHome. Il contient **ce firmware natif** (`radiateur_acova_c6`, ESP-IDF v5.4.1) et sa NVS, mot de passe Wi-Fi compris. Il fait 8 Mo pour une puce de 4 Mo : la seconde moitié répète la première |

Pour remettre ce firmware natif : `build.bat -p COM5 flash`. Si le Wi-Fi n'est plus configuré (NVS réécrite par un autre firmware), retaper ensuite `wifi …`.

---

## 9. Conformité à la spécification

| Exigence | Firmware natif | Remarque |
|---|---|---|
| Sonde `J3` DS18B20 ou CTN, valeur **brute** contrôlée entre −10 et +60 °C | ✅ | détection automatique |
| Sonde absente ou hors plage : chauffe coupée | ✅ | plus le test de broche en l'air |
| CTN du corps `J4` : coupure à 85 °C, absence de la CTN gérée | ✅ | sans hystérésis (§ 10) |
| Watchdog | ✅ | watchdog des tâches de 10 s, qui redémarre la carte |
| Séquence relais / triac (au moins 20 ms) | ✅ indice K | 25 ms ; **sans objet à l'indice N** (plus de triac) |
| Triac commandé en tout-ou-rien ou par trains d'ondes | ✅ tout-ou-rien | hystérésis de ±0,2 °C, au moins 5 s entre deux commutations |
| Journal sur l'USB Serial/JTAG, UART0 libre | ✅ | |
| Autonomie sans Wi-Fi | ⚠️ partielle | régule sans Wi-Fi avec la consigne mémorisée, mais ne lit ni les potentiomètres ni le fil pilote |
| Potentiomètres MODE / TEMP (`GPIO2`/`GPIO3`) | ❌ | broches déclarées, mais pas lues |
| Fil pilote à 6 ordres (`GPIO18`/`GPIO19`) | ❌ | pas décodé |
| Indice N : brochage, relais de puissance (au moins 5 min en marche comme à l'arrêt), détection de relais collé | ❌ | voir § 2 |
| LED RGB (`GPIO8`) et bouton BOOT (`GPIO9`) du module | — | pas utilisés (facultatifs) |
| Home Assistant | ❌ | API JSON locale seulement |

---

## 10. Limites connues et pistes

**Sécurité**
1. **Indice N** : il faudra adapter ce firmware avant le moindre essai sur le PCB (§ 2).
2. **Mesure figée non détectée.** Seule la tâche de régulation est surveillée par le watchdog. Si la tâche de mesure se bloquait, la régulation garderait la dernière température.
   - Piste : dater chaque mesure et passer en défaut au-delà d'environ 10 s.
3. **Surchauffe du corps sans hystérésis.** La chauffe reprend dès que le corps repasse sous 85 °C.
   - Piste : ne réarmer que sous environ 75 °C, ou garder le défaut jusqu'au redémarrage.

**Fonctions**

4. Potentiomètres et fil pilote, pour l'autonomie complète demandée au § 5.1 de la spec.
5. Mise à jour par Wi-Fi (OTA) : la place est déjà réservée (≈ 1,9 Mio).
6. Nom réseau fixe, `radiateur-acova.local` (mDNS), et nom d'hôte DHCP.
7. Page web et API :
   - la pastille affiche « Défaut sonde » pour tout défaut, même une surchauffe du corps : distinguer les deux ;
   - ajouter la température du corps à l'API.
8. Accès protégé par un mot de passe ; liaison avec Home Assistant.

**Écran**

9. Libellés en ×1 (0,7 mm) : les passer en ×2 s'ils sont trop petits à l'usage.
10. Rétroéclairage fixe à 86 % : le baisser la nuit (la spec de l'indice N suggère 50 à 70 % au plus).

---

## 11. Essais réalisés (13/12/2026, carte de développement seule, sur USB)

| Essai | Résultat |
|---|---|
| Compilation ESP-IDF v5.4.1 | 0 erreur, 0 avertissement |
| Sauvegarde des 4 Mo d'origine | OK (§ 8.4) |
| 3 flashs sur COM5 à 460 800 bauds | OK, empreintes vérifiées |
| Console USB, commande `status` | OK |
| Wi-Fi par `wifi <SSID> <MDP>` (box Freebox) | connecté en Wi-Fi 6 (802.11ax), canal 6, WPA2-PSK, −49 dBm ; adresse obtenue par DHCP en ≈ 4,5 s |
| API : `GET /api/status`, puis `POST /api/target?delta=±0.5` | OK : la consigne passe de 20,0 à 20,5, puis revient à 20,0 °C |
| Mémoire NVS | reconnexion automatique au Wi-Fi après reflash |
| Carte seule, sans sonde | au premier essai, 45,7 °C fantômes (`GPIO0`/`GPIO1` en l'air). Corrigé par le test de broche en l'air : sonde « Absente », défaut, chauffe coupée |
| Pas encore vérifié | vraies sondes, relais et triac (pas de PCB) ; couleurs et lisibilité sur la vraie dalle (les aperçus du § 6 sont des simulations) |
