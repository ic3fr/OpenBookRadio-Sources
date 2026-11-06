# -*- coding: utf-8 -*-
"""Manuals Annex (part 3 of the book since 5/11/2026, with its own title page and numbering): original firmware manuals, in English.
M01 Sonic (manual V72), M02 GOGUFW (README 3.6.0), M03 Apex / NR7Y CW (documentation v1.4).
F4HWN firmwares (Fusion, Labs) are not included: sheets K09 and K11."""
from lib import *
from reportlab.platypus import CondPageBreak

CH = 13
TRAD = ("English text for this guide, based on the original manual. Key names, menus and screen messages stay as on the radio. "
        "If in doubt, the original text prevails.")


def head(rows):
    return [H("About this manual"), Tab([["Item", "Detail"]] + rows + [["Text", TRAD]], [1.9, 6.1]), Sp(3)]


def keys(rows, fr=(1.7, 6.3), h=("Key", "Action")):
    return Tab([list(h)] + rows, list(fr))


# ============================================================================ M01 Sonic
