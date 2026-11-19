# -*- coding: utf-8 -*-
"""English booklets built from the translated sources (guide_en/): Overlay (with image cover and back cover) and AltFw.
Usage: python3 build_booklets_en.py overlay|altfw OUT.pdf VERSION"""
import sys
SCR = "/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad/"
sys.path.insert(0, SCR + "guide_en"); sys.path.insert(1, SCR)
import lib
lib.DOC = "booklet"
lib.fix = lambda t: t
lib.linknums = lambda t: t
from lib import *
import covers_ov
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak, NextPageTemplate
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors

KIND, OUT, VER = sys.argv[1], sys.argv[2], sys.argv[3]
lib.VERSION = f"Version {VER} · November 2026"
OVC = {"ANNEX": "ANNEX", "SUB": "UV-K1 · UV-K5 V3 APPLICATIONS", "TAG": "Install  •  Use  •  Decode",
       "LIC": "Free, non-commercial, not for sale · CC BY-NC-SA 4.0", "BOOK": "ANNEX BOOK"}
STATE["pages"] = {}
col = CHAPS[9][3] if KIND == "overlay" else "#5D4037"
T = ParagraphStyle("t", fontName="DV-B", fontSize=26, leading=32, textColor=colors.HexColor(col))
S = ParagraphStyle("s", fontName="DV", fontSize=12, leading=17, textColor=colors.HexColor("#2A213F"))


def intro():
    if KIND == "overlay":
        return [Spacer(1, 1), NextPageTemplate("body"), PageBreak(), Spacer(1, 60 * mm), Paragraph("OpenBookRadio", S), Spacer(1, 4 * mm),
                Paragraph("Booklet: overlay applications", T), Spacer(1, 6 * mm),
                Paragraph("UV-K1 · UV-K5 V3 — all the overlay applications from F4HWN Fusion v7 and from the community, with their screen, keys and role.", S), Spacer(1, 8 * mm),
                Paragraph("Taken from the UV-K1 / UV-K5 V3 annex of the “Radio Listening Guide” (OpenBookRadio): sheets K16 to K21b. The sheet numbers quoted refer to the full book. "
                          "Green frame: receive only; red frame: the application can transmit (licence required).", S), Spacer(1, 4 * mm),
                Paragraph("Free, non-commercial, not for sale · Creative Commons BY-NC-SA 4.0 licence.", S), PageBreak()]
    return [Spacer(1, 60 * mm), Paragraph("OpenBookRadio", S), Spacer(1, 4 * mm), Paragraph("Booklet: alternative firmwares", T), Spacer(1, 6 * mm),
            Paragraph("UV-K1 · UV-K1(8) · UV-K5 V3 — what each firmware does, and whether it works with multiboot and with the Fusion applications.", S), Spacer(1, 8 * mm),
            Paragraph("Companion to the “Radio Listening Guide” (OpenBookRadio). Free, non-commercial, not for sale · Creative Commons BY-NC-SA 4.0 licence. Survey of 6 November 2026.", S),
            PageBreak()]


def build(o):
    STATE.update(ch=None, num="", title="", sub="", badge="", _outch=None)
    doc = BaseDocTemplate(o, pagesize=A4, title="OpenBookRadio - Booklet: " + ("overlay applications" if KIND == "overlay" else "alternative firmwares"),
                          author="ic3ric4 (ic3fr)", leftMargin=MX, rightMargin=MX, topMargin=34 * mm, bottomMargin=17 * mm)
    body = Frame(MX, 17 * mm, FW, PH - 34 * mm - 17 * mm, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    tiny = Frame(0, 0, 10, 10, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    tpl = [PageTemplate(id="body", frames=[body], onPageEnd=draw_page)]
    if KIND == "overlay":
        tpl = [PageTemplate(id="img", frames=[tiny], onPage=lambda c, d: covers_ov.draw(c, OVC, "Version " + VER, "en")),
               PageTemplate(id="back", frames=[tiny], onPage=lambda c, d: covers_ov.draw_back(c, OVC, "en"))] + tpl
    doc.addPageTemplates(tpl)
    if KIND == "overlay":
        import c15
        st = c15.story()
        if st and st[0].__class__.__name__ == "PageBreak":
            st = st[1:]
        st = intro() + st + [NextPageTemplate("back"), PageBreak(), Spacer(1, 1)]
    else:
        import calt
        st = intro() + calt.story()[1:]
    doc.build(st); return doc.page


n = build(OUT); STATE["total"] = n; n = build(OUT); print(KIND, "pages", n)
