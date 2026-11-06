import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
fig,ax=plt.subplots(figsize=(13,6.4),dpi=170); ax.set_xlim(-2,128); ax.set_ylim(0,62); ax.axis("off")
NAVY="#12305A"; 
def box(x,y,w,h,t,fc="#E8EEF7",ec=NAVY,fs=7.5,b=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.2,rounding_size=1",fc=fc,ec=ec,lw=1.3))
    ax.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=fs,color=NAVY,fontweight="bold" if b else "normal")
def arr(x1,y1,x2,y2):
    ax.annotate("",xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle="-|>",color=NAVY,lw=1.2))
ax.add_patch(FancyBboxPatch((14,6),70,50,boxstyle="round,pad=0.3,rounding_size=2",fc="#F7F9FC",ec=NAVY,lw=2))
ax.text(49,53,"BK4829 (Beken) : schéma fonctionnel simplifié",ha="center",fontsize=11,fontweight="bold",color=NAVY)
# RX
ax.text(16,47.5,"RÉCEPTION",fontsize=8,color="#2E7D32",fontweight="bold")
box(16,38,11,7,"LNA\nAGC"); box(31,38,11,7,"Mélangeur"); box(46,38,11,7,"Filtre FI\nCAN"); box(61,38,11,7,"Démodulateur\nFM / AM")
box(74,38,9,7,"Audio\nfiltres")
for a,b in [(27,31),(42,46),(57,61),(72,74)]: arr(a,41.5,b,41.5)
# TX
ax.text(16,31.5,"ÉMISSION",fontsize=8,color="#C62828",fontweight="bold")
box(16,22,11,7,"Micro\ncompresseur"); box(31,22,11,7,"Modulateur\nFM"); box(46,22,11,7,"Pilote\nde PA")
for a,b in [(27,31),(42,46)]: arr(a,25.5,b,25.5)
# commun
box(61,9,11,8,"Synthé\nPLL + VCO",fc="#FFF3E0"); box(74,9,9,8,"Tons CTCSS,\nDCS, DTMF,\nFSK",fc="#FFF3E0",fs=6.5)
box(16,9,14.5,8,"Interface série\n(commande MCU)",fc="#E3F2E7"); box(32,9,13,8,"RSSI, bruit\nsquelch, VOX",fc="#E3F2E7"); box(47,9,11,8,"Horloge\n(quartz)",fc="#E3F2E7")
# externes
box(0,38,11,7,"Antenne\nRX",fc="white"); arr(11,41.5,16,41.5)
box(0,22,11,7,"Micro",fc="white"); arr(11,25.5,16,25.5)
box(98,38,24,7,"Haut-parleur\n(ampli audio)",fc="white"); arr(83,41.5,98,41.5)
box(98,22,24,7,"Ampli de puissance\n(hors puce) + antenne",fc="white"); arr(57,25.5,98,25.5); 
ax.plot([57,57],[25.5,19.2],color=NAVY,lw=0); 
box(98,9,24,8,"Microcontrôleur\nPY32F071",fc="white"); arr(98,13,84.2,13)
ax.text(55,2.5,"Schéma simplifié établi d'après les fonctions connues de la puce, pas le schéma du constructeur.",ha="center",fontsize=7.5,style="italic",color="#555")
fig.savefig("imgs/bk4829_diagram.png",bbox_inches="tight",facecolor="white")
