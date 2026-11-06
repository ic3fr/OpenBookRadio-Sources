import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch
import numpy as np
BG="#F6F9FC"; NAVY="#0B2A4A"; OR="#E8590C"; BL="#2F6DB5"; GR="#555555"
OUT="imgs_en/"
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
T(a,50,41,"V dipole (top view, mounted horizontally)",9,w="bold")
cx,cy=50,20
L=30
ang=np.deg2rad(60)  # each arm 60 deg from vertical => 120 deg total
for s in (-1,1):
    ex,ey=cx+s*L*np.sin(ang),cy+L*np.cos(ang)
    a.plot([cx,ex],[cy,ey],color="black",lw=3,solid_capstyle="round")
    a.plot([ex],[ey],"o",color=BL,ms=4)
a.plot([cx,cx],[cy,8],color=GR,lw=2.5)
feed(a,cx,cy)
T(a,cx+2.5,10.5,"to the 50 Ω coax\n(5 turns of Ø 15 cm = choke balun)",7,ha="left")
T(a,cx-31,38,"element A\n= λ/4 × 0.95",7.5,ha="center")
T(a,cx+31,38,"element B\n= λ/4 × 0.95",7.5,ha="center")
a.annotate("",xy=(cx-8,cy+7.5),xytext=(cx+8,cy+7.5),arrowprops=dict(arrowstyle="-",color=GR,lw=0.5))
T(a,cx,cy+10.5,"120°",8,w="bold")
T(a,cx+3.5,cy-1.7,"feed point\n(centre conductor to one element, shield to the other)",6.6,ha="left",col=OR)
T(a,50,2.2,"Example 137.5 MHz (weather satellites): 52 cm elements. Mount on an insulating support (PVC tube), horizontal, clear sky view.",6.8,col=GR)
f.savefig(OUT+"ant_vdipole.png",facecolor=BG);plt.close(f)

# B: ground plane
f,a=fig(7.8,4.2)
T(a,50,51,"Quarter-wave vertical (ground plane)",9,w="bold")
cx,cb=32,17
a.plot([cx,cx],[cb,cb+22],color="black",lw=4,solid_capstyle="butt")
feed(a,cx,cb)
for s in (-1,1):
    a.plot([cx,cx+s*14],[cb,cb-12],color=GR,lw=2.2)
a.add_patch(Rectangle((cx-1.5,cb-7),3,5.5,fc="#999999",ec=NAVY,lw=.8,zorder=4))
a.plot([cx,cx],[cb-7,6.5],color=GR,lw=2.5)
T(a,cx,3.5,"SMA / BNC / SO-239 connector, then 50 Ω coax",6.8,col=GR)
dim(a,cx+5,cb,cx+5,cb+22,"",ha="left")
T(a,cx+7,cb+11,"λ/4 × 0.95",8,ha="left",w="bold")
T(a,3,cb-8,"4 radials sloping\n45° downward, λ/4",7.2,ha="left")
T(a,cx,cb+25,"vertical element (stiff wire, rod or tube)",7,col=GR)
T(a,cx-2.5,cb+3.5,"centre",6.6,ha="right",col=OR)
# right notes
T(a,58,44,"Tuning",8,ha="left",w="bold")
for i,t in enumerate(["• 36 Ω impedance: SWR stays good (1.5 to 2) on 50 Ω",
                       "• Radials 45° downward: impedance closer to 50 Ω",
                       "• Radials at 90° (horizontal): 36 Ω, SWR ≈ 1.4",
                       "• Cut the element 3 to 5 % long, then trim in small steps",
                       "• Element on the centre pin, radials soldered to the connector ground",
                       "• The higher and clearer the antenna, the better"]):
    T(a,58,39.5-i*4.6,t,6.6,ha="left",col=NAVY)
f.savefig(OUT+"ant_gp.png",facecolor=BG);plt.close(f)

# C: J-pole
f,a=fig(7.8,5.6)
T(a,50,69,"J-pole antenna (VHF 137 to 162 MHz), copper tube or wire",9,w="bold")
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
T(a,x1-8,yf-7,"50 Ω coax\nto the radio",6.8,ha="right")
T(a,x1-10,yf+3.2,"shield",6.5,col=OR,ha="right")
T(a,x2+8,yf+3.2,"centre",6.5,col=OR,ha="left")
dim(a,x1-3,yb,x1-3,ys,"",ha="right")
T(a,x1-5,(yb+ys)/2+6,"λ/4 stub\n× 0.95",7.5,ha="right",w="bold")
dim(a,x2+4,ys,x2+4,yt,"",ha="left")
T(a,x2+6,(ys+yt)/2,"λ/2 radiator\n× 0.95",7.5,ha="left",w="bold")
dim(a,x1-16,yb,x1-16,yt,"",ha="right")
T(a,x1-18,(yb+yt)/2,"total height\n3λ/4 × 0.95",7.5,ha="right",w="bold")
dim(a,x1,yb-3,x2,yb-3,"",ha="center")
T(a,(x1+x2)/2+9,yb-5.5,"spacing ≈ λ/55",7,w="bold")
T(a,x2,yt+3,"free end",6.6,col=GR)
T(a,x1,yb+0.2,"",6)
T(a,(x1+x2)/2+0.0,yb+10,"",6)
T(a,16,1.2,"",6)
# right notes
T(a,58,60,"Principle and tips",8,ha="left",w="bold")
for i,t in enumerate(["• The shorted λ/4 stub matches the λ/2 radiator: no radials",
 "• Cable tap 3 to 6 cm from the bottom (VHF): slide it to",
 "   get the lowest SWR, then solder",
 "• Copper tube Ø 12 to 15 mm, or 450 Ω ladder line (\"slim\" version)",
 "• Both legs stay parallel at a constant distance",
 "• Mount on top of a PVC mast (no metal nearby)",
 "• Gain ≈ 2 to 3 dBi, vertical, good for marine VHF and AIS",
 "• Cut the top 3 % long, then trim (minimum SWR)"]):
    T(a,58,55-i*4.6,t,6.5,ha="left")
f.savefig(OUT+"ant_jpole.png",facecolor=BG);plt.close(f)

# D: EFHW
f,a=fig(7.8,3.4)
T(a,50,39,"End-fed half-wave wire (EFHW), multi-band HF",9,w="bold")
a.plot([14,92],[24,29],color="black",lw=2)
a.plot([92],[29],"s",color=BL,ms=5)
T(a,92,33.2,"insulator, then cord\nto a support (tree, mast)",6.7,ha="right",col=GR)
a.add_patch(Rectangle((8,20),7,7,fc="#FFFFFF",ec=NAVY,lw=1.2))
T(a,11.5,23.5,"unun\n49:1",6.4,w="bold")
a.plot([11.5,11.5],[20,12],color=GR,lw=2)
T(a,11.5,9.2,"50 Ω coax\nto the radio",6.7,col=NAVY)
a.plot([8,0.8],[22,14],color=OR,lw=1.3)
T(a,2.5,10.5,"counterpoise\n2 to 3 m",6.6,ha="left",col=OR)
dim(a,15,19,91,24,"λ/2 wire × 0.95",off=(0,-2.7),fs=8)
T(a,58,5.5,"Example: 40 m (7.1 MHz) = 20 m of wire; also works on 20 m and 10 m (harmonics)",7,col=GR)
T(a,58,1.5,"unun: FT140-43 or FT240-43 core, 2 turns / 14 turns winding (7:1 turns ratio = 49:1 impedance)",6.4,col=GR)
f.savefig(OUT+"ant_efhw.png",facecolor=BG);plt.close(f)
