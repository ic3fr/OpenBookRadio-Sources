# Schéma original : câble de programmation double jack (type Kenwood K1) avec module USB-série 3,3 V. Dessiné pour le guide.
import sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyBboxPatch, Circle
LANG = sys.argv[1] if len(sys.argv) > 1 else "fr"; OUT = sys.argv[2]
T = {"fr": dict(mod="Module USB-série\n3,3 V", usb="USB vers\nl'ordinateur", jump="cavalier\nsur 3,3 V",
                p35="jack 3,5 mm", p25="jack 2,5 mm", tip="pointe", ring="bague", sl="manchon",
                nc="ne pas relier", to="données vers la radio", fr_="données de la radio", g="masse",
                note="Les deux jacks sont tenues côte à côte, comme sur un câble Kenwood. Contacts libres : rien de soudé."),
     "en": dict(mod="USB-serial module\n3.3 V", usb="USB to the\ncomputer", jump="jumper\non 3.3 V",
                p35="3.5 mm plug", p25="2.5 mm plug", tip="tip", ring="ring", sl="sleeve",
                nc="leave unconnected", to="data to the radio", fr_="data from the radio", g="ground",
                note="The two plugs sit side by side, as on a Kenwood cable. Free contacts: nothing soldered.")}[LANG]
INK = "#2A213F"; BLUE = "#1A5FB4"; GREEN = "#2E7D32"; GREY = "#8A8A8A"; MET = "#C9C9C9"
fig, ax = plt.subplots(figsize=(10, 5.0), dpi=200); ax.set_xlim(-0.3, 20); ax.set_ylim(0, 10.4); ax.axis("off")
def L(pts, c=INK, w=2.0): ax.plot([p[0] for p in pts], [p[1] for p in pts], color=c, lw=w, solid_capstyle="round", solid_joinstyle="round")
# module
ax.add_patch(FancyBboxPatch((0.6, 2.4), 4.2, 5.6, boxstyle="round,pad=0.1", fc="#EEF3FA", ec=INK, lw=1.6))
ax.text(2.7, 7.3, T["mod"], ha="center", va="center", fontsize=10, fontweight="bold", color=INK)
ax.add_patch(Rectangle((0.0, 4.6), 0.7, 1.2, fc=MET, ec=INK, lw=1.2)); ax.text(0.35, 1.9, T["usb"], ha="center", va="top", fontsize=7.5, color=GREY); L([(0.35,4.6),(0.35,2.0)],GREY,1.0)
pins = [("3V3", 6.2), ("VCC", 5.5), ("TXD", 4.8), ("RXD", 4.1), ("GND", 3.4)]
Y = {}
for n, y in pins:
    ax.add_patch(Circle((4.8, y), 0.13, fc="white", ec=INK, lw=1.2)); ax.text(4.45, y, n, ha="right", va="center", fontsize=9, family="monospace", color=INK if n in ("TXD", "RXD", "GND") else GREY)
    Y[n] = y
ax.text(2.0, 2.85, T["jump"], ha="center", va="center", fontsize=7.5, color=GREY)
# plugs
def plug(x0, y, length, dia, lab):
    h = dia
    ax.add_patch(Rectangle((x0 - 2.2, y - h * 0.9), 2.2, h * 1.8, fc="#3B3B48", ec=INK, lw=1.2))
    ax.text(x0 - 1.1, y + h * 1.25, lab, ha="center", fontsize=9, fontweight="bold", color=INK)
    segs = [(0, 0.48, "sl"), (0.48, 0.56, None), (0.56, 0.74, "ring"), (0.74, 0.80, None), (0.80, 0.94, "tip")]
    pos = {}
    for a, b, k in segs:
        xa, xb = x0 + a * length, x0 + b * length
        ax.add_patch(Rectangle((xa, y - h / 2), xb - xa, h, fc=MET if k else INK, ec=INK, lw=1.0))
        if k: pos[k] = (xa + xb) / 2
        if k == "sl": pos["slw"] = xa + 0.25 * (xb - xa)
    xt = x0 + 0.94 * length
    ax.add_patch(Polygon([[xt, y - h / 2], [xt, y + h / 2], [x0 + length, y]], closed=True, fc=MET, ec=INK, lw=1.0))
    pos["tip"] = xt
    return pos
y35, y25 = 7.6, 2.6
p35 = plug(10.0, y35, 7.2, 0.9, T["p35"]); p25 = plug(10.0, y25, 6.0, 0.7, T["p25"])
for p, y, d in ((p35, y35, 0.9), (p25, y25, 0.7)):
    for k in ("sl", "ring", "tip"):
        ax.text(p[k], y - d / 2 - 0.45, T[k] if k != "sl" else T["sl"], ha="center", va="top", fontsize=7.5, color=INK)
# wires
L([(4.93, Y["TXD"]), (6.6, Y["TXD"]), (6.6, 9.3), (p35["slw"], 9.3), (p35["slw"], y35 + 0.45)], BLUE)
ax.text(8.0, 9.55, "TXD → " + T["to"], fontsize=8.5, color=BLUE)
L([(4.93, Y["RXD"]), (7.4, Y["RXD"]), (7.4, 4.0), (p25["ring"], 4.0), (p25["ring"], y25 + 0.35)], GREEN)
ax.text(p25["ring"] + 0.25, 4.15, "RXD ← " + T["fr_"], fontsize=8.5, color=GREEN)
L([(4.93, Y["GND"]), (6.0, Y["GND"]), (6.0, 1.0), (p25["slw"], 1.0), (p25["slw"], y25 - 0.35)], INK)
ax.text(6.2, 0.55, "GND → " + T["g"], fontsize=8.5, color=INK)
# not connected marks
for p, y, d, ks in ((p35, y35, 0.9, ("ring", "tip")), (p25, y25, 0.7, ("tip",))):
    for k in ks:
        ax.text(p[k], y + d / 2 + 0.2, "×", ha="center", va="bottom", fontsize=13, color="#C62828")
ax.text(17.6, 8.4, "× " + T["nc"], fontsize=8, color="#C62828")
plt.savefig(OUT, bbox_inches="tight", facecolor="white"); print("ok", OUT)
