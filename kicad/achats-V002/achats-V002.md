# Achats — carte OléoPilot C6, V002

Prix relevés le 18/12/2026, **indicatifs** (à confirmer au panier) ; 1 $ = 0,93423 € (BCE), TVA 20 %.
Le classeur [achats-V002.xlsx](achats-V002.xlsx) reprend tout avec des formules : changer un prix ou une
quantité met les totaux à jour. Nomenclature technique : [BOM-V002.csv](../production-V002/BOM-V002.csv).

## 1. Budget (€ TTC, vernis blanc)

JLCPCB livre toujours **5 PCB**. « 1 carte » = un jeu de pièces ; « 2 cartes » = deux jeux.

| Façon de faire | 1 carte | 2 cartes | Par carte (2 cartes) |
|---|---:|---:|---:|
| **C. Montage maison : tout chez TME, sauf F1 et F2 chez Mouser (recommandée)** | **112,53 €** | **157,75 €** | **78,88 €** |
| B. Montage maison : tout chez Mouser, PS1 chez Reichelt (calcul précédent) | 139,00 € | 171,08 € | 85,54 € |
| A'. JLCPCB pose les 40 CMS, le reste chez TME (+ F1 et F2 chez Mouser) | 199,04 € | 233,87 € | 116,94 € |
| A. JLCPCB pose les 40 CMS, le reste chez Mouser et Reichelt (calcul précédent) | 205,17 € | 251,92 € | 125,96 € |

La façon C économise **26,47 €** (1 carte) et **13,33 €** (2 cartes) par rapport à la façon B. Pour comparaison, le boîtier Acova 895440 d'origine coûte ≈ 281,00 €.
Les douanes de 2026 sont comptées partout (§ 5). Le port Mouser sous 75 € est estimé à 24 € TTC.

## 2. Ce qui change (optimisation du 18/12)

| Pièce | Avant | Maintenant | Pourquoi |
|---|---|---|---|
| Fournisseur principal | Mouser (port 24 € sous 75 €) + Reichelt pour PS1 (port 7,90 €) | **TME** (Pologne) : port 7,08 € TTC jusqu'à 15 kg, sans douane, vente aux particuliers | Un seul colis européen ; prix proches de Mouser |
| Relais RL1 | Omron G2RL-1A-E, 2,99 € HT (Mouser) | Omron G2RL-1A-E, 3,30 € HT (TME, 36 en stock) | Déjà le prix plancher d'un 16 A homologué. Équivalent vérifié : **Hongfa HF115F/005-1HS3A** (≈ 0,5 € de moins), voir ci-dessous |
| Fusibles F1, F2 | Mouser | Mouser (inchangé) | Introuvables ailleurs au détail : TME n'a plus F2 et attend F1 le 15/01/2027 ; Farnell vend F1 par 500. Ils coûtent 3,67 € HT ; c'est le port Mouser (≈ 24 €) qui pèse |
| Antenne | TE Linx ANT-2.4-FPC-SH50UF, 4,32 € HT | **Quectel YF0026AA**, 0,91 € HT (TME) | AliExpress n'est plus moins cher : 5,29 € les 2 + 5 € de frais UE |
| Sonde J3 | DS18B20 DFRobot, 5,93 € HT | **CTN 10 kΩ TEWA, étanche IP68, B = 3977, câble de 1,5 m**, 4,81 € HT (TME) | Ton choix. AliExpress : 0,23 € + 3,67 € de port + 5 € de frais UE ≈ 8,90 € |
| PS1 | Mean Well IRM-03-5, Reichelt 6,25 € TTC + port 7,90 € | Même module chez TME : 4,80 € HT (5,76 € TTC), même colis | Hi-Link HLK-PM01 (≈ 2,65 €) écarté : brochage différent et aucune homologation fiable |
| CMS | Mouser, avec 5 remplaçants | TME : vrai AO3400A, USBLC6-2SC6**Y** (version automobile), C12 22 µF **10 V** | Le 22 µF 25 V n'est plus vendu ; 10 V suffit sur le 3,3 V |
| Entretoises et vis | Essentra, 4,68 € HT par carte (Mouser) | FIX&FASTEN et Dremec, 2,90 € HT par 10 (TME) | Moins cher, et de quoi faire deux cartes |
| Flux | Chip Quik SMD291NL, 9,86 € HT | AG Termopasty, gel 1,5 g, 2,79 € HT (TME) | Suffisant pour 2 cartes |
| TP1 à TP3, J2 | Achetés | **Facultatifs**, non comptés | Une boucle de fil dans le trou de TP suffit pour la pince de masse ; J2 ne sert que si l'USB-C ne programme pas |

**Relais Hongfa HF115F/005-1HS3A, vérifié sur sa fiche technique :**

- même boîtier que l'Omron (29 × 12,7 × 15,7 mm), bobine de 400 mW au lieu de 530 mW ;
- isolement renforcé VDE 0700 / 0631, 5 kV entre bobine et contacts, 10 mm de ligne de fuite, UL et VDE ;
- grille de 7,56 × 20,16 × 5,04 mm au lieu de 7,5 × 20 × 5 mm : une fois centré, l'écart est d'au plus 0,1 mm,
  et ses pattes de 0,5 × 0,8 mm entrent dans les trous de 1,3 mm (marge ≈ 0,04 mm au plus juste) ;
- prendre le suffixe **A** (contacts AgSnO₂, sans cadmium) plutôt que -1HS3 (AgCdO) ;
- LCSC (C81373, 2,32 $) : à éviter seul, les frais UE (≈ 5 €) annulent le gain ; TME vend un « HF115F-I » dont le
  suffixe n'est pas vérifié.

**Sonde CTN sur J3 :** les 2 fils vont sur J3.2 et J3.3, J3.1 reste libre. La résistance de rappel R8 (4,7 kΩ) ne
change pas : l'ESP32-C6 mesure de 0 à 3,3 V (atténuation de 12 dB, ±40 mV) et la tension sur J3.2 va de 2,90 V à
0 °C à 1,14 V à 40 °C (2,40 V à 20 °C). Dans le firmware : CTN de 10 kΩ, B = 3977, rappel de 4,7 kΩ vers 3,3 V.

## 3. Commande recommandée : façon C, montage maison

### 3.1 TME (38,93 € HT pour 1 carte, 71,28 € HT pour 2 ; port 7,08 € TTC)

Prix € HT au palier de la quantité achetée ; minimums et multiples de TME compris.

| Repères | Qté 1 / 2 cartes | Désignation | Référence | Symbole TME | PU HT | Stock | À savoir |
|---|---:|---|---|---|---:|---:|---|
| C2, C11 | 2 / 4 | Condensateur céramique 10 µF 25 V X5R 0805 | [Samsung CL21A106KAYNNNE](https://www.tme.eu/fr/details/cl21a106kaynnne/condensateurs-mlcc-smd/samsung/) | CL21A106KAYNNNE | 0,320 € | 74621 |  |
| C6, C7, C8, C14 | 4 / 10 | Condensateur céramique 100 nF 50 V X7R 0805 | [Yageo CC0805KRX7R9BB104](https://www.tme.eu/fr/details/cc0805krx7r9bb104/condensateurs-mlcc-smd/yageo/) | CC0805KRX7R9BB104 | 0,119 € | 1285977 |  |
| C12 | 1 / 2 | Condensateur céramique 22 µF 10 V X5R 0805 (sortie 3,3 V) | [Samsung CL21A226MPQNNNE](https://www.tme.eu/fr/details/cl21a226mpqnnne/condensateurs-mlcc-smd/samsung/) | CL21A226MPQNNNE | 0,411 € | 106242 | Remplace CL21A226MAQNNNE (25 V, retiré) ; 10 V suffit sur le 3,3 V. Prix relevé par index (0,44 $) |
| C13 | 1 / 2 | Condensateur céramique 1 µF 50 V X7R 0805 | [Samsung CL21B105KBFNNNE](https://www.tme.eu/fr/details/cl21b105kbfnnne/condensateurs-mlcc-smd/samsung/) | CL21B105KBFNNNE | 0,270 € | 654061 |  |
| D1, D3 | 2 / 4 | Diode Schottky 40 V 1 A, SMA | [onsemi SS14](https://www.tme.eu/fr/details/ss14-fai/diodes-schottky-smd/onsemi/ss14/) | SS14-FAI | 0,371 € | 11299 |  |
| D2 | 1 / 2 | Diode de roue libre 1N4148W, SOD-123 | [MCC 1N4148W-TP](https://www.tme.eu/fr/details/1n4148w-tp/diodes-universelles-smd/micro-commercial-components/) | 1N4148W-TP | 0,102 € | 30347 |  |
| D4, D6 | 2 / 4 | Diode ESD bidirectionnelle 3,3 V, SOD-323 | [Bourns CDSOD323-T03C](https://www.tme.eu/fr/details/cdsod323-t03c/diodes-de-securite-echelles/bourns/) | CDSOD323-T03C | 0,773 € | 340 | Remplace PESD3V3S1BA ; même boîtier, sans sens |
| D5 | 1 / 2 | Protection ESD USB, SOT-23-6 | [STMicroelectronics USBLC6-2SC6Y](https://www.tme.eu/fr/details/usblc6-2sc6y/diodes-de-securite-echelles/stmicroelectronics/) | USBLC6-2SC6Y | 0,492 € | 252 | Version automobile, même brochage (USBLC6-2SC6 en rupture jusqu'en juillet 2027) |
| J1 | 2 / 3 | Prise USB-C 16 broches, CMS | [GCT USB4105-GF-A](https://www.tme.eu/fr/details/usb4105-gf-a/connecteurs-usb-et-ieee1394/gct/) | USB4105-GF-A | 0,653 € | 42948 | Remplace HRO TYPE-C-31-M-12 (±0,05 mm) ; une de rechange |
| Q2 | 10 / 10 | MOSFET N 30 V, SOT-23 (commande du relais) | [Alpha & Omega AO3400A](https://www.tme.eu/fr/details/ao3400a/transistors-smd-a-canal-n/alpha-omega-semiconductor/) | AO3400A | 0,087 € | 131555 | Référence exacte ; vendu par 10 |
| R4, R5 | 2 / 4 | Résistance 100 kΩ 1 % 2512 (fil pilote) | [Vishay CRCW2512100KFKEG](https://www.tme.eu/fr/details/crcw2512100kfkeg/resistances-cms/vishay/) | CRCW2512100KFKEG | 0,183 € | 2073 |  |
| R6, R7, R21, R26 | 10 / 10 | Résistance 10 kΩ 1 % 0805 | [Yageo RC0805FR-0710KL](https://www.tme.eu/fr/details/rc0805fr-0710k/resistances-cms/yageo/rc0805fr-0710kl/) | RC0805FR-0710K | 0,026 € | 296287 |  |
| R8, R14 | 2 / 4 | Résistance 4,7 kΩ 1 % 0805 | [Yageo RC0805FR-074K7L](https://www.tme.eu/fr/details/rc0805fr-074k7/resistances-cms/yageo/rc0805fr-074k7l/) | RC0805FR-074K7 | 0,045 € | 185202 |  |
| R9, R10, R11 | 10 / 10 | Résistance 2,2 kΩ 1 % 0805 | [Yageo RC0805FR-072K2L](https://www.tme.eu/fr/details/rc0805fr-072k2/resistances-cms/yageo/rc0805fr-072k2l/) | RC0805FR-072K2 | 0,010 € | 68334 |  |
| R13, R20 | 2 / 4 | Résistance 100 Ω 1 % 0805 | [Yageo RC0805FR-07100RL](https://www.tme.eu/fr/details/rc0805fr-07100r/resistances-cms/yageo/rc0805fr-07100rl/) | RC0805FR-07100R | 0,052 € | 87483 |  |
| R15 | 1 / 2 | Résistance 390 Ω 1 % 0805 | [Yageo RC0805FR-07390RL](https://www.tme.eu/fr/details/rc0805fr-07390rl/resistances-cms/yageo/) | RC0805FR-07390RL | 0,062 € | 1609 |  |
| R16 | 1 / 2 | Résistance 470 Ω 1 % 0805 | [Yageo RC0805FR-07470RL](https://www.tme.eu/fr/details/rc0805fr-07470r/resistances-cms/yageo/rc0805fr-07470rl/) | RC0805FR-07470R | 0,052 € | 31767 |  |
| R22, R23 | 2 / 10 | Résistance 22 Ω 1 % 0805 | [Yageo RC0805FR-0722RL](https://www.tme.eu/fr/details/rc0805fr-0722r/resistances-cms/yageo/rc0805fr-0722rl/) | RC0805FR-0722R | 0,041 € | 27906 |  |
| R24, R25 | 2 / 4 | Résistance 5,1 kΩ 1 % 0805 | [Yageo RC0805FR-075K1L](https://www.tme.eu/fr/details/rc0805fr-075k1/resistances-cms/yageo/rc0805fr-075k1l/) | RC0805FR-075K1 | 0,055 € | 9602 |  |
| SW1, SW2 | 2 / 4 | Bouton poussoir CMS (RST, BOOT) | [Omron (Aratas) B3U-1000P](https://www.tme.eu/fr/details/b3u-1000p/micro-interrupteurs-tact/aratas-formerly-omron-components/) | B3U-1000P | 0,822 € | 10150 |  |
| U2 | 1 / 2 | Régulateur LDO 3,3 V 1 A, SOT-223 | [Texas Instruments TLV1117LV33DCYR](https://www.tme.eu/fr/details/tlv1117lv33dcyr/stabilisat-de-tension-non-regules-ldo/texas-instruments/) | TLV1117LV33DCYR | 0,533 € | 248 | Remplace AMS1117-3.3 : même brochage, stable avec céramique |
| U4, U5 | 2 / 4 | Optocoupleur type PC817C, SMDIP-4 (fil pilote) | [Lite-On LTV-817S-TA1-C](https://www.tme.eu/fr/details/ltv-817s-ta1-c/optocoupleurs-sortie-analogique/liteon/) | LTV-817S-TA1-C | 0,369 € | 27031 |  |
| U1 | 1 / 2 | Module ESP32-C6, 8 Mo, antenne externe (IPEX) | [Espressif ESP32-C6-WROOM-1U-N8](https://www.tme.eu/fr/details/esp32c6-wroom1u-n8/modules-iot-wifi-bluetooth/espressif/esp32-c6-wroom-1u-n8/) | ESP32C6-WROOM1U-N8 | 4,850 € | 154 |  |
| PS1 | 1 / 2 | Alimentation AC/DC isolée 5 V 0,6 A (3 W) | [Mean Well IRM-03-5](https://www.tme.eu/fr/details/irm-03-5/convertisseurs-ac-dc-sur-pcb/mean-well/) | IRM-03-5 | 4,800 € | 633 | Remplace l'achat Reichelt (6,25 € TTC + 7,90 € de port) |
| RL1 | 1 / 2 | Relais 16 A 250 V~, 1 contact NO, bobine 5 V | [Omron (Aratas) G2RL-1A-E 5VDC](https://www.tme.eu/fr/details/g2rl-1a-e-5dc/relais-electromagnetiques-miniatures/aratas-formerly-omron-components/g2rl-1a-e-5vdc/) | G2RL-1A-E-5DC | 3,300 € | 36 | Équivalent vérifié : Hongfa HF115F/005-1HS3A (voir § 2) |
| RV1 | 1 / 2 | Varistance 275 V~, disque de 7 mm (S07K275) | [TDK B72207S0271K101](https://www.tme.eu/fr/details/siov-s07k275/varistances-tht/tdk/b72207s0271k101/) | SIOV-S07K275 | 0,113 € | 42715 |  |
| C1 | 1 / 2 | Condensateur électrolytique 470 µF 10 V faible ESR, Ø 8 mm, pas de 3,5 mm | [Panasonic EEU-FR1A471](https://www.tme.eu/fr/details/eeufr1a471/condensateurs-electrolytiques-tht/panasonic/) | EEUFR1A471 | 0,383 € | 1811 |  |
| CN1 à CN5 | 5 / 10 | Languette Faston 6,35 mm pour circuit imprimé, 2 pattes | [TE Connectivity 62409-1](https://www.tme.eu/fr/details/62409-1/conseils-pour-brasage-des-circuits-impr/te-connectivity/) | 62409-1 | 0,165 € | 1434 | Vérifier la tenue sur une carte de 1,6 mm |
| J3 | 1 / 2 | Bornier 3 points, pas de 3,5 mm (sonde d'ambiance) | [Phoenix Contact 1984620](https://www.tme.eu/fr/details/pt1.5_3-3.5-h/blocs-de-bornes-d-impression/phoenix-contact/1984620/) | PT1.5/3-3.5-H | 0,830 € | 230 |  |
| J4 | 1 / 2 | Bornier 2 points, pas de 3,5 mm (CTN du corps, option) | [Phoenix Contact 1984617](https://www.tme.eu/fr/details/pt1.5_2-3.5-h/blocs-de-bornes-d-impression/phoenix-contact/1984617/) | PT1.5/2-3.5-H | 0,488 € | 313 |  |
| J6 | 10 / 10 | Barrette femelle 1 × 8, pas de 2,54 mm, hauteur 8,5 mm (écran) | [Connfly DS1023-1*8S21](https://www.tme.eu/fr/details/zl262-8sg/batis-de-prises-et-prises-de-courant/connfly/ds1023-1-8s21/) | ZL262-8SG | 0,093 € | 15550 | Vendue par 10 |
| Antenne (U1) | 1 / 2 | Antenne FPC 2,4 GHz adhésive, câble de 100 mm, IPEX MHF1 (U.FL) | [Quectel YF0026AA](https://www.tme.eu/fr/details/yf0026aa/antennes-wifi-bluetooth/quectel/) | YF0026AA | 0,912 € | 39 | Ne jamais faire émettre U1 sans antenne |
| Sonde (J3) | 1 / 2 | Sonde CTN 10 kΩ étanche IP68, B = 3977, câble de 1,5 m | [TEWA TT02-10KC3-1D-T105-1500](https://www.tme.eu/fr/details/tt0210kc31dt105/capteurs-de-temp-thermistances-ntc/tewa-temperature-sensors/tt02-10kc3-1d-t105-1500/) | TT0210KC31DT105 | 4,810 € | 69 | Entre J3.2 et J3.3 (J3.1 libre) ; B = 3977 dans le firmware |
| H3 à H6 | 10 / 10 | Entretoise nylon M2 femelle-femelle, 10 mm | [FIX&FASTEN FIX-HP2-10](https://www.tme.eu/fr/details/fix-hp2-10/bagues-d-ecartement-en-plastique/fix-fasten/) | FIX-HP2-10 | 0,127 € | 10990 | Vendue par 10 ; écran à ≈ 11 mm : rondelle nylon d'≈ 1 mm ou ajuster |
| H3 à H6 | 10 / 20 | Vis nylon M2 × 5 mm | [Dremec 8G206M2X05](https://www.tme.eu/fr/details/dr8g206m2x05/boulons/dremec/8g206m2x05/) | DR8G206M2X05 | 0,163 € | 2500 | Vendue par 10 |
| Flux | 1 / 1 | Flux gel sans nettoyage, seringue de 1,5 g | [AG Termopasty ART.AGT-047](https://www.tme.eu/fr/details/topnik-zel/flux/ag-termopasty/art-agt-047/) | TOPNIK-ZEL | 2,790 € | 632 | Un seul pour toutes les cartes |
| LD1 | 0 / 1 | LED 3 mm rouge / verte, cathode commune | [Kingbright L-115WEGW](https://www.tme.eu/fr/details/l-115wegw/led-circulaires-tht/kingbright-electronic/) | L-115WEGW | 0,220 € | 30094 | Carte 2 seulement (carte 1 : LED d'origine) ; vérifier l'ordre des couleurs |
| PT1, PT2 | 0 / 2 | Potentiomètre ajustable 10 mm 22 kΩ, réglage latéral (H01) | [Amphenol Piher PT10LH01-223A2020-S](https://www.tme.eu/fr/details/pt10lh-22k/potentiometres-monotour-tht/piher/pt10lh01223a2020s/) | PT10LH-22K | 0,409 € | 1478 | Carte 2 seulement (carte 1 : potentiomètres d'origine) |

### 3.2 Mouser : F1 et F2 (3,67 € HT pour 1 carte ; port ≈ 24 € TTC)

| Repères | Qté 1 / 2 cartes | Désignation | Référence | PU HT | Stock | À savoir |
|---|---:|---|---|---:|---:|---|
| F1 | 1 / 2 | Fusible CMS T 12,5 A 250 V (UMT-H) | [Schurter 3403.0285.11](https://www.mouser.com/en/ProductDetail/Schurter/3403.0285.11?qs=n51ddIYULBmj1owHJQRSqA%3D%3D) | 3,046 € | 1008 | TME : en rupture (3403.0285.23 attendu le 15/01/2027, 2,33 € HT) |
| F2 | 1 / 2 | Fusible CMS T 500 mA 250 V, format 2410 | [Bourns SF-2410SP050W-2](https://www.mouser.fr/ProductDetail/Bourns/SF-2410SP050W-2?qs=55YtniHzbhAbLtmcAyIlLQ%3D%3D) | 0,628 € | 4825 | TME : retiré de l'offre |

DigiKey a aussi les deux fusibles (port de 25 € sous 75 €). Pour se passer de cette commande, il faudrait changer
les empreintes de F1 et F2 (par exemple des fusibles 5 × 20 sur clips, vendus chez TME) et reprendre le routage
230 V : une nouvelle version de la carte.

### 3.3 AliExpress : l'écran

- [Module LCD IPS 1,47" 172 × 320, ST7789V3, SPI, 8 broches au pas de 2,54 (GND, VCC, SCL, SDA, RES, DC, CS, BLK)](https://fr.aliexpress.com/item/1005012869963181.html) : ≈ 2,00 € TTC, plus 5,00 € de douane et de frais UE par colis. Le Waveshare 22224 ne convient pas (connecteur PH2.0, autre format). Prix variable (1,5 à 2 $). Vérifier l'entraxe des trous (32 × 25 mm sur la carte).

### 3.4 JLCPCB : 5 PCB nus, vernis blanc (18,32 € TTC port compris, + 5,00 € de douane)

Commander seulement les PCB, sans assemblage. Fichiers : [production-V002](../production-V002/A-LIRE.md).
Pochoir en option (+ 13,77 €), utile seulement avec un poste à air chaud ou une plaque chauffante.

### 3.5 Listes à coller

TME, 2 cartes (symbole TME, quantité ; panier → import d'une liste) :

```text
CL21A106KAYNNNE 4
CC0805KRX7R9BB104 10
CL21A226MPQNNNE 2
CL21B105KBFNNNE 2
SS14-FAI 4
1N4148W-TP 2
CDSOD323-T03C 4
USBLC6-2SC6Y 2
USB4105-GF-A 3
AO3400A 10
CRCW2512100KFKEG 4
RC0805FR-0710K 10
RC0805FR-074K7 4
RC0805FR-072K2 10
RC0805FR-07100R 4
RC0805FR-07390RL 2
RC0805FR-07470R 2
RC0805FR-0722R 10
RC0805FR-075K1 4
B3U-1000P 4
TLV1117LV33DCYR 2
LTV-817S-TA1-C 4
ESP32C6-WROOM1U-N8 2
IRM-03-5 2
G2RL-1A-E-5DC 2
SIOV-S07K275 2
EEUFR1A471 2
62409-1 10
PT1.5/3-3.5-H 2
PT1.5/2-3.5-H 2
ZL262-8SG 10
YF0026AA 2
TT0210KC31DT105 2
FIX-HP2-10 10
DR8G206M2X05 20
TOPNIK-ZEL 1
L-115WEGW 1
PT10LH-22K 2
```

Mouser, 2 cartes (outil « BOM » de mouser.fr) :

```text
3403.0285.11;2
SF-2410SP050W-2;2
```

### 3.6 Soudure à la main

- Au fer, avec une panne fine : les résistances et condensateurs 0805, les diodes, Q2, U2, U4, U5, SW1, SW2.
- **J1 (USB-C, pas de 0,5 mm)** : la pièce la plus délicate. Beaucoup de flux, souder les 12 plots en tirant la
  goutte, retirer les ponts à la tresse, puis les 4 pattes du blindage. Une prise de rechange est prévue.
- **U1** : la pastille centrale se soude au fer par les 9 vias de la face arrière (voir la
  [mise en service](../Mise-en-service-V002.md), étape 0).
- À prévoir si tu ne les as pas : tresse à dessouder, brucelles, loupe, alcool isopropylique.
- Réemploi sur la carte 1 : PT1, PT2 (potentiomètres 22 kΩ d'origine, avec leurs axes), LD1 (LED bicolore
  d'origine), cosses femelles du faisceau du radiateur.

## 4. Si JLCPCB pose les CMS (façon A')

Commande JLCPCB du § 6 (40 CMS posés), puis chez TME seulement les lignes à souder à la main : U1, PS1, RL1, RV1,
C1, CN1 à CN5, J3, J4, J6, l'antenne, la sonde, les entretoises, les vis, le flux, et pour la carte 2 la LED et
les potentiomètres (27,94 € HT pour 1 carte, 51,62 € HT pour 2). F1, F2 et l'écran comme
en façon C. Total : 199,04 € (1 carte), 233,87 € (2 cartes).

## 5. Douane et port en 2026

| Expéditeur | Port | Douane et frais |
|---|---|---|
| TME (Pologne), Reichelt (Allemagne) | 7,08 € TTC ; 7,90 € TTC | Aucun (Union européenne) |
| Mouser, DigiKey (États-Unis) | Offert à partir de 75 € ; sinon ≈ 24 € (Mouser), 25 € (DigiKey) | Inclus |
| JLCPCB, LCSC, AliExpress (Chine) | Variable | **3 € de droit par catégorie de produit** (depuis le 1/7/2026) **+ 2 € de frais de dossier UE par ligne** (depuis le 1/11/2026), par colis |

Un colis LCSC de composants compterait une dizaine de catégories (condensateurs, résistances, diodes, connecteurs,
relais, fusibles, modules…) : ≈ 50 € de frais. C'est pourquoi les pièces ne sont plus achetées en Chine, sauf
l'écran. Le colis JLCPCB (une seule catégorie) paie environ 5 €.

## 6. Couleur du vernis : blanc (choix du 18/12)

Avec un vernis blanc et du HASL sans plomb, le portail JLCPCB n'accepte que l'assemblage **Standard** (observé
le 18/12) ; en vert, l'assemblage **Economic** aurait suffi. Ce surcoût ne concerne que les façons A et A' : la
façon C n'achète que les PCB nus (9,10 $ HT les 5, en blanc).

| Poste JLCPCB ($ HT) | Blanc, Standard (retenu) | Vert, Economic (comparaison) |
|---|---:|---:|
| PCB nus : 5 ex., 60 × 130 mm, 2 couches, 1,6 mm, 1 oz, HASL sans plomb | 9,10 | 9,10 |
| Mise en route | 25,56 | 8,18 |
| Pochoir | 8,21 | 1,53 |
| Soudures CMS | 0,34 | 0,34 |
| Minimum d'assemblage par carte | 0,62 | 0,00 |
| Chargement des bobines | 33,66 | 15,35 |
| Gabarits | 16,42 | 0,00 |
| Emballage | 0,50 | 0,00 |
| Confirmation du placement (option conseillée) | 0,45 | 0,45 |
| Composants (2 cartes) | 3,17 | 3,17 |
| Transport Global Standard (estimation) | 7,24 | 7,24 |
| **Total HT ($)** | **105,28** | **45,36** |
| **Total TTC (€)** | **118,02 €** | **50,85 €** |

La couleur ne figure pas dans les Gerber : la choisir dans le formulaire de commande (voir
[A-LIRE.md](../production-V002/A-LIRE.md)). En Standard, JLCPCB peut demander des rails ou un panneau (carte de
60 mm de large) : à voir au devis.

## 7. Comparaison : façon B, tout chez Mouser

| Poste | 1 carte | 2 cartes |
|---|---:|---:|
| JLCPCB : 5 PCB nus, vernis blanc, port | 18,32 € | 18,32 € |
| Douane JLCPCB (provision) | 5,00 € | 5,00 € |
| Mouser : panier HT (pièces de la façon A + CMS et flux) | 58,78 € | 98,64 € |
| Mouser : TVA comprise, port compris | 94,53 € | 118,36 € |
| Reichelt : PS1 + port | 14,15 € | 20,40 € |
| AliExpress : écran, douane et frais UE | 7,00 € | 9,00 € |
| **Total** | **139,00 €** | **171,08 €** |

CMS chez Mouser (€ HT, au palier de la quantité commandée) :

| Repères | Qté 1 / 2 cartes | Désignation | Référence | PU HT | Remplace | À savoir |
|---|---:|---|---|---:|---|---|
| C2, C11 | 3 / 5 | Condensateur céramique 10 µF 25 V X5R 0805 | [Samsung CL21A106KAYNNNE](https://www.mouser.fr/fr/ProductDetail/Samsung-Electro-Mechanics/CL21A106KAYNNNE) | 0,318 € |  |  |
| C6, C7, C8, C14 | 10 / 10 | Condensateur céramique 100 nF 50 V X7R 0805 | [Yageo CC0805KRX7R9BB104](https://eu.mouser.com/en/ProductDetail/YAGEO/CC0805KRX7R9BB104?qs=vTakOoo5QyLx0lXWgVtRhQ%3D%3D) | 0,103 € |  | Palier de 10 |
| C12 | 2 / 3 | Condensateur céramique 22 µF 25 V X5R 0805 | [Murata GRM21BR61E226ME44L](https://www.mouser.fr/fr/ProductDetail/Murata-Electronics/GRM21BR61E226ME44L) | 0,639 € | Samsung CL21A226MAQNNNE (en fin de vie chez Mouser) | Même valeur, tension, diélectrique et boîtier |
| C13 | 2 / 3 | Condensateur céramique 1 µF 50 V X7R 0805 | [Samsung CL21B105KBFNNNE](https://www.mouser.fr/fr/ProductDetail/Samsung-Electro-Mechanics/CL21B105KBFNNNE) | 0,138 € |  |  |
| D1, D3 | 10 / 10 | Diode Schottky 40 V 1 A, SMA | [Vishay SS14-E3/61T](https://www.mouser.fr/ProductDetail/Vishay-General-Semiconductor/SS14-E3-61T) | 0,246 € | SS14 (MDD) | Palier de 10 |
| D2 | 2 / 3 | Diode de roue libre 1N4148W, SOD-123 | [Diodes Inc. 1N4148W-7-F](https://www.mouser.fr/fr/ProductDetail/Diodes-Incorporated/1N4148W-7-F) | 0,160 € |  |  |
| D4, D6 | 3 / 5 | Diode ESD bidirectionnelle 3,3 V, SOD-323 | [Bourns CDSOD323-T03C](https://www.mouser.fr/fr/ProductDetail/Bourns/CDSOD323-T03C) | 0,894 € | PESD3V3S1BA (non stocké chez Mouser) | Même boîtier, sans sens ; 3 pF au lieu de 35 pF, sans effet ici |
| D5 | 2 / 3 | Protection ESD USB, SOT-23-6 | [STMicroelectronics USBLC6-2SC6](https://www.mouser.fr/c/circuit-protection/?series=USBLC6-2) | 0,310 € |  |  |
| J1 | 2 / 3 | Prise USB-C 16 broches, CMS | [GCT USB4105-GF-A](https://www.mouser.fr/fr/c/connectors/?series=USB4105) | 0,800 € | HRO TYPE-C-31-M-12 (absent chez Mouser) | Pastilles, trous et fentes à ±0,05 mm de l'empreinte HRO de la carte ; dépasse ≈ 0,5 mm de plus du bord |
| Q2 | 2 / 3 | MOSFET N 30 V, SOT-23 (commande du relais) | [Panjit PJA3400_R1_00001](https://www.mouser.fr/ProductDetail/Panjit/PJA3400_R1_00001) | 0,361 € | AO3400A (AOS) | Même brochage (1 G, 2 S, 3 D) ; ≤ 60 mΩ à 2,5 V |
| R4, R5 | 10 / 10 | Résistance 100 kΩ 1 % 2512 (fil pilote) | [Vishay CRCW2512100KFKEG](https://www.mouser.fr/ProductDetail/Vishay/CRCW2512100KFKEG) | 0,089 € |  | Palier de 10 |
| R6, R7, R21, R26 | 10 / 10 | Résistance 10 kΩ 1 % 0805 | [Yageo RC0805FR-0710KL](https://www.mouser.fr/ProductDetail/YAGEO/RC0805FR-0710KL) | 0,018 € |  | Palier de 10 |
| R8, R14 | 10 / 10 | Résistance 4,7 kΩ 1 % 0805 | [Yageo RC0805FR-074K7L](https://www.mouser.fr/fr/ProductDetail/YAGEO/RC0805FR-074K7L) | 0,018 € |  | Palier de 10 |
| R9, R10, R11 | 10 / 10 | Résistance 2,2 kΩ 1 % 0805 | [Yageo RC0805FR-072K2L](https://www.mouser.fr/ProductDetail/YAGEO/RC0805FR-072K2L) | 0,017 € |  | Palier de 10 |
| R13, R20 | 10 / 10 | Résistance 100 Ω 1 % 0805 | [Yageo RC0805FR-07100RL](https://www.mouser.fr/fr/ProductDetail/YAGEO/RC0805FR-07100RL) | 0,021 € |  | Palier de 10 |
| R15 | 10 / 10 | Résistance 390 Ω 1 % 0805 | [Yageo RC0805FR-07390RL](https://www.mouser.fr/ProductDetail/YAGEO/RC0805FR-07390RL) | 0,018 € |  | Palier de 10 |
| R16 | 10 / 10 | Résistance 470 Ω 1 % 0805 | [Yageo RC0805FR-07470RL](https://www.mouser.fr/fr/ProductDetail/YAGEO/RC0805FR-07470RL) | 0,018 € |  | Palier de 10 |
| R22, R23 | 10 / 10 | Résistance 22 Ω 1 % 0805 | [Yageo RC0805FR-0722RL](https://eu.mouser.com/ProductDetail/YAGEO/RC0805FR-0722RL) | 0,018 € |  | Palier de 10 |
| R24, R25 | 10 / 10 | Résistance 5,1 kΩ 1 % 0805 | [Yageo RC0805FR-075K1L](https://eu.mouser.com/ProductDetail/YAGEO/RC0805FR-075K1L) | 0,011 € |  | Palier de 10 |
| SW1, SW2 | 3 / 5 | Bouton poussoir CMS (RST, BOOT) | [Omron B3U-1000P](https://www.mouser.fr/en/ProductDetail/Omron-Electronics/B3U-1000P) | 0,920 € |  |  |
| U2 | 1 / 2 | Régulateur LDO 3,3 V 1 A, SOT-223 | [Texas Instruments TLV1117LV33DCYR](https://www.mouser.fr/fr/ProductDetail/Texas-Instruments/TLV1117LV33DCYR) | 0,435 € | AMS1117-3.3 (absent chez Mouser) | Même brochage (1 GND, 2 et languette OUT, 3 IN), stable avec céramique ; entrée ≤ 5,5 V (ici ≤ 5 V) |
| U4, U5 | 2 / 4 | Optocoupleur type PC817C, SMDIP-4 (fil pilote) | [Lite-On LTV-817S-TA1-C](https://www.mouser.fr/ProductDetail/LITEON/LTV-817S-TA1-C) | 0,335 € |  |  |
| Flux | 1 / 1 | Flux pâteux sans nettoyage, seringue de 5 cc (indispensable pour l'USB-C) | [Chip Quik SMD291NL](https://www.mouser.fr/ProductDetail/Chip-Quik/SMD291NL) | 9,860 € |  | Un seul pour toutes les cartes |

Remplacements (même boîtier, même brochage ; le schéma garde les références d'origine) :

| Repère | Référence de la carte | Chez Mouser | Chez TME | Pourquoi il convient |
|---|---|---|---|---|
| J1 | HRO TYPE-C-31-M-12 | GCT USB4105-GF-A | GCT USB4105-GF-A | Pastilles, fentes et trous à ±0,05 mm de l'empreinte HRO ; dépasse ≈ 0,5 mm de plus du bord (à prévoir pour le boîtier) |
| U2 | AMS1117-3.3 | TI TLV1117LV33DCYR | TI TLV1117LV33DCYR | Même brochage (1 GND, 2 et languette OUT, 3 IN) ; stable avec des condensateurs céramiques ; entrée ≤ 5,5 V, ici ≤ 5 V |
| Q2 | AO3400A | Panjit PJA3400 | AO3400A (exact) | Même brochage (1 G, 2 S, 3 D) ; 30 V ; ≤ 60 mΩ à 2,5 V |
| D4, D6 | PESD3V3S1BA | Bourns CDSOD323-T03C | Bourns CDSOD323-T03C | SOD-323 bidirectionnelle 3,3 V, sans sens ; 3 pF au lieu de 35 pF, sans effet sur la sonde et la CTN |
| D5 | USBLC6-2SC6 | USBLC6-2SC6 | USBLC6-2SC6Y | Version automobile, même brochage |
| C12 | Samsung CL21A226MAQNNNE (25 V) | Murata GRM21BR61E226ME44L | Samsung CL21A226MPQNNNE (10 V) | 22 µF X5R 0805 sur la sortie 3,3 V |

## 8. Comparaison : façon A, JLCPCB + Mouser et Reichelt

### 8.1 JLCPCB : 40 CMS posés (22 références, dont 5 Extended)

| Repères | Qté | Désignation | Référence fabricant | LCSC | Prix unitaire |
|---|---:|---|---|---|---:|
| C2, C11 | 2 | Condensateur céramique 10 µF 25 V X5R 0805 | Samsung CL21A106KAYNNNE | [C15850](https://jlcpcb.com/partdetail/C15850) | 0,0220 $ |
| C6, C7, C8, C14 | 4 | Condensateur céramique 100 nF 50 V X7R 0805 | Yageo CC0805KRX7R9BB104 | [C49678](https://jlcpcb.com/partdetail/C49678) | 0,0137 $ |
| C12 | 1 | Condensateur céramique 22 µF 25 V X5R 0805 | Samsung CL21A226MAQNNNE | [C45783](https://jlcpcb.com/partdetail/C45783) | 0,0621 $ |
| C13 | 1 | Condensateur céramique 1 µF 50 V X7R 0805 | Samsung CL21B105KBFNNNE | [C28323](https://jlcpcb.com/partdetail/C28323) | 0,0232 $ |
| D1, D3 | 2 | Diode Schottky 40 V 1 A, SMA | MDD SS14 | [C2480](https://jlcpcb.com/partdetail/C2480) | 0,0189 $ |
| D2 | 1 | Diode de roue libre 1N4148W, SOD-123 | Semtech 1N4148W | [C81598](https://jlcpcb.com/partdetail/C81598) | 0,0122 $ |
| D4, D6 | 2 | Diode ESD 3,3 V, SOD-323 (D4 : option sonde) | TECH PUBLIC PESD3V3S1BA | [C7472904](https://jlcpcb.com/partdetail/C7472904) (Ext.) | 0,0261 $ |
| D5 | 1 | Protection ESD USB, SOT-23-6 | TECH PUBLIC USBLC6-2SC6 | [C2827654](https://jlcpcb.com/partdetail/C2827654) (Ext.) | 0,0446 $ |
| J1 | 1 | Prise USB-C 16 broches, CMS | HRO TYPE-C-31-M-12 | [C165948](https://jlcpcb.com/partdetail/C165948) (Ext.) | 0,1859 $ |
| Q2 | 1 | MOSFET N 30 V, SOT-23 (commande du relais) | AOS AO3400A | [C20917](https://jlcpcb.com/partdetail/C20917) | 0,0780 $ |
| R4, R5 | 2 | Résistance 100 kΩ 1 % 2512 (fil pilote) | Vishay CRCW2512100KFKEG | [C2077706](https://jlcpcb.com/partdetail/C2077706) (Ext.) | 0,1343 $ |
| R6, R7, R21, R26 | 4 | Résistance 10 kΩ 1 % 0805 | UNI-ROYAL 0805W8F1002T5E | [C17414](https://jlcpcb.com/partdetail/C17414) | 0,0031 $ |
| R8, R14 | 2 | Résistance 4,7 kΩ 1 % 0805 | UNI-ROYAL 0805W8F4701T5E | [C17673](https://jlcpcb.com/partdetail/C17673) | 0,0023 $ |
| R9, R10, R11 | 3 | Résistance 2,2 kΩ 1 % 0805 | UNI-ROYAL 0805W8F2201T5E | [C17520](https://jlcpcb.com/partdetail/C17520) | 0,0034 $ |
| R13, R20 | 2 | Résistance 100 Ω 1 % 0805 | UNI-ROYAL 0805W8F1000T5E | [C17408](https://jlcpcb.com/partdetail/C17408) | 0,0032 $ |
| R15 | 1 | Résistance 390 Ω 1 % 0805 (LED verte) | UNI-ROYAL 0805W8F3900T5E | [C17655](https://jlcpcb.com/partdetail/C17655) | 0,0021 $ |
| R16 | 1 | Résistance 470 Ω 1 % 0805 (LED rouge) | UNI-ROYAL 0805W8F4700T5E | [C17710](https://jlcpcb.com/partdetail/C17710) | 0,0029 $ |
| R22, R23 | 2 | Résistance 22 Ω 0805 (USB D−, D+) | UNI-ROYAL 0805W8F220JT5E | [C17561](https://jlcpcb.com/partdetail/C17561) | 0,0040 $ |
| R24, R25 | 2 | Résistance 5,1 kΩ 1 % 0805 (USB CC1, CC2) | UNI-ROYAL 0805W8F5101T5E | [C27834](https://jlcpcb.com/partdetail/C27834) | 0,0027 $ |
| SW1, SW2 | 2 | Bouton poussoir CMS (RST, BOOT) | Omron B3U-1000P | [C231329](https://jlcpcb.com/partdetail/C231329) (Ext.) | 0,1612 $ |
| U2 | 1 | Régulateur LDO 3,3 V 1 A, SOT-223 | AMS AMS1117-3.3 | [C6186](https://jlcpcb.com/partdetail/C6186) | 0,2002 $ |
| U4, U5 | 2 | Optocoupleur type PC817C, SMDIP-4 (fil pilote) | Lite-On LTV-817S-TA1-C | [C109227](https://jlcpcb.com/partdetail/C109227) | 0,0744 $ |

Composants : 1,5868 $ HT par carte (1,48 € HT). Fichiers à envoyer : voir [production-V002](../production-V002/A-LIRE.md).

| Poste (façon A) | 1 carte | 2 cartes |
|---|---:|---:|
| JLCPCB, vernis blanc (Standard) : 5 PCB, dont 2 avec les 40 CMS posés | 118,02 € | 118,02 € |
| Douane JLCPCB (provision) | 5,00 € | 5,00 € |
| Mouser : pièces à souder, antenne, sonde, connecteurs, entretoises | 37,00 € | 75,50 € |
| Port Mouser (offert à partir de 75 €) | 24,00 € | 24,00 € |
| Reichelt : PS1 + port | 14,15 € | 20,40 € |
| AliExpress : écran, douane et frais UE | 7,00 € | 9,00 € |
| **Total** | **205,17 €** | **251,92 €** |

### 8.2 Pièces de la façon A chez Mouser et Reichelt

| Repères | Qté 1 / 2 cartes | Désignation | Référence | Fournisseur | PU TTC | À savoir |
|---|---:|---|---|---|---:|---|
| U1 | 1 / 2 | Module Wi-Fi 6, BLE 5, Thread, Zigbee ; 8 Mo ; antenne externe (IPEX) | [Espressif ESP32-C6-WROOM-1U-N8](https://www.mouser.fr/fr/ProductDetail/Espressif-Systems/ESP32-C6-WROOM-1U-N8?qs=1Kr7Jg1SGW%2FzPU4G%252ByMwkA%3D%3D) | Mouser | 5,77 € | Pas le WROOM-1 (antenne intégrée, C5366877). Pastille centrale : par les 9 vias au fer, ou air chaud |
| F1 | 1 / 2 | Fusible CMS T 12,5 A 250 V (UMT-H) | [Schurter 3403.0285.11](https://www.mouser.com/en/ProductDetail/Schurter/3403.0285.11?qs=n51ddIYULBmj1owHJQRSqA%3D%3D) | Mouser | 3,65 € | Prix Mouser relevé en dollars |
| F2 | 1 / 2 | Fusible CMS T 500 mA 250 V, format 2410 | [Bourns SF-2410SP050W-2](https://www.mouser.fr/ProductDetail/Bourns/SF-2410SP050W-2?qs=55YtniHzbhAbLtmcAyIlLQ%3D%3D) | Mouser | 0,75 € |  |
| PS1 | 1 / 2 | Alimentation AC/DC isolée 5 V 0,6 A (3 W) | [Mean Well IRM-03-5](https://www.reichelt.com/fr/fr/shop/produit/module_snt_3_w_5_v_0_6_a_pcb-203035) | Reichelt | 6,25 € | Mouser (709-IRM03-5) ne la vend qu'aux professionnels |
| RL1 | 1 / 2 | Relais 1 contact NO 16 A 250 V~, bobine 5 V | [Omron (Aratas) G2RL-1A-E DC5](https://www.mouser.fr/fr/ProductDetail/Aratas/G2RL-1A-E-DC5?qs=PuRzBkp%252Brz5wBeIvfVDncg%3D%3D) | Mouser | 3,59 € |  |
| RV1 | 1 / 2 | Varistance 275 V~, disque de 7 mm (S07K275) | [TDK B72207S0271K101](https://www.mouser.fr/fr/ProductDetail/TDK/B72207S0271K101?qs=dEfas%2FXlABKLl07P%2FsKndA%3D%3D) | Mouser | 0,27 € |  |
| C1 | 1 / 2 | Condensateur électrolytique 470 µF 10 V 105 °C, faible ESR, Ø 8 mm, pas de 3,5 mm | [Panasonic EEU-FR1A471](https://www.mouser.fr/c/?q=EEU-FR1A471) | Mouser | 0,71 € | Pas EEU-FR1A471B (pas de 5 mm) |
| CN1 à CN5 | 5 / 10 | Languette Faston 6,35 mm pour circuit imprimé, 2 pattes | [TE Connectivity 62409-1](https://www.mouser.fr/ProductDetail/TE-Connectivity/62409-1?qs=IvjI65BR3TUikQMnPeOQsA%3D%3D) | Mouser | 0,21 € | Vérifier la tenue sur une carte de 1,6 mm (épaisseur conseillée par TE) |
| J2 | 1 / 2 | Barrette mâle 1 × 6, pas de 2,54 mm (programmation UART, facultative) | [Würth Elektronik 61300611121](https://www.mouser.fr/fr/ProductDetail/Wurth-Elektronik/61300611121) | Mouser | 0,35 € |  |
| J3 | 1 / 2 | Bornier 3 points, pas de 3,5 mm (sonde d'ambiance) | [Phoenix Contact 1984620](https://eu.mouser.com/en/ProductDetail/Phoenix-Contact/1984620?qs=qPbxTIUfeZanCGLWbKOtjg%3D%3D) | Mouser | 0,94 € | PT 1,5/3-3,5-H |
| J4 | 1 / 2 | Bornier 2 points, pas de 3,5 mm (CTN du corps, option) | [Phoenix Contact 1984617](https://eu.mouser.com/en/ProductDetail/Phoenix-Contact/1984617?qs=ATjOrvm3mOhUrGlJQoUcpQ%3D%3D) | Mouser | 0,63 € | PT 1,5/2-3,5-H |
| J6 | 1 / 2 | Barrette femelle 1 × 8, pas de 2,54 mm, hauteur 8,5 mm (écran) | [Würth Elektronik 61300811821](https://www.mouser.fr/fr/ProductDetail/Wurth-Elektronik/61300811821) | Mouser | 0,44 € | Avec la barrette de l'écran, l'écran est à ≈ 11 mm de la carte |
| TP1 à TP3 | 3 / 6 | Point de test à tourelle | [Keystone 1502-2](https://www.mouser.fr/ProductDetail/Keystone-Electronics/1502-2?qs=U32tdPngY%2FytEYJ%252BipNELQ%3D%3D) | Mouser | 0,32 € |  |
| LD1 | 0 / 1 | LED bicolore rouge / verte 3 mm, cathode commune | [Kingbright WP115WEGW](https://www.mouser.com/en/ProductDetail/Kingbright/WP115WEGW?qs=58z0TXQGVSQS4S8D3vS%252BYw%3D%3D) | Mouser | 0,56 € | Carte 2 seulement. Repérer l'anode verte (côté R15) au multimètre |
| PT1, PT2 | 0 / 2 | Potentiomètre ajustable 10 mm 22 kΩ, réglage latéral (H01) | [Amphenol Piher PT10LH01-223A2020-S](https://www.mouser.com/en/ProductDetail/Amphenol-Piher/PT10LH01-223A2020-S?qs=pCZPOPZMYPgiO3E%2F39trWw%3D%3D) | Mouser | 0,47 € | Carte 2 seulement. Pas la version PT10LV (verticale) |
| Antenne (U1) | 1 / 2 | Antenne FPC 2,4 GHz, câble de 50 mm, connecteur U.FL (IPEX MHF I) | [TE Linx ANT-2.4-FPC-SH50UF](https://eu.mouser.com/en/ProductDetail/TE-Connectivity-Linx-Technologies/ANT-2.4-FPC-SH50UF?qs=t7xnP681wgUaxfW7IAkVBA%3D%3D) | Mouser | 5,18 € | Ne jamais faire émettre U1 sans antenne |
| Sonde (J3) | 1 / 2 | Sonde de température DS18B20 étanche, câble de 1 m | [DFRobot DFR0198](https://eu.mouser.com/en/ProductDetail/DFRobot/DFR0198?qs=Zcin8yvlhnPOt9ZkO3roFQ%3D%3D) | Mouser | 7,12 € | Deux codes de couleur (A : rouge VCC, noir GND, jaune données ; B : rouge VCC, jaune GND, vert données) |
| H3 à H6 | 4 / 8 | Entretoise nylon hexagonale M2 femelle-femelle, 10 mm | [Essentra 302110059935](https://www.mouser.fr/fr/c/electromechanical/hardware/standoffs-spacers/?product=Spacers&thread%20size=M2&type=Hex) | Mouser | 1,12 € | Écran à ≈ 11 mm : ajouter une rondelle nylon M2 d'≈ 1 mm ou ajuster au montage |
| H3 à H6 | 10 / 20 | Vis nylon M2 × 5 mm | [Essentra 50M020040J005](https://eu.mouser.com/en/c/electromechanical/hardware/screws-fasteners/?material=Nylon&thread%20size=M2) | Mouser | 0,11 € | Prix au palier de 10 |

## 9. À vérifier avant de commander

1. **Stocks TME** (18/12) : relais G2RL 36, antenne 39, sonde 69, TLV1117LV33 248, USBLC6-2SC6Y 252,
   CDSOD323-T03C 340. Le prix de C12 vient d'un index de recherche.
2. **Fusibles** : seulement chez Mouser ou DigiKey ; TME attend F1 (3403.0285.23) le 15/01/2027 et n'a plus F2.
3. **Écran** : module **8 broches au pas de 2,54** dans l'ordre GND, VCC, SCL, SDA, RES, DC, CS, BLK (celui de J6) ;
   comparer ses trous de fixation à l'entraxe de H3 à H6 (32 × 25 mm). Le Waveshare 22224 ne convient pas.
4. **Entretoises** : l'écran est à ≈ 11 mm de la carte (J6 de 8,5 mm + 2,5 mm de la barrette de l'écran) ; avec
   des entretoises de 10 mm, ajouter une rondelle nylon M2 d'≈ 1 mm ou ajuster au montage.
5. **Sonde** : CTN entre J3.2 et J3.3 ; B = 3977 dans le firmware.
6. **C1** : EEU-FR1A471 (pas de 3,5 mm), pas EEU-FR1A471B (pas de 5 mm).
7. **Cosses 62409-1** : TE conseille des trous de 1,4 mm et une carte de 3,18 mm ; vérifier la tenue sur 1,6 mm.
8. **Carte 2** : LED L-115WEGW (vérifier l'ordre des couleurs) et potentiomètres PT10**LH**01, pas PT10LV.
9. **Antenne** : connecteur U.FL (IPEX MHF1) ; ne jamais faire émettre U1 sans antenne.
10. **Façons A et A'** : vernis blanc et assemblage **Standard** dans le formulaire JLCPCB ; cocher la
    confirmation du placement ; stocks de R4, R5 (C2077706, 350 le 18/12), D5 et D6.
11. **Port Mouser** : offert à partir de 75 € ; en dessous, estimé à 24 € TTC (montant exact au panier).

## 10. Sources

- Taux de change : [BCE, 18/12/2026](https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml).
- TME : [port et délais](https://www.tme.eu/fr/how-to-buy/7307/Moyens-et-couts-de-transport/),
  [conditions pour les particuliers](https://www.tme.eu/fr/cooperation/terms-of-cooperation---consumer/6386/Cooperation3i/).
- Douane UE 2026 : [LCSC, droit de 3 €](https://www.lcsc.com/help-center/notice/eu-low-value-import-regulations-2026),
  [LCSC, frais de dossier de 2 €](https://www.lcsc.com/help-center/notice/eu-union-handling-fee),
  [FAQ JLCPCB](https://jlcpcb.com/help/article/eu-customs-reform-faq).
- JLCPCB : [tarif d'assemblage](https://jlcpcb.com/help/article/pcb-assembly-price),
  [simulateur](https://cart.jlcpcb.com/quote), [pochoir](https://jlcpcb.com/help/article/how-to-order-a-stencil).
- Port : [Mouser](https://www.mouser.be/fr/new-customers/), [Reichelt](https://www.reichelt.com/fr/fr/shop/service/-12_28),
  [DigiKey](https://www.digikey.fr/fr/help-support/delivery-information/delivery-time-and-cost),
  [Farnell](https://fr.farnell.com/help-informations-de-livraison).
- Relais : [Hongfa HF115F](https://source.hongfa.com/Uploads/Product/PDF/HF115F_en.pdf),
  [Omron G2RL](https://omronfs.omron.com/en_US/ecb/products/pdf/en-g2rl.pdf).
- USB-C : [dessin HRO](https://www.lcsc.com/datasheet/C165948.pdf), [dessin GCT USB4105](https://gct.co/files/drawings/usb4105.pdf).
- LDO : [TI TLV1117LV](https://www.ti.com/lit/ds/symlink/tlv1117lv.pdf).
- ADC de l'ESP32-C6 (0 à 3,3 V à 12 dB) : fiche technique Espressif ESP32-C6, caractéristiques de l'ADC.
