# -*- coding: utf-8 -*-
"""Trois radios : sous-ton CTCSS (haut) et appel DTMF (bas). A est au centre, B à gauche, C à droite."""
import sys, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
OUT = sys.argv[1] if len(sys.argv) > 1 else "imgs/dtmf_trois_radios.png"
NAVY, BLUE, GREEN, GREY = "#0B2A4A", "#1565C0", "#2E7D32", "#607D8B"
fig = plt.figure(figsize=(10, 7.25), dpi=170)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(5.5, 78); ax.axis("off")


def radio(x, y, letter, line2, col):
    ax.add_patch(FancyBboxPatch((x - 5.2, y - 6.5), 10.4, 13, boxstyle="round,pad=0.3,rounding_size=1.5", fc=NAVY, ec=NAVY))
    ax.plot([x - 3, x - 3], [y + 6.8, y + 10], color=NAVY, lw=3.2, solid_capstyle="round")
    ax.add_patch(Rectangle((x - 3.7, y + 0.6), 7.4, 5, fc="#CFE8D5", ec="none"))
    ax.text(x, y + 3.1, letter, ha="center", va="center", fontsize=15, fontweight="bold", color=col)
    for k in range(3): ax.plot([x - 3, x + 3], [y - 1 - k * 1.5] * 2, color="#8AA4BF", lw=1.1)
    ax.text(x, y - 8.3, line2, ha="center", va="top", fontsize=9.2, color=NAVY, linespacing=1.35)


def arrow(p, q, col):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=14, lw=2.2, color=col, zorder=4))


def badge(x, y, text, col, w=28):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - 3), w, 6, boxstyle="round,pad=0.2,rounding_size=1.2", fc=col, ec="none"))
    ax.text(x, y, text, ha="center", va="center", fontsize=8.6, color="white", fontweight="bold", linespacing=1.25)


def panel(y0, title):
    ax.add_patch(Rectangle((0.8, y0), 98.4, 3.8, fc=NAVY, ec="none"))
    ax.text(2.4, y0 + 1.9, title, ha="left", va="center", fontsize=10.5, color="white", fontweight="bold")


XB, XA, XC = 15, 50, 85
# ---------- panneau 1 : CTCSS
panel(74.2, "1 · Sous-ton CTCSS : seules les radios réglées sur le même ton ouvrent leur squelch")
y = 63
radio(XA, y, "A", "émet : voix + ton 88,5 Hz\nCTCSS émission : 88,5 Hz", BLUE)
radio(XB, y, "B", "CTCSS réception : 88,5 Hz\nmême fréquence", GREEN)
radio(XC, y, "C", "CTCSS réception : 123,0 Hz\nmême fréquence", GREY)
arrow((XA - 7, y + 2), (XB + 7, y + 2), BLUE); arrow((XA + 7, y + 2), (XC - 7, y + 2), BLUE)
ax.text(32.5, y + 3.2, "voix + ton\n88,5 Hz (inaudible)", ha="center", va="bottom", fontsize=8, color=BLUE)
ax.text(67.5, y + 3.2, "voix + ton\n88,5 Hz (inaudible)", ha="center", va="bottom", fontsize=8, color=BLUE)
badge(XB, 46.5, "ton reconnu : squelch ouvert\nB entend la voix de A", GREEN)
badge(XC, 46.5, "ton différent : squelch fermé\nC reste silencieux", GREY)
ax.text(XA, 46.5, "A appuie sur PTT\net parle", ha="center", va="center", fontsize=9, color=BLUE, fontweight="bold")
# ---------- panneau 2 : DTMF
panel(38.4, "2 · Appel DTMF : A compose l'identifiant de B ; C a un autre identifiant et reste muet")
y = 27.6
radio(XA, y, "A", "envoie les tons  2 0 2 #\n(appel de la radio 202)", BLUE)
radio(XB, y, "B", "identifiant 202\ndécodage DTMF actif", GREEN)
radio(XC, y, "C", "identifiant 303\ndécodage DTMF actif", GREY)
arrow((XA - 7, y + 3), (XB + 7, y + 3), BLUE); arrow((XA + 7, y + 3), (XC - 7, y + 3), BLUE)
ax.text(32.5, y + 4.2, "tons DTMF 2 0 2 #", ha="center", va="bottom", fontsize=8, color=BLUE)
ax.text(67.5, y + 4.2, "tons DTMF 2 0 2 #", ha="center", va="bottom", fontsize=8, color=BLUE)
arrow((XB + 7, y - 2.5), (XA - 7, y - 2.5), GREEN)
ax.text(32.5, y - 3.6, "réponse : bip ou « roger »", ha="center", va="top", fontsize=8, color=GREEN)
badge(XB, 10, "identifiant reconnu :\nsonne et répond", GREEN)
badge(XC, 10, "identifiant différent :\nrien ne se passe", GREY)
ax.text(XA, 10, "A attend la réponse", ha="center", va="center", fontsize=9, color=BLUE, fontweight="bold")
fig.savefig(OUT, dpi=170, facecolor="white")
print("ok", OUT)
