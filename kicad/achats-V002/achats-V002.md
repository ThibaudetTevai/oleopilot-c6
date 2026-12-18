# Achats — carte OléoPilot C6, V002

Prix relevés le 18/12/2026, **indicatifs** (à confirmer au panier) ; 1 $ = 0,93423 € (BCE), TVA 20 %.
Le classeur [achats-V002.xlsx](achats-V002.xlsx) reprend tout avec des formules : changer un prix ou une
quantité met les totaux à jour. Nomenclature technique : [BOM-V002.csv](../production-V002/BOM-V002.csv).

## 1. Budget (€ TTC, vernis blanc)

JLCPCB livre toujours **5 PCB**. « 1 carte » = un jeu de pièces ; « 2 cartes » = deux jeux.

| Façon de faire | 1 carte | 2 cartes | Par carte (2 cartes) |
|---|---:|---:|---:|
| **A. JLCPCB monte les 40 CMS** (assemblage Standard), tu soudes le reste | 203,17 € | 249,92 € | 124,96 € |
| **B. Montage maison** : PCB nus, toute l'électronique chez Mouser | **137,00 €** | **169,08 €** | **84,54 €** |
| Économie du montage maison | 66,17 € | 80,84 € | |

Pour comparaison, le boîtier thermostat Acova 895440 d'origine coûte ≈ 281,00 €. Avec un vernis vert,
la façon A coûterait 136,00 € (1 carte) et 182,75 € (2 cartes).

### 1.1 Détail de la façon A : JLCPCB monte les CMS

| Poste | 1 carte | 2 cartes |
|---|---:|---:|
| JLCPCB, vernis blanc (Standard) : 5 PCB, dont 2 avec les 40 CMS posés | 118,02 € | 118,02 € |
| Douane JLCPCB (provision) | 5,00 € | 5,00 € |
| Mouser : pièces à souder, antenne, sonde, connecteurs, entretoises | 37,00 € | 75,50 € |
| Port Mouser (offert à partir de 75 €) | 24,00 € | 24,00 € |
| Reichelt : PS1 + port | 14,15 € | 20,40 € |
| AliExpress : écran + douane | 5,00 € | 7,00 € |
| **Total** | **203,17 €** | **249,92 €** |

Matériel seul d'une carte, hors frais fixes et port : ≈ 49,07 €.

### 1.2 Détail de la façon B : montage maison

| Poste | 1 carte | 2 cartes |
|---|---:|---:|
| JLCPCB : 5 PCB nus, vernis blanc, HASL sans plomb, port | 18,32 € | 18,32 € |
| Douane JLCPCB (provision) | 5,00 € | 5,00 € |
| Mouser : pièces de la façon A (HT) | 30,83 € | 62,91 € |
| Mouser : 40 CMS et flux (HT, § 3) | 27,95 € | 35,72 € |
| Mouser : panier HT | 58,78 € | 98,64 € |
| Mouser : TVA comprise, port compris | 94,53 € | 118,36 € |
| Reichelt : PS1 + port | 14,15 € | 20,40 € |
| AliExpress : écran + douane | 5,00 € | 7,00 € |
| **Total** | **137,00 €** | **169,08 €** |

Pour 1 carte, le panier Mouser fait 58,78 € HT : le port (≈ 24,00 €) reste dû sous 75 €. Ajouter la pâte à braser (24,90 € HT, § 3.3) fait passer le panier au-dessus : la pâte ne coûte alors que ≈ 5,88 € de plus.

## 2. Couleur du vernis : blanc (choix du 18/12)

Avec un vernis blanc et du HASL sans plomb, le portail JLCPCB n'accepte que l'assemblage **Standard** (observé
le 18/12) ; en vert, l'assemblage **Economic** aurait suffi. Ce surcoût ne concerne que la façon A : la façon B
n'achète que les PCB nus (9,10 $ HT les 5, en blanc).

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

## 3. Montage maison : ce qui change

### 3.1 Les 40 CMS et le flux, chez Mouser

Quantités : 10 pièces pour les résistances et les petites pièces bon marché (palier de prix de 10), sinon une
pièce de rechange. Prix € HT au palier de la quantité commandée.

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

### 3.2 Remplacements (même boîtier, même brochage)

Cinq références posées par JLCPCB sont absentes ou en fin de vie chez Mouser. Les remplaçants vont sur les
mêmes empreintes ; le schéma garde les références d'origine.

| Repère | Référence de la carte | Remplaçant Mouser | Pourquoi il convient |
|---|---|---|---|
| J1 | HRO TYPE-C-31-M-12 | GCT USB4105-GF-A | Pastilles, fentes et trous à ±0,05 mm de l'empreinte HRO ; il dépasse ≈ 0,5 mm de plus du bord (à prévoir pour le boîtier). Pièce HRO exacte : LCSC C165948, 12,63 $ les 5 port compris |
| U2 | AMS1117-3.3 | TI TLV1117LV33DCYR | Même brochage (1 GND, 2 et languette OUT, 3 IN) ; stable avec des condensateurs céramiques ; entrée ≤ 5,5 V, ici ≤ 5 V après D1 ou D3 |
| Q2 | AO3400A | Panjit PJA3400 | Même brochage (1 G, 2 S, 3 D) ; 30 V ; ≤ 60 mΩ à 2,5 V |
| D4, D6 | PESD3V3S1BA | Bourns CDSOD323-T03C | SOD-323 bidirectionnelle 3,3 V, sans sens ; 3 pF au lieu de 35 pF, sans effet sur la sonde et la CTN. Prix relevé en 2025 |
| C12 | Samsung CL21A226MAQNNNE | Murata GRM21BR61E226ME44L | 22 µF 25 V X5R 0805 ; la Samsung est en fin de vie chez Mouser |

### 3.3 Outils et soudure

- Au fer, avec une panne fine : les résistances et condensateurs 0805, les diodes, Q2, U2, U4, U5, SW1, SW2.
- **J1 (USB-C, pas de 0,5 mm)** : la pièce la plus délicate. Beaucoup de flux, souder les 12 plots en tirant la
  goutte, retirer les ponts à la tresse, puis les 4 pattes du blindage. Une pièce de rechange est prévue.
- **U1** : la pastille centrale se soude au fer par les 9 vias de la face arrière (voir la
  [mise en service](../Mise-en-service-V002.md)).
- Option : pochoir JLCPCB + supplément de port ≈ 13,77 €, pâte à braser Chip Quik SMD291AX10T5 ≈ 29,88 € chez Mouser. Utile seulement avec un poste à air chaud ou une plaque chauffante.
- À prévoir si tu ne les as pas : tresse à dessouder, brucelles, loupe, alcool isopropylique.

### 3.4 Liste à coller dans l'outil BOM de Mouser (montage maison, 2 cartes)

```text
ESP32-C6-WROOM-1U-N8;2
3403.0285.11;2
SF-2410SP050W-2;2
G2RL-1A-E DC5;2
B72207S0271K101;2
EEU-FR1A471;2
62409-1;10
61300611121;2
1984620;2
1984617;2
61300811821;2
1502-2;6
WP115WEGW;1
PT10LH01-223A2020-S;2
ANT-2.4-FPC-SH50UF;2
DFR0198;2
302110059935;8
50M020040J005;20
CL21A106KAYNNNE;5
CC0805KRX7R9BB104;10
GRM21BR61E226ME44L;3
CL21B105KBFNNNE;3
SS14-E3/61T;10
1N4148W-7-F;3
CDSOD323-T03C;5
USBLC6-2SC6;3
USB4105-GF-A;3
PJA3400_R1_00001;3
CRCW2512100KFKEG;10
RC0805FR-0710KL;10
RC0805FR-074K7L;10
RC0805FR-072K2L;10
RC0805FR-07100RL;10
RC0805FR-07390RL;10
RC0805FR-07470RL;10
RC0805FR-0722RL;10
RC0805FR-075K1L;10
B3U-1000P;5
TLV1117LV33DCYR;2
LTV-817S-TA1-C;4
SMD291NL;1
```

## 4. Où acheter (pièces communes aux deux façons)

### 4.1 JLCPCB, façon A : 40 CMS posés (22 références, dont 5 Extended)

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

### 4.2 Mouser : pièces à souder, antenne, sonde, connecteurs, entretoises

| Repères | Qté 1 / 2 cartes | Désignation | Référence | PU TTC | Alternative | À savoir |
|---|---:|---|---|---:|---|---|
| U1 | 1 / 2 | Module Wi-Fi 6, BLE 5, Thread, Zigbee ; 8 Mo ; antenne externe (IPEX) | [Espressif ESP32-C6-WROOM-1U-N8](https://www.mouser.fr/fr/ProductDetail/Espressif-Systems/ESP32-C6-WROOM-1U-N8?qs=1Kr7Jg1SGW%2FzPU4G%252ByMwkA%3D%3D) | 5,77 € | DigiKey : 4,69 € HT | Pas le WROOM-1 (antenne intégrée, C5366877). Pastille centrale : par les 9 vias au fer, ou air chaud |
| F1 | 1 / 2 | Fusible CMS T 12,5 A 250 V (UMT-H) | [Schurter 3403.0285.11](https://www.mouser.com/en/ProductDetail/Schurter/3403.0285.11?qs=n51ddIYULBmj1owHJQRSqA%3D%3D) | 3,65 € | DigiKey : 3,36 € HT ; LCSC C3157988 en rupture | Prix Mouser relevé en dollars |
| F2 | 1 / 2 | Fusible CMS T 500 mA 250 V, format 2410 | [Bourns SF-2410SP050W-2](https://www.mouser.fr/ProductDetail/Bourns/SF-2410SP050W-2?qs=55YtniHzbhAbLtmcAyIlLQ%3D%3D) | 0,75 € | DigiKey : 0,98 € TTC ; LCSC C1972859 en rupture |  |
| RL1 | 1 / 2 | Relais 1 contact NO 16 A 250 V~, bobine 5 V | [Omron (Aratas) G2RL-1A-E DC5](https://www.mouser.fr/fr/ProductDetail/Aratas/G2RL-1A-E-DC5?qs=PuRzBkp%252Brz5wBeIvfVDncg%3D%3D) | 3,59 € | RS particuliers : 4,87 € TTC |  |
| RV1 | 1 / 2 | Varistance 275 V~, disque de 7 mm (S07K275) | [TDK B72207S0271K101](https://www.mouser.fr/fr/ProductDetail/TDK/B72207S0271K101?qs=dEfas%2FXlABKLl07P%2FsKndA%3D%3D) | 0,27 € | RS particuliers : 0,63 € TTC, lot de 5 |  |
| C1 | 1 / 2 | Condensateur électrolytique 470 µF 10 V 105 °C, faible ESR, Ø 8 mm, pas de 3,5 mm | [Panasonic EEU-FR1A471](https://www.mouser.fr/c/?q=EEU-FR1A471) | 0,71 € | RS particuliers : 0,37 € TTC, lot de 10 | Pas EEU-FR1A471B (pas de 5 mm) |
| CN1 à CN5 | 5 / 10 | Languette Faston 6,35 mm pour circuit imprimé, 2 pattes | [TE Connectivity 62409-1](https://www.mouser.fr/ProductDetail/TE-Connectivity/62409-1?qs=IvjI65BR3TUikQMnPeOQsA%3D%3D) | 0,21 € | RS particuliers : 0,17 € TTC, lot de 100 | Vérifier la tenue sur une carte de 1,6 mm (épaisseur conseillée par TE) |
| J2 | 1 / 2 | Barrette mâle 1 × 6, pas de 2,54 mm (programmation UART, facultative) | [Würth Elektronik 61300611121](https://www.mouser.fr/fr/ProductDetail/Wurth-Elektronik/61300611121) | 0,35 € | Reichelt MPE 087-1-006 : 0,15 € TTC |  |
| J3 | 1 / 2 | Bornier 3 points, pas de 3,5 mm (sonde d'ambiance) | [Phoenix Contact 1984620](https://eu.mouser.com/en/ProductDetail/Phoenix-Contact/1984620?qs=qPbxTIUfeZanCGLWbKOtjg%3D%3D) | 0,94 € | RS particuliers : 0,92 € TTC | PT 1,5/3-3,5-H |
| J4 | 1 / 2 | Bornier 2 points, pas de 3,5 mm (CTN du corps, option) | [Phoenix Contact 1984617](https://eu.mouser.com/en/ProductDetail/Phoenix-Contact/1984617?qs=ATjOrvm3mOhUrGlJQoUcpQ%3D%3D) | 0,63 € | RS particuliers : 0,61 € TTC | PT 1,5/2-3,5-H |
| J6 | 1 / 2 | Barrette femelle 1 × 8, pas de 2,54 mm, hauteur 8,5 mm (écran) | [Würth Elektronik 61300811821](https://www.mouser.fr/fr/ProductDetail/Wurth-Elektronik/61300811821) | 0,44 € | Reichelt BL1.08 G : 1,00 € TTC | Avec la barrette de l'écran, l'écran est à ≈ 11 mm de la carte |
| TP1 à TP3 | 3 / 6 | Point de test à tourelle | [Keystone 1502-2](https://www.mouser.fr/ProductDetail/Keystone-Electronics/1502-2?qs=U32tdPngY%2FytEYJ%252BipNELQ%3D%3D) | 0,32 € | DigiKey : 0,32 € HT |  |
| LD1 | 0 / 1 | LED bicolore rouge / verte 3 mm, cathode commune | [Kingbright WP115WEGW](https://www.mouser.com/en/ProductDetail/Kingbright/WP115WEGW?qs=58z0TXQGVSQS4S8D3vS%252BYw%3D%3D) | 0,56 € | Carte 1 : LED d'origine réutilisée | Carte 2 seulement. Repérer l'anode verte (côté R15) au multimètre |
| PT1, PT2 | 0 / 2 | Potentiomètre ajustable 10 mm 22 kΩ, réglage latéral (H01) | [Amphenol Piher PT10LH01-223A2020-S](https://www.mouser.com/en/ProductDetail/Amphenol-Piher/PT10LH01-223A2020-S?qs=pCZPOPZMYPgiO3E%2F39trWw%3D%3D) | 0,47 € | Carte 1 : potentiomètres d'origine réutilisés | Carte 2 seulement. Pas la version PT10LV (verticale) |
| Antenne (U1) | 1 / 2 | Antenne FPC 2,4 GHz, câble de 50 mm, connecteur U.FL (IPEX MHF I) | [TE Linx ANT-2.4-FPC-SH50UF](https://eu.mouser.com/en/ProductDetail/TE-Connectivity-Linx-Technologies/ANT-2.4-FPC-SH50UF?qs=t7xnP681wgUaxfW7IAkVBA%3D%3D) | 5,18 € | Seeed FPC A-01 : 0,50 $ + port Seeed | Ne jamais faire émettre U1 sans antenne |
| Sonde (J3) | 1 / 2 | Sonde de température DS18B20 étanche, câble de 1 m | [DFRobot DFR0198](https://eu.mouser.com/en/ProductDetail/DFRobot/DFR0198?qs=Zcin8yvlhnPOt9ZkO3roFQ%3D%3D) | 7,12 € | RS particuliers : 7,46 € TTC ; Otronic : 2,95 € TTC | Deux codes de couleur (A : rouge VCC, noir GND, jaune données ; B : rouge VCC, jaune GND, vert données) |
| H3 à H6 | 4 / 8 | Entretoise nylon hexagonale M2 femelle-femelle, 10 mm | [Essentra 302110059935](https://www.mouser.fr/fr/c/electromechanical/hardware/standoffs-spacers/?product=Spacers&thread%20size=M2&type=Hex) | 1,12 € | Leroy Merlin : kit de 250 pièces, 19,98 € TTC | Écran à ≈ 11 mm : ajouter une rondelle nylon M2 d'≈ 1 mm ou ajuster au montage. Stock faible (73) |
| H3 à H6 | 10 / 20 | Vis nylon M2 × 5 mm | [Essentra 50M020040J005](https://eu.mouser.com/en/c/electromechanical/hardware/screws-fasteners/?material=Nylon&thread%20size=M2) | 0,11 € |  | Prix au palier de 10 |

### 4.3 Reichelt

| Repères | Qté 1 / 2 cartes | Désignation | Référence | PU TTC | Alternative | À savoir |
|---|---:|---|---|---:|---|---|
| PS1 | 1 / 2 | Alimentation AC/DC isolée 5 V 0,6 A (3 W) | [Mean Well IRM-03-5](https://www.reichelt.com/fr/fr/shop/produit/module_snt_3_w_5_v_0_6_a_pcb-203035) | 6,25 € | RS particuliers : 11,02 € TTC | Mouser (709-IRM03-5, ≈ 4,61 € HT) ne la vend qu'aux professionnels : pas aux particuliers de l'UE |

### 4.4 AliExpress

| Repères | Qté 1 / 2 cartes | Désignation | Référence | PU TTC | Alternative | À savoir |
|---|---:|---|---|---:|---|---|
| Écran (J6) | 1 / 2 | Module LCD IPS 1,47" 172 × 320, ST7789V3, SPI, 8 broches au pas de 2,54 (GND, VCC, SCL, SDA, RES, DC, CS, BLK) | [Générique 1,47" TFT 8 broches (« LCD 8P Spliced Type »)](https://fr.aliexpress.com/item/1005012869963181.html) | 2,00 € | Le Waveshare 22224 ne convient pas (connecteur PH2.0, autre format) | Prix variable (1,5 à 2 $). Vérifier l'entraxe des trous (32 × 25 mm sur la carte) |

### 4.5 Option et réemploi

- Option : Sonde CTN 10 kΩ B3950 étanche, câble de 0,5 m (CTN du corps), [ManoMano](https://www.manomano.fr/p/capteur-de-temperature-ntc-10kb3950-de-haute-precision-de-05-metre-cable-de-thermistance-etanche-sonde-de-temperature-89526346) : 9,71 € TTC (lot de 10 : 18,35 € TTC). Limite logicielle de 85 °C.
- Réemploi sur la carte 1 : PT1 et PT2 (potentiomètres 22 kΩ d'origine, avec leurs axes), LD1 (LED
  bicolore d'origine), cosses femelles du faisceau du radiateur.
- Facultatif : adaptateur USB-série 3,3 V pour J2, si la programmation par l'USB-C ne fonctionne pas.

### 4.6 Liste à coller dans l'outil BOM de Mouser (façon A, 2 cartes)

```text
ESP32-C6-WROOM-1U-N8;2
3403.0285.11;2
SF-2410SP050W-2;2
G2RL-1A-E DC5;2
B72207S0271K101;2
EEU-FR1A471;2
62409-1;10
61300611121;2
1984620;2
1984617;2
61300811821;2
1502-2;6
WP115WEGW;1
PT10LH01-223A2020-S;2
ANT-2.4-FPC-SH50UF;2
DFR0198;2
302110059935;8
50M020040J005;20
```

## 5. À vérifier avant de commander

1. **Façon A** : vernis blanc et assemblage **Standard** dans le formulaire JLCPCB (§ 2) ; cocher la
   confirmation du placement ; stocks de R4, R5 (C2077706, 350 le 18/12), D5 et D6.
2. **Façon B** : prix Mouser relevés par des index datés (onglet Montage maison) ; vérifier au panier, surtout
   CDSOD323-T03C (relevé de 2025) et LTV-817S-TA1-C (relevé de 2025).
3. **Écran** : prendre le module **8 broches au pas de 2,54** dans l'ordre GND, VCC, SCL, SDA, RES, DC, CS, BLK
   (celui de J6). Comparer ses trous de fixation à l'entraxe de H3 à H6 sur la carte (32 × 25 mm) ; à défaut,
   il tient sur la seule barrette J6. Le Waveshare 22224 ne convient pas : connecteur PH2.0, autre format.
4. **Entretoises** : l'écran est à ≈ 11 mm de la carte (J6 de 8,5 mm + 2,5 mm de la barrette de l'écran) ;
   avec des entretoises de 10 mm, ajouter une rondelle nylon M2 d'≈ 1 mm ou ajuster au montage.
5. **PS1** : Mouser ne vend l'IRM-03-5 qu'aux professionnels. Si E-media a un numéro de TVA, une commande
   professionnelle permettrait de la prendre chez Mouser (≈ 4,61 € HT) et d'éviter le port Reichelt.
6. **C1** : EEU-FR1A471 (pas de 3,5 mm), pas EEU-FR1A471B (pas de 5 mm).
7. **Cosses 62409-1** : vérifier leur tenue sur une carte de 1,6 mm.
8. **Potentiomètres de rechange** : PT10**LH**01 (réglage latéral, empreinte H01), pas PT10LV.
9. **Sonde DFR0198** : deux codes de couleur selon le lot (voir § 4.2) ; J3 : 1 = +3V3, 2 = données, 3 = GND.
10. **Antenne** : connecteur U.FL (IPEX MHF I) ; ne jamais faire émettre U1 sans antenne.
11. **Port Mouser** : offert à partir de 75 € ; en dessous, estimé à 24 € TTC (montant exact au panier).

## 6. Sources

- Taux de change : [BCE, 18/12/2026](https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml).
- JLCPCB : [tarif d'assemblage](https://jlcpcb.com/help/article/pcb-assembly-price),
  [simulateur](https://cart.jlcpcb.com/quote), [pochoir](https://jlcpcb.com/help/article/how-to-order-a-stencil),
  [douane](https://jlcpcb.com/help/article/eu-customs-reform-faq).
- Port : [Mouser](https://www.mouser.be/fr/new-customers/), [Reichelt](https://www.reichelt.com/fr/fr/shop/service/-12_28),
  [DigiKey](https://www.digikey.fr/fr/help-support/delivery-information/delivery-time-and-cost).
- USB-C : [dessin HRO](https://www.lcsc.com/datasheet/C165948.pdf), [dessin GCT USB4105](https://gct.co/files/drawings/usb4105.pdf).
- LDO : [TI TLV1117LV](https://www.ti.com/lit/ds/symlink/tlv1117lv.pdf).
- Écran Waveshare 22224 (non retenu) : [fiche](https://www.waveshare.com/1.47inch-lcd-module.htm).
