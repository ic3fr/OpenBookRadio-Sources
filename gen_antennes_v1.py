# -*- coding: utf-8 -*-
"""Essai : carte des principales stations de référence (signaux horaires, VOLMET, radiodiffusion, météo, sondes, balises)."""
import sys, numpy as np
src = open("gen_iaru.py", encoding="utf8").read()
src = src[:src.index("W, H = 15.0")]
sys.argv = ["x", "imgs/_tmp.png"]
exec(src)
import matplotlib.pyplot as plt, matplotlib.patheffects as pe
from matplotlib.patches import Polygon
from matplotlib.lines import Line2D

W, H = 15.0, 15.0 * 142 / 360
SH = 1.9
fig = plt.figure(figsize=(W, H + SH), dpi=150)
ax = fig.add_axes([0, SH / (H + SH), 1, H / (H + SH)])
ax.set_xlim(-180, 180); ax.set_ylim(-58, 84); ax.set_aspect("equal", adjustable="box")
ax.set_facecolor("#F1F5F9")
for s in ax.spines.values(): s.set_visible(False)
ax.set_xticks([]); ax.set_yticks([])
for x in range(-180, 181, 30): ax.plot([x, x], [-58, 84], color="#DDE5EE", lw=0.5, zorder=1)
for y in range(-60, 81, 30): ax.plot([-180, 180], [y, y], color="#DDE5EE", lw=0.5, zorder=1)
LAND = "#C9D1DA"
def land(p): ax.add_patch(Polygon(p, closed=True, fc=LAND, ec="white", lw=0.5, zorder=3))
land(EUR); ax.add_patch(Polygon(BLACK, closed=True, fc="#F1F5F9", ec="white", lw=0.4, zorder=4)); ax.add_patch(Polygon(CASPIAN, closed=True, fc="#F1F5F9", ec="white", lw=0.4, zorder=4))
for p in (AFR, NAM, SAM, AUS): land(p)
for r, polys in ISL.items():
    for p in polys: land(p)

RED, ORG, BLU, PUR, GRN, TEAL, GRY = "#D32F2F", "#F57C00", "#1565C0", "#7B1FA2", "#2E7D32", "#00838F", "#37474F"

def circle(lon, lat, km=1500, n=90):
    R = 6371.0; d = km / R; la, lo = np.radians(lat), np.radians(lon)
    br = np.linspace(0, 2 * np.pi, n)
    la2 = np.arcsin(np.sin(la) * np.cos(d) + np.cos(la) * np.sin(d) * np.cos(br))
    lo2 = lo + np.arctan2(np.sin(br) * np.sin(d) * np.cos(la), np.cos(d) - np.sin(la) * np.sin(la2))
    return np.degrees(lo2), np.degrees(la2)

def ring(lon, lat, km=1500):
    xs, ys = circle(lon, lat, km)
    xs = ((xs + 180) % 360) - 180
    for sl, sa in split_dateline(xs, ys):
        if len(sl) > 2:
            ax.plot(sl, sa, color=RED, lw=1.0, alpha=0.55, zorder=5)
            if max(sl) - min(sl) < 180:
                ax.add_patch(Polygon(list(zip(sl, sa)), closed=True, fc=RED, ec="none", alpha=0.10, zorder=4))

LF = [(9.0, 50.0), (2.2, 47.2), (-3.3, 54.9), (-105.0, 40.7), (140.85, 37.4), (130.2, 33.5), (115.8, 34.5)]
for lo, la in LF: ring(lo, la)
for lo, la in LF: ax.scatter(lo, la, s=95, c=RED, ec="white", lw=1.0, zorder=7)
HF = [(-105.0, 40.7), (-159.8, 22.0)]
ax.scatter(*zip(*HF), s=120, c=ORG, marker="D", ec="white", lw=1.0, zorder=8)
VOL = [(-8.9, 52.7), (-54.6, 48.9), (-73.0, 40.8), (50.6, 26.2), (114.2, 22.3), (175.3, -40.3)]
ax.scatter(*zip(*VOL), s=130, c=BLU, marker="^", ec="white", lw=1.0, zorder=8)
BC = [(-2.7, 52.3), (12.9, 52.6), (-80.9, 27.2), (103.7, 1.4), (120.2, 23.0)]
ax.scatter(*zip(*BC), s=100, c=PUR, marker="s", ec="white", lw=1.0, zorder=8)
FAX = [(-0.4, 51.6), (9.8, 53.7), (-122.9, 38.1), (-89.9, 29.9), (139.7, 35.7), (146.3, -26.4)]
ax.scatter(*zip(*FAX), s=190, c=GRN, marker="*", ec="white", lw=0.8, zorder=8)
GEO = [(-75.2, 0), (-137.0, 0), (0.0, 0), (45.5, 0), (140.7, 0)]
ax.scatter(*zip(*GEO), s=110, fc="white", ec=GRN, lw=2.2, marker="o", zorder=8)
SON = [(2.0, 48.8), (-4.4, 48.4), (6.9, 46.8), (7.3, 49.7), (14.1, 52.2), (-97.4, 35.2), (-75.5, 37.9), (-117.1, 32.9), (151.2, -33.9), (140.1, 36.1), (114.2, 22.3), (-1.0, 12.0)]
ax.scatter(*zip(*SON), s=34, c=TEAL, ec="white", lw=0.6, zorder=8)
MCC = [(1.4, 43.6), (-76.9, 38.8), (-75.7, 45.4), (145.1, -37.7), (77.6, 13.0), (-47.9, -15.8), (37.6, 55.8), (139.7, 35.7)]
ax.scatter(*zip(*MCC), s=120, c=GRY, marker="P", ec="white", lw=0.8, zorder=8)

halo = [pe.withStroke(linewidth=3, foreground="white")]
def note(txt, lo, la, tx, ty, ha="left", col="#222222"):
    ax.annotate(txt, xy=(lo, la), xytext=(tx, ty), fontsize=13, color=col, ha=ha, va="center", zorder=10, fontweight="bold",
                arrowprops=dict(arrowstyle="-", color="#555555", lw=0.8, shrinkA=2, shrinkB=3), path_effects=halo)
note("MSF", -3.3, 54.9, -30, 72, "right"); note("ALS162", 2.2, 47.2, -40, 38, "right")
note("DCF77", 9.0, 50.0, 25, 66)
note("WWVB, WWV", -105.0, 40.7, -128, 56, "right"); note("WWVH", -159.8, 22.0, -150, 6, "left")
note("JJY", 140.85, 37.4, 158, 52, "left"); note("BPC", 115.8, 34.5, 100, 52, "right")

leg = [
    Line2D([], [], marker="o", color="w", mfc=RED, mec="white", ms=12, label="Signaux horaires LF (cercle : portée d'environ 1500 km)"),
    Line2D([], [], marker="D", color="w", mfc=ORG, mec="white", ms=11, label="Signaux horaires HF (WWV, WWVH)"),
    Line2D([], [], marker="^", color="w", mfc=BLU, mec="white", ms=13, label="VOLMET HF (météo pour l'aviation)"),
    Line2D([], [], marker="s", color="w", mfc=PUR, mec="white", ms=11, label="Radiodiffusion HF (exemples)"),
    Line2D([], [], marker="*", color="w", mfc=GRN, mec="white", ms=16, label="Radiofax météo"),
    Line2D([], [], marker="o", color="w", mfc="white", mec=GRN, mew=2, ms=11, label="Satellites météo géostationnaires"),
    Line2D([], [], marker="o", color="w", mfc=TEAL, mec="white", ms=8, label="Lancement de radiosondes (exemples)"),
    Line2D([], [], marker="P", color="w", mfc=GRY, mec="white", ms=12, label="Centres de contrôle de balises 406 MHz"),
]
lg = fig.legend(handles=leg, loc="lower center", ncol=2, bbox_to_anchor=(0.5, 0.01), fontsize=14, frameon=False, labelspacing=0.7, columnspacing=2.5, handletextpad=0.6)
fig.savefig("imgs/antennes_monde.png", dpi=150, facecolor="white")
print("ok")
