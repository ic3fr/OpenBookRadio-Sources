import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyBboxPatch
import numpy as np
BG="#F6F9FC"; NAVY="#0B2A4A"; OR="#E8590C"; BL="#2F6DB5"; GR="#6B7785"; GN="#2E9E5B"; LG="#C9D3DE"; PU="#7B4FBF"; RD="#C0392B"
OUT="/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad/imgs_en_new/"
def fig(w=7.8,h=3.6):
    f=plt.figure(figsize=(w,h),dpi=200,facecolor=BG)
    a=f.add_axes([0,0,1,1]);a.set_xlim(0,100);a.set_ylim(0,100*h/w);a.axis("off");a.set_aspect("equal")
    a.add_patch(Rectangle((0.3,0.3),99.4,100*h/w-0.6,fill=False,ec=LG,lw=1))
    return f,a
def T(a,x,y,t,fs=7,col=NAVY,ha="center",w="normal",va="center"):
    return a.text(x,y,t,fontsize=fs,color=col,ha=ha,va=va,fontweight=w,linespacing=1.25)

# 1. bande 2,4 GHz
f0,f1=2400,2490
X=lambda f:6+(f-f0)/(f1-f0)*88
f,a=fig(7.8,4.6)
T(a,50,55.5,"The 2.4 GHz band: Wi-Fi, Bluetooth and others",9,w="bold")
base=18
a.plot([X(2400),X(2490)],[base,base],color=NAVY,lw=1.2)
for fr in range(2400,2491,10):
    a.plot([X(fr)]*2,[base-0.8,base+0.8],color=NAVY,lw=1)
    if fr<2490: T(a,X(fr),base-3,str(fr),5.8,col=GR)
T(a,X(2490),base-3,"MHz",5.8,col=GR)
for ch in range(1,14):
    c=2412+5*(ch-1)
    xs=np.linspace(c-10,c+10,40); ys=base+np.maximum(0,1-((xs-c)/10)**2)**0.5*10
    main=ch in (1,6,11)
    col=BL if main else "#7FA6D6"
    a.fill_between(X(xs),base,ys,color=col,alpha=0.30 if main else 0.10,lw=0)
    a.plot(X(xs),ys,color=col,lw=1.2 if main else 0.6)
    T(a,X(c),base+11.6 if main else base+3.5,str(ch),6.4 if main else 5.6,col=BL if main else GR,w="bold" if main else "normal")
T(a,6,base+16.5,"Wi-Fi: channels 1 to 13 (Europe), 20 MHz wide; 1, 6 and 11 do not overlap",6.8,col=BL,ha="left",w="bold")
T(a,6,50.5,"Bluetooth LE: 40 channels of 2 MHz (dark orange: the 3 advertising channels)",6.8,col=OR,ha="left",w="bold")
for k in range(40):
    f_=2402+2*k
    adv=k in (0,12,39)
    a.add_patch(Rectangle((X(f_)-0.35,38),0.7,6 if adv else 3.6,fc=OR if adv else "#F3B38A",ec="none"))
for ch,fr in ((37,2402),(38,2426),(39,2480)):
    T(a,X(fr),47,f"channel {ch}: {fr}",5.6,col=OR,w="bold")
a.add_patch(Rectangle((X(2402),8.2),X(2479)-X(2402),2.4,fc=PU,alpha=0.35,ec=PU,lw=0.8))
T(a,50,9.4,"Classic Bluetooth: 79 channels of 1 MHz, frequency hopping (1600 per second)",6.3,col=PU,w="bold")
a.add_patch(Rectangle((X(2440),base-0.4),X(2470)-X(2440),0.8,color=RD))
T(a,X(2455),5,"microwave oven ≈ 2.45 GHz: strong interference",6,col=RD)
T(a,50,1.8,"The BLE advertising channels (2402, 2426, 2480 MHz) sit in the gaps between Wi-Fi channels.",5.9,col=GR)
f.savefig(OUT+"wifi_ble_24.png",facecolor=BG);plt.close(f)

# 2. bandes 5 et 6 GHz Europe
f,a=fig(7.8,3.6)
T(a,50,40.5,"Wi-Fi in Europe: 5 GHz and 6 GHz (power values are e.i.r.p.)",9,w="bold")
lo,hi=5100,6500
X=lambda f:5+(f-lo)/(hi-lo)*90
base=18
a.plot([X(lo),X(hi)],[base,base],color=NAVY,lw=1.2)
for fr in range(5200,6501,200):
    a.plot([X(fr)]*2,[base-0.8,base+0.8],color=NAVY,lw=1); T(a,X(fr),base-3,str(fr),5.8,col=GR)
def seg(f1,f2,col,top,l1,l2,y=base+2):
    a.add_patch(Rectangle((X(f1),y),X(f2)-X(f1),top,fc=col,alpha=0.30,ec=col,lw=1))
    T(a,(X(f1)+X(f2))/2,y+top+3.2,l1,6.3,col=col,w="bold"); T(a,(X(f1)+X(f2))/2,y+top/2,l2,5.8,col=NAVY)
seg(5150,5350,GN,9,"5150 - 5350 MHz","200 mW\nindoor; DFS\nfrom 5250")
seg(5470,5725,BL,12,"5470 - 5725 MHz","1 W, DFS")
seg(5945,6425,PU,7,"5945 - 6425 MHz (6 GHz)","LPI 200 mW indoor\nVLP 25 mW portable")
T(a,X(5410),base+4.5,"not Wi-Fi",5.6,col=GR)
T(a,50,6.6,"DFS: the access point must leave a channel where it detects a radar (weather, aviation).",6.2,col=GR)
T(a,50,2.8,"LPI: low power indoor; VLP: very low power (portable devices). Check the values with your regulator.",6.0,col=GR)
f.savefig(OUT+"wifi_5_6.png",facecolor=BG);plt.close(f)
print("ok")
