# -*- coding: utf-8 -*-
"""Adapte la configuration KDT_Hierarchical_KiBot de la copie (YAML, script de lancement, notes, README, CHANGELOG).
configurer_kibot.py <dossier_copie> <dossier_des_scripts>
Fins de ligne Unix pour les fichiers texte du modele (bash refuse les CRLF), puis installe lancer_kibot.sh."""
import io
import os
import sys

W = sys.argv[1]
SCRIPTS = sys.argv[2]

for racine, dossiers, fichiers in os.walk(W):
    dossiers[:] = [d for d in dossiers if d not in ("radiateur.pretty", "3d", "fonts", "colors", ".git")]
    for f in fichiers:
        if f.endswith((".sh", ".py", ".yaml", ".txt", ".md")):
            p = os.path.join(racine, f)
            data = open(p, "rb").read()
            if b"\r\n" in data:
                open(p, "wb").write(data.replace(b"\r\n", b"\n"))
data = open(os.path.join(SCRIPTS, "lancer_kibot.sh"), "rb").read().replace(b"\r\n", b"\n")
open(os.path.join(W, "lancer_kibot.sh"), "wb").write(data)


def lire(rel):
    return io.open(os.path.join(W, rel), encoding="utf-8").read()


def ecrire(rel, texte):
    with io.open(os.path.join(W, rel), "w", encoding="utf-8", newline="\n") as f:
        f.write(texte)


def remplacer(rel, pairs):
    t = lire(rel)
    for avant, apres in pairs:
        n = t.count(avant)
        if n != 1:
            raise SystemExit("%s : %r trouve %d fois" % (rel, avant, n))
        t = t.replace(avant, apres)
    ecrire(rel, t)


remplacer("kibot_yaml/kibot_main.yaml", [
    ("  PROJECT_NAME: Project Name\n  BOARD_NAME: Board Name\n",
     "  PROJECT_NAME: 'OléoPilot'\n  BOARD_NAME: 'OléoPilot C6'\n"),
    ("  COMPANY: Company Name\n  DESIGNER: Author\n",
     "  COMPANY: 'E-media'\n  DESIGNER: 'Tevaï THIBAUDET'\n"),
    ("  LOGO: 'Logos/dummy_logo.png'\n  GIT_URL: 'https://github.com/nguyen-v/KDT_Hierarchical_KiBot'\n",
     "  LOGO: 'Logos/oleopilot_logo.png'\n  GIT_URL: ''\n"),
    ("  MPN_FIELD: 'Manufacturer Part Number'\n", "  MPN_FIELD: 'MPN'\n"),
    ("  SHEET_WKS: ${KIPRJMOD}/Templates/KDT_Template_PCB_GIT_A4.kicad_wks\n",
     "  SHEET_WKS: ${KIPRJMOD}/Templates/KDT_Template_PCB_GIT_A3.kicad_wks\n"),
    # Windows ne distingue pas 3D (sortie STEP) de 3d (modeles du projet) : la sortie STEP va dans STEP
    ("  3D_DIR: 3D\n", "  3D_DIR: STEP\n"),
    # pas d'impedance controlee sur cette carte : pas de tableau d'impedance
    ("      - @CSV_COMP_COUNT_OUPUT@\n      - @CSV_IMPEDANCE_TABLE_OUTPUT@\n", "      - @CSV_COMP_COUNT_OUPUT@\n"),
    # KiCanvas n'est pas genere (commente dans les groupes du modele) : sinon rubrique vide dans la page web
    ("  # Generate webpage for exploring PCB/SCH files\n  - file: kibot_out_html_kicanvas.yaml\n    definitions:\n"
     "      NAME: @HTML_KICANVAS_OUTPUT@\n      COMMENT: KiCanvas webpage\n      DIR: KiCanvas\n\n", ""),
])

# KiCad 10 : meme groupe que KiCad 9 (ODB++ compris)
remplacer("kibot_launch.sh", [('=~ ^9\\.[0-9]+\\.[0-9]+$ ]]', '=~ ^(9|10)\\.[0-9]+\\.[0-9]+$ ]]')])

# BOM : la reference fournisseur du projet est le champ LCSC ; pas de regroupement des connecteurs
# (par defaut, KiBot met CN1 a CN5, J1 a J6 sur une seule ligne)
for rel in ("kibot_yaml/kibot_out_csv_bom.yaml", "kibot_yaml/kibot_out_html_bom.yaml"):
    remplacer(rel, [('      - "Supplier Part Number"\n', '      - "LCSC"\n')])
remplacer("kibot_yaml/kibot_out_csv_bom.yaml", [("    format: CSV\n", "    format: CSV\n    group_connectors: false\n")])
remplacer("kibot_yaml/kibot_out_html_bom.yaml", [("    format: HTML\n", "    format: HTML\n    group_connectors: false\n")])
remplacer("kibot_yaml/kibot_out_html_ibom.yaml", [("show_fields: 'Value,Footprint,@MPN_FIELD@'",
                                                   "show_fields: 'Value,Footprint,@MPN_FIELD@,LCSC'")])

ecrire("kibot_resources/templates/impedance_table.txt",
       "Transmission Line,Impedance [ohms],Tolerance [ohms],Layer,Trace Width [mm],Gap [mm],Ref. Layers\n")

# Photos d'assemblage (avec et sans ecran ; l'antenne est masquee dans la copie de la carte) :
# meme rendu que png_3d_viewer, plus le choix des pieces montrees.
t3d = lire("kibot_yaml/kibot_out_png_3d_viewer.yaml")
t3d = t3d.replace("    view: '@VIEW@'\n", "    view: '@VIEW@'\n    show_components: @SHOW@\n", 1)
t3d = t3d.rstrip() + "\n"
t3d = t3d.replace("  KEY_COLOR: '#00FF00'\n", "  KEY_COLOR: '#00FF00'\n  SHOW: all\n", 1)
if "show_components: @SHOW@" not in t3d or "SHOW: all" not in t3d:
    raise SystemExit("kibot_out_png_3d_viewer.yaml : modele inattendu")
ecrire("kibot_yaml/kibot_out_png_3d_photo.yaml", t3d)
refs = io.open(os.path.join(W, "radiateur-acova-sans-ecran.txt"), encoding="utf-8").read().strip()
if "J6" in refs.split(", ") or "U1" not in refs.split(", "):
    raise SystemExit("liste des pieces sans ecran incorrecte")
photos = ""
for nom, commentaire, vue, angle, montrer in (
        ("png_3d_photo_dessus_ecran", "Photo 3D dessus avec ecran", "top", False, "all"),
        ("png_3d_photo_dessus_sans_ecran", "Photo 3D dessus sans ecran", "top", False, "'[%s]'" % refs),
        ("png_3d_photo_34_ecran", "Photo 3D 3/4 avec ecran", "top", True, "all"),
        ("png_3d_photo_34_sans_ecran", "Photo 3D 3/4 sans ecran", "top", True, "'[%s]'" % refs)):
    photos += ("  - file: kibot_out_png_3d_photo.yaml\n    definitions:\n      NAME: %s\n      COMMENT: %s\n"
               "      DIR: @IMAGES_DIR@\n      SUFFIX: %s\n      VIEW: %s\n" % (nom, commentaire, nom[7:], vue))
    if angle:
        photos += ("      ROTATE_X: @3D_VIEWER_ROT_X@\n      ROTATE_Y: @3D_VIEWER_ROT_Y@\n"
                   "      ROTATE_Z: @3D_VIEWER_ROT_Z@\n      ZOOM: @3D_VIEWER_ZOOM@\n")
    photos += "      KEY_COLOR: '@KEY_COLOR@'\n      SHOW: %s\n\n" % montrer
remplacer("kibot_yaml/kibot_main.yaml", [
    ("  # STEP file ------------------------------------------------------------------\n",
     "  # Photos d'assemblage (sans antenne, avec et sans ecran) ----------------------\n" + photos +
     "  # STEP file ------------------------------------------------------------------\n"),
    ("      - @PNG_3D_VIEWER_ANGLED_BOTTOM@\n\n  - name: bom\n",
     "      - @PNG_3D_VIEWER_ANGLED_BOTTOM@\n      - png_3d_photo_dessus_ecran\n      - png_3d_photo_dessus_sans_ecran\n"
     "      - png_3d_photo_34_ecran\n      - png_3d_photo_34_sans_ecran\n\n  - name: bom\n"),
])
remplacer("kibot_yaml/kibot_out_pdf_assembly.yaml", [
    ("        sheet: Top/Bottom View\n        sheet_reference_color: '#000000'\n        layers:\n"
     "          - layer: '@LAYER_TITLE_PAGE@'\n            color: '#000000'\n",
     "        sheet: Top/Bottom View\n        sheet_reference_color: '#000000'\n        layers:\n"
     "          - layer: '@LAYER_TITLE_PAGE@'\n            color: '#000000'\n\n"
     "      - scaling: @SCALING@\n        layer_var: ''\n        title: '@DOC_TITLE@'\n"
     "        sheet: Photos 3D (sans antenne)\n        sheet_reference_color: '#000000'\n        layers:\n"
     "          - layer: 'Photos3D'\n            color: '#000000'\n"),
])

ecrire("kibot_resources/templates/fabrication_notes.txt", """FABRICATION NOTES (UNLESS OTHERWISE SPECIFIED)

1)\tFABRICATE PER IPC-6012 CLASS 2.

2)\tOUTLINE AND INTERNAL ISOLATION SLOT DEFINED IN
\tTHE "Edge_Cuts" GERBER FILE. THE 31 x 2 mm SLOT
\tUNDER THE OPTOCOUPLERS IS A MAINS CREEPAGE BARRIER:
\tROUTE IT, DO NOT FILL OR PLATE IT.

3)\tSEE SEPARATE DRILL FILES WITH ".DRL" SUFFIX
\tFOR HOLE LOCATIONS.

4)\tSURFACE FINISH: LEAD-FREE HASL.

5)\tSOLDERMASK ON BOTH SIDES OF THE BOARD SHALL
\tBE LPI, COLOR ${solder_mask_color_text_cap}.

6)\tSILKSCREEN LEGEND TO BE APPLIED PER LAYER
\tSTACKUP USING ${silk_screen_color_text_cap} NON-CONDUCTIVE EPOXY INK.

7)\tALL VIAS ARE TENTED ON BOTH SIDES UNLESS
\tSOLDERMASK IS OPENED IN THE GERBER FILES.

8)\tVENDOR SHOULD FOLLOW RoHS COMPLIANT PROCESS
\tAND Pb FREE FOR MANUFACTURING.

9)\tPCB MATERIAL REQUIREMENTS:

\tA.\tFR-4, FLAMMABILITY RATING UL94V-0.
\tB.\tTg 130 C MINIMUM.
\tC.\tCOPPER 1 oz (35 um) ON BOTH SIDES.

10)\tDESIGN GEOMETRY MINIMUM FEATURE SIZES:

\tBOARD SIZE\t\t\t\t${bb_w_mm} x ${bb_h_mm} mm
\tBOARD THICKNESS\t\t${thickness_mm} mm
\tTRACE WIDTH\t\t\t${track_mm} mm
\tTRACE TO TRACE\t\t${clearance_mm} mm
\tMIN. HOLE (PTH)\t\t\t${drill_pth_real_mm} mm
\tMIN. HOLE (NPTH)\t\t${drill_npth_real_mm} mm
\tANNULAR RING\t\t\t${oar_mm} mm
\tCOPPER TO HOLE\t\t${c2h_mm} mm
\tCOPPER TO EDGE\t\t${c2e_mm} mm
\tHOLE TO HOLE\t\t\t${h2h_mm} mm

11)\t230 V MAINS AREA BELOW THE DASHED BARRIER LINE:
\t8 mm CREEPAGE TO THE SELV AREA. NO COPPER
\tCHANGES ALLOWED WITHOUT DESIGNER APPROVAL.
""")

ecrire("kibot_resources/templates/assembly_notes.txt", """ASSEMBLY NOTES (UNLESS OTHERWISE SPECIFIED)

1)\tTOP-SIDE SMD PARTS ARE ASSEMBLED BY JLCPCB USING
\tTHE BOM AND CPL OF THE production-V002 FOLDER.

2)\tU1, F1, F2 AND ALL THROUGH-HOLE PARTS ARE
\tHAND-SOLDERED.

3)\tDO NOT POPULATE PARTS ARE MARKED WITH A RED CROSS
\tAND ARE NOT PRESENT IN THE BOM.

4)\tIF CONFLICTING INFORMATION IS FOUND BETWEEN THE
\tASSEMBLY FILE AND BOM, BOM SHOULD BE USED AS THE
\tMAIN SOURCE.

5)\tCONFORMAL COATING IS NOT REQUIRED.

6)\tDOT IDENTIFIES PIN #1 LOCATION AND DEVICE
\tORIENTATION WHEN VIEWED FROM THE TOP.

7)\tDISPLAY STANDOFFS H3 TO H6: PLASTIC (NYLON) ONLY,
\tPLAIN DRILLED HOLES, NO PAD.

8)\tMAINS VOLTAGE BOARD: QUALIFIED REVIEW REQUIRED
\tBEFORE FIRST POWER-UP. PROGRAM THROUGH USB WITH
\tMAINS DISCONNECTED.
""")

ecrire("kibot_resources/templates/readme.txt", """<p align="center" width="100%">
  <img alt="Logo" width="40%" src="Logos/oleopilot_logo.png">
</p>

<h1 align="center">${BOARD_NAME}</h1>

<p align="center"><b>${PROJECT_NAME}</b> : carte de commande connectée pour radiateur à bain d'huile
(fil pilote, Wi-Fi, écran). Révision ${REVISION}, variante ${VARIANT}.</p>

***

<p align="center">
  <img alt="Vue 3D, dessus" src="${png_3d_viewer_angled_top_outpath}" width="45%">
&nbsp; &nbsp; &nbsp; &nbsp;
  <img alt="Vue 3D, dessous" src="${png_3d_viewer_angled_bottom_outpath}" width="45%">
</p>

***

## CARACTÉRISTIQUES

| Paramètre | Valeur |
| --- | --- |
| Dimensions | ${bb_w_mm} × ${bb_h_mm} mm |
| Épaisseur | ${thickness_mm} mm, 2 couches, cuivre 35 µm |
| Vernis / sérigraphie | ${solder_mask_color_text} / ${silk_screen_color_text} |
| Piste / isolement minimal | ${track_mm} / ${clearance_mm} mm |
| Perçage minimal (métallisé) | ${drill_pth_real_mm} mm |
| Société | ${COMPANY} |
| Conception | ${DESIGNER} |

***

## DOSSIERS GÉNÉRÉS

    .
    ├─ STEP               # Modèle STEP de la carte
    ├─ HTML               # Page web de navigation (index.html)
    ├─ Images             # Rendus 3D
    ├─ KiRI               # Comparaison visuelle entre versions (git)
    ├─ Manufacturing
    │  ├─ Assembly        # Document d'assemblage, BOM (CSV, HTML, interactive), CPL, notes
    │  └─ Fabrication     # Document de fabrication, Gerber, perçages, ODB++, ZIP, notes
    ├─ Reports            # Rapports ERC / DRC
    ├─ Schematic          # Schéma en PDF
    └─ Testing
       └─ Testpoints      # Liste des points de test

Pour commander chez JLCPCB, utiliser le dossier production-V002 (BOM et CPL vérifiés pièce par pièce).
""")

ecrire("CHANGELOG.md", """# Changelog

## [Unreleased]

### Changed

-   Documentation générée avec KiBot (modèle KDT_Hierarchical_KiBot).

## [V002] - 2026-12-18

### Changed

-   Routage repris et corrigé ; dossier de production JLCPCB vérifié (orientation des 40 pièces).
""")
print("configuration adaptee :", W)
