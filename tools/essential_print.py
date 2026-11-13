# -*- coding: utf-8 -*-
"""EssentialPrint : page de garde + 14 pages tirées du livre Lite (fiche 1 page 1, fiche 6 : les deux pages de la méthode, fiches 11, 12 région 1, 27, 28, 48).
Usage : python3 essential_print.py LIVRE_LITE.pdf SORTIE.pdf VERSION"""
import sys, io, pypdf
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
SRC, OUT, VER = sys.argv[1:4]
pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DV-B", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
r = pypdf.PdfReader(SRC); o = {}


def walk(x):
    for y in x:
        if isinstance(y, list): walk(y)
        else: o[y.title] = r.get_destination_page_number(y)
walk(r.outline)
ks = sorted(o, key=o.get)


def span(prefix, first_only=False):
    for i, k in enumerate(ks):
        if k.startswith(prefix):
            a = o[k]; b = o[ks[i + 1]] - 1
            n = 1 if first_only is True else (first_only or 0)
            return (k, list(range(a, min(b + 1, a + n) if n else b + 1)))
    raise SystemExit("introuvable : " + prefix)


SEL = [("Fiche 1 ", True, "Ondes, propagation et antennes (première page : le spectre et la carte)"),
       ("Fiche 6 ", 2, "Visualiser un signal : la méthode (les 100 exemples restent dans le livre)"),
       ("Fiche 11 ", False, "Bandes radioamateur"),
       ("Fiche 12 · Bandes broadcast", False, "Bandes broadcast, région 1 (Europe, Afrique)"),
       ("Fiche 27 ", False, "Fréquences d'urgence"),
       ("Fiche 28 ", False, "Balises de détresse"),
       ("Fiche 49 ", False, "Morse, alphabet, codes Q et CB, préfixes")]
pages, rows = [], []
for pre, fo, lab in SEL:
    k, pp = span(pre, fo); n = pre[6:].split(" ·")[0].strip()
    rows.append((n, lab, len(pp))); pages += pp
NAVY = colors.HexColor("#0B2A4A")
b = io.BytesIO(); c = canvas.Canvas(b, pagesize=A4); W, H = A4
c.setFillColor(NAVY); c.rect(0, H - 60 * mm, W, 60 * mm, stroke=0, fill=1)
c.setFillColor(colors.white); c.setFont("DV-B", 26); c.drawString(20 * mm, H - 30 * mm, "L'essentiel à imprimer")
c.setFont("DV", 12); c.drawString(20 * mm, H - 40 * mm, "Guide d'écoute radio · OpenBookRadio")
c.setFillColor(colors.HexColor("#C9D6E4")); c.setFont("DV", 9.5)
c.drawString(20 * mm, H - 49 * mm, f"{len(pages)} pages à afficher au-dessus du bureau, pour le jour où il n'y a plus d'écran.")
c.setFillColor(NAVY); c.setFont("DV-B", 12); y = H - 78 * mm
c.drawString(20 * mm, y, "Ce qu'il y a dedans, et d'où ça vient"); y -= 10 * mm
for n, lab, k in rows:
    c.setFillColor(colors.HexColor("#FF8A3D")); c.roundRect(20 * mm, y - 2.2 * mm, 21 * mm, 7 * mm, 1.5 * mm, stroke=0, fill=1)
    c.setFillColor(colors.white); c.setFont("DV-B", 9.5); c.drawCentredString(30.5 * mm, y, "Fiche " + n)
    c.setFillColor(NAVY); c.setFont("DV", 10.5); c.drawString(45 * mm, y, lab)
    c.setFillColor(colors.HexColor("#6B6B7B")); c.setFont("DV", 9); c.drawRightString(W - 20 * mm, y, f"{k} page{'s' if k > 1 else ''}")
    y -= 11 * mm
c.setFillColor(colors.HexColor("#2A213F")); c.setFont("DV", 9.5); y -= 4 * mm
for line in ["Chaque page porte en bas le numéro de sa fiche : retrouve la suite, les explications et les renvois",
             "dans le livre complet (FrOpenBookRadio ou FrOpenBookRadioLite, même numéro de fiche).",
             "Conseil : imprime en couleur si possible, sinon en niveaux de gris ; les tableaux restent lisibles."]:
    c.drawString(20 * mm, y, line); y -= 5.5 * mm
c.setStrokeColor(colors.HexColor("#C9D6E4")); c.line(20 * mm, 18 * mm, W - 20 * mm, 18 * mm)
c.setFillColor(colors.HexColor("#6B6B7B")); c.setFont("DV", 7.5)
c.drawString(20 * mm, 12 * mm, f"Version {VER} · novembre 2026 · ic3ric4 (ic3fr)")
c.drawRightString(W - 20 * mm, 12 * mm, "Gratuit, non commercial, ne pas vendre · CC BY-NC-SA 4.0")
c.showPage(); c.save()
w = pypdf.PdfWriter(); w.add_page(pypdf.PdfReader(io.BytesIO(b.getvalue())).pages[0])
for p in pages:
    pg = w.add_page(r.pages[p])
    if "/Annots" in pg:  # on garde les liens web ; les renvois vers des fiches absentes de cette sélection sont retirés
        keep = [a for a in pg["/Annots"] if a.get_object().get("/A", {}).get("/S") == "/URI"]
        pg[pypdf.generic.NameObject("/Annots")] = pypdf.generic.ArrayObject(keep)
w.add_metadata({"/Title": "OpenBookRadio - L'essentiel à imprimer", "/Author": "ic3ric4 (ic3fr)"})
w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
w.write(OUT); print("ok", OUT, "pages de fiches :", len(pages), [p + 1 for p in pages])
