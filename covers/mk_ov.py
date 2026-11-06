import sys; sys.path.insert(0,"/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad/guide")
from lib import *
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from PIL import Image
SCR="/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad/"
CX=float(sys.argv[1]) if len(sys.argv)>1 else 0.5
def draw(c):
    p=SCR+"cover_overlay_bg.png"; iw,ih=Image.open(p).size; sc=max(W/iw,PH/ih)
    c.drawImage(p,(W-iw*sc)/2,(PH-ih*sc)/2,iw*sc,ih*sc)
    cx=W*CX
    def ctr(y,txt,font,size,cs=0):
        w=pdfmetrics.stringWidth(txt,font,size)+cs*(len(txt)-1); x=cx-w/2
        for col,dx in ((colors.Color(0,0,0,alpha=0.5),0.6*mm),(colors.white,0)):
            c.setFillColor(col); t=c.beginText(x+dx,y-dx); t.setFont(font,size); t.setCharSpace(cs); t.textOut(txt); c.drawText(t)
        return w
    c.setStrokeColor(colors.Color(1,1,1,alpha=0.75)); c.setLineWidth(0.7)
    y=PH*0.925; w=ctr(y,"ANNEXE","DV",15,cs=3)
    c.line(cx-48*mm,y+2*mm,cx-w/2-4*mm,y+2*mm); c.line(cx+w/2+4*mm,y+2*mm,cx+48*mm,y+2*mm)
    ctr(PH*0.835,"OVERLAY","DV-B",50)
    ctr(PH*0.755,"APP","DV-B",50)
    y2=PH*0.715; ctr(y2,"APPLICATIONS UV-K1 · UV-K5 V3","DV",12,cs=1.4)
    c.line(cx-50*mm,y2-3.5*mm,cx+50*mm,y2-3.5*mm)
    ctr(y2-10*mm,"Installer  •  Utiliser  •  Décoder","DV",10.5)
if __name__=="__main__":
    c=canvas.Canvas(SCR+"covers/couv_overlay_app.pdf",pagesize=A4); draw(c); c.save()
