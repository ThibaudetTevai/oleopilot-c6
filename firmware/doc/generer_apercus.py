"""Aperçus de l'interface du firmware natif (écran 172 x 320 et page web), pour DESCRIPTION-FIRMWARE.md.

- Écran : simulation pixel par pixel de main/display_ui.c (police 5x7 et palette relues dans le
  source, mêmes coordonnées, couleurs quantifiées en RGB565). À mettre à jour si la mise en page
  de display_ui_refresh() change.
- Page web : la page embarquée dans main/web_server.c, servie avec des données fictives et
  capturée par Edge sans fenêtre.

Usage (depuis le dossier firmware) : python -X utf8 doc/generer_apercus.py
"""
import json
import pathlib
import re
import shutil
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont

ICI = pathlib.Path(__file__).resolve().parent
MAIN = ICI.parent / "main"
SRC_UI = (MAIN / "display_ui.c").read_text(encoding="utf8")
SRC_WEB = (MAIN / "web_server.c").read_text(encoding="utf8")
SRC_PINS = (MAIN / "board_pins.h").read_text(encoding="utf8")

W = int(re.search(r"#define LCD_H_RES\s+(\d+)", SRC_PINS)[1])
H = int(re.search(r"#define LCD_V_RES\s+(\d+)", SRC_PINS)[1])

_bloc = SRC_UI[SRC_UI.index("FONT5X7[95][5]"):]
_bloc = _bloc[:_bloc.index("};")]
FONT = [tuple(int(v, 16) for v in m) for m in re.findall(r"\{" + ",".join([r"(0x[0-9A-Fa-f]{2})"] * 5) + r"\}", _bloc)]
assert len(FONT) == 95, len(FONT)


def q565(rgb):
    r, g, b = rgb
    c = ((r & 0xF8) << 8) | ((g & 0xFC) << 3) | (b >> 3)
    r5, g6, b5 = c >> 11, (c >> 5) & 0x3F, c & 0x1F
    return (r5 << 3) | (r5 >> 2), (g6 << 2) | (g6 >> 4), (b5 << 3) | (b5 >> 2)


COL = {n: q565((int(r), int(g), int(b)))
       for n, r, g, b in re.findall(r"COL_(\w+)\s*=\s*rgb565\((\d+),\s*(\d+),\s*(\d+)\)", SRC_UI)}


def c_div2(v):
    return int(v / 2)  # division entière du C (troncature vers zéro)


class Ecran:
    def __init__(self):
        self.img = Image.new("RGB", (W, H))
        self.px = self.img.load()

    def put_px(self, x, y, col):
        if 0 <= x < W and 0 <= y < H:
            self.px[x, y] = col

    def fill_rect(self, x, y, w, h, col):
        if x < 0:
            w += x
            x = 0
        if y < 0:
            h += y
            y = 0
        w = min(w, W - x)
        h = min(h, H - y)
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.px[xx, yy] = col

    def draw_card(self, x, y, w, h, fill, border):
        self.fill_rect(x + 2, y + 1, w - 4, h - 2, fill)
        self.fill_rect(x + 1, y + 2, w - 2, h - 4, fill)
        self.fill_rect(x + 2, y, w - 4, 1, border)
        self.fill_rect(x + 2, y + h - 1, w - 4, 1, border)
        self.fill_rect(x, y + 2, 1, h - 4, border)
        self.fill_rect(x + w - 1, y + 2, 1, h - 4, border)
        for px, py in ((x + 1, y + 1), (x + w - 2, y + 1), (x + 1, y + h - 2), (x + w - 2, y + h - 2)):
            self.put_px(px, py, border)

    def fill_circle(self, cx, cy, r, col):
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                if dx * dx + dy * dy <= r * r:
                    self.put_px(cx + dx, cy + dy, col)

    @staticmethod
    def advance(c, scale):
        return 3 * scale if c == "." else 6 * scale

    def measure(self, s, scale):
        w = sum(self.advance(c, scale) for c in s)
        return w - scale if w > 0 else 0

    def draw_char(self, x, y, c, scale, col):
        if not 32 <= ord(c) <= 126:
            c = "?"
        glyph = FONT[ord(c) - 32]
        debut, fin = (1, 3) if c == "." else (0, 5)
        for ci in range(debut, fin):
            for row in range(7):
                if glyph[ci] & (1 << row):
                    self.fill_rect(x + (ci - debut) * scale, y + row * scale, scale, scale, col)

    def draw_text(self, x, y, s, scale, col):
        for c in s:
            self.draw_char(x, y, c, scale, col)
            x += self.advance(c, scale)

    def centre(self, y, s, scale, col):
        self.draw_text(c_div2(W - self.measure(s, scale)), y, s, scale, col)

    def draw_ip(self, y, ip, col):
        total = sum(5 if c == "." else 11 for c in ip)
        if total > 152:
            self.centre(y + 3, ip, 1, col)
            return
        x = c_div2(W - total)
        for c in ip:
            self.draw_char(x, y, c, 2, col)
            x += 5 if c == "." else 11

    def refresh(self, s):
        """Copie de display_ui_refresh()."""
        self.fill_rect(0, 0, W, H, COL["BG"])

        self.draw_card(6, 6, 160, 36, COL["CARD"], COL["BORDER"])
        wifi_col, wifi_lbl = {
            "CONNECTED": (COL["GREEN"], "Wi-Fi OK"),
            "CONNECTING": (COL["AMBER"], "Connexion"),
            "DISCONNECTED": (COL["RED"], "Hors ligne"),
        }.get(s["wifi"], (COL["MUTED"], "Pas Wi-Fi"))
        self.fill_circle(22, 24, 5, wifi_col)
        self.draw_text(36, 17, wifi_lbl, 2, wifi_col)

        bord = COL["RED"] if s["fault"] else (COL["ORANGE"] if s["heating"] else COL["BORDER"])
        self.draw_card(6, 48, 160, 118, COL["CARD"], bord)
        self.centre(58, "AMBIANTE", 1, COL["MUTED"])
        if s["temp_valid"]:
            num = "%.1f" % s["temp"]
            tcol = COL["ORANGE"] if s["heating"] else COL["TEXT"]
        else:
            num, tcol = "--.-", COL["RED"]
        ns = 5 if len(num) <= 4 else 4
        w_num = self.measure(num, ns)
        x0 = c_div2(W - (w_num + 4 + self.measure("~C", 3)))
        self.draw_text(x0, 82, num, ns, tcol)
        self.draw_text(x0 + w_num + 4, 82, "~C", 3, COL["MUTED"])
        if s["body_overtemp"]:
            self.centre(146, "SURCHAUFFE CORPS!", 1, COL["RED"])
        elif s["temp_valid"]:
            self.centre(146, "Sonde : " + s["sensor"], 1, COL["MUTED"])
        else:
            self.centre(146, "SONDE ABSENTE", 1, COL["RED"])

        self.draw_card(6, 172, 160, 80, COL["CARD"], COL["BORDER"])
        self.centre(180, "CONSIGNE", 1, COL["MUTED"])
        tgt = "%.1f" % s["target"]
        wt = self.measure(tgt, 3)
        tx = c_div2(W - (wt + 3 + self.measure("~C", 2)))
        self.draw_text(tx, 193, tgt, 3, COL["CYAN"])
        self.draw_text(tx + wt + 3, 193, "~C", 2, COL["MUTED"])
        if s["fault"]:
            lbl, bg, fg = "DEFAUT", COL["PILL_ERR"], COL["RED"]
        elif s["heating"]:
            lbl, bg, fg = "CHAUFFE", COL["PILL_HEAT"], COL["ORANGE"]
        else:
            lbl, bg, fg = "VEILLE", COL["PILL_IDLE"], COL["CYAN"]
        self.draw_card(26, 223, 120, 22, bg, fg)
        self.centre(227, lbl, 2, fg)

        connecte = s["wifi"] == "CONNECTED"
        self.draw_card(6, 258, 160, 56, COL["CARD"], COL["CYAN"] if connecte else COL["BORDER"])
        if connecte:
            self.centre(264, "ADRESSE IP", 1, COL["MUTED"])
            self.draw_ip(278, s["ip"], COL["CYAN"])
            self.centre(300, "%s %ddBm" % (s["ssid"][:13], s["rssi"]), 1, COL["MUTED"])
        else:
            self.centre(265, "CONFIG WIFI USB", 1, COL["AMBER"])
            self.centre(281, "wifi <SSID> <MDP>", 1, COL["TEXT"])
            if s["ssid"]:
                self.centre(298, "SSID: " + s["ssid"][:17], 1, COL["MUTED"])
            else:
                self.centre(298, "Port USB-C (CLI)", 1, COL["MUTED"])
        return self.img


BASE = dict(wifi="CONNECTED", ssid="Ma-Box-WiFi", ip="192.168.1.169", rssi=-49, temp=21.4, temp_valid=True,
            sensor="DS18B20", target=21.0, heating=False, fault=False, body_overtemp=False)
ETATS = [
    ("1. Premier démarrage", "Wi-Fi non configuré, sans sonde",
     dict(wifi="UNCONFIGURED", ssid="", temp_valid=False, target=20.0, fault=True)),
    ("2. Connexion Wi-Fi", "SSID enregistré, sonde DS18B20",
     dict(wifi="CONNECTING", temp=20.8, target=20.0)),
    ("3. Connecté, en veille", "21,4 °C pour 21,0 °C demandés", {}),
    ("4. Connecté, en chauffe", "19,6 °C pour 21,0 °C demandés", dict(temp=19.6, heating=True)),
    ("5. Sonde absente", "carte de dev seule, hors PCB", dict(temp_valid=False, target=20.0, fault=True)),
    ("6. Surchauffe du corps", "CTN J4 ≥ 85 °C, Wi-Fi perdu",
     dict(wifi="DISCONNECTED", temp=22.3, sensor="CTN 10k", fault=True, body_overtemp=True)),
]


def police(taille, gras=False):
    for nom in (("segoeuib.ttf" if gras else "segoeui.ttf"), "arial.ttf"):
        try:
            return ImageFont.truetype(nom, taille)
        except OSError:
            pass
    return ImageFont.load_default()


def planche_ecran(sortie):
    zoom, cadre, marge, legende, colonnes = 2, 4, 28, 58, 3
    tw, th = W * zoom + 2 * cadre, H * zoom + 2 * cadre
    lignes = (len(ETATS) + colonnes - 1) // colonnes
    img = Image.new("RGB", (colonnes * tw + (colonnes + 1) * marge, lignes * (th + legende) + (lignes + 1) * marge),
                    (43, 52, 66))
    d = ImageDraw.Draw(img)
    f1, f2 = police(19, True), police(16)
    for i, (titre, sous_titre, delta) in enumerate(ETATS):
        x = marge + (i % colonnes) * (tw + marge)
        y = marge + (i // colonnes) * (th + legende + marge)
        d.rectangle([x, y, x + tw - 1, y + th - 1], fill=(0, 0, 0))
        img.paste(Ecran().refresh({**BASE, **delta}).resize((W * zoom, H * zoom), Image.NEAREST), (x + cadre, y + cadre))
        d.text((x, y + th + 8), titre, font=f1, fill=(241, 245, 249))
        d.text((x, y + th + 33), sous_titre, font=f2, fill=(170, 182, 199))
    img.save(sortie, optimize=True)


def page_web(sortie):
    bloc = SRC_WEB[SRC_WEB.index("INDEX_HTML[] ="):SRC_WEB.index("static esp_err_t send_status_json")]
    html = "".join(re.sub(r"\\(.)", lambda m: {"n": "\n", "t": "\t"}.get(m[1], m[1]), lit)
                   for lit in re.findall(r'"((?:[^"\\]|\\.)*)"', bloc))
    fictif = dict(temp=19.6, temp_valid=True, sensor="DS18B20", target=21.0, heating=True, relay=True, fault=False,
                  wifi_connected=True, ssid="Ma-Box-WiFi", ip="192.168.1.169", rssi=-49)
    simu = "<script>window.fetch=async()=>({ok:true,json:async()=>(%s)});</script>" % json.dumps(fictif)
    html = html.replace("<script>", simu + "<script>", 1)
    edge = next(p for p in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe") if pathlib.Path(p).exists())
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="_tmp_apercu_web_"))
    try:
        page = tmp / "page.html"
        page.write_text(html, encoding="utf8")
        subprocess.run([edge, "--headless", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                        f"--user-data-dir={tmp / 'profil'}", "--force-device-scale-factor=2", "--window-size=520,540",
                        "--virtual-time-budget=3000", f"--screenshot={sortie}", page.as_uri()],
                       check=True, timeout=120, capture_output=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    planche_ecran(ICI / "ecran-etats.png")
    page_web(ICI / "page-web.png")
    print("OK :", ICI / "ecran-etats.png", "|", ICI / "page-web.png")
