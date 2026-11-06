# -*- coding: utf-8 -*-
"""Cover, information page and back cover, built into the same document."""
import os
from lib import *
from reportlab.platypus import Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm

SCR = "/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad/"


def _full(c, path):
    from PIL import Image
    iw, ih = Image.open(path).size
    sc = max(PW / iw, PH / ih)
    w, h = iw * sc, ih * sc
    c.drawImage(path, (PW - w) / 2, (PH - h) / 2, w, h)


PW = W


def draw_cover(c, doc):
    _full(c, SCR + "cover_img_en.png")
    # orange “UV-K” badge at top right, models at the bottom (approved 3/11/2026)
    c.saveState()
    cx, cy, r = PW - 23 * mm, PH - 23 * mm, 14.5 * mm
    c.setFillColor(colors.Color(0, 0, 0, alpha=0.35)); c.circle(cx + 1.2 * mm, cy - 1.6 * mm, r, stroke=0, fill=1)
    c.setFillColor(colors.HexColor("#EF6C00")); c.setStrokeColor(colors.white); c.setLineWidth(1.6)
    c.circle(cx, cy, r, stroke=1, fill=1)
    c.setStrokeColor(colors.Color(1, 1, 1, alpha=0.65)); c.setLineWidth(0.6); c.circle(cx, cy, r - 2.6 * mm, stroke=1, fill=0)
    c.setFillColor(colors.white); c.setFont("DV-B", 15); c.drawCentredString(cx, cy - 5.2, "UV-K")
    c.setFillColor(colors.Color(1, 1, 1, alpha=0.92)); c.setFont("DV-B", 7.5)
    c.drawCentredString(PW / 2, 3.4 * mm, "UV-K10 Pro" if DOC == "pro" else "UV-K1  ·  UV-K5 V3")
    c.restoreState()
    if DOC in ("uvk", "pro"):
        # annex: band in the annex color across the cover
        ci = 12 if DOC == "pro" else 9
        c.saveState()
        y = PH * 0.40
        c.setFillColor(colors.Color(0, 0, 0, alpha=0.30)); c.rect(0, y - 1.4 * mm, PW, 30 * mm, stroke=0, fill=1)
        c.setFillColor(colors.HexColor(CHAPS[ci][3])); c.rect(0, y, PW, 30 * mm, stroke=0, fill=1)
        c.setFillColor(colors.HexColor(CHAPS[ci][4]))
        c.setFont("DV-B", 24); c.drawCentredString(PW / 2, y + 16 * mm, ("UV-K10 PRO" if DOC == "pro" else "UV-K1 / UV-K5 V3") + " ANNEX")
        c.setFont("DV", 10); c.drawCentredString(PW / 2, y + 7 * mm, "To be used with the book Radio Listening Guide (EnOpenBookRadio-V6.0)")
        c.restoreState()
    if MAN and DOC != "all":
        # edition with manuals: diagonal red band in the bottom right corner, “Man” in black
        c.saveState()
        c.translate(PW, 0); c.rotate(45)
        d, h = 21 * mm, 10 * mm
        c.setFillColor(colors.HexColor("#D32F2F"))
        c.rect(-60 * mm, d - h / 2, 120 * mm, h, stroke=0, fill=1)
        c.setFillColor(colors.black); c.setFont("DV-B", 15)
        c.drawCentredString(0, d - 5.4, "Man")
        c.restoreState()


def draw_part(c, doc, part):
    """Title page of an annex in the combined book: the PDF can be split from here."""
    if part == "uvk" and os.path.exists(SCR + "cover_uvk.jpg"):
        # image de l'auteur sans texte (6/11/2026) ; titre dessiné ici, dans la langue du livre
        c.saveState()
        _full(c, SCR + "cover_uvk.jpg")
        yb = PH * 0.655; hb = 62 * mm
        for k in range(24):  # bande sombre en dégradé pour la lisibilité
            a = 0.50 * (1 - abs(k - 11.5) / 12.0)
            c.setFillColor(colors.Color(0.02, 0.05, 0.14, alpha=a)); c.rect(0, yb + k * hb / 24, PW, hb / 24 + 0.3, stroke=0, fill=1)
        cx = PW / 2; y = yb + hb / 2
        c.setFillColor(colors.HexColor("#BFD4F2")); c.setFont("DV", 11)
        c.drawCentredString(cx, y + 20 * mm, "RADIO LISTENING GUIDE · PART 2")
        c.setFillColor(colors.white); c.setFont("DV-B", 34)
        c.drawCentredString(cx, y + 6 * mm, "ANNEX")
        c.setFont("DV-B", 26)
        c.drawCentredString(cx, y - 6 * mm, "UV-K1 / UV-K5 V3")
        c.setFillColor(colors.HexColor("#FFB066")); c.rect(PW * 0.3, y - 11 * mm, PW * 0.4, 0.9 * mm, stroke=0, fill=1)
        c.setFillColor(colors.HexColor("#DCE6F5")); c.setFont("DV", 10)
        c.drawCentredString(cx, y - 18 * mm, "Sheets K01 to K23 · firmwares, multiboot, Fusion, overlay apps")
        c.setFillColor(colors.Color(1, 1, 1, alpha=0.85)); c.setFont("DV", 6.5)
        c.drawCentredString(PW / 2, 4 * mm, PART_VER[part].replace(" essai", "") + " · use with the book Radio Listening Guide · Free, not for sale · CC BY-NC-SA 4.0")
        c.restoreState()
        return
    if part == "pro" and os.path.exists(SCR + "cover_pro.png"):
        # author's image (5/11/2026), fitted to A4; text in the free area at the bottom
        c.saveState()
        _full(c, SCR + "cover_pro.png")
        y = PH * 0.24
        c.setFillColor(colors.HexColor(CHAPS[12][3])); c.rect(PW * 0.2, y, PW * 0.6, 1.2 * mm, stroke=0, fill=1)
        c.setFillColor(colors.white); c.setFont("DV-B", 13)
        c.drawCentredString(PW / 2, y - 9 * mm, "RADIO LISTENING GUIDE · PART 3")
        c.setFillColor(colors.HexColor("#C9D6E4")); c.setFont("DV", 10)
        c.drawCentredString(PW / 2, y - 16 * mm, "Sheet P01, first annex, to be completed when the radio is released")
        c.drawCentredString(PW / 2, y - 22 * mm, PART_VER[part].replace(" essai", "") + " · use with the book (part 1)")
        c.setFillColor(colors.Color(1, 1, 1, alpha=0.85)); c.setFont("DV", 6.5)
        c.drawCentredString(PW / 2, 4 * mm, "Free, non-commercial, not for sale · Licence CC BY-NC-SA 4.0")
        c.restoreState()
        return
    ci = 12 if part == "pro" else 9
    bg, fg = colors.HexColor(CHAPS[ci][3]), colors.HexColor(CHAPS[ci][4])
    c.saveState()
    _full(c, SCR + "cover_img_en.png")
    c.setFillColor(colors.Color(0.04, 0.09, 0.16, alpha=0.55)); c.rect(0, 0, PW, PH, stroke=0, fill=1)
    y = PH * 0.44
    c.setFillColor(bg); c.rect(0, y, PW, 46 * mm, stroke=0, fill=1)
    c.setFillColor(fg)
    c.setFont("DV", 11); c.drawCentredString(PW / 2, y + 36 * mm, "RADIO LISTENING GUIDE · PART " + ("3" if part == "pro" else "2"))
    c.setFont("DV-B", 30); c.drawCentredString(PW / 2, y + 21 * mm, ("UV-K10 PRO" if part == "pro" else "UV-K1 / UV-K5 V3") + " ANNEX")
    c.setFont("DV", 10.5)
    c.drawCentredString(PW / 2, y + 11 * mm, "Sheet P01" if part == "pro" else "Sheets K01 to K23 · Manuals M01 to M04")
    c.drawCentredString(PW / 2, y + 5 * mm, PART_VER[part].replace(" essai", "") + " · use with the book (part 1)")
    c.setFillColor(colors.white); c.setFont("DV", 8)
    c.drawCentredString(PW / 2, y - 6 * mm, "Free, non-commercial, not for sale · Licence CC BY-NC-SA 4.0")
    c.restoreState()


def draw_back(c, doc):
    _full(c, SCR + "back_img_clean_en.png")


def draw_notice(c, doc):
    c.saveState()
    c.setFillColor(NAVY); c.rect(0, PH - 25 * mm, W, 25 * mm, stroke=0, fill=1)
    c.setFillColor(colors.white); c.setFont("DV-B", 17); c.drawString(MX, PH - 14 * mm, "Read this first")
    c.setFont("DV", 8.2); c.setFillColor(colors.HexColor("#C9D6E4")); c.drawString(MX, PH - 20 * mm, "A free, shared guide")
    c.setFillColor(colors.HexColor("#F9A825")); c.rect(MX, PH - 25 * mm - 2.2 * mm, FW, 2.2 * mm, stroke=0, fill=1)
    c.setStrokeColor(RULE); c.line(MX, 14 * mm, W - MX, 14 * mm)
    c.setFillColor(GREY); c.setFont("DV", 7); c.drawString(MX, 9.5 * mm, "Radio Listening Guide · Free, non-commercial, not for sale · Licence CC BY-NC-SA 4.0")
    c.restoreState()


_h = ParagraphStyle("nh", fontName="DV-B", fontSize=12, leading=15, textColor=colors.HexColor("#EF6C00"), spaceBefore=9, spaceAfter=3)
_p = ParagraphStyle("np", fontName="DV", fontSize=9.6, leading=14, spaceAfter=4)
_q = ParagraphStyle("nq", fontName="DV-I", fontSize=10.5, leading=15, textColor=NAVY, spaceAfter=6)


def notice_story():
    return [
 Spacer(1, 4 * mm),
 Paragraph("This book is a gift: it is shared, not sold.", _q),
 Paragraph("Free, and meant to stay free", _h),
 Paragraph("This guide is <b>free of charge</b> and <b>non-commercial</b>. It must not be sold, resold or offered for payment, in any form whatsoever. "
           "It is published under the <b>Creative Commons BY-NC-SA 4.0</b> licence: you may read, copy, share and adapt it, provided you credit the source, never use it commercially and share your versions under the same licence (creativecommons.org/licenses/by-nc-sa/4.0/deed.en).", _p),
 Paragraph("A book for everyone, designed for the UV-K", _h),
 Paragraph("This guide is for anyone curious about radio: most of it applies to any receiver, and a simple SDR dongle is enough to explore a good part of the sheets. "
           "Yet it was written for the <b>Quansheng UV-K</b> radios (UV-K1 and UV-K5 V3). Cheap and sturdy, these radios become, with their open-source firmwares, real listening tools: ideal for getting started.", _p),
 Paragraph("A collective work", _h),
 Paragraph("The idea for this book came from a simple need: to gather in a few clear sheets what you need to understand, listen and get by with radio. "
           "It was designed by its author and written with the help of Claude, Anthropic's assistant. It also owes a lot to the open-source community and to everyone who shares their knowledge: "
           "firmware developers, free software authors, radio amateurs, archivists and enthusiasts who publish their plans, their manuals and their hands-on experience. "
           "The projects mentioned (firmwares, apps, tools) remain the property of their authors and are covered by their own licences: see their repositories for details.", _p),
 Paragraph("Errors are possible", _h),
 Paragraph("This guide was prepared with care, but it may contain <b>errors, inaccuracies and omissions</b>. Values, frequencies, keys and firmware versions change quickly: "
           "some information is marked “from memory” or “to be checked”, and the antenna plans are theoretical. "
           "Always check with official sources before relying on it, especially before flashing a radio or transmitting. "
           "It is provided as is, without warranty, and you use it at your own risk.", _p),
 Paragraph("Respect the law, everywhere and always", _h),
 Paragraph("The rules on listening, transmitting, frequencies, equipment and the privacy of communications <b>vary from one country to another</b>, and change over time. "
           "Everyone must know and respect the laws and regulations in force in their country. "
           "Listening is generally allowed, but what you hear must not be disclosed. Transmitting usually requires a licence or approved equipment, and transmitting on distress frequencies is forbidden. "
           "This guide does not encourage any illegal use and accepts no liability for failure to comply with regulations.", _p),
 Paragraph("Thank you", _h),
 Paragraph("Thanks to everyone who, by publishing what they know, makes this kind of work possible. If you spot an error or have better information, share it in turn: that is how this guide will improve.", _p),
    ]
