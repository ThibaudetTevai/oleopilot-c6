# -*- coding: utf-8 -*-
"""Logo typographique OleoPilot (goutte d'huile + texte), PNG transparent. Python systeme (matplotlib).
logo_oleopilot.py <sortie.png>"""
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import PathPatch
from matplotlib.path import Path

fig = plt.figure(figsize=(8, 2.2), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 8)
ax.set_ylim(0, 2.2)
ax.axis("off")

# Goutte : pointe en haut, ventre rond en bas
cx, cy, r = 1.0, 0.85, 0.55
t = np.linspace(-np.pi * 0.25, np.pi * 1.25, 120)
arc = np.column_stack([cx + r * np.cos(t), cy - r * np.sin(t)])
pointe = (cx, cy + 1.15)
pts = np.vstack([[pointe], arc[::-1], [pointe]])
goutte = Path(pts, [Path.MOVETO] + [Path.LINETO] * (len(pts) - 2) + [Path.CLOSEPOLY])
ax.add_patch(PathPatch(goutte, facecolor="#E8590C", edgecolor="none"))
# Reflet et onde de chaleur
ax.add_patch(plt.Circle((cx - 0.2, cy + 0.12), 0.13, color="#FFD8A8", ec="none"))
xs = np.linspace(cx - 0.32, cx + 0.32, 60)
ax.plot(xs, cy - 0.2 + 0.07 * np.sin((xs - cx) * 14), color="white", lw=3.2, solid_capstyle="round")

t1 = ax.text(1.85, 1.12, "Oléo", fontsize=46, fontweight="bold", color="#6B8197", va="center", ha="left",
             family="DejaVu Sans")
fig.canvas.draw()
x_fin = ax.transData.inverted().transform(t1.get_window_extent())[1][0]
ax.text(x_fin, 1.12, "Pilot", fontsize=46, fontweight="bold", color="#E8590C", va="center", ha="left",
        family="DejaVu Sans")
ax.text(1.9, 0.38, "CONTRÔLEUR CONNECTÉ  ·  BAIN D'HUILE", fontsize=11.5, color="#8A9BAD", va="center",
        ha="left", family="DejaVu Sans")
fig.savefig(sys.argv[1], transparent=True, dpi=200, bbox_inches="tight", pad_inches=0.08)

# Recadrage sur le contenu visible (la zone des axes laisse une marge vide a droite)
from PIL import Image

im = Image.open(sys.argv[1]).convert("RGBA")
bb = im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox()
m = 24
im.crop((max(bb[0] - m, 0), max(bb[1] - m, 0), min(bb[2] + m, im.width), min(bb[3] + m, im.height))).save(sys.argv[1])
print("logo :", sys.argv[1])
