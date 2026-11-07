# -*- coding: utf-8 -*-
"""Schémas originaux de la fiche DIY13 (radio Si4732 + ESP32), dessinés pour le guide.
Usage : python3 gen/gen_diy13.py fr|en DOSSIER_IMAGES  ->  esp_cablage.png (câblage) et esp_alim.png (alimentation et audio)"""
import sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Polygon, Rectangle, Arc

LANG = sys.argv[1] if len(sys.argv) > 1 else "fr"; DIR = sys.argv[2] if len(sys.argv) > 2 else "imgs"
T = {"fr": dict(si="Module Si4732", esp="ESP32 DevKit", oled="Écran OLED\nSSD1306 I2C", enc="Encodeur rotatif\navec bouton",
                amp="Ampli PAM8403", hp="haut-parleur 8 Ω\n(ou casque)", fm="FM : fil de 75 cm", am="AM / OC : barre de ferrite\nou long fil de 5 à 10 m",
                pu="rappels I2C 4,7 kΩ\n(si les modules n'en ont pas)", dec="100 µF + 100 nF\nau plus près du module",
                cap="1 µF", bat="mesure de la batterie\n(diviseur : schéma suivant)", alim="3V3 et VBAT :\nschéma suivant",
                opt="option : 10 nF de A et de B\nvers GND (anti-rebond)", vbat="VBAT",
                a_lipo="LiPo 3,7 V\n1 cellule", a_tp="TP4056 protégé\n(DW01)", a_usb="USB-C\n(charge)", a_sw="interrupteur", a_reg="régulateur\nfaible chute\nHT7333 ou MCP1700",
                a_33="3V3 vers : broche 3V3 de l'ESP32,\nSi4732, écran OLED", a_pam="VBAT vers l'ampli PAM8403\n(2,5 à 5,5 V)", a_div="vers GPIO 34\n(mesure)",
                a_note="Pendant le téléversement par le câble USB de l'ESP32, coupe l'interrupteur : la carte est alors alimentée par l'USB.",
                a_in="E", a_out="S", a_gnd="M", a_c="10 µF"),
     "en": dict(si="Si4732 module", esp="ESP32 DevKit", oled="SSD1306 I2C\nOLED display", enc="Rotary encoder\nwith push button",
                amp="PAM8403 amplifier", hp="8 Ω speaker\n(or headphones)", fm="FM: 75 cm wire", am="AM / SW: ferrite rod\nor 5 to 10 m long wire",
                pu="4.7 kΩ I2C pull-ups\n(if the modules lack them)", dec="100 µF + 100 nF\nclose to the module",
                cap="1 µF", bat="battery sensing\n(divider: next diagram)", alim="3V3 and VBAT:\nnext diagram",
                opt="optional: 10 nF from A and B\nto GND (debounce)", vbat="VBAT",
                a_lipo="3.7 V LiPo\n1 cell", a_tp="Protected TP4056\n(DW01)", a_usb="USB-C\n(charging)", a_sw="switch", a_reg="low-dropout\nregulator\nHT7333 or MCP1700",
                a_33="3V3 to: ESP32 3V3 pin,\nSi4732, OLED display", a_pam="VBAT to the PAM8403\namplifier (2.5 to 5.5 V)", a_div="to GPIO 34\n(sensing)",
                a_note="While uploading through the ESP32 USB cable, turn the switch off: the board is then powered by USB.",
                a_in="I", a_out="O", a_gnd="G", a_c="10 µF")}[LANG]
INK = "#2A213F"; NAVY = "#0B2A4A"; GREY = "#6B6B7B"
C = dict(v33="#D32F2F", gnd="#1A1A1A", sda="#F9A825", scl="#2E7D32", rst="#7B1FA2", a="#EF6C00", b="#00897B", btn="#C2185B", aud="#E65100", bat="#1565C0")


def L(ax, pts, c=INK, w=2.0, z=2):
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=c, lw=w, solid_capstyle="round", solid_joinstyle="round", zorder=z)


def box(ax, x, y, w, h, fc, title, tc="white", ec=None, fs=11):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc=fc, ec=ec or fc, lw=1.4, zorder=1))
    ax.text(x + w / 2, y + h - 0.35, title, ha="center", va="top", fontsize=fs, fontweight="bold", color=tc, zorder=3, linespacing=1.1)


def pin(ax, x, y, name, side, col="white", fs=8.6):
    ax.add_patch(Circle((x, y), 0.07, fc="white", ec=INK, lw=1.0, zorder=4))
    dx = -0.14 if side == "r" else 0.14
    ax.text(x + dx, y, name, ha="right" if side == "r" else "left", va="center", fontsize=fs, color=col, zorder=4, family="DejaVu Sans")


def dot(ax, x, y, c=INK): ax.add_patch(Circle((x, y), 0.07, fc=c, ec=c, zorder=5))


def res_v(ax, x, y1, y2, c=INK):  # résistance verticale (rectangle IEC)
    m = (y1 + y2) / 2; h = 0.42
    L(ax, [(x, y1), (x, m + h / 2)], c, 1.4); L(ax, [(x, m - h / 2), (x, y2)], c, 1.4)
    ax.add_patch(Rectangle((x - 0.1, m - h / 2), 0.2, h, fc="white", ec=c, lw=1.4, zorder=4))


def cap_v(ax, x, y1, y2, c=INK, pol=False):
    m = (y1 + y2) / 2
    L(ax, [(x, y1), (x, m + 0.06)], c, 1.4); L(ax, [(x, m - 0.06), (x, y2)], c, 1.4)
    L(ax, [(x - 0.16, m + 0.06), (x + 0.16, m + 0.06)], c, 2.0, 5); L(ax, [(x - 0.16, m - 0.06), (x + 0.16, m - 0.06)], c, 2.0, 5)
    if pol: ax.text(x + 0.2, m + 0.18, "+", fontsize=8, color=c, zorder=5)


def cap_h(ax, x1, x2, y, c=INK):
    m = (x1 + x2) / 2
    L(ax, [(x1, y), (m - 0.06, y)], c, 1.8); L(ax, [(m + 0.06, y), (x2, y)], c, 1.8)
    L(ax, [(m - 0.06, y - 0.16), (m - 0.06, y + 0.16)], INK, 2.0, 5); L(ax, [(m + 0.06, y - 0.16), (m + 0.06, y + 0.16)], INK, 2.0, 5)


def gnd(ax, x, y):
    L(ax, [(x - 0.18, y), (x + 0.18, y)], INK, 1.5); L(ax, [(x - 0.11, y - 0.07), (x + 0.11, y - 0.07)], INK, 1.5); L(ax, [(x - 0.04, y - 0.14), (x + 0.04, y - 0.14)], INK, 1.5)


def antenna(ax, x, y):
    L(ax, [(x, y), (x, y + 0.45)], NAVY, 1.8); L(ax, [(x - 0.2, y + 0.75), (x, y + 0.45), (x + 0.2, y + 0.75), (x - 0.2, y + 0.75)], NAVY, 1.8)


# =====================================================================  1. câblage
fig, ax = plt.subplots(figsize=(11.6, 7.6), dpi=200); ax.set_xlim(0, 23.2); ax.set_ylim(0, 15.2); ax.axis("off")
# Si4732
box(ax, 0.4, 5.2, 4.2, 6.4, "#1565C0", T["si"])
Ysi = {"VCC": 9.9, "GND": 9.2, "SDA": 8.5, "SCL": 7.8, "RST": 7.1}
for n, y in Ysi.items(): pin(ax, 4.6, y, n, "r")
for n, x in (("FM ANT", 1.3), ("AM ANT", 3.4)):
    ax.add_patch(Circle((x, 11.6), 0.07, fc="white", ec=INK, zorder=4)); ax.text(x + 0.15, 11.95, n, ha="left", va="center", fontsize=7.8, color=NAVY)
for n, x in (("LOUT", 1.6), ("ROUT", 3.2)):
    ax.add_patch(Circle((x, 5.2), 0.07, fc="white", ec=INK, zorder=4)); ax.text(x, 5.5, n, ha="center", va="bottom", fontsize=8.2, color="white")
L(ax, [(1.3, 11.6), (1.3, 12.6)], NAVY, 1.8); antenna(ax, 1.3, 12.6); ax.text(1.3, 13.6, T["fm"], ha="center", va="bottom", fontsize=8.6, color=NAVY)
L(ax, [(3.4, 11.6), (3.4, 12.6)], NAVY, 1.8); antenna(ax, 3.4, 12.6); ax.text(3.9, 13.6, T["am"], ha="left", va="bottom", fontsize=8.6, color=NAVY)
# ESP32
EX0, EX1 = 9.0, 13.6
box(ax, EX0, 3.6, EX1 - EX0, 8.0, "#263238", T["esp"])
Yl = {"3V3": 9.9, "GND": 9.2, "GPIO 21 (SDA)": 8.5, "GPIO 22 (SCL)": 7.8, "GPIO 25 (RST)": 7.1}
for n, y in Yl.items(): pin(ax, EX0, y, n, "l")
pin(ax, EX0, 4.4, "GPIO 34 (ADC)", "l")
Yr = {"3V3": 9.9, "GND": 9.2, "GPIO 21": 8.5, "GPIO 22": 7.8, "GPIO 32": 6.3, "GPIO 33": 5.6, "GPIO 27": 4.9, "GND ": 4.2}
for n, y in Yr.items(): pin(ax, EX1, y, n.strip(), "r")
# fils Si4732 - ESP32
for (n, y), k in zip(Ysi.items(), ("v33", "gnd", "sda", "scl", "rst")): L(ax, [(4.6, y), (EX0, y)], C[k], 2.6)
# découplage
for x in (5.6, 6.2):
    cap_v(ax, x, 9.9, 9.2, pol=(x == 5.6)); dot(ax, x, 9.9, C["v33"]); dot(ax, x, 9.2, C["gnd"])
ax.text(6.5, 10.15, T["dec"], ha="center", va="bottom", fontsize=7.8, color=GREY)
# rappels I2C
for x, y in ((7.3, 8.5), (8.0, 7.8)):
    res_v(ax, x, 9.9, y, C["v33"]); dot(ax, x, 9.9, C["v33"]); dot(ax, x, y, C["sda"] if y == 8.5 else C["scl"])
ax.text(6.7, 6.75, T["pu"], ha="center", va="top", fontsize=7.6, color=GREY)
# OLED
OX = 17.8
box(ax, OX, 7.3, 4.9, 3.4, "#0D47A1", T["oled"], fs=10.5)
for n, y, k in (("VCC", 9.9, "v33"), ("GND", 9.2, "gnd"), ("SDA", 8.5, "sda"), ("SCL", 7.8, "scl")):
    pin(ax, OX, y, n, "l"); L(ax, [(EX1, y), (OX, y)], C[k], 2.6)
# encodeur
box(ax, OX, 3.6, 4.9, 3.3, "#455A64", T["enc"], fs=10.5)
for n, y, k in (("A", 6.3, "a"), ("B", 5.6, "b"), ("BTN", 4.9, "btn"), ("GND", 4.2, "gnd")):
    pin(ax, OX, y, n, "l"); L(ax, [(EX1, y), (OX, y)], C[k], 2.6)
ax.text(OX + 2.45, 3.45, T["opt"], ha="center", va="top", fontsize=7.6, color=GREY)
# audio
AY = 1.2
ax.add_patch(FancyBboxPatch((0.4, 0.3), 4.2, 2.0, boxstyle="round,pad=0.02,rounding_size=0.12", fc="#E3EAF2", ec="#9FB3C8", lw=1.4, zorder=1))
ax.text(2.5, 0.85, T["amp"], ha="center", va="center", fontsize=10, fontweight="bold", color=NAVY)
for n, x in (("IN L", 1.6), ("IN R", 3.2)): ax.text(x, 2.1, n, ha="center", va="top", fontsize=8.0, color=NAVY)
for x in (1.6, 3.2): cap_v(ax, x, 5.2, 2.3, C["aud"]);
ax.text(2.4, 3.75, T["cap"] + " ×2", ha="center", va="center", fontsize=8.2, color=C["aud"])
L(ax, [(4.6, 1.3), (5.4, 1.3)], INK, 1.6)
ax.add_patch(Rectangle((5.4, 1.0), 0.32, 0.6, fc="white", ec=INK, lw=1.4, zorder=4)); ax.add_patch(Polygon([(5.72, 1.0), (6.15, 0.6), (6.15, 2.0), (5.72, 1.6)], closed=True, fc="white", ec=INK, lw=1.4, zorder=4))
ax.text(6.4, 1.3, T["hp"], ha="left", va="center", fontsize=8.4, color=INK)
ax.text(0.5, 2.55, T["vbat"] + " →", ha="left", va="bottom", fontsize=7.6, color=C["bat"])
# mesure batterie
L(ax, [(EX0, 4.4), (6.9, 4.4)], C["bat"], 2.2)
ax.text(6.8, 4.4, T["bat"], ha="right", va="center", fontsize=7.8, color=C["bat"])
# alimentation
ax.add_patch(FancyBboxPatch((EX0, 0.4), EX1 - EX0, 1.5, boxstyle="round,pad=0.02,rounding_size=0.12", fc="#FFF3E0", ec="#E0B26A", lw=1.2))
ax.text((EX0 + EX1) / 2, 1.15, T["alim"], ha="center", va="center", fontsize=8.8, color=NAVY)
L(ax, [((EX0 + EX1) / 2, 1.9), ((EX0 + EX1) / 2, 3.6)], C["v33"], 2.4)
fig.savefig(DIR + "/esp_cablage.png", facecolor="white", bbox_inches="tight", pad_inches=0.08); plt.close(fig)

# =====================================================================  2. alimentation et audio
fig, ax = plt.subplots(figsize=(11.6, 4.6), dpi=200); ax.set_xlim(0, 23.2); ax.set_ylim(0, 9.2); ax.axis("off")
TOP, BOT = 6.4, 2.2
# cellule
L(ax, [(1.2, TOP), (1.2, 4.6)], C["v33"], 2.2); L(ax, [(1.2, 3.9), (1.2, BOT)], INK, 2.2)
L(ax, [(0.75, 4.6), (1.65, 4.6)], INK, 2.0); L(ax, [(0.95, 4.35), (1.45, 4.35)], INK, 3.6)
L(ax, [(0.75, 4.1), (1.65, 4.1)], INK, 2.0); L(ax, [(0.95, 3.85), (1.45, 3.85)], INK, 3.6)
ax.text(1.85, 4.9, "+", fontsize=10, color=C["v33"]); ax.text(0.4, 4.25, T["a_lipo"], ha="right", va="center", fontsize=8.4, color=INK)
# TP4056
box(ax, 2.6, 2.0, 3.4, 5.9, "#37474F", T["a_tp"], fs=9.5)
for n, y in (("B+", TOP), ("B−", BOT)): pin(ax, 2.6, y, n, "l")
for n, y in (("OUT+", TOP), ("OUT−", BOT)): pin(ax, 6.0, y, n, "r")
L(ax, [(1.2, TOP), (2.6, TOP)], C["v33"], 2.2); L(ax, [(1.2, BOT), (2.6, BOT)], INK, 2.2)
ax.add_patch(Rectangle((3.85, 1.55), 0.9, 0.45, fc="#B0BEC5", ec=INK, lw=1.0)); ax.text(4.3, 1.45, T["a_usb"], ha="center", va="top", fontsize=7.6, color=GREY)
# interrupteur
L(ax, [(6.0, TOP), (7.0, TOP)], C["v33"], 2.2); dot(ax, 7.0, TOP); dot(ax, 8.0, TOP); L(ax, [(7.0, TOP), (7.9, TOP + 0.5)], INK, 2.0)
ax.text(7.5, TOP + 0.75, T["a_sw"], ha="center", va="bottom", fontsize=8, color=GREY)
L(ax, [(8.0, TOP), (12.0, TOP)], C["v33"], 2.2); ax.text(9.0, TOP + 0.15, "VBAT", ha="center", va="bottom", fontsize=8.6, color=C["bat"], fontweight="bold")
L(ax, [(6.0, BOT), (19.0, BOT)], INK, 2.2)
# diviseur de mesure
dot(ax, 9.4, TOP); res_v(ax, 9.4, TOP, 4.3, C["bat"]); res_v(ax, 9.4, 4.3, BOT, C["bat"]); dot(ax, 9.4, BOT)
dot(ax, 9.4, 4.3, C["bat"]); L(ax, [(9.4, 4.3), (10.9, 4.3)], C["bat"], 1.8); dot(ax, 10.1, 4.3, C["bat"]); cap_v(ax, 10.1, 4.3, BOT); dot(ax, 10.1, BOT)
ax.text(9.25, 5.35, "100 k", ha="right", va="center", fontsize=7.8, color=GREY); ax.text(9.25, 3.25, "100 k", ha="right", va="center", fontsize=7.8, color=GREY)
ax.text(10.3, 3.25, "100 nF", ha="left", va="center", fontsize=7.8, color=GREY)
ax.text(10.95, 4.3, "→", ha="left", va="center", fontsize=9, color=C["bat"]); ax.text(10.3, 4.6, T["a_div"], ha="left", va="bottom", fontsize=7.8, color=C["bat"])
# régulateur
box(ax, 13.4, 4.6, 3.8, 3.3, "#5D4037", "", fs=9)
ax.text(15.3, 6.25, T["a_reg"], ha="center", va="center", fontsize=7.8, color="white", fontweight="bold", linespacing=1.1)
pin(ax, 13.4, TOP, T["a_in"], "l"); pin(ax, 17.2, TOP, T["a_out"], "r"); ax.add_patch(Circle((15.3, 4.6), 0.07, fc="white", ec=INK, zorder=4)); ax.text(15.3, 4.8, T["a_gnd"], ha="center", fontsize=8, color="white")
L(ax, [(12.0, TOP), (13.4, TOP)], C["v33"], 2.2); L(ax, [(15.3, 4.6), (15.3, BOT)], INK, 2.0); dot(ax, 15.3, BOT)
dot(ax, 12.7, TOP); cap_v(ax, 12.7, TOP, BOT, pol=True); dot(ax, 12.7, BOT); ax.text(12.5, 4.0, T["a_c"], ha="right", fontsize=7.8, color=GREY)
L(ax, [(17.2, TOP), (19.0, TOP)], C["v33"], 2.4); dot(ax, 18.0, TOP); cap_v(ax, 18.0, TOP, BOT, pol=True); dot(ax, 18.0, BOT); ax.text(18.25, 4.0, T["a_c"], ha="left", fontsize=7.8, color=GREY)
ax.text(18.4, TOP + 0.15, "3V3", ha="center", va="bottom", fontsize=8.6, color=C["v33"], fontweight="bold")
ax.text(19.15, TOP, T["a_33"], ha="left", va="center", fontsize=8.2, color=INK)
# vers ampli
L(ax, [(12.0, TOP), (12.0, 8.3), (19.0, 8.3)], C["bat"], 2.0); dot(ax, 12.0, TOP, C["bat"]); ax.text(19.15, 8.3, T["a_pam"], ha="left", va="center", fontsize=8.2, color=INK)
ax.text(19.15, BOT, "GND", ha="left", va="center", fontsize=8.2, color=INK)
ax.text(0.2, 0.5, T["a_note"], ha="left", va="center", fontsize=8.6, color=NAVY, style="italic")
fig.savefig(DIR + "/esp_alim.png", facecolor="white", bbox_inches="tight", pad_inches=0.08); plt.close(fig)
print("ok", DIR)
