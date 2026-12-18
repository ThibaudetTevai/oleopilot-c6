# -*- coding: utf-8 -*-
"""Controle d'une carte KiCad 10 contre les regles R1 a R28 de .claude/agents/pcb-designer.md.

LECTURE SEULE : le script charge la carte et n'enregistre rien.
  "C:\\Program Files\\KiCad\\10.0\\bin\\python.exe" -X utf8 controle_pcb.py carte.kicad_pcb [-v] [--json sortie.json]
Les regles R16 et R28 demandent aussi un examen a la main : le script donne les mesures.
"""
import collections
import heapq
import itertools
import json
import math
import sys

import pcbnew

sys.stdout.reconfigure(encoding="utf-8")

# ---------------------------------------------------------------- donnees propres a la carte
SECTEUR = "/AC_"                       # prefixe des reseaux 230 V
SENSIBLES = {"/SONDE", "/CTN", "/MODE", "/TEMP", "Net-(D4-A2)", "/EN"}
BRUYANTS = {"/RELAIS", "Net-(D2-A)", "Net-(Q2-G)"}
RAPIDES = {"/USB_DN", "/USB_DP", "/USB_DN_C", "/USB_DP_C", "/LCD_SCL", "/LCD_SDA", "/UART_TX", "/UART_RX"}
ALIMS = {"+3V3", "+5V", "/USB_VBUS", "Net-(D1-A)"}
USB = {"D-": [("/USB_DN_C", "J1.A7", "R22.1"), ("/USB_DN", "R22.2", "U1.13")],
       "D+": [("/USB_DP_C", "J1.A6", "R23.1"), ("/USB_DP", "R23.2", "U1.14")]}
DECOUPLAGE = [("U1.2", "+3V3", ["C14.1", "C11.1"]), ("U2.3", "+5V", ["C2.1", "C1.1"]), ("U2.2", "+3V3", ["C12.1"])]
PUISSANCE = [("/AC_L", "CN2.1", "F1.1", 9.6), ("/AC_LF", "F1.2", "RL1.13", 9.6), ("/AC_CHAUF", "RL1.14", "CN3.1", 9.6),
             ("/AC_N", "CN5.1", "CN4.1", 9.6), ("+5V", "D1.1", "U2.3", 0.6), ("+3V3", "U2.2", "U1.2", 0.4)]
DOUBLES = {"/AC_LF", "/AC_CHAUF"}        # reseaux 230 V volontairement doubles F + B
ALIM_CHEMINS = [("+3V3", "U2.2", "U1.2", 0.373, 3.3), ("+5V", "D1.1", "U2.3", 0.5, 5.0), ("+5V", "C1.1", "RL1.A1", 0.08, 5.0)]
CONNECTEURS = ["J1", "J3", "J4"]       # connecteurs accessibles de l'exterieur
A_PROTEGER = {"/USB_DN_C", "/USB_DP_C", "/CTN", "Net-(D4-A2)"}   # lignes a munir d'une protection ESD
BOBINE = "RL1"
TROUS_M2 = {"H3": 2.5, "H4": 2.5, "H5": 2.5, "H6": 2.5}   # rayon d'appui de l'entretoise (mm)
EPAISSEUR_OZ = 1.0

mm, FM = pcbnew.ToMM, pcbnew.FromMM
F, B = pcbnew.F_Cu, pcbnew.B_Cu
NOM = {F: "F", B: "B"}
fichier = sys.argv[1]
detail = "-v" in sys.argv
carte = pcbnew.LoadBoard(fichier)
ecarts = collections.OrderedDict()     # regle -> liste de textes
mesures = collections.OrderedDict()    # regle -> liste de textes
TITRES = {
    "R1": "sortie centree", "R2": "une piste par bord", "R3": "sortie droite", "R4": "angles", "R5": "via / pastille CMS",
    "R6": "micro-segments", "R7": "symetrie CMS", "R8": "serigraphie", "R9": "ecart 3W / 5W", "R10": "vias entre elles",
    "R11": "bord de carte", "R12": "T sur signal rapide", "R13": "boucles", "R14": "via GND de retour", "R15": "decouplage",
    "R16": "ESD au connecteur", "R17": "plan GND sous les pistes", "R18": "couture GND", "R19": "paire USB",
    "R20": "largeur constante", "R21": "cuivre mort", "R22": "courant", "R23": "isolement 230 V", "R24": "trous de fixation",
    "R25": "fabrication", "R26": "couches superposees", "R27": "sensibles / relais", "R28": "chute d'alimentation"}
for r in TITRES:
    ecarts[r], mesures[r] = [], []

pastilles = [(f.GetReference() + "." + p.GetNumber(), p) for f in carte.GetFootprints() for p in f.Pads()]
pistes = [t for t in carte.GetTracks() if t.Type() != pcbnew.PCB_VIA_T]
vias = [t for t in carte.GetTracks() if t.Type() == pcbnew.PCB_VIA_T]
secteur = lambda n: n.startswith(SECTEUR)


def xy(p):
    return "%.2f,%.2f" % (mm(p.x), mm(p.y))


def angle(a, c):
    return math.degrees(math.atan2(c.y - a.y, c.x - a.x)) % 360


def ecart_angle(a, c):
    d = abs(a - c) % 360
    return min(d, 360 - d)


def dist(a, c):
    return mm(math.hypot(a.x - c.x, a.y - c.y))


def jeu(a, c, maxi):
    """distance bord a bord (mm), None si > maxi"""
    if not a.Collide(c, FM(maxi)):
        return None
    lo, hi = 0.0, maxi
    for _ in range(13):
        m = (lo + hi) / 2
        if a.Collide(c, FM(m)):
            hi = m
        else:
            lo = m
    return hi


# ---------------------------------------------------------------- R1 R2 R3 : sorties de pastille
for nom, p in pastilles:
    if p.GetAttribute() == pcbnew.PAD_ATTRIB_NPTH:
        continue
    centre, sorties = p.GetPosition(), collections.defaultdict(list)
    for t in pistes:
        c = t.GetLayer()
        if t.GetNetCode() != p.GetNetCode() or not p.IsOnLayer(c):
            continue
        forme = p.GetEffectiveShape(c)
        for s, e in ((t.GetStart(), t.GetEnd()), (t.GetEnd(), t.GetStart())):
            if not forme.Collide(s, 0) or forme.Collide(e, 0):
                continue
            a, d = angle(s, e), dist(s, centre)
            if d > 0.05:
                ecarts["R1"].append(f"{nom} {t.GetNetname()} {NOM[c]} : {d:.2f} mm du centre")
            if min(a % 90, 90 - a % 90) > 1:
                ecarts["R3"].append(f"{nom} {t.GetNetname()} {NOM[c]} : diagonale {a:.0f} deg")
            else:
                bb = p.GetBoundingBox()
                demi = mm(bb.GetWidth() if round(a / 90) % 2 == 0 else bb.GetHeight()) / 2
                if mm(t.GetLength()) < demi + 0.2 - 0.011:
                    ecarts["R3"].append(f"{nom} {t.GetNetname()} {NOM[c]} : trop courte, {mm(t.GetLength()):.2f} < {demi + .2:.2f} mm")
            sorties[c].append(a)
    for c, l in sorties.items():
        for i in range(len(l)):
            for j in range(i):
                if ecart_angle(l[i], l[j]) < 75:
                    ecarts["R2"].append(f"{nom} {NOM[c]} : {ecart_angle(l[i], l[j]):.0f} deg entre deux pistes")

# ---------------------------------------------------------------- R4 R6 : angles, micro-segments
centres = {(p.GetPosition().x, p.GetPosition().y) for _, p in pastilles}
bouts = collections.defaultdict(list)
for t in pistes:
    s, e = t.GetStart(), t.GetEnd()
    a = angle(s, e) % 45
    if min(a, 45 - a) > 0.6:
        ecarts["R4"].append(f"{t.GetNetname()} {NOM[t.GetLayer()]} {xy(s)} : {angle(s, e):.1f} deg, hors 0/45/90")
    if mm(t.GetLength()) < 0.4:
        ecarts["R6"].append(f"{t.GetNetname()} {NOM[t.GetLayer()]} {xy(s)} : {mm(t.GetLength()):.2f} mm")
    bouts[(t.GetLayer(), s.x, s.y)].append((t, angle(s, e)))
    bouts[(t.GetLayer(), e.x, e.y)].append((t, angle(e, s)))
droits = []
for (c, x, y), l in bouts.items():
    for i in range(len(l)):
        for j in range(i):
            d, t = ecart_angle(l[i][1], l[j][1]), l[i][0]
            if d < 89:
                ecarts["R4"].append(f"{t.GetNetname()} {NOM[c]} {mm(x):.2f},{mm(y):.2f} : angle aigu {d:.0f} deg")
            elif d < 91 and len(l) == 2 and (x, y) not in centres:
                droits.append(f"{t.GetNetname()} {NOM[c]} {mm(x):.2f},{mm(y):.2f}")
if droits:
    mesures["R4"].append(f"{len(droits)} angle(s) droit(s) a signaler : " + " ; ".join(droits))

# ---------------------------------------------------------------- R5 R10 : vias
for v in vias:
    for nom, p in pastilles:
        if p.GetAttribute() != pcbnew.PAD_ATTRIB_SMD or not p.GetNumber():
            continue
        c = F if p.IsOnLayer(F) else B
        g = jeu(p.GetEffectiveShape(c), v.GetEffectiveShape(c), 0.495)
        if g is not None:
            ep = " (pastille thermique, admis)" if p.GetBoundingBox().GetWidth() > FM(1.2) and p.GetNetname() == "GND" and nom.startswith("U1.") else ""
            (mesures if ep else ecarts)["R5"].append(f"{v.GetNetname()} {xy(v.GetPosition())} a {g:.2f} mm de {nom}{ep}")
for i in range(len(vias)):
    for j in range(i):
        g = dist(vias[i].GetPosition(), vias[j].GetPosition()) - mm(vias[i].GetWidth(F) + vias[j].GetWidth(F)) / 2
        if g < 0.375:
            ecarts["R10"].append(f"{vias[i].GetNetname()} / {vias[j].GetNetname()} {xy(vias[i].GetPosition())} : {g:.2f} mm")

# ---------------------------------------------------------------- R7 : symetrie CMS 2 broches
for f in carte.GetFootprints():
    ps = list(f.Pads())
    if len(ps) == 2 and all(p.GetAttribute() == pcbnew.PAD_ATTRIB_SMD for p in ps):
        w = [max([mm(t.GetWidth()) for t in pistes if t.GetNetCode() == p.GetNetCode() and (p.HitTest(t.GetStart()) or p.HitTest(t.GetEnd()))] or [0]) for p in ps]
        if min(w) > 0 and max(w) / min(w) >= 2:
            ecarts["R7"].append(f"{f.GetReference()} : largeurs {w}")

# ---------------------------------------------------------------- R8 : serigraphie
SERI = (pcbnew.F_SilkS, pcbnew.B_SilkS)
textes = []
for f in carte.GetFootprints():
    for x in [f.Reference(), f.Value()] + [g for g in f.GraphicalItems() if g.Type() == pcbnew.PCB_TEXT_T]:
        if x.IsVisible() and x.GetLayer() in SERI:
            textes.append((f.GetReference(), x, True))
for d in carte.GetDrawings():
    if d.Type() == pcbnew.PCB_TEXT_T and d.GetLayer() in SERI:
        textes.append(("'" + d.GetText() + "'", d, False))
for nom, x, repere in textes:
    forme = x.GetEffectiveTextShape() if hasattr(x, "GetEffectiveTextShape") else x.GetEffectiveShape()
    c = F if x.GetLayer() == pcbnew.F_SilkS else B
    if repere:
        s = (round(mm(x.GetTextSize().x), 2), round(mm(x.GetTextThickness()), 2), round(x.GetDrawRotation().AsDegrees()) % 180)
        if s != (0.85, 0.15, 0):
            ecarts["R8"].append(f"{nom} : format {s}")
    for v in vias:
        if forme.Collide(v.GetEffectiveShape(F), 0):
            ecarts["R8"].append(f"{nom} sur via {xy(v.GetPosition())}")
    for m, p in pastilles:
        if p.GetAttribute() == pcbnew.PAD_ATTRIB_NPTH:
            touche = forme.Collide(pcbnew.SHAPE_CIRCLE(p.GetPosition(), p.GetDrillSize().x // 2), 0)
        else:
            touche = p.IsOnLayer(c) and forme.Collide(p.GetEffectiveShape(c), 0)
        if touche:
            ecarts["R8"].append(f"{nom} sur {m}")

# ---------------------------------------------------------------- pistes paralleles : R9 (meme couche), R26 (faces opposees)
segs = []
for t in pistes:
    s, e = t.GetStart(), t.GetEnd()
    L = math.hypot(e.x - s.x, e.y - s.y)
    if mm(L) >= 1:
        segs.append((t, s, (e.x - s.x) / L, (e.y - s.y) / L, L))


def recouvre(i, j):
    """(entraxe mm, longueur en regard mm) si paralleles, sinon None"""
    a, b2 = segs[i], segs[j]
    if abs(a[2] * b2[3] - a[3] * b2[2]) > 0.05:
        return None
    q = lambda p: ((p.x - a[1].x) * a[2] + (p.y - a[1].y) * a[3], (p.x - a[1].x) * a[3] - (p.y - a[1].y) * a[2])
    u1, v1 = q(b2[0].GetStart())
    u2, _ = q(b2[0].GetEnd())
    L = min(a[4], max(u1, u2)) - max(0, min(u1, u2))
    return (mm(abs(v1)), mm(L)) if L > 0 else None


couples, superposes = {}, collections.Counter()
for i in range(len(segs)):
    for j in range(i):
        a, c = segs[i][0], segs[j][0]
        na, nc = a.GetNetname(), c.GetNetname()
        if na == nc or "GND" in (na, nc) or secteur(na) or secteur(nc):
            continue
        r = recouvre(i, j)
        if not r:
            continue
        k = tuple(sorted((na, nc)))
        if a.GetLayer() == c.GetLayer():
            if {k[0][:8], k[1][:8]} == {"/USB_DN", "/USB_DP"} or {k[0][:7], k[1][:7]} == {"/USB_DN", "/USB_DP"}:
                continue
            w = mm(max(a.GetWidth(), c.GetWidth()))
            fort = (na in SENSIBLES) != (nc in SENSIBLES) or na[:6] == "/USB_D" or nc[:6] == "/USB_D"
            seuil = (5 if fort else 3) * mm(max(min(a.GetWidth(), c.GetWidth()), FM(0.2)))
            seuil = max(seuil, w / 2 + mm(min(a.GetWidth(), c.GetWidth())) * 1.5)
            if r[0] < seuil - 0.005:
                o = couples.setdefault(k, [0.0, 9.0, seuil, NOM[a.GetLayer()]])
                o[0] += r[1]
                o[1] = min(o[1], r[0])
        elif r[0] < mm(a.GetWidth() + c.GetWidth()) / 2:
            superposes[k] += r[1]
for k, o in sorted(couples.items(), key=lambda x: -x[1][0]):
    if o[0] >= 5:
        ecarts["R9"].append(f"{k[0]} // {k[1]} {o[3]} : {o[0]:.0f} mm a {o[1]:.2f} mm d'entraxe (voulu {o[2]:.2f})")
for k, L in superposes.most_common():
    if L > 5:
        ecarts["R26"].append(f"{k[0]} sur {k[1]} : {L:.0f} mm superposes")

# ---------------------------------------------------------------- R11 : bord de carte
contour = [d.GetEffectiveShape() for d in carte.GetDrawings() if d.GetLayer() == pcbnew.Edge_Cuts]
pire = {}
for t in carte.GetTracks():
    n = t.GetNetname()
    for c in contour:
        g = jeu(t.GetEffectiveShape(F if t.Type() == pcbnew.PCB_VIA_T else t.GetLayer()), c, 2.4)
        if g is not None and g < pire.get(n, (9,))[0]:
            pire[n] = (g, xy(t.GetPosition()))
for n, (g, ou) in sorted(pire.items(), key=lambda x: x[1][0]):
    if g < (2.29 if n[:6] == "/USB_D" else 0.5):
        ecarts["R11"].append(f"{n} a {g:.2f} mm du bord ({ou})")
if pire:
    n, (g, ou) = min(pire.items(), key=lambda x: x[1][0])
    mesures["R11"].append(f"piste la plus proche du bord : {n}, {g:.2f} mm")


# ---------------------------------------------------------------- graphe d'un reseau
def graphe(net):
    """noeuds : pastilles 'P:U1.2', points (x, y, couche) ; aretes (noeud, longueur, largeur)"""
    G = collections.defaultdict(list)
    ts = [t for t in pistes if t.GetNetname() == net]
    vs = [v for v in vias if v.GetNetname() == net]
    ps = [(n, p) for n, p in pastilles if p.GetNetname() == net]
    cle = lambda p, c: (p.x // 2000, p.y // 2000, c)

    def largeur(t):
        """largeur utile : la piste parallele sur l'autre face s'ajoute (doublage F+B)"""
        m = pcbnew.VECTOR2I((t.GetStart().x + t.GetEnd().x) // 2, (t.GetStart().y + t.GetEnd().y) // 2)
        a = angle(t.GetStart(), t.GetEnd()) % 180
        return mm(t.GetWidth() + max([o.GetWidth() for o in ts if o.GetLayer() != t.GetLayer() and o.HitTest(m)
                                      and min(abs(a - angle(o.GetStart(), o.GetEnd()) % 180), 180 - abs(a - angle(o.GetStart(), o.GetEnd()) % 180)) < 2] or [0]))
    points = {}
    for t in ts:
        for p in (t.GetStart(), t.GetEnd()):
            points[cle(p, t.GetLayer())] = p
    for v in vs:
        for c in (F, B):
            points[cle(v.GetPosition(), c)] = v.GetPosition()
    aretes = 0
    for t in ts:                        # coupe la piste aux points qui tombent dessus
        c, s, e = t.GetLayer(), t.GetStart(), t.GetEnd()
        sur = sorted((dist(s, p), k) for k, p in points.items() if k[2] == c and (k in (cle(s, c), cle(e, c)) or t.HitTest(p, -t.GetWidth() // 2 + 20000)))
        lt = largeur(t)
        for (d1, k1), (d2, k2) in zip(sur, sur[1:]):
            if k1 != k2:
                G[k1].append((k2, d2 - d1, lt))
                G[k2].append((k1, d2 - d1, lt))
                aretes += 1
    for v in vs:
        a, b2 = cle(v.GetPosition(), F), cle(v.GetPosition(), B)
        G[a].append((b2, 0.0, 99))
        G[b2].append((a, 0.0, 99))
        aretes += 1
    for n, p in ps:
        for k, q in points.items():
            if p.IsOnLayer(k[2]) and p.GetEffectiveShape(k[2]).Collide(q, 0):
                G["P:" + n].append((k, 0.0, 99))
                G[k].append(("P:" + n, 0.0, 99))
    return G, aretes


graphes = {n: graphe(n)[0] for n in {t.GetNetname() for t in pistes}}


ordre = itertools.count()             # departage les egalites du tas


def chemin(net, a, b2):
    """plus court chemin : (longueur, milliohms, vias)"""
    G, file, vus = graphes.get(net, {}), [(0.0, 0, 0.0, 0, "P:" + a)], set()
    while file:
        L, _, R, nv, n = heapq.heappop(file)
        if n in vus:
            continue
        vus.add(n)
        if n == "P:" + b2:
            return L, R, nv
        for m, d, w in G[n]:
            if m not in vus:
                via = int(not isinstance(n, str) and not isinstance(m, str) and n[2] != m[2])
                heapq.heappush(file, (L + d, next(ordre), R + (0.5 * d / w / EPAISSEUR_OZ if w < 99 else 0.5 * via), nv + via, m))
    return None


def goulot(net, a, b2):
    """chemin le plus large : largeur du point le plus etroit"""
    G, file, vus = graphes.get(net, {}), [(-99.0, 0, "P:" + a)], set()
    while file:
        w0, _, n = heapq.heappop(file)
        if n in vus:
            continue
        vus.add(n)
        if n == "P:" + b2:
            return -w0
        for m, _, w in G[n]:
            if m not in vus:
                heapq.heappush(file, (max(w0, -w), next(ordre), m))
    return None


# ---------------------------------------------------------------- R12 R13 : T et boucles
for net, G in graphes.items():
    if net == "GND":
        continue
    if net in RAPIDES:
        for n, l in G.items():
            if isinstance(n, str):
                continue
            voisins = {m for m, d, w in l if not isinstance(m, str) and m[2] == n[2] and d >= 0.2}   # < 0,2 mm : reste de piste, vu par R6
            if len(voisins) > 2 and not any(isinstance(m, str) for m, _, _ in l):
                ecarts["R12"].append(f"{net} {NOM[n[2]]} {n[0] * 2e3 / 1e6:.2f},{n[1] * 2e3 / 1e6:.2f} : T")
    # boucles : on retire les pastilles (les doubles liaisons dans une pastille ne comptent pas)
    parent = {}

    def racine(x):
        while parent.setdefault(x, x) != x:
            x = parent[x]
        return x
    boucles, vues = 0, set()
    for n, l in G.items():
        for m, d, w in l:
            k = tuple(sorted((str(n), str(m))))
            if k in vues:
                continue
            vues.add(k)
            a, c = racine(n), racine(m)
            if a == c:
                # pastille deja reliee aux deux bouts d'une meme piste interieure : pas une boucle
                if isinstance(n, str) or isinstance(m, str):
                    continue
                boucles += 1
            parent[a] = c
    if boucles:
        (mesures if secteur(net) or net in ALIMS else ecarts)["R13"].append(f"{net} : {boucles} boucle(s)" + (" (pistes ou vias doublees F+B)" if secteur(net) or net in ALIMS else ""))

# ---------------------------------------------------------------- plans GND
plans = {}
for c in (F, B):
    poly = pcbnew.SHAPE_POLY_SET()
    for z in carte.Zones():
        if z.GetNetname() == "GND" and z.IsOnLayer(c) and not z.GetIsRuleArea():
            poly.Append(z.GetFilledPolysList(c))
    plans[c] = poly
retours = [(v.GetPosition(), v) for v in vias if v.GetNetname() == "GND"]
tht_gnd = [(p.GetPosition(), p) for _, p in pastilles if p.GetNetname() == "GND" and p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH]
liaisons = [p for p, _ in retours + tht_gnd]

# R14
for v in vias:
    if v.GetNetname() == "GND" or secteur(v.GetNetname()):
        continue
    d = min(dist(v.GetPosition(), p) for p in liaisons)
    txt = f"{v.GetNetname()} {xy(v.GetPosition())} : via GND a {d:.1f} mm"
    if d > 5.08:
        ecarts["R14"].append(txt + " (> 5,08)")
    elif d > 2.5 and v.GetNetname() in RAPIDES:
        ecarts["R14"].append(txt + " (> 2,5, signal rapide)")

# R15
for broche, net, conds in DECOUPLAGE:
    for k in conds:
        r = chemin(net, k, broche)
        g = goulot(net, k, broche)
        cond = next(p for n, p in pastilles if n == k.split(".")[0] + ".2")
        dv = min(dist(cond.GetPosition(), p) for p in liaisons)
        if not r or not g:
            mesures["R15"].append(f"{k} -> {broche} : pas de chemin de piste (zone ?)")
            continue
        L = min(max(0.0, r[0] - dist(p1.GetPosition(), p2.GetPosition()) + (jeu(p1.GetEffectiveShape(F), p2.GetEffectiveShape(F), 60) or 0))
                for n1, p1 in pastilles if n1 == k for n2, p2 in pastilles if n2 == broche)
        txt = f"{k} -> {broche} : {L:.1f} mm de piste hors pastilles, largeur mini {g:.2f} mm, L/W {L / g:.1f}:1, masse du condensateur a {dv:.1f} mm d'une via GND"
        (ecarts if k == conds[0] and L / g > 3 else mesures)["R15"].append(txt)

# R16 : pour chaque connecteur exterieur, composants touches avant tout autre
for ref in CONNECTEURS:
    f = carte.FindFootprintByReference(ref)
    if not f:
        continue
    for net in sorted({p.GetNetname() for p in f.Pads()} - {"GND", "+3V3", ""}):
        if net.startswith("unconnected"):
            continue
        prot = [n for n, p in pastilles if p.GetNetname() == net and n[0] == "D" and n[1].isdigit()]
        (ecarts if net in A_PROTEGER and not prot else mesures)["R16"].append(f"{ref} {net} : " + ("protection " + ", ".join(prot) if prot else "aucune diode de protection"))

# R17
for net in sorted({t.GetNetname() for t in pistes}):
    if net == "GND" or secteur(net):
        continue
    total = nu = pirel = seul = 0.0
    ou = ""
    for t in pistes:
        if t.GetNetname() != net:
            continue
        op = plans[B if t.GetLayer() == F else F]
        n = max(1, int(mm(t.GetLength()) / 0.25))
        s, e, suite = t.GetStart(), t.GetEnd(), 0.0
        pas = mm(t.GetLength()) / n
        for i in range(n):
            p = pcbnew.VECTOR2I(int(s.x + (e.x - s.x) * (i + .5) / n), int(s.y + (e.y - s.y) * (i + .5) / n))
            total += pas
            if op.Contains(p):
                suite = 0.0
            else:
                nu += pas
                if not plans[t.GetLayer()].Collide(p, t.GetWidth() // 2 + FM(0.5)):
                    seul += pas
                suite += pas
                if suite > pirel:
                    pirel, ou = suite, xy(p)
    if total and (pirel > 5 or nu / total > 0.35):
        txt = f"{net} : {100 * nu / total:.0f} % sans GND en face, plus long tronçon {pirel:.1f} mm vers {ou} ; {100 * seul / total:.0f} % sans GND non plus a cote"
        (ecarts if net in RAPIDES | SENSIBLES else mesures)["R17"].append(txt)
for c in (F, B):
    aires = sorted((round(abs(plans[c].Outline(i).Area()) / 1e12, 1) for i in range(plans[c].OutlineCount())), reverse=True)
    mesures["R17"].append(f"plan GND {NOM[c]} : {len(aires)} morceau(x), {aires[:8]} mm2")

# R18 : distance de chaque point du plan (deux faces) a la couture la plus proche
pires, nb, loin = [], 0, 0
bb = plans[B].BBox()
x = bb.GetLeft()
while x < bb.GetRight():
    y = bb.GetTop()
    while y < bb.GetBottom():
        p = pcbnew.VECTOR2I(int(x), int(y))
        if plans[F].Contains(p) and plans[B].Contains(p):
            nb += 1
            d = min(dist(p, q) for q in liaisons)
            if d > 4.3:                 # demi-diagonale d'une maille de 6 mm
                loin += 1
                pires.append((round(d, 1), xy(p)))
        y += FM(1)
    x += FM(1)
pires.sort(reverse=True)
mesures["R18"].append(f"{len(retours)} vias GND ; {100 * loin / max(nb, 1):.1f} % du plan a plus de 4,3 mm d'une couture")
zones_loin = []
for d, p in pires:
    q = [float(v) for v in p.split(",")]
    if all(math.hypot(q[0] - z[1][0], q[1] - z[1][1]) > 8 for z in zones_loin):
        zones_loin.append((d, q))
for d, q in zones_loin:
    ecarts["R18"].append(f"vers {q[0]:.0f},{q[1]:.0f} : couture la plus proche a {d} mm (maille de {d * 1.414:.0f} mm)")

# R19
longueurs = {}
for nom, trs in USB.items():
    L = nv = 0
    for net, a, c in trs:
        r = chemin(net, a, c)
        if r:
            L += r[0]
            nv += r[2]
    tot = sum(1 for v in vias if v.GetNetname() in {t[0] for t in trs})
    longueurs[nom] = (L, nv, tot)
    mesures["R19"].append(f"{nom} : {L:.1f} mm, {nv} via(s) sur le trajet, {tot} sur le reseau, couches {sorted({NOM[t.GetLayer()] for t in pistes if t.GetNetname() in {q[0] for q in trs}})}")
dl = abs(longueurs["D-"][0] - longueurs["D+"][0])
(ecarts if dl > 1.27 else mesures)["R19"].append(f"ecart de longueur {dl:.2f} mm (maxi 1,27), soit {dl * 6.0:.0f} ps")
if longueurs["D-"][2] != longueurs["D+"][2]:
    ecarts["R19"].append(f"nombre de vias different : D- {longueurs['D-'][2]}, D+ {longueurs['D+'][2]}")

# R20
for net in sorted({t.GetNetname() for t in pistes}):
    w = sorted({round(mm(t.GetWidth()), 2) for t in pistes if t.GetNetname() == net})
    if len(w) > 1 and not secteur(net) and net != "GND":
        (mesures if net in ALIMS or w[-1] / w[0] <= 2 else ecarts)["R20"].append(f"{net} : {w}")

# R21
for c in (F, B):
    for i in range(plans[c].OutlineCount()):
        ilot = pcbnew.SHAPE_POLY_SET()
        ilot.AddOutline(plans[c].Outline(i))
        n = sum(1 for p in liaisons if ilot.Contains(p) or ilot.Collide(p, FM(0.6)))
        n += sum(1 for _, p in pastilles if p.GetNetname() == "GND" and p.GetAttribute() == pcbnew.PAD_ATTRIB_SMD and p.IsOnLayer(c) and ilot.Collide(p.GetPosition(), FM(0.3)))
        if n < 2:
            q = ilot.BBox().Centre()
            ecarts["R21"].append(f"ilot GND {NOM[c]} vers {xy(q)} : {abs(plans[c].Outline(i).Area()) / 1e12:.1f} mm2, {n} liaison(s)")

# R22 : IPC-2221 couche externe, I = 0.048 dT^0.44 A^0.725 (A en mil2)
for net, a, c, I in PUISSANCE:
    w = goulot(net, a, c)
    if not w:
        mesures["R22"].append(f"{net} {a} -> {c} : pas de chemin de piste")
        continue
    double = any(abs(x - w) < 0.02 for x in [2 * mm(t.GetWidth()) for t in pistes if t.GetNetname() == net]) and net in DOUBLES
    A = (w / (2 if double else 1) / 0.0254) * (1.378 * EPAISSEUR_OZ)
    dT = (I / (2 if double else 1) / (0.048 * A ** 0.725)) ** (1 / 0.44)
    (ecarts if dT > 30 else mesures)["R22"].append(f"{net} {a} -> {c} : largeur mini {w:.2f} mm, {I} A, echauffement {dT:.0f} C ({EPAISSEUR_OZ:g} oz" + (", deux faces)" if double else ")"))

# R23
formes = []
for t in carte.GetTracks():
    for c in ((F, B) if t.Type() == pcbnew.PCB_VIA_T else (t.GetLayer(),)):
        formes.append((t.GetNetname(), c, t.GetEffectiveShape(c), xy(t.GetPosition())))
for n, p in pastilles:
    for c in (F, B):
        if p.IsOnLayer(c) and p.GetNetname():
            formes.append((p.GetNetname(), c, p.GetEffectiveShape(c), n))
ac = [f for f in formes if secteur(f[0])]
bt = [f for f in formes if not secteur(f[0]) and not f[0].startswith("unconnected")]
mini = (99, "")
for a in ac:
    for c in bt:
        g = jeu(a[2], c[2], min(mini[0], 12))
        if g is not None and g < mini[0]:
            mini = (g, f"{a[0]} ({a[3]}) / {c[0]} ({c[3]})")
for c in (F, B):
    for a in ac:
        g = jeu(plans[c], a[2], min(mini[0], 12))
        if g is not None and g < mini[0]:
            mini = (g, f"{a[0]} ({a[3]}) / plan GND {NOM[c]}")
(ecarts if mini[0] < 8 else mesures)["R23"].append(f"230 V / TBTS, toutes faces projetees : {mini[0]:.2f} mm, {mini[1]}")
mini = (99, "")
for i, a in enumerate(ac):
    for c in ac[:i]:
        if a[1] == c[1] and {a[0], c[0]} & {"/AC_N"} and a[0] != c[0] and {a[0], c[0]} & {"/AC_L", "/AC_LF", "/AC_LPS", "/AC_CHAUF"}:
            g = jeu(a[2], c[2], min(mini[0], 6))
            if g is not None and g < mini[0]:
                mini = (g, f"{a[0]} ({a[3]}) / {c[0]} ({c[3]})")
(ecarts if mini[0] < 2.5 else mesures)["R23"].append(f"phase / neutre, meme face : {mini[0]:.2f} mm, {mini[1]}")

# R24
for ref, rayon in TROUS_M2.items():
    f = carte.FindFootprintByReference(ref)
    if not f:
        continue
    c = pcbnew.SHAPE_CIRCLE(f.GetPosition(), FM(rayon))
    for face in (F, B):
        t = sorted({q[0] for q in formes if q[1] == face and q[0] != "GND" and q[2].Collide(c, 0)})
        if t:
            ecarts["R24"].append(f"{ref} {NOM[face]} : {', '.join(t)} sous l'entretoise (rayon {rayon} mm)")

# R25
perc = collections.Counter()
for n, p in pastilles:
    d = mm(p.GetDrillSize().x)
    if not d:
        continue
    perc[round(d, 2)] += 1
    if p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH:
        s = mm(min(p.GetSize().x, p.GetSize().y))
        d2 = mm(min(p.GetDrillSize().x, p.GetDrillSize().y))
        if s < min(1.8 * d2, d2 + 0.5) - 0.01:
            ecarts["R25"].append(f"{n} : pastille {s:.2f} pour un trou de {d2:.2f} mm")
for v in vias:
    perc[round(mm(v.GetDrillValue()), 2)] += 1
mesures["R25"].append(f"{len(perc)} diametres de percage : " + ", ".join(f"{k} x{n}" for k, n in sorted(perc.items())))
mires = [f.GetReference() for f in carte.GetFootprints() if f.GetReference().startswith("FID")]
(ecarts if len(mires) < 3 else mesures)["R25"].append(f"{len(mires)} mires globales")

# R27
bob = carte.FindFootprintByReference(BOBINE)
gene = [f for f in formes if f[0] in BRUYANTS]
for net in sorted(SENSIBLES):
    best = (99, "")
    for a in formes:
        if a[0] != net:
            continue
        for c in gene:
            g = jeu(a[2], c[2], min(best[0], 8))
            if g is not None and g < best[0]:
                best = (g, f"{c[0]} vers {a[3]}" + ("" if a[1] == c[1] else " (faces opposees)"))
    if best[0] < 5:
        ecarts["R27"].append(f"{net} a {best[0]:.2f} mm de {best[1]}")

# R28
for net, a, c, I, U in ALIM_CHEMINS:
    r = chemin(net, a, c)
    if r:
        dv = r[1] * I
        (ecarts if dv > 0.02 * U * 1000 else mesures)["R28"].append(f"{net} {a} -> {c} : {r[0]:.0f} mm, {r[1]:.0f} mohm, {r[2]} via(s), chute {dv:.0f} mV a {I} A")

# ---------------------------------------------------------------- sortie
tot = 0
print(f"{fichier}\n{len(pistes)} pistes, {len(vias)} vias, {len(pastilles)} pastilles\n")
for r, t in TITRES.items():
    n = len(ecarts[r])
    tot += n
    print(f"{r:4} {t:26} {'OK' if not n else str(n) + ' ecart(s)'}")
    for l in (ecarts[r] if detail else ecarts[r][:4]):
        print("       -", l)
    if not detail and n > 4:
        print(f"       - ... {n - 4} de plus (-v)")
    for l in (mesures[r] if detail else mesures[r][:4]):
        print("       .", l)
print(f"\nTOTAL {tot} ecart(s)")
if "--json" in sys.argv:
    json.dump({"fichier": fichier, "ecarts": ecarts, "mesures": mesures}, open(sys.argv[sys.argv.index("--json") + 1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
