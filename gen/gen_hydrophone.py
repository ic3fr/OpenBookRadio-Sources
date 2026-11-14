# -*- coding: utf-8 -*-
"""Fiche DIY21 (hydrophone à fabriquer) : schéma du préampli (TL072, pile 9 V) et coupe du capteur. Dessins originaux pour le guide.
Usage : python3 gen/gen_hydrophone.py DOSSIER_IMAGES [fr|en]"""
import sys, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyBboxPatch

OUT = sys.argv[1] if len(sys.argv) > 1 else "imgs"; os.makedirs(OUT, exist_ok=True)
LANG = sys.argv[2] if len(sys.argv) > 2 else "fr"
EN = {"capteur\npiézo": "piezo\nsensor", "blindage du câble\n= laiton du disque": "cable shield\n= disc brass",
      "C3  1 µF (film)": "C3  1 µF (film)", "Vréf": "Vref", "R5  2,2 kΩ": "R5  2.2 kΩ",
      "jack 3,5 mm\nvers l'enregistreur": "3.5 mm jack\nto the recorder", "alimentation et Vréf (4,5 V)": "power supply and Vref (4.5 V)",
      "pile\n9 V": "9 V\nbattery",
      "Moitié B du TL072 (broches 5, 6, 7) : 5 à Vréf, 6 relié à 7.  Gain ≈ 1 + R4/R5 = 46 (33 dB) ; C6 coupe au-dessus d'environ 16 kHz.":
      "TL072 half B (pins 5, 6, 7): 5 to Vref, 6 tied to 7.  Gain ≈ 1 + R4/R5 = 46 (33 dB); C6 cuts above about 16 kHz.",
      "eau : le son arrive sur la face du disque": "water: the sound reaches the face of the disc",
      "câble blindé (micro), 3 à 10 m": "shielded (microphone) cable, 3 to 10 m",
      "serre-câble ou nœud : le câble ne tire pas sur les soudures": "cable tie or knot: the cable does not pull on the solder joints",
      "tube PVC Ø 20 à 32 mm": "PVC tube Ø 20 to 32 mm", "résine (époxy ou polyuréthane), sans bulle d'air": "resin (epoxy or polyurethane), no air bubbles",
      "âme → céramique (centre du disque)": "core → ceramic (center of the disc)", "blindage → laiton (bord du disque)": "shield → brass (edge of the disc)",
      "disque piézo de buzzer, 27 à 35 mm": "piezo buzzer disc, 27 to 35 mm",
      "couche de caoutchouc liquide ou de vernis, étanche": "watertight coat of liquid rubber or varnish"}
T = (lambda s: EN.get(s, s)) if LANG == "en" else (lambda s: s)
INK = "#1F2A44"; BLUE = "#1A5FB4"; RED = "#C62828"; GREY = "#6B6B6B"; GREEN = "#2E7D32"



def _wrap(ax):
    """traduit les textes posés par ax.text et ax.annotate"""
    ot, oa = ax.text, ax.annotate
    ax.text = lambda x, y, s, *a, **k: ot(x, y, T(s), *a, **k)
    ax.annotate = lambda s, *a, **k: oa(T(s), *a, **k)


def schema():
    fig, ax = plt.subplots(figsize=(11, 8.6), dpi=200); _wrap(ax); ax.set_xlim(0, 22.4); ax.set_ylim(-5.8, 12.2); ax.axis("off")
    def L(x1, y1, x2, y2, c=INK, w=1.6): ax.plot([x1, x2], [y1, y2], color=c, lw=w, solid_capstyle="round")
    def dot(x, y): ax.add_patch(Circle((x, y), 0.09, color=INK, zorder=5))
    def gnd(x, y):
        L(x, y, x, y - 0.35); L(x - 0.4, y - 0.35, x + 0.4, y - 0.35); L(x - 0.25, y - 0.5, x + 0.25, y - 0.5); L(x - 0.1, y - 0.65, x + 0.1, y - 0.65)
    def R(x1, y1, x2, y2, lab, side=1):
        """résistance (rectangle) entre deux points alignés"""
        if x1 == x2:
            m = (y1 + y2) / 2; L(x1, y1, x1, m + 0.7 * (1 if y1 > y2 else -1)); L(x1, m - 0.7 * (1 if y1 > y2 else -1), x1, y2)
            ax.add_patch(Rectangle((x1 - 0.25, m - 0.7), 0.5, 1.4, fill=False, ec=INK, lw=1.6))
            ax.text(x1 + 0.45 * side, m, lab, va="center", ha="left" if side > 0 else "right", fontsize=9, color=INK)
        else:
            m = (x1 + x2) / 2; L(x1, y1, m - 0.7, y1); L(m + 0.7, y1, x2, y1)
            ax.add_patch(Rectangle((m - 0.7, y1 - 0.25), 1.4, 0.5, fill=False, ec=INK, lw=1.6))
            ax.text(m, y1 + 0.45 * side, lab, ha="center", va="bottom" if side > 0 else "top", fontsize=9, color=INK)
    def C(x1, y1, x2, y2, lab, side=1, pol=False):
        if x1 == x2:
            m = (y1 + y2) / 2; s = 1 if y1 > y2 else -1
            L(x1, y1, x1, m + 0.12 * s); L(x1, m - 0.12 * s, x1, y2)
            L(x1 - 0.4, m + 0.12, x1 + 0.4, m + 0.12, w=2.2); L(x1 - 0.4, m - 0.12, x1 + 0.4, m - 0.12, w=2.2)
            ax.text(x1 + 0.55 * side, m, lab, va="center", ha="left" if side > 0 else "right", fontsize=9, color=INK)
            if pol: ax.text(x1 - 0.55, m + 0.35 * s, "+", fontsize=8, ha="center", color=INK)
        else:
            m = (x1 + x2) / 2; L(x1, y1, m - 0.12, y1); L(m + 0.12, y1, x2, y1)
            L(m - 0.12, y1 - 0.4, m - 0.12, y1 + 0.4, w=2.2); L(m + 0.12, y1 - 0.4, m + 0.12, y1 + 0.4, w=2.2)
            ax.text(m, y1 + 0.55 * side, lab, ha="center", va="bottom" if side > 0 else "top", fontsize=9, color=INK)
            if pol: ax.text(m - 0.35, y1 + 0.3, "+", fontsize=8, ha="center", color=INK)
    def net(x, y, lab, c=RED, ha="center"):
        ax.text(x, y, lab, ha=ha, va="bottom", fontsize=8.5, color=c, fontweight="bold")

    # --- ampli opérationnel (moitié A du TL072)
    ax.add_patch(Polygon([[9, 9.2], [9, 5.8], [12, 7.5]], closed=True, fill=False, ec=INK, lw=1.8))
    ax.text(9.25, 8.5, "+", fontsize=12, color=INK, va="center"); ax.text(9.25, 6.5, "−", fontsize=12, color=INK, va="center")
    ax.text(10.1, 7.5, "TL072\n(½)", fontsize=8, ha="center", va="center", color=INK)
    ax.text(8.75, 8.75, "3", fontsize=7, color=GREY, ha="right"); ax.text(8.75, 6.25, "2", fontsize=7, color=GREY, ha="right"); ax.text(12.2, 7.75, "1", fontsize=7, color=GREY)
    L(10.5, 8.45, 10.5, 9.6); net(10.5, 9.65, "+9 V"); ax.text(10.65, 9.0, "8", fontsize=7, color=GREY)
    L(10.5, 6.55, 10.5, 5.6); gnd(10.5, 5.6); ax.text(10.65, 6.0, "4", fontsize=7, color=GREY)
    # --- capteur piézo et entrée
    ax.add_patch(Rectangle((1.1, 7.3), 0.8, 0.5, fill=False, ec=BLUE, lw=1.6))
    L(0.95, 7.85, 2.05, 7.85, BLUE, 2.2); L(0.95, 7.25, 2.05, 7.25, BLUE, 2.2)
    ax.text(1.5, 9.6, "capteur\npiézo", ha="center", fontsize=9, color=BLUE)
    L(1.5, 7.85, 1.5, 8.5, BLUE); L(1.5, 7.25, 1.5, 4.0, BLUE); gnd(1.5, 4.0)
    ax.text(0.2, 5.6, "blindage du câble\n= laiton du disque", fontsize=7.5, color=GREY, rotation=90, va="center")
    C(1.5, 8.5, 5.5, 8.5, "C3  1 µF (film)", side=1)
    L(5.5, 8.5, 9, 8.5); dot(6.5, 8.5)
    R(6.5, 8.5, 6.5, 11.3, "R3  10 MΩ", side=1); net(6.5, 11.35, "Vréf")
    # --- contre-réaction : gain 1 + R4/R5 ≈ 46 (33 dB)
    L(9, 6.5, 7.5, 6.5); dot(7.5, 6.5)
    L(7.5, 6.5, 7.5, 4.2)
    R(7.5, 4.2, 13.0, 4.2, "R4  100 kΩ", side=-1.2)
    L(7.5, 4.2, 7.5, 2.6); L(7.5, 2.6, 9.5, 2.6); C(9.5, 2.6, 11.0, 2.6, "C6  100 pF", side=-1); L(11.0, 2.6, 13.0, 2.6); L(13.0, 2.6, 13.0, 7.5)
    L(7.5, 6.5, 5.0, 6.5); R(5.0, 6.5, 5.0, 3.6, "R5  2,2 kΩ", side=-1); C(5.0, 3.6, 5.0, 1.4, "C4  10 µF", side=-1, pol=True); gnd(5.0, 1.4)
    # --- sortie
    L(12, 7.5, 14.0, 7.5); dot(13.0, 7.5)
    C(14.0, 7.5, 15.6, 7.5, "C5  10 µF", side=1, pol=True)
    R(15.6, 7.5, 18.4, 7.5, "R6  1 kΩ", side=1); dot(18.4, 7.5)
    R(18.4, 7.5, 18.4, 4.6, "R7  100 kΩ", side=1); gnd(18.4, 4.6)
    L(18.4, 7.5, 20.2, 7.5)
    ax.add_patch(Rectangle((20.2, 6.9), 0.9, 1.2, fill=False, ec=GREEN, lw=1.6)); L(20.65, 6.9, 20.65, 6.2, GREEN); gnd(20.65, 6.2)
    ax.text(20.65, 8.35, "jack 3,5 mm\nvers l'enregistreur", ha="center", va="bottom", fontsize=8.5, color=GREEN)
    # --- alimentation et tension de référence (encadré)
    ax.add_patch(FancyBboxPatch((13.4, -4.6), 8.2, 6.0, boxstyle="round,pad=0.1", fill=False, ec=GREY, lw=1, ls="--"))
    ax.text(17.5, 1.0, "alimentation et Vréf (4,5 V)", ha="center", fontsize=8.5, color=GREY)
    # pile : grande plaque = +, en haut
    L(14.3, -3.6, 14.3, -2.35); L(14.1, -2.35, 14.5, -2.35, w=1.6); L(13.95, -2.1, 14.65, -2.1, w=2.4); L(14.3, -2.1, 14.3, -0.2)
    ax.text(13.85, -2.2, "pile\n9 V", ha="right", va="center", fontsize=8, color=INK); ax.text(14.75, -1.85, "+", fontsize=8, color=INK); gnd(14.3, -3.6)
    L(14.3, -0.2, 14.9, -0.2); L(14.9, -0.2, 15.6, 0.15); L(15.7, -0.2, 16.4, -0.2); ax.text(15.25, 0.25, "S1", fontsize=8, color=INK)
    dot(16.4, -0.2); net(16.4, -0.1, "+9 V", ha="left")
    C(16.4, -0.2, 16.4, -3.4, "C1\n100 µF", side=1, pol=True); gnd(16.4, -3.4)
    L(16.4, -0.2, 18.8, -0.2); R(18.8, -0.2, 18.8, -1.9, "", side=1)
    ax.text(18.4, -1.05, "R1\n100 kΩ", ha="right", va="center", fontsize=8, color=INK)
    dot(18.8, -1.9); L(18.8, -1.9, 20.4, -1.9); net(20.5, -1.8, "Vréf", ha="left")
    R(18.8, -1.9, 18.8, -3.6, "", side=1); ax.text(18.4, -2.75, "R2\n100 kΩ", ha="right", va="center", fontsize=8, color=INK); gnd(18.8, -3.6)
    C(20.4, -1.9, 20.4, -3.6, "C2\n10 µF", side=1, pol=True); gnd(20.4, -3.6)
    # moitié B inutilisée
    ax.text(0.3, -5.3, "Moitié B du TL072 (broches 5, 6, 7) : 5 à Vréf, 6 relié à 7.  Gain ≈ 1 + R4/R5 = 46 (33 dB) ; C6 coupe au-dessus d'environ 16 kHz.",
            fontsize=8, color=GREY)
    fig.savefig(os.path.join(OUT, "diy_hydro_schema.png"), bbox_inches="tight", facecolor="white"); plt.close(fig)


def coupe():
    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=200); _wrap(ax); ax.set_xlim(0, 18); ax.set_ylim(0, 10.4); ax.axis("off")
    def L(x1, y1, x2, y2, c=INK, w=1.6): ax.plot([x1, x2], [y1, y2], color=c, lw=w, solid_capstyle="round")
    def lab(x, y, tx, xt, yt, c=INK):
        ax.annotate(tx, (x, y), xytext=(xt, yt), fontsize=9, color=c, va="center",
                    arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    # tube
    ax.add_patch(Rectangle((4.0, 2.0), 0.35, 6.2, color="#B0BEC5")); ax.add_patch(Rectangle((7.65, 2.0), 0.35, 6.2, color="#B0BEC5"))
    # résine
    ax.add_patch(Rectangle((4.35, 2.0), 3.3, 6.2, color="#FFE8B0", hatch="///", ec="#C9A227", lw=0))
    # disque piézo : laiton (large) + céramique (petite) en bas, face vers l'eau
    ax.add_patch(Rectangle((3.6, 1.55), 4.8, 0.25, color="#C9A227")); ax.add_patch(Rectangle((4.9, 1.8), 2.2, 0.22, color="#ECEFF1", ec=INK, lw=0.8))
    # enrobage extérieur
    ax.add_patch(Rectangle((3.45, 1.25), 5.1, 0.3, color="#455A64"))
    # câble
    L(6.0, 2.0, 6.0, 9.6, "#263238", 5); L(6.0, 2.02, 6.0, 4.5, "#E53935", 1.2); L(5.8, 4.4, 4.6, 3.2, GREY, 1.2); L(4.6, 3.2, 4.6, 1.8, GREY, 1.2)
    ax.add_patch(Rectangle((5.55, 7.6), 0.9, 1.0, color="#78909C"))  # nœud / serre-câble
    ax.add_patch(Rectangle((3.8, 8.2), 4.4, 0.4, color="#90A4AE"))  # bouchon
    # eau
    ax.add_patch(Rectangle((0.5, 0.2), 10.5, 0.9, color="#BBDEFB")); ax.text(5.75, 0.6, "eau : le son arrive sur la face du disque", ha="center", fontsize=8.5, color=BLUE)
    lab(6.0, 9.4, "câble blindé (micro), 3 à 10 m", 10.0, 9.6)
    lab(6.0, 8.1, "serre-câble ou nœud : le câble ne tire pas sur les soudures", 10.0, 8.6)
    lab(7.8, 6.8, "tube PVC Ø 20 à 32 mm", 10.0, 7.4)
    lab(6.9, 5.6, "résine (époxy ou polyuréthane), sans bulle d'air", 10.0, 6.2)
    lab(6.0, 3.6, "âme → céramique (centre du disque)", 10.0, 5.0, RED)
    lab(4.6, 2.6, "blindage → laiton (bord du disque)", 10.0, 3.9, GREY)
    lab(7.0, 1.9, "disque piézo de buzzer, 27 à 35 mm", 10.0, 2.8)
    lab(8.3, 1.4, "couche de caoutchouc liquide ou de vernis, étanche", 10.0, 1.7)
    fig.savefig(os.path.join(OUT, "diy_hydro_coupe.png"), bbox_inches="tight", facecolor="white"); plt.close(fig)


schema(); coupe(); print("ok")
