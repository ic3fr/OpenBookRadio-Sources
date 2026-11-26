# -*- coding: utf-8 -*-
"""Frise de 100 kHz à 30 MHz (échelle logarithmique) : bandes de radiodiffusion (GO, PO, OC) au-dessus,
bandes radioamateur (2200 m à 10 m, région 1) en dessous, chacune avec son début et sa fin.
Valeurs reprises des fiches 11 et 12. Usage : python3 gen_frise_oc.py SORTIE.png [fr|en]"""
import sys, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe

OUT = sys.argv[1]; LANG = sys.argv[2] if len(sys.argv) > 2 else "fr"
dec = "." if LANG == "en" else ","
BC = [({"fr": "GO", "pt": "OL", "de": "LW", "nl": "LG", "cs": "DV", "es": "OL", "uk": "ДХ", "ru": "ДВ"}.get(LANG, "LW"), 148.5, 283.5), ({"fr": "PO", "pt": "OM", "de": "MW", "nl": "MG", "cs": "SV", "es": "OM", "uk": "СХ", "ru": "СВ"}.get(LANG, "MW"), 526.5, 1606.5), ("120 m", 2300, 2495), ("90 m", 3200, 3400),
      ("75 m", 3900, 4000), ("60 m", 4750, 5060), ("49 m", 5900, 6200), ("41 m", 7200, 7450), ("31 m", 9400, 9900), ("25 m", 11600, 12100),
      ("22 m", 13570, 13870), ("19 m", 15100, 15800), ("16 m", 17480, 17900), ("15 m", 18900, 19020), ("13 m", 21450, 21850), ("11 m", 25670, 26100)]
HAM = [("2200 m", 135.7, 137.8), ("630 m", 472, 479), ("160 m", 1810, 2000), ("80 m", 3500, 3800), ("60 m", 5351.5, 5366.5), ("40 m", 7000, 7200),
       ("30 m", 10100, 10150), ("20 m", 14000, 14350), ("17 m", 18068, 18168), ("15 m", 21000, 21450), ("12 m", 24890, 24990), ("10 m", 28000, 29700)]
CB, CH, NAVY = "#1565C0", "#E65100", "#0B2A4A"
L = np.log10; X0, X1 = L(100), L(30000)


def fx(f): return (L(f) - X0) / (X1 - X0)


def fk(f):
    i = int(f); d = round(f - i, 1)
    s = "{:,}".format(i).replace(",", "," if LANG == "en" else " ") if i >= 1000 else str(i)
    return s + (dec + str(int(round(d * 10))) if d else "")


fig = plt.figure(figsize=(7.3, 2.75), dpi=300)
ax = fig.add_axes([0.01, 0.02, 0.98, 0.96]); ax.set_xlim(-0.01, 1.01); ax.set_ylim(-2.45, 2.45); ax.axis("off")
halo = [pe.withStroke(linewidth=2, foreground="white")]
ax.add_patch(plt.Rectangle((0, -0.12), 1, 0.24, fc="#E8EEF5", ec="#C9D6E4", lw=0.5))
for f, t in ((100, "100 kHz"), (300, "300 kHz"), (1000, "1 MHz"), (3000, "3 MHz"), (10000, "10 MHz"), (30000, "30 MHz")):
    ax.plot([fx(f)] * 2, [-0.12, 0.12], color="#90A4AE", lw=0.5); ax.text(fx(f), 0, t, ha="center", va="center", fontsize=4.2, color="#546E7A", path_effects=halo)


R = fig.canvas.get_renderer()


def lane(items, col, up):
    boxes = []  # (x0, x1, niveau) en coordonnées d'axes, d'après la largeur réelle du texte
    for name, a, b in items:
        x1, x2 = fx(a), fx(b); xm = (x1 + x2) / 2
        y0 = 0.14 if up else -0.14
        ax.add_patch(plt.Rectangle((x1, y0 if up else y0 - 0.16), max(x2 - x1, 0.0025), 0.16, fc=col, ec="none"))
        lab = name + "\n" + fk(a) + "-" + fk(b)
        txt = ax.text(0, 0, lab, ha="center", va="bottom" if up else "top", fontsize=4.5, color=col, fontweight="bold", linespacing=1.0, path_effects=halo)
        bb = txt.get_window_extent(R).transformed(ax.transData.inverted()); hw = (bb.x1 - bb.x0) / 2 + 0.013
        cx = min(xm, 1.012 - hw)
        lvl = 0
        while any(not (cx + hw < u0 or cx - hw > u1) and l == lvl for u0, u1, l in boxes):
            lvl += 1
        boxes.append((cx - hw, cx + hw, lvl))
        ty = (0.42 + 0.36 * lvl) if up else -(0.42 + 0.36 * lvl)
        txt.set_position((cx, ty))
        ax.plot([xm, xm], [y0 + (0.16 if up else -0.16), ty - (0.05 if up else -0.05)], color=col, lw=0.35)


lane(BC, CB, True); lane(HAM, CH, False)
ax.text(0, 2.4, {"fr": "Radiodiffusion (kHz)", "pt": "Radiodifusão (kHz)", "de": "Rundfunk (kHz)", "nl": "Omroep (kHz)", "cs": "Rozhlas (kHz)", "es": "Radiodifusión (kHz)", "uk": "Мовлення (кГц)", "ru": "Вещание (кГц)"}.get(LANG, "Broadcasting (kHz)"), fontsize=5.2, color=CB, fontweight="bold", va="top")
ax.text(0, -2.4, {"fr": "Radioamateur, région 1 (kHz)", "pt": "Radioamador, região 1 (kHz)", "de": "Amateurfunk, Region 1 (kHz)", "nl": "Zendamateurs, regio 1 (kHz)", "cs": "Radioamatéři, region 1 (kHz)", "es": "Radioaficionados, región 1 (kHz)", "uk": "Радіоаматори, регіон 1 (кГц)", "ru": "Радиолюбители, регион 1 (кГц)"}.get(LANG, "Amateur radio, Region 1 (kHz)"), fontsize=5.2, color=CH, fontweight="bold", va="bottom")
fig.savefig(OUT, facecolor="white"); print("ok", OUT)
