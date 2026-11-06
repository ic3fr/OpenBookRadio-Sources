import textwrap
exec(open('gen_ant_de.py').read().split("# A: V-dipole")[0])
def notes(a,x,y,title,lines,wrap=44,fs=6.6,step=3.7):
    T(a,x,y,title,8,ha="left",w="bold"); y-=5
    for t in lines:
        w=textwrap.wrap(t,wrap)
        for i,l in enumerate(w):
            T(a,x+(0 if i==0 else 1.6),y,("• " if i==0 else "")+l if i==0 else l,fs,ha="left"); y-=step
        y-=0.9
def num(a,x,y,n):
    a.add_patch(Circle((x,y),1.35,fc=OR,ec="none",zorder=6)); a.text(x,y-0.05,str(n),fontsize=6.5,color="white",ha="center",va="center",fontweight="bold",zorder=7)

# ---------- CJU
f,a=fig(7.8,5.4)
T(a,50,66,"Antenne „CJU“ (Canary Jail Umbrella): Schleife + Stab, UHF",9,w="bold")
k=0.16; cx=32; yb=0
x1,x2=cx-232*k/2,cx+232*k/2; yb=26; yt=yb+107*k
a.plot([cx-0.8,x1,x1,x2,x2,cx+0.8],[yb,yb,yt,yt,yb,yb],color="black",lw=2.2,solid_joinstyle="round")
for s in (-1,1):
    a.plot([cx+s*0.8]*2,[10.5,yt+3],color="#2E8B57",lw=2.4)
    feed(a,cx+s*0.8,yb,0.8)
a.add_patch(Rectangle((cx-1.8,yt+3),3.6,1.4,fc="#222",ec="none"))
ry=yb-50*k
a.plot([cx-336*k/2,cx+336*k/2],[ry,ry],color=GR,lw=2.4)
for s in (-1,1): a.plot([cx+s*336*k/2],[ry],"o",color=BL,ms=4)
a.add_patch(Rectangle((cx-1.8,6.5),3.6,4,fc="#D9C58A",ec=NAVY,lw=.8)); T(a,cx+3,8.5,"BNC",6.6,ha="left")
dim(a,x1,yt+7,x2,yt+7,"232 mm",off=(0,1.8))
dim(a,x2+3,yb,x2+3,yt,"107 mm",off=(1,0),ha="left")
dim(a,cx-336*k/2,3.4,cx+336*k/2,3.4,"336 mm",off=(0,-1.8))
dim(a,x1-2.5,ry,x1-2.5,yb,"50 mm",off=(-1,0),ha="right")
dim(a,x1-2.5,ry-0.0,x1-2.5,10.5,"",off=(0,0))
T(a,x1-3.5,(ry+10.5)/2,"35 mm",7.5,ha="right",w="bold")
T(a,cx-2.5,yb+1.5,"Innenleiter / Schirm anlöten",6.4,ha="right",col=OR)
notes(a,62,60,"Plan und Hinweise",[
 "Italienischer Plan, Autor nicht genannt. Frequenz nicht angegeben: ~435 MHz aus den Maßen abgeleitet.",
 "Rechteckschleife 232 × 107 mm aus Ø-2-mm-Draht, unten offen: Umfang ≈ 678 mm, etwa λ bei 435 MHz.",
 "Stab von 336 mm (≈ λ/2), 50 mm unter der Schleife, mit Gummikappen.",
 "Zwei parallele Halter im Abstand von 10 mm tragen die Schleife; das Koax läuft dazwischen.",
 "Innenleiter und Schirm an die beiden Schleifenenden gelötet, BNC 35 mm unter dem Stab."],wrap=40)
f.savefig(OUT+"sat_cju.png",facecolor=BG);plt.close(f)

# ---------- IOio
f,a=fig(7.8,6.2)
T(a,50,76.4,"Antenne „IOio“ (EA4CYQ, 2000): FM-Satelliten, UKW und UHF",9,w="bold")
k=0.05; x0=16; by=38
a.plot([x0-11,x0+745*k+1],[by,by],color="#8a8a8a",lw=5,solid_capstyle="butt")
a.add_patch(Rectangle((x0-12,by-1.6),3.5,3.2,fc="#555",ec="none"))
a.add_patch(Rectangle((x0-7,by+2),5,2.8,fc="white",ec=NAVY,lw=.8)); T(a,x0-4.5,by+3.4,"V/U",5.5,w="bold")
a.plot([x0-4.5,x0-4.5],[by+2,by-5],color=GR,lw=1.4); T(a,x0-4.5,by-7,"BNC-Stecker\nzum Funkgerät",6.2)
# VHF reflector
a.plot([x0,x0],[by-1004*k/2,by+1004*k/2],color="black",lw=2.4); num(a,x0-2.3,by+1004*k/2-1,1)
# VHF loop
lx1,lx2=x0+152*k,x0+(152+324)*k; ly=705*k/2
a.add_patch(Rectangle((lx1,by-ly),lx2-lx1,2*ly,fill=False,ec="black",lw=2.2)); num(a,lx1+2,by+ly-2.6,2)
# UHF reflector
ux=x0+576*k
a.plot([ux,ux],[by-337*k/2,by+337*k/2],color="black",lw=2.4); num(a,ux-1.6,by+337*k/2+2,3)
# UHF loop
mx1,mx2=x0+627*k,x0+735*k; my=238*k/2
a.add_patch(Rectangle((mx1,by-my),mx2-mx1,2*my,fill=False,ec="black",lw=2.2)); num(a,mx2+1.8,by+my,4)
dy=67.8
for xs,xe,t in [(x0,lx1,"152"),(lx1,lx2,"324"),(lx2,ux,"100"),(ux,mx1,"51"),(mx1,mx2,"108")]:
    a.annotate("",xy=(xe,dy),xytext=(xs,dy),arrowprops=dict(arrowstyle="<->",color=GR,lw=.7))
    T(a,(xs+xe)/2,dy+1.8,t,6.4,w="bold")
    a.plot([xs,xs],[dy-1,dy+1],color=GR,lw=.5)
T(a,x0+745*k/2,dy+4.6,"Abstände entlang des PVC-Rohrs Ø 25 mm (mm)",6.6,col=GR)
notes(a,56,62,"Elemente (in mm)",[
 "① UKW-Reflektor: Stahlstab von 1004 mm am Rohrende.",
 "② UKW-Schleife: Rechteck 705 × 324 mm, 152 mm vom Reflektor (Umfang ≈ λ bei 145 MHz).",
 "③ UHF-Reflektor: Stab von 337 mm, 100 mm hinter der UKW-Schleife.",
 "④ UHF-Schleife: Rechteck 238 × 108 mm, 51 mm hinter dem UHF-Reflektor (Umfang ≈ λ bei 435 MHz).",
 "PVC-Rohr Ø 25 mm (Träger und Griff), Elemente mit verschraubten Kupferschellen befestigt.",
 "RG223-Kabel zu einer UKW/UHF-Weiche, dann BNC-Stecker zum Funkgerät."],wrap=46,step=3.3)
f.savefig(OUT+"sat_ioio.png",facecolor=BG);plt.close(f)

# ---------- EA1HBX
f,a=fig(7.8,4.8)
T(a,50,58.8,"SATCOM-Antenne von EA1HBX: zwei gekreuzte Dipole, 240 bis 290 MHz",9,w="bold")
cx,cy=34,28; k=0.8; Lp,Wp=25.4*k,3.81*k; r=3.2
a.add_patch(Rectangle((cx+r-1,cy-Wp/2),Lp,Wp,fc=OR,ec=NAVY,lw=.8)); a.add_patch(Rectangle((cx-r+1-Lp,cy-Wp/2),Lp,Wp,fc=OR,ec=NAVY,lw=.8))
a.add_patch(Rectangle((cx-Wp/2,cy+r-1),Wp,Lp,fc="#6FA3D9",ec=NAVY,lw=.8)); a.add_patch(Rectangle((cx-Wp/2,cy-r+1-Lp),Wp,Lp,fc="#6FA3D9",ec=NAVY,lw=.8))
a.add_patch(Circle((cx,cy),r,fc="#CCCCCC",ec=NAVY,lw=.8,zorder=4))
T(a,cx-12,cy-Wp/2-2.2,"Dipol 1",7,col=OR,w="bold"); T(a,cx+Wp/2+1.5,cy+16,"Dipol 2",7,col="#2F6DB5",ha="left",w="bold")
dim(a,cx-r+1-Lp,cy+Wp/2+2.2,cx-r+1,cy+Wp/2+2.2,"25,4 cm",off=(0,1.6),fs=6.8)
T(a,cx+Wp/2+1.5,cy+r+4,"Breite 3,81 cm",6.6,ha="left",col=GR)
# feed
T(a,66,50,"Speisung (Maße aus dem Plan)",8,ha="left",w="bold")
a.add_patch(Rectangle((70,11),8,6,fc="white",ec=NAVY,lw=1)); T(a,74,14,"N",8,w="bold")
a.plot([74,74],[11,4],color=GR,lw=2.5); T(a,74,2.2,"50-Ω-Koax",6.8)
a.plot([70,56,cx+Wp/2+.5],[14,14,cy-r],color="black",lw=1.6)
T(a,56,21,"Stück 2: 8,89 cm",6.8,col=NAVY)
T(a,50,10.5,"",6)
a.plot([78,89,89,40,cx],[15,15,40,40,cy+r],color="black",lw=1.6)
T(a,64,42,"Stück 1: 34,3 cm",6.8,col=NAVY,ha="center")
f.savefig(OUT+"sat_ea1hbx.png",facecolor=BG);plt.close(f)

# ---------- I6IBE turnstile
import math
f,a=fig(7.8,5.4)
T(a,50,66.6,"Turnstile von I6IBE 255,55 MHz (2009): zirkulare Polarisation, UHF-Satcom",9,w="bold")
cx,cy=22,50; k=0.34
for ang in (45,135):
    t=math.radians(ang); h=58.5*k/2
    a.plot([cx-h*math.cos(t),cx+h*math.cos(t)],[cy-h*math.sin(t),cy+h*math.sin(t)],color="black",lw=2.4)
for ang in (0,90):
    t=math.radians(ang); h=62*k/2
    a.plot([cx-h*math.cos(t),cx+h*math.cos(t)],[cy-h*math.sin(t),cy+h*math.sin(t)],color="#9AA7B5",lw=1.6,ls="--")
a.add_patch(Circle((cx,cy),1.2,fc="#8EC9E8",ec=NAVY,lw=.8,zorder=5))
T(a,cx+8,cy+8,"A",8,w="bold",col=OR); T(a,cx-8,cy+8,"B",8,w="bold",col=OR)
T(a,cx,cy+13.5,"Vorderansicht",7,col=GR)
T(a,cx,cy-13,"Dipole A, B: 2 × 29,3 cm = 58,5 cm\nReflektoren (gestrichelt): 2 × 31 cm = 62 cm",6.6)
sx=56; sy=50; dx=sx+19.7*k*3.4
a.plot([sx,dx],[sy,sy],color="#B07A3A",lw=5,solid_capstyle="butt")
a.plot([sx,sx],[sy-4.6,sy+4.6],color="#9AA7B5",lw=2.2); a.plot([dx,dx],[sy-5,sy+5],color="black",lw=2.2)
T(a,sx,sy+7.5,"Reflektoren",6.6); T(a,dx,sy+7.5,"Dipole",6.6)
dim(a,sx,sy-7,dx,sy-7,"19,7 cm (Holzträger)",off=(0,-2.4),fs=6.8)
T(a,(sx+dx)/2,sy+13.5,"Seitenansicht",7,col=GR)
a.annotate("",xy=(dx+14,sy),xytext=(dx+3,sy),arrowprops=dict(arrowstyle="->",color=OR,lw=1.3))
T(a,dx+8.5,sy+3.5,"zum Satelliten",6.4,col=OR)
y0=8
T(a,3,32,"Quadratur-Speisung (RG58-Kabel, vf 0,66)",8,ha="left",w="bold")
def box(x,y,w_,h_,t):
    a.add_patch(Rectangle((x,y),w_,h_,fc="white",ec=NAVY,lw=1)); T(a,x+w_/2,y+h_/2,t,6.6,w="bold")
yA,yB=y0+14,y0+3
box(3,yA,11,5,"Dipol A"); box(3,yB,11,5,"Dipol B")
a.plot([14,44],[yA+2.5]*2,color="black",lw=2); a.plot([14,44],[yB+2.5]*2,color="black",lw=2)
T(a,29,yA+5.3,"RG58: 19,3 cm",6.6)
th=np.linspace(0,2*np.pi,60); a.plot(25+2.2*np.cos(th),yB+2.5+2.2+2.2*np.sin(th),color="black",lw=1.6)
T(a,29,yB-2.2,"RG58: 38,9 cm (eine Schlaufe)",6.6)
a.add_patch(Rectangle((44,yB),5,yA+5-yB,fc="white",ec=NAVY,lw=1)); T(a,46.5,yB+(yA+5-yB)/2,"4 Innenleiter\nverlötet",5.2)
a.plot([49,70],[yA+1.2]*2,color="black",lw=3.2); a.plot([49,70],[yB+3.8]*2,color="black",lw=3.2)
T(a,59.5,yA+5.6,"2 TV-Kabel 75 Ω, 23,44 cm (vf 0,81), parallel",6.4)
box(70,yB+3.2,10,8.4,"SO-239")
a.plot([80,92],[yB+7.4]*2,color=GR,lw=2.5); T(a,87,yB+11,"50-Ω-Koax\nzum Funkgerät",6.4)
f.savefig(OUT+"sat_i6ibe.png",facecolor=BG);plt.close(f)
