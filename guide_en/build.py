# -*- coding: utf-8 -*-
import sys, importlib
sys.path.insert(0, "/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad")
import covers_ov
MAN_EN = {"ANNEX": "ANNEX", "T1": "FIRMWARE", "T2": "MANUALS", "SUB": "SONIC · GOGUFW · APEX · FALCON",
          "TAG": "The original manuals, in English", "BOOK": "ANNEX BOOK", "LIC2": "use with the Radio Listening Guide · Free, not for sale · CC BY-NC-SA 4.0"}
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, NextPageTemplate, PageBreak, Spacer, Flowable
OUT = sys.argv[1]
mods = sys.argv[2:]
FULL = True  # couverture, page d'information, 4e de couverture dans le même document

class PartMark(Flowable):
    """Début d'une partie (livre, annexe) : la numérotation des pages repart à 1."""
    def __init__(self, part):
        Flowable.__init__(self); self.part = part; self.width = self.height = 0
    def wrap(self, aw, ah):
        return 0, 0
    def draw(self):
        STATE.update(ch=None, num="", title="", sub="", badge="", part=self.part, _outch=None)
        STATE.setdefault("part_start", {})[self.part] = self.canv.getPageNumber()
        self.canv.bookmarkPage("part_" + self.part)
        self.canv.addOutlineEntry(("PART · " + PART_NAME[self.part]).upper(), "part_" + self.part, level=0)


def build(front=True):
    STATE.update(ch=None, num="", title="", sub="", badge="", _outch=None, part="book" if DOC == "all" else DOC)
    import extras; importlib.reload(extras)
    story = []
    if FULL:
        if DOC == "all":
            story += [PartMark("book")]
        story += [Spacer(1, 1), NextPageTemplate("notice"), PageBreak()]
        story += extras.notice_story()
        story += [NextPageTemplate("body"), PageBreak()]
    fr = importlib.import_module("front"); importlib.reload(fr)
    if front:
        story += fr.story()
    def book_end():
        out = []
        if FULL and DOC in ("book", "all"):
            import credits; importlib.reload(credits)
            out += credits.story()
            import cfutur; importlib.reload(cfutur)
            out += cfutur.story()
        return out
    done_end = False
    for m in mods:
        if m.startswith("@"):
            part = m[1:]
            if not done_end:
                story += book_end(); done_end = True
            story += [NextPageTemplate("back"), PageBreak(), Spacer(1, 1)]  # 4e de couverture à la fin de chaque partie
            story += [NextPageTemplate("part_" + part), PageBreak(), PartMark(part), Spacer(1, 1),
                      NextPageTemplate("body"), PageBreak()]
            story += fr.story_annex(part)
            continue
        mod = importlib.import_module(m); importlib.reload(mod)
        story += mod.story()
    if not done_end:
        story += book_end()
    if FULL:
        story += [NextPageTemplate("back"), PageBreak(), Spacer(1, 1)]
    doc = BaseDocTemplate(OUT, pagesize=A4, title="Radio Listening Guide (OpenBookRadio), with the UV-K1 / UV-K5 V3 and Manuals annexes", author="ic3ric4 (ic3fr)",
                          leftMargin=MX, rightMargin=MX, topMargin=34*mm, bottomMargin=17*mm)
    body = Frame(MX, 17*mm, FW, PH - 34*mm - 17*mm, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    tiny = Frame(0, 0, 10, 10, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    nframe = Frame(MX, 17*mm, FW, PH - 25*mm - 17*mm - 12*mm, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    if FULL:
        doc.addPageTemplates([
            PageTemplate(id="cover", frames=[tiny], onPage=extras.draw_cover),
            PageTemplate(id="notice", frames=[nframe], onPage=extras.draw_notice),
            PageTemplate(id="body", frames=[body], onPageEnd=draw_page),
            PageTemplate(id="back", frames=[tiny], onPage=extras.draw_back),
            PageTemplate(id="part_uvk", frames=[tiny], onPage=lambda c, d: extras.draw_part(c, d, "uvk")),
            PageTemplate(id="part_pro", frames=[tiny], onPage=lambda c, d: extras.draw_part(c, d, "pro")),
            PageTemplate(id="part_man", frames=[tiny], onPage=lambda c, d: covers_ov.draw_man(c, MAN_EN)),
        ])
    else:
        doc.addPageTemplates([PageTemplate(id="body", frames=[body], onPageEnd=draw_page)])
    doc.build(story)
    return doc.page

# deux passes : la première relève les pages de départ des fiches et le total
import lib as _lib
_lib.PARTS = {"book"} | {m[1:] for m in mods if m.startswith("@")}
STATE["pages"] = {}
STATE["part_start"] = {}
n = build()
STATE["total"] = n
n2 = build()
print("pages:", n2, STATE["pages"])
if os.environ.get("OBR_PAGES_OUT"):
    import json
    json.dump(STATE["pages"], open(os.environ["OBR_PAGES_OUT"], "w"))
