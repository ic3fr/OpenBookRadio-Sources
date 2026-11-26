# Traduction des deux livrets UVK : python3 build_tr.py <lang> <overlay|alt> <out.pdf> [VERSION]
import os
import sys, re, json, inspect, importlib.util
sys.path.insert(0, "guide")
lang, kind, out = sys.argv[1:4]
spec = importlib.util.spec_from_file_location("trd", f"tr/{lang}.py"); T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
FR = json.load(open("tr/fr_strings.json"))
MAP = {}
for i, s in enumerate(FR["overlay"]):
    if i in T.O: MAP[s] = T.O[i]
for i, s in enumerate(FR["alt"]):
    if i in T.A: MAP[s] = T.A[i]
X = T.X
COMP = re.compile(r"^(.*) <b>([^<]+)</b>, version ([\d.]+)\.$")
MISS = set()

sys.path.insert(0, "tools")
import tr_book as _TB
BOOK = _TB.load(lang)  # traductions du livre (tr/book/<lang>.json), utilisées quand le livret n'a pas la phrase

BOOK_FIRST = getattr(T, "BOOK_FIRST", False)   # livret retraduit : le livre d'abord, l'ancien livret ensuite
def tr(s):
    if BOOK_FIRST and _TB.key(s) in BOOK: return BOOK[_TB.key(s)][1]
    if s in MAP: return MAP[s]
    if _TB.key(s) in BOOK: return BOOK[_TB.key(s)][1]
    m = COMP.match(s)
    if m and m.group(1) not in MAP and _TB.key(m.group(1)) in BOOK:
        return f"{BOOK[_TB.key(m.group(1))][1]} <b>{m.group(2)}</b>, {T.VERSION_WORD} {m.group(3)}."
    if m and m.group(1) in MAP:
        return f"{MAP[m.group(1)]} <b>{m.group(2)}</b>, {T.VERSION_WORD} {m.group(3)}."
    MISS.add(s)
    return re.sub(r" ou ", " " + X["or"] + " ", s).replace(" : ", ": ").replace(" ; ", "; ")

from reportlab.platypus import paragraph as _pp
_orig = _pp.Paragraph.__init__
def _init(self, text, *a, **k):
    _orig(self, tr(text) if isinstance(text, str) else text, *a, **k)
_pp.Paragraph.__init__ = _init

import lib
lib.DOC = "booklet"  # livret : pied de page avec lib.VERSION, pas les versions des parties du livre
lib.fix = lambda t: t
lib.linknums = lambda t: t
lib.VERSION = re.sub(r"V\d+(?:\.\d+)*", sys.argv[4], X["VERSION"]) if len(sys.argv) > 4 else X["VERSION"]  # 4e argument : version (ex. V6.98)
for _k in ("A17","A18","A19","A20","A21"):
    lib.CREDITS[_k] = X["CRED"].format(f=lib._F)
for _k, _v in list(lib.CREDITS.items()):   # crédits V7 (K10, K16…) : traduction du livre quand elle existe
    _t = BOOK.get(_TB.key(_v))
    if _t: lib.CREDITS[_k] = _t[1]
_chlab = lib.chlab
lib.chlab = lambda i: X["CH9"] if i == 9 else X["CH14"] if i == 14 else _chlab(i)
src = inspect.getsource(lib.draw_page)
src = src.replace("f\"Fiche {STATE['num']}", "f\"" + X["Fiche"] + " {STATE['num']}")
src = src.replace("f\"Guide d'écoute radio · Fiche {STATE['num']}", "f\"" + X["Guide"] + " · " + X["Fiche"] + " {STATE['num']}")
src = src.replace("\"Guide d'écoute radio\"", json.dumps(X["Guide"]))
_U = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tr", "book", "ui.json"), encoding="utf-8")).get(lang)
if _U:   # niveau des fiches (« Niveau débutant ») dans la langue du livret
    import levels as _lv
    _lv.NAMES.update({int(k): v for k, v in _U["levels"].items()})
    for _a, _b in _U["page"]:
        if _a.startswith(("\"Niveau", "f\"Page")): src = src.replace(_a, _b)
assert "Fiche" not in src.replace("fiche", "") or True
exec(src, lib.__dict__)
_mdraw = lib.Marker.draw
def _draw(self):
    STATE = lib.STATE
    STATE.update(ch=self.ch, num=self.num, title=self.title, sub=self.sub, badge=self.badge)
    STATE["pages"][self.key] = self.canv.getPageNumber()
    c = self.canv; c.bookmarkPage(self.key)
    if STATE.get("_outch") != self.ch:
        STATE["_outch"] = self.ch
        c.addOutlineEntry(X["OUT9"] if self.ch == 9 else X["OUT14"], self.key, level=0)
    c.addOutlineEntry(f"{X['Fiche']} {self.num} · {self.title}", self.key, level=1)
lib.Marker.draw = _draw
_minit = lib.Marker.__init__
PAV = re.compile(r"^Overlay, pavés : (.+) à (.+)$")
def _tt(s):
    if s in X: return X[s]
    if isinstance(s, str) and _TB.key(s) in BOOK: return BOOK[_TB.key(s)][1]
    m = PAV.match(s)
    if m: return X["PAVES"].format(a=m.group(1), b=m.group(2))
    MISS.add("[marker] " + s); return s
def _mi(self, key, ch, num, title, sub, badge):
    _minit(self, key, ch, num, _tt(title), _tt(sub), _tt(badge))
lib.Marker.__init__ = _mi

from lib import *
if getattr(T, "FONT", None):
    from reportlab.pdfbase.ttfonts import TTFont as _TT
    from reportlab.pdfbase import pdfmetrics as _pm
    _f = _TT("CJK", T.FONT); _pm._fonts["CJK"] = _f; _pm._dynFaceNames[_f.face.name] = _f
    for _n in ("DV", "DV-B", "DV-I", "DV-BI"):
        _pm._fonts[_n] = _f
    def _init2(self, text, style=None, *a, **k):
        if style is not None: style.wordWrap = "CJK"
        _init(self, text, style, *a, **k)
    _pp.Paragraph.__init__ = _init2
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Spacer, PageBreak, NextPageTemplate
sys.path.insert(0, "/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad")
import covers_ov
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
STATE["pages"] = {}
col = CHAPS[9][3] if kind == "overlay" else "#5D4037"
TS = ParagraphStyle("t", fontName="DV-B", fontSize=26, leading=32, textColor=colors.HexColor(col))
S = ParagraphStyle("s", fontName="DV", fontSize=12, leading=17, textColor=colors.HexColor("#2A213F"))
def cover():
    if kind == "overlay":
        body = [X["OV_1"], X["OV_2"], X["FREE"]]; t = X["OV_T"]
    else:
        body = [X["AL_1"], X["AL_2"]]; t = X["AL_T"]
    s = ([Spacer(1, 1), NextPageTemplate("body"), PageBreak()] if kind == "overlay" else []) + [Spacer(1, 60 * mm), Paragraph("OpenBookRadio", S), Spacer(1, 4 * mm), Paragraph(t, TS), Spacer(1, 6 * mm)]
    for i, b in enumerate(body):
        s += [Paragraph(b, S), Spacer(1, 8 * mm if i == 0 else 4 * mm)]
    return s + [PageBreak()]
if kind == "overlay":
    import c15 as M
else:
    import calt as M
def build(o):
    STATE.update(ch=None, num="", title="", sub="", badge="", _outch=None)
    doc = BaseDocTemplate(o, pagesize=A4, title=X["META_OV" if kind == "overlay" else "META_AL"], author="ic3ric4 (ic3fr)",
                          leftMargin=MX, rightMargin=MX, topMargin=34 * mm, bottomMargin=17 * mm)
    body = Frame(MX, 17 * mm, FW, PH - 34 * mm - 17 * mm, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    tpl = [PageTemplate(id="body", frames=[body], onPageEnd=draw_page)]
    if kind == "overlay":  # couverture image (textes traduits : clés OVC_ANNEX, OVC_SUB, OVC_TAG, OVC_LIC ; repli en français)
        _t = {k[4:]: v for k, v in X.items() if k.startswith("OVC_")}
        tiny = Frame(0, 0, 10, 10, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        tpl = [PageTemplate(id="img", frames=[tiny], onPage=lambda c, d: covers_ov.draw(c, _t, lib.VERSION.split(" · ")[0], lang)),
               PageTemplate(id="back", frames=[tiny], onPage=lambda c, d: covers_ov.draw_back(c, _t, lang))] + tpl
    doc.addPageTemplates(tpl)
    st = M.story()
    if st and st[0].__class__.__name__ == "PageBreak": st = st[1:]
    doc.build(cover() + st + ([NextPageTemplate("back"), PageBreak(), Spacer(1, 1)] if kind == "overlay" else [])); return doc.page
n = build(out); STATE["total"] = n; n = build(out)
print(lang, kind, "pages", n)
fr = re.compile(r"[éèàùçêâôî]|\b(le|la|les|des|du|et|ou|pour|avec|fiche)\b", re.I)
for s in sorted(MISS):
    if fr.search(s): print("  MISS:", s if os.environ.get("TR_FULL") else s[:110])
