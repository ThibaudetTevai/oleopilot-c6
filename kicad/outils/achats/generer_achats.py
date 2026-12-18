# -*- coding: utf-8 -*-
"""Nomenclature d'achat de la carte OléoPilot C6 (V002) : classeur XLSX à formules + fiche Markdown.

Quatre façons de faire, comparées :
- A  : JLCPCB pose les 40 CMS (vernis blanc, Standard), le reste chez Mouser + Reichelt ;
- A' : JLCPCB pose les 40 CMS, le reste chez TME (+ fusibles chez Mouser) ;
- B  : montage maison, PCB nus de JLCPCB, toute l'électronique chez Mouser (+ PS1 chez Reichelt) ;
- C  : montage maison, PCB nus de JLCPCB, toute l'électronique chez TME (+ fusibles chez Mouser).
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
TME_PORT_TTC = 7.08       # TME, colis jusqu'à 15 kg vers la France (5,90 € HT)
ALI_DOUANE = 5.0          # colis de Chine : 3 € de droit par catégorie + 2 € de frais de dossier UE par ligne
JLC_DOUANE = 5.0          # idem pour le colis JLCPCB (une seule catégorie : circuits imprimés)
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


# --- Façon A, section A : CMS posés par JLCPCB (prix JLCPCB, USD HT, premier palier) ----------------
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

# --- Façon A, section B : à souder à la main (Mouser, Reichelt) ---------------------------------------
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
      "TME : 4,80 € HT", "Mouser (709-IRM03-5) ne la vend qu'aux professionnels")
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

# --- Façon A, section C : modules et accessoires ----------------------------------------------------------
ligne("C", "Écran (J6)", 1, "Module LCD IPS 1,47\" 172 × 320, ST7789V3, SPI, 8 broches au pas de 2,54 "
      "(GND, VCC, SCL, SDA, RES, DC, CS, BLK)", "Générique", "1,47\" TFT 8 broches (« LCD 8P Spliced Type »)",
      "AliExpress", "1005012869963181", 2.00, "EUR", "TTC", 1, 2,
      "https://fr.aliexpress.com/item/1005012869963181.html",
      "Le Waveshare 22224 ne convient pas (connecteur PH2.0, autre format)",
      "Prix variable (1,5 à 2 $). Vérifier l'entraxe des trous (32 × 25 mm sur la carte)")
ligne("C", "Antenne (U1)", 1, "Antenne FPC 2,4 GHz, câble de 50 mm, connecteur U.FL (IPEX MHF I)", "TE Linx",
      "ANT-2.4-FPC-SH50UF", M, "ANT-2.4-FPC-SH50UF", 4.32, "EUR", "HT", 1, 2,
      "https://eu.mouser.com/en/ProductDetail/TE-Connectivity-Linx-Technologies/ANT-2.4-FPC-SH50UF?qs=t7xnP681wgUaxfW7IAkVBA%3D%3D",
      "TME : Quectel YF0026AA, 0,91 € HT", "Ne jamais faire émettre U1 sans antenne")
ligne("C", "Sonde (J3)", 1, "Sonde de température DS18B20 étanche, câble de 1 m", "DFRobot", "DFR0198", M, "DFR0198",
      5.93, "EUR", "HT", 1, 2,
      "https://eu.mouser.com/en/ProductDetail/DFRobot/DFR0198?qs=Zcin8yvlhnPOt9ZkO3roFQ%3D%3D",
      "Remplacée par une CTN 10 kΩ dans les façons A' et C",
      "Deux codes de couleur (A : rouge VCC, noir GND, jaune données ; B : rouge VCC, jaune GND, vert données)")
ligne("C", "H3 à H6", 4, "Entretoise nylon hexagonale M2 femelle-femelle, 10 mm", "Essentra", "302110059935", M,
      "144-302110059935", 0.932, "EUR", "HT", 4, 8,
      "https://www.mouser.fr/fr/c/electromechanical/hardware/standoffs-spacers/?product=Spacers&thread%20size=M2&type=Hex",
      "TME : FIX-HP2-10, 0,127 € HT (par 10)",
      "Écran à ≈ 11 mm : ajouter une rondelle nylon M2 d'≈ 1 mm ou ajuster au montage")
ligne("C", "H3 à H6", 8, "Vis nylon M2 × 5 mm", "Essentra", "50M020040J005", M, "144-50M020040J005",
      0.095, "EUR", "HT", 10, 20,
      "https://eu.mouser.com/en/c/electromechanical/hardware/screws-fasteners/?material=Nylon&thread%20size=M2",
      "", "Prix au palier de 10")

# --- Options ----------------------------------------------------------------------------------------------
ligne("D", "Sonde (J4)", 1, "Sonde CTN 10 kΩ B3950 étanche, câble de 0,5 m (CTN du corps)", "Générique",
      "NTC 10K B3950", "ManoMano", "89526346", 9.71, "EUR", "TTC", 0, 0,
      "https://www.manomano.fr/p/capteur-de-temperature-ntc-10kb3950-de-haute-precision-de-05-metre-cable-de-thermistance-etanche-sonde-de-temperature-89526346",
      "TME : même sonde que J3 (TEWA, 4,81 € HT)", "Limite logicielle de 85 °C")

# --- Façon B : CMS et flux chez Mouser (€ HT, au palier de la quantité commandée) ------------------------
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

# --- Façons A' et C : TME (prix € HT relevés le 18/12/2026 sur les pages publiques de TME) ---------------
TME = []
T = "https://www.tme.eu/fr/details/"


def tme(rep, qte, desig, fab, mpn, sym, c, a, q1, pu1, q2, pu2, stock, url, rem=""):
    TME.append(dict(rep=rep, qte=qte, desig=desig, fab=fab, mpn=mpn, sym=sym, c=c, a=a,
                    q1=q1, pu1=pu1, q2=q2, pu2=pu2, stock=stock, url=url, rem=rem))


# CMS : seulement pour le montage maison (façon C)
tme("C2, C11", 2, "Condensateur céramique 10 µF 25 V X5R 0805", "Samsung", "CL21A106KAYNNNE", "CL21A106KAYNNNE",
    True, False, 2, 0.32, 4, 0.32, 74621, T + "cl21a106kaynnne/condensateurs-mlcc-smd/samsung/")
tme("C6, C7, C8, C14", 4, "Condensateur céramique 100 nF 50 V X7R 0805", "Yageo", "CC0805KRX7R9BB104",
    "CC0805KRX7R9BB104", True, False, 4, 0.119, 10, 0.0543, 1285977, T + "cc0805krx7r9bb104/condensateurs-mlcc-smd/yageo/")
tme("C12", 1, "Condensateur céramique 22 µF 10 V X5R 0805 (sortie 3,3 V)", "Samsung", "CL21A226MPQNNNE",
    "CL21A226MPQNNNE", True, False, 1, 0.411, 2, 0.411, 106242, T + "cl21a226mpqnnne/condensateurs-mlcc-smd/samsung/",
    "Remplace CL21A226MAQNNNE (25 V, retiré) ; 10 V suffit sur le 3,3 V. Prix relevé par index (0,44 $)")
tme("C13", 1, "Condensateur céramique 1 µF 50 V X7R 0805", "Samsung", "CL21B105KBFNNNE", "CL21B105KBFNNNE",
    True, False, 1, 0.27, 2, 0.27, 654061, T + "cl21b105kbfnnne/condensateurs-mlcc-smd/samsung/")
tme("D1, D3", 2, "Diode Schottky 40 V 1 A, SMA", "onsemi", "SS14", "SS14-FAI",
    True, False, 2, 0.371, 4, 0.371, 11299, T + "ss14-fai/diodes-schottky-smd/onsemi/ss14/")
tme("D2", 1, "Diode de roue libre 1N4148W, SOD-123", "MCC", "1N4148W-TP", "1N4148W-TP",
    True, False, 1, 0.1024, 2, 0.1024, 30347, T + "1n4148w-tp/diodes-universelles-smd/micro-commercial-components/")
tme("D4, D6", 2, "Diode ESD bidirectionnelle 3,3 V, SOD-323", "Bourns", "CDSOD323-T03C", "CDSOD323-T03C",
    True, False, 2, 0.773, 4, 0.773, 340, T + "cdsod323-t03c/diodes-de-securite-echelles/bourns/",
    "Remplace PESD3V3S1BA ; même boîtier, sans sens")
tme("D5", 1, "Protection ESD USB, SOT-23-6", "STMicroelectronics", "USBLC6-2SC6Y", "USBLC6-2SC6Y",
    True, False, 1, 0.492, 2, 0.492, 252, T + "usblc6-2sc6y/diodes-de-securite-echelles/stmicroelectronics/",
    "Version automobile, même brochage (USBLC6-2SC6 en rupture jusqu'en juillet 2027)")
tme("J1", 1, "Prise USB-C 16 broches, CMS", "GCT", "USB4105-GF-A", "USB4105-GF-A",
    True, False, 2, 0.653, 3, 0.653, 42948, T + "usb4105-gf-a/connecteurs-usb-et-ieee1394/gct/",
    "Remplace HRO TYPE-C-31-M-12 (±0,05 mm) ; une de rechange")
tme("Q2", 1, "MOSFET N 30 V, SOT-23 (commande du relais)", "Alpha & Omega", "AO3400A", "AO3400A",
    True, False, 10, 0.0872, 10, 0.0872, 131555, T + "ao3400a/transistors-smd-a-canal-n/alpha-omega-semiconductor/",
    "Référence exacte ; vendu par 10")
tme("R4, R5", 2, "Résistance 100 kΩ 1 % 2512 (fil pilote)", "Vishay", "CRCW2512100KFKEG", "CRCW2512100KFKEG",
    True, False, 2, 0.1828, 4, 0.1828, 2073, T + "crcw2512100kfkeg/resistances-cms/vishay/")
for rep, n, val, mpn, sym, q1, p1, q2, p2, st, url in (
        ("R6, R7, R21, R26", 4, "10 kΩ", "RC0805FR-0710KL", "RC0805FR-0710K", 10, 0.02575, 10, 0.02575, 296287,
         T + "rc0805fr-0710k/resistances-cms/yageo/rc0805fr-0710kl/"),
        ("R8, R14", 2, "4,7 kΩ", "RC0805FR-074K7L", "RC0805FR-074K7", 2, 0.0447, 4, 0.0375, 185202,
         T + "rc0805fr-074k7/resistances-cms/yageo/rc0805fr-074k7l/"),
        ("R9, R10, R11", 3, "2,2 kΩ", "RC0805FR-072K2L", "RC0805FR-072K2", 10, 0.01015, 10, 0.01015, 68334,
         T + "rc0805fr-072k2/resistances-cms/yageo/rc0805fr-072k2l/"),
        ("R13, R20", 2, "100 Ω", "RC0805FR-07100RL", "RC0805FR-07100R", 2, 0.0521, 4, 0.0521, 87483,
         T + "rc0805fr-07100r/resistances-cms/yageo/rc0805fr-07100rl/"),
        ("R15", 1, "390 Ω", "RC0805FR-07390RL", "RC0805FR-07390RL", 1, 0.06235, 2, 0.06235, 1609,
         T + "rc0805fr-07390rl/resistances-cms/yageo/"),
        ("R16", 1, "470 Ω", "RC0805FR-07470RL", "RC0805FR-07470R", 1, 0.05189, 2, 0.05189, 31767,
         T + "rc0805fr-07470r/resistances-cms/yageo/rc0805fr-07470rl/"),
        ("R22, R23", 2, "22 Ω", "RC0805FR-0722RL", "RC0805FR-0722R", 2, 0.04143, 10, 0.01464, 27906,
         T + "rc0805fr-0722r/resistances-cms/yageo/rc0805fr-0722rl/"),
        ("R24, R25", 2, "5,1 kΩ", "RC0805FR-075K1L", "RC0805FR-075K1", 2, 0.0553, 4, 0.0553, 9602,
         T + "rc0805fr-075k1/resistances-cms/yageo/rc0805fr-075k1l/")):
    tme(rep, n, f"Résistance {val} 1 % 0805", "Yageo", mpn, sym, True, False, q1, p1, q2, p2, st, url)
tme("SW1, SW2", 2, "Bouton poussoir CMS (RST, BOOT)", "Omron (Aratas)", "B3U-1000P", "B3U-1000P",
    True, False, 2, 0.822, 4, 0.822, 10150, T + "b3u-1000p/micro-interrupteurs-tact/aratas-formerly-omron-components/")
tme("U2", 1, "Régulateur LDO 3,3 V 1 A, SOT-223", "Texas Instruments", "TLV1117LV33DCYR", "TLV1117LV33DCYR",
    True, False, 1, 0.533, 2, 0.533, 248, T + "tlv1117lv33dcyr/stabilisat-de-tension-non-regules-ldo/texas-instruments/",
    "Remplace AMS1117-3.3 : même brochage, stable avec céramique")
tme("U4, U5", 2, "Optocoupleur type PC817C, SMDIP-4 (fil pilote)", "Lite-On", "LTV-817S-TA1-C", "LTV-817S-TA1-C",
    True, False, 2, 0.369, 4, 0.369, 27031, T + "ltv-817s-ta1-c/optocoupleurs-sortie-analogique/liteon/")
NB_TME_CMS = len(TME)
# Pièces à souder à la main : façons A' et C
tme("U1", 1, "Module ESP32-C6, 8 Mo, antenne externe (IPEX)", "Espressif", "ESP32-C6-WROOM-1U-N8",
    "ESP32C6-WROOM1U-N8", True, True, 1, 4.85, 2, 4.85, 154,
    T + "esp32c6-wroom1u-n8/modules-iot-wifi-bluetooth/espressif/esp32-c6-wroom-1u-n8/")
tme("PS1", 1, "Alimentation AC/DC isolée 5 V 0,6 A (3 W)", "Mean Well", "IRM-03-5", "IRM-03-5",
    True, True, 1, 4.80, 2, 4.80, 633, T + "irm-03-5/convertisseurs-ac-dc-sur-pcb/mean-well/",
    "Remplace l'achat Reichelt (6,25 € TTC + 7,90 € de port)")
tme("RL1", 1, "Relais 16 A 250 V~, 1 contact NO, bobine 5 V", "Omron (Aratas)", "G2RL-1A-E 5VDC", "G2RL-1A-E-5DC",
    True, True, 1, 3.30, 2, 3.30, 36,
    T + "g2rl-1a-e-5dc/relais-electromagnetiques-miniatures/aratas-formerly-omron-components/g2rl-1a-e-5vdc/",
    "Équivalent vérifié : Hongfa HF115F/005-1HS3A (voir § 2)")
tme("RV1", 1, "Varistance 275 V~, disque de 7 mm (S07K275)", "TDK", "B72207S0271K101", "SIOV-S07K275",
    True, True, 1, 0.1131, 2, 0.1131, 42715, T + "siov-s07k275/varistances-tht/tdk/b72207s0271k101/")
tme("C1", 1, "Condensateur électrolytique 470 µF 10 V faible ESR, Ø 8 mm, pas de 3,5 mm", "Panasonic", "EEU-FR1A471",
    "EEUFR1A471", True, True, 1, 0.383, 2, 0.383, 1811, T + "eeufr1a471/condensateurs-electrolytiques-tht/panasonic/")
tme("CN1 à CN5", 5, "Languette Faston 6,35 mm pour circuit imprimé, 2 pattes", "TE Connectivity", "62409-1", "62409-1",
    True, True, 5, 0.165, 10, 0.136, 1434, T + "62409-1/conseils-pour-brasage-des-circuits-impr/te-connectivity/",
    "Vérifier la tenue sur une carte de 1,6 mm")
tme("J3", 1, "Bornier 3 points, pas de 3,5 mm (sonde d'ambiance)", "Phoenix Contact", "1984620", "PT1.5/3-3.5-H",
    True, True, 1, 0.83, 2, 0.83, 230, T + "pt1.5_3-3.5-h/blocs-de-bornes-d-impression/phoenix-contact/1984620/")
tme("J4", 1, "Bornier 2 points, pas de 3,5 mm (CTN du corps, option)", "Phoenix Contact", "1984617", "PT1.5/2-3.5-H",
    True, True, 1, 0.488, 2, 0.488, 313, T + "pt1.5_2-3.5-h/blocs-de-bornes-d-impression/phoenix-contact/1984617/")
tme("J6", 1, "Barrette femelle 1 × 8, pas de 2,54 mm, hauteur 8,5 mm (écran)", "Connfly", "DS1023-1*8S21", "ZL262-8SG",
    True, True, 10, 0.0934, 10, 0.0934, 15550,
    T + "zl262-8sg/batis-de-prises-et-prises-de-courant/connfly/ds1023-1-8s21/", "Vendue par 10")
tme("Antenne (U1)", 1, "Antenne FPC 2,4 GHz adhésive, câble de 100 mm, IPEX MHF1 (U.FL)", "Quectel", "YF0026AA",
    "YF0026AA", True, True, 1, 0.912, 2, 0.912, 39, T + "yf0026aa/antennes-wifi-bluetooth/quectel/",
    "Ne jamais faire émettre U1 sans antenne")
tme("Sonde (J3)", 1, "Sonde CTN 10 kΩ étanche IP68, B = 3977, câble de 1,5 m", "TEWA", "TT02-10KC3-1D-T105-1500",
    "TT0210KC31DT105", True, True, 1, 4.81, 2, 4.81, 69,
    T + "tt0210kc31dt105/capteurs-de-temp-thermistances-ntc/tewa-temperature-sensors/tt02-10kc3-1d-t105-1500/",
    "Entre J3.2 et J3.3 (J3.1 libre) ; B = 3977 dans le firmware")
tme("H3 à H6", 4, "Entretoise nylon M2 femelle-femelle, 10 mm", "FIX&FASTEN", "FIX-HP2-10", "FIX-HP2-10",
    True, True, 10, 0.127, 10, 0.127, 10990, T + "fix-hp2-10/bagues-d-ecartement-en-plastique/fix-fasten/",
    "Vendue par 10 ; écran à ≈ 11 mm : rondelle nylon d'≈ 1 mm ou ajuster")
tme("H3 à H6", 8, "Vis nylon M2 × 5 mm", "Dremec", "8G206M2X05", "DR8G206M2X05",
    True, True, 10, 0.163, 20, 0.163, 2500, T + "dr8g206m2x05/boulons/dremec/8g206m2x05/", "Vendue par 10")
tme("Flux", 0, "Flux gel sans nettoyage, seringue de 1,5 g", "AG Termopasty", "ART.AGT-047", "TOPNIK-ZEL",
    True, True, 1, 2.79, 1, 2.79, 632, T + "topnik-zel/flux/ag-termopasty/art-agt-047/", "Un seul pour toutes les cartes")
tme("LD1", 1, "LED 3 mm rouge / verte, cathode commune", "Kingbright", "L-115WEGW", "L-115WEGW",
    True, True, 0, 0.22, 1, 0.22, 30094, T + "l-115wegw/led-circulaires-tht/kingbright-electronic/",
    "Carte 2 seulement (carte 1 : LED d'origine) ; vérifier l'ordre des couleurs")
tme("PT1, PT2", 2, "Potentiomètre ajustable 10 mm 22 kΩ, réglage latéral (H01)", "Amphenol Piher",
    "PT10LH01-223A2020-S", "PT10LH-22K", True, True, 0, 0.409, 2, 0.409, 1478,
    T + "pt10lh-22k/potentiometres-monotour-tht/piher/pt10lh01223a2020s/",
    "Carte 2 seulement (carte 1 : potentiomètres d'origine)")

# --- Façons A' et C : fusibles chez Mouser (absents de TME pour un particulier) ---------------------------
FUS = [
    dict(rep="F1", desig="Fusible CMS T 12,5 A 250 V (UMT-H)", fab="Schurter", mpn="3403.0285.11", pu=3.26, dev="USD",
         q1=1, q2=2, stock=1008,
         url="https://www.mouser.com/en/ProductDetail/Schurter/3403.0285.11?qs=n51ddIYULBmj1owHJQRSqA%3D%3D",
         rem="TME : en rupture (3403.0285.23 attendu le 15/01/2027, 2,33 € HT)"),
    dict(rep="F2", desig="Fusible CMS T 500 mA 250 V, format 2410", fab="Bourns", mpn="SF-2410SP050W-2", pu=0.628,
         dev="EUR", q1=1, q2=2, stock=4825,
         url="https://www.mouser.fr/ProductDetail/Bourns/SF-2410SP050W-2?qs=55YtniHzbhAbLtmcAyIlLQ%3D%3D",
         rem="TME : retiré de l'offre"),
]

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
PCB_NUS_TTC = (PCB_USD + PORT_JLC_USD) * TAUX * (1 + TVA)


def somme(fourn=None, sec=None, col="q1"):
    return sum(l[col] * pu_ttc(l) for l in LIGNES
               if (fourn is None or l["fourn"] == fourn) and (sec is None or l["sec"] == sec))


def port_mouser(ht):
    return 0.0 if ht >= MOUSER_SEUIL_HT else MOUSER_PORT_TTC


def budget_jlc(col):
    """Façon A : JLCPCB pose les 40 CMS (vernis blanc, Standard), le reste chez Mouser + Reichelt."""
    mouser = somme("Mouser", col=col)
    pm = port_mouser(mouser / (1 + TVA))
    reichelt = somme("Reichelt", col=col)
    ali = somme("AliExpress", col=col)
    commun = JLC_DOUANE + mouser + pm + reichelt + REICHELT_PORT + ali + ALI_DOUANE
    return dict(mouser=mouser, port_mouser=pm, reichelt=reichelt, ali=ali,
                blanc=STD_TTC + commun, vert=ECO_TTC + commun)


def budget_diy(col):
    """Façon B : montage maison, PCB nus de JLCPCB, électronique chez Mouser (+ PS1 chez Reichelt)."""
    commun_ht = somme("Mouser", col=col) / (1 + TVA)
    diy_ht = sum(d[col] * d["pu"] for d in DIY)
    panier_ht = commun_ht + diy_ht
    pm = port_mouser(panier_ht)
    mouser = panier_ht * (1 + TVA) + pm
    reichelt = somme("Reichelt", col=col) + REICHELT_PORT
    ali = somme("AliExpress", col=col) + ALI_DOUANE
    total = PCB_NUS_TTC + JLC_DOUANE + mouser + reichelt + ali
    return dict(commun_ht=commun_ht, diy_ht=diy_ht, panier_ht=panier_ht, port_mouser=pm, mouser=mouser,
                pcb=PCB_NUS_TTC, reichelt=reichelt, ali=ali, total=total)


def tme_ht(plan, col):
    k = "c" if plan == "C" else "a"
    if col == "q1":
        return sum(t["q1"] * t["pu1"] for t in TME if t[k])
    return sum(t["q2"] * t["pu2"] for t in TME if t[k])


def fus_pu(f):
    return f["pu"] * (TAUX if f["dev"] == "USD" else 1.0)


def fus_ht(col):
    return sum(f[col] * fus_pu(f) for f in FUS)


def budget_tme(col, plan):
    """Façons C (montage maison) et A' (JLCPCB pose les CMS) : TME + fusibles chez Mouser."""
    t_ht = tme_ht(plan, col)
    t_ttc = t_ht * (1 + TVA) + TME_PORT_TTC
    f_ht = fus_ht(col)
    f_ttc = f_ht * (1 + TVA) + port_mouser(f_ht)
    ecran = somme("AliExpress", col=col) + ALI_DOUANE
    base = PCB_NUS_TTC + JLC_DOUANE if plan == "C" else STD_TTC + JLC_DOUANE
    return dict(tme_ht=t_ht, tme=t_ttc, fus_ht=f_ht, fus=f_ttc, port_fus=port_mouser(f_ht), ecran=ecran, base=base,
                total=base + t_ttc + f_ttc + ecran)


A1, A2 = budget_jlc("q1"), budget_jlc("q2")
B1, B2 = budget_diy("q1"), budget_diy("q2")
C1, C2 = budget_tme("q1", "C"), budget_tme("q2", "C")
P1, P2 = budget_tme("q1", "A"), budget_tme("q2", "A")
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
    ("port_tme", "TME : port France, colis jusqu'à 15 kg (€ TTC)", TME_PORT_TTC, "5,90 € HT ; expédié de Pologne, sans douane",
     "https://www.tme.eu/fr/how-to-buy/7307/Moyens-et-couts-de-transport/", "0.00"),
    ("douane_ali", "Colis AliExpress : douane et frais UE (€ par catégorie)", ALI_DOUANE,
     "3 € de droit par catégorie (1/7/2026) + 2 € de frais de dossier UE par ligne (1/11/2026)",
     "https://www.lcsc.com/help-center/notice/eu-union-handling-fee", "0.00"),
    ("douane_jlc", "Colis JLCPCB : douane et frais UE (€)", JLC_DOUANE, "Une seule catégorie : 3 € + 2 €",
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
    reco_fill = PatternFill("solid", fgColor="E2EFDA")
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

    def ligne_tab(ws, row, vals, fmt=None, total=False, ncol=4, cols_fmt=(2, 3), fill=None):
        for c, v in enumerate(vals, 1):
            x = ws.cell(row=row, column=c, value=v)
            if fmt and c in cols_fmt:
                x.number_format = fmt
            if total:
                x.font = gras
        for c in range(1, ncol + 1):
            ws.cell(row=row, column=c).border = bord
            if total or fill:
                ws.cell(row=row, column=c).fill = fill or total_fill

    def lien(cell, url, texte="fiche"):
        cell.value = texte
        cell.hyperlink = url
        cell.font = lien_font

    ws_s = wb.active
    ws_s.title = "Synthèse"

    # Nomenclature (façon A)
    ws = wb.create_sheet("Nomenclature")
    ws["A1"] = f"OléoPilot C6 (V002) — nomenclature de la façon A, prix du {DATE}"
    ws["A1"].font = titre
    ws["A2"] = ("Façon A : JLCPCB pose les CMS, le reste chez Mouser, Reichelt et AliExpress. Prix dans la devise "
                "d'origine (colonne J) ; conversion et TVA dans l'onglet Hypothèses.")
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
    nom = "Nomenclature"

    # TME (façons C et A')
    wt = wb.create_sheet("TME")
    wt["A1"] = "Façons C et A' : commande TME (Pologne, sans douane) et fusibles chez Mouser"
    wt["A1"].font = titre
    wt["A2"] = (f"Prix € HT relevés le {DATE} sur les pages publiques de TME, au palier de la quantité achetée "
                "(minimums et multiples de TME compris). Colonnes H et I : ligne comptée dans la façon C "
                "(montage maison) ou A' (JLCPCB pose les CMS).")
    nt = ["N°", "Repères", "Qté / carte", "Désignation", "Fabricant", "Référence fabricant", "Symbole TME",
          "Façon C", "Façon A'", "Qté 1 carte", "PU € HT (1 carte)", "Coût 1 carte € HT", "Qté 2 cartes",
          "PU € HT (2 cartes)", "Coût 2 cartes € HT", "Stock TME", "Lien", "Remarques"]
    entetes(wt, 4, nt)
    t0 = 5
    for i, t in enumerate(TME):
        r = t0 + i
        vals = [i + 1, t["rep"], t["qte"] or None, t["desig"], t["fab"], t["mpn"], t["sym"],
                "oui" if t["c"] else "non", "oui" if t["a"] else "non", t["q1"], t["pu1"], f"=J{r}*K{r}",
                t["q2"], t["pu2"], f"=M{r}*N{r}", t["stock"], None, t["rem"]]
        for c, v in enumerate(vals, 1):
            x = wt.cell(row=r, column=c, value=v)
            x.border = bord
            x.alignment = Alignment(vertical="top", wrap_text=c in (2, 4, 6, 7, 18))
        for c in (11, 14):
            wt.cell(row=r, column=c).number_format = "0.0000"
        for c in (12, 15):
            wt.cell(row=r, column=c).number_format = eur
        lien(wt.cell(row=r, column=17), t["url"])
    tn = t0 + len(TME) - 1
    c_sub, a_sub = tn + 1, tn + 2
    for rr, lib, col in ((c_sub, "Sous-total TME, façon C : montage maison (€ HT)", "H"),
                         (a_sub, "Sous-total TME, façon A' : JLCPCB pose les CMS (€ HT)", "I")):
        wt.cell(row=rr, column=4, value=lib).font = gras
        wt.cell(row=rr, column=12, value=f'=SUMIFS(L{t0}:L{tn},{col}{t0}:{col}{tn},"oui")')
        wt.cell(row=rr, column=15, value=f'=SUMIFS(O{t0}:O{tn},{col}{t0}:{col}{tn},"oui")')
        for c in range(1, len(nt) + 1):
            wt.cell(row=rr, column=c).fill = total_fill
            wt.cell(row=rr, column=c).border = bord
        for c in (12, 15):
            wt.cell(row=rr, column=c).number_format = eur
            wt.cell(row=rr, column=c).font = gras
    fh = a_sub + 2
    wt.cell(row=fh, column=1, value="Fusibles chez Mouser (absents de TME pour un particulier)").font = sous_titre
    entetes(wt, fh + 1, ["", "Repères", "", "Désignation", "Fabricant", "Référence fabricant", "Prix unitaire",
                         "Devise", "", "Qté 1 carte", "PU € HT", "Coût 1 carte € HT", "Qté 2 cartes", "PU € HT",
                         "Coût 2 cartes € HT", "Stock Mouser", "Lien", "Remarques"])
    f0 = fh + 2
    for i, f in enumerate(FUS):
        r = f0 + i
        vals = [None, f["rep"], 1, f["desig"], f["fab"], f["mpn"], f["pu"], f["dev"], None, f["q1"],
                f'=IF(H{r}="USD",G{r}*{H["taux"]},G{r})', f"=J{r}*K{r}", f["q2"], f"=K{r}", f"=M{r}*N{r}",
                f["stock"], None, f["rem"]]
        for c, v in enumerate(vals, 1):
            x = wt.cell(row=r, column=c, value=v)
            x.border = bord
            x.alignment = Alignment(vertical="top", wrap_text=c in (4, 18))
        for c in (11, 14):
            wt.cell(row=r, column=c).number_format = "0.0000"
        for c in (12, 15):
            wt.cell(row=r, column=c).number_format = eur
        lien(wt.cell(row=r, column=17), f["url"])
    f_tot = f0 + len(FUS)
    wt.cell(row=f_tot, column=4, value="Sous-total fusibles Mouser (€ HT)").font = gras
    wt.cell(row=f_tot, column=12, value=f"=SUM(L{f0}:L{f_tot - 1})")
    wt.cell(row=f_tot, column=15, value=f"=SUM(O{f0}:O{f_tot - 1})")
    for c in range(1, len(nt) + 1):
        wt.cell(row=f_tot, column=c).fill = total_fill
        wt.cell(row=f_tot, column=c).border = bord
    for c in (12, 15):
        wt.cell(row=f_tot, column=c).number_format = eur
        wt.cell(row=f_tot, column=c).font = gras
    for c, w in enumerate([5, 16, 7, 44, 16, 24, 18, 9, 9, 9, 11, 12, 9, 11, 12, 10, 7, 52], 1):
        wt.column_dimensions[get_column_letter(c)].width = w
    wt.row_dimensions[4].height = 32
    wt.freeze_panes = "C5"

    # Montage maison (façon B)
    wd = wb.create_sheet("Montage maison")
    wd["A1"] = "Façon B : PCB nus de JLCPCB, toute l'électronique chez Mouser (avant optimisation)"
    wd["A1"].font = titre
    wd["A2"] = ("Les 40 CMS sont achetés chez Mouser et soudés à la main. Les pièces Mouser de l'onglet Nomenclature "
                "(sections B et C) complètent la commande. PU = prix € HT au palier de la quantité commandée.")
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
    wd.cell(row=rb, column=1, value="Budget de la façon B").font = sous_titre
    entetes(wd, rb + 1, ["Poste", "1 carte", "2 cartes", "Remarque"])
    r = rb + 2
    k = {}
    lignes_d = [
        ("commun", "Pièces Mouser de la nomenclature (€ HT)",
         f'=SUMIFS({nom}!$P:$P,{nom}!$H:$H,"Mouser")/(1+{H["tva"]})',
         f'=SUMIFS({nom}!$R:$R,{nom}!$H:$H,"Mouser")/(1+{H["tva"]})', "U1, fusibles, relais, connecteurs, sonde…"),
        ("cms", "CMS et flux (€ HT)", f"=K{dt}", f"=M{dt}", "Tableau ci-dessus"),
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
        ("total", "Total de la façon B (€ TTC)", None, None, ""),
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
                           "Chez Mouser"], eur)
    for c, w in enumerate([44, 14, 14, 40, 16, 22, 22, 30, 9, 9, 12, 9, 12, 20, 7, 50], 1):
        wd.column_dimensions[get_column_letter(c)].width = w
    wd.row_dimensions[4].height = 32
    wd.freeze_panes = "C5"
    diy_total = k["total"]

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
    entetes(wm, 3, ["Référence fabricant", "Réf. Mouser", "Fabricant", "Façons A' et C : 1 carte",
                    "Façons A' et C : 2 cartes", "Façon A : 1 carte", "Façon A : 2 cartes", "Façon B : 1 carte",
                    "Façon B : 2 cartes", "Repères", "Désignation"])
    fus_mpn = {f["mpn"]: f for f in FUS}
    r = 4
    for l in LIGNES:
        if l["fourn"] == "Mouser":
            ref_m = l["ref_f"] if re.match(r"^\d{2,3}-", l["ref_f"]) else ""
            f = fus_mpn.get(l["mpn"])
            vals = [l["mpn"], ref_m, l["fab"], f["q1"] if f else 0, f["q2"] if f else 0, l["q1"], l["q2"], l["q1"],
                    l["q2"], l["rep"], l["desig"]]
            for c, v in enumerate(vals, 1):
                wm.cell(row=r, column=c, value=v).border = bord
            r += 1
    for d in DIY:
        vals = [d["mpn"], d["ref_m"], d["fab"], 0, 0, 0, 0, d["q1"], d["q2"], d["rep"], d["desig"]]
        for c, v in enumerate(vals, 1):
            wm.cell(row=r, column=c, value=v).border = bord
        r += 1
    for c, w in enumerate([24, 22, 18, 12, 12, 12, 12, 12, 12, 16, 60], 1):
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
    notes = ["Prix relevés le 18/12/2026, indicatifs. TME : pages publiques. Mouser et DigiKey : index de recherche "
             "datés (onglet Montage maison).",
             "Prix JLCPCB : composants au premier palier, tarif d'assemblage publié (lien ci-dessous).",
             "Réemploi sur la carte 1 : PT1, PT2 (potentiomètres 22 kΩ d'origine) et LD1 (LED bicolore d'origine).",
             "Les cosses femelles du faisceau du radiateur sont réutilisées.",
             "Colis venant de Chine (JLCPCB, LCSC, AliExpress) : 3 € de droit par catégorie de produit et 2 € de frais "
             "de dossier UE par ligne de déclaration. TME (Pologne) et Reichelt (Allemagne) : pas de douane."]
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
    s["A2"] = ("Montants en € TTC, vernis blanc. JLCPCB livre toujours 5 PCB. « 1 carte » = un jeu de pièces ; "
               "« 2 cartes » = deux jeux.")
    s["A4"] = "Quatre façons de faire"
    s["A4"].font = sous_titre
    entetes(s, 5, ["Façon", "1 carte", "2 cartes", "Par carte (2 cartes)", "Remarque"])
    # numéros des rangées des blocs de détail, fixés d'avance pour les formules du comparatif
    rc = 13                       # en-tête du détail C
    c_lines = ["tme_ht", "tme", "fus_ht", "fus", "pcb", "ecran", "total"]
    rcl = {kk: rc + 1 + i for i, kk in enumerate(c_lines)}
    ra = rcl["total"] + 3         # en-tête du détail A'
    a_lines = ["jlc", "tme_ht", "tme", "fus", "ecran", "total"]
    ral = {kk: ra + 1 + i for i, kk in enumerate(a_lines)}
    rd0 = ral["total"] + 3        # en-tête du détail A
    det = [
        ("jlc", "JLCPCB, vernis blanc (Standard) : PCB + 40 CMS posés", f"=JLCPCB!C{jlc_ttc}", f"=JLCPCB!C{jlc_ttc}",
         "2 cartes montées"),
        ("douane_jlc", "Douane JLCPCB (provision)", f"={H['douane_jlc']}", f"={H['douane_jlc']}", ""),
        ("mouser", "Mouser : pièces à souder, antenne, sonde, connecteurs, entretoises",
         f'=SUMIFS({nom}!$P:$P,{nom}!$H:$H,"Mouser")', f'=SUMIFS({nom}!$R:$R,{nom}!$H:$H,"Mouser")', ""),
        ("port_mouser", "Port Mouser", None, None, "Offert à partir de 75 €"),
        ("reichelt", "Reichelt : PS1", f'=SUMIFS({nom}!$P:$P,{nom}!$H:$H,"Reichelt")',
         f'=SUMIFS({nom}!$R:$R,{nom}!$H:$H,"Reichelt")', "Mouser : professionnels seulement"),
        ("port_reichelt", "Port Reichelt", f"={H['port_reichelt']}", f"={H['port_reichelt']}", ""),
        ("ali", "AliExpress : écran", f'=SUMIFS({nom}!$P:$P,{nom}!$H:$H,"AliExpress")',
         f'=SUMIFS({nom}!$R:$R,{nom}!$H:$H,"AliExpress")', ""),
        ("douane_ali", "Douane et frais UE AliExpress", f"={H['douane_ali']}", f"={H['douane_ali']}", ""),
    ]
    rr_a = {cle: rd0 + 1 + i for i, (cle, *_r) in enumerate(det)}
    rt_j = rd0 + 1 + len(det)
    comp = [
        ("C. Montage maison : TME + fusibles Mouser (recommandée)", f"=B{rcl['total']}", f"=C{rcl['total']}",
         "PCB nus JLCPCB, tout chez TME sauf F1 et F2"),
        ("B. Montage maison : tout chez Mouser + PS1 Reichelt", f"='Montage maison'!B{diy_total}",
         f"='Montage maison'!C{diy_total}", "Calcul précédent (avant optimisation)"),
        ("A'. JLCPCB pose les CMS, reste chez TME + fusibles Mouser", f"=B{ral['total']}", f"=C{ral['total']}",
         "Assemblage Standard (vernis blanc)"),
        ("A. JLCPCB pose les CMS, reste chez Mouser + Reichelt", f"=B{rt_j}", f"=C{rt_j}",
         "Calcul précédent (avant optimisation)"),
    ]
    for i, (n, f1, f2, rem) in enumerate(comp):
        rr = 6 + i
        ligne_tab(s, rr, [n, f1, f2, f"=C{rr}/2", rem], eur, total=(i == 0), ncol=5, cols_fmt=(2, 3, 4),
                  fill=reco_fill if i == 0 else None)
    ligne_tab(s, 10, ["Économie de C par rapport à B", "=B7-B6", "=C7-C6", "=D7-D6", ""], eur, ncol=5,
              cols_fmt=(2, 3, 4))
    s.cell(row=11, column=1, value="Boîtier Acova 895440 d'origine (comparaison)")
    s.cell(row=11, column=2, value=f"={H['origine']}").number_format = eur
    # Détail C
    s.cell(row=rc - 1, column=1, value="Détail C : montage maison, TME + fusibles chez Mouser").font = sous_titre
    entetes(s, rc, ["Poste", "1 carte", "2 cartes", "Remarque"])
    ligne_tab(s, rcl["tme_ht"], ["TME : toutes les pièces sauf F1 et F2 (€ HT)", f"=TME!L{c_sub}", f"=TME!O{c_sub}",
                                 "Onglet TME"], eur)
    ligne_tab(s, rcl["tme"], ["TME, TVA et port compris", f"=B{rcl['tme_ht']}*(1+{H['tva']})+{H['port_tme']}",
                              f"=C{rcl['tme_ht']}*(1+{H['tva']})+{H['port_tme']}", "Pologne : pas de douane"], eur)
    ligne_tab(s, rcl["fus_ht"], ["Mouser : F1 et F2 (€ HT)", f"=TME!L{f_tot}", f"=TME!O{f_tot}",
                                 "Absents de TME pour un particulier"], eur)
    ligne_tab(s, rcl["fus"], ["Mouser, TVA et port compris",
                              f"=B{rcl['fus_ht']}*(1+{H['tva']})+IF(B{rcl['fus_ht']}>={H['seuil']},0,{H['port_mouser']})",
                              f"=C{rcl['fus_ht']}*(1+{H['tva']})+IF(C{rcl['fus_ht']}>={H['seuil']},0,{H['port_mouser']})",
                              "Port offert à partir de 75 €"], eur)
    ligne_tab(s, rcl["pcb"], ["JLCPCB : 5 PCB nus, port et douane",
                              f"=({H['pcb_usd']}+{H['port_jlc_usd']})*{H['taux']}*(1+{H['tva']})+{H['douane_jlc']}",
                              f"=({H['pcb_usd']}+{H['port_jlc_usd']})*{H['taux']}*(1+{H['tva']})+{H['douane_jlc']}",
                              "Vernis blanc, HASL sans plomb"], eur)
    ligne_tab(s, rcl["ecran"], ["AliExpress : écran, douane et frais UE",
                                f'=SUMIFS({nom}!$P:$P,{nom}!$H:$H,"AliExpress")+{H["douane_ali"]}',
                                f'=SUMIFS({nom}!$R:$R,{nom}!$H:$H,"AliExpress")+{H["douane_ali"]}', ""], eur)
    ligne_tab(s, rcl["total"], ["Total C", f"=B{rcl['tme']}+B{rcl['fus']}+B{rcl['pcb']}+B{rcl['ecran']}",
                                f"=C{rcl['tme']}+C{rcl['fus']}+C{rcl['pcb']}+C{rcl['ecran']}", ""], eur, total=True)
    # Détail A'
    s.cell(row=ra - 1, column=1, value="Détail A' : JLCPCB pose les CMS, reste chez TME + fusibles chez Mouser").font = sous_titre
    entetes(s, ra, ["Poste", "1 carte", "2 cartes", "Remarque"])
    ligne_tab(s, ral["jlc"], ["JLCPCB : PCB + 40 CMS posés (blanc, Standard), douane",
                              f"=JLCPCB!C{jlc_ttc}+{H['douane_jlc']}", f"=JLCPCB!C{jlc_ttc}+{H['douane_jlc']}",
                              "2 cartes montées"], eur)
    ligne_tab(s, ral["tme_ht"], ["TME : pièces à souder à la main (€ HT)", f"=TME!L{a_sub}", f"=TME!O{a_sub}",
                                 "Colonne « Façon A' » de l'onglet TME"], eur)
    ligne_tab(s, ral["tme"], ["TME, TVA et port compris", f"=B{ral['tme_ht']}*(1+{H['tva']})+{H['port_tme']}",
                              f"=C{ral['tme_ht']}*(1+{H['tva']})+{H['port_tme']}", ""], eur)
    ligne_tab(s, ral["fus"], ["Mouser : F1 et F2, TVA et port compris", f"=B{rcl['fus']}", f"=C{rcl['fus']}", ""], eur)
    ligne_tab(s, ral["ecran"], ["AliExpress : écran, douane et frais UE", f"=B{rcl['ecran']}", f"=C{rcl['ecran']}", ""], eur)
    ligne_tab(s, ral["total"], ["Total A'", f"=B{ral['jlc']}+B{ral['tme']}+B{ral['fus']}+B{ral['ecran']}",
                                f"=C{ral['jlc']}+C{ral['tme']}+C{ral['fus']}+C{ral['ecran']}", ""], eur, total=True)
    # Détail A
    s.cell(row=rd0 - 1, column=1, value="Détail A : JLCPCB pose les CMS, reste chez Mouser + Reichelt").font = sous_titre
    entetes(s, rd0, ["Poste", "1 carte", "2 cartes", "Remarque"])
    for cle, lib, f1, f2, rem in det:
        if cle == "port_mouser":
            f1 = f"=IF(B{rr_a['mouser']}/(1+{H['tva']})>={H['seuil']},0,{H['port_mouser']})"
            f2 = f"=IF(C{rr_a['mouser']}/(1+{H['tva']})>={H['seuil']},0,{H['port_mouser']})"
        ligne_tab(s, rr_a[cle], [lib, f1, f2, rem], eur)
    ligne_tab(s, rt_j, ["Total A", f"=SUM(B{rd0 + 1}:B{rt_j - 1})", f"=SUM(C{rd0 + 1}:C{rt_j - 1})", ""], eur,
              total=True)
    ligne_tab(s, rt_j + 1, ["Pour comparaison : même total avec un vernis vert (Economic)",
                            f"=B{rt_j}-B{rr_a['jlc']}+JLCPCB!B{jlc_ttc}", f"=C{rt_j}-C{rr_a['jlc']}+JLCPCB!B{jlc_ttc}",
                            "Non retenu"], eur)
    rsec = rt_j + 3
    entetes(s, rsec, ["Façon A : matériel par section (hors frais et port)", "1 carte", "2 cartes", "Remarque"])
    secs = [("A", "Pièces seules, comprises dans la commande JLCPCB"), ("B", "Carte 1 : PT1, PT2 et LD1 réutilisés"),
            ("C", "")]
    for i, (kk, rem) in enumerate(secs):
        ligne_tab(s, rsec + 1 + i, [SECTIONS[kk], f'=SUMIFS({nom}!$P:$P,{nom}!$B:$B,"{kk}.*")',
                                    f'=SUMIFS({nom}!$R:$R,{nom}!$B:$B,"{kk}.*")', rem], eur)
    s.cell(row=rsec + 5, column=1, value="Option non comptée : sonde CTN du corps (J4), 4,81 € HT chez TME.")
    for c, w in enumerate([58, 14, 14, 16, 46], 1):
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
    w(f"| **C. Montage maison : tout chez TME, sauf F1 et F2 chez Mouser (recommandée)** | **{eur(C1['total'])}** | "
      f"**{eur(C2['total'])}** | **{eur(C2['total'] / 2)}** |")
    w(f"| B. Montage maison : tout chez Mouser, PS1 chez Reichelt (calcul précédent) | {eur(B1['total'])} | "
      f"{eur(B2['total'])} | {eur(B2['total'] / 2)} |")
    w(f"| A'. JLCPCB pose les 40 CMS, le reste chez TME (+ F1 et F2 chez Mouser) | {eur(P1['total'])} | "
      f"{eur(P2['total'])} | {eur(P2['total'] / 2)} |")
    w(f"| A. JLCPCB pose les 40 CMS, le reste chez Mouser et Reichelt (calcul précédent) | {eur(A1['blanc'])} | "
      f"{eur(A2['blanc'])} | {eur(A2['blanc'] / 2)} |")
    w("")
    w(f"La façon C économise **{eur(B1['total'] - C1['total'])}** (1 carte) et **{eur(B2['total'] - C2['total'])}** "
      f"(2 cartes) par rapport à la façon B. Pour comparaison, le boîtier Acova 895440 d'origine coûte ≈ {eur(ORIGINE)}.")
    w("Les douanes de 2026 sont comptées partout (§ 5). Le port Mouser sous 75 € est estimé à 24 € TTC.")
    w("")
    w("## 2. Ce qui change (optimisation du 18/12)")
    w("")
    w("| Pièce | Avant | Maintenant | Pourquoi |")
    w("|---|---|---|---|")
    w("| Fournisseur principal | Mouser (port 24 € sous 75 €) + Reichelt pour PS1 (port 7,90 €) | **TME** (Pologne) : "
      "port 7,08 € TTC jusqu'à 15 kg, sans douane, vente aux particuliers | Un seul colis européen ; prix proches de "
      "Mouser |")
    w("| Relais RL1 | Omron G2RL-1A-E, 2,99 € HT (Mouser) | Omron G2RL-1A-E, 3,30 € HT (TME, 36 en stock) | Déjà le "
      "prix plancher d'un 16 A homologué. Équivalent vérifié : **Hongfa HF115F/005-1HS3A** (≈ 0,5 € de moins), voir "
      "ci-dessous |")
    w("| Fusibles F1, F2 | Mouser | Mouser (inchangé) | Introuvables ailleurs au détail : TME n'a plus F2 et attend F1 "
      "le 15/01/2027 ; Farnell vend F1 par 500. Ils coûtent 3,67 € HT ; c'est le port Mouser (≈ 24 €) qui pèse |")
    w("| Antenne | TE Linx ANT-2.4-FPC-SH50UF, 4,32 € HT | **Quectel YF0026AA**, 0,91 € HT (TME) | AliExpress "
      "n'est plus moins cher : 5,29 € les 2 + 5 € de frais UE |")
    w("| Sonde J3 | DS18B20 DFRobot, 5,93 € HT | **CTN 10 kΩ TEWA, étanche IP68, B = 3977, câble de 1,5 m**, 4,81 € HT "
      "(TME) | Ton choix. AliExpress : 0,23 € + 3,67 € de port + 5 € de frais UE ≈ 8,90 € |")
    w("| PS1 | Mean Well IRM-03-5, Reichelt 6,25 € TTC + port 7,90 € | Même module chez TME : 4,80 € HT (5,76 € TTC), "
      "même colis | Hi-Link HLK-PM01 (≈ 2,65 €) écarté : brochage différent et aucune homologation fiable |")
    w("| CMS | Mouser, avec 5 remplaçants | TME : vrai AO3400A, USBLC6-2SC6**Y** (version automobile), C12 22 µF "
      "**10 V** | Le 22 µF 25 V n'est plus vendu ; 10 V suffit sur le 3,3 V |")
    w("| Entretoises et vis | Essentra, 4,68 € HT par carte (Mouser) | FIX&FASTEN et Dremec, 2,90 € HT par 10 (TME) | "
      "Moins cher, et de quoi faire deux cartes |")
    w("| Flux | Chip Quik SMD291NL, 9,86 € HT | AG Termopasty, gel 1,5 g, 2,79 € HT (TME) | Suffisant pour 2 cartes |")
    w("| TP1 à TP3, J2 | Achetés | **Facultatifs**, non comptés | Une boucle de fil dans le trou de TP suffit pour la "
      "pince de masse ; J2 ne sert que si l'USB-C ne programme pas |")
    w("")
    w("**Relais Hongfa HF115F/005-1HS3A, vérifié sur sa fiche technique :**")
    w("")
    w("- même boîtier que l'Omron (29 × 12,7 × 15,7 mm), bobine de 400 mW au lieu de 530 mW ;")
    w("- isolement renforcé VDE 0700 / 0631, 5 kV entre bobine et contacts, 10 mm de ligne de fuite, UL et VDE ;")
    w("- grille de 7,56 × 20,16 × 5,04 mm au lieu de 7,5 × 20 × 5 mm : une fois centré, l'écart est d'au plus 0,1 mm,")
    w("  et ses pattes de 0,5 × 0,8 mm entrent dans les trous de 1,3 mm (marge ≈ 0,04 mm au plus juste) ;")
    w("- prendre le suffixe **A** (contacts AgSnO₂, sans cadmium) plutôt que -1HS3 (AgCdO) ;")
    w("- LCSC (C81373, 2,32 $) : à éviter seul, les frais UE (≈ 5 €) annulent le gain ; TME vend un « HF115F-I » dont le")
    w("  suffixe n'est pas vérifié.")
    w("")
    w("**Sonde CTN sur J3 :** les 2 fils vont sur J3.2 et J3.3, J3.1 reste libre. La résistance de rappel R8 (4,7 kΩ) ne")
    w("change pas : l'ESP32-C6 mesure de 0 à 3,3 V (atténuation de 12 dB, ±40 mV) et la tension sur J3.2 va de 2,90 V à")
    w("0 °C à 1,14 V à 40 °C (2,40 V à 20 °C). Dans le firmware : CTN de 10 kΩ, B = 3977, rappel de 4,7 kΩ vers 3,3 V.")
    w("")
    w("## 3. Commande recommandée : façon C, montage maison")
    w("")
    w(f"### 3.1 TME ({eur(C1['tme_ht'])} HT pour 1 carte, {eur(C2['tme_ht'])} HT pour 2 ; port 7,08 € TTC)")
    w("")
    w("Prix € HT au palier de la quantité achetée ; minimums et multiples de TME compris.")
    w("")
    w("| Repères | Qté 1 / 2 cartes | Désignation | Référence | Symbole TME | PU HT | Stock | À savoir |")
    w("|---|---:|---|---|---|---:|---:|---|")
    for t in TME:
        pu = t["pu2"] if t["q1"] == 0 else t["pu1"]
        w(f"| {t['rep']} | {t['q1']} / {t['q2']} | {t['desig']} | [{t['fab']} {t['mpn']}]({t['url']}) | {t['sym']} | "
          f"{fr(pu, 3)} € | {t['stock']} | {t['rem']} |")
    w("")
    w(f"### 3.2 Mouser : F1 et F2 ({eur(C1['fus_ht'])} HT pour 1 carte ; port ≈ 24 € TTC)")
    w("")
    w("| Repères | Qté 1 / 2 cartes | Désignation | Référence | PU HT | Stock | À savoir |")
    w("|---|---:|---|---|---:|---:|---|")
    for f in FUS:
        w(f"| {f['rep']} | {f['q1']} / {f['q2']} | {f['desig']} | [{f['fab']} {f['mpn']}]({f['url']}) | "
          f"{fr(fus_pu(f), 3)} € | {f['stock']} | {f['rem']} |")
    w("")
    w("DigiKey a aussi les deux fusibles (port de 25 € sous 75 €). Pour se passer de cette commande, il faudrait changer")
    w("les empreintes de F1 et F2 (par exemple des fusibles 5 × 20 sur clips, vendus chez TME) et reprendre le routage")
    w("230 V : une nouvelle version de la carte.")
    w("")
    w("### 3.3 AliExpress : l'écran")
    w("")
    for l in LIGNES:
        if l["fourn"] == "AliExpress":
            w(f"- [{l['desig']}]({l['lien']}) : ≈ {eur(pu_ttc(l))} TTC, plus {eur(ALI_DOUANE)} de douane et de frais UE "
              f"par colis. {l['alt']}. {l['rem']}.")
    w("")
    w(f"### 3.4 JLCPCB : 5 PCB nus, vernis blanc ({eur(PCB_NUS_TTC)} TTC port compris, + {eur(JLC_DOUANE)} de douane)")
    w("")
    w("Commander seulement les PCB, sans assemblage. Fichiers : [production-V002](../production-V002/A-LIRE.md).")
    w(f"Pochoir en option (+ {eur(POCHOIR_TTC)}), utile seulement avec un poste à air chaud ou une plaque chauffante.")
    w("")
    w("### 3.5 Listes à coller")
    w("")
    w("TME, 2 cartes (symbole TME, quantité ; panier → import d'une liste) :")
    w("")
    w("```text")
    for t in TME:
        if t["q2"]:
            w(f"{t['sym']} {t['q2']}")
    w("```")
    w("")
    w("Mouser, 2 cartes (outil « BOM » de mouser.fr) :")
    w("")
    w("```text")
    for f in FUS:
        w(f"{f['mpn']};{f['q2']}")
    w("```")
    w("")
    w("### 3.6 Soudure à la main")
    w("")
    w("- Au fer, avec une panne fine : les résistances et condensateurs 0805, les diodes, Q2, U2, U4, U5, SW1, SW2.")
    w("- **J1 (USB-C, pas de 0,5 mm)** : la pièce la plus délicate. Beaucoup de flux, souder les 12 plots en tirant la")
    w("  goutte, retirer les ponts à la tresse, puis les 4 pattes du blindage. Une prise de rechange est prévue.")
    w("- **U1** : la pastille centrale se soude au fer par les 9 vias de la face arrière (voir la")
    w("  [mise en service](../Mise-en-service-V002.md), étape 0).")
    w("- À prévoir si tu ne les as pas : tresse à dessouder, brucelles, loupe, alcool isopropylique.")
    w("- Réemploi sur la carte 1 : PT1, PT2 (potentiomètres 22 kΩ d'origine, avec leurs axes), LD1 (LED bicolore")
    w("  d'origine), cosses femelles du faisceau du radiateur.")
    w("")
    w("## 4. Si JLCPCB pose les CMS (façon A')")
    w("")
    w("Commande JLCPCB du § 6 (40 CMS posés), puis chez TME seulement les lignes à souder à la main : U1, PS1, RL1, RV1,")
    w("C1, CN1 à CN5, J3, J4, J6, l'antenne, la sonde, les entretoises, les vis, le flux, et pour la carte 2 la LED et")
    w(f"les potentiomètres ({eur(P1['tme_ht'])} HT pour 1 carte, {eur(P2['tme_ht'])} HT pour 2). F1, F2 et l'écran comme")
    w(f"en façon C. Total : {eur(P1['total'])} (1 carte), {eur(P2['total'])} (2 cartes).")
    w("")
    w("## 5. Douane et port en 2026")
    w("")
    w("| Expéditeur | Port | Douane et frais |")
    w("|---|---|---|")
    w("| TME (Pologne), Reichelt (Allemagne) | 7,08 € TTC ; 7,90 € TTC | Aucun (Union européenne) |")
    w("| Mouser, DigiKey (États-Unis) | Offert à partir de 75 € ; sinon ≈ 24 € (Mouser), 25 € (DigiKey) | Inclus |")
    w(f"| JLCPCB, LCSC, AliExpress (Chine) | Variable | **3 € de droit par catégorie de produit** (depuis le "
      f"1/7/2026) **+ 2 € de frais de dossier UE par ligne** (depuis le 1/11/2026), par colis |")
    w("")
    w("Un colis LCSC de composants compterait une dizaine de catégories (condensateurs, résistances, diodes, connecteurs,")
    w("relais, fusibles, modules…) : ≈ 50 € de frais. C'est pourquoi les pièces ne sont plus achetées en Chine, sauf")
    w("l'écran. Le colis JLCPCB (une seule catégorie) paie environ 5 €.")
    w("")
    w("## 6. Couleur du vernis : blanc (choix du 18/12)")
    w("")
    w("Avec un vernis blanc et du HASL sans plomb, le portail JLCPCB n'accepte que l'assemblage **Standard** (observé")
    w("le 18/12) ; en vert, l'assemblage **Economic** aurait suffi. Ce surcoût ne concerne que les façons A et A' : la")
    w(f"façon C n'achète que les PCB nus ({fr(PCB_USD)} $ HT les 5, en blanc).")
    w("")
    w("| Poste JLCPCB ($ HT) | Blanc, Standard (retenu) | Vert, Economic (comparaison) |")
    w("|---|---:|---:|")
    for nom_p, e, s_, _ in POSTES:
        w(f"| {nom_p} | {fr(s_)} | {fr(e)} |")
    w(f"| **Total HT ($)** | **{fr(STD_USD)}** | **{fr(ECO_USD)}** |")
    w(f"| **Total TTC (€)** | **{eur(STD_TTC)}** | **{eur(ECO_TTC)}** |")
    w("")
    w("La couleur ne figure pas dans les Gerber : la choisir dans le formulaire de commande (voir")
    w("[A-LIRE.md](../production-V002/A-LIRE.md)). En Standard, JLCPCB peut demander des rails ou un panneau (carte de")
    w("60 mm de large) : à voir au devis.")
    w("")
    w("## 7. Comparaison : façon B, tout chez Mouser")
    w("")
    w("| Poste | 1 carte | 2 cartes |")
    w("|---|---:|---:|")
    w(f"| JLCPCB : 5 PCB nus, vernis blanc, port | {eur(B1['pcb'])} | {eur(B2['pcb'])} |")
    w(f"| Douane JLCPCB (provision) | {eur(JLC_DOUANE)} | {eur(JLC_DOUANE)} |")
    w(f"| Mouser : panier HT (pièces de la façon A + CMS et flux) | {eur(B1['panier_ht'])} | {eur(B2['panier_ht'])} |")
    w(f"| Mouser : TVA comprise, port compris | {eur(B1['mouser'])} | {eur(B2['mouser'])} |")
    w(f"| Reichelt : PS1 + port | {eur(B1['reichelt'])} | {eur(B2['reichelt'])} |")
    w(f"| AliExpress : écran, douane et frais UE | {eur(B1['ali'])} | {eur(B2['ali'])} |")
    w(f"| **Total** | **{eur(B1['total'])}** | **{eur(B2['total'])}** |")
    w("")
    w("CMS chez Mouser (€ HT, au palier de la quantité commandée) :")
    w("")
    w("| Repères | Qté 1 / 2 cartes | Désignation | Référence | PU HT | Remplace | À savoir |")
    w("|---|---:|---|---|---:|---|---|")
    for d in DIY:
        w(f"| {d['rep']} | {d['q1']} / {d['q2']} | {d['desig']} | [{d['fab']} {d['mpn']}]({d['lien']}) | "
          f"{fr(d['pu'], 3)} € | {d['remplace']} | {d['rem']} |")
    w("")
    w("Remplacements (même boîtier, même brochage ; le schéma garde les références d'origine) :")
    w("")
    w("| Repère | Référence de la carte | Chez Mouser | Chez TME | Pourquoi il convient |")
    w("|---|---|---|---|---|")
    w("| J1 | HRO TYPE-C-31-M-12 | GCT USB4105-GF-A | GCT USB4105-GF-A | Pastilles, fentes et trous à ±0,05 mm de "
      "l'empreinte HRO ; dépasse ≈ 0,5 mm de plus du bord (à prévoir pour le boîtier) |")
    w("| U2 | AMS1117-3.3 | TI TLV1117LV33DCYR | TI TLV1117LV33DCYR | Même brochage (1 GND, 2 et languette OUT, 3 IN) ; "
      "stable avec des condensateurs céramiques ; entrée ≤ 5,5 V, ici ≤ 5 V |")
    w("| Q2 | AO3400A | Panjit PJA3400 | AO3400A (exact) | Même brochage (1 G, 2 S, 3 D) ; 30 V ; ≤ 60 mΩ à 2,5 V |")
    w("| D4, D6 | PESD3V3S1BA | Bourns CDSOD323-T03C | Bourns CDSOD323-T03C | SOD-323 bidirectionnelle 3,3 V, sans "
      "sens ; 3 pF au lieu de 35 pF, sans effet sur la sonde et la CTN |")
    w("| D5 | USBLC6-2SC6 | USBLC6-2SC6 | USBLC6-2SC6Y | Version automobile, même brochage |")
    w("| C12 | Samsung CL21A226MAQNNNE (25 V) | Murata GRM21BR61E226ME44L | Samsung CL21A226MPQNNNE (10 V) | "
      "22 µF X5R 0805 sur la sortie 3,3 V |")
    w("")
    w("## 8. Comparaison : façon A, JLCPCB + Mouser et Reichelt")
    w("")
    w(f"### 8.1 JLCPCB : 40 CMS posés ({REFS} références, dont {REFS_EXT} Extended)")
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
    w("| Poste (façon A) | 1 carte | 2 cartes |")
    w("|---|---:|---:|")
    w(f"| JLCPCB, vernis blanc (Standard) : 5 PCB, dont 2 avec les 40 CMS posés | {eur(STD_TTC)} | {eur(STD_TTC)} |")
    w(f"| Douane JLCPCB (provision) | {eur(JLC_DOUANE)} | {eur(JLC_DOUANE)} |")
    w(f"| Mouser : pièces à souder, antenne, sonde, connecteurs, entretoises | {eur(A1['mouser'])} | "
      f"{eur(A2['mouser'])} |")
    w(f"| Port Mouser (offert à partir de 75 €) | {eur(A1['port_mouser'])} | {eur(A2['port_mouser'])} |")
    w(f"| Reichelt : PS1 + port | {eur(A1['reichelt'] + REICHELT_PORT)} | {eur(A2['reichelt'] + REICHELT_PORT)} |")
    w(f"| AliExpress : écran, douane et frais UE | {eur(A1['ali'] + ALI_DOUANE)} | {eur(A2['ali'] + ALI_DOUANE)} |")
    w(f"| **Total** | **{eur(A1['blanc'])}** | **{eur(A2['blanc'])}** |")
    w("")
    w("### 8.2 Pièces de la façon A chez Mouser et Reichelt")
    w("")
    w("| Repères | Qté 1 / 2 cartes | Désignation | Référence | Fournisseur | PU TTC | À savoir |")
    w("|---|---:|---|---|---|---:|---|")
    for l in LIGNES[NB_A:]:
        if l["sec"] == "D" or l["fourn"] == "AliExpress":
            continue
        w(f"| {l['rep']} | {l['q1']} / {l['q2']} | {l['desig']} | [{(l['fab'] + ' ' + l['mpn']).strip()}]"
          f"({l['lien']}) | {l['fourn']} | {eur(pu_ttc(l))} | {l['rem']} |")
    w("")
    w("## 9. À vérifier avant de commander")
    w("")
    w("1. **Stocks TME** (18/12) : relais G2RL 36, antenne 39, sonde 69, TLV1117LV33 248, USBLC6-2SC6Y 252,")
    w("   CDSOD323-T03C 340. Le prix de C12 vient d'un index de recherche.")
    w("2. **Fusibles** : seulement chez Mouser ou DigiKey ; TME attend F1 (3403.0285.23) le 15/01/2027 et n'a plus F2.")
    w("3. **Écran** : module **8 broches au pas de 2,54** dans l'ordre GND, VCC, SCL, SDA, RES, DC, CS, BLK (celui de J6) ;")
    w("   comparer ses trous de fixation à l'entraxe de H3 à H6 (32 × 25 mm). Le Waveshare 22224 ne convient pas.")
    w("4. **Entretoises** : l'écran est à ≈ 11 mm de la carte (J6 de 8,5 mm + 2,5 mm de la barrette de l'écran) ; avec")
    w("   des entretoises de 10 mm, ajouter une rondelle nylon M2 d'≈ 1 mm ou ajuster au montage.")
    w("5. **Sonde** : CTN entre J3.2 et J3.3 ; B = 3977 dans le firmware.")
    w("6. **C1** : EEU-FR1A471 (pas de 3,5 mm), pas EEU-FR1A471B (pas de 5 mm).")
    w("7. **Cosses 62409-1** : TE conseille des trous de 1,4 mm et une carte de 3,18 mm ; vérifier la tenue sur 1,6 mm.")
    w("8. **Carte 2** : LED L-115WEGW (vérifier l'ordre des couleurs) et potentiomètres PT10**LH**01, pas PT10LV.")
    w("9. **Antenne** : connecteur U.FL (IPEX MHF1) ; ne jamais faire émettre U1 sans antenne.")
    w("10. **Façons A et A'** : vernis blanc et assemblage **Standard** dans le formulaire JLCPCB ; cocher la")
    w("    confirmation du placement ; stocks de R4, R5 (C2077706, 350 le 18/12), D5 et D6.")
    w("11. **Port Mouser** : offert à partir de 75 € ; en dessous, estimé à 24 € TTC (montant exact au panier).")
    w("")
    w("## 10. Sources")
    w("")
    w("- Taux de change : [BCE, 18/12/2026](https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml).")
    w("- TME : [port et délais](https://www.tme.eu/fr/how-to-buy/7307/Moyens-et-couts-de-transport/),")
    w("  [conditions pour les particuliers](https://www.tme.eu/fr/cooperation/terms-of-cooperation---consumer/6386/Cooperation3i/).")
    w("- Douane UE 2026 : [LCSC, droit de 3 €](https://www.lcsc.com/help-center/notice/eu-low-value-import-regulations-2026),")
    w("  [LCSC, frais de dossier de 2 €](https://www.lcsc.com/help-center/notice/eu-union-handling-fee),")
    w("  [FAQ JLCPCB](https://jlcpcb.com/help/article/eu-customs-reform-faq).")
    w("- JLCPCB : [tarif d'assemblage](https://jlcpcb.com/help/article/pcb-assembly-price),")
    w("  [simulateur](https://cart.jlcpcb.com/quote), [pochoir](https://jlcpcb.com/help/article/how-to-order-a-stencil).")
    w("- Port : [Mouser](https://www.mouser.be/fr/new-customers/), [Reichelt](https://www.reichelt.com/fr/fr/shop/service/-12_28),")
    w("  [DigiKey](https://www.digikey.fr/fr/help-support/delivery-information/delivery-time-and-cost),")
    w("  [Farnell](https://fr.farnell.com/help-informations-de-livraison).")
    w("- Relais : [Hongfa HF115F](https://source.hongfa.com/Uploads/Product/PDF/HF115F_en.pdf),")
    w("  [Omron G2RL](https://omronfs.omron.com/en_US/ecb/products/pdf/en-g2rl.pdf).")
    w("- USB-C : [dessin HRO](https://www.lcsc.com/datasheet/C165948.pdf), [dessin GCT USB4105](https://gct.co/files/drawings/usb4105.pdf).")
    w("- LDO : [TI TLV1117LV](https://www.ti.com/lit/ds/symlink/tlv1117lv.pdf).")
    w("- ADC de l'ESP32-C6 (0 à 3,3 V à 12 dB) : fiche technique Espressif ESP32-C6, caractéristiques de l'ADC.")
    w("")
    with open(MD, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(o))


if __name__ == "__main__":
    creer_xlsx()
    creer_md()
    print(f"A : {NB_A} lignes JLCPCB, {REFS_EXT} Extended ; TME : {len(TME)} lignes ({NB_TME_CMS} CMS)")
    print(f"JLCPCB Economic {ECO_TTC:.2f} € TTC ; Standard {STD_TTC:.2f} € TTC ; PCB nus {PCB_NUS_TTC:.2f} € TTC")
    for nom_b, b1, b2 in (("A ", A1, A2), ("B ", B1, B2), ("A'", P1, P2), ("C ", C1, C2)):
        t1 = b1.get("total", b1.get("blanc"))
        t2 = b2.get("total", b2.get("blanc"))
        print(f"{nom_b} : 1 carte {t1:.2f} € ; 2 cartes {t2:.2f} €")
    print("C détail 1 carte:", {x: round(v, 2) for x, v in C1.items()})
    print("C détail 2 cartes:", {x: round(v, 2) for x, v in C2.items()})
    print("A' détail 1 carte:", {x: round(v, 2) for x, v in P1.items()})
    print("fichiers :", XLSX, MD)
