# -*- coding: utf-8 -*-
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
INK="#1B1F23"; BLU="#1565C0"; RED="#C62828"; GRN="#2E7D32"; GR="#8A949E"
plt.rcParams.update({"font.size":9})
# 1. résonance : deux Q
f0=600e3; f=np.linspace(400e3,800e3,800)
fig,ax=plt.subplots(1,2,figsize=(9,3.1),dpi=300)
for Q,c,l in ((60,BLU,"Q = 60 : circuit « pointu »"),(8,RED,"Q = 8 : circuit « mou »")):
    x=f/f0-f0/f; a=1/np.sqrt(1+(Q*x)**2); ax[0].plot(f/1e3,a,color=c,lw=2,label=l)
ax[0].axvline(600,color=GR,ls="--",lw=0.8); ax[0].set_xlabel("fréquence (kHz)"); ax[0].set_ylabel("signal transmis (relatif)")
ax[0].set_title("Résonance d'un circuit LC à 600 kHz",fontsize=9.5); ax[0].legend(fontsize=7.5,frameon=False,loc="upper left")
ax[0].annotate("station voulue",xy=(600,1),xytext=(640,0.95),fontsize=7.5,arrowprops=dict(arrowstyle="-",color=GR))
ax[0].annotate("station voisine\n(10 kHz plus loin)",xy=(610,0.64),xytext=(680,0.45),fontsize=7.5,arrowprops=dict(arrowstyle="-",color=GR))
# abaque L-C-f
L=np.array([0.1,1,10,100,1000])*1e-6; C=np.logspace(-11,-8,200)
for Li,c in zip(L,["#7B1FA2","#1565C0","#2E7D32","#EF6C00","#C62828"]):
    ax[1].loglog(C*1e12,1/(2*np.pi*np.sqrt(Li*C))/1e6,color=c,lw=1.8,label=f"L = {Li*1e6:g} µH")
ax[1].set_xlabel("C (pF)"); ax[1].set_ylabel("f (MHz)"); ax[1].set_title("Abaque : f = 1 / (2π √(L·C))",fontsize=9.5)
ax[1].grid(True,which="both",color="#E3E7EB",lw=0.5); ax[1].legend(fontsize=7,frameon=False,loc="lower left")
for a in ax: a.spines[["top","right"]].set_visible(False)
fig.tight_layout(); fig.savefig("imgs/rlc_courbes.png",facecolor="white"); plt.close(fig)
# 2. pont de diodes : schéma + formes d'onde
fig=plt.figure(figsize=(9,3.2),dpi=300)
a=fig.add_axes([0,0,0.42,1]); a.set_xlim(0,60); a.set_ylim(0,50); a.axis("off"); a.set_aspect("equal")
P={"t":(30,42),"b":(30,8),"l":(13,25),"r":(47,25)}
def diode(p1,p2):
    x1,y1=p1; x2,y2=p2; mx,my=(x1+x2)/2,(y1+y2)/2; dx,dy=(x2-x1),(y2-y1); n=np.hypot(dx,dy); ux,uy=dx/n,dy/n; px,py=-uy,ux
    a.plot([x1,x2],[y1,y2],color=INK,lw=1.4)
    tri=np.array([[mx-ux*2.2+px*2.2,my-uy*2.2+py*2.2],[mx-ux*2.2-px*2.2,my-uy*2.2-py*2.2],[mx+ux*2.2,my+uy*2.2]])
    a.fill(tri[:,0],tri[:,1],color=INK); a.plot([mx+ux*2.2+px*2.4,mx+ux*2.2-px*2.4],[my+uy*2.2+py*2.4,my+uy*2.2-py*2.4],color=INK,lw=1.8)
diode(P["l"],P["t"]); diode(P["b"],P["l"]); diode(P["r"],P["t"]); diode(P["b"],P["r"])
for k in "lr": a.plot([P[k][0]+(-9 if k=="l" else 9),P[k][0]],[P[k][1]]*2,color=BLU,lw=1.6)
a.text(2.5,25,"~",fontsize=16,color=BLU,va="center"); a.text(55.5,25,"~",fontsize=16,color=BLU,va="center")
a.text(30,46.5,"+",fontsize=13,color=RED,ha="center",fontweight="bold"); a.text(30,2.5,"−",fontsize=13,color=INK,ha="center",fontweight="bold")
a.text(30,25,"pont\nde 4 diodes",ha="center",va="center",fontsize=8,color=GR)
a.text(4,45,"entrée alternative\n(transformateur, dynamo)",fontsize=7.5,color=BLU)
b=fig.add_axes([0.5,0.18,0.47,0.72]); t=np.linspace(0,0.04,2000); v=17*np.sin(2*np.pi*50*t)
r=np.abs(v)-1.4; r[r<0]=0
# lissage simulé
C=4700e-6; I=1.0; vc=np.zeros_like(t); vc[0]=r[0]
for i in range(1,len(t)):
    dt=t[i]-t[i-1]; vc[i]=max(r[i],vc[i-1]-I*dt/C)
b.plot(t*1e3,v,color=BLU,lw=1,label="entrée : 12 V alternatif (crête 17 V)")
b.plot(t*1e3,r,color=GR,lw=1,ls="--",label="après le pont (crête − 1,4 V)")
b.plot(t*1e3,vc,color=RED,lw=2,label="après 4700 µF, 1 A tiré")
b.axhline(0,color=INK,lw=0.6); b.set_xlabel("temps (ms)"); b.set_ylabel("tension (V)"); b.legend(fontsize=7,frameon=False,loc="lower right")
b.spines[["top","right"]].set_visible(False)
fig.savefig("imgs/pont_diodes.png",facecolor="white"); plt.close(fig)
print("ok", round(vc[1000:].max(),2), round(vc[1000:].min(),2))
