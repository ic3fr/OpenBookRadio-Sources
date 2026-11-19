# -*- coding: utf-8 -*-
"""Couverture, page d'information et quatrième de couverture, intégrées au même document."""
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
    import lib as _L
    _lg = getattr(_L, "LG", "fr")
    _full(c, SCR + ("cover_img_%s.png" % _lg if _lg != "fr" and os.path.exists(SCR + "cover_img_%s.png" % _lg) else "cover_img.png"))
    # pastille orange « UV-K » en haut à droite, modèles en bas (validé le 3/11/2026)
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
        # annexe : bandeau de la couleur de l'annexe en travers de la couverture
        ci = 12 if DOC == "pro" else 9
        c.saveState()
        y = PH * 0.40
        c.setFillColor(colors.Color(0, 0, 0, alpha=0.30)); c.rect(0, y - 1.4 * mm, PW, 30 * mm, stroke=0, fill=1)
        c.setFillColor(colors.HexColor(CHAPS[ci][3])); c.rect(0, y, PW, 30 * mm, stroke=0, fill=1)
        c.setFillColor(colors.HexColor(CHAPS[ci][4]))
        c.setFont("DV-B", 24); c.drawCentredString(PW / 2, y + 16 * mm, "ANNEXE " + ("UV-K10 PRO" if DOC == "pro" else "UV-K1 / UV-K5 V3"))
        c.setFont("DV", 10); c.drawCentredString(PW / 2, y + 7 * mm, "À utiliser avec le livre Guide d'écoute radio (FrOpenBookRadio-V6.0)")
        c.restoreState()
    if MAN and DOC != "all":
        # édition avec manuels : bande rouge en diagonale dans le coin bas droit, « Man » en noir
        c.saveState()
        c.translate(PW, 0); c.rotate(45)
        d, h = 21 * mm, 10 * mm
        c.setFillColor(colors.HexColor("#D32F2F"))
        c.rect(-60 * mm, d - h / 2, 120 * mm, h, stroke=0, fill=1)
        c.setFillColor(colors.black); c.setFont("DV-B", 15)
        c.drawCentredString(0, d - 5.4, "Man")
        c.restoreState()


def draw_part(c, doc, part):
    """Page de titre d'une annexe dans le livre intégré : on peut découper le PDF à partir d'ici."""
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
        c.drawCentredString(cx, y + 20 * mm, "GUIDE D'ÉCOUTE RADIO · PARTIE 2")
        c.setFillColor(colors.white); c.setFont("DV-B", 34)
        c.drawCentredString(cx, y + 6 * mm, "ANNEXE")
        c.setFont("DV-B", 26)
        c.drawCentredString(cx, y - 6 * mm, "UV-K1 / UV-K5 V3")
        c.setFillColor(colors.HexColor("#FFB066")); c.rect(PW * 0.3, y - 11 * mm, PW * 0.4, 0.9 * mm, stroke=0, fill=1)
        c.setFillColor(colors.HexColor("#DCE6F5")); c.setFont("DV", 10)
        c.drawCentredString(cx, y - 18 * mm, "Fiches K01 à K18 · firmwares, multiboot, Fusion, applications overlay")
        c.setFillColor(colors.Color(1, 1, 1, alpha=0.85)); c.setFont("DV", 6.5)
        c.drawCentredString(PW / 2, 4 * mm, PART_VER[part].replace(" essai", "") + " · s'utilise avec le livre Guide d'écoute radio · Gratuit, ne pas vendre · CC BY-NC-SA 4.0")
        c.restoreState()
        return
    if part == "pro" and os.path.exists(SCR + "cover_pro.png"):
        # image de l'auteur (5/11/2026), mise en A4 ; texte dans la zone libre du bas
        c.saveState()
        _full(c, SCR + "cover_pro.png")
        y = PH * 0.24
        c.setFillColor(colors.HexColor(CHAPS[12][3])); c.rect(PW * 0.2, y, PW * 0.6, 1.2 * mm, stroke=0, fill=1)
        c.setFillColor(colors.white); c.setFont("DV-B", 13)
        c.drawCentredString(PW / 2, y - 9 * mm, "GUIDE D'ÉCOUTE RADIO · PARTIE 3")
        c.setFillColor(colors.HexColor("#C9D6E4")); c.setFont("DV", 10)
        c.drawCentredString(PW / 2, y - 16 * mm, "Fiche P01, première annexe, à compléter à la sortie de la radio")
        c.drawCentredString(PW / 2, y - 22 * mm, PART_VER[part].replace(" essai", "") + " · s'utilise avec le livre (partie 1)")
        c.setFillColor(colors.Color(1, 1, 1, alpha=0.85)); c.setFont("DV", 6.5)
        c.drawCentredString(PW / 2, 4 * mm, "Gratuit, non commercial, ne pas vendre · Licence CC BY-NC-SA 4.0")
        c.restoreState()
        return
    ci = 12 if part == "pro" else 9
    bg, fg = colors.HexColor(CHAPS[ci][3]), colors.HexColor(CHAPS[ci][4])
    c.saveState()
    _full(c, SCR + "cover_img.png")
    c.setFillColor(colors.Color(0.04, 0.09, 0.16, alpha=0.55)); c.rect(0, 0, PW, PH, stroke=0, fill=1)
    y = PH * 0.44
    c.setFillColor(bg); c.rect(0, y, PW, 46 * mm, stroke=0, fill=1)
    c.setFillColor(fg)
    c.setFont("DV", 11); c.drawCentredString(PW / 2, y + 36 * mm, "GUIDE D'ÉCOUTE RADIO · PARTIE " + ("3" if part == "pro" else "2"))
    c.setFont("DV-B", 30); c.drawCentredString(PW / 2, y + 21 * mm, "ANNEXE " + ("UV-K10 PRO" if part == "pro" else "UV-K1 / UV-K5 V3"))
    c.setFont("DV", 10.5)
    c.drawCentredString(PW / 2, y + 11 * mm, "Fiche P01" if part == "pro" else "Fiches K01 à K18 · Manuels M01 à M07")
    c.drawCentredString(PW / 2, y + 5 * mm, PART_VER[part].replace(" essai", "") + " · s'utilise avec le livre (partie 1)")
    c.setFillColor(colors.white); c.setFont("DV", 8)
    c.drawCentredString(PW / 2, y - 6 * mm, "Gratuit, non commercial, ne pas vendre · Licence CC BY-NC-SA 4.0")
    c.restoreState()


def draw_back(c, doc):
    """4e de couverture du livre principal et de la Lite : image V7 sans logos + texte dessiné (guide/back_v7.py)."""
    import back_v7
    import lib as _L
    back_v7.draw(c, PW, PH, lang=getattr(_L, "LG", "fr"), text=True)


def draw_notice(c, doc):
    c.saveState()
    c.setFillColor(NAVY); c.rect(0, PH - 25 * mm, W, 25 * mm, stroke=0, fill=1)
    c.setFillColor(colors.white); c.setFont("DV-B", 17); c.drawString(MX, PH - 14 * mm, "À lire avant de commencer")
    c.setFont("DV", 8.2); c.setFillColor(colors.HexColor("#C9D6E4")); c.drawString(MX, PH - 20 * mm, "Un guide libre, gratuit et partagé")
    c.setFillColor(colors.HexColor("#F9A825")); c.rect(MX, PH - 25 * mm - 2.2 * mm, FW, 2.2 * mm, stroke=0, fill=1)
    c.setStrokeColor(RULE); c.line(MX, 14 * mm, W - MX, 14 * mm)
    c.setFillColor(GREY); c.setFont("DV", 7); c.drawString(MX, 9.5 * mm, "Guide d'écoute radio · Gratuit, non commercial, ne pas vendre · Licence CC BY-NC-SA 4.0")
    c.restoreState()


_h = ParagraphStyle("nh", fontName="DV-B", fontSize=12, leading=15, textColor=colors.HexColor("#EF6C00"), spaceBefore=9, spaceAfter=3)
_p = ParagraphStyle("np", fontName="DV", fontSize=9.6, leading=14, spaceAfter=4)
_q = ParagraphStyle("nq", fontName="DV-I", fontSize=10.5, leading=15, textColor=NAVY, spaceAfter=6)


def notice_story():
    return [
 Spacer(1, 4 * mm),
 Paragraph("Ce livre est un cadeau : il se partage, il ne se vend pas.", _q),
 Paragraph("Gratuit, et fait pour le rester", _h),
 Paragraph("Ce guide est <b>gratuit</b> et à <b>but non commercial</b>. Il ne doit être ni vendu, ni revendu, ni proposé contre rémunération, sous quelque forme que ce soit. "
           "Il est publié sous la licence <b>Creative Commons BY-NC-SA 4.0</b> : tu peux le lire, le copier, le partager et l'adapter, à condition de citer sa source, de ne jamais en faire un usage commercial et de partager tes versions sous la même licence (creativecommons.org/licenses/by-nc-sa/4.0/deed.fr).", _p),
 Paragraph("Un livre pour tous, pensé pour les UV-K", _h),
 Paragraph("Ce guide s'adresse à tous les curieux de radio : l'essentiel vaut pour n'importe quel récepteur, et une simple clé SDR suffit pour explorer une bonne partie des fiches. "
           "Il a pourtant été écrit pour les <b>UV-K de Quansheng</b> (UV-K1 et UV-K5 V3). Bon marché et solides, ces radios deviennent, avec leurs firmwares libres, de vrais outils d'écoute : l'idéal pour débuter.", _p),
 Paragraph("Une œuvre collective", _h),
 Paragraph("L'idée de ce livre est née d'un besoin simple : réunir en quelques fiches claires de quoi comprendre, écouter et se débrouiller avec la radio. "
           "Il a été conçu par son auteur et rédigé avec l'aide de Claude, l'assistant d'Anthropic. Il doit aussi beaucoup à la communauté open source et à toutes celles et ceux qui partagent leurs connaissances : "
           "développeurs de firmwares, auteurs de logiciels libres, radioamateurs, documentalistes et passionnés qui publient leurs plans, leurs notices et leurs retours d'expérience. "
           "Les projets cités (firmwares, applications, outils) restent la propriété de leurs auteurs et de leurs licences : reporte-toi à leurs dépôts pour les connaître.", _p),
 Paragraph("Des erreurs sont possibles", _h),
 Paragraph("Ce guide a été préparé avec soin, mais il peut contenir des <b>erreurs, des imprécisions et des oublis</b>. Les valeurs, les fréquences, les touches et les versions de firmware évoluent vite : "
           "certaines informations sont indiquées « de mémoire » ou « à vérifier », et les plans d'antennes sont théoriques. "
           "Vérifie toujours auprès des sources officielles avant de t'y fier, en particulier avant de flasher une radio ou d'émettre. "
           "Il est fourni tel quel, sans garantie, et son utilisation reste sous ta responsabilité.", _p),
 Paragraph("Respecter la loi, partout et toujours", _h),
 Paragraph("Les règles sur l'écoute, l'émission, les fréquences, les équipements et la confidentialité des communications <b>varient d'un pays à l'autre</b>, et changent avec le temps. "
           "Chacun doit connaître et respecter les lois et règlements en vigueur dans son pays. "
           "Écouter est en général permis, mais ce que l'on entend ne se divulgue pas. Émettre exige le plus souvent une licence ou un équipement agréé, et il est interdit d'émettre sur les fréquences de détresse. "
           "Ce guide n'incite à aucun usage illégal et décline toute responsabilité en cas de non-respect de la réglementation.", _p),
 Paragraph("Merci", _h),
 Paragraph("Merci à tous ceux qui, en publiant ce qu'ils savent, rendent possible ce genre d'ouvrage. Si tu relèves une erreur ou si tu as une meilleure information, partage-la à ton tour : c'est ainsi que ce guide s'améliorera.", _p),
    ]
