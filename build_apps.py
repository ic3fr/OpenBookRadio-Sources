import sys; sys.path.insert(0,"guide")
import lib
lib.DOC = "booklet"  # livret : pied de page avec lib.VERSION, pas les versions des parties du livre
lib.fix = lambda t: t
lib.linknums = lambda t: t
from lib import *
import c15
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak, NextPageTemplate
import covers_ov
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
STATE["pages"]={}
T=ParagraphStyle("t",fontName="DV-B",fontSize=26,leading=32,textColor=colors.HexColor(CHAPS[9][3]))
S=ParagraphStyle("s",fontName="DV",fontSize=12,leading=17,textColor=colors.HexColor("#2A213F"))
def cover():
    return [Spacer(1,1),NextPageTemplate("body"),PageBreak(),Spacer(1,60*mm),Paragraph("OpenBookRadio",S),Spacer(1,4*mm),Paragraph("Livret : les applications overlay",T),Spacer(1,6*mm),
            Paragraph("UV-K1 · UV-K5 V3 — toutes les applications overlay de F4HWN (Labs) et de la communauté, avec leur écran, leurs touches et leur rôle.",S),Spacer(1,8*mm),
            Paragraph("Extrait de l'annexe UV-K1 / UV-K5 V3 du « Guide d'écoute radio » (OpenBookRadio) : fiches K17 à K21b. Les numéros de fiche cités renvoient au livre complet. "
                      "Cadre vert : réception seule ; cadre rouge : l'application peut émettre (licence nécessaire).",S),Spacer(1,4*mm),
            Paragraph("Gratuit, non commercial, ne pas vendre · licence Creative Commons BY-NC-SA 4.0.",S),PageBreak()]
def build(out):
    STATE.update(ch=None,num="",title="",sub="",badge="",_outch=None)
    doc=BaseDocTemplate(out,pagesize=A4,title="OpenBookRadio - Livret applications overlay",author="ic3ric4 (ic3fr)",leftMargin=MX,rightMargin=MX,topMargin=34*mm,bottomMargin=17*mm)
    body=Frame(MX,17*mm,FW,PH-34*mm-17*mm,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
    tiny=Frame(0,0,10,10,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="img",frames=[tiny],onPage=lambda c,d: covers_ov.draw(c,version=VER)),PageTemplate(id="back",frames=[tiny],onPage=lambda c,d: covers_ov.draw_back(c)),PageTemplate(id="body",frames=[body],onPageEnd=draw_page)])
    st=c15.story()
    if st and st[0].__class__.__name__=="PageBreak": st=st[1:]
    doc.build(cover()+st+[NextPageTemplate("back"),PageBreak(),Spacer(1,1)]); return doc.page
out=sys.argv[1]
VER=sys.argv[2] if len(sys.argv)>2 else "Version V7.0"
lib.VERSION=VER+" · novembre 2026"
n=build(out); STATE["total"]=n; n=build(out); print("pages",n)
