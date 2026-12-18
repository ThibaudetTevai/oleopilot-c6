# -*- coding: utf-8 -*-
"""Prepare la COPIE KiBot de la V002 pour le modele KDT_Hierarchical_KiBot. Python de KiCad.
preparer_copie_kibot.py <copie.kicad_pcb> <modele_kdt.kicad_pcb> <carte_A3.kicad_pcb>
- page A3 (reglage repris d'une demo KiCad en A3 : PAGE_INFO n'est pas expose en Python) ;
- calques de documentation User.1 a User.12 aux noms attendus par le modele ;
- origine auxiliaire au coin bas gauche de la carte (100 ; 180) : coordonnees des points de test ;
- cartouche ; groupes kibot_* du modele (tableaux, empilage) deplaces autour de la carte, cadres d'images agrandis ;
- cotes 60 x 130 mm. La carte elle-meme ne bouge pas : memes coordonnees que production-V002."""
import sys

import pcbnew

FM = pcbnew.FromMM


def V(x, y):
    return pcbnew.VECTOR2I(FM(x), FM(y))


b = pcbnew.LoadBoard(sys.argv[1])
t = pcbnew.LoadBoard(sys.argv[2])
a3 = pcbnew.LoadBoard(sys.argv[3])

b.SetPageSettings(a3.GetPageSettings())

CALQUES = {"DrillMap": pcbnew.User_1, "F.AssemblyText": pcbnew.User_4, "B.AssemblyText": pcbnew.User_5,
           "F.Dimensions": pcbnew.User_6, "B.Dimensions": pcbnew.User_7, "F.TestPointList": pcbnew.User_8,
           "B.TestPointList": pcbnew.User_9, "TitlePage": pcbnew.User_10, "F.DNP": pcbnew.User_11, "B.DNP": pcbnew.User_12,
           "Photos3D": pcbnew.User_13}
actives = b.GetEnabledLayers()
for l in CALQUES.values():
    actives.AddLayer(l)
b.SetEnabledLayers(actives)
for nom, l in CALQUES.items():
    b.SetLayerName(l, nom)

b.GetDesignSettings().SetAuxOrigin(V(100, 180))
tb = b.GetTitleBlock()
tb.SetTitle("OléoPilot C6")
tb.SetDate("2026-12-18")
tb.SetRevision("V002")
tb.SetCompany("E-media")
b.SetTitleBlock(tb)


def dupliquer(item, dx, dy, groupe=None):
    n = item.Duplicate()
    n.SetLayer(CALQUES[t.GetLayerName(item.GetLayer())])
    n.Move(V(dx, dy))
    b.Add(n)
    if groupe is not None:
        groupe.AddItem(n)
    return n


def groupe_neuf(nom):
    g = pcbnew.PCB_GROUP(b)
    g.SetName(nom)
    b.Add(g)
    return g


def copier_groupe(nom, dx, dy):
    g0 = next(g for g in t.Groups() if g.GetName() == nom)
    g = groupe_neuf(nom)
    for it in list(g0.GetItems()):
        dupliquer(it, dx, dy, g)


def cadre_image(nom, calque, x1, y1, x2, y2):
    s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_RECT)
    s.SetStart(V(x1, y1))
    s.SetEnd(V(x2, y2))
    s.SetWidth(FM(0.15))
    s.SetLayer(CALQUES[calque])
    b.Add(s)
    groupe_neuf(nom).AddItem(s)


def cote(calque, x1, y1, x2, y2, hauteur):
    d = pcbnew.PCB_DIM_ALIGNED(b, pcbnew.PCB_DIM_ALIGNED_T)
    d.SetLayer(CALQUES[calque])
    d.SetStart(V(x1, y1))
    d.SetEnd(V(x2, y2))
    d.SetHeight(FM(hauteur))
    d.SetUnitsMode(pcbnew.DIM_UNITS_MODE_MM)
    d.SetPrecision(pcbnew.DIM_PRECISION_X_X)
    d.SetTextSize(pcbnew.VECTOR2I(FM(1.5), FM(1.5)))
    d.SetTextThickness(FM(0.2))
    d.SetLineThickness(FM(0.15))
    b.Add(d)
    d.Update()


# Tableaux et empilage du modele (positions d'origine prevues pour une carte ronde au centre d'une page A4).
# Le titre de page (${LAYER}) est centre en (209 ; 66) sur l'A3 : a droite de la carte, tout commence a y = 82.
copier_groupe("kibot_table_csv_drill_table", 157.2, 35.2)                # page des percages, a droite de la carte
copier_groupe("kibot_table_csv_comp_count", -11.3, -15.3)                # assemblage dessus, a gauche
copier_groupe("kibot_fancy_stackup", 159.07, 48.08)                      # fabrication dessus, a droite
copier_groupe("kibot_table_csv_testpoints_top[:32]", -12.71, 41.2)       # points de test dessus, a droite
copier_groupe("kibot_table_csv_testpoints_bottom", -7.8, 4.2)            # dessous (page en miroir : finit a droite)

# Cadres des images 3D. KiBot pose les images sans miroir : sur la page du dessous (carte en miroir en
# x 260 a 320), l'image va a gauche de la carte.
cadre_image("kibot_image_png_3d_viewer_angled_top", "TitlePage", 30, 45, 195, 215)
cadre_image("kibot_image_png_3d_viewer_angled_bottom", "TitlePage", 225, 45, 390, 215)
cadre_image("kibot_image_png_3d_viewer_top", "F.AssemblyText", 185, 82, 300, 236)
cadre_image("kibot_image_png_3d_viewer_bottom", "B.AssemblyText", 120, 82, 235, 236)

# Elements libres du modele
modele_titre = None
modele_note = None
for d in list(t.GetDrawings()):
    if d.GetParentGroup() is not None:
        continue
    calque = t.GetLayerName(d.GetLayer())
    if calque not in CALQUES:
        continue
    texte = d.GetText() if d.GetClass() in ("PCB_TEXT", "PCB_TEXTBOX") else None
    bb = d.GetBoundingBox()
    gx, gy, cx, cy = bb.GetLeft() / 1e6, bb.GetTop() / 1e6, bb.Centre().x / 1e6, bb.Centre().y / 1e6
    if texte == "Top View":
        modele_titre = d
    if texte and texte.startswith("All dimensions"):
        modele_note = d
    if texte == "Drill Table":
        dupliquer(d, 157.2, 35.2)
    elif texte == "Components":
        dupliquer(d, -11.3, -15.3)
    elif texte == "Layer Stack Legend":
        dupliquer(d, 159.07, 48.08)
    elif texte == "${FABRICATION_NOTES}":
        dupliquer(d, 15 - gx, 45 - gy)
    elif texte == "${ASSEMBLY_NOTES}":
        dupliquer(d, 310 - gx, 82 - gy)
    elif texte and texte.startswith("All dimensions"):
        dupliquer(d, 130 - cx, 195 - cy)
    elif texte == "Top View":
        dupliquer(d, 112.5 - cx, 40 - cy)
    elif texte == "Bottom View":
        dupliquer(d, 307.5 - cx, 40 - cy)
    elif calque in ("F.TestPointList", "B.TestPointList") and d.GetClass() in ("PCB_SHAPE", "PCB_TEXT") \
            and 112 <= gx and bb.GetRight() / 1e6 <= 122.5 and 116 <= gy and bb.GetBottom() / 1e6 <= 126.5:
        dupliquer(d, -13.5, 55)  # fleches X / Y de l'origine des points de test

# Cotes de la carte (pages fabrication et points de test, face dessus)
for calque in ("F.Dimensions", "F.TestPointList"):
    cote(calque, 100, 50, 160, 50, -7)
    cote(calque, 160, 50, 160, 180, -7)

# Photos d'assemblage : l'antenne FPC de U1 (modele 3D seul, aucune piece sur la carte) est masquee dans tous
# les rendus. Modifier un modele obtenu par Models() n'a aucun effet : on reconstruit la liste.
u1 = b.FindFootprintByReference("U1")
nouveaux = []
for m in u1.Models():
    n = pcbnew.FP_3DMODEL()
    n.m_Filename, n.m_Offset, n.m_Rotation, n.m_Scale = m.m_Filename, m.m_Offset, m.m_Rotation, m.m_Scale
    n.m_Opacity = m.m_Opacity
    n.m_Show = m.m_Show and "Antenne" not in m.m_Filename
    nouveaux.append(n)
u1.Models().clear()
for n in nouveaux:
    u1.Models().push_back(n)
print("U1 :", [(m.m_Filename.split("/")[-1], m.m_Show) for m in u1.Models()])

# Page "Photos 3D" : 4 cadres portrait (carte de 60 x 130 mm), legendes au-dessus, note en bas a gauche
PHOTOS = [("png_3d_photo_dessus_ecran", "Dessus, avec écran", 18, 108),
          ("png_3d_photo_dessus_sans_ecran", "Dessus, sans écran", 115, 205),
          ("png_3d_photo_34_ecran", "Vue 3/4, avec écran", 212, 302),
          ("png_3d_photo_34_sans_ecran", "Vue 3/4, sans écran", 309, 399)]
for nom, legende, x1, x2 in PHOTOS:
    cadre_image("kibot_image_" + nom, "Photos3D", x1, 48, x2, 232)
    if modele_titre is not None:
        bb = modele_titre.GetBoundingBox()
        n = dupliquer(modele_titre, (x1 + x2) / 2 - bb.Centre().x / 1e6, 40 - bb.Centre().y / 1e6)
        n.SetLayer(CALQUES["Photos3D"])
        n.SetText(legende)
if modele_note is not None:
    n = dupliquer(modele_note, 0, 0)
    n.SetLayer(CALQUES["Photos3D"])
    n.SetText("Rendus 3D sans l'antenne FPC (sur le connecteur IPEX de U1).\nSans écran : module LCD 1,47\" "
              "et barrette J6 retirés ; entretoises H3 à H6 visibles.")
    n.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT)
    n.SetVertJustify(pcbnew.GR_TEXT_V_ALIGN_TOP)
    if n.GetClass() == "PCB_TEXT":
        n.SetTextPos(V(20, 237))
    else:
        n.SetStart(V(20, 237))
        n.SetEnd(V(215, 247))
# Liste des pieces a montrer sans ecran (KiBot render_3d, option show_components)
refs = sorted(fp.GetReference() for fp in b.GetFootprints() if fp.GetReference() != "J6")
with open(sys.argv[1].replace(".kicad_pcb", "-sans-ecran.txt"), "w", encoding="utf-8") as f:
    f.write(", ".join(refs))

b.Save(sys.argv[1])
print("copie preparee :", sys.argv[1])
print("groupes :", sorted(g.GetName() for g in b.Groups()))
