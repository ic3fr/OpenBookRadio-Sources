# -*- coding: utf-8 -*-
"""Frise des bandes radioamateur HF (160 à 10 m) avec les seules fréquences reconnues :
centres d'activité du plan de bandes IARU région 1 (QRP CW, QRP BLU, urgence, SSTV, balises IBP)
et fréquences par défaut de WSJT-X, les mêmes dans le monde entier (FT8, FT4, WSPR).
Usage : python3 gen_frise_hf.py SORTIE.png [fr|en]"""
import sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe

OUT = sys.argv[1]; LANG = sys.argv[2] if len(sys.argv) > 2 else "fr"
NAVY = "#0B2A4A"; GRID = "#C9D6E4"
BANDS = [("160 m", 1810, 2000), ("80 m", 3500, 3800), ("40 m", 7000, 7200), ("30 m", 10100, 10150), ("20 m", 14000, 14350),
         ("17 m", 18068, 18168), ("15 m", 21000, 21450), ("12 m", 24890, 24990), ("10 m", 28000, 29700)]
M = {  # mode : (couleur, libellé fr, libellé en, fréquences en kHz)
    "CW": ("#1565C0", "CW QRP (IARU)", "QRP CW (IARU)", [1836, 3560, 7030, 10116, 14060, 18086, 21060, 24906, 28060]),
    "FT8": ("#D32F2F", "FT8", "FT8", [1840, 3573, 7074, 10136, 14074, 18100, 21074, 24915, 28074]),
    "FT4": ("#F57C00", "FT4", "FT4", [3575, 7047.5, 10140, 14080, 18104, 21140, 24919, 28180]),
    "WSPR": ("#7B1FA2", "WSPR (dial)", "WSPR (dial)", [1836.6, 3568.6, 7038.6, 10138.7, 14095.6, 18104.6, 21094.6, 24924.6, 28124.6]),
    "IBP": ("#4A148C", "Balises IBP", "IBP beacons", [14100, 18110, 21150, 24930, 28200]),
    "BLU": ("#2E7D32", "BLU QRP (IARU)", "QRP SSB (IARU)", [3690, 7090, 14285, 18130, 21285, 24950, 28360]),
    "SSTV": ("#00838F", "SSTV (IARU)", "SSTV (IARU)", [3735, 7165, 14230, 21340, 28680]),
    "URG": ("#263238", "Urgence (IARU)", "Emergency (IARU)", [3760, 7110, 14300, 18160, 21360]),
}
ORDER = ["CW", "FT8", "FT4", "WSPR", "IBP", "BLU", "SSTV", "URG"]
dec = "." if LANG == "en" else ","
RUL = {"CW QRP (IARU)": "CW QRP (IARU)", "Balises IBP": "Маяки IBP", "BLU QRP (IARU)": "SSB QRP (IARU)", "Urgence (IARU)": "Аварийная связь (IARU)"}
UKL = {"CW QRP (IARU)": "CW QRP (IARU)", "Balises IBP": "Маяки IBP", "BLU QRP (IARU)": "SSB QRP (IARU)", "Urgence (IARU)": "Аварійний зв'язок (IARU)"}
ESL = {"CW QRP (IARU)": "CW QRP (IARU)", "Balises IBP": "Balizas IBP", "BLU QRP (IARU)": "BLU QRP (IARU)", "Urgence (IARU)": "Emergencia (IARU)"}
CSL = {"CW QRP (IARU)": "CW QRP (IARU)", "Balises IBP": "Majáky IBP", "BLU QRP (IARU)": "SSB QRP (IARU)", "Urgence (IARU)": "Nouzový provoz (IARU)"}
NLL = {"CW QRP (IARU)": "CW QRP (IARU)", "Balises IBP": "IBP-bakens", "BLU QRP (IARU)": "SSB QRP (IARU)", "Urgence (IARU)": "Noodverkeer (IARU)"}
DEL = {"CW QRP (IARU)": "CW QRP (IARU)", "Balises IBP": "IBP-Baken", "BLU QRP (IARU)": "SSB QRP (IARU)", "Urgence (IARU)": "Notfunk (IARU)"}
PTL = {"CW QRP (IARU)": "CW QRP (IARU)", "Balises IBP": "Balizas IBP", "BLU QRP (IARU)": "BLU QRP (IARU)", "Urgence (IARU)": "Emergência (IARU)"}


def fmt(f):
    s = ("%.1f" % f).rstrip("0").rstrip(".")
    return s.replace(".", dec)


fig = plt.figure(figsize=(7.6, 5.0), dpi=300)
ax = fig.add_axes([0.1, 0.12, 0.89, 0.86]); ax.set_xlim(0, 1); ax.set_ylim(-0.6, len(BANDS) - 0.25); ax.axis("off")
halo = [pe.withStroke(linewidth=2.2, foreground="white")]
for r, (name, lo, hi) in enumerate(BANDS):
    y = len(BANDS) - 1 - r
    ax.add_patch(plt.Rectangle((0, y - 0.09), 1, 0.18, fc="#E8EEF5", ec=GRID, lw=0.6))
    ax.text(-0.012, y + 0.03, name, ha="right", va="center", fontsize=7.4, fontweight="bold", color=NAVY)
    ax.text(-0.012, y - 0.13, fmt(lo) + " - " + fmt(hi), ha="right", va="center", fontsize=4.0, color="#6B6B7B")
    pts = sorted([(f, k) for k in ORDER for f in M[k][3] if lo <= f <= hi])
    levels = []  # (x de fin du texte, niveau) pour éviter les chevauchements
    for f, k in pts:
        x = (f - lo) / (hi - lo); col = M[k][0]
        ax.plot([x, x], [y - 0.09, y + 0.09], color=col, lw=1.4, solid_capstyle="butt")
        w = 0.0105 * len(fmt(f)) + 0.012
        lvl = 0
        while any(abs(x - px) < (w + pw) / 2 and pl == lvl for px, pw, pl in levels):
            lvl += 1
        levels.append((x, w, lvl))
        up = lvl % 2 == 0; step = lvl // 2
        ty = y + (0.13 + 0.14 * step) if up else y - (0.15 + 0.14 * step)
        ax.plot([x, x], [y + (0.09 if up else -0.09), ty - (0.03 if up else -0.03)], color=col, lw=0.4)
        ax.text(x, ty, fmt(f), ha="center", va="bottom" if up else "top", fontsize=5.2, color=col, fontweight="bold", path_effects=halo)
hs = [plt.Line2D([], [], color=M[k][0], lw=2.2, label=M[k][1] if LANG == "fr" else PTL.get(M[k][1], M[k][1]) if LANG == "pt" else DEL.get(M[k][1], M[k][2]) if LANG == "de" else NLL.get(M[k][1], M[k][2]) if LANG == "nl" else CSL.get(M[k][1], M[k][2]) if LANG == "cs" else ESL.get(M[k][1], M[k][2]) if LANG == "es" else UKL.get(M[k][1], M[k][2]) if LANG == "uk" else RUL.get(M[k][1], M[k][2]) if LANG == "ru" else M[k][2]) for k in ORDER]
hs.append(plt.Line2D([], [], color="w", label="kHz, dial en USB" if LANG == "fr" else "kHz, dial em USB" if LANG == "pt" else "kHz, Skala in USB" if LANG == "de" else "kHz, dial in USB" if LANG == "nl" else "kHz, dial v USB" if LANG == "cs" else "kHz, dial en USB" if LANG == "es" else "кГц, шкала в USB" if LANG == "uk" else "кГц, шкала в USB" if LANG == "ru" else "kHz, USB dial"))
fig.legend(handles=hs, loc="lower center", ncol=4, fontsize=6.0, frameon=False, bbox_to_anchor=(0.53, 0.0), handlelength=1.4, columnspacing=1.4)
fig.savefig(OUT, facecolor="white"); print("ok", OUT)
