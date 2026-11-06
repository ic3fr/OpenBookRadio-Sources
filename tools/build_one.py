# -*- coding: utf-8 -*-
"""Essai d'une fiche seule, hors du livre : python3 tools/build_one.py SRC_DIR MODULE SORTIE.pdf"""
import sys
SRC, MOD, OUT = sys.argv[1:4]
sys.path.insert(0, SRC)
import lib
lib.DOC = "booklet"; lib.linknums = lambda t: t; lib.fix = lambda t: t; lib.VERSION = "Essai · novembre 2026"
from lib import *
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame
m = __import__(MOD)
def build():
    STATE.update(ch=None, num="", title="", sub="", badge="", _outch=None)
    doc = BaseDocTemplate(OUT, pagesize=A4, title="Essai " + MOD, author="ic3ric4 (ic3fr)", leftMargin=MX, rightMargin=MX, topMargin=34 * mm, bottomMargin=17 * mm)
    body = Frame(MX, 17 * mm, FW, PH - 34 * mm - 17 * mm, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="body", frames=[body], onPageEnd=draw_page)])
    st = m.story()
    if st and st[0].__class__.__name__ == "PageBreak": st = st[1:]
    doc.build(st); return doc.page
STATE["pages"] = {}; n = build(); STATE["total"] = n; n = build(); print("pages", n)
