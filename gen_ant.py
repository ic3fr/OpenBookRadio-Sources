import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch
import numpy as np
BG="#F6F9FC"; NAVY="#0B2A4A"; OR="#E8590C"; BL="#2F6DB5"; GR="#555555"
OUT="imgs/"
def fig(w=7.8,h=3.6):
    f=plt.figure(figsize=(w,h),dpi=200,facecolor=BG)
    a=f.add_axes([0,0,1,1]);a.set_xlim(0,100);a.set_ylim(0,100*h/w);a.axis("off")
    a.set_aspect("equal")
    a.add_patch(Rectangle((0.3,0.3),99.4,100*h/w-0.6,fill=False,ec="#C9D3DE",lw=1))
    return f,a
def dim(a,x1,y1,x2,y2,txt,off=(0,2),fs=7.5,col=GR,ha="center"):
    a.annotate("",xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle="<->",color=col,lw=0.8))
    a.text((x1+x2)/2+off[0],(y1+y2)/2+off[1],txt,fontsize=fs,color=NAVY,ha=ha,va="center",fontweight="bold")
def T(a,x,y,t,fs=7.5,col=NAVY,ha="center",w="normal"):
    a.text(x,y,t,fontsize=fs,color=col,ha=ha,va="center",fontweight=w)
def feed(a,x,y,r=1.1): a.add_patch(Circle((x,y),r,color=OR,zorder=5))

# A: V-dipole (plan view)
f,a=fig(7.8,3.4)
T(a,50,41,"Dipôle en V (vue de dessus, à l'horizontale)",9,w="bold")
cx,cy=50,20
L=30
ang=np.deg2rad(60)  # each arm 60 deg from vertical => 120 deg total
for s in (-1,1):
    ex,ey=cx+s*L*np.sin(ang),cy+L*np.cos(ang)
    a.plot([cx,ex],[cy,ey],color="black",lw=3,solid_capstyle="round")
    a.plot([ex],[ey],"o",color=BL,ms=4)
a.plot([cx,cx],[cy,8],color=GR,lw=2.5)
feed(a,cx,cy)
T(a,cx+2.5,10.5,"vers le câble coaxial 50 Ω\n(boucle de 5 spires Ø 15 cm = balun)",7,ha="left")
T(a,cx-31,38,"brin A\n= λ/4 × 0,95",7.5,ha="center")
T(a,cx+31,38,"brin B\n= λ/4 × 0,95",7.5,ha="center")
a.annotate("",xy=(cx-8,cy+7.5),xytext=(cx+8,cy+7.5),arrowprops=dict(arrowstyle="-",color=GR,lw=0.5))
T(a,cx,cy+10.5,"120°",8,w="bold")
T(a,cx+3.5,cy-1.7,"point d'alimentation\n(âme sur un brin, tresse sur l'autre)",6.6,ha="left",col=OR)
T(a,50,2.2,"Exemple 137,5 MHz (météo satellite) : brins de 52 cm. Montage sur un support isolant (tube PVC), à l'horizontale, vue dégagée.",6.8,col=GR)
f.savefig(OUT+"ant_vdipole.png",facecolor=BG);plt.close(f)

# B: ground plane
f,a=fig(7.8,4.2)
T(a,50,51,"Verticale quart d'onde (ground plane)",9,w="bold")
cx,cb=32,17
a.plot([cx,cx],[cb,cb+22],color="black",lw=4,solid_capstyle="butt")
feed(a,cx,cb)
for s in (-1,1):
    a.plot([cx,cx+s*14],[cb,cb-12],color=GR,lw=2.2)
a.add_patch(Rectangle((cx-1.5,cb-7),3,5.5,fc="#999999",ec=NAVY,lw=.8,zorder=4))
a.plot([cx,cx],[cb-7,6.5],color=GR,lw=2.5)
T(a,cx,3.5,"embase SMA / BNC / SO-239, puis coaxial 50 Ω",6.8,col=GR)
dim(a,cx+5,cb,cx+5,cb+22,"",ha="left")
T(a,cx+7,cb+11,"λ/4 × 0,95",8,ha="left",w="bold")
T(a,3,cb-8,"4 radiaux inclinés\nà 45° vers le bas, λ/4",7.2,ha="left")
T(a,cx,cb+25,"brin vertical (fil rigide, tige ou tube)",7,col=GR)
T(a,cx-2.5,cb+3.5,"âme",6.6,ha="right",col=OR)
# right notes
T(a,58,44,"Réglages",8,ha="left",w="bold")
for i,t in enumerate(["• 36 Ω d'impédance : le ROS reste bon (1,5 à 2) avec un 50 Ω",
                       "• Radiaux à 45° vers le bas : impédance plus proche de 50 Ω",
                       "• Radiaux à 90° (horizontaux) : 36 Ω, ROS ≈ 1,4",
                       "• Coupe le brin 3 à 5 % long, puis raccourcis par petites étapes",
                       "• Brin fixé à l'âme, radiaux soudés à la masse de l'embase",
                       "• Plus l'antenne est haute et dégagée, mieux c'est"]):
    T(a,58,39.5-i*4.6,t,6.6,ha="left",col=NAVY)
f.savefig(OUT+"ant_gp.png",facecolor=BG);plt.close(f)

# C: J-pole
f,a=fig(7.8,5.6)
T(a,50,69,"Antenne J-pole (VHF 137 à 162 MHz), en tube cuivre ou fil",9,w="bold")
x1,x2=30,34   # radiator line x1? radiator at x2, stub at x1
yb,ys,yt=12,12+16,12+48
a.plot([x2,x2],[yb,yt],color="black",lw=4,solid_capstyle="butt")
a.plot([x1,x1],[yb,ys],color="black",lw=4,solid_capstyle="butt")
a.plot([x1,x2],[yb,yb],color="black",lw=4,solid_capstyle="round")
# feed tap
yf=yb+4.5
feed(a,x1,yf);a.plot([x2,x2],[yf,yf],'o',color=OR,ms=4)
a.plot([x1-6,x1],[yf,yf],color=GR,lw=1.2);a.plot([x2,x2+6],[yf,yf],color=GR,lw=1.2)
a.plot([x1-6, x1-6],[yf, yf-9], color=GR, lw=2.5)
T(a,x1-8,yf-7,"coaxial 50 Ω\nvers la radio",6.8,ha="right")
T(a,x1-10,yf+3.2,"tresse",6.5,col=OR,ha="right")
T(a,x2+8,yf+3.2,"âme",6.5,col=OR,ha="left")
dim(a,x1-3,yb,x1-3,ys,"",ha="right")
T(a,x1-5,(yb+ys)/2+6,"stub λ/4\n× 0,95",7.5,ha="right",w="bold")
dim(a,x2+4,ys,x2+4,yt,"",ha="left")
T(a,x2+6,(ys+yt)/2,"radiateur λ/2\n× 0,95",7.5,ha="left",w="bold")
dim(a,x1-16,yb,x1-16,yt,"",ha="right")
T(a,x1-18,(yb+yt)/2,"hauteur totale\n3λ/4 × 0,95",7.5,ha="right",w="bold")
dim(a,x1,yb-3,x2,yb-3,"",ha="center")
T(a,(x1+x2)/2+9,yb-5.5,"espacement ≈ λ/55",7,w="bold")
T(a,x2,yt+3,"extrémité libre",6.6,col=GR)
T(a,x1,yb+0.2,"",6)
T(a,(x1+x2)/2+0.0,yb+10,"",6)
T(a,16,1.2,"",6)
# right notes
T(a,58,60,"Principe et conseils",8,ha="left",w="bold")
for i,t in enumerate(["• Le stub λ/4 court-circuité adapte le radiateur λ/2 : pas de radiaux",
 "• Prise du câble à 3 à 6 cm du bas (VHF) : fais-la glisser pour",
 "   avoir le ROS le plus bas, puis soude",
 "• Tube cuivre Ø 12 à 15 mm, ou ruban 450 Ω (version « slim »)",
 "• Les deux branches restent parallèles, à distance constante",
 "• Fixe l'ensemble en haut d'un mât PVC (pas de métal près)",
 "• Gain ≈ 2 à 3 dBi, vertical, bonne en VHF marine et AIS",
 "• Coupe le haut 3 % long, puis raccourcis (ROS minimum)"]):
    T(a,58,55-i*4.6,t,6.5,ha="left")
f.savefig(OUT+"ant_jpole.png",facecolor=BG);plt.close(f)

# D: EFHW
f,a=fig(7.8,3.4)
T(a,50,39,"Fil demi-onde alimenté par le bout (EFHW), multi-bande HF",9,w="bold")
a.plot([14,92],[24,29],color="black",lw=2)
a.plot([92],[29],"s",color=BL,ms=5)
T(a,92,33.2,"isolateur, puis cordon\nvers un support (arbre, mât)",6.7,ha="right",col=GR)
a.add_patch(Rectangle((8,20),7,7,fc="#FFFFFF",ec=NAVY,lw=1.2))
T(a,11.5,23.5,"unun\n49:1",6.4,w="bold")
a.plot([11.5,11.5],[20,12],color=GR,lw=2)
T(a,11.5,9.2,"coaxial 50 Ω\nvers la radio",6.7,col=NAVY)
a.plot([8,0.8],[22,14],color=OR,lw=1.3)
T(a,2.5,10.5,"contrepoids\n2 à 3 m",6.6,ha="left",col=OR)
dim(a,15,19,91,24,"fil de λ/2 × 0,95",off=(0,-2.7),fs=8)
T(a,58,5.5,"Exemple : 40 m (7,1 MHz) = 20 m de fil ; fonctionne aussi sur 20 m et 10 m (harmoniques)",7,col=GR)
T(a,58,1.5,"unun : noyau FT140-43 ou FT240-43, enroulement 2 spires / 14 spires (rapport 7 : 1 en spires = 49 : 1 en impédance)",6.4,col=GR)
f.savefig(OUT+"ant_efhw.png",facecolor=BG);plt.close(f)
