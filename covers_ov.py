import os
import sys; sys.path.append("/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad/guide")  # en dernier : la bibliothèque déjà choisie (guide ou guide_en) reste prioritaire
from lib import *
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from PIL import Image
SCR="/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad/"
CX = 0.6  # bloc de texte décalé à droite : le satellite est en haut à gauche
FR = {"ANNEX": "ANNEXE", "SUB": "APPLICATIONS UV-K1 · UV-K5 V3", "TAG": "Installer  •  Utiliser  •  Décoder",
      "LIC": "Gratuit, non commercial, ne pas vendre · CC BY-NC-SA 4.0"}


def _line(c, txt, y, size=6.5):
    """Ligne centrée sans espacement de lettres (le canevas garde celui des titres)."""
    w = pdfmetrics.stringWidth(txt, "DV", size)
    c.setFillColor(colors.Color(1, 1, 1, alpha=0.85))
    tx = c.beginText(W / 2 - w / 2, y); tx.setFont("DV", size); tx.setCharSpace(0); tx.textOut(txt); c.drawText(tx)


def _pastille(c, lang):
    # pastille de langue en haut à gauche (code du nom de fichier : FR, EN, ES… ; pas de drapeau, une langue n'est pas un pays)
    code = {"cs": "CZ", "uk": "UA", "zh": "CN", "ja": "JP"}.get(lang, lang.upper())
    bw, bh = 22.5 * mm, 12.75 * mm  # 1,5 fois la première taille (demande de l'auteur)
    bx, by = 12 * mm, PH - 12 * mm - bh  # en haut à gauche (choix de l auteur), au-dessus du satellite
    c.setFillColor(colors.Color(0, 0, 0, alpha=0.35)); c.roundRect(bx + 0.8 * mm, by - 0.8 * mm, bw, bh, 3 * mm, stroke=0, fill=1)
    c.setFillColor(colors.HexColor("#EF6C00")); c.setStrokeColor(colors.white); c.setLineWidth(0.9)
    c.roundRect(bx, by, bw, bh, 3 * mm, stroke=1, fill=1)
    c.setFillColor(colors.white); c.setFont("DV-B", 19.5)
    c.drawCentredString(bx + bw / 2, by + bh / 2 - 6.9, code)


def draw(c, t=None, version="", lang="fr"):
    """Couverture du livret Overlay : image de l'auteur (5/11/2026) + textes ; t = textes traduits (repli : français)."""
    t = dict(FR, **(t or {}))
    if lang == "fr" and os.path.exists(SCR + "cover_overlay_fr_text.png"):
        # couverture française complète de l'auteur (5/11/2026, textes déjà dans l'image) : seulement la pastille et la ligne du bas
        p = SCR + "cover_overlay_fr_text.png"; iw, ih = Image.open(p).size; sc = max(W / iw, PH / ih)
        c.drawImage(p, (W - iw * sc) / 2, (PH - ih * sc) / 2, iw * sc, ih * sc)
        _pastille(c, lang)
        c.setFont("DV", 6.5); c.setFillColor(colors.Color(1, 1, 1, alpha=0.85))
        c.drawCentredString(W / 2, 4 * mm, ((version + " · ") if version else "") + t["LIC"])
        return
    # autres langues : la même image sans texte (textes effacés le 5/11/2026), textes écrits dans la langue du livret
    p = SCR + "cover_overlay_notext.png"; iw, ih = Image.open(p).size; sc = max(W / iw, PH / ih)
    c.drawImage(p, (W - iw * sc) / 2, (PH - ih * sc) / 2, iw * sc, ih * sc)
    cx = W * 0.585
    def ctr(y, txt, font, size, cs=0, x0=None):
        xc = cx if x0 is None else x0
        w = pdfmetrics.stringWidth(txt, font, size) + cs * (len(txt) - 1); x = xc - w / 2
        for col, dx in ((colors.Color(0, 0, 0, alpha=0.5), 0.6 * mm), (colors.white, 0)):
            c.setFillColor(col); tx = c.beginText(x + dx, y - dx); tx.setFont(font, size); tx.setCharSpace(cs); tx.textOut(txt); c.drawText(tx)
        return w
    c.setStrokeColor(colors.Color(1, 1, 1, alpha=0.75)); c.setLineWidth(0.7)
    y = PH * 0.932; w = ctr(y, t["ANNEX"], "DV", 14, cs=3)
    c.line(cx - 52 * mm, y + 1.8 * mm, cx - w / 2 - 5 * mm, y + 1.8 * mm); c.line(cx + w / 2 + 5 * mm, y + 1.8 * mm, cx + 52 * mm, y + 1.8 * mm)
    ctr(PH * 0.835, "OVERLAY", "DV-B", 52)
    ctr(PH * 0.758, "APP", "DV-B", 52)
    y2 = PH * 0.718; ctr(y2, t["SUB"], "DV", 11.5, cs=1.4)
    c.line(cx - 55 * mm, y2 - 3.6 * mm, cx + 55 * mm, y2 - 3.6 * mm)
    ctr(y2 - 10.5 * mm, t["TAG"], "DV", 10)
    _book(c, t.get("BOOK", t["ANNEX"]))
    _line(c, ((version + " · ") if version else "") + t["LIC"], 4 * mm)
    _pastille(c, lang)


def _book(c, label):
    """Pictogramme du livre ouvert et libellé, en bas au centre."""
    bx, by = W / 2, 15 * mm
    c.setStrokeColor(colors.white); c.setLineWidth(1.1)
    p_ = c.beginPath(); p_.moveTo(bx, by); p_.lineTo(bx - 9 * mm, by + 1.2 * mm); p_.lineTo(bx - 9 * mm, by + 8 * mm); p_.lineTo(bx, by + 6.8 * mm); p_.close(); c.drawPath(p_, stroke=1, fill=0)
    p_ = c.beginPath(); p_.moveTo(bx, by); p_.lineTo(bx + 9 * mm, by + 1.2 * mm); p_.lineTo(bx + 9 * mm, by + 8 * mm); p_.lineTo(bx, by + 6.8 * mm); p_.close(); c.drawPath(p_, stroke=1, fill=0)
    w = pdfmetrics.stringWidth(label, "DV", 11) + 2.2 * (len(label) - 1)
    c.setFillColor(colors.white); tx = c.beginText(W / 2 - w / 2, 9 * mm); tx.setFont("DV", 11); tx.setCharSpace(2.2); tx.textOut(label); c.drawText(tx)

if __name__=="__main__":
    c=canvas.Canvas(SCR+"covers/couv_overlay_app.pdf",pagesize=A4); draw(c, version="Version V7.0"); c.save()


def draw_back(c, t=None, lang="fr"):
    """4e de couverture du livret : celle du livre (français, ou anglaise pour les autres langues) + mention « ANNEXE » en bas à droite."""
    t = dict(FR, **(t or {}))
    p = SCR + ("back_img_clean.png" if lang == "fr" else "back_img_clean_en.png")
    iw, ih = Image.open(p).size; sc = max(W / iw, PH / ih)
    c.drawImage(p, (W - iw * sc) / 2, (PH - ih * sc) / 2, iw * sc, ih * sc)
    cx, y = W * 0.76, PH * 0.075
    w = pdfmetrics.stringWidth(t["ANNEX"], "DV", 13) + 2.5 * (len(t["ANNEX"]) - 1)
    for col, dx in ((colors.Color(0, 0, 0, alpha=0.5), 0.5 * mm), (colors.white, 0)):
        c.setFillColor(col); tx = c.beginText(cx - w / 2 + dx, y - dx); tx.setFont("DV", 13); tx.setCharSpace(2.5); tx.textOut(t["ANNEX"]); c.drawText(tx)
    c.setStrokeColor(colors.Color(1, 1, 1, alpha=0.75)); c.setLineWidth(0.7)
    c.line(cx - w / 2 - 14 * mm, y + 1.7 * mm, cx - w / 2 - 3 * mm, y + 1.7 * mm)
    c.line(cx + w / 2 + 3 * mm, y + 1.7 * mm, cx + w / 2 + 14 * mm, y + 1.7 * mm)
    sub = "OVERLAY APP · UV-K1 · UV-K5 V3"
    sw = pdfmetrics.stringWidth(sub, "DV", 7.5)
    c.setFillColor(colors.Color(1, 1, 1, alpha=0.85))
    tx = c.beginText(cx - sw / 2, y - 6 * mm); tx.setFont("DV", 7.5); tx.setCharSpace(0); tx.textOut(sub); c.drawText(tx)


MANFR = {"ANNEX": "ANNEXE", "T1": "MANUELS", "T2": "FIRMWARES", "SUB": "SONIC · GOGUFW · APEX · FALCON",
         "TAG": "Les manuels d'origine, traduits en français",
         "LIC2": "s'utilise avec le livre Guide d'écoute radio · Gratuit, ne pas vendre · CC BY-NC-SA 4.0"}


def draw_man(c, t=None):
    """Page de titre de la rubrique M (manuels), dans l'annexe UV-K : image de l'auteur teintée vert-bleu + textes."""
    t = dict(MANFR, **(t or {}))
    new = os.path.exists(SCR + "cover_man.jpg")  # image de l'auteur sans texte (6/11/2026), titre dessiné ici
    p = SCR + ("cover_man.jpg" if new else ("cover_man_notext.png" if "BOOK" in t else "cover_man_bg.png")); iw, ih = Image.open(p).size; sc = max(W / iw, PH / ih)
    c.drawImage(p, (W - iw * sc) / 2, (PH - ih * sc) / 2, iw * sc, ih * sc)
    cx = W * 0.5 if new else W * 0.6
    if new:  # bande sombre en dégradé derrière le titre
        yb, hb = PH * 0.66, PH * 0.32
        for k in range(30):
            a_ = 0.55 * min(1.0, (30 - k) / 12.0) * min(1.0, (k + 1) / 6.0)
            c.setFillColor(colors.Color(0.01, 0.03, 0.12, alpha=a_)); c.rect(0, yb + k * hb / 30, W, hb / 30 + 0.3, stroke=0, fill=1)
    def ctr(y, txt, font, size, cs=0):
        w = pdfmetrics.stringWidth(txt, font, size) + cs * (len(txt) - 1); x = cx - w / 2
        for col, dx in ((colors.Color(0, 0, 0, alpha=0.5), 0.6 * mm), (colors.white, 0)):
            c.setFillColor(col); tx = c.beginText(x + dx, y - dx); tx.setFont(font, size); tx.setCharSpace(cs); tx.textOut(txt); c.drawText(tx)
        return w
    c.setStrokeColor(colors.Color(1, 1, 1, alpha=0.75)); c.setLineWidth(0.7)
    y = PH * 0.925; w = ctr(y, t["ANNEX"], "DV", 15, cs=3)
    c.line(cx - 48 * mm, y + 2 * mm, cx - w / 2 - 4 * mm, y + 2 * mm); c.line(cx + w / 2 + 4 * mm, y + 2 * mm, cx + 48 * mm, y + 2 * mm)
    ctr(PH * 0.835, t["T1"], "DV-B", 46)
    ctr(PH * 0.762, t["T2"], "DV-B", 38)
    y2 = PH * 0.715; ctr(y2, t["SUB"], "DV", 12, cs=1.4)
    c.line(cx - 50 * mm, y2 - 3.5 * mm, cx + 50 * mm, y2 - 3.5 * mm)
    ctr(y2 - 10 * mm, t["TAG"], "DV", 10.5)
    import lib as _lib
    if "BOOK" in t and not new:  # autre langue : pictogramme et « LIVRE ANNEXE » traduit (effacés de l'image)
        _book(c, t["BOOK"])
    _line(c, _lib.PART_VER["man"].replace(" essai", "") + " · " + t["LIC2"], 4 * mm)
