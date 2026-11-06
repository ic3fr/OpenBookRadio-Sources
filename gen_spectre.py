# -*- coding: utf-8 -*-
"""Frise : du son à la lumière (ondes sonores et ondes électromagnétiques), échelle log des fréquences."""
import sys, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
from matplotlib.colors import hsv_to_rgb
OUT = sys.argv[1] if len(sys.argv) > 1 else "imgs/spectre_frise.png"
NAVY = "#0B2A4A"
fig = plt.figure(figsize=(12, 7.1), dpi=180)
ax = fig.add_axes([0.01, 0.01, 0.98, 0.98]); ax.set_xlim(-0.6, 21.6); ax.set_ylim(-11, 60); ax.axis("off")
L = np.log10


def band(f1, f2, y, h, col, txt="", fs=8.5, tc="white", bold=True):
    x1, x2 = L(f1), L(f2)
    ax.add_patch(Rectangle((x1, y), x2 - x1, h, fc=col, ec="white", lw=0.8))
    if txt:
        ax.text((x1 + x2) / 2, y + h / 2, txt, ha="center", va="center", fontsize=fs, color=tc,
                fontweight="bold" if bold else "normal", linespacing=1.1)


def bracket(f1, f2, y, txt, col, up=True, fs=9):
    x1, x2 = L(f1), L(f2); d = 1.0 if up else -1.0
    ax.plot([x1, x1, x2, x2], [y, y + d, y + d, y], color=col, lw=1.6)
    ax.text((x1 + x2) / 2, y + d * 2.1, txt, ha="center", va="bottom" if up else "top", fontsize=fs, color=col, fontweight="bold")


def mark(f, y, txt, col="#263238", dy=3.2, fs=7.6, ha="center"):
    x = L(f)
    ax.plot([x, x], [y, y + dy], color=col, lw=0.9)
    ax.text(x, y + dy + 0.4, txt, ha=ha, va="bottom", fontsize=fs, color=col, rotation=0, linespacing=1.05)


# ---- axe des fréquences
ya = 27.2
ax.plot([0, 21], [ya, ya], color=NAVY, lw=1.2)
labs = {0: "1 Hz", 3: "1 kHz", 6: "1 MHz", 9: "1 GHz", 12: "1 THz", 15: "1 PHz", 18: "1 EHz", 21: "1 ZHz"}
for k in range(0, 22):
    ax.plot([k, k], [ya - 0.5, ya + 0.5], color=NAVY, lw=0.8)
    if k in labs: ax.text(k, ya - 1.0, labs[k], ha="center", va="top", fontsize=8.5, color=NAVY, fontweight="bold")
ax.text(-0.5, ya + 0.9, "Fréquence", ha="left", va="bottom", fontsize=8.5, color=NAVY, fontweight="bold")
# longueur d'onde (ondes EM) : lambda = c / f
wl = {L(3e8 / 1e6): "1000 km", L(3e8 / 1e3): "1 km", L(3e8): "1 m", L(3e8 / 1e-3): "1 mm", L(3e8 / 1e-6): "1 µm", L(3e8 / 1e-9): "1 nm", L(3e8 / 1e-12): "1 pm"}
for x, t in wl.items():
    ax.text(x, ya - 3.4, t, ha="center", va="top", fontsize=7.6, color="#546E7A")
ax.text(-0.5, ya - 3.4, "λ (ondes EM)", ha="left", va="top", fontsize=7.6, color="#546E7A")

# ---- rangée 1 : ondes sonores
ys, hs = 44, 5.2
ax.text(-0.5, ys + hs + 6.2, "Ondes sonores : vibrations mécaniques de l'air, de l'eau ou du sol (pas d'onde dans le vide)", ha="left", va="bottom", fontsize=9.5, color=NAVY, fontweight="bold")
band(1, 20, ys, hs, "#90A4AE", "Infrasons", 8)
band(20, 2e4, ys, hs, "#2E7D32", "AUDIBLE  20 Hz - 20 kHz")
band(2e4, 2e7, ys, hs, "#7E57C2", "Ultrasons", 8)
mark(3, ys + hs, "séisme,\néléphant", fs=7)
mark(1000, ys + hs, "voix (300 - 3400 Hz)", fs=7)
mark(6e4, ys + hs, "chauve-souris", fs=7)
mark(5e6, ys + hs, "échographie", fs=7)
ax.text(L(2e7) + 0.25, ys + hs / 2, "au-delà : le son ne se propage presque plus", ha="left", va="center", fontsize=7.4, color="#607D8B", style="italic")

# ---- rangée 2 : ondes électromagnétiques
ye, he = 30.2, 6.8
ax.text(-0.5, ye + he + 4.6, "Ondes électromagnétiques : radio, lumière, rayons X (se propagent aussi dans le vide, à 300 000 km/s)", ha="left", va="bottom", fontsize=9.5, color=NAVY, fontweight="bold")
radio = [(3, 3e4, "ELF-VLF", "#0D47A1"), (3e4, 3e5, "LF", "#1565C0"), (3e5, 3e6, "MF", "#1976D2"), (3e6, 3e7, "HF", "#1E88E5"),
         (3e7, 3e8, "VHF", "#039BE5"), (3e8, 3e9, "UHF", "#00ACC1"), (3e9, 3e10, "SHF", "#00897B"), (3e10, 3e11, "EHF", "#43A047")]
for f1, f2, t, c in radio: band(f1, f2, ye, he, c, t, 7.6)
band(3e11, 4e14, ye, he, "#B71C1C", "Infrarouge", 8.5)
# visible : arc-en-ciel
x1, x2 = L(4e14), L(7.9e14); n = 40
for i in range(n):
    xa = x1 + (x2 - x1) * i / n
    ax.add_patch(Rectangle((xa, ye), (x2 - x1) / n + 0.002, he, fc=hsv_to_rgb((0.0 + 0.78 * i / n, 1, 1)), ec="none"))
band(7.9e14, 3e16, ye, he, "#6A1B9A", "UV", 8.5)
band(3e16, 3e19, ye, he, "#4527A0", "Rayons X", 8.5)
band(3e19, 1e21, ye, he, "#311B92", "Gamma", 8.5)
# accolades visible / invisible
bracket(3, 4e14, ye + he + 0.6, "", "#90A4AE")
ax.text(L(3e8), ye + he + 2.0, "invisible pour l'œil", ha="center", va="bottom", fontsize=8.4, color="#607D8B", fontweight="bold")
ax.text(L(5.6e14), ye + he + 2.0, "visible", ha="center", va="bottom", fontsize=8.4, color="#E65100", fontweight="bold")
ax.plot([L(4e14), L(7.9e14)], [ye + he + 1.4] * 2, color="#E65100", lw=2)
ax.text(L(3e18), ye + he + 2.0, "invisible, ionisant (dangereux)", ha="center", va="bottom", fontsize=8.4, color="#4527A0", fontweight="bold")
ax.plot([L(7.9e14), L(1e21)], [ye + he + 1.4] * 2, color="#4527A0", lw=1.6)
ax.plot([L(3), L(4e14)], [ye + he + 1.4] * 2, color="#90A4AE", lw=1.6)
# ---- rangée 3 : zoom sur les ondes radio du guide (10 kHz - 100 GHz)
Z = lambda f: (L(f) - 4) * 3.0
ax.text(-0.5, 18.6, "Zoom sur les ondes radio du guide (10 kHz - 100 GHz)", ha="left", va="bottom", fontsize=9.5, color=NAVY, fontweight="bold")
yb = 6.0
ax.add_patch(Rectangle((0, yb), 21, 2.0, fc="#E3F2FD", ec="#90CAF9", lw=0.8))
for k, t in zip(range(4, 12), ["10 kHz", "100 kHz", "1 MHz", "10 MHz", "100 MHz", "1 GHz", "10 GHz", "100 GHz"]):
    x = (k - 4) * 3.0
    ax.plot([x, x], [yb - 0.5, yb], color=NAVY, lw=0.8)
    ax.text(x, yb - 0.7, t, ha="center", va="top", fontsize=7.8, color=NAVY, fontweight="bold")
items = [  # (f1, f2 ou None, texte)
    (77.5e3, None, "DCF77 (heure)\n77,5 kHz"), (148.5e3, 283.5e3, "GO\n148 - 283 kHz"), (526e3, 1606e3, "PO\n0,5 - 1,6 MHz"),
    (2.3e6, 26.1e6, "OC radiodiffusion\n2,3 - 26 MHz"), (26.96e6, 27.41e6, "CB\n27 MHz"), (87.5e6, 108e6, "FM\n88 - 108 MHz"),
    (118e6, 137e6, "aviation\n118 - 137"), (144e6, 146e6, "2 m\n144 - 146"), (156e6, 162e6, "marine\n156 - 162"),
    (400e6, 406e6, "sondes\n400 - 406"), (430e6, 446.2e6, "70 cm, PMR446\n430 - 446"), (868e6, 869.7e6, "LoRa\n868"),
    (1.09e9, None, "ADS-B\n1090 MHz"), (1.575e9, None, "GPS\n1575 MHz"), (2.4e9, 2.4835e9, "Wi-Fi, BT\n2,4 GHz"),
    (5.15e9, 5.85e9, "Wi-Fi\n5 GHz"), (10.7e9, 12.75e9, "TV satellite\n10,7 - 12,75 GHz"), (77e9, None, "radar auto\n77 GHz"),
]
LV = [0, 1, 2, 0, 1, 0, 1, 2, 3, 0, 1, 2, 0, 1, 2, 0, 1, 2]
for i, (f1, f2, t) in enumerate(items):
    lv = LV[i]
    if f2:
        ax.add_patch(Rectangle((Z(f1), yb), max(Z(f2) - Z(f1), 0.08), 2.0, fc="#1565C0", ec="none"))
        x = (Z(f1) + Z(f2)) / 2
    else:
        x = Z(f1); ax.plot([x], [yb + 1.0], "o", color="#E65100", ms=4)
    ytxt = yb + 2.6 + lv * 2.9
    ax.plot([x, x], [yb + 2.0, ytxt], color="#78909C", lw=0.7)
    ax.text(x, ytxt + 0.15, t, ha="center", va="bottom", fontsize=6.9, color=NAVY, linespacing=1.0)
def tool(f1, f2, y, t, c):
    ax.add_patch(FancyBboxPatch((Z(f1), y), Z(f2) - Z(f1), 1.9, boxstyle="round,pad=0,rounding_size=0.5", fc=c, ec="none"))
    ax.text((Z(f1) + Z(f2)) / 2, y + 0.95, t, ha="center", va="center", fontsize=7.4, color="white", fontweight="bold")
ax.text(-0.5, 1.8, "Ce que reçoivent les outils du guide :", ha="left", va="center", fontsize=7.8, color=NAVY, fontweight="bold")
tool(1.5e5, 3e7, -1.0, "Si4732 (UV-K1) : 0,15 - 30 MHz", "#EF6C00")
tool(1.8e7, 1.3e9, -3.4, "UV-K1 : ~18 MHz - 1,3 GHz (selon firmware)", "#C62828")
tool(2.4e7, 1.7e9, -5.8, "clé RTL-SDR : 24 MHz - 1,7 GHz", "#6A1B9A")
fig.savefig(OUT, dpi=180, facecolor="white")
print("ok", OUT)
