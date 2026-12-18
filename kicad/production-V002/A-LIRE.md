# Fabrication, version V002 (18/12/2026, 13 h 06)

Fichiers produits à partir de la carte `..\V002\radiateur-acova.kicad_pcb`, enregistrée le 18/12/2026 à 13 h 06
(SHA-256 `bdaa9b0295a2fcd3…505a84fc7a7968d2`), et du schéma `..\V002\radiateur-acova.kicad_sch` (16/12/2026 ;
présentation refaite par fonctions le 18/12, netlist identique : seul le PDF du schéma a été régénéré).
Ils remplacent ceux du 17/12 à 18 h 40.

## Contrôles

| Contrôle | Résultat |
|---|---|
| DRC de KiCad | 0 erreur, 0 liaison manquante. 36 avertissements connus : 22 sérigraphies coupées par le bord ou la fente, 6 empreintes différentes de la bibliothèque, 8 écarts de parité (champ LCSC absent de D5, D6 et F1 ; 3 fiches techniques ; H1 et H2 sans symbole) |
| Contrôleur `controle_pcb.py` (règles R1 à R28) | 4 écarts, tous R25 sur les pastilles de blindage de J1 (empreinte HRO, exception acceptée) |
| Konnect `validate_for_manufacturing` (JLCPCB) | READY, 0 problème |
| Gerber et perçages, relus au rendu ([apercu-gerbers-V002.png](apercu-gerbers-V002.png)) | Cuivre, masque, pâte, sérigraphie et contour cohérents. 2 couches, 1,6 mm, cuivre 35 µm (1 oz), vernis blanc, sérigraphie noire (les couleurs ne figurent pas dans les Gerber : elles se choisissent à la commande). 443 trous : 435 métallisés, 8 non métallisés |
| BOM et CPL | 40 repères, 26 références LCSC, tous en face avant ; les mêmes repères dans la BOM et dans le CPL |
| Orientation des 40 pièces posées par JLCPCB | Toutes bonnes (voir plus bas) |

## Fichiers

| Fichier | Usage |
|---|---|
| [radiateur-acova-V002-JLCPCB-gerbers.zip](radiateur-acova-V002-JLCPCB-gerbers.zip) | Circuit imprimé, à envoyer à JLCPCB : Gerber, perçages et couche de pâte F.Paste (pochoir) |
| [BOM-JLCPCB-PCBA-V002.csv](BOM-JLCPCB-PCBA-V002.csv) et [CPL-JLCPCB-PCBA-V002.csv](CPL-JLCPCB-PCBA-V002.csv) | Pose par JLCPCB de 40 CMS, face avant |
| [BOM-soudure-main-V002.csv](BOM-soudure-main-V002.csv) | Pièces à souder à la main : traversants, U1, F1, F2 |
| [BOM-V002.csv](BOM-V002.csv) | Nomenclature complète (colonne « Pose ») |
| [radiateur-acova-pcb-1-1-V002.pdf](radiateur-acova-pcb-1-1-V002.pdf) | Face avant à l'échelle 1, en noir et blanc : à imprimer à 100 % pour poser les pièces dessus |
| [radiateur-acova-schema-V002.pdf](radiateur-acova-schema-V002.pdf) | Schéma, découpé par fonctions (18/12) |
| [controle-orientation-pieces-V002.png](controle-orientation-pieces-V002.png) | Contrôle des 40 pièces, une par une |
| [controle-orientation-carte-V002.png](controle-orientation-carte-V002.png) | Les mêmes, à leur place sur la carte |
| [apercu-gerbers-V002.png](apercu-gerbers-V002.png) | Rendu des Gerber |
| `gerbers\` | Contenu du ZIP |
| [achats-V002.md](../achats-V002/achats-V002.md) et [achats-V002.xlsx](../achats-V002/achats-V002.xlsx) | Liste d'achat : fournisseurs, prix, budget |
| [Mise-en-service-V002.md](../Mise-en-service-V002.md) | Liste de mise en service, étape par étape |

## Orientation des pièces posées par JLCPCB

Méthode : l'empreinte LCSC (EasyEDA) de chaque pièce est placée comme l'indique le CPL (position et rotation), puis
comparée aux pastilles de KiCad.

- **40 pièces sur 40** : chaque pastille LCSC tombe sur la pastille KiCad de même numéro, et aucune autre rotation
  ne convient.
- Écart maximal entre centres de pastilles :
  - 0,05 mm pour les condensateurs, 0,09 à 0,10 mm pour les résistances ;
  - 0,155 mm pour D4 et D6, 0,165 mm pour J1, 0,18 mm pour U2 ;
  - 0,235 mm pour U4 et U5 : l'empreinte KiCad, faite pour 8 mm d'isolement, est plus large que celle de LCSC.
- La fonction des broches a été vérifiée sur la fiche LCSC : cathode des diodes, G, S et D de Q2, GND, VOUT et VIN
  de U2, broches de D5 et de J1, optocoupleurs (C109227 = LTV-817S, même brochage que le PC817).

Dans l'aperçu de placement de JLCPCB, la carte est vue de dessus, potentiomètres en haut. Vérifie chaque ligne avant
de payer :

| Pièce | Rotation (CPL) | Ce que l'aperçu doit montrer |
|---|---|---|
| D1 (SS14) | 270 | Bague (cathode) en haut |
| D2 (1N4148W) | 0 | Bague à gauche |
| D3 (SS14) | 180 | Bague à droite |
| D4, D6 (PESD3V3S1BA) | 0 | Diodes bidirectionnelles : le sens est indifférent |
| D5 (USBLC6-2SC6) | 270 | Point de la broche 1 en haut à gauche, côté J1 |
| Q2 (AO3400A) | 90 | Patte seule (drain) en bas |
| U2 (AMS1117-3.3) | 180 | 3 pattes à gauche, languette à droite |
| U4, U5 (PC817C) | 0 | Point de la broche 1 en bas à gauche, côté 230 V |
| J1 (USB-C) | 270 | Ouverture vers le bord gauche ; ergots et pattes de blindage dans leurs trous |
| SW1, SW2 (B3U-1000P) | 90 | Pattes sur leurs pastilles (pas de sens électrique) |
| Résistances et condensateurs CMS | — | Non polarisés : seulement sur leurs pastilles |

## Changements depuis la version du 17/12 (18 h 40)

- Ton routage du 17/12 au soir (UART redressés, LCD, /BOOT, /EN, /FP_M, /FP_P, +3V3, Q2-G, D1-A), corrigé le 18/12
  à 09 h 40 : /EN refait, D1 remonté de 0,16 mm, vias GND de U4 et U5, coutures.
- Tes retouches de 10 h 26 : +3V3 vers J3 redressé, coin de /LCD_SCL, creux de D+ supprimé, via VBUS de J1 déplacée.
- Deux corrections à 13 h 06, pour les règles R6 et R10 du contrôleur :
  - via +3V3 de J3 en (151,2 ; 86,0), dans l'axe de J3.1 : plus de micro-segment ;
  - via GND de J1.A12/B1 descendue en (108,6 ; 79,6) : 0,41 mm bord à bord avec la via VBUS.
- Bilan : 478 pistes, 375 vias.
- CPL, trois lignes changées :
  - D1 : Mid Y −106,84, car la pièce a bougé ;
  - U2 : Mid X 142,5. Le corps est centré : l'écart maximal sur ses 4 pastilles passe de 0,36 à 0,18 mm ;
  - J1 : Mid X 104,414. Les ergots et les pattes de blindage tombent dans leurs trous à 0,15 mm près, quelle que soit
    la convention de JLCPCB (origine de l'empreinte ou centre des pastilles).
- Les trois BOM sont inchangées.

## Commande JLCPCB

- Circuit : 2 couches, 1,6 mm, cuivre extérieur **1 oz**, vernis **blanc** (confirmé le 18/12), sérigraphie noire,
  HASL sans plomb.
- Assemblage : **Standard**, face avant (« Top side ») : avec ce vernis et ce HASL, JLCPCB ne propose pas l'Economic
  (67 € de plus, voir la [liste d'achat](../achats-V002/achats-V002.md)). JLCPCB peut demander des rails ou un panneau
  (carte de 60 mm de large). Cocher la confirmation du placement (0,45 $).
- **Montage maison** (tu soudes aussi les CMS) : commander seulement les PCB, sans assemblage ; pochoir en option.
  Pièces chez TME, sauf F1 et F2 chez Mouser : § 3 de la [liste d'achat](../achats-V002/achats-V002.md).
- Après l'envoi de la BOM et du CPL, ouvre l'aperçu de placement et contrôle chaque pièce du tableau ci-dessus.
- En principe, le pochoir dépose aussi de la pâte sur U1, F1 et F2, que JLCPCB ne pose pas : leurs pastilles
  arriveront étamées.

## Approvisionnement (état du 15/12/2026, à revérifier le jour de la commande)

- **U1, ESP32-C6-WROOM-1U-N8** (C18212191) : absent du catalogue JLCPCB, à souder à la main (air chaud). Ne pas
  accepter C5366877 à la place : c'est le WROOM-1, à antenne intégrée.
- **F1, Schurter UMT-H 3403.0285.11** : pas de référence LCSC, à souder à la main.
- **F2** (C1972859) : en rupture chez JLCPCB, à souder à la main.
- **D5** (C2827654, pièce « Extended ») et **D6** (C7472904) : vérifier le stock. **R4, R5** (C2077706) : 350 en
  stock le 18/12.
- Autres pièces (soudure à la main, écran, antenne, sonde) : [liste d'achat](../achats-V002/achats-V002.md).

## Soudure à la main : pièces polarisées

- **C1** (chimique de 8 mm) : patte + dans la pastille carrée, du côté du « + » de la sérigraphie.
- **LD1** (LED bicolore d'origine) : la patte commune (cathode, GND) va au milieu.
- Liste complète : [BOM-soudure-main-V002.csv](BOM-soudure-main-V002.csv).

## Points restants

- Le cartouche de la carte indique encore « Indice N », et le fichier de travail des Gerber aussi. C'est sans effet
  sur la fabrication ; à changer dans KiCad (Fichier → Mise en page).
- Toute carte doit être relue par une personne qualifiée avant sa première mise sous tension.

Ne pas utiliser les dossiers `production-indice-M`, `production-indice-N`, `production-indice-O` et `jlcpcb` : ce sont
d'anciennes versions.
