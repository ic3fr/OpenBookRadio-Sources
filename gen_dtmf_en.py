# -*- coding: utf-8 -*-
"""Trois radios : sous-ton CTCSS (haut) et appel DTMF (bas). A est au centre, B à gauche, C à droite."""
import sys, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
OUT = sys.argv[1] if len(sys.argv) > 1 else "imgs_en_new/dtmf_trois_radios.png"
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
panel(74.2, "1 · CTCSS sub-tone: only radios set to the same tone open their squelch")
y = 63
radio(XA, y, "A", "transmits: voice + 88.5 Hz tone\nTX CTCSS: 88.5 Hz", BLUE)
radio(XB, y, "B", "RX CTCSS: 88.5 Hz\nsame frequency", GREEN)
radio(XC, y, "C", "RX CTCSS: 123.0 Hz\nsame frequency", GREY)
arrow((XA - 7, y + 2), (XB + 7, y + 2), BLUE); arrow((XA + 7, y + 2), (XC - 7, y + 2), BLUE)
ax.text(32.5, y + 3.2, "voice + tone\n88.5 Hz (inaudible)", ha="center", va="bottom", fontsize=8, color=BLUE)
ax.text(67.5, y + 3.2, "voice + tone\n88.5 Hz (inaudible)", ha="center", va="bottom", fontsize=8, color=BLUE)
badge(XB, 46.5, "tone recognised: squelch open\nB hears A's voice", GREEN)
badge(XC, 46.5, "different tone: squelch closed\nC stays silent", GREY)
ax.text(XA, 46.5, "A presses PTT\nand talks", ha="center", va="center", fontsize=9, color=BLUE, fontweight="bold")
# ---------- panneau 2 : DTMF
panel(38.4, "2 · DTMF call: A dials B's ID; C has a different ID and stays silent")
y = 27.6
radio(XA, y, "A", "sends the tones  2 0 2 #\n(calls radio 202)", BLUE)
radio(XB, y, "B", "ID 202\nDTMF decoding on", GREEN)
radio(XC, y, "C", "ID 303\nDTMF decoding on", GREY)
arrow((XA - 7, y + 3), (XB + 7, y + 3), BLUE); arrow((XA + 7, y + 3), (XC - 7, y + 3), BLUE)
ax.text(32.5, y + 4.2, "DTMF tones 2 0 2 #", ha="center", va="bottom", fontsize=8, color=BLUE)
ax.text(67.5, y + 4.2, "DTMF tones 2 0 2 #", ha="center", va="bottom", fontsize=8, color=BLUE)
arrow((XB + 7, y - 2.5), (XA - 7, y - 2.5), GREEN)
ax.text(32.5, y - 3.6, "reply: beep or \"roger\"", ha="center", va="top", fontsize=8, color=GREEN)
badge(XB, 10, "ID recognised:\nrings and replies", GREEN)
badge(XC, 10, "different ID:\nnothing happens", GREY)
ax.text(XA, 10, "A waits for the reply", ha="center", va="center", fontsize=9, color=BLUE, fontweight="bold")
fig.savefig(OUT, dpi=170, facecolor="white")
print("ok", OUT)
