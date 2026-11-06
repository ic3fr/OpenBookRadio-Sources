import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, FancyArrowPatch, Ellipse, Arc
import numpy as np
BG="#F6F9FC"; NAVY="#0B2A4A"; OR="#E8590C"; BL="#2F6DB5"; GR="#6B7785"; GN="#2E9E5B"; LG="#C9D3DE"; RD="#C0392B"
OUT="imgs/"
def fig(w=7.8,h=3.6):
    f=plt.figure(figsize=(w,h),dpi=200,facecolor=BG)
    a=f.add_axes([0,0,1,1]);a.set_xlim(0,100);a.set_ylim(0,100*h/w);a.axis("off");a.set_aspect("equal")
    a.add_patch(Rectangle((0.3,0.3),99.4,100*h/w-0.6,fill=False,ec=LG,lw=1))
    return f,a
def T(a,x,y,t,fs=7.5,col=NAVY,ha="center",w="normal",va="center"):
    return a.text(x,y,t,fontsize=fs,color=col,ha=ha,va=va,fontweight=w,linespacing=1.25)
def L(a,xs,ys,c="black",lw=1.6,ls="-",z=2): a.plot(xs,ys,color=c,lw=lw,ls=ls,zorder=z,solid_capstyle="round")
def arr(a,p,q,c=RD,lw=1.4,z=4): a.add_patch(FancyArrowPatch(p,q,arrowstyle="-|>",mutation_scale=8,color=c,lw=lw,zorder=z,shrinkA=0,shrinkB=0))
def coil(a,x0,y,n,w=3.2,h=2.2,c=NAVY,lw=1.4):
    for i in range(n):
        a.add_patch(Arc((x0+i*w*0.55,y),w,h,theta1=0,theta2=180,color=c,lw=lw,zorder=3))
def dot(a,x,y,c=OR,r=.9): a.add_patch(Circle((x,y),r,color=c,zorder=5))
def box(a,x,y,w,h,txt,fc="white",ec=NAVY,fs=7,tc=NAVY):
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.2,rounding_size=1",fc=fc,ec=ec,lw=1,zorder=2)); T(a,x+w/2,y+h/2,txt,fs,col=tc,w="bold")

# A. pourquoi un balun
f,a=fig(7.8,4.2)
T(a,50,50.5,"Pourquoi un balun ? Le dipôle est symétrique, le coaxial ne l'est pas",9,w="bold")
for ox,title,choke in ((0,"Sans balun",False),(50,"Avec balun ou choke",True)):
    T(a,ox+25,45,title,8,w="bold",col=(RD if not choke else GN))
    cx,cy=ox+25,30
    L(a,[cx-18,cx-1.2],[cy,cy],lw=3); L(a,[cx+1.2,cx+18],[cy,cy],lw=3)
    dot(a,cx,cy,r=1.3); T(a,cx,cy+3,"alimentation",6.3,col=OR)
    # coax going down
    L(a,[cx,cx],[cy-1,6],c="#555",lw=3.2); L(a,[cx,cx],[cy-1,6],c="white",lw=1.0,z=3)
    # dipole currents
    arr(a,(cx-15,cy+2),(cx-4,cy+2),c=BL); arr(a,(cx+15,cy+2),(cx+4,cy+2),c=BL)
    T(a,cx-10,cy+5,"courants du dipôle",6,col=BL)
    if not choke:
        for yy in (22,16,10): arr(a,(cx+2.6,yy+4),(cx+2.6,yy),c=RD)
        T(a,cx+5,17,"courant parasite\nsur la tresse\n(mode commun)",6.3,col=RD,ha="left")
        T(a,cx,3,"le coax rayonne : diagramme déformé, bruit, ROS qui bouge",6.3,col=GR)
    else:
        coil(a,cx-5,20,8,w=2.6,h=3.4,c=GN,lw=1.8)
        T(a,cx+11,20.5,"balun 1:1\n(choke)",6.5,col=GN,ha="left",w="bold")
        for yy in (14,9): a.plot([cx+2.6],[yy],marker="x",color=RD,ms=4)
        T(a,cx,3,"la tresse n'est plus parcourue : le dipôle seul rayonne",6.3,col=GR)
f.savefig(OUT+"balun_why.png",facecolor=BG);plt.close(f)

# B. choke de coax
f,a=fig(7.8,3.4)
T(a,50,38.5,"Balun 1:1 simple : un choke de coaxial",9,w="bold")
# air coil
T(a,22,34,"A. Boucle de coaxial",7.5,w="bold")
for i in range(5):
    a.add_patch(Ellipse((15+i*2.6,20),10,13,fc="none",ec="#555",lw=2.4,zorder=3))
L(a,[2,10],[20,20],c="#555",lw=2.4); T(a,6,24,"vers\nl'antenne",6.2,col=GR)
L(a,[26,38],[26.5,26.5],c="#555",lw=2.4); T(a,36,29.5,"vers la radio",6.2,col=GR)
T(a,25,7,"5 à 10 spires de Ø 15 cm\n(ruban adhésif pour tenir)",6.5,col=GR)
# ferrite beads
T(a,73,34,"B. Perles de ferrite sur le coaxial",7.5,w="bold")
L(a,[50,96],[20,20],c="#555",lw=3)
for x in range(58,90,6): a.add_patch(Rectangle((x,16),4.5,8,fc="#3a3a3a",ec=NAVY,lw=1,zorder=4))
T(a,73,12,"6 à 10 perles (mélange 31 ou 43)\nenfilées, côté antenne",6.5,col=GR)
T(a,50,3,"Plus la fréquence monte, moins il faut de matière : en VHF, quelques spires suffisent",6.3,col=GR)
f.savefig(OUT+"balun_choke.png",facecolor=BG);plt.close(f)

# C. 4:1 Guanella
f,a=fig(7.8,4.3)
T(a,50,50,"Balun 4:1 (Guanella) : 50 Ω asymétriques vers 200 Ω symétriques",9,w="bold")
T(a,10,22,"entrée\ncoax\n50 Ω",7,col=OR,w="bold")
# input node
L(a,[18,26],[24,24]); L(a,[18,26],[24,24]); 
dot(a,26,24); 
L(a,[26,26],[24,34]); L(a,[26,26],[24,14])
# two lines
box(a,34,31,24,6,"ligne 1 : 1:1  (100 Ω)",fc="#EAF2FB",ec=BL,fs=6.5)
box(a,34,11,24,6,"ligne 2 : 1:1  (100 Ω)",fc="#EAF2FB",ec=BL,fs=6.5)
L(a,[26,34],[34,34]); L(a,[26,34],[14,14])
T(a,30,27.5,"entrées en\nparallèle",6,col=GR)
L(a,[58,70],[34,34]); L(a,[58,70],[14,14])
dot(a,70,34); dot(a,70,14)
L(a,[70,70],[34,26]); L(a,[70,70],[14,22])
box(a,66,22,8,4,"",fc="white",ec=GR)
T(a,70,24,"série",6,col=GR)
L(a,[74,90],[24,24]) if False else None
L(a,[70,86],[34,34],c=BL,lw=2); L(a,[70,86],[14,14],c=BL,lw=2)
T(a,92,34,"borne A",6.5,ha="left",col=NAVY,w="bold"); T(a,92,14,"borne B",6.5,ha="left",col=NAVY,w="bold")
a.annotate("",xy=(88,16),xytext=(88,32),arrowprops=dict(arrowstyle="<->",color=OR,lw=1))
T(a,95,24,"200 Ω",7,col=OR,w="bold",ha="left")
T(a,50,3.5,"Sorties en série : les tensions s'additionnent. Utile pour un dipôle replié (≈ 288 Ω) ou une antenne à 200 Ω.\nEnroulement usuel : paire torsadée ou coax sur tore FT140-43, 8 à 10 spires (à contrôler).",6.3,col=GR)
f.savefig(OUT+"balun_41.png",facecolor=BG);plt.close(f)

# D. 49:1 EFHW
f,a=fig(7.8,4.6)
T(a,50,54,"Transformateur 49:1 (unun) pour fil demi-onde alimenté par le bout",9,w="bold")
cx,cy=50,27
# toroid
a.add_patch(Circle((cx,cy),12,fc="#8a6a4a",ec=NAVY,lw=1.5,zorder=2)); a.add_patch(Circle((cx,cy),6.5,fc=BG,ec=NAVY,lw=1.5,zorder=3))
T(a,cx,cy,"tore\nFT240-43\nou FT140-43",6.3,col=NAVY,w="bold").set_zorder(6)
# primary 2 turns (left)
for k,dy in enumerate((-4,3)):
    a.add_patch(Arc((cx-9.5,cy+dy),5,5,theta1=90,theta2=270,color=BL,lw=2.2,zorder=5))
# secondary 14 turns (right)
for k in range(14):
    ang=np.deg2rad(-70+k*10)
    r=9.2; x=cx+r*np.cos(ang)+3*np.cos(ang)*0; y=cy+r*np.sin(ang)
    a.plot([cx+6.5*np.cos(ang),cx+12.6*np.cos(ang)],[cy+6.5*np.sin(ang),cy+12.6*np.sin(ang)],color=OR,lw=1.5,zorder=5)
T(a,cx-20,cy+9,"primaire\n2 spires",7,col=BL,w="bold",ha="center")
T(a,cx+22,cy+13,"secondaire\n14 spires",7,col=OR,w="bold",ha="center")
# coax in
L(a,[4,cx-12],[cy+2,cy+2],c="#555",lw=3); L(a,[4,cx-12],[cy+2,cy+2],c="white",lw=0.9,z=3)
T(a,9,cy+7,"coax 50 Ω",6.5,col=GR); T(a,9,cy-3,"âme / tresse",6,col=GR)
# output wire
L(a,[cx+12.5,96],[cy+9,cy+9],c=OR,lw=2.2); T(a,84,cy+13,"fil rayonnant λ/2 × 0,95\n(≈ 2500 Ω au bout)",6.5,col=OR)
L(a,[cx+8,cx+8],[cy-12,10],c="#555",lw=2); L(a,[cx+8,96],[10,10],c="#555",lw=2,ls="--")
T(a,84,6.5,"contrepoids 2 à 3 m (ou tresse du coax)",6.3,col=GR)
# ratio
box(a,6,6,32,9,"rapport de spires 14 : 2 = 7\nimpédance ×7² = 49",fc="#FFF3E0",ec=OR,fs=6.8,tc=NAVY)
T(a,50,1.8,"Valeurs de construction usuelles à confronter à un schéma de fabricant. Souvent un petit condensateur (100 à 200 pF) en sortie est ajouté et réglé.",6,col=GR)
f.savefig(OUT+"balun_491.png",facecolor=BG);plt.close(f)
print("ok")
