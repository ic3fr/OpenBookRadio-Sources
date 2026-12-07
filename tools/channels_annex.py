# -*- coding: utf-8 -*-
"""Annexe « Canaux » : tableaux imprimables, en petits caractères, des canaux du fichier de l'auteur (FUSIONV7Falcon_4K),
pour garder une source écrite en PDF.
Version française : gen/data/frcan.csv (original sans la liste du 49) ; autres langues : gen/data/intcan.csv (sans données françaises).
Groupes : PMR, CB, LPD, FreeNET, mer, données, satellites (dans cet ordre). Les autres canaux (aviation, radioamateur,
relais…) restent dans les fichiers CSV du kit.
Usage : python3 tools/channels_annex.py SORTIE.pdf VERSION [fr|en|…]
Langues : français pour la version française, anglais pour toutes les autres versions (demande de l'auteur) ;
commentaires anglais traduits segment par segment avec tr/book/kit_seg_en.json."""
import csv, os, re, sys, json
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, CondPageBreak

OUT, VER = sys.argv[1], sys.argv[2]
LG = sys.argv[3] if len(sys.argv) > 3 else "fr"
FR = LG == "fr"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = "/usr/share/fonts/truetype/dejavu/"
for n, f in (("DV", "DejaVuSans.ttf"), ("DV-B", "DejaVuSans-Bold.ttf"), ("DVM", "DejaVuSansMono.ttf")):
    pdfmetrics.registerFont(TTFont(n, D + f))

TXT = {
    "fr": dict(title="Annexe · Canaux", sub="PMR, CB, LPD, FreeNET, mer, données et satellites, à garder sur papier",
               intro="Tableaux tirés du fichier de canaux de l'auteur (CHIRP, firmware Falcon 4K), aussi dans le kit : frcan.csv. "
                     "Ils servent de source écrite le jour où il n'y a plus d'écran ni de fichier. Écoute seulement : dans le fichier, "
                     "l'émission est bloquée sur tous les canaux. Émettre demande un appareil agréé (PMR, CB, LPD) ou une licence.",
               cols=["N°", "Canal", "Fréquence (MHz)", "Mode", "Pas (kHz)", "Remarque"],
               groups={"pmr": "PMR446", "cb": "CB 27 MHz", "lpd": "LPD433", "freenet": "FreeNET", "mer": "Mer (VHF marine, AIS, bord)",
                       "data": "Données (ACARS, AIS, APRS, sondes, balises…)", "sat": "Satellites (ISS, radioamateur, météo, Orbcomm, UHF militaire)"},
               foot="Guide d'écoute radio · OpenBookRadio · Annexe Canaux", ver="Version", free="Gratuit, non commercial, ne pas vendre · CC BY-NC-SA 4.0",
               page="Page"),
    "en": dict(title="Annex · Channels", sub="PMR, CB, LPD, FreeNET, marine, data and satellites, to keep on paper",
               intro="Tables taken from the author's channel file (CHIRP, Falcon 4K firmware), also in the kit: intcan.csv. "
                     "They are a written source for the day there is no screen or file left. Listening only: in the file, "
                     "transmission is blocked on every channel. Transmitting needs an approved set (PMR, CB, LPD) or a licence.",
               cols=["No.", "Channel", "Frequency (MHz)", "Mode", "Step (kHz)", "Note"],
               groups={"pmr": "PMR446", "cb": "CB 27 MHz", "lpd": "LPD433", "freenet": "FreeNET", "mer": "Marine (VHF marine, AIS, on board)",
                       "data": "Data (ACARS, AIS, APRS, sondes, beacons…)", "sat": "Satellites (ISS, amateur, weather, Orbcomm, military UHF)"},
               foot="Radio listening guide · OpenBookRadio · Channels annex", ver="Version", free="Free, non-commercial, not for sale · CC BY-NC-SA 4.0",
               page="Page"),
}
# Demande de l'auteur (7/12/2026) : l'annexe existe seulement en français (version française) et en anglais (toutes les autres versions).
TL = "fr" if FR else "en"
T = TXT[TL]

SEG = {}
if not FR:
    p = os.path.join(ROOT, "tr", "book", "kit_seg_en.json")
    if os.path.exists(p): SEG = json.load(open(p, encoding="utf-8"))


def seg_tr(c):
    out = []
    for sg in c.split(" ; "):
        m = re.match(r"^(\[[A-Z]+\] )?(.*)$", sg); pre, body = m.group(1) or "", m.group(2)
        nums = re.findall(r"\d+(?:[.,]\d+)?", body); key = re.sub(r"\d+(?:[.,]\d+)?", "#", body)
        t = SEG.get(key, key)
        for n in nums: t = t.replace("#", n, 1)
        out.append(pre + t)
    return " ; ".join(out)


def group(r):
    l = int(r["Location"]); n = r["Name"].strip(); c = r["Comment"]
    if l <= 39: return "pmr"
    if 45 <= l <= 90: return "cb"
    if 96 <= l <= 163: return "mer"
    if 169 <= l <= 237: return "lpd"
    if 243 <= l <= 248: return "freenet"
    if 2087 <= l <= 2112 or c.startswith("[FAX]"): return "data"
    if 2118 <= l <= 2921: return "sat"
    return None


rows = list(csv.DictReader(open(os.path.join(ROOT, "gen", "data", "frcan.csv" if FR else "intcan.csv"), encoding="utf-8")))
G = {k: [] for k in ("pmr", "cb", "lpd", "freenet", "mer", "data", "sat")}
for r in rows:
    g = group(r)
    if g: G[g].append(r)

st_t = ParagraphStyle("t", fontName="DV-B", fontSize=15, leading=18, textColor=colors.HexColor("#1B1F23"))
st_s = ParagraphStyle("s", fontName="DV", fontSize=8.5, leading=11, textColor=colors.HexColor("#5F6B76"))
st_p = ParagraphStyle("p", fontName="DV", fontSize=7.5, leading=9.5)
st_h = ParagraphStyle("h", fontName="DV-B", fontSize=9.5, leading=12, textColor=colors.HexColor("#1A5FB4"), spaceBefore=4, spaceAfter=2)
st_c = ParagraphStyle("c", fontName="DV", fontSize=5.6, leading=6.6)
st_m = ParagraphStyle("m", fontName="DVM", fontSize=5.6, leading=6.6)
st_hd = ParagraphStyle("hd", fontName="DV-B", fontSize=5.8, leading=6.8, textColor=colors.white)
W, H = A4; MX = 11 * mm; FW = W - 2 * MX


def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def table(rs):
    data = [[Paragraph(h, st_hd) for h in T["cols"]]]
    for r in rs:
        c = r["Comment"].strip(); c = c if FR else seg_tr(c)
        data.append([Paragraph(r["Location"], st_m), Paragraph(esc(r["Name"].strip()), st_m), Paragraph(f'{float(r["Frequency"]):.5f}', st_m),
                     Paragraph(r["Mode"], st_m), Paragraph(f'{float(r["TStep"] or 0):g}', st_m), Paragraph(esc(c), st_c)])
    t = Table(data, colWidths=[9 * mm, 17 * mm, 19 * mm, 10 * mm, 10 * mm, FW - 65 * mm], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0B2545")),
                           ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#EEF1F5")]),
                           ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 0.8), ("BOTTOMPADDING", (0, 0), (-1, -1), 0.8),
                           ("LEFTPADDING", (0, 0), (-1, -1), 2), ("RIGHTPADDING", (0, 0), (-1, -1), 2),
                           ("LINEBELOW", (0, 0), (-1, -1), 0.2, colors.HexColor("#C9D1D9"))]))
    return t


def table_compact(rs, ncol=3):
    """groupes sans remarque : N°, canal, fréquence, mode, pas, en ncol blocs côte à côte"""
    per = -(-len(rs) // ncol); blocks = [rs[i * per:(i + 1) * per] for i in range(ncol)]
    hdr = [Paragraph(h, st_hd) for h in T["cols"][:5]]
    bw = FW / ncol; cw = [bw * f for f in (0.13, 0.27, 0.29, 0.14, 0.17)]
    data = [hdr * ncol]
    for i in range(per):
        line = []
        for b in blocks:
            if i < len(b):
                r = b[i]
                line += [Paragraph(r["Location"], st_m), Paragraph(esc(r["Name"].strip()), st_m), Paragraph(f'{float(r["Frequency"]):.5f}', st_m),
                         Paragraph(r["Mode"], st_m), Paragraph(f'{float(r["TStep"] or 0):g}', st_m)]
            else:
                line += [""] * 5
        data.append(line)
    t = Table(data, colWidths=cw * ncol, repeatRows=1)
    sty = [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0B2545")),
           ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#EEF1F5")]),
           ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 0.8), ("BOTTOMPADDING", (0, 0), (-1, -1), 0.8),
           ("LEFTPADDING", (0, 0), (-1, -1), 2), ("RIGHTPADDING", (0, 0), (-1, -1), 2),
           ("LINEBELOW", (0, 0), (-1, -1), 0.2, colors.HexColor("#C9D1D9"))]
    for k in range(1, ncol): sty.append(("LINEBEFORE", (5 * k, 0), (5 * k, -1), 1.2, colors.white))
    t.setStyle(TableStyle(sty))
    return t


def foot(c, doc):
    c.saveState(); c.setFont("DV", 6.2); c.setFillColor(colors.HexColor("#5F6B76"))
    c.drawString(MX, 7 * mm, f'{T["foot"]} · {T["ver"]} {VER}')
    c.drawRightString(W - MX, 7 * mm, f'{T["page"]} {doc.page}')
    c.restoreState()


doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=MX, rightMargin=MX, topMargin=11 * mm, bottomMargin=13 * mm,
                      title=T["title"], author="Aymeric (ic3ric4)")
doc.addPageTemplates([PageTemplate(id="p", frames=[Frame(MX, 13 * mm, FW, H - 24 * mm, id="f", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)], onPage=foot)])
s = [Paragraph(T["title"], st_t), Paragraph(T["sub"], st_s), Spacer(1, 3 * mm), Paragraph(T["intro"], st_p),
     Paragraph(T["free"], st_s), Spacer(1, 2 * mm)]
n = 0
for k in ("pmr", "cb", "lpd", "freenet", "mer", "data", "sat"):
    if not G[k]: continue
    compact = not any(r["Comment"].strip() for r in G[k])
    s += [CondPageBreak(25 * mm), Paragraph(f'{T["groups"][k]} · {len(G[k])}', st_h), table_compact(G[k]) if compact else table(G[k])]
    n += len(G[k])
doc.build(s)
print("ok", OUT, n, "canaux,", ", ".join(f"{k} {len(v)}" for k, v in G.items()))
