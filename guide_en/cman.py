# -*- coding: utf-8 -*-
"""Annexe Manuels (partie 3 du livre intégré depuis le 5/11/2026, avec sa page de titre et sa numérotation) : manuels d'origine des firmwares, traduits en français.
M01 Sonic (manuel V72), M02 GOGUFW (README 3.6.0), M03 Apex / NR7Y CW (documentation v1.4).
Les firmwares de F4HWN (Fusion, Labs) ne sont pas repris : fiches K09 et K11."""
from lib import *
from reportlab.platypus import CondPageBreak

CH = 13
TRAD = ("Traduction française réalisée pour ce guide, fidèle au texte d'origine. Les noms de touches, de menus et "
        "les messages de l'écran restent en anglais, comme sur la radio. En cas de doute, le texte d'origine fait foi.")


def head(rows):
    return [H("Ce manuel"), Tab([["Point", "Détail"]] + rows + [["Traduction", TRAD]], [1.9, 6.1]), Sp(3)]


def keys(rows, fr=(1.7, 6.3), h=("Touche", "Action")):
    return Tab([list(h)] + rows, list(fr))


# ============================================================================ M01 Sonic
from cman_a import m01, m02
from cman_b import m03, m04


def story():
    import lib
    if not lib.MAN:
        return []
    from reportlab.platypus import NextPageTemplate, PageBreak, Spacer
    head = []
    # depuis le 5/11/2026, les manuels forment la partie 3 (page de titre posée par build.py, « @man »)
    return head + m01() + m02() + m03() + m04()

