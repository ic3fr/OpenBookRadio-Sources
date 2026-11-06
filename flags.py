# -*- coding: utf-8 -*-
"""Petits drapeaux dessinés (vectoriels) pour la couverture des livrets : un par langue.
Langue -> pays : en = Royaume-Uni, es = Espagne, pt = Portugal (portugais européen), cs = Tchéquie, uk = Ukraine, zh = Chine, ja = Japon.
Versions simplifiées, sans armoiries (Espagne, Portugal)."""
from reportlab.lib import colors
from reportlab.lib.units import mm
import math

H = colors.HexColor


def _bands(c, x, y, w, h, cols, vertical=True):
    n = len(cols)
    for i, col in enumerate(cols):
        c.setFillColor(H(col))
        if vertical:
            c.rect(x + i * w / n, y, w / n + 0.2, h, stroke=0, fill=1)
        else:
            c.rect(x, y + h - (i + 1) * h / n, w, h / n + 0.2, stroke=0, fill=1)


def _star(c, cx, cy, r, rot=0):
    p = c.beginPath()
    for k in range(10):
        a = math.pi / 2 + rot + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.382
        px, py = cx + rr * math.cos(a), cy + rr * math.sin(a)
        p.moveTo(px, py) if k == 0 else p.lineTo(px, py)
    p.close(); c.drawPath(p, stroke=0, fill=1)


def flag(c, lang, x, y, w):
    """Dessine le drapeau de la langue, coin bas gauche (x, y), largeur w, proportion 3:2."""
    h = w * 2 / 3
    c.saveState()
    p = c.beginPath(); p.rect(x, y, w, h); c.clipPath(p, stroke=0, fill=0)
    if lang == "fr": _bands(c, x, y, w, h, ["#0055A4", "#FFFFFF", "#EF4135"])
    elif lang == "it": _bands(c, x, y, w, h, ["#009246", "#FFFFFF", "#CE2B37"])
    elif lang == "de": _bands(c, x, y, w, h, ["#000000", "#DD0000", "#FFCE00"], vertical=False)
    elif lang == "nl": _bands(c, x, y, w, h, ["#AE1C28", "#FFFFFF", "#21468B"], vertical=False)
    elif lang == "ru": _bands(c, x, y, w, h, ["#FFFFFF", "#0039A6", "#D52B1E"], vertical=False)
    elif lang == "uk": _bands(c, x, y, w, h, ["#0057B7", "#FFD700"], vertical=False)
    elif lang == "pl": _bands(c, x, y, w, h, ["#FFFFFF", "#DC143C"], vertical=False)
    elif lang == "es":
        c.setFillColor(H("#AA151B")); c.rect(x, y, w, h, stroke=0, fill=1)
        c.setFillColor(H("#F1BF00")); c.rect(x, y + h / 4, w, h / 2, stroke=0, fill=1)
    elif lang == "pt":
        c.setFillColor(H("#DA291C")); c.rect(x, y, w, h, stroke=0, fill=1)
        c.setFillColor(H("#046A38")); c.rect(x, y, w * 0.4, h, stroke=0, fill=1)
        c.setFillColor(H("#FFE900")); c.circle(x + w * 0.4, y + h / 2, h * 0.22, stroke=0, fill=1)
        c.setFillColor(H("#DA291C")); c.circle(x + w * 0.4, y + h / 2, h * 0.13, stroke=0, fill=1)
    elif lang == "cs":
        _bands(c, x, y, w, h, ["#FFFFFF", "#D7141A"], vertical=False)
        p = c.beginPath(); p.moveTo(x, y); p.lineTo(x + w / 2, y + h / 2); p.lineTo(x, y + h); p.close()
        c.setFillColor(H("#11457E")); c.drawPath(p, stroke=0, fill=1)
    elif lang == "ja":
        c.setFillColor(colors.white); c.rect(x, y, w, h, stroke=0, fill=1)
        c.setFillColor(H("#BC002D")); c.circle(x + w / 2, y + h / 2, h * 0.3, stroke=0, fill=1)
    elif lang == "zh":
        c.setFillColor(H("#EE1C25")); c.rect(x, y, w, h, stroke=0, fill=1)
        c.setFillColor(H("#FFFF00")); u = h / 20
        _star(c, x + 5 * u, y + h - 5 * u, 3 * u)
        for sx, sy in ((10, 2), (12, 4), (12, 7), (10, 9)):
            cx, cy = x + sx * u, y + h - sy * u
            _star(c, cx, cy, u, rot=math.atan2((y + h - 5 * u) - cy, (x + 5 * u) - cx) - math.pi / 2)
    elif lang == "en":
        c.setFillColor(H("#012169")); c.rect(x, y, w, h, stroke=0, fill=1)
        c.setLineCap(0)
        for lw, col in ((h * 0.2, "#FFFFFF"), (h * 0.0667, "#C8102E")):
            c.setStrokeColor(H(col)); c.setLineWidth(lw)
            c.line(x, y, x + w, y + h); c.line(x, y + h, x + w, y)
        c.setStrokeColor(colors.white); c.setLineWidth(h / 3)
        c.line(x + w / 2, y, x + w / 2, y + h); c.line(x, y + h / 2, x + w, y + h / 2)
        c.setStrokeColor(H("#C8102E")); c.setLineWidth(h / 5)
        c.line(x + w / 2, y, x + w / 2, y + h); c.line(x, y + h / 2, x + w, y + h / 2)
    c.restoreState()
    # liseré blanc fin et ombre légère
    c.saveState()
    c.setStrokeColor(colors.Color(1, 1, 1, alpha=0.85)); c.setLineWidth(0.6)
    c.rect(x, y, w, h, stroke=1, fill=0)
    c.restoreState()
    return h
