# -*- coding: utf-8 -*-
"""Nomenclature d'achat de la carte OléoPilot C6 (V002) : classeur XLSX à formules + fiche Markdown.

Deux façons de faire :
- JLCPCB monte les 40 CMS (vernis blanc, assemblage Standard) ;
- montage maison : PCB nus de JLCPCB, toute l'électronique chez Mouser.
Les deux fichiers viennent des mêmes données : leurs montants concordent.
"""
import os
import re

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

DOSSIER = r"G:\OneDrive\Documents\Radiateur-Acova-TAQ-100-078-1\kicad\achats-V002"
XLSX = os.path.join(DOSSIER, "achats-V002.xlsx")
MD = os.path.join(DOSSIER, "achats-V002.md")

DATE = "18/12/2026"
TAUX = 0.93423            # 1 USD en EUR (BCE du 18/12/2026 : 1 EUR = 1,0704 USD)
TVA = 0.20
MOUSER_SEUIL_HT = 75.0    # port offert à partir de ce montant
MOUSER_PORT_TTC = 24.0    # estimation sous le seuil, à confirmer au panier
REICHELT_PORT = 7.90      # DPD France, colis jusqu'à 10 kg
ALI_DOUANE = 3.0          # droit de douane UE par catégorie d'article (depuis le 1er juillet 2026)
JLC_DOUANE = 5.0          # provision : 3 € par code SH + 2 € de frais UE éventuels
PCB_USD = 9.10            # 5 PCB nus, vernis blanc, HASL sans plomb (simulateur JLCPCB du 18/12)
PORT_JLC_USD = 7.24       # Global Standard vers la France
POCHOIR_USD = 7.22        # pochoir sans cadre, 0,12 mm
PORT_POCHOIR_USD = 5.06   # supplément de port si le pochoir part avec les PCB
PATE_HT = 24.90           # Chip Quik SMD291AX10T5 chez Mouser
ORIGINE = 281.0           # boîtier thermostat Acova 895440

SECTIONS = {
    "A": "A. CMS posés par JLCPCB",
    "B": "B. À souder à la main",
    "C": "C. Modules et accessoires",
    "D": "D. Options (non comptées)",
}

LIGNES = []


def ligne(sec, rep, qte, desig, fab, mpn, fourn, ref_f, pu, dev, base, q1, q2, lien, alt="", rem=""):
    LIGNES.append(dict(sec=sec, rep=rep, qte=qte, desig=desig, fab=fab, mpn=mpn, fourn=fourn, ref_f=ref_f,
                       pu=pu, dev=dev, base=base, q1=q1, q2=q2, lien=lien, alt=alt, rem=rem))


def jlc(rep, qte, desig, fab, mpn, lcsc, cat, usd, rem=""):
    ligne("A", rep, qte, desig, fab, mpn, "JLCPCB", f"{lcsc} ({cat})", usd, "USD", "HT", qte, 2 * qte,
          f"https://jlcpcb.com/partdetail/{lcsc}", "", rem)


# --- A. CMS posés par JLCPCB (prix JLCPCB, USD HT, premier palier, 18/12/2026) -----------------------
jlc("C2, C11", 2, "Condensateur céramique 10 µF 25 V X5R 0805", "Samsung", "CL21A106KAYNNNE", "C15850", "Basic", 0.0220,
    "Pièces facturées avec l'assemblage : 2 cartes au minimum")
jlc("C6, C7, C8, C14", 4, "Condensateur céramique 100 nF 50 V X7R 0805", "Yageo", "CC0805KRX7R9BB104", "C49678", "Basic", 0.0137)
jlc("C12", 1, "Condensateur céramique 22 µF 25 V X5R 0805", "Samsung", "CL21A226MAQNNNE", "C45783", "Basic", 0.0621)
jlc("C13", 1, "Condensateur céramique 1 µF 50 V X7R 0805", "Samsung", "CL21B105KBFNNNE", "C28323", "Basic", 0.0232)
jlc("D1, D3", 2, "Diode Schottky 40 V 1 A, SMA", "MDD", "SS14", "C2480", "Basic", 0.0189)
jlc("D2", 1, "Diode de roue libre 1N4148W, SOD-123", "Semtech", "1N4148W", "C81598", "Basic", 0.0122)
jlc("D4, D6", 2, "Diode ESD 3,3 V, SOD-323 (D4 : option sonde)", "TECH PUBLIC", "PESD3V3S1BA", "C7472904", "Extended", 0.0261)
jlc("D5", 1, "Protection ESD USB, SOT-23-6", "TECH PUBLIC", "USBLC6-2SC6", "C2827654", "Extended", 0.0446)
jlc("J1", 1, "Prise USB-C 16 broches, CMS", "HRO", "TYPE-C-31-M-12", "C165948", "Extended", 0.1859)
jlc("Q2", 1, "MOSFET N 30 V, SOT-23 (commande du relais)", "AOS", "AO3400A", "C20917", "Basic", 0.0780)
jlc("R4, R5", 2, "Résistance 100 kΩ 1 % 2512 (fil pilote)", "Vishay", "CRCW2512100KFKEG", "C2077706", "Extended", 0.1343,
    "Stock JLCPCB faible : 350 le 18/12")
jlc("R6, R7, R21, R26", 4, "Résistance 10 kΩ 1 % 0805", "UNI-ROYAL", "0805W8F1002T5E", "C17414", "Basic", 0.0031)
jlc("R8, R14", 2, "Résistance 4,7 kΩ 1 % 0805", "UNI-ROYAL", "0805W8F4701T5E", "C17673", "Basic", 0.0023)
jlc("R9, R10, R11", 3, "Résistance 2,2 kΩ 1 % 0805", "UNI-ROYAL", "0805W8F2201T5E", "C17520", "Basic", 0.0034)
jlc("R13, R20", 2, "Résistance 100 Ω 1 % 0805", "UNI-ROYAL", "0805W8F1000T5E", "C17408", "Basic", 0.0032)
jlc("R15", 1, "Résistance 390 Ω 1 % 0805 (LED verte)", "UNI-ROYAL", "0805W8F3900T5E", "C17655", "Basic", 0.0021)
jlc("R16", 1, "Résistance 470 Ω 1 % 0805 (LED rouge)", "UNI-ROYAL", "0805W8F4700T5E", "C17710", "Basic", 0.0029)
jlc("R22, R23", 2, "Résistance 22 Ω 0805 (USB D−, D+)", "UNI-ROYAL", "0805W8F220JT5E", "C17561", "Basic", 0.0040)
jlc("R24, R25", 2, "Résistance 5,1 kΩ 1 % 0805 (USB CC1, CC2)", "UNI-ROYAL", "0805W8F5101T5E", "C27834", "Basic", 0.0027)
jlc("SW1, SW2", 2, "Bouton poussoir CMS (RST, BOOT)", "Omron", "B3U-1000P", "C231329", "Extended", 0.1612)
jlc("U2", 1, "Régulateur LDO 3,3 V 1 A, SOT-223", "AMS", "AMS1117-3.3", "C6186", "Basic", 0.2002)
jlc("U4, U5", 2, "Optocoupleur type PC817C, SMDIP-4 (fil pilote)", "Lite-On", "LTV-817S-TA1-C", "C109227", "Basic", 0.0744)
NB_A = len(LIGNES)

# --- B. À souder à la main ---------------------------------------------------------------------------
M = "Mouser"
ligne("B", "U1", 1, "Module Wi-Fi 6, BLE 5, Thread, Zigbee ; 8 Mo ; antenne externe (IPEX)", "Espressif",
      "ESP32-C6-WROOM-1U-N8", M, "ESP32-C6-WROOM-1U-N8", 4.81, "EUR", "HT", 1, 2,
      "https://www.mouser.fr/fr/ProductDetail/Espressif-Systems/ESP32-C6-WROOM-1U-N8?qs=1Kr7Jg1SGW%2FzPU4G%252ByMwkA%3D%3D",
      "DigiKey : 4,69 € HT", "Pas le WROOM-1 (antenne intégrée, C5366877). Pastille centrale : par les 9 vias au fer, ou air chaud")
ligne("B", "F1", 1, "Fusible CMS T 12,5 A 250 V (UMT-H)", "Schurter", "3403.0285.11", M, "3403.0285.11", 3.26, "USD", "HT", 1, 2,
      "https://www.mouser.com/en/ProductDetail/Schurter/3403.0285.11?qs=n51ddIYULBmj1owHJQRSqA%3D%3D",
      "DigiKey : 3,36 € HT ; LCSC C3157988 en rupture", "Prix Mouser relevé en dollars")
ligne("B", "F2", 1, "Fusible CMS T 500 mA 250 V, format 2410", "Bourns", "SF-2410SP050W-2", M, "SF-2410SP050W-2",
      0.628, "EUR", "HT", 1, 2,
      "https://www.mouser.fr/ProductDetail/Bourns/SF-2410SP050W-2?qs=55YtniHzbhAbLtmcAyIlLQ%3D%3D",
      "DigiKey : 0,98 € TTC ; LCSC C1972859 en rupture")
ligne("B", "PS1", 1, "Alimentation AC/DC isolée 5 V 0,6 A (3 W)", "Mean Well", "IRM-03-5", "Reichelt", "article 203035",
      6.25, "EUR", "TTC", 1, 2,
      "https://www.reichelt.com/fr/fr/shop/produit/module_snt_3_w_5_v_0_6_a_pcb-203035",
      "RS particuliers : 11,02 € TTC",
      "Mouser (709-IRM03-5, ≈ 4,61 € HT) ne la vend qu'aux professionnels : pas aux particuliers de l'UE")
ligne("B", "RL1", 1, "Relais 1 contact NO 16 A 250 V~, bobine 5 V", "Omron (Aratas)", "G2RL-1A-E DC5", M, "G2RL-1A-E-DC5",
      2.99, "EUR", "HT", 1, 2,
      "https://www.mouser.fr/fr/ProductDetail/Aratas/G2RL-1A-E-DC5?qs=PuRzBkp%252Brz5wBeIvfVDncg%3D%3D",
      "RS particuliers : 4,87 € TTC")
ligne("B", "RV1", 1, "Varistance 275 V~, disque de 7 mm (S07K275)", "TDK", "B72207S0271K101", M, "B72207S0271K101",
      0.222, "EUR", "HT", 1, 2,
      "https://www.mouser.fr/fr/ProductDetail/TDK/B72207S0271K101?qs=dEfas%2FXlABKLl07P%2FsKndA%3D%3D",
      "RS particuliers : 0,63 € TTC, lot de 5")
ligne("B", "C1", 1, "Condensateur électrolytique 470 µF 10 V 105 °C, faible ESR, Ø 8 mm, pas de 3,5 mm", "Panasonic",
      "EEU-FR1A471", M, "EEU-FR1A471", 0.59, "EUR", "HT", 1, 2, "https://www.mouser.fr/c/?q=EEU-FR1A471",
      "RS particuliers : 0,37 € TTC, lot de 10", "Pas EEU-FR1A471B (pas de 5 mm)")
ligne("B", "CN1 à CN5", 5, "Languette Faston 6,35 mm pour circuit imprimé, 2 pattes", "TE Connectivity", "62409-1", M,
      "62409-1", 0.172, "EUR", "HT", 5, 10,
      "https://www.mouser.fr/ProductDetail/TE-Connectivity/62409-1?qs=IvjI65BR3TUikQMnPeOQsA%3D%3D",
      "RS particuliers : 0,17 € TTC, lot de 100", "Vérifier la tenue sur une carte de 1,6 mm (épaisseur conseillée par TE)")
ligne("B", "J2", 1, "Barrette mâle 1 × 6, pas de 2,54 mm (programmation UART, facultative)", "Würth Elektronik",
      "61300611121", M, "710-61300611121", 0.293, "EUR", "HT", 1, 2,
      "https://www.mouser.fr/fr/ProductDetail/Wurth-Elektronik/61300611121",
      "Reichelt MPE 087-1-006 : 0,15 € TTC")
ligne("B", "J3", 1, "Bornier 3 points, pas de 3,5 mm (sonde d'ambiance)", "Phoenix Contact", "1984620", M,
      "1984620", 0.781, "EUR", "HT", 1, 2,
      "https://eu.mouser.com/en/ProductDetail/Phoenix-Contact/1984620?qs=qPbxTIUfeZanCGLWbKOtjg%3D%3D",
      "RS particuliers : 0,92 € TTC", "PT 1,5/3-3,5-H")
ligne("B", "J4", 1, "Bornier 2 points, pas de 3,5 mm (CTN du corps, option)", "Phoenix Contact", "1984617", M,
      "1984617", 0.524, "EUR", "HT", 1, 2,
      "https://eu.mouser.com/en/ProductDetail/Phoenix-Contact/1984617?qs=ATjOrvm3mOhUrGlJQoUcpQ%3D%3D",
      "RS particuliers : 0,61 € TTC", "PT 1,5/2-3,5-H")
ligne("B", "J6", 1, "Barrette femelle 1 × 8, pas de 2,54 mm, hauteur 8,5 mm (écran)", "Würth Elektronik", "61300811821",
      M, "710-61300811821", 0.364, "EUR", "HT", 1, 2,
      "https://www.mouser.fr/fr/ProductDetail/Wurth-Elektronik/61300811821",
      "Reichelt BL1.08 G : 1,00 € TTC", "Avec la barrette de l'écran, l'écran est à ≈ 11 mm de la carte")
ligne("B", "TP1 à TP3", 3, "Point de test à tourelle", "Keystone", "1502-2", M, "1502-2", 0.265, "EUR", "HT", 3, 6,
      "https://www.mouser.fr/ProductDetail/Keystone-Electronics/1502-2?qs=U32tdPngY%2FytEYJ%252BipNELQ%3D%3D",
      "DigiKey : 0,32 € HT")
ligne("B", "LD1", 1, "LED bicolore rouge / verte 3 mm, cathode commune", "Kingbright", "WP115WEGW", M, "WP115WEGW",
      0.50, "USD", "HT", 0, 1,
      "https://www.mouser.com/en/ProductDetail/Kingbright/WP115WEGW?qs=58z0TXQGVSQS4S8D3vS%252BYw%3D%3D",
      "Carte 1 : LED d'origine réutilisée",
      "Carte 2 seulement. Repérer l'anode verte (côté R15) au multimètre")
ligne("B", "PT1, PT2", 2, "Potentiomètre ajustable 10 mm 22 kΩ, réglage latéral (H01)", "Amphenol Piher",
      "PT10LH01-223A2020-S", M, "PT10LH01-223A2020-S", 0.42, "USD", "HT", 0, 2,
      "https://www.mouser.com/en/ProductDetail/Amphenol-Piher/PT10LH01-223A2020-S?qs=pCZPOPZMYPgiO3E%2F39trWw%3D%3D",
      "Carte 1 : potentiomètres d'origine réutilisés",
      "Carte 2 seulement. Pas la version PT10LV (verticale)")

# --- C. Modules et accessoires ---------------------------------------------------------------------------
ligne("C", "Écran (J6)", 1, "Module LCD IPS 1,47\" 172 × 320, ST7789V3, SPI, 8 broches au pas de 2,54 "
      "(GND, VCC, SCL, SDA, RES, DC, CS, BLK)", "Générique", "1,47\" TFT 8 broches (« LCD 8P Spliced Type »)",
      "AliExpress", "1005012869963181", 2.00, "EUR", "TTC", 1, 2,
      "https://fr.aliexpress.com/item/1005012869963181.html",
      "Le Waveshare 22224 ne convient pas (connecteur PH2.0, autre format)",
      "Prix variable (1,5 à 2 $). Vérifier l'entraxe des trous (32 × 25 mm sur la carte)")
ligne("C", "Antenne (U1)", 1, "Antenne FPC 2,4 GHz, câble de 50 mm, connecteur U.FL (IPEX MHF I)", "TE Linx",
      "ANT-2.4-FPC-SH50UF", M, "ANT-2.4-FPC-SH50UF", 4.32, "EUR", "HT", 1, 2,
      "https://eu.mouser.com/en/ProductDetail/TE-Connectivity-Linx-Technologies/ANT-2.4-FPC-SH50UF?qs=t7xnP681wgUaxfW7IAkVBA%3D%3D",
      "Seeed FPC A-01 : 0,50 $ + port Seeed", "Ne jamais faire émettre U1 sans antenne")
ligne("C", "Sonde (J3)", 1, "Sonde de température DS18B20 étanche, câble de 1 m", "DFRobot", "DFR0198", M, "DFR0198",
      5.93, "EUR", "HT", 1, 2,
      "https://eu.mouser.com/en/ProductDetail/DFRobot/DFR0198?qs=Zcin8yvlhnPOt9ZkO3roFQ%3D%3D",
      "RS particuliers : 7,46 € TTC ; Otronic : 2,95 € TTC",
      "Deux codes de couleur (A : rouge VCC, noir GND, jaune données ; B : rouge VCC, jaune GND, vert données)")
ligne("C", "H3 à H6", 4, "Entretoise nylon hexagonale M2 femelle-femelle, 10 mm", "Essentra", "302110059935", M,
      "144-302110059935", 0.932, "EUR", "HT", 4, 8,
      "https://www.mouser.fr/fr/c/electromechanical/hardware/standoffs-spacers/?product=Spacers&thread%20size=M2&type=Hex",
      "Leroy Merlin : kit de 250 pièces, 19,98 € TTC",
      "Écran à ≈ 11 mm : ajouter une rondelle nylon M2 d'≈ 1 mm ou ajuster au montage. Stock faible (73)")
ligne("C", "H3 à H6", 8, "Vis nylon M2 × 5 mm", "Essentra", "50M020040J005", M, "144-50M020040J005",
      0.095, "EUR", "HT", 10, 20,
      "https://eu.mouser.com/en/c/electromechanical/hardware/screws-fasteners/?material=Nylon&thread%20size=M2",
      "", "Prix au palier de 10")

# --- D. Options -----------------------------------------------------------------------------------------
ligne("D", "Sonde (J4)", 1, "Sonde CTN 10 kΩ B3950 étanche, câble de 0,5 m (CTN du corps)", "Générique",
      "NTC 10K B3950", "ManoMano", "89526346", 9.71, "EUR", "TTC", 0, 0,
      "https://www.manomano.fr/p/capteur-de-temperature-ntc-10kb3950-de-haute-precision-de-05-metre-cable-de-thermistance-etanche-sonde-de-temperature-89526346",
      "lot de 10 : 18,35 € TTC", "Limite logicielle de 85 °C")

# --- Montage maison : CMS et flux chez Mouser (€ HT, au palier de la quantité commandée) ------------------
DIY = []


def diy(rep, qte, desig, fab, mpn, ref_m, remplace, q1, q2, pu, src, lien, rem=""):
    DIY.append(dict(rep=rep, qte=qte, desig=desig, fab=fab, mpn=mpn, ref_m=ref_m, remplace=remplace,
                    q1=q1, q2=q2, pu=pu, src=src, lien=lien, rem=rem))


MF = "https://www.mouser.fr/fr/ProductDetail/"
diy("C2, C11", 2, "Condensateur céramique 10 µF 25 V X5R 0805", "Samsung", "CL21A106KAYNNNE", "187-CL21A106KAYNNNE",
    "", 3, 5, 0.318, "FR 10/11/2026", MF + "Samsung-Electro-Mechanics/CL21A106KAYNNNE")
diy("C6, C7, C8, C14", 4, "Condensateur céramique 100 nF 50 V X7R 0805", "Yageo", "CC0805KRX7R9BB104",
    "603-CC805KRX7R9BB104", "", 10, 10, 0.103, "Europe 13/12/2026",
    "https://eu.mouser.com/en/ProductDetail/YAGEO/CC0805KRX7R9BB104?qs=vTakOoo5QyLx0lXWgVtRhQ%3D%3D", "Palier de 10")
diy("C12", 1, "Condensateur céramique 22 µF 25 V X5R 0805", "Murata", "GRM21BR61E226ME44L", "81-GRM21BR61E226ME4L",
    "Samsung CL21A226MAQNNNE (en fin de vie chez Mouser)", 2, 3, 0.639, "FR 17/12/2026",
    MF + "Murata-Electronics/GRM21BR61E226ME44L", "Même valeur, tension, diélectrique et boîtier")
diy("C13", 1, "Condensateur céramique 1 µF 50 V X7R 0805", "Samsung", "CL21B105KBFNNNE", "187-CL21B105KBFNNNE",
    "", 2, 3, 0.138, "FR 22/09/2026", MF + "Samsung-Electro-Mechanics/CL21B105KBFNNNE")
diy("D1, D3", 2, "Diode Schottky 40 V 1 A, SMA", "Vishay", "SS14-E3/61T", "625-SS14-E3", "SS14 (MDD)", 10, 10, 0.246,
    "Europe 06/07/2026", "https://www.mouser.fr/ProductDetail/Vishay-General-Semiconductor/SS14-E3-61T",
    "Palier de 10")
diy("D2", 1, "Diode de roue libre 1N4148W, SOD-123", "Diodes Inc.", "1N4148W-7-F", "621-1N4148W-F", "", 2, 3, 0.16,
    "FR 03/12/2026", MF + "Diodes-Incorporated/1N4148W-7-F")
diy("D4, D6", 2, "Diode ESD bidirectionnelle 3,3 V, SOD-323", "Bourns", "CDSOD323-T03C", "652-CDSOD323-T03C",
    "PESD3V3S1BA (non stocké chez Mouser)", 3, 5, 0.894, "Europe 26/12/2025 (ancien)",
    MF + "Bourns/CDSOD323-T03C", "Même boîtier, sans sens ; 3 pF au lieu de 35 pF, sans effet ici")
diy("D5", 1, "Protection ESD USB, SOT-23-6", "STMicroelectronics", "USBLC6-2SC6", "511-USBLC6-2SC6", "", 2, 3, 0.31,
    "FR 02/03/2026", "https://www.mouser.fr/c/circuit-protection/?series=USBLC6-2")
diy("J1", 1, "Prise USB-C 16 broches, CMS", "GCT", "USB4105-GF-A", "640-USB4105-GF-A",
    "HRO TYPE-C-31-M-12 (absent chez Mouser)", 2, 3, 0.80, "FR 19/08/2026",
    "https://www.mouser.fr/fr/c/connectors/?series=USB4105",
    "Pastilles, trous et fentes à ±0,05 mm de l'empreinte HRO de la carte ; dépasse ≈ 0,5 mm de plus du bord")
diy("Q2", 1, "MOSFET N 30 V, SOT-23 (commande du relais)", "Panjit", "PJA3400_R1_00001", "241-PJA3400_R1_00001",
    "AO3400A (AOS)", 2, 3, 0.361, "FR 28/09/2026", "https://www.mouser.fr/ProductDetail/Panjit/PJA3400_R1_00001",
    "Même brochage (1 G, 2 S, 3 D) ; ≤ 60 mΩ à 2,5 V")
diy("R4, R5", 2, "Résistance 100 kΩ 1 % 2512 (fil pilote)", "Vishay", "CRCW2512100KFKEG", "71-CRCW2512-100K-E3", "",
    10, 10, 0.089, "FR 03/07/2026", "https://www.mouser.fr/ProductDetail/Vishay/CRCW2512100KFKEG", "Palier de 10")
for rep, n, val, code, ref_m, pu, src, url in (
        ("R6, R7, R21, R26", 4, "10 kΩ", "RC0805FR-0710KL", "603-RC0805FR-0710KL", 0.018, "FR 11/09/2026",
         "https://www.mouser.fr/ProductDetail/YAGEO/RC0805FR-0710KL"),
        ("R8, R14", 2, "4,7 kΩ", "RC0805FR-074K7L", "603-RC0805FR-074K7L", 0.018, "FR 23/10/2026",
         MF + "YAGEO/RC0805FR-074K7L"),
        ("R9, R10, R11", 3, "2,2 kΩ", "RC0805FR-072K2L", "603-RC0805FR-072K2L", 0.017, "FR 07/07/2026",
         "https://www.mouser.fr/ProductDetail/YAGEO/RC0805FR-072K2L"),
        ("R13, R20", 2, "100 Ω", "RC0805FR-07100RL", "603-RC0805FR-07100RL", 0.021, "FR 12/12/2026",
         MF + "YAGEO/RC0805FR-07100RL"),
        ("R15", 1, "390 Ω", "RC0805FR-07390RL", "603-RC0805FR-07390RL", 0.018, "FR 21/06/2026",
         "https://www.mouser.fr/ProductDetail/YAGEO/RC0805FR-07390RL"),
        ("R16", 1, "470 Ω", "RC0805FR-07470RL", "603-RC0805FR-07470RL", 0.018, "FR 05/09/2026",
         MF + "YAGEO/RC0805FR-07470RL"),
        ("R22, R23", 2, "22 Ω", "RC0805FR-0722RL", "603-RC0805FR-0722RL", 0.018, "Europe 07/06/2026",
         "https://eu.mouser.com/ProductDetail/YAGEO/RC0805FR-0722RL"),
        ("R24, R25", 2, "5,1 kΩ", "RC0805FR-075K1L", "603-RC0805FR-075K1L", 0.011, "Europe 07/04/2026",
         "https://eu.mouser.com/ProductDetail/YAGEO/RC0805FR-075K1L")):
    diy(rep, n, f"Résistance {val} 1 % 0805", "Yageo", code, ref_m, "", 10, 10, pu, src, url, "Palier de 10")
diy("SW1, SW2", 2, "Bouton poussoir CMS (RST, BOOT)", "Omron", "B3U-1000P", "653-B3U-1000P", "", 3, 5, 0.92,
    "FR 23/07/2026", "https://www.mouser.fr/en/ProductDetail/Omron-Electronics/B3U-1000P")
diy("U2", 1, "Régulateur LDO 3,3 V 1 A, SOT-223", "Texas Instruments", "TLV1117LV33DCYR", "595-TLV1117LV33DCYR",
    "AMS1117-3.3 (absent chez Mouser)", 1, 2, 0.435, "FR 09/12/2026", MF + "Texas-Instruments/TLV1117LV33DCYR",
    "Même brochage (1 GND, 2 et languette OUT, 3 IN), stable avec céramique ; entrée ≤ 5,5 V (ici ≤ 5 V)")
diy("U4, U5", 2, "Optocoupleur type PC817C, SMDIP-4 (fil pilote)", "Lite-On", "LTV-817S-TA1-C", "859-LTV-817S-TA1-C",
    "", 2, 4, 0.335, "FR 23/09/2025 (ancien)", "https://www.mouser.fr/ProductDetail/LITEON/LTV-817S-TA1-C")
diy("Flux", 0, "Flux pâteux sans nettoyage, seringue de 5 cc (indispensable pour l'USB-C)", "Chip Quik", "SMD291NL",
    "910-SMD291NL", "", 1, 1, 9.86, "FR 11/06/2026", "https://www.mouser.fr/ProductDetail/Chip-Quik/SMD291NL",
    "Un seul pour toutes les cartes")

# --- JLCPCB : fabrication et assemblage (USD HT), tarif publié le 22/10/2026 ----------------------------
CARTES = 2
PCB = 5
SOUDURES = 105            # soudures CMS par carte, comptées sur les empreintes
REFS = NB_A
REFS_EXT = sum(1 for l in LIGNES[:NB_A] if "Extended" in l["ref_f"])
SURFACE_CM2 = 78.0        # 60 × 130 mm


def pu_ht(l):
    v = l["pu"] * (TAUX if l["dev"] == "USD" else 1.0)
    return v / (1 + TVA) if l["base"] == "TTC" else v


def pu_ttc(l):
    return pu_ht(l) * (1 + TVA)


COMPOSANTS_USD = sum(l["qte"] * l["pu"] for l in LIGNES[:NB_A])


def jlcpcb(economic):
    smt = SOUDURES * CARTES * 0.0016
    postes = [
        ("PCB nus : 5 ex., 60 × 130 mm, 2 couches, 1,6 mm, 1 oz, HASL sans plomb", PCB_USD, PCB_USD,
         "Simulateur JLCPCB du 18/12, sans Gerber"),
        ("Mise en route", 8.18, 25.56, ""),
        ("Pochoir", 1.53, 8.21, ""),
        ("Soudures CMS", smt, smt, f"{SOUDURES} soudures par carte × 0,0016 $"),
        ("Minimum d'assemblage par carte", 0.0, max(0.0, 0.48 * CARTES - smt), "Standard : 0,48 $ par carte au minimum"),
        ("Chargement des bobines", REFS_EXT * 3.07, REFS * 1.53,
         f"Economic : {REFS_EXT} réf. Extended × 3,07 $ ; Standard : {REFS} réf. × 1,53 $"),
        ("Gabarits", 0.0, 16.42, "Standard, 1 à 29 cartes : 2 gabarits à 8,21 $"),
        ("Emballage", 0.0, 0.5 + 0.00003 * SURFACE_CM2 * CARTES, ""),
        ("Confirmation du placement (option conseillée)", 0.45, 0.45, "Contrôle des orientations avant production"),
        ("Composants (2 cartes)", COMPOSANTS_USD * CARTES, COMPOSANTS_USD * CARTES, "Hors pertes éventuelles"),
        ("Transport Global Standard (estimation)", PORT_JLC_USD, PORT_JLC_USD, ""),
    ]
    i = 1 if economic else 2
    usd = sum(p[i] for p in postes)
    ht = usd * TAUX
    return postes, usd, ht, ht * TVA, ht * (1 + TVA)


POSTES, ECO_USD, ECO_HT, ECO_TVA, ECO_TTC = jlcpcb(True)
_, STD_USD, STD_HT, STD_TVA, STD_TTC = jlcpcb(False)


def somme(fourn=None, sec=None, col="q1"):
    return sum(l[col] * pu_ttc(l) for l in LIGNES
               if (fourn is None or l["fourn"] == fourn) and (sec is None or l["sec"] == sec))


def port_mouser(ht):
    return 0.0 if ht >= MOUSER_SEUIL_HT else MOUSER_PORT_TTC


def budget_jlc(col):
    """JLCPCB monte les 40 CMS (vernis blanc, Standard)."""
    mouser = somme("Mouser", col=col)
    pm = port_mouser(mouser / (1 + TVA))
    reichelt = somme("Reichelt", col=col)
    ali = somme("AliExpress", col=col)
    commun = JLC_DOUANE + mouser + pm + reichelt + REICHELT_PORT + ali + ALI_DOUANE
    return dict(mouser=mouser, port_mouser=pm, reichelt=reichelt, ali=ali,
                blanc=STD_TTC + commun, vert=ECO_TTC + commun)


def budget_diy(col):
    """Montage maison : PCB nus de JLCPCB, électronique chez Mouser."""
    commun_ht = somme("Mouser", col=col) / (1 + TVA)
    diy_ht = sum(d[col] * d["pu"] for d in DIY)
    panier_ht = commun_ht + diy_ht
    pm = port_mouser(panier_ht)
    mouser = panier_ht * (1 + TVA) + pm
    pcb = (PCB_USD + PORT_JLC_USD) * TAUX * (1 + TVA)
    reichelt = somme("Reichelt", col=col) + REICHELT_PORT
    ali = somme("AliExpress", col=col) + ALI_DOUANE
    total = pcb + JLC_DOUANE + mouser + reichelt + ali
    return dict(commun_ht=commun_ht, diy_ht=diy_ht, panier_ht=panier_ht, port_mouser=pm, mouser=mouser, pcb=pcb,
                reichelt=reichelt, ali=ali, total=total)


B1, B2 = budget_jlc("q1"), budget_jlc("q2")
D1, D2 = budget_diy("q1"), budget_diy("q2")
POCHOIR_TTC = (POCHOIR_USD + PORT_POCHOIR_USD) * TAUX * (1 + TVA)
PATE_TTC = PATE_HT * (1 + TVA)

# Hypothèses : (clé, libellé, valeur, source, lien, format) ; les formules y renvoient par la clé
HYP = [
    ("taux", "Taux de change : 1 USD en EUR", TAUX, "BCE, 18/12/2026 : 1 EUR = 1,0704 USD",
     "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml", "0.00000"),
    ("tva", "TVA", TVA, "France", None, "0%"),
    ("seuil", "Mouser : port offert à partir de (€)", MOUSER_SEUIL_HT, "« La plupart des commandes de plus de 75 € »",
     "https://www.mouser.be/fr/new-customers/", "0.00"),
    ("port_mouser", "Mouser : port sous le seuil (€ TTC)", MOUSER_PORT_TTC,
     "Estimation : montant exact affiché au panier", None, "0.00"),
    ("port_reichelt", "Reichelt : port DPD France (€ TTC)", REICHELT_PORT, "Colis jusqu'à 10 kg",
     "https://www.reichelt.com/fr/fr/shop/service/-12_28", "0.00"),
    ("douane_ali", "AliExpress : droit de douane UE (€ par catégorie d'article)", ALI_DOUANE,
     "Réforme UE des petits colis, depuis le 1er juillet 2026", None, "0.00"),
    ("douane_jlc", "JLCPCB : douane et frais UE (€, provision)", JLC_DOUANE, "3 € par code SH + 2 € éventuels",
     "https://jlcpcb.com/help/article/eu-customs-reform-faq", "0.00"),
    ("pcb_usd", "JLCPCB : 5 PCB nus, vernis blanc, HASL sans plomb ($ HT)", PCB_USD,
     "Simulateur du 18/12 : 3,80 cartes + 4,00 ingénierie + 1,30 finition", "https://cart.jlcpcb.com/quote", "0.00"),
    ("port_jlc_usd", "JLCPCB : port Global Standard vers la France ($)", PORT_JLC_USD,
     "Un tarif promotionnel de 1,50 $ est parfois affiché", None, "0.00"),
    ("pochoir_usd", "JLCPCB : pochoir sans cadre 0,12 mm ($ HT, option)", POCHOIR_USD, "Simulateur du 18/12",
     "https://jlcpcb.com/help/article/how-to-order-a-stencil", "0.00"),
    ("port_pochoir_usd", "JLCPCB : supplément de port avec le pochoir ($)", PORT_POCHOIR_USD,
     "12,30 $ au lieu de 7,24 $", None, "0.00"),
    ("pate_ht", "Pâte à braser Chip Quik SMD291AX10T5 (€ HT, option)", PATE_HT, "Mouser 910-SMD291AX10T5",
     "https://www.mouser.fr/ProductDetail/Chip-Quik/SMD291AX10T5", "0.00"),
    ("digikey", "DigiKey : port sous 75 € (€, pour comparaison)", 25.0, "Offert à partir de 75 €",
     "https://www.digikey.fr/fr/help-support/delivery-information/delivery-time-and-cost", "0.00"),
    ("origine", "Boîtier thermostat Acova 895440 d'origine (€)", ORIGINE, "Pour comparaison", None, "0.00"),
]
HREF = {k: f"'Hypothèses'!$B${4 + i}" for i, (k, *_r) in enumerate(HYP)}


# --- Classeur XLSX -------------------------------------------------------------------------------------
def creer_xlsx():
    wb = Workbook()
    gras = Font(bold=True)
    titre = Font(bold=True, size=14)
    sous_titre = Font(bold=True, size=12, color="1F4E78")
    entete_fill = PatternFill("solid", fgColor="1F4E78")
    entete_font = Font(bold=True, color="FFFFFF")
    total_fill = PatternFill("solid", fgColor="FFF2CC")
    couleurs = {"A": "DDEBF7", "B": "E2EFDA", "C": "FCE4D6", "D": "EDEDED"}
    fin = Side(style="thin", color="BFBFBF")
    bord = Border(left=fin, right=fin, top=fin, bottom=fin)
    eur = '#,##0.00 "€"'
    usd = '#,##0.00 "$"'
    lien_font = Font(color="0563C1", underline="single")
    H = HREF

    def entetes(ws, row, noms):
        for c, n in enumerate(noms, 1):
            x = ws.cell(row=row, column=c, value=n)
            x.fill, x.font, x.border = entete_fill, entete_font, bord
            x.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")

    def ligne_tab(ws, row, vals, fmt=None, total=False, ncol=4):
        for c, v in enumerate(vals, 1):
            x = ws.cell(row=row, column=c, value=v)
            if fmt and c in (2, 3):
                x.number_format = fmt
            if total:
                x.font = gras
        for c in range(1, ncol + 1):
            ws.cell(row=row, column=c).border = bord
            if total:
                ws.cell(row=row, column=c).fill = total_fill

    def lien(cell, url, texte="fiche"):
        cell.value = texte
        cell.hyperlink = url
        cell.font = lien_font

    ws_s = wb.active
    ws_s.title = "Synthèse"

    # Nomenclature
    ws = wb.create_sheet("Nomenclature")
    ws["A1"] = f"OléoPilot C6 (V002) — nomenclature d'achat, prix du {DATE}"
    ws["A1"].font = titre
    ws["A2"] = ("Scénario « JLCPCB monte les CMS ». Prix dans la devise d'origine (colonne J) ; conversion et TVA dans "
                "l'onglet Hypothèses. Modifier J, K, L, O ou Q : les montants se recalculent.")
    noms = ["N°", "Section", "Repères", "Qté / carte", "Désignation", "Fabricant", "Référence fabricant",
            "Fournisseur", "Réf. fournisseur", "Prix unitaire", "Devise", "Base", "PU € HT", "PU € TTC",
            "Qté 1 carte", "Coût 1 carte € TTC", "Qté 2 cartes", "Coût 2 cartes € TTC", "Lien",
            "Alternative", "Remarques"]
    entetes(ws, 3, noms)
    r0 = 4
    for i, l in enumerate(LIGNES):
        r = r0 + i
        vals = [i + 1, SECTIONS[l["sec"]], l["rep"], l["qte"], l["desig"], l["fab"], l["mpn"], l["fourn"],
                l["ref_f"], l["pu"], l["dev"], l["base"],
                f'=IF(K{r}="USD",J{r}*{H["taux"]},J{r})/IF(L{r}="TTC",1+{H["tva"]},1)',
                f"=M{r}*(1+{H['tva']})", l["q1"], f"=O{r}*N{r}", l["q2"], f"=Q{r}*N{r}",
                None, l["alt"], l["rem"]]
        for c, v in enumerate(vals, 1):
            x = ws.cell(row=r, column=c, value=v)
            x.border = bord
            x.alignment = Alignment(vertical="top", wrap_text=c in (3, 5, 7, 9, 20, 21))
        ws.cell(row=r, column=2).fill = PatternFill("solid", fgColor=couleurs[l["sec"]])
        ws.cell(row=r, column=10).number_format = "0.0000" if l["dev"] == "USD" else "0.000"
        for c in (13, 14, 16, 18):
            ws.cell(row=r, column=c).number_format = eur
        lien(ws.cell(row=r, column=19), l["lien"])
    rt = r0 + len(LIGNES)
    ws.cell(row=rt, column=5, value="Total (pièces JLCPCB comprises, hors frais et port)").font = gras
    ws.cell(row=rt, column=16, value=f"=SUM(P{r0}:P{rt - 1})")
    ws.cell(row=rt, column=18, value=f"=SUM(R{r0}:R{rt - 1})")
    for c in range(1, len(noms) + 1):
        ws.cell(row=rt, column=c).fill = total_fill
        ws.cell(row=rt, column=c).border = bord
    for c in (16, 18):
        ws.cell(row=rt, column=c).number_format = eur
        ws.cell(row=rt, column=c).font = gras
    for c, w in enumerate([5, 22, 16, 7, 46, 16, 24, 13, 20, 10, 7, 6, 11, 11, 7, 12, 7, 12, 7, 34, 48], 1):
        ws.column_dimensions[get_column_letter(c)].width = w
    ws.row_dimensions[3].height = 32
    ws.freeze_panes = "D4"
    ws.auto_filter.ref = f"A3:U{rt - 1}"
    fin_a = r0 + NB_A - 1

    # Montage maison
    wd = wb.create_sheet("Montage maison")
    wd["A1"] = "Montage maison : PCB nus de JLCPCB, toute l'électronique chez Mouser"
    wd["A1"].font = titre
    wd["A2"] = ("Les 40 CMS de la section A sont achetés chez Mouser et soudés à la main. Les pièces Mouser de "
                "l'onglet Nomenclature (sections B et C) sont communes aux deux façons de faire. PU = prix € HT au "
                "palier de la quantité commandée.")
    nd = ["N°", "Repères", "Qté / carte", "Désignation", "Fabricant", "Référence fabricant", "Réf. Mouser",
          "Remplace", "Qté 1 carte", "PU € HT", "Coût 1 carte € HT", "Qté 2 cartes", "Coût 2 cartes € HT",
          "Prix relevé (index)", "Lien", "Remarques"]
    entetes(wd, 4, nd)
    d0 = 5
    for i, d in enumerate(DIY):
        r = d0 + i
        vals = [i + 1, d["rep"], d["qte"] or None, d["desig"], d["fab"], d["mpn"], d["ref_m"], d["remplace"],
                d["q1"], d["pu"], f"=I{r}*J{r}", d["q2"], f"=L{r}*J{r}", d["src"], None, d["rem"]]
        for c, v in enumerate(vals, 1):
            x = wd.cell(row=r, column=c, value=v)
            x.border = bord
            x.alignment = Alignment(vertical="top", wrap_text=c in (2, 4, 6, 7, 8, 14, 16))
        wd.cell(row=r, column=10).number_format = "0.000"
        for c in (11, 13):
            wd.cell(row=r, column=c).number_format = eur
        lien(wd.cell(row=r, column=15), d["lien"])
    dt = d0 + len(DIY)
    wd.cell(row=dt, column=4, value="Sous-total CMS et flux (€ HT)").font = gras
    wd.cell(row=dt, column=11, value=f"=SUM(K{d0}:K{dt - 1})")
    wd.cell(row=dt, column=13, value=f"=SUM(M{d0}:M{dt - 1})")
    for c in range(1, len(nd) + 1):
        wd.cell(row=dt, column=c).fill = total_fill
        wd.cell(row=dt, column=c).border = bord
    for c in (11, 13):
        wd.cell(row=dt, column=c).number_format = eur
        wd.cell(row=dt, column=c).font = gras

    rb = dt + 2
    wd.cell(row=rb, column=1, value="Budget du montage maison").font = sous_titre
    entetes(wd, rb + 1, ["Poste", "1 carte", "2 cartes", "Remarque"])
    nom = "Nomenclature"
    r = rb + 2
    k = {}
    lignes_d = [
        ("commun", "Pièces Mouser de la nomenclature (€ HT)",
         f'=SUMIFS({nom}!$P:$P,{nom}!$H:$H,"Mouser")/(1+{H["tva"]})',
         f'=SUMIFS({nom}!$R:$R,{nom}!$H:$H,"Mouser")/(1+{H["tva"]})', "U1, fusibles, relais, connecteurs, sonde…"),
        ("cms", "CMS et flux du montage maison (€ HT)", f"=K{dt}", f"=M{dt}", "Tableau ci-dessus"),
        ("panier", "Panier Mouser (€ HT)", None, None, ""),
        ("port", "Port Mouser (€ TTC)", None, None, "Offert à partir de 75 €"),
        ("mouser", "Mouser, TVA et port compris (€ TTC)", None, None, ""),
        ("pcb", "JLCPCB : 5 PCB nus + port (€ TTC)",
         f"=({H['pcb_usd']}+{H['port_jlc_usd']})*{H['taux']}*(1+{H['tva']})",
         f"=({H['pcb_usd']}+{H['port_jlc_usd']})*{H['taux']}*(1+{H['tva']})", "Vernis blanc, HASL sans plomb"),
        ("douane_jlc", "Douane JLCPCB (provision)", f"={H['douane_jlc']}", f"={H['douane_jlc']}", ""),
        ("reichelt", "Reichelt : PS1 + port", f'=SUMIFS({nom}!$P:$P,{nom}!$H:$H,"Reichelt")+{H["port_reichelt"]}',
         f'=SUMIFS({nom}!$R:$R,{nom}!$H:$H,"Reichelt")+{H["port_reichelt"]}', "Mouser : professionnels seulement"),
        ("ali", "AliExpress : écran + douane", f'=SUMIFS({nom}!$P:$P,{nom}!$H:$H,"AliExpress")+{H["douane_ali"]}',
         f'=SUMIFS({nom}!$R:$R,{nom}!$H:$H,"AliExpress")+{H["douane_ali"]}', ""),
        ("total", "Total du montage maison (€ TTC)", None, None, ""),
        ("par_carte", "Par carte (€ TTC)", None, None, ""),
    ]
    for cle, *_r in lignes_d:
        k[cle] = r
        r += 1
    formules = {
        "panier": (f"=B{k['commun']}+B{k['cms']}", f"=C{k['commun']}+C{k['cms']}"),
        "port": (f"=IF(B{k['panier']}>={H['seuil']},0,{H['port_mouser']})",
                 f"=IF(C{k['panier']}>={H['seuil']},0,{H['port_mouser']})"),
        "mouser": (f"=B{k['panier']}*(1+{H['tva']})+B{k['port']}", f"=C{k['panier']}*(1+{H['tva']})+C{k['port']}"),
        "total": (f"=B{k['mouser']}+B{k['pcb']}+B{k['douane_jlc']}+B{k['reichelt']}+B{k['ali']}",
                  f"=C{k['mouser']}+C{k['pcb']}+C{k['douane_jlc']}+C{k['reichelt']}+C{k['ali']}"),
        "par_carte": (f"=B{k['total']}", f"=C{k['total']}/2"),
    }
    for cle, lib, f1, f2, rem in lignes_d:
        if cle in formules:
            f1, f2 = formules[cle]
        ligne_tab(wd, k[cle], [lib, f1, f2, rem], eur, total=cle in ("total", "par_carte"))
    ro = k["par_carte"] + 2
    wd.cell(row=ro, column=1, value="Options (non comptées)").font = sous_titre
    entetes(wd, ro + 1, ["Option", "Montant", "", "Remarque"])
    ligne_tab(wd, ro + 2, ["Pochoir JLCPCB + supplément de port (€ TTC)",
                           f"=({H['pochoir_usd']}+{H['port_pochoir_usd']})*{H['taux']}*(1+{H['tva']})", None,
                           "Utile avec la pâte et l'air chaud ou une plaque chauffante"], eur)
    ligne_tab(wd, ro + 3, ["Pâte à braser Chip Quik SMD291AX10T5 (€ TTC)", f"={H['pate_ht']}*(1+{H['tva']})", None,
                           "Chez Mouser : aide aussi à dépasser 75 € (port offert)"], eur)
    for c, w in enumerate([44, 14, 14, 40, 16, 22, 22, 30, 9, 9, 12, 9, 12, 20, 7, 50], 1):
        wd.column_dimensions[get_column_letter(c)].width = w
    wd.row_dimensions[4].height = 32
    wd.freeze_panes = "C5"
    diy_total, diy_carte = k["total"], k["par_carte"]

    # JLCPCB
    wj = wb.create_sheet("JLCPCB")
    wj["A1"] = "JLCPCB : fabrication des PCB et assemblage des CMS (USD HT)"
    wj["A1"].font = titre
    wj["A2"] = "Tarif publié par JLCPCB (mis à jour le 22/10/2026) ; devis à refaire avec les Gerber, la BOM et le CPL."
    param = [("Cartes montées", CARTES), ("PCB fabriqués", PCB), ("Soudures CMS par carte", SOUDURES),
             ("Références CMS", REFS), ("Dont références Extended", REFS_EXT),
             ("Composants par carte (USD)", f"=SUMPRODUCT(Nomenclature!D{r0}:D{fin_a},Nomenclature!J{r0}:J{fin_a})"),
             ("Surface d'une carte (cm²)", SURFACE_CM2)]
    for i, (n, v) in enumerate(param):
        wj.cell(row=4 + i, column=1, value=n)
        wj.cell(row=4 + i, column=2, value=v).border = bord
    wj["B9"].number_format = "0.0000"
    entetes(wj, 12, ["Poste", "Economic (vernis vert, comparaison)", "Standard (vernis blanc, retenu)", "Remarque"])
    f_jlc = {
        "PCB nus : 5 ex., 60 × 130 mm, 2 couches, 1,6 mm, 1 oz, HASL sans plomb": (f"={H['pcb_usd']}", f"={H['pcb_usd']}"),
        "Soudures CMS": ("=$B$6*$B$4*0.0016", "=$B$6*$B$4*0.0016"),
        "Minimum d'assemblage par carte": (0.0, "=MAX(0,0.48*$B$4-C16)"),
        "Chargement des bobines": ("=$B$8*3.07", "=$B$7*1.53"),
        "Emballage": (0.0, "=0.5+0.00003*$B$10*$B$4"),
        "Composants (2 cartes)": ("=$B$9*$B$4", "=$B$9*$B$4"),
        "Transport Global Standard (estimation)": (f"={H['port_jlc_usd']}", f"={H['port_jlc_usd']}"),
    }
    r = 13
    for nom_p, e, s_, rem in POSTES:
        fe, fs = f_jlc.get(nom_p, (e, s_))
        ligne_tab(wj, r, [nom_p, fe, fs, rem], usd)
        r += 1
    rs = r
    tot_j = [("Sous-total HT ($)", f"=SUM(B13:B{rs - 1})", f"=SUM(C13:C{rs - 1})", usd),
             ("Sous-total HT (€)", f"=B{rs}*{H['taux']}", f"=C{rs}*{H['taux']}", eur),
             ("TVA (€)", f"=B{rs + 1}*{H['tva']}", f"=C{rs + 1}*{H['tva']}", eur),
             ("Total TTC (€)", f"=B{rs + 1}+B{rs + 2}", f"=C{rs + 1}+C{rs + 2}", eur),
             ("Douane et frais UE (provision, €)", f"={H['douane_jlc']}", f"={H['douane_jlc']}", eur),
             ("Total livré (€)", f"=B{rs + 3}+B{rs + 4}", f"=C{rs + 3}+C{rs + 4}", eur)]
    for i, (n, fe, fs, fmt) in enumerate(tot_j):
        ligne_tab(wj, rs + i, [n, fe, fs, ""], fmt, total=True)
    jlc_ttc = rs + 3
    wj.cell(row=rs + 7, column=1, value=("Choix du 18/12 : vernis blanc, assemblage Standard (avec un vernis blanc et "
                                          "du HASL sans plomb, le portail n'accepte que le Standard, observé le 18/12). "
                                          "JLCPCB peut demander des rails ou un panneau (60 mm de large) : à voir au devis."))
    for c, w in enumerate([52, 22, 22, 60], 1):
        wj.column_dimensions[get_column_letter(c)].width = w

    # Panier Mouser
    wm = wb.create_sheet("Panier Mouser")
    wm["A1"] = "Panier Mouser (outil « BOM » de mouser.fr : importer ou coller référence + quantité)"
    wm["A1"].font = titre
    entetes(wm, 3, ["Référence fabricant", "Réf. Mouser", "Fabricant", "JLCPCB monte : 1 carte", "JLCPCB monte : 2 cartes",
                    "Montage maison : 1 carte", "Montage maison : 2 cartes", "Repères", "Désignation"])
    r = 4
    for l in LIGNES:
        if l["fourn"] == "Mouser":
            ref_m = l["ref_f"] if re.match(r"^\d{2,3}-", l["ref_f"]) else ""
            vals = [l["mpn"], ref_m, l["fab"], l["q1"], l["q2"], l["q1"], l["q2"], l["rep"], l["desig"]]
            for c, v in enumerate(vals, 1):
                wm.cell(row=r, column=c, value=v).border = bord
            r += 1
    for d in DIY:
        vals = [d["mpn"], d["ref_m"], d["fab"], 0, 0, d["q1"], d["q2"], d["rep"], d["desig"]]
        for c, v in enumerate(vals, 1):
            wm.cell(row=r, column=c, value=v).border = bord
        r += 1
    for c, w in enumerate([24, 22, 18, 12, 12, 12, 12, 16, 60], 1):
        wm.column_dimensions[get_column_letter(c)].width = w
    wm.row_dimensions[3].height = 32

    # Hypothèses
    wh = wb.create_sheet("Hypothèses")
    wh["A1"] = "Hypothèses et sources"
    wh["A1"].font = titre
    entetes(wh, 3, ["Paramètre", "Valeur", "Source ou remarque"])
    for i, (cle, n, v, s_, u, fmt) in enumerate(HYP):
        rr = 4 + i
        wh.cell(row=rr, column=1, value=n).border = bord
        x = wh.cell(row=rr, column=2, value=v)
        x.border = bord
        x.number_format = fmt
        y = wh.cell(row=rr, column=3, value=s_)
        y.border = bord
        if u:
            y.hyperlink = u
            y.font = lien_font
    rr = 4 + len(HYP) + 1
    notes = ["Prix relevés le 18/12/2026, indicatifs : les pages Mouser et DigiKey ont été lues par des index de "
             "recherche (date de chaque relevé dans l'onglet Montage maison).",
             "Prix JLCPCB : composants au premier palier, tarif d'assemblage publié (lien ci-dessous).",
             "Réemploi sur la carte 1 : PT1, PT2 (potentiomètres 22 kΩ d'origine) et LD1 (LED bicolore d'origine).",
             "Les cosses femelles du faisceau du radiateur sont réutilisées."]
    for n in notes:
        wh.cell(row=rr, column=1, value=n)
        rr += 1
    x = wh.cell(row=rr, column=1)
    lien(x, "https://jlcpcb.com/help/article/pcb-assembly-price", "Tarif d'assemblage JLCPCB")
    for c, w in enumerate([58, 12, 70], 1):
        wh.column_dimensions[get_column_letter(c)].width = w

    # Synthèse
    s = ws_s
    s["A1"] = f"OléoPilot C6 (V002) — budget d'achat, prix du {DATE}"
    s["A1"].font = titre
    s["A2"] = ("Montants en € TTC. JLCPCB livre toujours 5 PCB. « 1 carte » = un jeu de pièces ; « 2 cartes » = deux "
               "jeux. Vernis blanc.")
    s["A4"] = "Deux façons de faire"
    s["A4"].font = sous_titre
    entetes(s, 5, ["Poste", "1 carte", "2 cartes", "Remarque"])
    # rangées du détail « JLCPCB monte », numérotées d'avance pour les formules du comparatif
    rd0 = 13
    det = [
        ("jlc", "JLCPCB, vernis blanc (Standard) : PCB + 40 CMS posés", f"=JLCPCB!C{jlc_ttc}", f"=JLCPCB!C{jlc_ttc}",
         "Retenu le 18/12 ; 2 cartes montées"),
        ("douane_jlc", "Douane JLCPCB (provision)", f"={H['douane_jlc']}", f"={H['douane_jlc']}", ""),
        ("mouser", "Mouser : pièces à souder, antenne, sonde, connecteurs, entretoises",
         f'=SUMIFS({nom}!$P:$P,{nom}!$H:$H,"Mouser")', f'=SUMIFS({nom}!$R:$R,{nom}!$H:$H,"Mouser")', ""),
        ("port_mouser", "Port Mouser", None, None, "Offert à partir de 75 €"),
        ("reichelt", "Reichelt : PS1", f'=SUMIFS({nom}!$P:$P,{nom}!$H:$H,"Reichelt")',
         f'=SUMIFS({nom}!$R:$R,{nom}!$H:$H,"Reichelt")', "Mouser : professionnels seulement"),
        ("port_reichelt", "Port Reichelt", f"={H['port_reichelt']}", f"={H['port_reichelt']}", ""),
        ("ali", "AliExpress : écran", f'=SUMIFS({nom}!$P:$P,{nom}!$H:$H,"AliExpress")',
         f'=SUMIFS({nom}!$R:$R,{nom}!$H:$H,"AliExpress")', ""),
        ("douane_ali", "Douane AliExpress", f"={H['douane_ali']}", f"={H['douane_ali']}", ""),
    ]
    rr = {cle: rd0 + 1 + i for i, (cle, *_r) in enumerate(det)}
    rt_j = rd0 + 1 + len(det)
    comp = [
        ("JLCPCB monte les 40 CMS (vernis blanc, Standard)", f"=B{rt_j}", f"=C{rt_j}", "Détail ci-dessous"),
        ("Montage maison, électronique chez Mouser", f"='Montage maison'!B{diy_total}",
         f"='Montage maison'!C{diy_total}", "Détail dans l'onglet Montage maison"),
        ("Économie du montage maison", "=B6-B7", "=C6-C7", ""),
        ("Par carte : JLCPCB monte les CMS", "=B6", "=C6/2", ""),
        ("Par carte : montage maison", "=B7", "=C7/2", ""),
    ]
    for i, (n, f1, f2, rem) in enumerate(comp):
        ligne_tab(s, 6 + i, [n, f1, f2, rem], eur, total=i in (0, 1))
    s.cell(row=rd0 - 1, column=1, value="Détail : JLCPCB monte les CMS").font = sous_titre
    entetes(s, rd0, ["Poste", "1 carte", "2 cartes", "Remarque"])
    for cle, lib, f1, f2, rem in det:
        if cle == "port_mouser":
            f1 = f"=IF(B{rr['mouser']}/(1+{H['tva']})>={H['seuil']},0,{H['port_mouser']})"
            f2 = f"=IF(C{rr['mouser']}/(1+{H['tva']})>={H['seuil']},0,{H['port_mouser']})"
        ligne_tab(s, rr[cle], [lib, f1, f2, rem], eur)
    ligne_tab(s, rt_j, ["Total", f"=SUM(B{rd0 + 1}:B{rt_j - 1})", f"=SUM(C{rd0 + 1}:C{rt_j - 1})", ""], eur, total=True)
    ligne_tab(s, rt_j + 1, ["Pour comparaison : même total avec un vernis vert (Economic)",
                            f"=B{rt_j}-B{rr['jlc']}+JLCPCB!B{jlc_ttc}", f"=C{rt_j}-C{rr['jlc']}+JLCPCB!B{jlc_ttc}",
                            "Non retenu"], eur)
    rsec = rt_j + 3
    entetes(s, rsec, ["Matériel par section (hors frais et port)", "1 carte", "2 cartes", "Remarque"])
    secs = [("A", "Pièces seules, comprises dans la commande JLCPCB"), ("B", "Carte 1 : PT1, PT2 et LD1 réutilisés"),
            ("C", "")]
    for i, (kk, rem) in enumerate(secs):
        ligne_tab(s, rsec + 1 + i, [SECTIONS[kk], f'=SUMIFS({nom}!$P:$P,{nom}!$B:$B,"{kk}.*")',
                                    f'=SUMIFS({nom}!$R:$R,{nom}!$B:$B,"{kk}.*")', rem], eur)
    s.cell(row=rsec + 5, column=1, value="Boîtier Acova 895440 d'origine (comparaison)")
    s.cell(row=rsec + 5, column=2, value=f"={H['origine']}").number_format = eur
    s.cell(row=rsec + 6, column=1, value="Option non comptée : sonde CTN du corps (J4), 9,71 € TTC.")
    for c, w in enumerate([52, 14, 14, 44], 1):
        s.column_dimensions[get_column_letter(c)].width = w

    for feuille in wb.worksheets:
        feuille.page_setup.orientation = "landscape"
        feuille.page_setup.paperSize = feuille.PAPERSIZE_A4
        feuille.sheet_properties.pageSetUpPr.fitToPage = True
        feuille.page_setup.fitToWidth = 1
        feuille.page_setup.fitToHeight = 0

    os.makedirs(DOSSIER, exist_ok=True)
    wb.save(XLSX)


# --- Fiche Markdown ------------------------------------------------------------------------------------
def fr(x, nd=2):
    return f"{x:,.{nd}f}".replace(",", " ").replace(".", ",")


def eur(x):
    return fr(x) + " €"


def creer_md():
    pcb_part = PCB_USD * TAUX * (1 + TVA) / PCB
    matiere = somme(sec="A") + somme(sec="B") + somme(sec="C") + pcb_part
    o = []
    w = o.append
    w("# Achats — carte OléoPilot C6, V002")
    w("")
    w(f"Prix relevés le {DATE}, **indicatifs** (à confirmer au panier) ; 1 $ = {fr(TAUX, 5)} € (BCE), TVA 20 %.")
    w("Le classeur [achats-V002.xlsx](achats-V002.xlsx) reprend tout avec des formules : changer un prix ou une")
    w("quantité met les totaux à jour. Nomenclature technique : [BOM-V002.csv](../production-V002/BOM-V002.csv).")
    w("")
    w("## 1. Budget (€ TTC, vernis blanc)")
    w("")
    w("JLCPCB livre toujours **5 PCB**. « 1 carte » = un jeu de pièces ; « 2 cartes » = deux jeux.")
    w("")
    w("| Façon de faire | 1 carte | 2 cartes | Par carte (2 cartes) |")
    w("|---|---:|---:|---:|")
    w(f"| **A. JLCPCB monte les 40 CMS** (assemblage Standard), tu soudes le reste | {eur(B1['blanc'])} | "
      f"{eur(B2['blanc'])} | {eur(B2['blanc'] / 2)} |")
    w(f"| **B. Montage maison** : PCB nus, toute l'électronique chez Mouser | **{eur(D1['total'])}** | "
      f"**{eur(D2['total'])}** | **{eur(D2['total'] / 2)}** |")
    w(f"| Économie du montage maison | {eur(B1['blanc'] - D1['total'])} | {eur(B2['blanc'] - D2['total'])} | |")
    w("")
    w(f"Pour comparaison, le boîtier thermostat Acova 895440 d'origine coûte ≈ {eur(ORIGINE)}. Avec un vernis vert,")
    w(f"la façon A coûterait {eur(B1['vert'])} (1 carte) et {eur(B2['vert'])} (2 cartes).")
    w("")
    w("### 1.1 Détail de la façon A : JLCPCB monte les CMS")
    w("")
    w("| Poste | 1 carte | 2 cartes |")
    w("|---|---:|---:|")
    w(f"| JLCPCB, vernis blanc (Standard) : 5 PCB, dont 2 avec les 40 CMS posés | {eur(STD_TTC)} | {eur(STD_TTC)} |")
    w(f"| Douane JLCPCB (provision) | {eur(JLC_DOUANE)} | {eur(JLC_DOUANE)} |")
    w(f"| Mouser : pièces à souder, antenne, sonde, connecteurs, entretoises | {eur(B1['mouser'])} | "
      f"{eur(B2['mouser'])} |")
    w(f"| Port Mouser (offert à partir de 75 €) | {eur(B1['port_mouser'])} | {eur(B2['port_mouser'])} |")
    w(f"| Reichelt : PS1 + port | {eur(B1['reichelt'] + REICHELT_PORT)} | {eur(B2['reichelt'] + REICHELT_PORT)} |")
    w(f"| AliExpress : écran + douane | {eur(B1['ali'] + ALI_DOUANE)} | {eur(B2['ali'] + ALI_DOUANE)} |")
    w(f"| **Total** | **{eur(B1['blanc'])}** | **{eur(B2['blanc'])}** |")
    w("")
    w(f"Matériel seul d'une carte, hors frais fixes et port : ≈ {eur(matiere)}.")
    w("")
    w("### 1.2 Détail de la façon B : montage maison")
    w("")
    w("| Poste | 1 carte | 2 cartes |")
    w("|---|---:|---:|")
    w(f"| JLCPCB : 5 PCB nus, vernis blanc, HASL sans plomb, port | {eur(D1['pcb'])} | {eur(D2['pcb'])} |")
    w(f"| Douane JLCPCB (provision) | {eur(JLC_DOUANE)} | {eur(JLC_DOUANE)} |")
    w(f"| Mouser : pièces de la façon A (HT) | {eur(D1['commun_ht'])} | {eur(D2['commun_ht'])} |")
    w(f"| Mouser : 40 CMS et flux (HT, § 3) | {eur(D1['diy_ht'])} | {eur(D2['diy_ht'])} |")
    w(f"| Mouser : panier HT | {eur(D1['panier_ht'])} | {eur(D2['panier_ht'])} |")
    w(f"| Mouser : TVA comprise, port compris | {eur(D1['mouser'])} | {eur(D2['mouser'])} |")
    w(f"| Reichelt : PS1 + port | {eur(D1['reichelt'])} | {eur(D2['reichelt'])} |")
    w(f"| AliExpress : écran + douane | {eur(D1['ali'])} | {eur(D2['ali'])} |")
    w(f"| **Total** | **{eur(D1['total'])}** | **{eur(D2['total'])}** |")
    w("")
    if D1["port_mouser"] and D1["panier_ht"] + PATE_HT >= MOUSER_SEUIL_HT:
        w(f"Pour 1 carte, le panier Mouser fait {eur(D1['panier_ht'])} HT : le port (≈ {eur(MOUSER_PORT_TTC)}) "
          f"reste dû sous 75 €. Ajouter la pâte à braser ({eur(PATE_HT)} HT, § 3.3) fait passer le panier au-dessus : "
          f"la pâte ne coûte alors que ≈ {eur(PATE_TTC - MOUSER_PORT_TTC)} de plus.")
        w("")
    w("## 2. Couleur du vernis : blanc (choix du 18/12)")
    w("")
    w("Avec un vernis blanc et du HASL sans plomb, le portail JLCPCB n'accepte que l'assemblage **Standard** (observé")
    w("le 18/12) ; en vert, l'assemblage **Economic** aurait suffi. Ce surcoût ne concerne que la façon A : la façon B")
    w(f"n'achète que les PCB nus ({fr(PCB_USD)} $ HT les 5, en blanc).")
    w("")
    w("| Poste JLCPCB ($ HT) | Blanc, Standard (retenu) | Vert, Economic (comparaison) |")
    w("|---|---:|---:|")
    for nom, e, s_, _ in POSTES:
        w(f"| {nom} | {fr(s_)} | {fr(e)} |")
    w(f"| **Total HT ($)** | **{fr(STD_USD)}** | **{fr(ECO_USD)}** |")
    w(f"| **Total TTC (€)** | **{eur(STD_TTC)}** | **{eur(ECO_TTC)}** |")
    w("")
    w("La couleur ne figure pas dans les Gerber : la choisir dans le formulaire de commande (voir")
    w("[A-LIRE.md](../production-V002/A-LIRE.md)). En Standard, JLCPCB peut demander des rails ou un panneau (carte de")
    w("60 mm de large) : à voir au devis.")
    w("")
    w("## 3. Montage maison : ce qui change")
    w("")
    w("### 3.1 Les 40 CMS et le flux, chez Mouser")
    w("")
    w("Quantités : 10 pièces pour les résistances et les petites pièces bon marché (palier de prix de 10), sinon une")
    w("pièce de rechange. Prix € HT au palier de la quantité commandée.")
    w("")
    w("| Repères | Qté 1 / 2 cartes | Désignation | Référence | PU HT | Remplace | À savoir |")
    w("|---|---:|---|---|---:|---|---|")
    for d in DIY:
        w(f"| {d['rep']} | {d['q1']} / {d['q2']} | {d['desig']} | [{d['fab']} {d['mpn']}]({d['lien']}) | "
          f"{fr(d['pu'], 3)} € | {d['remplace']} | {d['rem']} |")
    w("")
    w("### 3.2 Remplacements (même boîtier, même brochage)")
    w("")
    w("Cinq références posées par JLCPCB sont absentes ou en fin de vie chez Mouser. Les remplaçants vont sur les")
    w("mêmes empreintes ; le schéma garde les références d'origine.")
    w("")
    w("| Repère | Référence de la carte | Remplaçant Mouser | Pourquoi il convient |")
    w("|---|---|---|---|")
    w("| J1 | HRO TYPE-C-31-M-12 | GCT USB4105-GF-A | Pastilles, fentes et trous à ±0,05 mm de l'empreinte HRO ; il "
      "dépasse ≈ 0,5 mm de plus du bord (à prévoir pour le boîtier). Pièce HRO exacte : LCSC C165948, 12,63 $ les 5 "
      "port compris |")
    w("| U2 | AMS1117-3.3 | TI TLV1117LV33DCYR | Même brochage (1 GND, 2 et languette OUT, 3 IN) ; stable avec des "
      "condensateurs céramiques ; entrée ≤ 5,5 V, ici ≤ 5 V après D1 ou D3 |")
    w("| Q2 | AO3400A | Panjit PJA3400 | Même brochage (1 G, 2 S, 3 D) ; 30 V ; ≤ 60 mΩ à 2,5 V |")
    w("| D4, D6 | PESD3V3S1BA | Bourns CDSOD323-T03C | SOD-323 bidirectionnelle 3,3 V, sans sens ; 3 pF au lieu de "
      "35 pF, sans effet sur la sonde et la CTN. Prix relevé en 2025 |")
    w("| C12 | Samsung CL21A226MAQNNNE | Murata GRM21BR61E226ME44L | 22 µF 25 V X5R 0805 ; la Samsung est en fin de "
      "vie chez Mouser |")
    w("")
    w("### 3.3 Outils et soudure")
    w("")
    w("- Au fer, avec une panne fine : les résistances et condensateurs 0805, les diodes, Q2, U2, U4, U5, SW1, SW2.")
    w("- **J1 (USB-C, pas de 0,5 mm)** : la pièce la plus délicate. Beaucoup de flux, souder les 12 plots en tirant la")
    w("  goutte, retirer les ponts à la tresse, puis les 4 pattes du blindage. Une pièce de rechange est prévue.")
    w("- **U1** : la pastille centrale se soude au fer par les 9 vias de la face arrière (voir la")
    w("  [mise en service](../Mise-en-service-V002.md)).")
    w(f"- Option : pochoir JLCPCB + supplément de port ≈ {eur(POCHOIR_TTC)}, pâte à braser Chip Quik SMD291AX10T5 "
      f"≈ {eur(PATE_TTC)} chez Mouser. Utile seulement avec un poste à air chaud ou une plaque chauffante.")
    w("- À prévoir si tu ne les as pas : tresse à dessouder, brucelles, loupe, alcool isopropylique.")
    w("")
    w("### 3.4 Liste à coller dans l'outil BOM de Mouser (montage maison, 2 cartes)")
    w("")
    w("```text")
    for l in LIGNES:
        if l["fourn"] == "Mouser" and l["q2"]:
            w(f"{l['mpn']};{l['q2']}")
    for d in DIY:
        w(f"{d['mpn']};{d['q2']}")
    w("```")
    w("")
    w("## 4. Où acheter (pièces communes aux deux façons)")
    w("")
    w(f"### 4.1 JLCPCB, façon A : 40 CMS posés ({REFS} références, dont {REFS_EXT} Extended)")
    w("")
    w("| Repères | Qté | Désignation | Référence fabricant | LCSC | Prix unitaire |")
    w("|---|---:|---|---|---|---:|")
    for l in LIGNES[:NB_A]:
        lcsc = l["ref_f"].split(" ")[0]
        cat = " (Ext.)" if "Extended" in l["ref_f"] else ""
        w(f"| {l['rep']} | {l['qte']} | {l['desig']} | {l['fab']} {l['mpn']} | [{lcsc}]({l['lien']}){cat} | "
          f"{fr(l['pu'], 4)} $ |")
    w("")
    w(f"Composants : {fr(COMPOSANTS_USD, 4)} $ HT par carte ({eur(COMPOSANTS_USD * TAUX)} HT). Fichiers à envoyer : "
      "voir [production-V002](../production-V002/A-LIRE.md).")
    w("")
    for fourn, titre_f in (("Mouser", "4.2 Mouser : pièces à souder, antenne, sonde, connecteurs, entretoises"),
                           ("Reichelt", "4.3 Reichelt"), ("AliExpress", "4.4 AliExpress")):
        w(f"### {titre_f}")
        w("")
        w("| Repères | Qté 1 / 2 cartes | Désignation | Référence | PU TTC | Alternative | À savoir |")
        w("|---|---:|---|---|---:|---|---|")
        for l in LIGNES:
            if l["fourn"] != fourn or l["sec"] == "D":
                continue
            w(f"| {l['rep']} | {l['q1']} / {l['q2']} | {l['desig']} | [{(l['fab'] + ' ' + l['mpn']).strip()}]"
              f"({l['lien']}) | {eur(pu_ttc(l))} | {l['alt']} | {l['rem']} |")
        w("")
    w("### 4.5 Option et réemploi")
    w("")
    for l in LIGNES:
        if l["sec"] == "D":
            w(f"- Option : {l['desig']}, [{l['fourn']}]({l['lien']}) : {eur(pu_ttc(l))} TTC ({l['alt']}). "
              f"{l['rem']}.")
    w("- Réemploi sur la carte 1 : PT1 et PT2 (potentiomètres 22 kΩ d'origine, avec leurs axes), LD1 (LED")
    w("  bicolore d'origine), cosses femelles du faisceau du radiateur.")
    w("- Facultatif : adaptateur USB-série 3,3 V pour J2, si la programmation par l'USB-C ne fonctionne pas.")
    w("")
    w("### 4.6 Liste à coller dans l'outil BOM de Mouser (façon A, 2 cartes)")
    w("")
    w("```text")
    for l in LIGNES:
        if l["fourn"] == "Mouser" and l["q2"]:
            w(f"{l['mpn']};{l['q2']}")
    w("```")
    w("")
    w("## 5. À vérifier avant de commander")
    w("")
    w("1. **Façon A** : vernis blanc et assemblage **Standard** dans le formulaire JLCPCB (§ 2) ; cocher la")
    w("   confirmation du placement ; stocks de R4, R5 (C2077706, 350 le 18/12), D5 et D6.")
    w("2. **Façon B** : prix Mouser relevés par des index datés (onglet Montage maison) ; vérifier au panier, surtout")
    w("   CDSOD323-T03C (relevé de 2025) et LTV-817S-TA1-C (relevé de 2025).")
    w("3. **Écran** : prendre le module **8 broches au pas de 2,54** dans l'ordre GND, VCC, SCL, SDA, RES, DC, CS, BLK")
    w("   (celui de J6). Comparer ses trous de fixation à l'entraxe de H3 à H6 sur la carte (32 × 25 mm) ; à défaut,")
    w("   il tient sur la seule barrette J6. Le Waveshare 22224 ne convient pas : connecteur PH2.0, autre format.")
    w("4. **Entretoises** : l'écran est à ≈ 11 mm de la carte (J6 de 8,5 mm + 2,5 mm de la barrette de l'écran) ;")
    w("   avec des entretoises de 10 mm, ajouter une rondelle nylon M2 d'≈ 1 mm ou ajuster au montage.")
    w("5. **PS1** : Mouser ne vend l'IRM-03-5 qu'aux professionnels. Si E-media a un numéro de TVA, une commande")
    w("   professionnelle permettrait de la prendre chez Mouser (≈ 4,61 € HT) et d'éviter le port Reichelt.")
    w("6. **C1** : EEU-FR1A471 (pas de 3,5 mm), pas EEU-FR1A471B (pas de 5 mm).")
    w("7. **Cosses 62409-1** : vérifier leur tenue sur une carte de 1,6 mm.")
    w("8. **Potentiomètres de rechange** : PT10**LH**01 (réglage latéral, empreinte H01), pas PT10LV.")
    w("9. **Sonde DFR0198** : deux codes de couleur selon le lot (voir § 4.2) ; J3 : 1 = +3V3, 2 = données, 3 = GND.")
    w("10. **Antenne** : connecteur U.FL (IPEX MHF I) ; ne jamais faire émettre U1 sans antenne.")
    w("11. **Port Mouser** : offert à partir de 75 € ; en dessous, estimé à 24 € TTC (montant exact au panier).")
    w("")
    w("## 6. Sources")
    w("")
    w("- Taux de change : [BCE, 18/12/2026](https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml).")
    w("- JLCPCB : [tarif d'assemblage](https://jlcpcb.com/help/article/pcb-assembly-price),")
    w("  [simulateur](https://cart.jlcpcb.com/quote), [pochoir](https://jlcpcb.com/help/article/how-to-order-a-stencil),")
    w("  [douane](https://jlcpcb.com/help/article/eu-customs-reform-faq).")
    w("- Port : [Mouser](https://www.mouser.be/fr/new-customers/), [Reichelt](https://www.reichelt.com/fr/fr/shop/service/-12_28),")
    w("  [DigiKey](https://www.digikey.fr/fr/help-support/delivery-information/delivery-time-and-cost).")
    w("- USB-C : [dessin HRO](https://www.lcsc.com/datasheet/C165948.pdf), [dessin GCT USB4105](https://gct.co/files/drawings/usb4105.pdf).")
    w("- LDO : [TI TLV1117LV](https://www.ti.com/lit/ds/symlink/tlv1117lv.pdf).")
    w("- Écran Waveshare 22224 (non retenu) : [fiche](https://www.waveshare.com/1.47inch-lcd-module.htm).")
    w("")
    with open(MD, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(o))


if __name__ == "__main__":
    creer_xlsx()
    creer_md()
    print(f"A : {NB_A} lignes, {sum(l['qte'] for l in LIGNES[:NB_A])} pièces, {REFS_EXT} Extended, "
          f"{COMPOSANTS_USD:.4f} $/carte")
    print(f"JLCPCB Economic {ECO_TTC:.2f} € TTC ; Standard {STD_TTC:.2f} € TTC")
    for k, b in (("JLCPCB monte, 1 carte", B1), ("JLCPCB monte, 2 cartes", B2)):
        print(k, {x: round(v, 2) for x, v in b.items()})
    for k, b in (("Montage maison, 1 carte", D1), ("Montage maison, 2 cartes", D2)):
        print(k, {x: round(v, 2) for x, v in b.items()})
    print(f"Pochoir {POCHOIR_TTC:.2f} € TTC ; pâte {PATE_TTC:.2f} € TTC")
    print("fichiers :", XLSX, MD)
