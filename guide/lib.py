# -*- coding: utf-8 -*-
import re, os
MAN = os.environ.get("OBR_MAN") == "1" or os.environ.get("OBR_DOC", "all") == "all"  # édition avec la rubrique M (manuels des firmwares)
# Édition en tomes (V6.98 / V7, 14/11/2026) : OBR_TOMES=1 ; le fichier « all » est construit puis découpé par partie
# (T1 livre, T2 annexe UV-K sans les applications overlay, T4 manuels ; T3 = livret Overlay). Les renvois vers un autre tome restent écrits, sans lien.
TOMES = os.environ.get("OBR_TOMES") == "1"
HIDE = os.environ.get("OBR_HIDE", "k1[7-9]|k2[0-2]" if os.environ.get("OBR_TOMES") == "1" else "")  # fiches absentes de ce fichier (tome 3)
TOME_FILES = {"book": ("1", "FrOpenBookRadioLiteT1"), "uvk": ("2", "FrOpenBookRadioLiteUvkT2"), "ov": ("3", "FrOpenBookRadioLiteOverlayT3"), "man": ("4", "FrOpenBookRadioLiteManT4")}
DOC = os.environ.get("OBR_DOC", "all")  # book : livre principal ; uvk : annexe UV-K1 / UV-K5 V3 ; pro : annexe UV-K10 Pro
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (Paragraph, Spacer, Table, TableStyle, PageBreak, Flowable,
                                KeepTogether, Image as RLImage)
from PIL import Image as PILImage

IMG = "/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad/imgs/"
D = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", D + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DV-B", D + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DV-I", D + "DejaVuSans-Oblique.ttf"))
pdfmetrics.registerFont(TTFont("DV-BI", D + "DejaVuSans-BoldOblique.ttf"))
pdfmetrics.registerFont(TTFont("DVM", D + "DejaVuSansMono.ttf"))
pdfmetrics.registerFont(TTFont("DVM-B", D + "DejaVuSansMono-Bold.ttf"))
addMapping("DV", 0, 0, "DV"); addMapping("DV", 1, 0, "DV-B")
addMapping("DV", 0, 1, "DV-I"); addMapping("DV", 1, 1, "DV-BI")
addMapping("DVM", 0, 0, "DVM"); addMapping("DVM", 1, 0, "DVM-B")
addMapping("DVM", 0, 1, "DVM"); addMapping("DVM", 1, 1, "DVM-B")

W, PH = A4
MX = 12 * mm
FW = W - 2 * MX
NAVY = colors.HexColor("#0B2A4A")
INK = colors.HexColor("#1B1F23")
GREY = colors.HexColor("#5F6B76")
RULE = colors.HexColor("#D5DAE0")

# (numéro, nom court, nom long, couleur, couleur du texte)
# Créateurs originaux, affichés en pied de page, à droite, en gris clair (par numéro de fiche)
_F = "F4HWN (Armel)"
CREDITS = {
    "6": "CHIRP : Dan Smith (KK7DS)",
    "14": "acarsdec : Thierry Leconte (F4ICR)",
    "18": "auto_rx, SondeHub : Mark Jessop (VK5QI)",
    "19": "rtl_433 : Benjamin Larsson et contributeurs",
    "20": "Meshtastic : Kevin Hester et la communauté",
    "26": "FT8, WSPR : Joe Taylor (K1JT), Steve Franke (K9AN)",
    "29": "APRS : Bob Bruninga (WB4APR)",
    "30": "KISS : Mike Chepponis (K3MC), Phil Karn (KA9Q)",
    "31": "SSTV : Copthorne Macdonald",
    "K02": "Multiboot : " + _F, "K03": "Fusion, Labs, UV Studio : " + _F,
    "K09": "Fusion : " + _F + " et muzkr", "K11": "Labs : " + _F,
    "K13": "Sonic : Robby69400", "K14": "GOGUFW : Gogu-Qs", "K15": "Brass : NR7Y",
    "K17": "Applications Labs : " + _F + " et contributeurs", "K18": "Applications Labs : " + _F + " et contributeurs",
    "K19": "Applications Labs : " + _F + " et contributeurs", "K20": "Applications Labs : " + _F + " et contributeurs",
    "K21": "Applications Labs : " + _F + " et contributeurs",
    "M01": "Manuel Sonic : Robby69400 (Apache 2.0)", "M02": "Manuel GOGUFW : Gogu-Qs (Apache 2.0)",
    "M03": "Manuel Brass : NR7Y et contributeurs (CC BY-NC-SA 4.0)", "M04": "Guide Falcon 4K v3.2.0 : P-E-lab (Apache 2.0)",
}
PART_VER = {"book": "Livre V6.98", "uvk": "Annexe UV-K1 / UV-K5 V3 V6.98", "man": "Annexe Manuels V6.98", "pro": "Annexe UV-K10 Pro V1.0"}  # une version par partie
VERSION = (PART_VER.get(DOC, "Version V6.0") if DOC != "all" else PART_VER["book"]) + (" · édition avec manuels" if MAN and DOC != "all" else "") + " · novembre 2026"
PARTS = {"book", "uvk", "man", "pro"}  # parties présentes dans le fichier construit (build.py le règle d'après les « @partie »)
PART_NAME = {"book": "Livre", "uvk": "Annexe UV-K1 / UV-K5 V3", "man": "Annexe Manuels", "pro": "Annexe UV-K10 Pro"}

CHAPS = [
    ("1", "Démarrer", "Bien démarrer", "#7ED08A", "#12361A"),
    ("2", "Bandes", "Où écouter : les bandes", "#111111", "#FFFFFF"),
    ("3", "Aviation", "Aviation", "#0E9AA7", "#FFFFFF"),
    ("4", "Mer", "Mer et voies navigables", "#3A4FB5", "#FFFFFF"),
    ("5", "Sondes", "Sondes et autres fréquences", "#E0338F", "#FFFFFF"),
    ("6", "Urgences", "Urgences et sécurité", "#C62828", "#FFFFFF"),
    ("7", "Modes DATA", "Modes DATA et images", "#7B3FA0", "#FFFFFF"),
    ("8", "Langage", "Langage radio : codes et conventions", "#546E7A", "#FFFFFF"),
    ("R", "Réglementation", "Réglementation et émission (selon le pays)", "#6D4C41", "#FFFFFF"),
    ("K", "UV-K1 / K5 V3", "UV-K1 / UV-K5 V3 et applications overlay", "#EF6C00", "#FFFFFF"),
    ("10", "DIY", "DIY : antennes, radios, énergie", "#827717", "#FFFFFF"),
    ("9", "Aller plus loin", "Aller plus loin", "#F9A825", "#3B2F00"),
    ("P", "UV-K10 Pro", "UV-K10 Pro", "#B39DDB", "#1F1147"),
    ("M", "Manuels", "Manuels et tutoriels", "#00695C", "#FFFFFF"),
    ("L", "Livret", "Firmwares alternatifs", "#5D4037", "#FFFFFF"),
]
# ordre d'affichage (frise, couverture, sommaire) selon la partie
PART_ORDER = {"book": [0, 1, 2, 3, 4, 5, 6, 7, 11, 10, 8],  # chapitres 1 à 10, puis la rubrique R (réglementation)
              "uvk": [9] if DOC == "all" else ([9, 13] if MAN else [9]),  # annexe UV-K1 / UV-K5 V3 (avec M dans l'ancien mode uvk)
              "man": [13],  # annexe Manuels (partie 3 du livre intégré, depuis le 5/11/2026)
              "pro": [12]}
ORDER = PART_ORDER["book" if DOC == "all" else DOC]


def part_of(key):
    """Partie d'une fiche d'après sa clé : k… et m… annexe UV-K ; p… annexe Pro ; le reste, livre."""
    k = str(key).lower()
    if k[:1] == "m":
        return "man" if DOC == "all" else "uvk"
    return "uvk" if k[:1] == "k" else "pro" if k[:1] == "p" else "book"


def cur_part():
    return STATE.get("part") or ("book" if DOC == "all" else DOC)


def cur_order():
    return PART_ORDER.get(cur_part(), ORDER)


def rel_page(absp, part=None):
    """Numéro de page dans la partie (la numérotation repart à 1 au début de chaque partie)."""
    part = part or cur_part()
    st = STATE.get("part_start", {}).get(part, 1)
    return absp - st + 1


def part_len(part):
    ps = STATE.get("part_start", {})
    tot = STATE.get("total") or 0
    if not ps or not tot:
        return None
    seq = sorted(ps.items(), key=lambda x: x[1])
    for i, (p, st) in enumerate(seq):
        if p == part:
            end = seq[i + 1][1] - 2 if i + 1 < len(seq) else tot - 1  # la 4e de couverture de la partie ne compte pas
            return end - st + 1
    return None


def chap_kind(i):
    c = CHAPS[i][0]
    return "Livret" if c == "L" else "Rubrique" if c in ("M", "R") else "Annexe" if c in ("K", "P") else "Chapitre"


def chlab(i):
    k = chap_kind(i)
    if k in ("Livret", "Annexe"):
        return k.upper() + " · " + CHAPS[i][2].upper()
    return k.upper() + " " + CHAPS[i][0] + " · " + CHAPS[i][2].upper()


def chap_color(i):
    return colors.HexColor(CHAPS[i][3])


def tint(c, a=0.12):
    return colors.Color(c.red, c.green, c.blue, alpha=a)


# état global : chapitre en cours de construction (histoire) et de dessin (pages)
BUILD = {"ch": 0}
STATE = {"ch": None, "num": "", "title": "", "sub": "", "badge": "", "pages": {}, "total": 0}


_NUM = r"(?:DIY\d{2}|[KkMmRrPp]\d{2}b?|\d+(?:\s?(?:bis|ter|quater))?)"
_LINK_COL = "#1A5FB4"
_REF = re.compile(r"(?i)\b(fiches?)(\s+)(" + _NUM + r")((?:\s*(?:,|et|à)\s*" + _NUM + r")*)")


def _key(n):
    return re.sub(r"\s", "", n.lower())


def is_local(n):
    """La fiche n est-elle dans ce document ? Sinon, le renvoi reste écrit mais n'est pas cliquable."""
    k = _key(n)
    if HIDE and re.fullmatch(HIDE, k):
        return False
    if DOC == "all" and TOMES:
        return part_of(n) == cur_part()
    if DOC == "all":
        return part_of(n) in PARTS
    if DOC == "uvk":
        return k[:1] in ("k", "m")
    if DOC == "pro":
        return k[:1] == "p"
    return k[:1] not in ("k", "m", "p")


def link(n, text=None):
    """Lien interne cliquable vers la fiche n (clé : 17, 28, k22...) ; renvoi vers un autre fichier : texte en italique gris."""
    if not is_local(n):
        return f'<font color="#5F6B76"><i>{text or n}</i></font>'
    return f'<a href="#{_key(n)}" color="{_LINK_COL}"><u>{text or n}</u></a>'


def linknums(t):
    """Transforme chaque numéro de fiche d'une cellule en lien."""
    return re.sub(r"\b(" + _NUM + r")\b", lambda m: link(m.group(1)), t)


def linkrefs(t):
    def rep(m):
        word, sp, n1, rest = m.groups()
        out = link(n1, f"{word}{sp}{n1}")
        out += re.sub(r"(" + _NUM + r")", lambda x: link(x.group(1)), rest)
        return out
    return _REF.sub(rep, t)


def fix(t):
    return linkrefs(re.sub(r"&(?!amp;|lt;|gt;|#)", "&amp;", t))


def S(name, **kw):
    base = dict(fontName="DV", fontSize=8.4, leading=11.4, textColor=INK)
    base.update(kw)
    return ParagraphStyle(name, **base)


st_p = S("p")
st_b = S("b", leftIndent=10, bulletIndent=1, spaceAfter=1.4)
st_cell = S("cell", fontSize=7.4, leading=9.6)
st_cellb = S("cellb", fontSize=7.4, leading=9.6, fontName="DV-B")
st_head = S("head", fontSize=7.4, leading=9.6, fontName="DV-B", textColor=colors.white)
st_note = S("note", fontSize=8, leading=10.8)
st_cap = S("cap", fontSize=7, leading=9, textColor=GREY, fontName="DV-I")
st_code = S("code", fontName="DVM", fontSize=7.2, leading=9.4)


def cc():
    c = chap_color(BUILD["ch"])
    if 0.299 * c.red + 0.587 * c.green + 0.114 * c.blue > 0.6:
        c = colors.Color(c.red * 0.55, c.green * 0.55, c.blue * 0.55)
    return c


def P(t, s=st_p):
    return Paragraph(fix(t), s)


def Cap(t):
    return Paragraph(fix(t), st_cap)


def H(t):
    st = S("h", fontName="DV-B", fontSize=11, leading=14, textColor=cc(), spaceBefore=8, spaceAfter=3, keepWithNext=1)
    return Paragraph(fix(t), st)


def Bul(items):
    return [Paragraph(fix(t), st_b, bulletText="•") for t in items]


def Sp(h=4):
    return Spacer(1, h)


def Tab(rows, fr, head=True, bold_first=True, zebra=True, hl_rows=(), spans=()):
    tot = float(sum(fr))
    widths = [FW * f / tot for f in fr]
    data = []
    fcols = [i for i, c in enumerate(rows[0]) if head and str(c).strip().lower() in ("fiche", "fiches")]
    for ri, row in enumerate(rows):
        r = []
        for ci, cell in enumerate(row):
            if ri > 0 and ci in fcols:
                cell = linknums(cell)
            if head and ri == 0:
                r.append(Paragraph(fix(cell), st_head))
            else:
                r.append(Paragraph(fix(cell), st_cellb if (bold_first and ci == 0) else st_cell))
        data.append(r)
    t = Table(data, colWidths=widths, repeatRows=1 if head else 0)
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5), ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 2.4), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.4),
        ("LINEBELOW", (0, 0), (-1, -1), 0.3, RULE),
    ]
    if head:
        style.append(("BACKGROUND", (0, 0), (-1, 0), NAVY))
    if zebra:
        for i in range(1 if head else 0, len(rows)):
            if (i % 2 == 0):
                style.append(("BACKGROUND", (0, i), (-1, i), tint(cc(), 0.10)))
    for i in hl_rows:
        style.append(("BACKGROUND", (0, i), (-1, i), tint(cc(), 0.25)))
    for i in spans:
        style.append(("SPAN", (0, i), (-1, i)))
    t.setStyle(TableStyle(style))
    return t


def Sec(title, rows, fr):
    """tableau avec bandeau de section (ligne de titre pleine largeur)"""
    return Tab([[title] + [""] * (len(rows[0]) - 1)] + rows, fr)


def NotesBox(n=7, title="Notes personnelles"):
    """Zone à lignes vides pour ajouter des informations à la main ou plus tard."""
    t = Table([[""] for _ in range(n)], colWidths=[FW], rowHeights=[7.5 * mm] * n)
    t.setStyle(TableStyle([("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE)]))
    return [H(title), t]


def Note(title, text):
    t = Table([[Paragraph(fix(f"<b>{title}</b> {text}"), st_note)]], colWidths=[FW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), tint(cc(), 0.13)),
        ("LINEBEFORE", (0, 0), (0, -1), 2.4, cc()),
        ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 4.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
    ]))
    return t


def Code(text):
    lines = "<br/>".join(fix(l).replace(" ", "&nbsp;") for l in text.strip("\n").split("\n"))
    t = Table([[Paragraph(lines, st_code)]], colWidths=[FW])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EEF1F5")),
        ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def Kpi(items):
    """bandeau de chiffres clés : liste de (valeur, légende)"""
    n = len(items)
    st_v = S("kv", fontName="DV-B", fontSize=12, leading=14, textColor=cc(), alignment=1)
    st_l = S("kl", fontSize=6.8, leading=8.6, textColor=GREY, alignment=1)
    row = [[Paragraph(fix(v), st_v) for v, _ in items], [Paragraph(fix(l), st_l) for _, l in items]]
    t = Table(row, colWidths=[FW / n] * n)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), tint(cc(), 0.09)),
        ("LINEAFTER", (0, 0), (-2, -1), 0.4, colors.white),
        ("TOPPADDING", (0, 0), (-1, 0), 5), ("BOTTOMPADDING", (0, 0), (-1, 0), 0),
        ("TOPPADDING", (0, 1), (-1, 1), 1), ("BOTTOMPADDING", (0, 1), (-1, 1), 5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return t


def Img(name, width=None, caption=None, max_h=None):
    path = IMG + name
    iw, ih = PILImage.open(path).size
    w = width or FW
    h = w * ih / iw
    if max_h and h > max_h:
        w = w * max_h / h
        h = max_h
    im = RLImage(path, width=w, height=h)
    im.hAlign = "CENTER"
    if not caption:
        return im
    out = [im]
    if caption:
        out.append(Cap(caption))
    return KeepTogether(out)


class Marker(Flowable):
    """Pose le contexte (chapitre, titre) de la page où il tombe et note sa page de départ."""

    def __init__(self, key, ch, num, title, sub, badge):
        Flowable.__init__(self)
        self.key, self.ch, self.num, self.title, self.sub, self.badge = key, ch, num, title, sub, badge
        self.width = self.height = 0

    def wrap(self, aw, ah):
        return 0, 0

    def draw(self):
        STATE.update(ch=self.ch, num=self.num, title=self.title, sub=self.sub, badge=self.badge)
        STATE["pages"][self.key] = self.canv.getPageNumber()
        c = self.canv
        c.bookmarkPage(self.key)
        if STATE.get("_outch") != self.ch:
            STATE["_outch"] = self.ch
            c.addOutlineEntry((f"{chap_kind(self.ch)} · {CHAPS[self.ch][2]}" if chap_kind(self.ch) in ("Annexe", "Livret") else f"{chap_kind(self.ch)} {CHAPS[self.ch][0]} · {CHAPS[self.ch][2]}"), self.key, level=0)
        c.addOutlineEntry(f"Fiche {self.num} · {self.title}", self.key, level=1)


def Fiche(key, ch, num, title, sub, badge):
    """Début de fiche : saut de page + marqueur ; fixe la couleur de chapitre pour la suite."""
    out = []
    if BUILD.pop("fill_prev", None):  # la fiche précédente a été allongée par son bandeau : on remplit le vide de sa dernière page
        out.append(FillNotes())
    BUILD["ch"] = ch
    out += [PageBreak(), Marker(key, ch, num, title, sub, badge)]
    if BANNER_ON and key in BANNERS and DOC != "booklet" and os.path.exists(IMG + "ia/src/" + BANNERS[key][0]):
        if _grew(key):
            BUILD["fill_prev"] = True
        out += [Banner(key), Spacer(1, 2.5 * mm)]
    if key in WFIMG and os.path.exists(IMG + WFIMG[key][0]):  # vignette « à quoi ça ressemble » tirée de la fiche 7
        out += [Img(WFIMG[key][0], width=FW, max_h=30 * mm, caption=WFIMG[key][1] + " (simulation, fiche 6)."), Spacer(1, 1 * mm)]
    return out


# vignettes waterfall des fiches DATA (chapitre 7), reprises de la fiche 7 (gen/gen_modulations.py)
WFIMG = {
    "30": ("mod_ft8.jpg", "FT8 sur le waterfall : des bandes de 50 Hz qui durent 12,6 s et reviennent toutes les 15 s"),
    "33": ("mod_rtty.jpg", "RTTY sur le waterfall : deux traits parallèles à 170 Hz d'écart"),
    "34": ("mod_selcall.jpg", "Selcall CCIR sur le waterfall : cinq tonalités en escalier, 100 ms chacune"),
    "36": ("mod_afsk.jpg", "APRS (AFSK 1200 bauds) dans le son du récepteur FM : une bande de 1200 à 2200 Hz, en salves"),
    "37": ("mod_afsk.jpg", "Ce que le TNC reçoit : l'AFSK 1200 bauds, deux tonalités à 1200 et 2200 Hz"),
    "38": ("mod_sstv.jpg", "SSTV sur le waterfall : tops de synchro à 1200 Hz et image entre 1500 et 2300 Hz"),
    "39": ("mod_fax.jpg", "Fax météo sur le waterfall : 1500 Hz pour le noir, 2300 Hz pour le blanc"),
    "41": ("mod_texte.jpg", "Un texte dessiné dans le waterfall : chaque ligne de l'image devient un groupe de tonalités"),
    "45": ("mod_elt.jpg", "Une cible typique de Sig Finder, la sirène ELT sur 121,5 MHz : porteuse et bandes latérales qui glissent"),
    "46": ("mod_pocsag.jpg", "POCSAG sur le waterfall : deux traits pendant le préambule, puis une bande pleine"),
    "47": ("mod_4fsk.jpg", "Voix numérique en 4FSK (DMR, C4FM, NXDN) : un bloc plein, souvent en salves"),
}


# Bandeaux seulement dans le livre plein poids (OBR_BANNERS=1) ; jamais dans la Lite, l'EssentialPrint, l'EPUB ni les livrets.
BANNER_ON = os.environ.get("OBR_BANNERS", "0") == "1"
# Pages de départ des fiches relevées par la construction sans bandeaux (OBR_PAGES_OUT), pour savoir quelles fiches s'allongent.
import json as _json
try:
    PAGES_REF = _json.load(open(os.environ["OBR_PAGES_REF"])) if os.environ.get("OBR_PAGES_REF") else {}
except Exception:
    PAGES_REF = {}


def _len(key, pages):
    if key not in pages:
        return None
    p = pages[key]; nxt = [v for v in pages.values() if v > p]
    return (min(nxt) - p) if nxt else None


def _grew(key):
    a, b = _len(key, PAGES_REF), _len(key, STATE.get("pages", {}))
    return a is not None and b is not None and b > a


class FillNotes(Flowable):
    """Zone « Notes personnelles » qui remplit le bas de la dernière page d'une fiche (rien si la place manque)."""
    def wrap(self, aw, ah):
        self.w = aw; self.h = ah - 1 * mm if ah > 32 * mm else 0
        return aw, self.h

    def draw(self):
        if not self.h:
            return
        c = self.canv; top = self.h - 6 * mm
        c.setFont("DV-B", 11); c.setFillColor(cc()); c.drawString(0, top, "Notes personnelles")
        c.setStrokeColor(RULE); c.setLineWidth(0.4); y = top - 8 * mm
        while y > 2 * mm:
            c.line(0, y, self.w, y); y -= 7.5 * mm


# Bandeaux d'illustration en haut de fiche (images IA de l'auteur, 6/11/2026, recadrées en 3,4:1 ; fiche 11 en 3:2)
BANNER_CAP = "Illustration générée par IA"
# fichier, centre vertical du recadrage (fraction de la hauteur de l'image d'origine)
BANNERS = {"2": ("ia_02_reglages.jpg", .64), "5": ("ia_05_signal.jpg", .60), "12": ("ia_10_broadcast.jpg", .74),
           "13": ("ia_11_radio_libre.jpg", .63), "14": ("ia_12_aviation.jpg", .55), "20": ("ia_17_marine.jpg", .55),
           "28": ("ia_24_urgence.jpg", .54), "29": ("ia_25_balise.jpg", .74), "36": ("ia_29_aprs.jpg", .64),
           "38": ("ia_31_sstv.jpg", .37), "39": ("ia_32_fax_meteo.jpg", .66), "42": ("ia_34_satcom.jpg", .60),
           "51": ("ia_39_morse.jpg", .66), "9": ("ia_07bis_kit.jpg", .28), "r02": ("ia_r02_pace.jpg", .61),
           "diy01": ("ia_diy01_atelier.jpg", .59), "diy16": ("ia_diy16_solaire.jpg", .66)}
# présentation : 1 = pleine largeur 40 mm, légende sur l'image ; 2 = pleine largeur 32 mm avec fondu vers le blanc ;
# 3 = pleine largeur 45 mm, filet couleur du chapitre dessous et légende sous l'image
# 4 (choix de l'auteur, 6/11) = modèle 1 collé sous l'en-tête bleu, filet couleur du chapitre, sans frise ni numéro sur cette page
BANNER_STYLE = int(os.environ.get("OBR_BANNER_STYLE", "4"))
# 4 = modèle 1 (40 mm, sans fondu, légende blanche sur l'image) collé sous l'en-tête, filet de 1,2 mm + 1 point
BANNER_H = {1: 40, 2: 32, 3: 45, 4: 40}
BANNER_LINE = 1.2 * mm + 1


def _banner_file(key, ratio):
    f, cy = BANNERS[key]
    out = IMG + "ia/c/%s_%d.jpg" % (f[:-4], round(ratio * 100))
    if not os.path.exists(out):
        im = PILImage.open(IMG + "ia/src/" + f).convert("RGB"); w, h = im.size
        ch = min(h, int(w / ratio)); y0 = max(0, min(h - ch, int(cy * h - ch / 2)))
        im.crop((0, y0, w, y0 + ch)).save(out, quality=86)
    return out


class Banner(Flowable):
    """Bandeau d'image sur toute la largeur de la page, juste sous l'en-tête de fiche."""
    def __init__(self, key):
        Flowable.__init__(self); self.key = key; self.st = BANNER_STYLE; self.ih = BANNER_H[self.st] * mm
        self.capg = 4 * mm if self.st == 3 else 0

    def wrap(self, aw, ah):
        if self.st == 4:  # l'image est dessinée par draw_page ; ici on réserve la place sous l'en-tête (25 + 1,2 + 32 mm, cadre à 34 mm)
            return aw, 25 * mm + BANNER_LINE + self.ih - 34 * mm + 3 * mm
        return aw, self.ih + self.capg

    def draw(self):
        c = self.canv; x0 = -MX; y = self.capg
        if self.st == 4:
            STATE.setdefault("banner_pg", {})[c.getPageNumber()] = self.key
            return
        c.drawImage(_banner_file(self.key, W / self.ih), x0, y, W, self.ih)
        if self.st == 2:  # fondu vers le blanc en bas
            n = 28
            for k in range(n):
                a = (1 - k / n) ** 1.6
                c.setFillColor(colors.Color(1, 1, 1, alpha=a)); c.rect(x0, y + k * self.ih * 0.45 / n, W, self.ih * 0.45 / n + 0.2, stroke=0, fill=1)
        if self.st in (1, 2):
            c.setFont("DV", 5.6); c.setFillColor(colors.Color(1, 1, 1, alpha=0.85) if self.st == 1 else GREY)
            c.drawRightString(x0 + W - 12 * mm, y + (2 * mm if self.st == 1 else 1 * mm), BANNER_CAP)
        if self.st == 3:
            c.setFillColor(cc()); c.rect(x0, y - 0.9 * mm, W, 0.9 * mm, stroke=0, fill=1)
            c.setFont("DV", 6); c.setFillColor(GREY); c.drawRightString(FW, 0.6 * mm, BANNER_CAP)


def draw_page(c, doc):
    """En-tête (bandeau marine + frise colorée) et pied de page, dessinés en fin de page."""
    c.saveState()
    ch = STATE["ch"]
    band_h = 25 * mm
    c.setFillColor(NAVY)
    c.rect(0, PH - band_h, W, band_h, stroke=0, fill=1)
    if ch is not None:
        col = chap_color(ch)
        c.setFillColor(colors.white)
        fs = 17
        _lab = chlab(ch)
        _maxw = FW - pdfmetrics.stringWidth(_lab, "DV-B", 7) - 12
        while pdfmetrics.stringWidth(STATE["title"], "DV-B", fs) > min(FW * 0.62, _maxw) and fs > 11:
            fs -= 0.5
        c.setFont("DV-B", fs)
        c.drawString(MX, PH - 12.5 * mm, STATE["title"])
        # niveau de la fiche (pastilles), en haut à droite sous le numéro
        import levels as _lv
        _lvl = _lv.level(STATE.get("num"))
        _lvw = 0
        if _lvl:
            _txt = "Niveau " + _lv.NAMES[_lvl]
            c.setFont("DV", 6.6)
            _tw = pdfmetrics.stringWidth(_txt, "DV", 6.6)
            _x = W - MX - _tw
            c.setFillColor(colors.HexColor("#C9D6E4"))
            c.drawString(_x, PH - 18.0 * mm, _txt)
            for _i in range(3):
                _cx = _x - 2.6 * mm - (2 - _i) * 3.3 * mm
                if _i < _lvl:
                    c.setFillColor(colors.HexColor(_lv.COLORS[_lvl])); c.circle(_cx, PH - 17.25 * mm, 1.25 * mm, stroke=0, fill=1)
                else:
                    c.setStrokeColor(colors.HexColor("#C9D6E4")); c.setLineWidth(0.5); c.circle(_cx, PH - 17.25 * mm, 1.25 * mm, stroke=1, fill=0)
            _lvw = _tw + 13 * mm
        _sfs = 8.2
        while _lvw and pdfmetrics.stringWidth(STATE["sub"], "DV", _sfs) > FW - _lvw - 3 * mm and _sfs > 6.4:
            _sfs -= 0.2
        c.setFont("DV", _sfs)
        c.setFillColor(colors.HexColor("#C9D6E4"))
        c.drawString(MX, PH - 18.3 * mm, STATE["sub"])
        c.setFont("DV-B", 7)
        c.setFillColor(colors.white)
        c.drawRightString(W - MX, PH - 9.5 * mm, chlab(ch))
        c.setFont("DV", 7)
        c.setFillColor(colors.HexColor("#C9D6E4"))
        c.drawRightString(W - MX, PH - 13.6 * mm, f"Fiche {STATE['num']} · {STATE['badge']}")
        foot = f"Guide d'écoute radio · Fiche {STATE['num']} : {STATE['title']}"
    else:
        c.setFillColor(colors.white)
        c.setFont("DV-B", 13)
        c.drawString(MX, PH - 14 * mm, "Guide d'écoute radio")
        foot = "Guide d'écoute radio"
        col = colors.HexColor("#F9A825")
    _bk = STATE.get("banner_pg", {}).get(c.getPageNumber()) if BANNER_STYLE == 4 else None
    if _bk:  # page avec bandeau collé à l'en-tête : un filet de la couleur du chapitre, puis l'image (pas de frise ni de numéro)
        y0 = PH - band_h; lh = BANNER_LINE; ih = BANNER_H[4] * mm; yi = y0 - lh - ih
        c.setFillColor(col); c.rect(0, y0 - lh, W, lh, stroke=0, fill=1)
        c.drawImage(_banner_file(_bk, W / ih), 0, yi, W, ih)
        c.setFont("DV", 5.6); c.setFillColor(colors.Color(1, 1, 1, alpha=0.85)); c.drawRightString(W - 12 * mm, yi + 2 * mm, BANNER_CAP)
        _ord = []
    else:
        _ord = cur_order()
    # frise : une couleur par chapitre, le chapitre courant en plus grand
    n = len(_ord) or 1
    gap = 1.1 * mm
    seg = (FW - gap * (n - 1)) / n
    y0 = PH - band_h
    for k, i in enumerate(_ord):
        num, nom, long_, bg, fg = CHAPS[i]
        x = MX + k * (seg + gap)
        act = (i == ch)
        h = 6.4 * mm if act else 1.5
        c.setFillColor(colors.HexColor(bg) if (act or ch is None) else colors.Color(
            colors.HexColor(bg).red, colors.HexColor(bg).green, colors.HexColor(bg).blue, alpha=0.65))
        c.rect(x, y0 - h, seg, h, stroke=0, fill=1)
        if act:
            c.setFillColor(colors.HexColor(fg))
            c.setFont("DV-B", 9)
            c.drawCentredString(x + seg / 2, y0 - h + 2.1 * mm, num)
    # pied
    c.setStrokeColor(RULE)
    c.setLineWidth(0.5)
    c.line(MX, 14 * mm, W - MX, 14 * mm)
    c.setFillColor(GREY)
    c.setFont("DV", 7)
    c.drawString(MX, 9.5 * mm, foot)
    _pt = cur_part()
    if DOC == "all":
        tot = part_len(_pt)
        pno = rel_page(doc.page, _pt)
        _pre = "" if _pt == "book" else PART_NAME[_pt] + " · "
    else:
        tot, pno, _pre = STATE["total"], doc.page, ""
    c.setFont("DV-B", 7)
    c.drawRightString(W - MX, 9.5 * mm, _pre + f"Page {pno}" + (f" / {tot}" if tot else ""))
    c.setFont("DV", 6.2)
    c.setFillColor(GREY)
    _ver = (PART_VER[_pt] + " · novembre 2026") if DOC == "all" else VERSION
    c.drawCentredString(W / 2, 5.2 * mm, _ver)
    cred = CREDITS.get(str(STATE.get("num")))
    if cred and ch is not None:
        fs = 6.2
        room = (W - MX) - (W / 2 + pdfmetrics.stringWidth(_ver, "DV", 6.2) / 2) - 5 * mm
        while pdfmetrics.stringWidth(cred, "DV", fs) > room and fs > 4.8:
            fs -= 0.2
        c.setFont("DV", fs)
        c.drawRightString(W - MX, 5.2 * mm, cred)
    if ch is not None:
        # liseré de couleur sur le bord droit (3 mm) et triangle avec le numéro de fiche (repérage à l'impression)
        c.setFillColor(chap_color(ch))
        c.rect(W - 3 * mm, 0, 3 * mm, PH, stroke=0, fill=1)
        T = 15 * mm
        p = c.beginPath()
        p.moveTo(W, 0); p.lineTo(W - T, 0); p.lineTo(W, T); p.close()
        c.drawPath(p, stroke=0, fill=1)
        num = str(STATE["num"]).upper()
        c.setFillColor(colors.HexColor(CHAPS[ch][4]))
        c.setFont("DV-B", 9.5 if len(num) <= 3 else 8 if len(num) == 4 else 7)
        c.drawRightString(W - 2.2 * mm, 2.6 * mm, num)
    c.restoreState()
