# -*- coding: utf-8 -*-
"""Illustrations de la fiche « Analyseur de spectre (F + 5) » : écran schématique et principe du balayage."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch
INK="#2A213F"; BG="#DCD6E3"; GR="#5F6B76"; RED="#C62828"; BLU="#1A5FB4"
rng=np.random.default_rng(4)
# ---------- 1. écran schématique annoté
f=plt.figure(figsize=(9.6,4.4),dpi=300); a=f.add_axes([0,0,1,1]); a.set_xlim(0,200); a.set_ylim(0,92); a.axis("off")
X0,Y0,W,H=40,12,120,64
a.add_patch(Rectangle((X0-3,Y0-3),W+6,H+6,fc="#3B3F45",ec="none",zorder=1))
a.add_patch(Rectangle((X0,Y0),W,H,fc=BG,ec="none",zorder=2))
a.text(X0+2,Y0+H-6,"A:NORM>",family="DejaVu Sans Mono",fontsize=8.5,color=INK,zorder=4)
a.text(X0+W/2,Y0+H-6,"435.000",family="DejaVu Sans Mono",fontsize=10,color=INK,ha="center",fontweight="bold",zorder=4)
a.text(X0+W-2,Y0+H-6,"12.5k",family="DejaVu Sans Mono",fontsize=8,color=INK,ha="right",zorder=4)
n=64; xs=np.linspace(X0+3,X0+W-3,n); bw=(W-6)/n*0.8
noise=8+rng.random(n)*4
noise[18:21]+= [10,26,12]; noise[44:46]+=[30,14]
for x,h in zip(xs,noise): a.add_patch(Rectangle((x-bw/2,Y0+9),bw,h,fc=INK,ec="none",zorder=3))
trig=Y0+9+20; a.plot([X0+2,X0+W-2],[trig,trig],ls=(0,(2,2)),color=INK,lw=0.9,zorder=4)
a.text(X0+2,Y0+3,"433.400",family="DejaVu Sans Mono",fontsize=7.5,color=INK,zorder=4)
a.text(X0+W-2,Y0+3,"436.600",family="DejaVu Sans Mono",fontsize=7.5,color=INK,ha="right",zorder=4)
a.text(X0+W/2,Y0+3,"100k",family="DejaVu Sans Mono",fontsize=7.5,color=INK,ha="center",zorder=4)
def note(txt,xy,xt,ha="left",c=BLU):
    a.annotate(txt,xy=xy,xytext=xt,fontsize=8.2,color=c,ha=ha,va="center",arrowprops=dict(arrowstyle="-",color=c,lw=0.8))
note("Mode de déclenchement\nAUTO (A:) ou MANUEL (M),\n> ou < : sens du balayage",(X0+10,Y0+H-5),(2,84))
note("Fréquence centrale\n(celle du VFO à l'ouverture)",(X0+W/2,Y0+H-3),(100,88),ha="center")
note("Largeur du récepteur\n(touche 6)",(X0+W-8,Y0+H-5),(198,84),ha="right")
note("Seuil de déclenchement\n(* / F, ligne pointillée)",(X0+W-4,trig),(198,46),ha="right",c=RED)
note("Signal : la barre dépasse\nle seuil, la radio s'arrête\net écoute",(xs[19],Y0+9+noise[19]),(2,52))
note("Bruit de fond",(xs[30],Y0+9+noise[30]),(2,28))
note("Limites de la fenêtre\n(UP / DOWN la déplace)",(X0+8,Y0+4),(2,6))
note("Pas entre les barres\n(touches 1 / 7)",(X0+W/2+6,Y0+4),(198,6),ha="right")
f.savefig("imgs/spectre_f5_ecran.png",facecolor="white"); plt.close(f)
# ---------- 2. principe : un seul récepteur qui saute de fréquence en fréquence
f=plt.figure(figsize=(9.6,2.6),dpi=300); a=f.add_axes([0.06,0.2,0.9,0.65])
fr=np.arange(12); lvl=6+rng.random(12)*3; lvl[4]=22; lvl[9]=15
for i,(x,l) in enumerate(zip(fr,lvl)):
    a.bar(x,l,width=0.6,color=INK if l<20 else RED)
    a.text(x,-3.2,f"t{i+1}",ha="center",fontsize=7.5,color=GR)
a.axhline(18,ls="--",color=RED,lw=0.9); a.text(11.6,19,"seuil",color=RED,fontsize=8,ha="right")
a.annotate("",xy=(11.4,27),xytext=(-0.4,27),arrowprops=dict(arrowstyle="-|>",color=BLU,lw=1.3))
a.text(5.5,29,"le récepteur règle une fréquence, mesure le RSSI, passe à la suivante… puis recommence (sens alterné)",ha="center",fontsize=8,color=BLU)
a.text(4,24,"signal capté",ha="center",fontsize=7.5,color=RED)
a.text(11.8,-6.5,"t10 : signal bref, vu seulement si la radio passe à ce moment-là",ha="right",fontsize=7.4,color=GR,transform=a.transData)
a.set_ylim(-8,33); a.set_xlim(-0.8,11.8); a.axis("off")
a.text(-0.8,-6.5,"fréquence →  (une barre = une fréquence mesurée à son tour : t1, t2, t3…)",fontsize=7.8,color=INK,transform=a.transData)
f.savefig("imgs/spectre_f5_principe.png",facecolor="white"); plt.close(f)
print("ok")
