# -*- coding: utf-8 -*-
"""Schémas de l'antenne satcom pliable TarSat STE (fiche DIY10), redessinés pour le livre d'après les cotes
de la notice de Robin Couton (Bolo). Aucune image de la notice n'est reprise.
Usage : python3 gen/gen_tarsat.py [fr|en] [DOSSIER]   (par défaut : imgs/)
  sat_tarsat.png      : vue de face et vue de côté, cotes en fonction de λ
  sat_tarsat_alim.png : transformateur d'adaptation et déphaseur 90°"""
import sys, os, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyBboxPatch
import numpy as np

LG = sys.argv[1] if len(sys.argv) > 1 else "fr"
OUT = (sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "imgs")) + "/"
BG = "#F6F9FC"; NAVY = "#0B2A4A"; OR = "#E8590C"; BL = "#2F6DB5"; GR = "#555555"; AL = "#8C9BAB"; CU = "#B87333"

L = {
    "fr": dict(
        t1="TarSat STE : turnstile pliable à réflecteur parapluie, satcom UHF",
        face="vue de face (depuis le satellite)", cote="vue de côté",
        pale="pale (profilé alu\n41,5 mm de large)", tete="tête imprimée 3D\n(4 pales repliables)",
        refl="réflecteur : 8 rayons M3\n+ fil souple soudé en octogone",
        boom="boom\ntube PPR\nØ 25 mm", sat="vers le satellite", trep="trépied\n(élévation réglable)",
        dv="DV = λ/2", dr="DR ≈ 0,53 λ", h="H ≈ 0,17 λ\n(18 à 20 cm à 255 MHz,\nà régler au ROS)",
        rot="rotation : polarisation\ncirculaire droite",
        t2="Le « cœur » de l'antenne : adaptation et déphasage de 90°",
        so="SO-239\n(50 Ω)", l1="L1 : 2 câbles 75 Ω en parallèle\nλ/4 × VF (≈ 37 Ω)",
        l2="L2 : coax 50 Ω, λ/4 × VF", l3="L3 : coax 50 Ω, λ/2 × VF\n(enroulé en boucle)",
        da="dipôle A", db="dipôle B (retard de 90°)",
        n1="Les deux dipôles (≈ 50 Ω chacun) en parallèle font ≈ 25 Ω ; le quart d'onde de 37,5 Ω les ramène à ≈ 56 Ω.",
        n2="L3 a λ/4 de plus que L2 : le dipôle B reçoit le signal décalé de 90° → polarisation circulaire.",
        n3="VF = coefficient de vélocité du câble (RG58 : 0,66 ; câble TV à mousse : ≈ 0,80). Marque l'âme « déphasée » (gaine rouge)."),
    "en": dict(
        t1="TarSat STE: folding turnstile with umbrella reflector, UHF satcom",
        face="front view (from the satellite)", cote="side view",
        pale="blade (aluminium profile\n41.5 mm wide)", tete="3D-printed head\n(4 folding blades)",
        refl="reflector: 8 M3 spokes\n+ flexible wire soldered as an octagon",
        boom="boom\nPPR tube\nØ 25 mm", sat="towards the satellite", trep="tripod\n(adjustable elevation)",
        dv="DV = λ/2", dr="DR ≈ 0.53 λ", h="H ≈ 0.17 λ\n(18 to 20 cm at 255 MHz,\ntune for SWR)",
        rot="rotation: right-hand\ncircular polarisation",
        t2="The antenna's \"heart\": matching and 90° phasing",
        so="SO-239\n(50 Ω)", l1="L1: 2 × 75 Ω cables in parallel\nλ/4 × VF (≈ 37 Ω)",
        l2="L2: 50 Ω coax, λ/4 × VF", l3="L3: 50 Ω coax, λ/2 × VF\n(wound as a loop)",
        da="dipole A", db="dipole B (90° delay)",
        n1="The two dipoles (≈ 50 Ω each) in parallel give ≈ 25 Ω; the 37.5 Ω quarter wave brings them to ≈ 56 Ω.",
        n2="L3 is λ/4 longer than L2: dipole B gets the signal shifted by 90° → circular polarisation.",
        n3="VF = cable velocity factor (RG58: 0.66; foam TV cable: ≈ 0.80). Mark the \"shifted\" core (red sleeve)."),
}[LG]


def fig(w, h):
    f = plt.figure(figsize=(w, h), dpi=200, facecolor=BG)
    a = f.add_axes([0, 0, 1, 1]); a.set_xlim(0, 100); a.set_ylim(0, 100 * h / w); a.axis("off"); a.set_aspect("equal")
    a.add_patch(Rectangle((0.3, 0.3), 99.4, 100 * h / w - 0.6, fill=False, ec="#C9D3DE", lw=1))
    return f, a


def T(a, x, y, t, fs=7, col=NAVY, ha="center", w="normal"):
    a.text(x, y, t, fontsize=fs, color=col, ha=ha, va="center", fontweight=w, linespacing=1.15)


def dim(a, x1, y1, x2, y2, txt, off=(0, 2), fs=7, ha="center"):
    a.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="<->", color=GR, lw=0.8))
    T(a, (x1 + x2) / 2 + off[0], (y1 + y2) / 2 + off[1], txt, fs, w="bold", ha=ha)


# ---------------- vue de face + vue de côté
f, a = fig(7.8, 5.2)
T(a, 50, 63.5, L["t1"], 9, w="bold")
cx, cy = 25, 32; R = 19.5           # rayon de l'octogone (DR/2)
# réflecteur : octogone + 8 rayons
pts = [(cx + R * math.cos(math.radians(22.5 + 45 * k)), cy + R * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]
a.add_patch(Polygon(pts, closed=True, fill=True, fc="#E8EEF5", ec="#222", lw=1.6, zorder=1))
for x, y in pts:
    a.plot([cx, x], [cy, y], color="#7FA7C9", lw=0.9, zorder=2)
# pales : 4 lames larges en croix (DV = 2 × 18,5)
hw = 1.9; ln = 18.5
for ang in (0, 90, 180, 270):
    t = math.radians(ang)
    ux, uy = math.cos(t), math.sin(t); px, py = -uy, ux
    r0 = 3.2
    poly = [(cx + ux * r0 + px * hw, cy + uy * r0 + py * hw), (cx + ux * ln + px * hw, cy + uy * ln + py * hw),
            (cx + ux * (ln + 0.8), cy + uy * (ln + 0.8)),
            (cx + ux * ln - px * hw, cy + uy * ln - py * hw), (cx + ux * r0 - px * hw, cy + uy * r0 - py * hw)]
    a.add_patch(Polygon(poly, closed=True, fc="#2E4A3A", ec="black", lw=0.8, zorder=4))
oct_h = [(cx + 3.6 * math.cos(math.radians(22.5 + 45 * k)), cy + 3.6 * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]
a.add_patch(Polygon(oct_h, closed=True, fc="#333", ec="black", lw=0.8, zorder=5))
a.add_patch(Circle((cx, cy), 1.3, fc="#BBB", ec="black", lw=0.6, zorder=6))
T(a, cx + ln + 3, cy + 3.2, "A", 9, col=OR, w="bold"); T(a, cx + 3.2, cy + ln + 2, "B", 9, col=OR, w="bold")
# cotes
yt = cy + R + 3.2
for xx in (cx - ln - 0.8, cx + ln + 0.8):
    a.plot([xx, xx], [cy + 2.2, yt + 0.8], color=GR, lw=0.5, ls=":")
dim(a, cx - ln - 0.8, yt, cx + ln + 0.8, yt, L["dv"], off=(0, 2))
dim(a, pts[3][0] - 0.2, cy - R - 2.5, pts[0][0] + 0.2, cy - R - 2.5, L["dr"], off=(0, -2.2))
T(a, cx, 60.5, L["face"], 7, col=GR)
# flèche de rotation (en bas à gauche)
th = np.linspace(math.radians(200), math.radians(250), 30)
a.plot(cx + (R + 2.6) * np.cos(th), cy + (R + 2.6) * np.sin(th), color=OR, lw=1.2)
a.annotate("", xy=(cx + (R + 2.6) * math.cos(math.radians(253)), cy + (R + 2.6) * math.sin(math.radians(253))),
           xytext=(cx + (R + 2.6) * math.cos(math.radians(247)), cy + (R + 2.6) * math.sin(math.radians(247))),
           arrowprops=dict(arrowstyle="->", color=OR, lw=1.2))
T(a, 7.5, 7.5, L["rot"], 6, col=OR)

# vue de côté
bx0, by = 54, 36
rx = 66; dx = rx + 13          # réflecteur, puis dipôles à H
a.add_patch(Rectangle((bx0, by - 1.1), 34, 2.2, fc="#DADADA", ec=NAVY, lw=0.8, zorder=2))   # boom
a.plot([rx, rx], [by - 17, by + 17], color="#222", lw=1.4, zorder=3)
for s in (-1, 1):
    a.plot([rx, rx - 1.2], [by + s * 17, by + s * 17], color="#222", lw=1.4)
a.add_patch(Rectangle((rx - 1.4, by - 2.2), 2.8, 4.4, fc="#4C8A4C", ec="black", lw=0.6, zorder=4))
a.add_patch(Rectangle((dx - 1.2, by - 16), 2.4, 32, fc="#2E4A3A", ec="black", lw=0.7, zorder=4))
a.add_patch(Rectangle((dx - 2.2, by - 3), 4.4, 6, fc="#333", ec="black", lw=0.6, zorder=5))
dim(a, rx, by - 21, dx, by - 21, "", off=(0, 0))
T(a, (rx + dx) / 2, by - 27, L["h"], 6.4, w="bold")
# trépied
a.plot([bx0 + 2, bx0 + 2], [by - 1.1, by - 14], color=AL, lw=2.2)
a.add_patch(Rectangle((bx0 + 0.6, by - 15.5), 2.8, 2.4, fc="#D9534F", ec="black", lw=0.5))
for xx in (bx0 - 5, bx0 + 2, bx0 + 9):
    a.plot([bx0 + 2, xx], [by - 15, by - 31], color=AL, lw=1.6)
T(a, bx0 - 6.5, by - 22, L["trep"], 6, ha="center")
T(a, rx - 3, by + 20, L["refl"], 6.2)
T(a, dx + 6, by + 20, L["tete"], 6.2)
T(a, bx0 + 6, by + 5, L["boom"], 5.8, col=GR)
a.annotate("", xy=(dx + 14, by), xytext=(dx + 3.5, by), arrowprops=dict(arrowstyle="->", color=OR, lw=1.3))
T(a, dx + 9, by - 3.5, L["sat"], 6.2, col=OR)
T(a, (bx0 + dx) / 2 + 6, 60.5, L["cote"], 7, col=GR)
T(a, dx + 9.5, by + 9, L["pale"], 5.8, col=GR)
f.savefig(OUT + "sat_tarsat.png", facecolor=BG); plt.close(f)

# ---------------- alimentation
f, a = fig(7.8, 3.8)
T(a, 50, 46, L["t2"], 9, w="bold")
y = 30
a.add_patch(FancyBboxPatch((3, y - 4), 9, 8, boxstyle="round,pad=0.3", fc="#D9C58A", ec=NAVY, lw=0.9)); T(a, 7.5, y, L["so"], 6.4, w="bold")
for dy in (-1.1, 1.1):
    a.plot([12.3, 36], [y + dy, y + dy], color="#E8E8E8", lw=4.2, solid_capstyle="butt")
    a.plot([12.3, 36], [y + dy, y + dy], color="#888", lw=0.8)
T(a, 24, y + 6.2, L["l1"], 6.2)
a.add_patch(Rectangle((36, y - 3.5), 3, 7, fc="white", ec=NAVY, lw=0.9)); a.plot([37.5], [y], "o", color=OR, ms=4)
ya, yb = y + 7, y - 7
a.plot([39, 44, 72], [y + 1.5, ya, ya], color="#59B8E6", lw=3.2, solid_joinstyle="round")
a.plot([39, 44, 52], [y - 1.5, yb, yb], color="#59B8E6", lw=3.2, solid_joinstyle="round")
th = np.linspace(0, 2 * np.pi, 60)
a.plot(56 + 3.6 * np.cos(th), yb - 3.6 + 3.6 * np.sin(th), color="#59B8E6", lw=3.0)
a.plot([52, 72], [yb, yb], color="#59B8E6", lw=3.2)
a.add_patch(Rectangle((66.5, yb - 1.1), 2.4, 2.2, fc="#D9534F", ec="none", zorder=5))
T(a, 58, ya + 3, L["l2"], 6.2); T(a, 61.5, yb - 6.8, L["l3"], 6.2, ha="left")
for yy, lab in ((ya, L["da"]), (yb, L["db"])):
    a.add_patch(Rectangle((72, yy - 2.6), 16, 5.2, fc="white", ec=NAVY, lw=0.9)); T(a, 80, yy, lab, 5.8, w="bold")
for i, k in enumerate(("n1", "n2", "n3")):
    T(a, 3, 9.4 - i * 3.2, "• " + L[k], 5.6, ha="left", col=GR)
f.savefig(OUT + "sat_tarsat_alim.png", facecolor=BG); plt.close(f)
print("ok", OUT + "sat_tarsat.png", OUT + "sat_tarsat_alim.png")
