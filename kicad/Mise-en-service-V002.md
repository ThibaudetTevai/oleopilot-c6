# Mise en service de la carte OléoPilot C6 — V002

Liste à cocher, dans l'ordre. Ne passez pas à une étape tant que la précédente n'est pas bonne.
Notez les valeurs mesurées dans la fiche de résultats, à la fin du document.

> **DANGER — 230 V.** Les réseaux `AC_*` (bas de la carte, sous la barrière en tirets « TBTS ») sont au
> potentiel du secteur. Les étapes 1 à 6 se font **sans secteur**. L'étape 7 (secteur) se fait derrière un
> **transformateur d'isolement** et un **différentiel 30 mA**, avec une **personne qualifiée**, carte
> protégée contre le contact. Ne touchez jamais la carte sous tension secteur.

Documents utiles : [schéma](production-V002/radiateur-acova-schema-V002.pdf),
[BOM et positions JLCPCB](production-V002/A-LIRE.md), [document d'assemblage](KiBot-V002/Manufacturing/Assembly/radiateur-acova-assembly.pdf),
[BOM interactive](KiBot-V002/Manufacturing/Assembly/), [liste d'achat](achats-V002/achats-V002.md).

## Matériel

- [ ] Multimètre (continuité, diode, résistance, tension continue).
- [ ] Oscilloscope (sondes 1:1 / 10:1), pince de masse **uniquement** sur TP1, TP2 ou TP3 (GND TBTS).
- [ ] Câble USB-C de données, et si possible un testeur de courant USB.
- [ ] Sonde CTN 10 kΩ (J3), module LCD 1,47" (J6), antenne FPC sur le connecteur IPEX de U1.
- [ ] Pour l'étape 7 seulement : transformateur d'isolement, prise avec différentiel 30 mA, pince ampèremétrique,
      diode 1N4007 pour simuler le fil pilote, idéalement un mégohmmètre 500 V.

Repères de mesure : **TP1** (haut gauche, près de l'USB-C), **TP2** (haut droite), **TP3** (centre, au-dessus de la
barrière) = GND ; **J2.1** = +3V3, **J2.2** = GND ; borne + de **C1** = +5V.

## 0. Montage maison des CMS (seulement si JLCPCB ne les a pas posés)

Pièces et remplaçants : § 3 de la [liste d'achat](achats-V002/achats-V002.md) (façon C, chez TME : J1 GCT USB4105-GF-A,
U2 TLV1117LV33DCYR, D4 et D6 CDSOD323-T03C, D5 USBLC6-2SC6Y, C12 22 µF 10 V ; F1 et F2 chez Mouser).

- [ ] Panne fine, flux pâteux, tresse, brucelles, loupe. Une valeur de composant à la fois, en la cochant sur la
      nomenclature ; les 0805 ne portent aucun marquage.
- [ ] **J1 (USB-C) en premier**, tant que l'accès est libre : beaucoup de flux, souder les 12 plots en tirant la
      goutte, retirer les ponts à la tresse, puis les 4 pattes du blindage. À la loupe, puis au multimètre :
      pas de court-circuit entre VBUS et GND, D+ et D−, CC1 et CC2.
- [ ] D5 (USBLC6, repère de la broche 1), U2 (languette = sortie 3,3 V), Q2, D1 à D3 (bague = cathode), D4 et D6
      (sans sens), U4 et U5 (point = broche 1), R4 et R5 (2512).
- [ ] Résistances et condensateurs 0805, puis SW1 et SW2.
- [ ] Nettoyer le flux (alcool isopropylique), puis faire les étapes 1 et 2.

## 1. Contrôle visuel (carte assemblée par JLCPCB ou montée à la maison)

- [ ] Aucune trace de choc, la **fente d'isolement** sous U4 et U5 est découpée et propre.
- [ ] Orientation : U4 et U5 (point = broche 1), D1 et D3 (bague = cathode, vers +5V), D2 (cathode vers +5V),
      Q2, U2 (languette = sortie 3,3 V), D5 (USBLC6), D4 et D6 (bidirectionnelles : sans sens).
- [ ] Pas de pont de soudure sur J1 (USB-C), U2, D5, U4, U5 (loupe).
- [ ] Valeurs : R4 et R5 en boîtier 2512 (100 kΩ), R14 = 4,7 kΩ, R24 et R25 = 5,1 kΩ.

## 2. Mesures à froid, avant toute soudure manuelle

- [ ] +5V ↔ GND (C1 absent) : > 1 kΩ, pas de court-circuit.
- [ ] +3V3 ↔ GND (J2.1 ↔ J2.2) : > 1 kΩ.
- [ ] +5V ↔ +3V3 : pas de court-circuit.
- [ ] **Isolement** : CN2, CN5 et CN1 ↔ TP1 : **OL** (circuit ouvert) dans tous les cas.
- [ ] Module PS1 (avant soudure) : broche 5 ↔ broches 1, 3, 14 et 16 : **OL**.
- [ ] LED bicolore d'origine (avant soudure, test diode) : la patte du milieu est bien la **cathode commune** ;
      repérer la patte verte (vers R15, IO11) et la rouge (vers R16, IO20).

## 3. Soudure manuelle

Ordre conseillé : du plus bas au plus haut.

- [ ] **U1** ESP32-C6-WROOM-1U : étamer légèrement la pastille centrale, poser le module (antenne IPEX vers le
      bord), souder deux plots opposés, vérifier l'alignement, souder les autres plots, puis la pastille GND
      centrale par les **9 vias de la face arrière** (pointe fine, apport de soudure) ou à l'air chaud.
- [ ] **F1** (UMT-H, T 12,5 A) et **F2** (T 500 mA) : fusibles CMS, bien mouillés (fort courant pour F1).
- [ ] Traversants : RV1, C1 (polarité : + vers +5V), PS1, RL1, cosses Faston CN1 à CN5, J2, J3, J4,
      barrette femelle J6, PT1, PT2, LD1, TP1 à TP3.
- [ ] Côté 230 V : pattes coupées à 1,5 mm maximum, aucune bavure ni bille de soudure entre pistes.
- [ ] Nettoyer le flux (alcool isopropylique), surtout dans la zone 230 V et la fente.
- [ ] Refaire les mesures de l'étape 2 : continuité F1 et F2 < 1 Ω, isolement toujours **OL**.

## 4. Première mise sous tension, par l'USB seul (pas de secteur)

Écran débranché, sonde débranchée, **antenne branchée** (ne jamais émettre sans antenne).

- [ ] Brancher l'USB-C (testeur de courant si possible) : courant < 100 mA, rien ne chauffe (toucher U2, D3).
- [ ] +5V sur C1 : 4,4 à 4,9 V (5 V USB moins la chute de D3).
- [ ] +3V3 sur J2.1 : 3,23 à 3,37 V.
- [ ] Le PC voit un port série « USB JTAG/serial debug unit » (Espressif, VID 303A).
      Sinon : maintenir **BOOT** (SW2), appuyer sur **RST** (SW1), relâcher BOOT.
- [ ] Flasher un programme d'essai (ESPHome minimal : Wi-Fi, LED, entrées) par l'USB.
      Le micrologiciel complet pour l'ESP32-C6 est encore à adapter (broches V002).
- [ ] La carte redémarre seule après le flashage, la console USB affiche le démarrage.

## 5. Essais fonctionnels TBTS (toujours par l'USB, sans secteur)

- [ ] **LED** : IO11 → vert, IO20 → rouge (environ 3 mA chacune).
- [ ] **Potentiomètres** : tension sur C7 (MODE, IO2) et C8 (TEMP, IO3) de 0 V à ≈ 3,0 V sur toute la course ;
      la valeur lue par l'ADC suit.
- [ ] **Sonde CTN** sur J3.2 et J3.3 (J3.1 libre) : ≈ 2,40 V sur J3.2 à 20 °C ; température plausible (± 1 °C)
      avec B = 3977 dans le firmware (sonde TEWA).
- [ ] **Sonde débranchée** : le programme la détecte en défaut (valeur brute hors de −10 à +60 °C).
- [ ] **CTN du corps** (option, J4) : tension cohérente sur C6.
- [ ] **Écran** sur J6 (entretoises nylon H3 à H6) : affichage, rétroéclairage commandé par IO22.
- [ ] **Relais** : IO23 à 1 → clic de RL1 ; tension de bobine (A1-A2) ≈ +5V ; continuité CN2 ↔ CN3 (à travers F1
      et le contact) **fermée**, puis **ouverte** relais au repos (mesures carte hors secteur).
- [ ] **Sécurité au reset** : relais commandé, maintenir RST enfoncé → le relais **retombe** ;
      grille de Q2 < 0,65 V pendant le reset (R14 4,7 kΩ).
- [ ] **Fil pilote au repos** : FP_P (IO18) et FP_M (IO19) à 3,3 V.
- [ ] **Wi-Fi** : connexion au réseau et à Home Assistant, signal correct avec l'antenne externe.
- [ ] **Port série de secours** J2 : TX de l'ESP32 sur J2.3 → RX de l'adaptateur 3,3 V, RX sur J2.4.

## 6. Contrôle d'isolement avant le secteur

- [ ] USB **débranché**. Relier ensemble CN2 (phase), CN5 (neutre) et CN1 (fil pilote).
- [ ] Mégohmmètre 500 V continu entre ces cosses et TP1 (GND) : ≥ 100 MΩ.
      À défaut, multimètre en ohmmètre : **OL**.
- [ ] Inspection finale de la zone 230 V à la loupe (ponts, résidus, fente intacte).
- [ ] **Relecture de la carte par une personne qualifiée** (schéma, isolement, montage) : ______________ (nom, date).

## 7. Première mise sous tension secteur (personne qualifiée, transformateur d'isolement, différentiel 30 mA)

Carte fixée sur entretoises, protégée contre le contact. USB débranché pendant toute l'étape.
Sondes d'oscilloscope **uniquement côté TBTS**, masse sur TP1 à TP3. Débrancher le secteur avant chaque
intervention sur la carte.

- [ ] Sans charge (CN3 et CN4 libres) : mettre sous tension, rien ne chauffe, pas d'odeur.
- [ ] +5V sur C1 : 4,5 à 4,9 V (5 V de PS1 moins la chute de D1) ; +3V3 sur J2.1 : 3,23 à 3,37 V.
- [ ] La carte démarre et se connecte au Wi-Fi.
- [ ] **Fil pilote** (FP mesuré par rapport au neutre, simulé avec une 1N4007 entre phase et CN1) :

  | Ordre | Branchement du fil pilote | FP_P (IO18) | FP_M (IO19) |
  |---|---|---|---|
  | Confort | rien | 3,3 V fixe | 3,3 V fixe |
  | Éco | phase directe | impulsions 50 Hz | impulsions 50 Hz |
  | Hors-gel | diode, **cathode** côté phase | 3,3 V fixe | impulsions 50 Hz |
  | Arrêt | diode, **anode** côté phase | impulsions 50 Hz | 3,3 V fixe |

  - [ ] Les 4 ordres sont bien décodés (affichage / Home Assistant).
- [ ] **Chauffe** : brancher la résistance du radiateur entre CN3 et CN4 ; commander la chauffe :
      clic du relais, LED rouge, courant ≈ 4,2 A à la pince (54,6 Ω sous 230 V).
- [ ] Après 30 minutes de chauffe : couper le secteur, vérifier que F1, RL1 et les cosses ne sont que tièdes.
- [ ] Débrancher la sonde d'ambiance en chauffe : le relais **s'ouvre** (sécurité du programme).

## 8. Montage dans le radiateur

- [ ] La sécurité thermique d'origine du radiateur est en place et raccordée.
- [ ] Cosses Faston bien enfoncées, fils du bon calibre, serre-câble en place.
- [ ] Boîtier fermé : aucune partie 230 V accessible au doigt ; antenne et sonde éloignées de la zone 230 V.
- [ ] Essai de 24 h sous surveillance : régulation stable, aucune coupure, températures normales.

## Fiche de résultats

| N° | Mesure | Attendu | Mesuré | OK |
|---|---|---|---|---|
| 2 | +5V ↔ GND, à froid | > 1 kΩ | | |
| 2 | +3V3 ↔ GND, à froid | > 1 kΩ | | |
| 2 | Isolement CN2, CN5, CN1 ↔ TP1 | OL | | |
| 3 | Continuité F1 / F2 | < 1 Ω | | |
| 4 | Courant USB, programme vierge | < 100 mA | | |
| 4 | +5V (USB) | 4,4 à 4,9 V | | |
| 4 | +3V3 (USB) | 3,23 à 3,37 V | | |
| 5 | MODE (C7), butées | 0 V / ≈ 3,0 V | | |
| 5 | TEMP (C8), butées | 0 V / ≈ 3,0 V | | |
| 5 | Bobine RL1 commandée | ≈ +5V | | |
| 5 | Grille Q2 pendant le reset | < 0,65 V | | |
| 6 | Isolement 500 V | ≥ 100 MΩ | | |
| 7 | +5V (secteur) | 4,5 à 4,9 V | | |
| 7 | +3V3 (secteur) | 3,23 à 3,37 V | | |
| 7 | Courant de chauffe | ≈ 4,2 A | | |

Carte n° : ________  Date : ________  Contrôlée par : ______________________
