import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, FancyArrowPatch
BG="#F6F9FC"; NAVY="#0B2A4A"; OR="#E8590C"; BL="#2F6DB5"; GR="#6B7785"; GN="#2E9E5B"; LG="#C9D3DE"; PU="#7B4FBF"
OUT="imgs/"
def fig(w=7.8,h=3.6):
    f=plt.figure(figsize=(w,h),dpi=200,facecolor=BG)
    a=f.add_axes([0,0,1,1]);a.set_xlim(0,100);a.set_ylim(0,100*h/w);a.axis("off");a.set_aspect("equal")
    a.add_patch(Rectangle((0.3,0.3),99.4,100*h/w-0.6,fill=False,ec=LG,lw=1))
    return f,a
def T(a,x,y,t,fs=7.5,col=NAVY,ha="center",w="normal",va="center"):
    return a.text(x,y,t,fontsize=fs,color=col,ha=ha,va=va,fontweight=w,linespacing=1.25)
def node(a,x,y,lab="",c=BL,r=2.6,tc="white",fs=7):
    a.add_patch(Circle((x,y),r,fc=c,ec=NAVY,lw=.8,zorder=5)); 
    if lab: T(a,x,y,lab,fs,col=tc,w="bold").set_zorder(6)
def link(a,p,q,c=LG,lw=1.2,ls="-",z=1):
    a.plot([p[0],q[0]],[p[1],q[1]],color=c,lw=lw,ls=ls,zorder=z)
def arr(a,p,q,c=OR,lw=1.6,ls="-",rad=0,z=3,style="-|>"):
    a.add_patch(FancyArrowPatch(p,q,arrowstyle=style,mutation_scale=8,color=c,lw=lw,ls=ls,zorder=z,connectionstyle=f"arc3,rad={rad}",shrinkA=3,shrinkB=3))
def box(a,x,y,w,h,txt,c="white",ec=NAVY,fs=7,tc=NAVY,wt="bold"):
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.3,rounding_size=1.2",fc=c,ec=ec,lw=1,zorder=2))
    T(a,x+w/2,y+h/2,txt,fs,col=tc,w=wt)
def phone(a,x,y,s=1.0):
    a.add_patch(FancyBboxPatch((x-2.2*s,y-4*s),4.4*s,8*s,boxstyle="round,pad=0.2,rounding_size=0.8",fc="#222",ec=NAVY,zorder=5))
    a.add_patch(Rectangle((x-1.7*s,y-3*s),3.4*s,5.8*s,fc="#9fd0ff",zorder=6))
def lora(a,x,y,lab="",c=OR):
    a.add_patch(FancyBboxPatch((x-3.2,y-2.2),6.4,4.4,boxstyle="round,pad=0.1,rounding_size=0.8",fc=c,ec=NAVY,zorder=5))
    a.plot([x+2,x+2],[y+2.2,y+6],color=NAVY,lw=1.4,zorder=4); 
    if lab: T(a,x,y,lab,6,col="white",w="bold").set_zorder(7)
def waves(a,x,y,n=3,s=1,c=OR,flip=False):
    import numpy as np
    for i in range(1,n+1):
        th=np.linspace(-0.9,0.9,30); r=(2+2.2*i)*s
        xs=x+(-1 if flip else 1)*r*np.cos(th); ys=y+r*np.sin(th)
        a.plot(xs,ys,color=c,lw=1,alpha=1-0.2*i)

# 1. principe
f,a=fig(7.8,2.9)
T(a,50,34.5,"Réseau maillé LoRa : le principe",9,w="bold")
phone(a,8,18); lora(a,22,18,"nœud"); 
a.plot([10.5,18.8],[18,18],color=BL,lw=1.5,ls=(0,(2,2))); T(a,14.7,22,"Bluetooth",6.3,col=BL)
for x in (45,66): lora(a,x,18,"nœud")
lora(a,88,18,"nœud"); phone(a,96,18,0.9)
waves(a,25,18,3); waves(a,48,18,3); waves(a,71,18,3)
T(a,35.5,25.2,"LoRa\njusqu'à plusieurs km",6.3,col=OR); T(a,58,25.2,"LoRa\nrelais",6.3,col=OR); T(a,80,25.2,"LoRa",6.3,col=OR)
T(a,50,5.5,"Aucun Internet, aucune antenne-relais : chaque nœud est une petite radio LoRa 868 MHz pilotée par un téléphone.",7,col=GR)
a.add_patch(FancyBboxPatch((38,29),24,4,boxstyle="round,pad=0.2,rounding_size=1",fc="#FFF3E0",ec=OR,lw=.8))
T(a,50,31,"messages texte courts, positions, télémétrie",6.5,col=OR)
f.savefig(OUT+"mesh_principe.png",facecolor=BG);plt.close(f)

# 2. Meshtastic flood
f,a=fig(7.8,3.8)
T(a,50,45,"Meshtastic : inondation gérée (hop limit = 3)",9,w="bold")
cols=[(8,[24]),(30,[34,24,14]),(52,[36,26,14]),(74,[30,18]),(93,[24])]
cs=[GN,BL,BL,BL,GR]; lab=["3","2","1","0","hors"]
nodes=[]
for ci,(x,ys) in enumerate(cols): nodes.append([(x,y) for y in ys])
for i in range(4):
    for p in nodes[i]:
        for q in nodes[i+1]:
            if abs(p[1]-q[1])<=14: link(a,p,q,c=LG,lw=1)
# active arrows
for i in range(3):
    for p in nodes[i]:
        for q in nodes[i+1]:
            if abs(p[1]-q[1])<=14 and i<3: arr(a,p,q,c=OR,lw=.9,rad=0.05)
for ci,col in enumerate(nodes):
    for (x,y) in col:
        node(a,x,y,"S" if ci==0 else "",c=cs[ci],r=2.5)
T(a,8,16,"émetteur",6.5,col=GN,w="bold")
for ci,(x,_) in enumerate(cols):
    T(a,x,4.5,("sauts restants : "+lab[ci]) if ci<4 else "trop loin",6.5,col=cs[ci] if ci else GN,w="bold")
T(a,65,41,"chaque nœud réémet une seule fois les paquets nouveaux ; le nombre de sauts diminue à chaque relais",6.4,col=GR)
T(a,74,10,"à 0 : reçu, mais plus réémis",6.3,col=GR)
f.savefig(OUT+"mt_flood.png",facecolor=BG);plt.close(f)

# 3. setup flows
def flow(name,title,steps,h=2.5):
    f,a=fig(7.8,h); T(a,50,100*h/7.8-4,title,9,w="bold")
    n=len(steps); w=(94-(n-1)*3)/n
    for i,(t1,t2) in enumerate(steps):
        x=3+i*(w+3); y=h*100/7.8*0.18
        a.add_patch(FancyBboxPatch((x,y),w,h*100/7.8*0.52,boxstyle="round,pad=0.2,rounding_size=1.2",fc="white",ec=BL,lw=1.1))
        a.add_patch(Circle((x+2.4,y+h*100/7.8*0.52-0.2),2.1,fc=OR,ec="white",lw=1,zorder=4)); T(a,x+2.4,y+h*100/7.8*0.52-0.2,str(i+1),7.5,col="white",w="bold").set_zorder(6)
        T(a,x+w/2,y+h*100/7.8*0.40,t1,7.2,w="bold")
        T(a,x+w/2,y+h*100/7.8*0.17,t2,6,col=GR)
        if i<n-1: arr(a,(x+w+0.2,y+h*100/7.8*0.26),(x+w+2.8,y+h*100/7.8*0.26),c=BL)
    f.savefig(OUT+name,facecolor=BG);plt.close(f)
flow("mt_setup.png","Mise en route Meshtastic en 5 étapes",[
 ("Flasher","web flasher\nmeshtastic.org"),("Région","EU_868\n(obligatoire)"),("Préréglage","LONG_FAST\npar défaut"),("Canal","nom + clé\n(PSK) commun"),("Appairer","Bluetooth\navec l'appli")])
flow("mc_setup.png","Mise en route MeshCore en 5 étapes",[
 ("Flasher","flasher.meshcore.io\n(Chrome / Edge)"),("Rôle","Companion\nRepeater, Room"),("Radio","fréquence, BW,\nSF, CR du réseau"),("Appairer","Bluetooth,\ncode à l'écran"),("Advert","annonce Zero Hop\nou Flood")])

# 4. MeshCore roles
f,a=fig(7.8,4.3)
T(a,50,48.5,"MeshCore : les trois rôles",9,w="bold")
def hill(a,x,y):
    a.fill([x-9,x,x+9],[y-5,y+3,y-5],color="#D9E8D5",zorder=0)
cA=(8,14); r1=(30,32); r2=(52,34); r3=(74,32); cB=(93,14); rs=(52,12)
for p,q in [(cA,r1),(r1,r2),(r2,r3),(r3,cB)]: link(a,p,q,c=BL,lw=1.6)
link(a,r2,rs,c=PU,lw=1.4,ls="--")
for p in (r1,r2,r3): node(a,*p,"R",c=OR,r=3)
node(a,*cA,"C",c=BL,r=3); node(a,*cB,"C",c=BL,r=3); node(a,*rs,"S",c=PU,r=3)
phone(a,3,6,0.7); phone(a,98,6,0.7)
T(a,cA[0]+2,23,"Companion\n(ton appareil)\nne relaie pas",6.5,col=BL,w="bold")
T(a,cB[0]-1,23,"Companion",6.5,col=BL,w="bold")
T(a,r1[0],41,"Répéteur\nen hauteur",6.5,col=OR,w="bold"); T(a,r3[0],41,"Répéteur",6.5,col=OR,w="bold"); T(a,r2[0],44,"Répéteur",6.5,col=OR,w="bold")
T(a,rs[0]+4.5,12,"Serveur de salon (Room Server)\ngarde les messages pour les absents",6.4,col=PU,ha="left",w="bold")
T(a,50,3,"Seuls les répéteurs relaient. Un répéteur n'écrit ni ne reçoit de messages personnels.",6.8,col=GR)
f.savefig(OUT+"mc_roles.png",facecolor=BG);plt.close(f)

# 5. MeshCore routing three phases
f,a=fig(7.8,3.7)
T(a,50,44.5,"MeshCore : un chemin trouvé une fois, réutilisé ensuite",9,w="bold")
P={"A":(5,20),"R1":(17,30),"R2":(17,12),"R3":(29,22),"B":(36,20)}
E=[("A","R1"),("A","R2"),("R1","R3"),("R2","R3"),("R3","B"),("R1","B"),("R2","R3")]
def panel(ox,title,mode):
    T(a,ox+16,38.5,title,7.2,w="bold")
    pos={k:(ox+3+v[0]*0.72,v[1]) for k,v in P.items()}
    for p,q in E: link(a,pos[p],pos[q],c=LG,lw=1)
    if mode=="flood":
        for p,q in [("A","R1"),("A","R2"),("R1","R3"),("R2","R3"),("R3","B"),("R1","B")]: arr(a,pos[p],pos[q],c=OR,lw=.9)
    if mode=="back":
        for p,q in [("B","R3"),("R3","R1"),("R1","A")]: arr(a,pos[p],pos[q],c=GN,lw=1.6)
    if mode=="direct":
        for p,q in [("A","R1"),("R1","R3"),("R3","B")]: arr(a,pos[p],pos[q],c=BL,lw=1.8)
    for k,(x,y) in pos.items(): node(a,x,y,k if k in "AB" else "R",c=(BL if k in "AB" else OR),r=2.4)
    return pos
panel(0,"1. Découverte (inondation)","flood"); panel(34,"2. Retour du chemin","back"); panel(68,"3. Chemin mémorisé","direct")
T(a,16,6,"le message se propage partout ;\nchaque répéteur ajoute son\nidentifiant (1 octet) au chemin",6.2,col=GR)
T(a,50,6,"le destinataire renvoie le chemin\nà l'envoyeur, qui le garde en\nmémoire pour ce contact",6.2,col=GR)
T(a,83,6,"seuls les répéteurs du chemin\nrépondent ; les autres restent\nsilencieux. Sans ACK : retour à 1",6.2,col=GR)
f.savefig(OUT+"mc_routing.png",facecolor=BG);plt.close(f)

# 6. duty cycle
f,a=fig(7.8,2.4)
T(a,50,26.5,"Limite de 10 % en Europe : 6 minutes d'émission par heure",9,w="bold")
a.add_patch(Rectangle((6,12),88,6,fc="white",ec=NAVY,lw=1))
a.add_patch(Rectangle((6,12),8.8,6,fc=OR,ec=NAVY,lw=1))
T(a,10.4,15,"6 min",7,col="white",w="bold")
T(a,54,15,"54 min : le nœud écoute ou attend",7.5,col=GR)
for m,x in [(0,6),(30,50),(60,94)]: T(a,x,8.5,f"{m} min",6.5,col=GR)
T(a,50,3.2,"calcul glissant sur une heure ; le nœud se tait quand la limite est atteinte (sous-bande 869,4 - 869,65 MHz)",6.4,col=GR)
f.savefig(OUT+"duty10.png",facecolor=BG);plt.close(f)
print("ok")
