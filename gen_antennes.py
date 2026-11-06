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
SH = 1.75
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
HF = [(-105.0, 40.7), (-159.8, 22.0), (-75.75, 45.3), (37.6, 56.7)]
ax.scatter(*zip(*HF), s=120, c=ORG, marker="D", ec="white", lw=1.0, zorder=8)
VOL = [(-8.9, 52.7), (139.8, 35.6), (114.2, 22.3), (174.8, -36.9)]
ax.scatter(*zip(*VOL), s=130, c=BLU, marker="^", ec="white", lw=1.0, zorder=8)
FAX = [(-0.4, 51.6), (9.8, 53.7), (139.7, 35.7), (-70.9, 42.3), (-122.9, 38.1), (-89.9, 29.9), (-152.5, 57.8)]
ax.scatter(*zip(*FAX), s=190, c=GRN, marker="*", ec="white", lw=0.8, zorder=8)
GEO = [(-75.2, 0), (-137.0, 0), (0.0, 0), (45.5, 0), (140.7, 0)]
ax.scatter(*zip(*GEO), s=110, fc="white", ec=GRN, lw=2.2, marker="o", zorder=8)

halo = [pe.withStroke(linewidth=3, foreground="white")]
def note(txt, lo, la, tx, ty, ha="left", col="#222222", fs=9.5):
    ax.annotate(txt, xy=(lo, la), xytext=(tx, ty), fontsize=fs, color=col, ha=ha, va="center", zorder=10, linespacing=1.15,
                arrowprops=dict(arrowstyle="-", color="#555555", lw=0.7, shrinkA=2, shrinkB=3), path_effects=halo)
# signaux horair
SON = [("Trappes",2.0,48.8,3,38,"left"),("Brest",-4.4,48.4,-5,38,"right"),("Payerne",6.9,46.8,22,38,"left"),("Bordeaux",-0.7,44.8,7,31,"left"),("Nîmes",4.4,43.8,4,17,"center"),("Ajaccio",8.8,41.9,18,22,"left"),
 ("Idar-Oberstein",7.3,49.7,40,44,"left"),("Lindenberg",14.1,52.2,40,50,"left"),
 ("Norman",-97.4,35.2,-100,22,"center"),("Wallops",-75.5,37.9,-68,31,"left"),("San Diego",-117.1,32.9,-135,27,"right"),
 ("Tateno",140.1,36.1,178,38,"right"),("Sydney",151.2,-33.9,178,-28,"right"),("Ouagadougou",-1.0,12.0,-20,6,"right")]
ax.scatter([p[1] for p in SON], [p[2] for p in SON], s=40, c=TEAL, ec="white", lw=0.7, zorder=8)
for n,lo,la,tx,ty,ha in SON: note(n, lo, la, tx, ty, ha, TEAL, fs=8.5)
# signaux horaires LF
note("MSF\n60 kHz", -3.3, 54.9, -25, 70, "right", RED)
note("ALS162\n162 kHz", 2.2, 47.2, -2, 22, "right", RED)
note("DCF77\n77,5 kHz", 9.0, 50.0, 30, 66, "left", RED)
note("WWVB\n60 kHz", -105.0, 40.7, -125, 66, "right", RED)
note("JJY\n40 / 60 kHz", 140.85, 37.4, 178, 62, "right", RED)
note("BPC\n68,5 kHz", 115.8, 34.5, 95, 46, "right", RED)
# signaux horaires HF
note("WWV\n2,5 · 5 · 10 · 15 · 20 MHz", -105.0, 40.7, -178, 54, "left", ORG)
note("WWVH\n2,5 · 5 · 10 · 15 MHz", -159.8, 22.0, -178, 10, "left", ORG)
note("CHU\n3330 · 7850 · 14670 kHz", -75.75, 45.3, -125, 77, "left", ORG)
note("RWM\n4996 · 9996 · 14996 kHz", 37.6, 56.7, 62, 60, "left", ORG)
# VOLMET
note("Shannon VOLMET\n3413 · 5505 · 8957 · 13264 kHz", -8.9, 52.7, -30, 53, "right", BLU)
note("Tokyo VOLMET\n8828 kHz", 139.8, 35.6, 178, 46, "right", BLU)
note("Hong Kong VOLMET\n8828 kHz", 114.2, 22.3, 170, 12, "right", BLU)
note("Auckland VOLMET\n8828 kHz", 174.8, -36.9, 170, -50, "right", BLU)
# radiofax
note("GYA\n2618 · 4610 · 8040 kHz", -0.4, 51.6, -30, 41, "right", GRN)
note("DDH Pinneberg\n3855 · 7880 · 13882 kHz", 9.8, 53.7, 22, 76, "left", GRN)
note("JMH\n3622 · 7795 · 13988 kHz", 139.7, 35.7, 178, 30, "right", GRN)
note("NMF Boston\n4235 · 6340 · 9110 kHz", -70.9, 42.3, -30, 18, "right", GRN)
note("NMC\n4346 · 8682 · 12786 kHz", -122.9, 38.1, -178, 36, "left", GRN)
note("NMG\n4317 · 8503 · 12789 kHz", -89.9, 29.9, -120, 8, "left", GRN)
note("NOJ\n2054 · 4298 · 8459 kHz", -152.5, 57.8, -178, 72, "left", GRN)
# satellites
note("GOES Ouest 137°O\n1694,1 MHz", -137.0, 0, -165, -18, "left", GRN)
note("GOES Est 75°O\n1694,1 MHz", -75.2, 0, -62, -22, "left", GRN)
note("Meteosat 0°\nbande L 1,69 GHz", 0.0, 0, -12, -26, "right", GRN)
note("Meteosat 45,5°E\nbande L 1,69 GHz", 45.5, 0, 62, -20, "left", GRN)
note("Himawari 140,7°E\nbande L 1,69 GHz", 140.7, 0, 178, -14, "right", GRN)

# balises NCDXF / IARU (projet IBP, fiche 26 bis) : 18 balises, positions approximatives
IBP = [("4U1UN", -73.97, 40.75), ("VE8AT", -85.9, 79.99), ("W6WX", -121.9, 37.16), ("KH6RS", -156.25, 20.75), ("ZL6B", 175.6, -41.06),
       ("VK6RBP", 116.05, -32.1), ("JA2IGY", 136.8, 34.46), ("RR9O", 82.9, 54.98), ("VR2B", 114.15, 22.27), ("4S7B", 79.87, 6.9),
       ("ZS6DN", 28.27, -25.9), ("5Z4B", 36.8, -1.3), ("4X6TU", 34.8, 32.06), ("OH2B", 24.8, 60.3), ("CS3B", -16.9, 32.8),
       ("LU4AA", -58.4, -34.6), ("OA4B", -77.0, -12.1), ("YV5B", -66.85, 10.4)]
OFF = {"VR2B", "YV5B"}
LOFF = {"CS3B": (-30, 4), "ZL6B": (-34, -10), "W6WX": (-34, 3)}
for cs, lo, la in IBP:
    ax.scatter(lo, la, s=62, marker="s", fc=(PUR if cs not in OFF else "white"), ec=PUR, lw=1.3, zorder=9)
    ax.annotate(cs, (lo, la), xytext=LOFF.get(cs, (4, -9)), textcoords="offset points", fontsize=7.2, color=PUR, fontweight="bold", zorder=10, path_effects=halo)

leg = [
    Line2D([], [], marker="o", color="w", mfc=RED, mec="white", ms=11, label="Signaux horaires LF (cercle : portée d'environ 1500 km)"),
    Line2D([], [], marker="D", color="w", mfc=ORG, mec="white", ms=10, label="Signaux horaires HF"),
    Line2D([], [], marker="^", color="w", mfc=BLU, mec="white", ms=12, label="VOLMET HF (météo pour l'aviation)"),
    Line2D([], [], marker="*", color="w", mfc=GRN, mec="white", ms=15, label="Radiofax météo (3 premières fréquences)"),
    Line2D([], [], marker="o", color="w", mfc=TEAL, mec="white", ms=8, label="Sites de lancement de radiosondes (400-406 MHz)"),
    Line2D([], [], marker="o", color="w", mfc="white", mec=GRN, mew=2, ms=10, label="Satellites météo géostationnaires"),
    Line2D([], [], marker="s", color="w", mfc=PUR, mec=PUR, ms=9, label="Balises du projet IBP (NCDXF / IARU) : 14,100 · 18,110 · 21,150 · 24,930 · 28,200 MHz (blanc : arrêtée)"),
]
lg = fig.legend(handles=leg, loc="lower center", ncol=2, bbox_to_anchor=(0.5, 0.01), fontsize=12, frameon=False, labelspacing=0.6, columnspacing=2.5, handletextpad=0.6)
fig.savefig("imgs/antennes_monde_v2.png", dpi=150, facecolor="white")
print("ok")
