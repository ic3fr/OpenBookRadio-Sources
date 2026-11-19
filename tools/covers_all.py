# -*- coding: utf-8 -*-
"""Jaquettes (couvertures) d'une langue, dessinées sur les images sans texte de l'auteur.
Usage : python3 tools/covers_all.py Lg VERSION SORTIE.pdf      (Lg = Fr, En, Es, De, Nl, Cz, Pt, It, Pl, Ru, Ua, Cn, Jp)
Pages : 1 couverture du livre · 2 annexe UV-K1 / UV-K5 V3 · 3 annexe Manuels · 4 4e de couverture du livre (avec texte)
        5 couverture du livret Overlay · 6 4e de couverture des livrets (image seule).
Les textes sont dans tr/covers_i18n.py (et OVC_* de tr/<langue>.py pour le livret Overlay).
Un processus par langue : les polices chinoise et japonaise remplacent DejaVu pour tout le document."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "guide")); sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "tr"))
LG, VER, OUT = sys.argv[1:4]
import covers_i18n as CI
lang = CI.CODES[LG]; t = CI.C[lang]
import lib
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont("LAT-B", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))  # titres latins (marque)
if lang in CI.FONTS:  # chinois, japonais : une seule police pour tous les styles
    f = TTFont("CJK", CI.FONTS[lang]); pdfmetrics.registerFont(f)
    for n in ("DV", "DV-B", "DV-I", "DV-BI"):
        pdfmetrics._fonts[n] = f
import covers_ov, back_v7
from PIL import Image
W, H = A4
lib.PART_VER = dict(lib.PART_VER, book=VER, uvk=VER, man=VER)
FOOT = f"{t['FREE']} · CC BY-NC-SA 4.0"


def full(c, path):
    iw, ih = Image.open(path).size; sc = max(W / iw, H / ih)
    c.drawImage(path, (W - iw * sc) / 2, (H - ih * sc) / 2, iw * sc, ih * sc)


def fit(txt, font, size, maxw, cs=0):
    while size > 5 and pdfmetrics.stringWidth(txt, font, size) + cs * max(len(txt) - 1, 0) > maxw:
        size -= 0.25
    return size


def ctr(c, y, txt, font, size, col=colors.white, cs=0, maxw=None, shadow=True):
    size = fit(txt, font, size, maxw or W - 24 * mm, cs)
    w = pdfmetrics.stringWidth(txt, font, size) + cs * max(len(txt) - 1, 0); x = W / 2 - w / 2
    for cl, dx in (((colors.Color(0, 0, 0, alpha=0.55), 0.7 * mm),) if shadow else ()) + ((col, 0),):
        c.setFillColor(cl); tx = c.beginText(x + dx, y - dx); tx.setFont(font, size); tx.setCharSpace(cs); tx.textOut(txt); c.drawText(tx)
    return w


def band(c, y0, h, amax, top=False):
    """Dégradé sombre pour la lisibilité (vers le haut ou vers le bas de la page)."""
    n = 30
    for k in range(n):
        a = amax * ((k + 1) / n if top else (n - k) / n)
        c.setFillColor(colors.Color(0.01, 0.03, 0.10, alpha=a)); c.rect(0, y0 + k * h / n, W, h / n + 0.4, stroke=0, fill=1)


def front(c):
    full(c, os.path.join(ROOT, "covers", "cover_main_v7.jpg"))
    band(c, H * 0.70, H * 0.30, 0.55, top=True)
    band(c, 0, H * 0.24, 0.80)
    ctr(c, H * 0.885, t["TS"], "LAT-B", 34 if t["TS"] != "LA" else 44, cs=4, maxw=W - 80 * mm)
    ctr(c, H * 0.795, t["TB"], "LAT-B", 90, cs=2, maxw=W - 70 * mm)
    ctr(c, H * 0.755, t["SUB"], "DV", 11, cs=1.2, maxw=W - 30 * mm)
    ctr(c, H * 0.165, t["TAG"], "DV-B", 14, cs=2)
    ctr(c, H * 0.135, t["TAG2"][0], "DV", 10.5, col=colors.HexColor("#DCE6F5"), cs=1)
    ctr(c, H * 0.115, t["TAG2"][1], "DV", 10.5, col=colors.HexColor("#DCE6F5"), cs=1)
    covers_ov._book(c, t["DIG"])
    if os.environ.get("OBR_COVER_IMG"): return   # image de fond de la couverture du livre (extras.draw_cover ajoute pastille et modèles)
    # pastille orange « UV-K » en haut à droite et modèles en bas (comme extras.draw_cover)
    cx, cy, r = W - 23 * mm, H - 23 * mm, 14.5 * mm
    c.setFillColor(colors.Color(0, 0, 0, alpha=0.35)); c.circle(cx + 1.2 * mm, cy - 1.6 * mm, r, stroke=0, fill=1)
    c.setFillColor(colors.HexColor("#EF6C00")); c.setStrokeColor(colors.white); c.setLineWidth(1.6); c.circle(cx, cy, r, stroke=1, fill=1)
    c.setStrokeColor(colors.Color(1, 1, 1, alpha=0.65)); c.setLineWidth(0.6); c.circle(cx, cy, r - 2.6 * mm, stroke=1, fill=0)
    c.setFillColor(colors.white); c.setFont("DV-B", 15); c.drawCentredString(cx, cy - 5.2, "UV-K")
    c.setFillColor(colors.Color(1, 1, 1, alpha=0.92)); c.setFont("DV-B", 7.5); c.drawCentredString(W / 2, 3.4 * mm, "UV-K1  ·  UV-K5 V3")


def annex_uvk(c):
    full(c, os.path.join(ROOT, "cover_uvk.jpg"))
    yb, hb = H * 0.655, 62 * mm
    for k in range(24):
        a = 0.50 * (1 - abs(k - 11.5) / 12.0)
        c.setFillColor(colors.Color(0.02, 0.05, 0.14, alpha=a)); c.rect(0, yb + k * hb / 24, W, hb / 24 + 0.3, stroke=0, fill=1)
    y = yb + hb / 2
    ctr(c, y + 20 * mm, t["GUIDE"] + " · " + t["PART"].format(n=2), "DV", 11, col=colors.HexColor("#BFD4F2"), shadow=False)
    ctr(c, y + 6 * mm, t["ANNEX"], "DV-B", 34, shadow=False)
    ctr(c, y - 6 * mm, "UV-K1 / UV-K5 V3", "DV-B", 26, shadow=False)
    c.setFillColor(colors.HexColor("#FFB066")); c.rect(W * 0.3, y - 11 * mm, W * 0.4, 0.9 * mm, stroke=0, fill=1)
    ctr(c, y - 18 * mm, t["SHEETS"], "DV", 10, col=colors.HexColor("#DCE6F5"), shadow=False)
    ctr(c, 4 * mm, f"{VER} · {t['USE']} · {FOOT}", "DV", 6.5, col=colors.Color(1, 1, 1, alpha=0.85), shadow=False)


def annex_man(c):
    covers_ov.draw_man(c, t={"ANNEX": t["ANNEX"], "T1": t["MAN1"], "T2": t["MAN2"], "TAG": t["MANTAG"],
                             **({} if lang == "fr" else {"SUB2": "TARSAT STE · IOTCU SI4732"}),
                             "LIC2": f"{t['USE']} · {FOOT}"})


def back(c):
    back_v7.T[lang] = dict(t1=t["t1"], t2=t["t2"], p=t["p"], merci=t["merci"], outils="Claude · ChatGPT · GitHub",
                           os_="OPEN SOURCE", os2=t["os2"], devise=t["devise"])
    back_v7.draw(c, W, H, lang=lang, text=True)


def overlay(c):
    if lang == "fr":
        covers_ov.draw(c, version=f"Version {VER}", lang="fr"); return
    src = open(os.path.join(ROOT, "tr", lang + ".py"), encoding="utf-8").read()
    g = lambda k: (re.search(r'"%s": "([^"]*)"' % k, src) or [None, None])[1]
    covers_ov.draw(c, t={"ANNEX": g("OVC_ANNEX"), "SUB": g("OVC_SUB"), "TAG": g("OVC_TAG"), "LIC": g("OVC_LIC"), "BOOK": g("OVC_BOOK")},
                   version=f"Version {VER}", lang=lang)


cv = canvas.Canvas(OUT, pagesize=A4)
cv.setTitle(f"{LG}OpenBookRadio · covers · {VER}")
for fn in (front, annex_uvk, annex_man, back, overlay, covers_ov.draw_back):
    cv.saveState(); fn(cv); cv.restoreState(); cv.showPage()
cv.save(); print("ok", OUT)
