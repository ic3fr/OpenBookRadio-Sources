import sys; sys.path.insert(0,"guide")
import lib
lib.DOC = "booklet"  # pied de page avec lib.VERSION
lib.fix = lambda t: t
lib.linknums = lambda t: t
from lib import *
import calt
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
STATE["pages"]={}
T=ParagraphStyle("t",fontName="DV-B",fontSize=26,leading=32,textColor=colors.HexColor("#5D4037"))
S=ParagraphStyle("s",fontName="DV",fontSize=12,leading=17,textColor=colors.HexColor("#2A213F"))
def cover():
    return [Spacer(1,60*mm),Paragraph("OpenBookRadio",S),Spacer(1,4*mm),Paragraph("Livret : les firmwares alternatifs",T),Spacer(1,6*mm),
            Paragraph("UV-K1 · UV-K1(8) · UV-K5 V3 — ce que fait chaque firmware, et s'il va avec le multiboot et les applications de Fusion.",S),Spacer(1,8*mm),
            Paragraph("Complément du « Guide d'écoute radio » (OpenBookRadio). Gratuit, non commercial, ne pas vendre · licence Creative Commons BY-NC-SA 4.0. Relevé du 14 novembre 2026.",S),PageBreak()]
def build(out):
    STATE.update(ch=None,num="",title="",sub="",badge="",_outch=None)
    doc=BaseDocTemplate(out,pagesize=A4,title="OpenBookRadio - Livret firmwares alternatifs",author="ic3ric4 (ic3fr)",leftMargin=MX,rightMargin=MX,topMargin=34*mm,bottomMargin=17*mm)
    body=Frame(MX,17*mm,FW,PH-34*mm-17*mm,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="body",frames=[body],onPageEnd=draw_page)])
    st=calt.story()[1:]
    doc.build(cover()+st); return doc.page
out=sys.argv[1]
lib.VERSION=(sys.argv[2] if len(sys.argv)>2 else "Version V7.0")+" · novembre 2026"
n=build(out); STATE["total"]=n; n=build(out); print("pages",n)
