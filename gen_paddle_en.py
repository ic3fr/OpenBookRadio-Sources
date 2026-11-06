# -*- coding: utf-8 -*-
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch, Circle, Polygon, FancyArrowPatch
OL="#827717"; INK="#1B1F23"; GR="#8A949E"; RED="#C62828"; BLU="#1565C0"; GRN="#2E7D32"; BR="#B08D3C"; PCB="#3E7D4A"; WOOD="#C8A06A"
def fig(w,h):
    f=plt.figure(figsize=(w*0.6,h*0.6),dpi=300); a=f.add_axes([0,0,1,1]); a.set_xlim(0,w*10); a.set_ylim(0,h*10); a.set_aspect("equal"); a.axis("off"); return f,a
def T(a,x,y,s,fs=9,c=INK,ha="left",va="center",b=False): a.text(x,y,s,fontsize=fs,color=c,ha=ha,va=va,fontweight="bold" if b else "normal")
def R(a,x,y,w,h,fc,ec=INK,lw=1,z=2): a.add_patch(Rectangle((x,y),w,h,fc=fc,ec=ec,lw=lw,zorder=z))
def L(a,xs,ys,c=INK,lw=1.2,z=3,ls="-"): a.plot(xs,ys,color=c,lw=lw,zorder=z,ls=ls,solid_capstyle="round")
def lab(a,x,y,tx,ty,s,ha="left",fs=8.5,c=INK):
    a.annotate(s,xy=(x,y),xytext=(tx,ty),fontsize=fs,color=c,ha=ha,va="center",arrowprops=dict(arrowstyle="-",color=GR,lw=0.8,shrinkA=1,shrinkB=1),zorder=6)

# ---------- 1. schéma de câblage
f,a=fig(15,6.4)
def box(x,y,w,h,txt,c,fs=9.5,fc="white"):
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=1.2",fc=fc,ec=c,lw=1.6,zorder=3)); T(a,x+w/2,y+h/2,txt,fs,c=c,ha="center",b=True)
T(a,17,60,"Radio's USB-C socket",10,b=True,ha="center"); T(a,75,60,"3.5 mm stereo jack plug",10,b=True,ha="center"); T(a,122,60,"Paddle",10,b=True,ha="center")
rows=[("D+",50,GRN,"tip","dit contact"),("D−",38,BLU,"ring","dah contact"),("GND",8,INK,"sleeve","common lever")]
for n,y,c,j,p in rows:
    box(5,y-3.5,24,7,n,c); box(62,y-3.5,26,7,j,c)
    L(a,[29,62],[y,y],c,2.4)
    L(a,[88,104],[y,y],c,2.4)
# interrupteurs
for y,c in [(50,GRN),(38,BLU)]:
    L(a,[104,112],[y,y],c,2.4); a.add_patch(Circle((112,y),1.1,fc="white",ec=c,lw=1.6,zorder=4)); L(a,[112,121],[y,y+5],c,2.2); a.add_patch(Circle((124,y),1.1,fc="white",ec=c,lw=1.6,zorder=4)); L(a,[125,140],[y,y],INK,2.4)
    L(a,[140,140],[y,8],INK,2.4)
L(a,[88,140],[8,8],INK,2.4)
T(a,122,27,"a contact closes onto the common\nwhen the lever is pressed",8.2,c=GR,ha="center")
for y,t in [(50,"dit"),(38,"dah")]: T(a,113,y-6.2,t,9,ha="center",b=True)
box(5,24,24,6,"VBUS",GR,fs=9); box(5,16,24,6,"CC",GR,fs=9)
T(a,33,27,"VBUS, CC, shield:",8.5,c=RED,b=True); T(a,33,22,"not connected, insulate them",8.5,c=RED,b=True)
T(a,100,20,"Mono plug (tip + sleeve):\nusable in STRAIGHT mode only",8.5,c=INK,ha="center")
f.savefig("imgs_en_new/paddle_cablage.png",facecolor="white"); plt.close(f)

# ---------- 2. paddle en circuit imprimé (d'après Giangrandi)
f,a=fig(15,6.2)
T(a,38,60.5,"Front view (cross-section)",9.5,b=True,ha="center"); T(a,118,60.5,"Top view",9.5,b=True,ha="center")
R(a,5,8,66,3.5,PCB,lw=1); R(a,5,2,66,6,"#D5D9DE",lw=1)           # base PCB + plaque
R(a,22,11.5,32,9,"#F2EFE4",lw=1)
R(a,22,20.5,5,32,PCB); R(a,49,20.5,5,32,PCB)
R(a,35.5,11.5,5,40,"#E4C76B",lw=1,z=4)
R(a,27,45.5,8,2.2,"#9AA3AC",lw=0.8); R(a,41,45.5,8,2.2,"#9AA3AC",lw=0.8)
a.annotate("",xy=(35.5,50),xytext=(35,50),arrowprops=dict(arrowstyle="-"))
lab(a,24.5,52,2,55.5,"paddle: FR-4 1.6 mm",fs=8.3)
lab(a,31,46.6,2,38,"M3 × 14 cone-point\nscrew (contact)",fs=8.3)
lab(a,40.5,30,58,44,"M3 × 20 standoff (common)",fs=8.3)
lab(a,54,16,58,34,"POM block",fs=8.3)
lab(a,60,5,62,22,"base + weighted plate",fs=8.3)
lab(a,35.2,47.1,58,52,"gap 0.5 to 0.7 mm",fs=8.3,c=RED)
a.annotate("",xy=(35.4,47.1),xytext=(35,47.1),arrowprops=dict(arrowstyle="<->",color=RED,lw=1.2))
# dessus
R(a,95,8,50,40,"#E8ECF0",lw=1.2); T(a,120,3.5,"50 × 125 × 40 mm overall · 188 g",8.5,c=GR,ha="center")
R(a,106,10,6,36,PCB); R(a,128,10,6,36,PCB); R(a,115,28,10,4,"#E4C76B",lw=1)
R(a,113,36,14,6,"#F2EFE4",lw=1); T(a,120,39,"POM",7.5,ha="center")
a.add_patch(Circle((120,15),3,fc="#DADFE5",ec=INK,lw=1)); T(a,120,9.5,"jack socket",8,ha="center")
T(a,109,50.5,"dit",9,b=True,ha="center",c=GRN); T(a,131,50.5,"dah",9,b=True,ha="center",c=BLU)
T(a,100,26,"left\npaddle\n→ tip",8,ha="center",c=GRN); T(a,141,26,"right\npaddle\n→ ring",8,ha="center",c=BLU)
f.savefig("imgs_en_new/paddle_pcb.png",facecolor="white"); plt.close(f)

# ---------- 3. paddle laiton (d'après WK8G/2)
f,a=fig(15,5.6)
T(a,35,53,"Top view",9.5,b=True,ha="center"); T(a,108,53,"Side view",9.5,b=True,ha="center")
R(a,10,6,50,40,WOOD,lw=1.2); T(a,35,2.5,"oak base: 38 mm square, 12.7 mm thick",8.3,c=GR,ha="center")
for x,c in ((24,GRN),(40,BLU)):
    a.add_patch(Polygon([[x-1.2,10],[x+1.2,10],[x+1.2,44],[x-1.2,44]],fc=BR,ec=INK,lw=1,zorder=4))
    a.add_patch(Circle((x,18),1.6,fc="#E4C76B",ec=INK,lw=1,zorder=5))
    R(a,x-1.6,44,3.2,5,"#454E57",lw=0.8,z=5)
R(a,30,26,4,4,"#9AA3AC",lw=0.8,z=5)
lab(a,24,34,64,42,"arm: 4.8 mm brass bar, 50 mm long",fs=8.3)
lab(a,24,18,64,18,"pivot: 4-40 bolt (≈ M3)",fs=8.3)
lab(a,32,28,64,30,"contact screw filed to a point",fs=8.3)
lab(a,40,46.5,64,48,"plastic finger piece",fs=8.3)
R(a,108,6,40,6,WOOD,lw=1.2); R(a,112,12,3,16,BR); R(a,112,28,32,3.5,BR); R(a,142,31.5,6,4,"#454E57")
a.add_patch(Circle((113.5,22),1.8,fc="#E4C76B",ec=INK,lw=1,zorder=5)); R(a,128,12,3,10,"#9AA3AC")
L(a,[130,130],[22,28],RED,1.2); T(a,134,22,"spring:\npen clip",8,c=RED)
f.savefig("imgs_en_new/paddle_laiton.png",facecolor="white"); plt.close(f)

# ---------- 4. paddle imprimé 3D magnétique (d'après EA7HVO)
f,a=fig(15,6.0)
T(a,40,57,"Top view",9.5,b=True,ha="center"); T(a,127,57,"Exploded lever (side)",9.5,b=True,ha="center")
R(a,8,6,64,42,"#E8ECF0",lw=1.2)
for x,c,n in ((26,GRN,"dit"),(54,BLU,"dah")):
    R(a,x-3,14,6,30,"#7FB6E8"); a.add_patch(Circle((x,18),1.8,fc="#454E57",ec=INK,zorder=5)); a.add_patch(Circle((x,40),1.8,fc="#9AA3AC",ec=INK,zorder=5)); T(a,x,49.5,n,9,b=True,ha="center",c=c)
for x in (21,31,49,59): R(a,x-1.2,27,2.4,2.4,"#7A1FA2",lw=0.6,z=5)
lab(a,21,28,8,53,"5 × 2 mm magnets (same polarity)",fs=8.3)
lab(a,26,40,76,46,"M3 thumb screw",fs=8.3)
lab(a,26,18,76,30,"MR117ZZ bearing",fs=8.3)
R(a,28,3,24,3,"#D5D9DE"); T(a,40,0.8,"weighted base, 19.5 mm high",8,c=GR,ha="center")
# éclaté
R(a,108,22,4,20,"#7FB6E8"); a.add_patch(Circle((110,40),1.6,fc="#454E57",ec=INK,zorder=5))
R(a,116,24,3,16,"#7A1FA2"); R(a,122,24,3,16,"#7A1FA2")
R(a,126,18,20,6,"#9AA3AC"); T(a,136,13.5,"M3 × 10 (contact)",8,ha="center")
T(a,111,18,"paddle",8,ha="center"); T(a,120,46,"2 magnets",8,ha="center")
f.savefig("imgs_en_new/paddle_3d.png",facecolor="white"); plt.close(f)

# ---------- 5. manipulateur droit miniature (lames de relais, d'après PY2OHH)
f,a=fig(15,4.8)
T(a,40,44,"Side view",9.5,b=True,ha="center")
R(a,8,6,64,4,"#D5D9DE",lw=1.2); R(a,12,10,12,3,PCB); R(a,12,13,12,1,"#B87333",ec="#B87333",lw=0.5)
R(a,56,10,12,3,PCB); R(a,56,13,12,1,"#B87333",ec="#B87333",lw=0.5)
L(a,[14,14,44],[14,19,19],"#9AA3AC",2.4); L(a,[66,66,44],[14,24,24],"#9AA3AC",2.4)
a.add_patch(Circle((44,25.5),3.2,fc="#C5D9F0",ec=INK,lw=1,zorder=5))
a.add_patch(Circle((44,20.5),1.1,fc=INK)); 
lab(a,14,16,2,32,"telephone relay contact blade",fs=8.3)
lab(a,44,28,60,36,"clothing button (key)",fs=8.3)
lab(a,18,11.5,2,42,"glued strip of PCB",fs=8.3)
lab(a,40,8,76,2.5,"aluminium plate",fs=8.3)
T(a,112,36,"Only two solder joints:",9,b=True,ha="center"); T(a,112,30,"one blade to the tip, the other to the sleeve.",8.5,ha="center")
T(a,112,22,"Length: just over 3 cm.",8.5,ha="center",c=GR); T(a,112,16,"A mono plug is enough: STRAIGHT mode.",8.5,ha="center",c=GR)
f.savefig("imgs_en_new/paddle_relais.png",facecolor="white"); plt.close(f)
print("ok")

# ---------- 6. interface audio : clé -> oscillateur -> prise micro (sans l'app)
f,a=fig(15,7.0)
def bx(x,y,w,h,txt,c=INK,fs=8.6,fc="white"):
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=1.0",fc=fc,ec=c,lw=1.5,zorder=3)); T(a,x+w/2,y+h/2,txt,fs,c=c,ha="center",b=True)
def ar(x0,y0,x1,y1,c=INK,lw=1.8): a.annotate("",xy=(x1,y1),xytext=(x0,y0),arrowprops=dict(arrowstyle="-|>",color=c,lw=lw,shrinkA=0,shrinkB=0),zorder=2)
# rangée A : alimentation
bx(42,58,24,9,"4.5 V battery\n(3 × AAA)",INK); bx(14,58,22,9,"Straight key\n(contact K)",GRN,fc="#EAF5EC")
ar(42,62.5,36,62.5)
T(a,72,62.5,"Contact K switches the power on:\nnothing draws current when the key is up.",8.2,c=GR,ha="left")
L(a,[25,25],[58,51],INK,2); L(a,[25,8],[51,51],INK,2); L(a,[8,8],[51,11.5],INK,2); ar(8,11.5,14,11.5)
T(a,10,54,"switched +V",8.2,ha="left")
# rangée B : tonalité
y=37; h=9
bx(14,y,26,h,"TLC555\n≈ 700 Hz",BLU,fc="#EAF1FB"); ar(25,51,25,y+h,INK)
bx(46,y,16,h,"C2\n100 nF",BLU,fs=8.2); bx(68,y,16,h,"R3\n10 kΩ",BLU,fs=8.2); bx(90,y,22,h,"P2 220 Ω\ntrimmer",BLU,fs=8.2); bx(118,y,14,h,"C3\n1 µF",BLU,fs=8.2); bx(138,y,10,h,"MIC",BLU,fs=8.2)
for x0,x1 in [(40,46),(62,68),(84,90),(112,118),(132,138)]: ar(x0,y+4.5,x1,y+4.5,BLU)
T(a,138,33,"3.5 mm\nplug ring",7.8,c=BLU,ha="left")
T(a,14,30,"R1 1 kΩ · R2 4.7 kΩ + 10 kΩ trimmer · C1 100 nF · C5 10 nF (pin 5).  f ≈ 1.44 / ((R1 + 2·R2) · C1)",8.2,c=BLU,ha="left")
T(a,14,26,"P2: one end to ground, the wiper goes to C3 (output level about 0 to 100 mV).",8.2,c=BLU,ha="left")
# rangée C : PTT
y=7
bx(14,y,22,9,"R5\n4.7 kΩ",GRN,fs=8.2); bx(44,y-2,40,13,"Q1: 2N3904 or BC547\nC4 22 µF + R6 47 kΩ (hold ≈ 0.5 s)",GRN,fs=8.2,fc="#EAF5EC"); bx(92,y,24,9,"PTT (3.5 mm\nplug sleeve)",GRN,fs=8.2)
ar(36,y+4.5,44,y+4.5,GRN); ar(84,y+4.5,92,y+4.5,GRN)
T(a,122,y+4.5,"Q1 emitter and circuit\nground: 2.5 mm\nplug sleeve",8,c=INK,ha="left")
f.savefig("imgs_en_new/paddle_audio.png",facecolor="white"); plt.close(f)
