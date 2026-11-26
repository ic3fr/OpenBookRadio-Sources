# -*- coding: utf-8 -*-
"""4e de couverture V7 : image sans texte de l'auteur (covers/back_v7_*.jpg) ; le texte est dessiné ici, dans la langue du livre.
Livre principal et Lite : image + texte. Autres livres (livrets, annexes séparées) : image seule.
Les noms des outils sont écrits en texte (pas de logos de marques)."""
import os
from PIL import Image
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
IMG = ROOT + "covers/back_v7_sans_logos.jpg"

T = {
    "fr": dict(t1="ENSEMBLE,", t2="ON VA PLUS LOIN",
               p=["Ce livre n'est pas une fin, mais le début d'une aventure", "qui continue grâce à vous.", "",
                  "La radio, la technologie, la curiosité et l'esprit d'entraide", "nous rassemblent. Grâce à l'open source, chacun peut",
                  "apprendre, partager, contribuer et innover.", "",
                  "Que vous soyez passionné de radio, développeur,", "bricoleur ou simplement curieux, vous faites partie", "de cette grande communauté."],
               merci=["MERCI À TOUS LES CONTRIBUTEURS,", "D'HIER, D'AUJOURD'HUI ET DE DEMAIN."],
               outils="Claude · ChatGPT · GitHub",
               os_="OPEN SOURCE", os2="PARTAGE · APPRENTISSAGE · INNOVATION · COMMUNAUTÉ",
               devise=["Le savoir est plus fort", "quand il est partagé."]),
    "en": dict(t1="TOGETHER,", t2="WE GO FURTHER",
               p=["This book is not an end, but the start of an adventure", "that goes on thanks to you.", "",
                  "Radio, technology, curiosity and the spirit of mutual help", "bring us together. Thanks to open source, everyone can",
                  "learn, share, contribute and innovate.", "",
                  "Whether you love radio, write code,", "build things or are simply curious, you are part", "of this great community."],
               merci=["THANK YOU TO ALL CONTRIBUTORS,", "PAST, PRESENT AND FUTURE."],
               outils="Claude · ChatGPT · GitHub",
               os_="OPEN SOURCE", os2="SHARING · LEARNING · INNOVATION · COMMUNITY",
               devise=["Knowledge is stronger", "when it is shared."]),
    "pt": dict(t1="JUNTOS,", t2="VAMOS MAIS LONGE",
               p=["Este livro não é um fim, mas o início de uma aventura", "que continua graças a vocês.", "",
                  "A rádio, a tecnologia, a curiosidade e o espírito de entreajuda", "unem-nos. Graças ao open source, cada um pode",
                  "aprender, partilhar, contribuir e inovar.", "",
                  "Sejam apaixonados por rádio, programadores,", "construtores ou simplesmente curiosos, fazem parte", "desta grande comunidade."],
               merci=["OBRIGADO A TODOS OS COLABORADORES,", "DE ONTEM, DE HOJE E DE AMANHÃ."],
               outils="Claude · ChatGPT · GitHub",
               os_="OPEN SOURCE", os2="PARTILHA · APRENDIZAGEM · INOVAÇÃO · COMUNIDADE",
               devise=["O saber é mais forte", "quando é partilhado."]),
    "de": dict(t1="GEMEINSAM", t2="KOMMEN WIR WEITER",
               p=["Dieses Buch ist kein Ende, sondern der Beginn eines Abenteuers,", "das dank dir weitergeht.", "",
                  "Funk, Technik, Neugier und Hilfsbereitschaft", "bringen uns zusammen. Dank Open Source kann jeder",
                  "lernen, teilen, beitragen und Neues schaffen.", "",
                  "Ob du Funk liebst, programmierst,", "bastelst oder einfach neugierig bist: Du gehörst", "zu dieser großen Gemeinschaft."],
               merci=["DANKE AN ALLE MITWIRKENDEN,", "VON GESTERN, HEUTE UND MORGEN."],
               outils="Claude · ChatGPT · GitHub",
               os_="OPEN SOURCE", os2="TEILEN · LERNEN · INNOVATION · GEMEINSCHAFT",
               devise=["Wissen ist stärker,", "wenn es geteilt wird."]),
    "nl": dict(t1="SAMEN", t2="KOMEN WE VERDER",
               p=["Dit boek is geen einde, maar het begin van een avontuur", "dat dankzij jou doorgaat.", "",
                  "Radio, techniek, nieuwsgierigheid en hulpvaardigheid", "brengen ons samen. Dankzij open source kan iedereen",
                  "leren, delen, bijdragen en vernieuwen.", "",
                  "Of je nu van radio houdt, programmeert,", "knutselt of gewoon nieuwsgierig bent: je hoort", "bij deze grote gemeenschap."],
               merci=["DANK AAN ALLE BIJDRAGERS,", "VAN GISTEREN, VANDAAG EN MORGEN."],
               outils="Claude · ChatGPT · GitHub",
               os_="OPEN SOURCE", os2="DELEN · LEREN · INNOVATIE · GEMEENSCHAP",
               devise=["Kennis is sterker", "als ze gedeeld wordt."]),
    "cs": dict(t1="SPOLEČNĚ", t2="DOJDEME DÁL",
               p=["Tato kniha není konec, ale začátek dobrodružství,", "které pokračuje díky tobě.", "",
                  "Rádio, technika, zvědavost a ochota pomáhat", "nás spojují. Díky open source se může každý",
                  "učit, sdílet, přispívat a vytvářet nové věci.", "",
                  "Ať máš rád rádio, programuješ,", "kutíš, nebo jsi prostě zvědavý: patříš", "do tohoto velkého společenství."],
               merci=["DĚKUJEME VŠEM PŘISPĚVATELŮM,", "VČEREJŠÍM, DNEŠNÍM I ZÍTŘEJŠÍM."],
               outils="Claude · ChatGPT · GitHub",
               os_="OPEN SOURCE", os2="SDÍLENÍ · UČENÍ · INOVACE · KOMUNITA",
               devise=["Znalosti jsou silnější,", "když se sdílejí."]),
    "es": dict(t1="JUNTOS,", t2="LLEGAMOS MÁS LEJOS",
               p=["Este libro no es un final, sino el comienzo de una aventura", "que continúa gracias a ti.", "",
                  "La radio, la tecnología, la curiosidad y el espíritu de ayuda", "mutua nos unen. Gracias al código abierto, todos pueden",
                  "aprender, compartir, contribuir e innovar.", "",
                  "Tanto si te apasiona la radio como si programas,", "construyes cosas o simplemente sientes curiosidad,", "formas parte de esta gran comunidad."],
               merci=["GRACIAS A TODOS LOS COLABORADORES,", "DE AYER, DE HOY Y DE MAÑANA."],
               outils="Claude · ChatGPT · GitHub",
               os_="OPEN SOURCE", os2="COMPARTIR · APRENDER · INNOVAR · COMUNIDAD",
               devise=["El saber es más fuerte", "cuando se comparte."]),
    "uk": dict(t1="РАЗОМ", t2="МИ ЙДЕМО ДАЛІ",
               p=["Ця книга — не кінець, а початок пригоди,", "яка триває завдяки тобі.", "",
                  "Радіо, техніка, допитливість і готовність допомагати", "об'єднують нас. Завдяки відкритому коду кожен може",
                  "вчитися, ділитися, долучатися та створювати нове.", "",
                  "Радіоаматор, розробник, майстер", "чи просто допитлива людина — ти частина", "цієї великої спільноти."],
               merci=["ДЯКУЄМО ВСІМ УЧАСНИКАМ —", "ВЧОРАШНІМ, СЬОГОДНІШНІМ І ЗАВТРАШНІМ."],
               outils="Claude · ChatGPT · GitHub",
               os_="OPEN SOURCE", os2="ОБМІН · НАВЧАННЯ · ІННОВАЦІЇ · СПІЛЬНОТА",
               devise=["Знання сильніше,", "коли ним діляться."]),
    "ru": dict(t1="ВМЕСТЕ", t2="МЫ ИДЁМ ДАЛЬШЕ",
               p=["Эта книга — не конец, а начало приключения,", "которое продолжается благодаря тебе.", "",
                  "Радио, техника, любопытство и готовность помогать", "объединяют нас. Благодаря открытому коду каждый может",
                  "учиться, делиться, вносить вклад и создавать новое.", "",
                  "Радиолюбитель, разработчик, самодельщик", "или просто любознательный человек — ты часть", "этого большого сообщества."],
               merci=["СПАСИБО ВСЕМ УЧАСТНИКАМ —", "ВЧЕРАШНИМ, СЕГОДНЯШНИМ И ЗАВТРАШНИМ."],
               outils="Claude · ChatGPT · GitHub",
               os_="OPEN SOURCE", os2="ОБМЕН · ОБУЧЕНИЕ · ИННОВАЦИИ · СООБЩЕСТВО",
               devise=["Знание сильнее,", "когда им делятся."]),
}


def _ctr(c, x, y, s, font, size, col=colors.white, cs=0, shadow=True):
    w = pdfmetrics.stringWidth(s, font, size) + cs * max(len(s) - 1, 0)
    for k, (cl, d) in enumerate(((colors.Color(0, 0, 0, alpha=0.55), 0.45 * mm), (col, 0))):
        if k == 0 and not shadow: continue
        c.setFillColor(cl); tx = c.beginText(x - w / 2 + d, y - d); tx.setFont(font, size); tx.setCharSpace(cs); tx.textOut(s); c.drawText(tx)
    return w


def _icone_communaute(c, x, y, r):
    """Pictogramme « open source » générique, dessiné pour le livre (comme sur la V6) : trois personnes dans un cercle.
    Ce n'est pas le logo déposé de l'Open Source Initiative."""
    bleu = colors.HexColor("#6FB3FF")
    c.saveState(); c.setStrokeColor(bleu); c.setLineWidth(1.4); c.circle(x, y, r, stroke=1, fill=0)
    c.setFillColor(colors.Color(0.43, 0.70, 1.0, alpha=0.20)); c.circle(x, y, r - 0.7, stroke=0, fill=1)
    for dx, s in ((-0.42, 0.78), (0.42, 0.78), (0.0, 1.0)):   # deux personnes derrière, une devant
        hx = x + dx * r; hr = 0.17 * r * s; hy = y + 0.12 * r * s
        c.setFillColor(bleu if s == 1.0 else colors.HexColor("#4F8FD8")); c.setStrokeColor(colors.HexColor("#0B2A4A")); c.setLineWidth(0.6)
        p = c.beginPath(); bw = 0.36 * r * s; by = y - 0.48 * r
        p.moveTo(hx - bw, by); p.curveTo(hx - bw, hy - 0.1 * r, hx + bw, hy - 0.1 * r, hx + bw, by); p.close()
        c.drawPath(p, stroke=1, fill=1); c.circle(hx, hy + 0.12 * r * s, hr, stroke=1, fill=1)
    c.restoreState()


def draw(c, W, H, lang="fr", text=True, img=IMG):
    iw, ih = Image.open(img).size; sc = max(W / iw, H / ih)
    c.drawImage(img, (W - iw * sc) / 2, (H - ih * sc) / 2, iw * sc, ih * sc)
    if not text:
        return
    t = T.get(lang, T["en"]); cx = W / 2
    # voile sombre léger derrière le texte, en fondu
    yb, hb = H * 0.40, H * 0.46
    from reportlab.lib.utils import ImageReader
    g = Image.new("RGBA", (8, 256))
    for j in range(256):   # dégradé vertical : transparent en haut et en bas, 38 % au milieu
        v = j / 255.0; a = 0.38 * min(1.0, v / 0.25) * min(1.0, (1 - v) / 0.25)
        for i in range(8): g.putpixel((i, j), (3, 8, 26, int(a * 255)))
    c.drawImage(ImageReader(g), 0, yb, W, hb, mask="auto")
    y = H * 0.815
    _ctr(c, cx, y, t["t1"], "DV", 21, cs=2.2)
    _ctr(c, cx, y - 11 * mm, t["t2"], "DV-B", 27, cs=1.2)
    c.setStrokeColor(colors.HexColor("#FF8A3D")); c.setLineWidth(1.0); c.line(cx - 12 * mm, y - 17 * mm, cx + 12 * mm, y - 17 * mm)
    y -= 26 * mm
    for line in t["p"]:
        if line: _ctr(c, cx, y, line, "DV", 10.2, col=colors.HexColor("#E3EAF2"))
        y -= 5.2 * mm if line else 2.6 * mm
    y -= 4 * mm
    for line in t["merci"]:
        _ctr(c, cx, y, line, "DV-B", 10.2, col=colors.HexColor("#9CC7FF"), cs=0.6); y -= 5.4 * mm
    y -= 4 * mm
    _ctr(c, cx, y, t["outils"], "DV-B", 10, col=colors.HexColor("#C9D6E4")); y -= 7 * mm
    y -= 4 * mm; _icone_communaute(c, cx, y, 7.5 * mm); y -= 12.5 * mm
    _ctr(c, cx, y, t["os_"], "DV-B", 9.5, cs=1.5); y -= 4.6 * mm
    _ctr(c, cx, y, t["os2"], "DV", 6.8, col=colors.HexColor("#C9D6E4"), cs=0.8)
    # devise en bas à gauche, comme sur la V6
    c.saveState(); c.translate(W * 0.20, H * 0.085); c.rotate(8)
    for i, line in enumerate(t["devise"]):
        _ctr(c, 0, -i * 6.2 * mm, line, "DV-BI", 12, col=colors.white)
    c.setStrokeColor(colors.Color(1, 1, 1, alpha=0.8)); c.setLineWidth(0.8); c.line(-28 * mm, -10.5 * mm, 26 * mm, -10.5 * mm)
    c.restoreState()


if __name__ == "__main__":
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import lib  # polices DV
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import A4
    out = sys.argv[1]; lang = sys.argv[2] if len(sys.argv) > 2 else "fr"
    cv = canvas.Canvas(out, pagesize=A4)
    draw(cv, *A4, lang=lang, text=True); cv.showPage()
    draw(cv, *A4, lang=lang, text=False); cv.showPage(); cv.save(); print("ok", out)
