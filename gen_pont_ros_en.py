# Schéma original du pont résistif (dessiné pour le guide)
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon
INK="#2A213F"; BLUE="#1A5FB4"; RED="#C62828"; GREY="#6B6B6B"
fig,ax=plt.subplots(figsize=(9,4.6),dpi=200); ax.set_xlim(-0.6,18); ax.set_ylim(0,9.2); ax.axis("off")
def L(x1,y1,x2,y2,c=INK,w=1.6): ax.plot([x1,x2],[y1,y2],color=c,lw=w,solid_capstyle="round")
def R(x,y,vert,lab,c=INK,left=False):
    if vert:
        L(x,y,x,y-0.6,c); ax.add_patch(Rectangle((x-0.28,y-2.0),0.56,1.4,fill=False,ec=c,lw=1.6)); L(x,y-2.0,x,y-2.6,c)
        ax.text(x-0.45 if left else x+0.45,y-1.3,lab,va="center",ha="right" if left else "left",fontsize=10,color=c)
    else:
        L(x,y,x+0.6,y,c); ax.add_patch(Rectangle((x+0.6,y-0.28),1.4,0.56,fill=False,ec=c,lw=1.6)); L(x+2.0,y,x+2.6,y,c)
        ax.text(x+1.3,y+0.5,lab,ha="center",fontsize=10,color=c)
def dot(x,y): ax.add_patch(Circle((x,y),0.09,color=INK))
def gnd(x,y):
    L(x,y,x,y-0.35); L(x-0.4,y-0.35,x+0.4,y-0.35); L(x-0.25,y-0.5,x+0.25,y-0.5); L(x-0.1,y-0.65,x+0.1,y-0.65)
# source
ax.add_patch(Circle((1.4,5.0),0.6,fill=False,ec=BLUE,lw=1.6)); ax.text(1.4,5.0,"~",ha="center",va="center",fontsize=16,color=BLUE)
ax.text(0.2,5.0,"RF\nsource",ha="center",va="center",fontsize=8.5,color=BLUE)
L(1.4,4.4,1.4,1.6,BLUE); gnd(1.4,1.6)
L(1.4,5.6,1.4,7.6,BLUE); L(1.4,7.6,3.0,7.6,BLUE)
# atténuateur
ax.add_patch(Rectangle((3.0,7.1),2.0,1.0,fill=False,ec=GREY,lw=1.4,ls="--")); ax.text(4.0,7.6,"attenuator\n6 dB (optional)",ha="center",va="center",fontsize=6.8,color=GREY)
L(5.0,7.6,6.5,7.6); dot(6.5,7.6); ax.text(6.5,7.95,"A",ha="center",fontsize=10,fontweight="bold")
# deux branches
L(6.5,7.6,6.5,7.0); L(6.5,7.6,11.5,7.6); L(11.5,7.6,11.5,7.0)
R(6.5,7.0,True,"R1  50 Ω",left=True)
R(11.5,7.0,True,"R2  50 Ω")
dot(6.5,4.4); dot(11.5,4.4); ax.text(6.1,4.4,"B",ha="right",va="center",fontsize=10,fontweight="bold"); ax.text(11.9,4.6,"C",ha="left",va="center",fontsize=10,fontweight="bold")
R(6.5,4.4,True,"R3  50 Ω\n(reference)",left=True)
gnd(6.5,1.8)
# port DUT
L(11.5,4.4,15.2,4.4,RED); ax.add_patch(Circle((15.5,4.4),0.3,fill=False,ec=RED,lw=1.6)); ax.add_patch(Circle((15.5,4.4),0.08,color=RED))
ax.text(15.5,5.0,"Antenna\nunder test",ha="center",fontsize=9,color=RED)
L(15.5,4.1,15.5,1.8,RED); gnd(15.5,1.8)
# détecteur entre B et C
L(6.5,4.4,7.6,4.4)
ax.add_patch(Polygon([[7.6,4.1],[7.6,4.7],[8.2,4.4]],closed=True,fill=False,ec=INK,lw=1.6)); L(8.2,4.1,8.2,4.7)
ax.text(7.9,3.75,"D1",ha="center",fontsize=9)
L(8.2,4.4,9.0,4.4); dot(9.0,4.4)
ax.add_patch(Circle((9.9,4.4),0.5,fill=False,ec=INK,lw=1.6)); ax.text(9.9,4.4,"V",ha="center",va="center",fontsize=12)
L(9.0,4.4,9.4,4.4); L(10.4,4.4,11.5,4.4)
L(9.0,4.4,9.0,3.6); L(8.75,3.6,9.25,3.6); L(8.75,3.4,9.25,3.4); L(9.0,3.4,9.0,3.0); L(9.0,3.0,11.5,3.0); L(11.5,3.0,11.5,4.4)
ax.text(9.4,3.5,"C1",ha="left",va="center",fontsize=9)
ax.text(9.9,5.1,"multimeter\n(DC volts)",ha="center",fontsize=7.5,color=GREY)
ax.text(9,0.35,"Bridge balanced (0 V) when the antenna is 50 Ω. D1: Schottky or germanium diode. C1: 10 nF.",ha="center",fontsize=8.5,color=GREY)
plt.savefig("/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad/imgs_en_new/pont_ros.png",bbox_inches="tight",facecolor="white"); print("ok")
