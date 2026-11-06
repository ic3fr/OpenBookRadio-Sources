# -*- coding: utf-8 -*-
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Circle, Rectangle, Wedge
f=plt.figure(figsize=(9.0,3.6),dpi=300); a=f.add_axes([0,0,1,1]); a.set_xlim(0,150); a.set_ylim(0,60); a.set_aspect("equal"); a.axis("off")
INK="#1B1F23"; GR="#5F6B76"; CU="#B87333"
# tore vu de dessus avec 4 spires
cx,cy,R1,R2=30,30,20,11
a.add_patch(Wedge((cx,cy),R1,0,360,width=R1-R2,fc="#D64541",ec=INK,lw=1.2,zorder=2))
for ang in np.radians([60,150,240,330]):
    x1,y1=cx+(R2-2)*np.cos(ang),cy+(R2-2)*np.sin(ang); x2,y2=cx+(R1+2)*np.cos(ang),cy+(R1+2)*np.sin(ang)
    a.plot([x1,x2],[y1,y2],color=CU,lw=3.2,solid_capstyle="round",zorder=3)
a.plot([cx+(R1+2)*np.cos(np.radians(60)),cx+(R1+9)*np.cos(np.radians(60))],[cy+(R1+2)*np.sin(np.radians(60)),cy+(R1+9)*np.sin(np.radians(60))],color=CU,lw=2.4,zorder=3)
a.plot([cx+(R1+2)*np.cos(np.radians(330)),cx+(R1+9)*np.cos(np.radians(330))],[cy+(R1+2)*np.sin(np.radians(330)),cy+(R1+9)*np.sin(np.radians(330))],color=CU,lw=2.4,zorder=3)
a.text(cx,3.5,"4 turns = 4 passes of the wire through the hole",ha="center",fontsize=8.5,color=INK)
a.text(cx,57,"Counting turns",ha="center",fontsize=9.5,fontweight="bold",color=INK)
# codes couleur poudre de fer
a.text(105,57,"Iron powder (T): colour = mix",ha="center",fontsize=9.5,fontweight="bold",color=INK)
mix=[("3","#8E8E8E",None,"0.05 to 0.5 MHz"),("15","#D64541","white","0.1 to 2 MHz"),("1","#2F6FD1",None,"0.5 to 5 MHz"),("2","#D64541",None,"2 to 30 MHz"),
     ("7","#F4F4F4",None,"3 to 35 MHz"),("6","#F2C230",None,"10 to 50 MHz"),("10","#222222",None,"10 to 100 MHz"),("12","#2E9E57","white","50 to 200 MHz"),("0","#C9A97A",None,"100 to 300 MHz")]
for i,(m,c,c2,rng) in enumerate(mix):
    col,row=i%3,i//3; x=70+col*25; y=44-row*15
    a.add_patch(Rectangle((x,y),8,7,fc=c,ec=INK,lw=0.8))
    if c2: a.add_patch(Rectangle((x+4,y),4,7,fc=c2,ec=INK,lw=0.8))
    a.text(x+10,y+5,f"mix {m}",fontsize=7.6,color=INK,fontweight="bold"); a.text(x+10,y+1.3,rng,fontsize=6.8,color=GR)
a.text(105,2.5,"Ferrite (FT): usually no colour code, identify it by the marking or the box",ha="center",fontsize=7.4,color=GR)
f.savefig("imgs_en_new/tores_codes.png",facecolor="white"); print("ok")
