# Design intake: radiateur-acova (carte ESP32-S3 du radiateur Acova TAÏGA TAQ-100-078-1)

Indice C (10/12/2026) : indice B du schéma [`../schema_esp32s3.py`](../schema_esp32s3.py) + décisions du 10/12
(potentiomètres et LED d'origine, IRM-03-5, fusibles TR5, contour 70 × 100 mm).

> **Hors du domaine des skills Konnect** : la carte porte du 230 V. Les blocs secteur (entrée,
> relais, triac, fil pilote) suivent les règles de sécurité du projet (`.github/copilot-instructions.md`)
> et le schéma B ; ils ne s'appuient pas sur la procédure « electrical-design » des skills.
> **Relecture par une personne qualifiée obligatoire avant la première mise sous tension.**

## scope
State: given — Source : schéma indice B (10/12/2026), `.github/copilot-instructions.md`, formulaires du 10/12.
- Blocs : (1) entrée secteur, fusibles, varistance, alimentation isolée IRM-03-5, abaisseur 3,3 V AP63203WU ;
  (2) puissance : relais de sécurité G2RL-1A-E, triac BTA16-600SW, opto-triac MOC3063 ;
  (3) fil pilote opto-isolé (2 × PC817C tête-bêche) ; (4) sondes : DS18B20 ou CTN sur J3, CTN du corps sur J4 (option) ;
  (5) ESP32-S3-WROOM-1-N8 ; (6) commande de la bobine du relais (AO3400A) ; (7) potentiomètres MODE / TEMP ;
  (8) boutons Boost / dérogation ; (9) voyant bicolore ; (10) USB-C de programmation et BOOT.
- Interfaces : 5 cosses Faston 6,35 mm (CN1 fil pilote, CN2 phase, CN3 / CN4 résistance chauffante, CN5 neutre),
  bornier J3 (sonde d'ambiance), bornier J4 (CTN du corps, option), USB-C J2 (programmation, carte débranchée du secteur),
  Wi-Fi 2,4 GHz (antenne du module).

## rails
- AC (secteur) : 230 V~ ± 10 %, 50 Hz ; résistance chauffante mesurée 54,6 Ω (12/12) : 4,21 A eff. et 969 W à 230 V, 4,63 A à 253 V ; source : réseau ; limite : F1 T 6,3 A (charge), F2 T 0,5 A (module).
  State: given — Source : plaque du radiateur, schéma B, mesure de l'utilisateur du 12/12.
- +5V : 5 V − 0,35 V (D1 SS14) ; continu 171 mA ; crête 386 mA ; source PS1 IRM-03-5 (0,6 A) ou VBUS par D3 (programmation) ;
  State: given (bilan du schéma B) — Source : `schema_esp32s3.py`, bloc « Bilan d'alimentation ».
- +3V3 : 3,3 V ; continu 118 mA ; crête 373 mA ; source U2 AP63203WU (2 A).
  State: given — Source : idem.

## fab
State: given (fabricant, cuivre, couleur) / hypothesis (capacités) — Source : plan du projet (« fichiers JLCPCB (Fabrication Toolkit) ») ; utilisateur, 16/12 (« je serais en 1 oz ») et demande de vernis blanc.
- Fabricant : JLCPCB, 2 couches standard, 1,6 mm, cuivre **1 oz**, vernis **blanc**, sérigraphie noire.
- Capacités : piste / isolement mini 0,15 mm, perçage de via mini 0,3 mm (configuration Konnect par défaut).
  À confirmer sur jlcpcb.com/capabilities avant commande. Règles du projet plus larges : 0,25 mm en basse tension.

## stackup
State: decided — Source : formulaire du 10/12 (accepté par l'utilisateur).
- 2 couches FR-4, 1,6 mm, cuivre 35 µm (1 oz) sur les deux faces.
- Masse : plan de masse GND sur les deux faces **dans la zone basse tension seulement** ; aucun plan dans la zone secteur ;
  pas de cuivre sous l'antenne du module.

## mechanical
State: hypothesis — Source : photos du 10/12 (échelle prise sur P1, ± 1 mm) et formulaire du 10/12 (contour A).
À confirmer par des photos avec une règle et les cotes du boîtier.
- Contour provisoire 70 × 100 mm : la carte d'origine (≈ 40 × 99,5 mm) élargie de 30 mm à droite.
- Contour actuel (indice G, 12/12) : 60 × 130 mm, coins arrondis R 3 mm, encoche d'antenne 14 × 5 mm (coins r 1 mm),
  fente d'isolement 31 × 2 mm.
- Positions d'origine conservées (repère : coin bas gauche, vue côté composants, Y vers le haut) :
  trou Ø 6 à (4,7 ; 57,6) ; trou Ø 2 à (19,7 ; 8) ; cosses CN5 / CN4 / CN3 / CN2 à X 5,5 / 13,5 / 25,7 / 34,1 et Y ≈ 6,3 ;
  CN1 à (34 ; 26) ; potentiomètres PT1 (MODE) et PT2 (TEMP) coudés aux coins du haut, entraxe ≈ 33 mm ;
  LED bicolore au-dessus du bord haut à X ≈ 24.
- Profondeur disponible : **18 mm au-dessus de la face composants** (mesure de l'utilisateur, 12/12).
- Carte d'origine : posée dans une **plaque métallique en U** (≈ 157 × 48 mm, rebords de ≈ 12 à 15 mm), triac vissé sur
  un rebord ; plaque perdue par l'utilisateur (photos du site forum-chauffage.com, 13/12).
- **Indice J (13/12, appliqué)** : comme à l'origine, Q1 debout au bord droit de la zone 230 V, dos de la languette au ras
  du bord (x = 160), languette vissée (M3, pâte thermique) sur le rebord droit d'un **bac alu en U** (BAC1, tôle 1,5 mm,
  fait maison, cotes indicatives) : fond de x 98,5 à 161,5 et de y 122 à 235 (55 mm au-delà du bord bas, comme la plaque
  d'origine), 3 mm sous la carte ; rebords de y = 140 à 235 (pas le long de RL1 ni de PS1), jusqu'à 20,5 mm au-dessus de
  la carte ; feuille isolante 0,5 mm (x 100 à 160, y 122 à 182) ; carte fixée par entretoises nylon. Trou de languette à
  16,5 mm au-dessus de la carte ; écrou à l'extérieur du rebord droit (place jusqu'à la paroi à mesurer, sinon rebord
  taraudé M3). Le KSD (TH1) et la vis traversant la carte (indice I) disparaissent.
- Hauteurs au-dessus de la carte (indice J) : **rebords du bac 20,5, Q1 debout 19,4, dessus de l'écran de U1 19,3**
  (hypothèse : barrettes femelles 9 mm + entretoise 2,5 + carte 1,6), tous **au-dessus des 18 mm** ; RL1 15,7 ; PS1 15,2 ;
  cosses Faston TE 62409-1 12,62 ; fusibles TR5 dans leur support 12,3 ; potentiomètres Piher PT-10 LH01 12,1. Le triac
  d'origine était debout lui aussi : mesurer sa hauteur et la profondeur au droit du bord droit. Sous la carte : 3 à 4 mm
  annoncés (13/12), pris par la feuille isolante et le fond du bac (pattes coupées à 1,5 mm).
  (Indice G : dissipateur HS1 de 38,1 mm, point haut 45,2 mm ; indices H et I : Q1 couché avec le KSD, 6 mm.)

## environment
State: hypothesis — Source : usage (boîtier de commande d'un radiateur à bain d'huile). À confirmer en mesurant la température
dans le boîtier, radiateur à pleine puissance.
- Ambiance dans le boîtier : 0 à 60 °C, air calme, intérieur sec (degré de pollution 2).
- ESD : boutons et axes des potentiomètres touchés par l'utilisateur ; câble de sonde J3 jusqu'à 3 m.
- Surtensions secteur : catégorie II (varistance RV1).

## compliance
State: given — Source : `.github/copilot-instructions.md`, section « Sécurité ».
- Aucune certification visée (montage personnel). Le thermostat de sécurité du radiateur reste en place.
- Isolement secteur ↔ très basse tension : ligne de fuite ≥ 6 mm, visée 8 mm, avec fentes sous PS1, U3, U4, U5
  (règle DRC `creepage` 8 mm entre les classes MAINS et SELV).
- Phase ↔ neutre : ≥ 3 mm. Pistes de puissance ≥ 2,5 mm (4,35 A).
- Module Wi-Fi précertifié : antenne en bord de carte, sans cuivre dessous (guide d'intégration Espressif).

## assembly
State: decided — Source : utilisateur, 15/12/2026 (paquet JLCPCB régénéré ; U1, F1, F2 et PS1 soudés à la main) ; 18/12/2026 (« Fait le dossier de production. Check bien l'orientation des composants »).
- Pose des CMS par JLCPCB, face avant uniquement : 40 pièces en V002 (`production-V002/`, régénéré le 18/12 à
  13 h 06). Chaque empreinte LCSC (EasyEDA), placée selon le CPL, tombe sur les pastilles KiCad de même numéro
  (40 sur 40, aucune autre rotation possible). Reste à contrôler dans l'aperçu JLCPCB avant paiement.
- À la main : U1 (absent du catalogue JLCPCB), F1 (sans référence LCSC), F2 (en rupture), et tous les traversants.

## test
State: given — Source : schéma B, notes « USB-C et BOOT ».
- Programmation par USB-C, carte **débranchée du secteur** ; 1er chargement : SW3 BOOT appuyé au branchement ; ensuite OTA.
- Première mise sous tension secteur : transformateur d'isolement et différentiel 30 mA ; vérifier +5V et +3V3 au multimètre.

## departures
| Changement | Pourquoi | Approuvé |
|---|---|---|
| Contour 70 × 100 mm au lieu de 40 × 100 | La carte B ne tient pas sur la surface d'origine | Utilisateur, formulaire du 10/12 |
| IRM-03-5 au lieu d'IRM-05-5 ; fusibles TR5 sur support au lieu de 5 × 20 | Gain de place ; 600 mA ≥ 386 mA de crête ; −30 à +85 °C | Utilisateur, formulaire du 10/12 |
| Potentiomètres d'origine 22 kΩ (Piher PT-10 H01) ; R10, R11 = 2,2 kΩ | Les boutons d'origine s'emboîtent ; même course 0 à 3,0 V | Utilisateur, formulaire du 10/12 |
| LED bicolore d'origine (3 pattes, cathode commune) au lieu de LD1 + LD2 | Même fenêtre dans le boîtier | Utilisateur, formulaire du 10/12 |
| Triac : empreinte TO-220 à patte centrale décalée de 5,08 mm | 3 mm mini entre A2 (phase) et A1 (neutre) | Règle de sécurité du projet |
| CTN du corps (NTC2) sur bornier J4 | Elle est collée sur le radiateur, donc hors carte | Décision du 10/12 (formulaire) |
| Marquage « 220-240 V~ » au lieu de « 230 V~ » | Choix de l'utilisateur ; la tension nominale normalisée reste 230 V ± 10 % (CEI 60038), ce qui couvre 220 à 240 V | Utilisateur, formulaire du 12/12 |
| Triac sans dissipateur, protégé par le thermostat TH1 (indice H) | Choix de l'utilisateur : aucun dissipateur, comme il croyait sa carte d'origine (c'était faux : le triac d'origine était vissé sur une plaque en U, photos du 13/12), et 18 mm de profondeur. Seul à l'air, le triac sort des limites de ST en chauffe continue ; TH1 (100 °C sur la languette) le limite à ≈ 110 à 120 °C de puce, au prix d'une puissance moyenne réduite (≈ 30 à 65 %) lors des longues chauffes. Recherche du 13/12 : aucun appareil de 1 kW ou plus trouvé avec un triac nu (Atlantic F117-T 1 kW : petit dissipateur ; Univ'r : triac riveté à l'échangeur ; Dimplex DSH : vissé sur le boîtier ; Acova Atoll : relais) ; ST : BTA16 nu ≈ 1,75 A à 40 °C | Utilisateur, formulaires du 12/12 (« triac nu », seuil 100 °C, plan accepté) ; **remplacé par l'indice J le 13/12** |
| Triac et thermostat vissés sur la carte (indice I) : une vis M3 × 8 serre le KSD, la languette et la carte | Demande de l'utilisateur : tenue mécanique du triac sans colle ; le KSD serré par la vis (pâte thermique) suit mieux la languette qu'un KSD collé | Utilisateur, formulaire du 13/12 (« appliquer », tête de vis sur le KSD) ; **remplacé par l'indice J le 13/12** |
| Triac debout au bord droit, vissé sur le rebord d'un bac alu en U (BAC1) ; TH1 supprimé (indice J) | La plaque en U d'origine existait (photos du 13/12) et l'utilisateur l'a perdue ; aucun appareil de 1 kW ou plus trouvé avec un triac nu. Estimation (`thermique_alu.py`, Ta 40 °C) : 100 % de la puissance en continu, puce 79 à 95 °C en alu brut, 71 à 85 °C peint en noir mat (baguette seule : 50 à 70 % seulement) | Utilisateur, formulaires du 13/12 (« bac », TH1 supprimé, simulation j3 validée : « appliquer ») |
| R25 de `controle_pcb.py` non respectée sur J1 (indice O) : 4 pastilles de blindage de 1,0 mm pour des trous de 0,6 mm | Empreinte KiCad du fabricant HRO TYPE-C-31-M-12 (JLCPCB C165948) gardée telle quelle ; §4 de `pcb-designer.md` : « Taille des pastilles → empreinte du fabricant » | Utilisateur, formulaire du 16/12 (« exception ») |

## circuit departures
| Block | Baseline (document, revision, figure) | Departure | Reason and evidence |
|---|---|---|---|
| Entrée secteur, PS1 | Hors domaine des skills (secteur) ; schéma B | IRM-05-5 → IRM-03-5 ; fusibles TR5 | Voir « departures » |
| Abaisseur U2 | Diodes AP63200/01/03/05, circuit d'application typique | C1 470 µF ajouté sur +5V | Réserve pour l'appel de la bobine du relais et les pointes Wi-Fi (schéma B) |
| Puissance (relais, triac, MOC3063) | Hors domaine (secteur) ; onsemi MOC3163M/D rév. 3, Fig. 9 « hot-line switching » | Aucun snubber ; R2 330 Ω gâchette-A1 ajoutée (absente de la Fig. 9, présente en Fig. 10). Indices H et I : thermostat TH1 (KSD-01F NF 100 °C) en série avec R1 (réseau AC_TH) ; **supprimé à l'indice J** : R1 relie de nouveau A2 à la broche 6 du MOC, le triac est refroidi par le bac alu | BTA16-600SW « snubberless », charge résistive ; R2 reprise du schéma B (immunité de la gâchette) — à valider à la relecture. Sans TH1, plus aucune coupure thermique propre au triac : seul le bac le protège |
| Fil pilote | Hors domaine (secteur) ; pas de circuit de référence | — | — |
| Sondes | Maxim DS18B20, alimentation externe, rappel 4,7 kΩ | R20 100 Ω série, D4 ESD en option | Protection du câble de 3 m |
| ESP32-S3 | Espressif ESP32-S3-WROOM-1, schéma des périphériques | Aucune | — |
| Commande relais | Pas de circuit de référence | — | — |
| Potentiomètres | Pas de circuit de référence | R10, R11 2,2 kΩ (22 kΩ d'origine) | Course 3,3 × 22 / 24,2 = 3,0 V |
| Boutons, voyant | Pas de circuit de référence | LED bicolore d'origine | Voir « departures » |
| USB-C | USB Type-C : Rd 5,1 kΩ sur CC1 et CC2 | D3 SS14 entre VBUS et +5V | Ne pas renvoyer le 5 V de PS1 vers le PC |

## calculations
| Ref | Quantity | Formula | Inputs and sources | Result | Chosen value | Margin |
|---|---|---|---|---|---|---|
| R3 | Courant LED du MOC3063 | (VOH − VF) / R | VOH ≈ 2,9 V à 9 mA (hypothèse), VF 1,25 V, IFT max 5 mA | 7,5 mA | 220 Ω | +50 % sur IFT |
| R10, R11 | Tension maxi du curseur | 3,3 × RP / (RP + R) | RP 22 kΩ (lu sur la pièce) | 3,0 V | 2,2 kΩ | dans la plage ADC 12 dB |
| R4 + R5 | Courant du fil pilote | 230 × √2 / 200 kΩ | Réseau 230 V | 1,6 mA crête ; 0,26 W au total | 2 × 100 kΩ 0,5 W 350 V | 0,13 W par résistance (26 %) ; 163 V crête chacune |
| R6, R7 | Saturation des PC817C | IC = 3,3 V / 10 kΩ | CTR ≥ 100 % (hypothèse à 1,6 mA) | 0,33 mA requis | 10 kΩ | IC dispo ≥ 1,6 mA |
| R15 / R16 | Courant du voyant | (3,3 − VF) / R | VF vert 2,1 V, rouge 1,9 V (hypothèse : LED d'origine inconnue) | ≈ 3 mA | 390 Ω / 470 Ω | à ajuster à la luminosité |
| C9 / R12 | Retard de EN | τ = R·C | ESP32-S3 : EN bas jusqu'à alim stable | 10 ms | 10 kΩ / 1 µF | — |
| Q1 | Dissipation du triac | VT0·IT(AV) + Rd·IT(RMS)² | 4,21 A eff. à 230 V (54,6 Ω mesurés), 4,63 A à 253 V ; ST BTA16 : VT0 0,85 V, Rd 25 mΩ, Rth(j-c) 2,1 °C/W, Rth(j-a) 60 °C/W, Tj max 125 °C | ≈ 3,7 W (4,1 W à 253 V) | Indice J : **bac alu en U** (BAC1), languette vissée sur le rebord droit, pâte thermique | Indice J (`thermique_alu.py`, convection naturelle estimée, Ta 40 °C dans le boîtier) : 100 % de la puissance en continu, puce 79 à 95 °C en alu brut, 71 à 85 °C peint en noir mat (limite 125 °C). Comparaison : baguette seule 20 × 2 × 58 mm ≈ 50 à 70 % de la puissance en chauffe longue ; équerre 1 mm (rebord 20 + fond 60 × 85 mm) ≈ 100 %, puce 95 à 105 °C. Courant admissible sans dissipateur à 40 °C (ST) : TO-220 nu 1,75 A ; D²PAK sur 10 cm² de cuivre 2,9 A, sur 40 cm² 3,55 A ; dissipateur ≤ 20,6 °C/W pour 4,21 A. Indices H et I (abandonnés) : seul à l'air, Tj ≈ 150 à 200 °C, d'où TH1 (puce ≈ 110 à 120 °C, puissance moyenne ≈ 30 à 65 %). À mesurer à pleine puissance (indice G : HS1 10,4 °C/W, Tj 92 à 103 °C) |

## electrical checks
| Block | Check | Inputs and sources | Result |
|---|---|---|---|
| ESP32-S3 | Broches de démarrage | IO0 : rappel 10 kΩ + SW3 ; IO3, IO45, IO46 non utilisées | OK |
| ESP32-S3 | ADC pendant le Wi-Fi | IO1, IO2, IO4, IO5 = ADC1 | OK |
| Relais | État au démarrage | R14 100 kΩ maintient la grille de Q2 à 0 | OK (relais ouvert) |
| Triac | État au démarrage | IO15 en haute impédance au reset → LED du MOC éteinte | OK |
| USB-C | Appel de courant au branchement | 470 µF derrière D3 > 10 µF (USB 2.0 §7.2.4.1) | Écart accepté : programmation seulement |
| Sonde J3 | Protection d'interface | D4 ESD en option, R20 100 Ω | INCOMPLETE : référence exacte de D4 à confirmer |
| F1 | Déclassement en température | 4,21 A / 6,3 A = 67 % à 25 °C ; indice J : Q1 au bord droit, à plus de 25 mm de F1 ; le bac chauffe le dessous de la zone 230 V (≈ 70 à 85 °C au droit du triac, moins ailleurs ; estimation) | INCOMPLETE : courbe de déclassement du TR5 à la température réelle à vérifier (T 8 A si besoin) |
| TH1 | Protection thermique du triac | Indices H et I seulement : KSD-01F NF 100 °C en série avec R1 | Supprimé à l'indice J (13/12) : le bac alu refroidit le triac ; mesurer la température de la languette au premier essai à pleine puissance |

## sheet plans
Plan historique (schéma B et indices C à K). Plan actuel : « Schéma V002 refait par fonctions (18/12/2026) », en fin de document.

| Sheet | Page size | Block | Members | Nets in | Nets out | Power | Flow position |
|---|---|---|---|---|---|---|---|
| radiateur-acova.kicad_sch | A3 | 1 Entrée secteur, alim. | CN2, CN5, F1, F2, RV1, PS1, D1, C1, C2, U2, L1, C3, C4, C5 | — | AC_LF, AC_N | +5V, +3V3, GND | haut gauche |
| | | 2 Puissance | RL1 (contact), CN3, CN4, Q1, BAC1 (indice J ; TH1 aux indices H et I, HS1 avant), R1, R2, U3, R3 | AC_LF, AC_N, TRIAC | — | GND | haut centre |
| | | 3 Fil pilote | CN1, R4, R5, U4, U5, R6, R7 | AC_N | FP_P, FP_M | +3V3, GND | milieu gauche |
| | | 4 Sondes | J3, R8, D4, R20, J4, R9, C6 | — | SONDE, CTN | +3V3, GND | bas gauche |
| | | 5 ESP32-S3 | U1, R12, C9, C10, C11 | toutes les entrées | TRIAC, RELAIS, LED_V, LED_R | +3V3, GND | centre |
| | | 6 Commande relais | RL1 (bobine), D2, Q2, R13, R14 | RELAIS | — | +5V, GND | haut droite |
| | | 7 Potentiomètres | R10, PT1, C7, R11, PT2, C8 | — | MODE, TEMP | +3V3, GND | droite |
| | | 8 Boutons | SW1, R17, C12, SW2, R18, C13 | — | BTN1, BTN2 | +3V3, GND | droite |
| | | 9 Voyant | LD1, R15, R16 | LED_V, LED_R | — | GND | droite |
| | | 10 USB-C, BOOT | J2, D3, R21, R22, SW3, R19 | — | USB_DP, USB_DM, BOOT | +5V, +3V3, GND | bas droite |

Acceptance report (10/12/2026) :
```
Sheet: radiateur-acova.kicad_sch — page A3, 420 × 297 mm
Overlaps: 10 « symbole d'alimentation posé sur l'extrémité d'une broche » (PS1/GND, D1/+5V, U3/GND, U4/GND,
  U5/GND, SW1/GND, SW2/GND, LD1/GND, D3/+5V, SW3/GND) — voulus, vérifiés au rendu ; unresolved bounds: none
Page boundary: inside (contenu 24–403 × 31–226 mm, cartouche libre)
Render: sch_v4.png (session) ; inspecté : étiquettes, champs, textes libres, fils, regroupement, sens de lecture
Findings: valeurs trop longues (F1, F2, C1, C2, C4, C5, L1, R1, R4, R5) raccourcies, référence complète dans le champ MPN
  masqué — fixed ; +3V3 de R18 sur GND de C12 — fixed (rangée descendue de 10,16 mm) ; justification inversée des
  symboles en miroir (J3, J4, D3) — fixed ; PWR_FLAG de +5V et +3V3 déplacés — fixed
Verdict: ACCEPTED
```
Contrôles du 10/12 : ERC kicad-cli 0 erreur, 1 avertissement voulu (`isolated_pin_label` sur AC_HS : réseau du
dissipateur flottant, créé pour que la règle d'isolement s'applique à son cuivre) ; netlist exportée identique au
schéma B + décisions (45 réseaux comparés un à un, 26 broches non connectées volontairement) ; aucun court-circuit,
aucun fil flottant, aucun objet orphelin.
Contrôles du 12/12 (indice H) : ERC 0 erreur, 0 avertissement ; netlist : AC_A2 = CN4.1, Q1.2, TH1.2 ; AC_TH (classe MAINS)
= TH1.1, R1.1 ; AC_M6 = R1.2, U3.6 ; AC_G = Q1.3, R2.1, U3.4. Rendu inspecté : TH1 vertical au-dessus du nœud A2, libellé
AC_TH sous TH1, textes sans chevauchement.
Contrôles du 13/12 (indice J) : ERC 0 erreur, 0 avertissement ; netlist : AC_A2 = CN4.1, Q1.2, R1.1 ; AC_M6 = R1.2, U3.6 ;
AC_G = Q1.3, R2.1, U3.4 ; plus de réseau AC_TH. BAC1 (`Mechanical:Heatsink`, sans broche) en (243,84 ; 76,2), à la place de
l'ancien HS1. Rendu inspecté : fil direct du nœud A2 à R1, BAC1 sous CN4, sans chevauchement. Reste le texte libre
« Resistance chauffante 1000 W (env. 53 ohm) » à corriger en 54,6 Ω (Konnect n'édite pas les textes libres).

## pin maps (brochages physiques)
Source : agent de recherche du 10/12 (datasheets fabricant ou miroirs), lecture des symboles et empreintes KiCad 10.
Vue « dessus » sauf mention. **Les lignes « à confirmer » restent à vérifier par la personne qui relira la carte.**

| Pièce (empreinte) | Brochage datasheet | Symbole KiCad → pastille | Source / statut |
|---|---|---|---|
| ESP32-S3-WROOM-1 (RF_Module) | 1 GND, 2 3V3, 3 EN, 4 IO4, 5 IO5, 6 IO6, 7 IO7, 8 IO15, 9 IO16, 10 IO17, 11 IO18, 13 IO19, 14 IO20, 18 IO10, 19 IO11, 27 IO0, 38 IO2, 39 IO1, 40 GND, 41 EPAD | identiques | Espressif datasheet v1.8, Fig. 3-1 p. 10, Tab. 3-1 p. 11-12 — conforme |
| AP63203WU (TSOT-23-6) | 1 FB, 2 EN, 3 VIN, 4 GND, 5 SW, 6 BST | identiques | Diodes AP6320x (miroir) — conforme ; L 2,2 à 10 µH, C BST 100 nF |
| IRM-03-5 (THT) | AC/L, AC/N (5,08), NC (+25,4) ; +V, −V (5,08) à 17,78 mm | 1 AC/L, 3 AC/N, 5 NC, 16 +V, 14 −V ; géométrie identique | Mean Well IRM-03-SPEC p. 4 (vue de dessous) — conforme |
| MOC3063M (DIP-6) | 1 A, 2 K, 3 NC, 4 MT, 5 NC (substrat, ne pas relier), 6 MT | identiques | onsemi MOC3163M/D rév. 3 p. 1 — conforme. Fig. 9 : 360 Ω côté broche 6 ; **R2 330 Ω gâchette-A1 hors Fig. 9** (écart hérité du schéma B, cf. Fig. 10) |
| PC817C (DIP-4) | 1 A, 2 K, 3 E, 4 C | identiques | Sharp OP18002EN p. 2 — conforme |
| BTA16-600SW (TO-220AB isolé) | face marquée : 1 A1, 2 A2, 3 G ; languette isolée 2 500 V eff. | identiques ; indice J : empreinte debout `TO-220-3_Vertical_Lead2Staggered_P5.08mm` tournée à 270°, languette vers le bord droit, patte 2 (A2) coudée de 5,08 mm vers l'intérieur de la carte (indices H et I : couchée languette en bas) | ST BTA16 (miroir) — à confirmer sur la datasheet ST |
| KSD-01F NF 100 °C (TH1, version à fils) | contact normalement fermé, 2 bornes équivalentes | Indices H et I seulement (supprimé à l'indice J) | — |
| AO3400A (SOT-23) | G, S, D (lettres seulement chez AOS) | 1 G, 2 S, 3 D (convention SOT-23) | AOS rév. 3.1 p. 1 — à confirmer au montage (marquage) |
| SS14 (SMA), 1N4148W (SOD-123) | bague = cathode | K = broche 1 = pastille 1 (repère cathode KiCad) | onsemi SS19/D, Diotec — conforme |
| PESD3V3S1BA (SOD-323) | **bidirectionnelle**, 3,3 V, 35 pF typ. | Device:D_TVS (non polarisé) | Nexperia (texte indexé) — conforme |
| G2RL-1A-E 5 V | bobine 62,5 Ω, 80 mA, enclenchement ≤ 3,5 V ; isolement bobine-contact 10 mm / 10 mm | A1/A2 bobine, 13/14 contact (2 pattes chacun) | Omron G2RL p. 1-2, p. 5 (vue de dessous) — conforme |
| USB4105-GF-A (USB-C 16P) | GND A1/A12/B1/B12, VBUS A4/A9/B4/B9, CC A5/B5 | D+ A6/B6, D− A7/B7, SBU A8/B8 (norme USB-C) | GCT USB4105 rév. A3 — D+/D−/SBU à confirmer |
| Piher PT-10 H01 | 1 et 3 à 5,0 mm, curseur 2 décalé de 2,5 mm | Potentiometer_Piher_PT-10-H01 identique ; mesuré sur la carte d'origine | Piher PT-10 (miroir) — conforme |
| LED bicolore d'origine (3 pattes) | inconnu | LED_Dual_AKA : 1 A vert, 2 K commune, 3 A rouge → LED_D3.0mm-3 | **à mesurer au multimètre** avant soudure |
| Faston (radiateur.pretty) | 2 pattes, même électrode | pastilles « 1 » et « 1 » au pas de 5,08 mm | mesuré sur la carte d'origine (5,0 ± 0,1) — hypothèse |
| TR5 Littelfuse 372 + support 560 | 0,5 A (37205000001), 6,3 A (37206300001), pas 5,08 mm | Fuseholder_TR5_Littelfuse_No560_No460 | Littelfuse 372 / 560 — conforme |

## board decisions
- Layer count and triggers found: 2 couches (THT de puissance, densité moyenne, pas d'interface rapide hors USB 2.0 FS).
  Passage par 4 couches (indices E et F), retour à 2 couches à l'indice G (11/12, demande de l'utilisateur).
- Role of each copper layer: F.Cu signaux TBTS, 230 V côté secteur et plan GND côté TBTS ; B.Cu plan GND de référence
  côté TBTS (d'un seul tenant), 230 V côté secteur et quelques sauts TBTS courts (82 mm au total).
- Barrière rectiligne à y = 118 : bande de 8 mm (y = 114 à 122) sans aucun cuivre, avec PS1, U4, U5, U3 et RL1 à cheval.
- Stackup source: JLCPCB standard 1,6 mm 1 oz.

| Departure | Trigger | Reason | Mitigation | Accepted by |
|---|---|---|---|---|
| Fente d'isolement sous U3, U4, U5 seulement, pas sous PS1 | Ligne de fuite 8 mm | Sans fente, 8,03 mm seulement entre les rangées de pastilles des optos. Sous PS1 et RL1, la fuite atteint déjà 14 à 18 mm ; d'autres fentes affaibliraient la carte | Fente oblongue de 31 × 2 mm (x 119,5 à 150,5 ; y 117 à 119), débordant sous PS1 et RL1, tracée le 12/12 : **ligne de fuite 11,38 mm** mesurée par le DRC `creepage` de KiCad. Largeur 2 mm, au-dessus de la valeur X de la CEI 60664-1 (1,5 mm en degré de pollution 3) | Fente demandée par l'utilisateur le 12/12/2026 ; absence de fente sous PS1 à valider |
| Dissipateur HS1 sans pattes, surélevé de 7 mm, sans courtyard ; Q1 et HS1 descendus de 2,54 mm | Dissipateur à pattes impossible sur 60 × 130 : derrière Q1, ses pattes tombent sur AC_L, AC_LF et AC_CHAUF et ses ailettes heurtent R4, R5 et F1 ; ailleurs, il bloque les couloirs des pistes 230 V. Centré sur Q1 sans déplacement, ses ailettes heurtent le fusible F1 réel (TR5 sur son support : 12,3 mm) | Fixation par le trou d'usine, sans perçage, demandée par l'utilisateur (dissipateur coaxial avec la languette) | Tenu par la vis M3 de Q1 (trou d'usine à 13,5 mm, coaxial à 0,005 mm) et un appui isolant ; 7 mm d'air au-dessus des pistes 230 V. Q1 et HS1 descendus de 2,54 mm ; 6 segments 230 V allongés, 2 ajoutés. Contrôle 3D FreeCAD (STEP de la carte enregistrée, enveloppes pour les pièces sans modèle et pour les fusibles TR5) : aucune interpénétration, F1 à 1,55 mm | Utilisateur, 12/12/2026 (formulaires : variante E2, hauteur 38,1 mm ; puis coaxialité) — **remplacé à l'indice H** |
| Triac couché sans dissipateur, thermostat TH1 sur la languette ; R2 à 2,2 cm du triac (indice H) | Profondeur de 18 mm : HS1 (45,2 mm) et Q1 debout (≈ 23 mm ; patte centrale décalée, donc coudée sous l'épaulement) n'entrent pas. L'utilisateur ne veut aucun dissipateur | Comme il croyait sa carte d'origine (faux : elle avait une plaque en U, photos du 13/12), avec une protection thermique en plus | Q1 couché languette en bas, mêmes trous, isolant silicone sous la languette ; TH1 100 °C collé sur la partie nue de la languette, en série avec R1 (côté 230 V, aucune liaison avec l'ESP32) ; R2 remonté sous le porte-à-faux du KSD (place libre la plus proche) ; règle `r1_meme_potentiel` passée à TH / M6. Simulation sur copie puis application : DRC 0 erreur, ligne de fuite 11,38 mm, contrôle 3D sans collision | Utilisateur, 12/12/2026 (formulaires : « triac nu », seuil 100 °C, plan validé, simulation validée) |
| Trou de vis dans la languette de Q1 ; AC_LF, AC_G et AC_N déroutées ; AC_G en 0,8 mm (indice I) | Le trou de la languette tombait sur AC_LF (phase, B.Cu, 2,5 mm) et à moins de 1,5 mm d'AC_G et AC_N (F.Cu) | Rondelle et écrou métalliques au dos, vis en contact avec la languette (flottante) : aucun cuivre dessous pour qu'elles ne puissent ni ponter deux réseaux ni rayer le vernis sur une piste | Nouvelle empreinte `…_VisM3` (trou non métallisé Ø 3,5, rondelle Ø 7 dessinée au dos) ; règles `vis_q1_dos` (cuivre à 5 mm de l'axe au dos) et `vis_q1_dessus` (3 mm dessus), vérifiées sur une copie : elles signalent bien les 3 anciennes pistes ; AC_LF contourne la vis par le haut (5 mm de plus), AC_N à x = 131, AC_G à x = 138 en 0,8 mm pour garder 3 mm jusqu'aux pastilles de TH1 (courant de gâchette ≪ 1 A). Simulation sur copie puis application par Konnect : DRC 0 erreur, isolement 8,03 mm, ligne de fuite 11,38 mm, 3D sans collision | Utilisateur, 13/12/2026 (formulaire : « appliquer ») — **remplacé par l'indice J** |
| Triac debout au bord droit (indice J), vissé sur le rebord d'un bac alu en U (BAC1) ; TH1, trou de vis et règles `vis_q1_*` supprimés ; R2 au ras du triac ; AC_N, AC_A2, AC_G, AC_CHAUF déroutés | Dissipateur nécessaire (plaque d'origine perdue) ; seul bord libre de la zone 230 V : le bord droit (x 149 à 160, y 140 à 173 ; à gauche F2, RV1, CN5) | Comme l'origine : triac debout, languette sur un rebord ; c'est la surface du bac (fond 63 × 113 mm et 2 rebords) qui refroidit | Q1 en (156,74 ; 160,5) à 270°, dos de languette à x = 160 ; R2 en (157,65 ; 155,5) ; AC_N et AC_A2 en B.Cu 2,5 mm (y = 157,5 et 163,5), AC_CHAUF en F.Cu 2,5 mm à x = 146, AC_G en 0,6 à 0,8 mm avec un saut B.Cu sous AC_CHAUF, puis le long du bord droit (x = 158,9, à 0,8 mm du bord) ; 5 vias 0,8 / 0,4. Bac commençant à y = 122 (8 mm du cuivre TBTS), rebords à partir de y = 140 (loin de RL1 et PS1, 85 °C maxi). Simulation sur copie (`plan_j.json`, `sim_j.py`, copies j1 à j3) puis application : DRC 0 erreur, isolement 8,03 mm, ligne de fuite 11,38 mm, 3D sans interpénétration | Utilisateur, 13/12/2026 (formulaires : « bac », TH1 supprimé, « appliquer ») |

## placement checkpoint
| Board revision | Render, score, courtyard, connector and keepout evidence | Accepted by and when |
|---|---|---|
| Indice G (2 couches, barrière droite) | 12 déplacements (U3, U4, U5, R1, R3, RL1, D2, Q2, R13, R14, R6, R7) simulés sur copie : DRC 0 erreur, aucun chevauchement de courtyard, antenne et H1 dégagés ; aperçus `apercu-routage-G-2-couches.png`, `rendu-3D-G-dessus.png`, `rendu-3D-G-dessous.png` | Utilisateur, 11/12/2026 (formulaire) |
| Indice G + fente d'isolement (contour modifié, aucun composant déplacé) | Fente sur Edge.Cuts simulée sur copie puis tracée par Konnect ; zones inchangées ; DRC 0 erreur, 0 liaison manquante, 14 nouveaux avertissements « sérigraphie coupée par le bord » ; points de broche 1 ajoutés pour U3, U4, U5 ; aperçus régénérés | Demandée par l'utilisateur le 12/12/2026 ; résultat à valider |
| Indice G + dissipateur HS1 (ajout seul, rien déplacé) | 5 variantes simulées sur copie (DRC + contrôle 3D FreeCAD) ; HS1 ajouté au schéma puis à la carte par Konnect en (137,0 ; 152,97) à 0° ; ERC 0 ; DRC 0 erreur, 0 liaison manquante, mêmes 23 avertissements ; contrôle 3D de la carte enregistrée sans interpénétration ; rendus `rendu-3D-G-dissipateur.png`, `rendu-3D-G-profil.png` | Utilisateur, 12/12/2026 (formulaire) |
| Indice G + HS1 coaxial (Q1 en (131,96 ; 159,455), HS1 en (134,5 ; 155,51)) | Plan `plan_coax.json` simulé sur copie puis appliqué par Konnect (placement, `modify_trace`, `route_trace`, modèle 3D de Q1 relevé de 4,5 mm par la bibliothèque) ; DRC 0 erreur, 0 liaison manquante, mêmes 23 avertissements ; 223 pistes à 0/45/90°, sans T ni Y ; isolement 230 V / TBTS 8,03 mm ; coaxialité 0,005 mm ; F1 (fusible réel) à 1,55 mm | Utilisateur, 12/12/2026 (formulaire) |
| Indice G + finitions (aucun composant déplacé ; repères HS1 et H2 déplacés) | Coins arrondis R 3 mm (encoche r 1), zones GND au même contour rentré de 0,65 mm avec dégagement rond r 6,75 mm autour de H1, 54 vias GND en matrice de 5 mm, marquage 220-240 V~ sur les deux faces, modèles 3D des cosses, de PT1, PT2, RL1 et U1 ; simulé sur copie (`sim_finitions.py`) puis appliqué (kipy pour le contour, les zones et la sérigraphie ; Konnect pour les vias, les modèles et les remplissages) ; DRC 0 erreur, 0 liaison manquante, mêmes 23 avertissements ; ligne de fuite 11,38 mm ; contrôle 3D sans interpénétration ; rendus `rendu-3D-G-iso.png`, `rendu-3D-G-dessus.png`, `rendu-3D-G-dessous.png` | Demandées par l'utilisateur le 12/12/2026 (formulaires : R 3 mm, pas de 5 mm, 220-240 V~) ; résultat à valider |
| Indice H (HS1 supprimé, Q1 couché au même endroit, TH1 ajouté, R2 déplacé) | Plan `plan_triac_nu.json` simulé sur copie (`sim_triac_nu.py`, `chaine_h.py`) puis appliqué : schéma par Konnect (HS1 retiré, TH1 et libellé AC_TH, empreinte de Q1), F8 fait par l'utilisateur dans KiCad, puis Konnect (HS1 retiré de la carte, TH1 en (142,6 ; 143,5) à 180°, R2 en (134,5 ; 137), 15 pistes) et kipy (sérigraphie). Carte enregistrée : DRC 0 erreur, 0 liaison manquante, mêmes 23 avertissements, 2 écarts schéma / PCB (H1, H2) ; 228 pistes à 0/45/90°, sans T ni Y ; isolement 8,03 mm ; ligne de fuite 11,38 mm ; 3D sans collision, Q1 + KSD à 6 mm, tout sous 15,8 mm sauf U1 (19,3) ; rendus `rendu-3D-H-*.png`, `apercu-routage-H-2-couches.png` | Utilisateur, 12/12/2026 (formulaires) ; résultat à valider |
| Indice H + modèles 3D de Q1 et TH1 séparés (rien déplacé) | Le modèle du KSD passe de l'empreinte de Q1 à celle de TH1, avec ses fils jusqu'aux pastilles de TH1 (`modele_th1.py`) ; simulé sur copie (`sim_modeles_th1.py`) puis appliqué par Konnect (`set_footprint_models`, `set_footprint_metadata`, `update_footprints_from_library`). Carte enregistrée : DRC 0 erreur, 0 liaison manquante, mêmes 23 avertissements ; isolement 8,03 mm ; ligne de fuite 11,38 mm ; 3D sans collision (KSD à 0,86 mm de R2, fils à 0,97 mm de RL1) ; rendus `rendu-3D-H-triac.png`, `rendu-3D-H-TH1-dessus.png` | Utilisateur, 12/12/2026 (« appliquer ») |
| Indice I (trou de vis dans Q1, rien déplacé) | Plan `plan_vis_q1.json` simulé sur copie (`sim_vis_q1.py`, `chaine_h.py` ; copie témoin sans déroutage : 3 erreurs `hole_clearance`, une par piste, chacune avec la règle de sa face) puis appliqué par Konnect : empreinte `…_VisM3` (`create_footprint`, `set_footprint_graphics`, `set_footprint_models`), schéma (`edit_schematic_component`), carte (`update_pcb_from_schematic` en `replace`), 9 `modify_trace`, 2 `delete_trace`, 1 `route_trace`. Carte enregistrée : DRC 0 erreur, 0 liaison manquante, mêmes 23 avertissements, 2 écarts schéma / PCB (H1, H2), ERC 0 ; 227 pistes à 0/45/90°, sans T ni Y ; isolement 8,03 mm ; ligne de fuite 11,38 mm ; cuivre à 5,25 mm de l'axe de la vis au dos et 3,10 mm dessus ; 3D sans collision (tête de vis sur le KSD, rondelle sous la carte) ; aperçus `apercu-routage-I-2-couches.png`, `rendu-3D-I-vis-dessus.png`, `rendu-3D-I-vis-dessous.png` | Utilisateur, 13/12/2026 (formulaire : « appliquer ») |
| Indice J (Q1 debout au bord droit, R2 déplacé, TH1 supprimé, BAC1 ajouté) | Plan `plan_j.json` simulé sur copie (`sim_j.py`, `chaine_h.py`, copie j3) puis appliqué : bibliothèque (modèle `…_Debout` sur l'empreinte verticale, empreinte `Bac_alu_U_J`) ; schéma par Konnect (TH1 et AC_TH retirés, fil A2 → R1, empreinte de Q1, symbole BAC1) ; carte par Konnect (AC_TH et TH1 retirés ; R1 supprimée puis recréée par `update_pcb_from_schematic`, qui remplace aussi Q1, puis remise en (143,84 ; 127) à 90° ; Q1 et R2 placés ; 17 pistes supprimées, 20 ajoutées, 5 vias ; BAC1 ajouté depuis le schéma en (130 ; 150)) ; kipy pour la sérigraphie et les champs MPN et Description de R1 et BAC1. Carte enregistrée : DRC 0 erreur, 0 liaison manquante, 25 avertissements (les 23 habituels + 2 pour le contour de Q1 au bord), 2 écarts schéma / PCB (H1, H2), ERC 0 ; 230 pistes à 0/45/90°, sans T ni Y ; isolement 8,03 mm ; ligne de fuite 11,38 mm ; 3D sans interpénétration ; aperçus `apercu-routage-J-2-couches.png`, `rendu-3D-J-iso.png`, `rendu-3D-J-triac.png`, `rendu-3D-J-dessous.png` | Utilisateur, 13/12/2026 (formulaire : « appliquer ») |
| Indice K (re-routage complet pro, même placement que J) | Plan `plan_k.json` simulé sur copie (`sim_k.py`, `k4`, `controle_conventions.py` : 0 défaut contre 243 à l'indice J) puis appliqué : ancien routage supprimé et textes sérigraphie décalés hors vias par kicad-python, 29 vias (`add_via`) et 226 pistes (`route_trace`) posés par Konnect, zones remplies et carte enregistrée via `run_drc(sync_live_board=true)`. Carte enregistrée : DRC 0 erreur, 0 liaison manquante, 25 avertissements habituels, parité H1/H2 uniquement ; `controle_conventions.py` : 0 défaut (R1–R8) ; isolement 8,03 mm air / 11,38 mm fuite ; plan GND F.Cu 6 morceaux (2 606 mm²), B.Cu 2 morceaux (2 930 mm²) ; aperçu `apercu-routage-K-2-couches.png` | Utilisateur, 13/12/2026 (formulaire : « appliquer ») |

## layout physics
| Check | Verdict | Evidence or reason |
|---|---|---|
| Isolement 230 V ↔ TBTS | OK | Dans l'air : 8,03 mm toutes couches en projection ; bande y = 114 à 122 vide (contrôle par script). Ligne de fuite : 11,38 mm avec la fente (DRC `creepage` de KiCad). Règles DRC `isolement_fuite` 8 mm / `isolement_air` 6 mm sans erreur |
| Retour de masse | OK | Plan GND B.Cu d'un seul tenant (3 124 mm²), plan F.Cu en 10 morceaux reliés (2 302 mm²), 97 vias GND : 11 de retour, 32 de couture et 54 en matrice au pas de 5 mm (ADI AN-1109) ; dégagement rond autour de H1 |
| Géométrie des pistes | OK | 230 pistes à 0°, 45° ou 90°, ni T ni Y ; 131 vias hors pastilles (8 en 230 V) |
| Marquage secteur | OK | « 220-240 V~ » et symbole ISO 7010 W012 sur F.SilkS et B.SilkS, côté 230 V (texte de 2,6 et 4 mm, triangles de 9,5 et 10 mm) ; grande mention de F.SilkS déplacée en (138,5 ; 153,5) à l'indice J |
| Triac Q1 (indice J) | OK en 3D ; thermique à mesurer | Debout au bord droit, languette vissée sur le rebord du bac (pâte thermique) : puce estimée 79 à 95 °C en alu brut, 71 à 85 °C peint en noir mat (Ta 40 °C). 3D : languette au contact du rebord, R2 à 1,35 mm du bac, RL1 à 0,6 mm, PS1 à 0,7 mm, aucune interpénétration. Plus de TH1 : mesurer la température de la languette au premier essai à pleine puissance |
| Bac BAC1 (indice J) | OK sur le principe | Flottant, séparé du 230 V par la seule isolation interne du BTA (isolation principale) : inaccessible au doigt, aucun contact avec la TBTS (fond à partir de y = 122, à 8 mm du cuivre TBTS ; ne pas l'étendre sous la zone TBTS, dont les plans GND sont à 0,65 mm des bords). Feuille isolante obligatoire entre la carte et le fond (230 V sur la face arrière), pattes coupées à 1,5 mm, entretoises nylon |
| Hauteurs (18 mm disponibles) | INCOMPLETE | Dépassent les 18 mm : rebords du bac 20,5 (peuvent descendre à 18 : trou de languette à 16,5 mm), Q1 debout 19,4 (épaulements sur la carte), U1 19,3 (barrettes de 9 mm). Le triac d'origine était debout : mesurer sa hauteur et la profondeur au droit du bord droit. Sous la carte : feuille isolante et fond du bac dans les 3 à 4 mm annoncés, à mesurer |

## Indice N (15/12/2026) : corrections après revue, dimensionnement 2000 W
State: given — Source : demande de l'utilisateur du 15/12 (« c'est pour du 2000W », « Oui, corrige ») ; l'indice L et l'indice M (ESP32-C6, relais seul) ne sont pas décrits plus haut.

| Changement | Pourquoi | Preuve |
|---|---|---|
| R14 : 100 kΩ → 4,7 kΩ | GPIO23 (SDIO_DATA3) a un pull-up interne de 45 kΩ actif au reset : grille de Q2 à ≈ 2,3 V, relais fermé pendant un reset ; avec 4,7 kΩ, ≈ 0,3 V pour un seuil mini de 0,65 V | Fiche ESP32-C6 v1.6, tableaux p. 17-18 et 79, 5-4 p. 65 ; calcul, à mesurer |
| F1 : CMS 10 A rapide → CMS soudé Schurter UMT-H 3403.0285.11 (T 12,5 A), sans support. Empreinte `radiateur:Fuse_Schurter_UMT-H_5.3x16mm` créée ; 6 vias côté phase et 3 côté relais, hors des pastilles | 8,7 A à 230 V et 9,6 A à 253 V ; pouvoir de coupure 1000 A sous 250 V. Choix de l'utilisateur : fusibles CMS soudés, pas de support (un support 5×20 posé d'abord par erreur a été retiré) | Fiche Schurter UMT-H p. 2 et 4 |
| F2 : JFC2410-0500FS (rapide) → Bourns SF-2410SP050W-2 (T 500 mA, coupure 100 A) | Appel de courant de l'IRM-03 ; même empreinte | Fiche Bourns (copie distributeur) |
| Pistes 230 V : phase 5 mm, neutre 4,6 mm, sortie chauffage 3,5 mm sur les deux faces | ≤ 19 °C d'échauffement en 1 oz à 9,6 A (jusqu'à 29 °C sur les tronçons courts de 3,6 à 4 mm au droit des cosses) ; environ 3 fois moins en 2 oz | IPC-2221 (calcul) |
| +3V3 : 0,65 mm en direct vers U1 ; C12 22 µF ; C14 100 nF ajouté | 50 mΩ au lieu de 130 ; stabilité de l'AMS1117 | Calcul sur la carte enregistrée |
| C8, R21, C13, C11, D3 déplacés | Entretoises de l'écran H3, H5, H6 : plus de pastille ni de +3V3 dessous. Entretoises en nylon obligatoires | Script de mesure |
| U1 : WROOM-1U-N8 (antenne FPC sur connecteur IPEX) partout | Choix de l'utilisateur ; le schéma et la nomenclature de l'indice M disaient encore WROOM-1 (C5366877) | C18212191 ; stock JLCPCB à 0 le 15/12, à vérifier |
| `.kicad_dru` : isolement étendu à tout réseau nommé hors MAINS ; règles U3, R1, J2 retirées ; chevauchement J5 / H3 ignoré | `/EN` et `/GPIO8` n'étaient pas contrôlés | DRC |

Contrôles sur la carte enregistrée : ERC 0 ; DRC 0 erreur, 0 liaison manquante ; isolement 8,03 mm dans l'air, 12,85 mm de ligne de fuite ; phase / neutre ≥ 2,9 mm ;
sérigraphie : 0 texte sur pastille ou via, repères horizontaux 0,85 / 0,15. Règles de routage : 0 écart sur les pistes posées à l'indice N, 129 écarts, presque tous hérités de l'indice M (surtout micro-segments, sorties diagonales, vias proches des CMS).
Écart accepté : le +3V3 arrive sur la broche 2 de U1 avant C14 (à 2 mm), car EN et MODE barrent l'autre côté.

## Indice O (16/12/2026) : conformité aux règles de l'agent `pcb-designer` (196 écarts → 4)
State: given — Source : demande de l'utilisateur du 16/12 (« conforme-toi et corrige 12 écarts à corriger et 184 mineurs ») ; choix « Konnect, segment par segment » pour poser le routage ; exception R25 de J1 acceptée.

| Changement | Pourquoi | Preuve |
|---|---|---|
| J5 (écran en portrait) retiré du schéma (avec #PWR021, #PWR048 et 6 étiquettes) et de la carte | Choix de l'utilisateur : J6 (paysage) seul ; libère la colonne à l'ouest de U1 | ERC 0 / 0 |
| D5 USBLC6-2SC6 (C2827654) au ras de J1, D6 PESD3V3S1BA (C7472904, bidirectionnelle) au ras de J4 | R16 : ESD au connecteur | `controle_pcb.py` R16 OK |
| 17 pièces déplacées (D4, D5, D6, C8, C13, R6, R7, R11, R21 à R26, SW1, SW2, FID2) | Topologies R27 (sensibles / relais), R15 (découplage), R16 | `set_component_placements` |
| Routage TBTS refait : 448 pistes et 171 vias (dont 86 vias de couture GND), trou dans GND_TBTS_F au droit de J2.2 | R1 à R21 de `controle_pcb.py` | Simulation `sim-indiceO37` (routeur A* + tracés manuels), puis carte identique au nm près |
| 230 V : /AC_LPS redessiné à x = 103,545 (sorties de F2.2 et RV1.1), via /AC_LF décalée en (110,45 ; 143,5), micro-segment /AC_N supprimé | R1, R3, R5, R6 | Même DRC, isolement inchangé (8,03 mm) |
| Sérigraphie : 19 repères recalés (0,85 / 0,15, horizontaux), RST et BOOT au-dessus de SW1 et SW2, texte LCD-P supprimé | R8 | `controle_pcb.py` R8 OK |

Méthode : ancien routage supprimé par kicad-python (une transaction) ; pièces, vias et pistes posées par Konnect
(`set_component_placements`, 171 `add_via`, 443 `route_trace`). 5 diagonales refusées à tort par `route_trace` (pastille
ronde assimilée à son carré : TP2.1, PT1.3, J3.2, J4.2) posées par `route_trace` sur un tronçon de 0,2 mm puis
`modify_trace` à la géométrie validée. Trou de zone et sérigraphie par kicad-python (exceptions autorisées).

Contrôles sur la carte enregistrée : ERC 0 ; DRC 0 erreur, 0 liaison manquante, 36 avertissements (22 sérigraphie
coupée par le bord, 6 empreintes différentes de la bibliothèque, 6 champs : LCSC absent de D5, D6, F1 et fiche technique
vide de J1, U1, U2, 2 empreintes sans symbole H1, H2) ; `controle_pcb.py` : 4 écarts, tous R25 sur J1 (exception) ;
`validate_for_manufacturing` (JLCPCB) : READY. Paquet de fabrication `production-indice-O/` ; aperçus
`rendu-O-dessus.png`, `rendu-O-dessous.png`. Cartouche du PCB encore à « Indice N » (Konnect ne l'édite pas).

## Indice O, révision du 16/12 à 18 h : plus aucun angle droit (49 → 0)
State: given — Source : remarque de l'utilisateur du 16/12 (« il y a plein d'angles droits sur les pistes ») ; ses
déplacements de R11 et R25 (carte enregistrée à 16 h 21) gardés (formulaire « garder ») ; décalages de R11 et C13 et
creux USB approuvés (formulaire du 16/12, options recommandées).

| Changement | Pourquoi | Preuve |
|---|---|---|
| 49 coudes à 90° (R4) remplacés par des coudes à 45° ; sur +3V3, deux branches en T sur le tronc de 0,8 mm (U2.2 en x = 141, C12 en y = 93,3) ; /EN : branche en Y sous R21.2 vers SW1.2 | R4 (coudes à 135°) | `controle_pcb.py` : R4 vide |
| Zones de R11 et R25 (déplacés par l'utilisateur) : pistes et vias sans micro-segment ; repère R25 horizontal en (102,15 ; 82,0) | R1, R3, R5, R6, R8 | 0 écart sur ces pièces |
| R11 décalé de 0,55 mm vers la droite (158,0 ; 58,25) : PT2.3 descend tout droit sur R11.2 | R1, R3 (sortie droite de PT2.3) | Formulaire du 16/12 |
| C13 décalé de 0,15 mm vers la droite (118,55 ; 61,55) : chanfrein sur la masse C14.2-C13.2 | R4, R3, R6 (sinon infaisable) | Formulaire du 16/12 |
| USB : cavalier A7-B7 en U chanfreiné (x = 105,56) ; antenne B6 vers D5.3 avec un creux de 0,3 mm pour arriver à 45° | R4 ; R19 : D+/D− 0,98 mm (maxi 1,27) | Formulaire du 16/12 |
| /AC_LF : coude au droit de la via (134,5 ; 136) chanfreiné en 4,8 mm jusqu'à la via (136,1 ; 136), doublage B à partir de cette via | R4 ; R22 : 16 °C à 9,6 A | Rien d'autre à moins de 4,5 mm |
| Deux vias de couture GND en (116,0 ; 57,7) et (156,55 ; 61,9) | R18 | 0,0 % du plan à plus de 4,3 mm d'une couture |
| /RELAIS : piste R13.1-via redressée (12,5 µm d'inclinaison) ; 16 coordonnées calées sur la grille de 0,5 µm | Angles exacts à 0, 45 ou 90° | Toutes les pistes à 0, 45 ou 90° |

Méthode : simulation sur copie (`G:\Outils-KiCad\sim-angles3`), puis transfert. 126 pistes et 3 vias retirées par
kicad-python (une transaction) ; R11 et C13 déplacés par `set_component_placements`, 5 `add_via`, 132 `route_trace`
(aucun refus), repère R25 par kicad-python. Carte réelle identique à la simulation (521 pistes, 196 vias, 209 pastilles).

Contrôles sur la carte enregistrée (17 h 56) : DRC 0 erreur, 0 liaison manquante, 36 avertissements (les mêmes) ;
`controle_pcb.py` : 4 écarts, tous R25 sur J1 (exception) ; `validate_for_manufacturing` (JLCPCB) : READY. Paquet
`production-indice-O/` régénéré (Gerber relus avec gerbonara ; CPL : seuls C13, R11 et R25 changent ; BOM inchangées).

## V001 et V002 (17/12/2026) : versions sauvegardées, puis corrections de la version de l'utilisateur
State: given — Source : demande de l'utilisateur du 17/12 (« sauvegarde ma version sous V001 et corrige tout ce que
tu as relevé sous la version V002 ») ; base de V002 choisie par formulaire (routage conforme de 17 h 56 et ses
placements de V001) ; transfert par kicad-python, en un seul commit, choisi par formulaire.

- **V001** (`V001/`) : copie exacte du projet enregistré à 05 h 53 (routage refait par l'utilisateur, matrice GND du
  plugin Via Stitching au pas de 2 mm). DRC 0 erreur, mais 185 écarts au contrôleur. À ouvrir sans le modifier.
- **V002** (carte de travail `radiateur-acova.kicad_pcb`, instantané `V002/`) :

| Changement | Pourquoi | Preuve |
|---|---|---|
| Placements de V001 repris : C7 et R10 inversés, C11, C13, C14, R22, R23, R24, R26, FID2 | Choix de l'utilisateur | Diff carte / simulation : 0 |
| C14 (118,25 ; 58,765) et C13 (118,25 ; 60,75) descendus de 0,2 mm ; R23 (117,1 ; 77,15) remonté de 0,1 mm | R1 : U1.2 → C14.1 et D5.4 → R23.1 en ligne droite | R1, R3 : 0 écart |
| +3V3 U1.2 → C14 → C11 → R10 → R26 sans via ; /MODE : PT1 → C7 en F, PT1 → U1.27 en B par le bas de PT1 ; PT1.3 → R10 en F | Nouvelles places de C7, R10, R26 | R17 et R24 (H5) conformes |
| /EN : U1.3 et C13.1 en T, via en (119,2 ; 62,65) | R4 (pas d'angle aigu), R3 | R4 vide |
| USB : D5.6 → R22 par le haut, R22 → U1.13 par la gauche ; D5.4 → R23 en ligne droite, R23 → U1.14 par un détour d'égalisation | R19 (D− rallongé par la place de R22) | D+ = D− = 22,9 mm |
| /LCD_CS : sortie à droite de U1.11, via en (123,6 ; 72,4) | R17 : D− n'a plus deux pistes B en dessous | R17 vide |
| CC1 J1.A5 → R24.1 sous J1 ; /GPIO8 au centre de R26.2 | Nouvelles places de R24, R26 | R1 |
| Matrice GND : grille de 2 mm d'origine (101 ; 51) (celle du plugin), vias anciennes remises à ≥ 0,975 mm de la grille, compléments R18 et une via d'îlot en (118,75 ; 71,85) : 311 vias GND | R18, R21, R14, R17 ; R5, R8, R10, R24 respectées | 0,0 % du plan à plus de 4,3 mm d'une couture |
| Repères de V001 repris (J1, D3, D5, D6, PT2, R15, R20, R25, R6, TP2, TBTS des deux faces), sauf TP3 | Choix de l'utilisateur ; TP3 tombait sur une via | R8 vide |

Méthode : simulation sur copie (`G:\Outils-KiCad\sim-v002`, scripts de session `corrections_v002.py`, `textes_v002.py`,
`retirer_coutures.py`, `restaurer_coutures.py`, `matrice_gnd.py`), puis transfert sur la carte ouverte : 262 pistes et
244 vias retirées, 348 pistes et 181 vias créées par kicad-python en un seul commit ; C13, C14, R23 par
`set_component_placements` ; repère TP3 par kicad-python ; `refill_zones` et `run_drc(sync_live_board)` par Konnect.
Carte réelle identique à la simulation au nm près (512 pistes, 385 vias).

Contrôles sur la carte enregistrée (18 h 40) : DRC 0 erreur, 0 liaison manquante, 36 avertissements (les mêmes) ;
`controle_pcb.py` : 4 écarts, tous R25 sur J1 (exception) ; `validate_for_manufacturing` (JLCPCB) : READY. Paquet
`production-V002/` (Gerber relus avec gerbonara ; CPL : seules C7, C11, C13, R10, R22, R23, R24 et R26 changent ;
BOM identiques à l'indice O). `production-indice-O/` est périmé.

Soir du 17/12 (choix de l'utilisateur) : le dossier `V002/` devient le projet de travail. L'utilisateur y a repris le
routage (enregistré à 21 h 41) : DRC 0 erreur, 28 écarts au contrôleur (24 nouveaux).
`radiateur-acova.kicad_pcb` (dossier principal) et `production-V002/` restent à l'état de 18 h 40.

## V002 corrigée (18/12/2026, 09 h 40)
State: given — Source : demande de l'utilisateur du 17/12 (« corrige toi même », puis « check drc ») ; son routage
du 17/12 au soir est gardé, seuls les écarts sont corrigés.

| Écart | Correction | Preuve |
|---|---|---|
| R24 : /UART_TX sous l'entretoise H4 (2,39 mm) | Diagonale remontée de 0,25 mm, de (145,1 ; 81,8) à (151,4 ; 88,1) | R24 vide |
| R27 : /EN à 2,7 mm de /RELAIS | /EN refait : face arrière jusqu'à la via (118 ; 90) ; face avant à y = 92, puis diagonale jusqu'à la via (135,9 ; 100,35) ; face arrière jusqu'à la via (138,15 ; 100,35) ; face avant entre C2 et SW2 (y = 102,85) jusqu'au nœud (143,83 ; 102,42) de R21.2. Le routeur A* n'a pas trouvé de chemin : tracé fait à la main | R27 vide, R17 vide |
| R26 : /FP_M sur /RELAIS, /FP_P sur /LCD_BLK | /LCD_BLK et /RELAIS (face arrière) décalés de 0,3 mm vers la droite ; via /RELAIS en (142,3 ; 67,4), via GND voisine en (142,95 ; 70) | R26 vide |
| R5, R2, R4 : via +3V3 entre R7 et R6, piste en double sur R6.1 | R6.1 descend vers une via en (135,6 ; 108,85), reliée en face arrière à la piste +3V3 ; repère R6 en (135,6 ; 109,9) | R5, R2, R4 vides |
| R5, R6, R4 : vias GND de U4.3 et U5.3 | Une seule via, en (132,2 ; 111,6), reliée à U5.3 ; U4.3 dans le plan | R5, R6 vides |
| R1, R6 : Net-(D1-A) décentré sur D1.2 | D1 remonté de 0,16 mm (129,5 ; 106,84) : une seule piste droite de PS1.16 à D1.2 ; +5V de D1.1 recalé | R1 vide |
| R6 : Net-(Q2-G), /LCD_RES | Une piste droite R13.2 → R14.1 ; /LCD_RES depuis le centre de U1.19, via en (140,35 ; 68,925) | R6 vide |
| R3 : R6.2 (/FP_P), J2.6 (/BOOT) | Sorties allongées à 0,95 et 1,1 mm | R3 vide |
| R18, R21 | Vias de couture en (135 ; 85,5), (143,25 ; 88,75), (151 ; 81,25) et (158,75 ; 85) ; vias GND (148,25 ; 84,15) et (152,25 ; 83,43) retirées (îlot) | 0,0 % du plan à plus de 4,3 mm d'une couture |
| R8 (créé par la via /EN) | Repère C2 en (137,2 ; 101,6) | R8 vide |

Méthode : copie `G:\Outils-KiCad\sim-fix` (scripts de session `corriger_v002u.py`, `matrice_gnd.py`), puis transfert
sur la carte ouverte : 42 pistes et 10 vias retirées, 41 pistes et 13 vias créées par kicad-python en un seul commit ;
D1 par `set_component_placements` ; repères C2 et R6 par kicad-python ; `refill_zones` et `run_drc(sync_live_board)`
par Konnect. Carte enregistrée identique à la copie au nm près (480 pistes, 375 vias, dont 313 GND).

Contrôles sur la carte enregistrée : DRC 0 erreur, 0 liaison manquante, 36 avertissements (les mêmes : 22
`silk_edge_clearance`, 6 `lib_footprint_mismatch`, 8 de parité schéma) ; `controle_pcb.py` : 4 écarts, tous R25 sur J1
(exception).

## V002 finale et production (18/12/2026, 13 h 06)
State: given — Source : retouches de l'utilisateur enregistrées à 10 h 26 ; formulaire du 18/12 (« corrige-les » pour
les 2 écarts, « recommandé » pour les positions du CPL).

Retouches de 10 h 26 : +3V3 vers J3 redressé, coin de /LCD_SCL, creux de D+ supprimé, via VBUS de J1 en
(109,33 ; 78,9). DRC 0 erreur, mais 2 nouveaux écarts au contrôleur, corrigés par Konnect :

| Écart | Correction | Preuve |
|---|---|---|
| R6 : segment +3V3 de 0,14 mm en (151,1 ; 85,9) | Via +3V3 en (151,2 ; 86,0), dans l'axe de J3.1, au bout de la diagonale arrière venant de (146,8 ; 81,6) ; micro-segment supprimé | R6 vide |
| R10 : via VBUS (109,33 ; 78,9) à 0,21 mm de la via GND (108,6 ; 79,25) | Via GND en (108,6 ; 79,6) : sortie droite de J1.A12/B1 jusqu'à (108,25 ; 79,25), puis raccord à 45° ; 0,41 mm bord à bord | R10 vide |

Carte enregistrée à 13 h 06 (SHA-256 `bdaa9b0295a2fcd3…505a84fc7a7968d2`), identique au nm près à la copie validée
`G:\Outils-KiCad\sim-1026` (supprimée depuis) : 478 pistes, 375 vias. DRC 0 erreur, 0 liaison manquante, 36 avertissements connus ;
`controle_pcb.py` : 4 écarts (R25 J1, exception) ; `validate_for_manufacturing` (JLCPCB) : READY.

Production `production-V002/` refaite dans un dossier neuf, puis copiée (empreintes SHA-256 vérifiées) :
- Gerber par Konnect `export_gerber`, F.Paste comprise. Fichier de travail : 2 couches, 1,6 mm, 35 µm, vernis blanc.
  443 trous, dont 435 métallisés. Rendu gerbonara cohérent ;
- PDF du schéma (Konnect) et de la face avant à l'échelle 1 (kicad-cli) ;
- BOM et CPL : 40 repères, 26 références LCSC. Le CPL change sur trois lignes :
  - D1 : Mid Y −106,84 ;
  - U2 : Mid X 142,5, corps centré. L'écart maximal sur ses pastilles passe de 0,36 à 0,18 mm ;
  - J1 : Mid X 104,414. Les ergots et les pattes de blindage tombent dans leurs trous à 0,15 mm près, que JLCPCB
    prenne l'origine de l'empreinte ou le centre des pastilles.
- Orientation : les 40 empreintes LCSC, placées selon le CPL, tombent sur leurs pastilles. Écart maximal de 0,235 mm,
  sur U4 et U5, dont l'empreinte KiCad est élargie pour l'isolement.
- Fonction des broches vérifiée sur LCSC : diodes, Q2, U2, D5, J1, optocoupleurs (C109227 = LTV-817S, brochage du
  PC817).

Reste avant paiement : l'aperçu de placement JLCPCB (tableau dans `production-V002/A-LIRE.md`) et le stock de D5 et D6.

## Trous des entretoises et documentation KiBot (18/12/2026)
State: given (trous, noms) / hypothesis (finition, Tg) — Source : formulaire du 18/12 (« ce sont uniquement des trous de
perçage pour entretoise en plastique », « pas de pièce », pas de GND ; noms : « un nom de projet style professionnel et
vendeur », société E-media, conception Tevaï THIBAUDET).

- H1 (Ø 6) et H3 à H6 (Ø 2,2, entretoises nylon de l'écran) restent de simples trous non métallisés, sans pastille.
  Vernis ouvert au diamètre du trou + 0,1 mm, cuivre GND à 0,25 mm du bord sous le vernis. Aucune modification.
- Documentation générée avec KiBot 1.9.1 et le modèle KDT_Hierarchical_KiBot, sur une copie adaptée : `KiBot-V002/`
  (voir son `A-LIRE.md`), régénérée par `outils/kibot/generer_kibot.ps1`. Projet **OléoPilot**, carte **OléoPilot C6**.
- Notes de fabrication écrites dans les PDF (à confirmer à la commande) : **HASL sans plomb**, FR-4 **Tg 130 °C
  minimum**, IPC-6012 classe 2, fente d'isolement à ne pas combler.

## Schéma V002 refait par fonctions (18/12/2026)
State: decided — Source : demande de l'utilisateur du 18/12 (« séparer par fonction et métier dans des cases, ajoute
des commentaires si besoin »). Netlist inchangée : présentation seulement.

Les cadres sont des symboles de `radiateur.kicad_sym` (`CADRE_<l>x<h>`, repères `#CADRE1` à `#CADRE13`), avec les
barrières `BARRIERE_ISOLEMENT_60` (`#BARR1` à 3) et les pictogrammes `DANGER_ELECTRIQUE` (`#DANGER1` à 4) : le « # »
les exclut de la netlist, de la BOM et de la parité PCB. Métiers : secteur 230 V~, alimentations, numérique,
interface, capteurs, programmation et tests.

| Sheet | Page size | Block | Members | Nets in | Nets out | Power | Flow position |
|---|---|---|---|---|---|---|---|
| radiateur-acova.kicad_sch | A3 | 1 Entrée secteur | CN2, CN5, F1 | — | AC_LF, AC_N | — | haut gauche |
| | | 2 Alimentation isolée 5 V | F2, RV1, PS1, D1, C1, C2 | AC_LF, AC_N | — | +5V, GND | haut, 2e |
| | | 3 Commande de chauffe | RL1, CN3, CN4, Q2, R13, R14, D2 | AC_LF, AC_N, RELAIS | — | +5V, GND | haut, 3e |
| | | 4 Entrée fil pilote | CN1, R4, R5, U4, U5, R6, R7 | AC_N | FP_P, FP_M | +3V3, GND | haut droite |
| | | 5 Régulation 3,3 V | U2, C12 | — | — | +5V, +3V3, GND | milieu gauche |
| | | 6 Microcontrôleur ESP32-C6 | U1, C11, C14, R21, C13, SW1, SW2, R26 | toutes les entrées | toutes les commandes | +3V3, GND | centre |
| | | 7 Interface utilisateur | PT1, PT2, R10, R11, C7, C8, LD1, R15, R16 | LED_V, LED_R | MODE, TEMP | +3V3, GND | milieu, 3e |
| | | 8 Écran LCD | J6 | LCD_SCL, LCD_SDA, LCD_RES, LCD_DC, LCD_CS, LCD_BLK | — | +3V3, GND | milieu, 4e |
| | | Affectation des GPIO | tableau (24 lignes) | — | — | — | milieu droite |
| | | 9 Sondes de température | J3, R8, R20, D4, J4, R9, C6, D6 | — | SONDE, CTN | +3V3, GND | bas gauche |
| | | 10 USB-C | J1, D5, R22, R23, R24, R25, D3 | — | USB_DN, USB_DP | +5V, GND | bas, 2e |
| | | 11 Programmation et tests | J2, TP1, TP2, TP3 | UART_TX, UART_RX, EN, BOOT | — | +3V3, GND | bas, 3e |
| | | Notes générales | texte | — | — | — | bas droite |

Acceptance report (18/12/2026) :
```
Sheet: radiateur-acova.kicad_sch — page A3, 420 × 297 mm ; 13 cadres, les 62 composants dans leur cadre
Overlaps: 5 « symbole d'alimentation posé sur l'extrémité d'une broche », voulus ; le reste = graphismes (cadres, tableaux)
Page boundary: inside (cadres de x 15,24 à 406,4 et de y 31,75 à 281,94 mm)
Render: PDF et PNG inspectés : titres, étiquettes, champs, notes, tableaux. Les pictogrammes de danger sont sous les
  bandeaux de titre : le tracé PDF de KiCad suit l'ordre spatial et un bandeau plein masquait le symbole tracé avant lui
Netlist: identique à l'avant (52 réseaux, 62 composants, mêmes noms) ; ERC 0 erreur, 0 avertissement ;
  DRC avec parité sur la carte V002 : 0 liaison manquante, 8 écarts connus (déjà présents avant)
Verdict: ACCEPTED
```
Sauvegarde : `V002/radiateur-acova-backups/schema-avant-refonte-2026-12-18.zip`. Cartouche du schéma vide (aucun outil
Konnect) : à remplir dans KiCad.

## Mise en service, photos 3D et achats (18/12/2026)
State: decided (documents) / hypothesis (prix, écran) — Source : demande de l'utilisateur du 18/12 (« liste de check
de bring up », « photos avec et sans écran et sans antenne », « la BOM et où acheter le matériel avec prix »).

- Mise en service : `Mise-en-service-V002.md` (8 étapes à cocher, fiche de résultats).
- Photos 3D : page « Photos 3D (sans antenne) » du PDF d'assemblage KiBot (dessus et 3/4, avec et sans écran).
- Achats : `achats-V002/` (fiche et classeur à formules), généré par `outils/achats/generer_achats.py`. Budget TTC
  (vernis blanc) avant optimisation : façon A, JLCPCB monte les CMS : 203,17 € pour 1 carte, 249,92 € pour 2 ; façon B,
  montage maison avec toute l'électronique chez Mouser : 137,00 € et 169,08 € (voir la section suivante pour la
  version optimisée et la douane de 2026).
- Montage maison : remplaçants Mouser de même boîtier et même brochage, non reportés dans le schéma (références
  JLCPCB conservées) : J1 GCT USB4105-GF-A (±0,05 mm de l'empreinte HRO), U2 TLV1117LV33DCYR, Q2 PJA3400,
  D4 et D6 CDSOD323-T03C, C12 GRM21BR61E226ME44L.
- **Vernis** : blanc + HASL sans plomb ⇒ JLCPCB n'offre que l'assemblage Standard (118,02 € TTC contre 50,85 € en
  Economic). Choix de l'utilisateur, formulaire puis message du 18/12 (« non blanc en fait ») : **blanc, Standard**.
- **Écran** : le modèle 3D et les trous H3 à H6 (32 × 25 mm) visent un module générique 1,47" ST7789V3 à 8 broches au
  pas de 2,54, dans l'ordre de J6 (GND, VCC, SCL, SDA, RES, DC, CS, BLK). Le Waveshare 22224 ne convient pas
  (connecteur PH2.0, 22 × 38,5 mm). INCOMPLETE : entraxe des trous du module acheté à vérifier.

## Optimisation de la nomenclature (18/12/2026, soir)
State: decided (sonde, fournisseurs) / hypothesis (prix, stocks) — Source : demande de l'utilisateur du 18/12
(« optimiser la BOM… le relais coûte cher et le fusible aussi, l'antenne sur AliExpress, la sonde J3 une PT100 ou un
truc du genre, PS1 une version moins chère ») ; formulaire : sonde « ctn ».

- **Sonde J3 = CTN 10 kΩ** (TEWA TT02-10KC3, IP68, B = 3977, 1,5 m), entre J3.2 et J3.3, J3.1 libre. Une PT100
  donnerait 0,26 mV/°C sur ce montage : il faudrait un MAX31865 (modification de la carte). Contrôle de l'ADC : l'ESP32-C6
  mesure de 0 à 3 300 mV à 12 dB (±40 mV, fiche technique) ; avec R8 = 4,7 kΩ vers 3,3 V, J3.2 vaut 2,90 V à 0 °C,
  2,40 V à 20 °C et 1,14 V à 40 °C (≈ 30 mV/°C) : **R8 inchangée**, rien à modifier sur la carte.
- **Relais** : Hongfa HF115F/005-1HS3(A) vérifié sur la fiche technique : même boîtier (29 × 12,7 × 15,7), isolement
  renforcé VDE 0700/0631, 5 kV, 10 mm de ligne de fuite, UL/VDE/CQC, bobine 400 mW ; grille 7,56 × 20,16 × 5,04 mm
  (empreinte G2RL : 7,5 × 20 × 5) : écart ≤ 0,1 mm une fois centré, pattes 0,5 × 0,8 mm dans des trous de 1,3 mm
  (coin à 0,573 mm du centre pour un rayon de 0,65 mm). Compatible, mais seul gain ≈ 0,5 € : Omron conservé (TME).
- **PS1** : Mean Well IRM-03-5 conservé, acheté chez TME (4,80 € HT). Hi-Link HLK-PM01 écarté : brochage différent
  (entrées à 5 mm, sorties à 15,4 mm, 29,4 mm de long) et pas d'homologation de sécurité fiable.
- **Fusibles** : F1 (Schurter 3403.0285.11) et F2 (Bourns SF-2410SP050W-2) introuvables au détail ailleurs que chez
  Mouser et DigiKey (TME : F1 attendu le 15/01/2027, F2 retiré ; Farnell : F1 par 500). Les remplacer obligerait à
  changer les empreintes (nouvelle version de la carte).
- **Douane UE 2026** : colis de Chine = 3 € de droit par catégorie de produit (1/7/2026) + 2 € de frais de dossier UE
  par ligne (1/11/2026). Un kit de composants LCSC paierait ≈ 50 € : abandonné ; antenne et sonde AliExpress non plus
  rentables. TME (Pologne) : 7,08 € TTC de port, sans douane, vente aux particuliers.
- **Façon C retenue (montage maison)** : PCB nus JLCPCB + tout chez TME + F1 et F2 chez Mouser + écran AliExpress :
  112,53 € pour 1 carte, 157,75 € pour 2 (façon B, tout Mouser : 139,00 € et 171,08 €). Remplaçants chez TME (même
  boîtier, même brochage, schéma inchangé) : J1 GCT USB4105-GF-A, U2 TLV1117LV33DCYR, D4 et D6 CDSOD323-T03C,
  D5 USBLC6-2SC6Y (version automobile), C12 22 µF 10 V CL21A226MPQNNNE ; Q2 = vrai AO3400A. TP1 à TP3 et J2 facultatifs.
