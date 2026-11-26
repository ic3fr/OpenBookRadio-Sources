# -*- coding: utf-8 -*-
"""EPUB du livret Overlay (français), pour le plus grand nombre de liseuses.
EPUB 3 avec table NCX (EPUB 2) en plus ; XHTML et CSS simples, sans script ni police intégrée ;
couleurs doublées d'un texte (lisible en noir et blanc) ; images en niveaux de gris JPEG pour l'encre électronique.
Usage : python3 make_epub_overlay.py SORTIE.epub [VERSION]"""
import sys, os, re, io, zipfile, uuid, datetime, html, json
SCR = "/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad/"
sys.path.insert(0, SCR + "guide")
import lib
lib.fix = lambda t: t
lib.linknums = lambda t: t
import c15
from PIL import Image

OUT = sys.argv[1]
VER = sys.argv[2] if len(sys.argv) > 2 else "V7.0"
IMG = SCR + "imgs/"
LANG = os.environ.get("OBR_TR", "") or "fr"   # OBR_TR=en : textes pris dans tr/book/en.json (livret anglais)
EN = LANG != "fr"   # traduit (anglais, portugais…) : textes du livre traduit, images anglaises
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
import tr_book as _TB
_BOOK = _TB.load(LANG) if EN else {}


def TT(t):
    """Traduit un texte des données de c15 (phrase entière, sinon morceaux séparés par « · »)."""
    if not EN or not isinstance(t, str) or not t.strip():
        return t
    v = _BOOK.get(_TB.key(t))
    if v:
        return v[1]
    if " · " in t:
        return " · ".join(TT(x) for x in t.split(" · "))
    return t


_LMISS = set()
_LX = {}   # textes propres à l'EPUB overlay, par langue (tr/book/epub_ov_<lg>.json : {français: traduction})
if LANG not in ("fr", "en") and os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tr", "book", "epub_ov_%s.json" % LANG)):
    _LX = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tr", "book", "epub_ov_%s.json" % LANG), encoding="utf-8"))


def L(fr, en):
    if LANG == "fr": return fr
    if LANG == "en": return en
    if fr in _LX: return _LX[fr]
    v = _BOOK.get(_TB.key(fr)) or _BOOK.get(_TB.key(re.sub(r"<[^>]+>", "", fr)))
    if v: return v[1]
    _LMISS.add(fr); return en


if EN:
    IMG_EN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "imgs_en_all") + "/"
BOOKID = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "openbookradio/overlay/" + LANG))
NOW = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

files = {}      # chemin dans OEBPS -> octets
manifest = []   # (id, href, media-type, propriétés)
spine = []      # ids
toc = []        # (href, titre)


def add(href, data, mt, props=None, sp=False, title=None):
    iid = "i" + re.sub(r"[^A-Za-z0-9]", "_", href)
    files[href] = data if isinstance(data, bytes) else data.encode("utf-8")
    manifest.append((iid, href, mt, props))
    if sp:
        spine.append(iid)
    if title:
        toc.append((href, title))
    return iid


def jpg(src, maxw=None, gray=False, q=82):
    im = Image.open(src)
    if im.mode in ("RGBA", "LA", "P"):
        bg = Image.new("RGB", im.size, (255, 255, 255))
        im = im.convert("RGBA"); bg.paste(im, mask=im.split()[3]); im = bg
    im = im.convert("RGB")
    if maxw and im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    if gray:
        im = im.convert("L")
    b = io.BytesIO(); im.save(b, "JPEG", quality=q, optimize=True); return b.getvalue()


def png_icon(src):
    im = Image.open(src).convert("RGBA")
    bg = Image.new("RGB", im.size, (255, 255, 255)); bg.paste(im, mask=im.split()[3])
    b = io.BytesIO(); bg.convert("L").save(b, "PNG", optimize=True); return b.getvalue()


_img_done = set()


def img(kind, name, src):
    href = f"images/{kind}_{name}.{'png' if kind == 'ic' else 'jpg'}"
    if href not in _img_done:
        _img_done.add(href)
        data = png_icon(src) if kind == "ic" else jpg(src, maxw=768, gray=False)
        add(href, data, "image/png" if kind == "ic" else "image/jpeg")
    return href


def rl2x(t):
    """Balisage ReportLab -> XHTML (b, i, font color)."""
    t = t.replace("&", "&amp;").replace("&amp;amp;", "&amp;")
    t = re.sub(r"<font color=['\"]?(#[0-9A-Fa-f]{6})['\"]?>", r'<span style="color:\1">', t)
    t = t.replace("</font>", "</span>")
    t = re.sub(r"<(?!/?(b|i|span)\b)", "&lt;", t)
    return t


CSS = """
body { margin: 0 3%; font-family: serif; line-height: 1.4; }
h1 { font-size: 1.5em; margin: 1em 0 0.4em; page-break-before: always; }
h2 { font-size: 1.2em; margin: 1.4em 0 0.4em; border-bottom: 1px solid #888; padding-bottom: 0.1em; }
h3 { font-size: 1.05em; margin: 1.2em 0 0.3em; page-break-after: avoid; }
h3 img { height: 1.4em; width: auto; vertical-align: middle; margin-right: 0.4em; }
p { margin: 0.4em 0; text-align: left; }
.note { border: 1px solid #666; padding: 0.4em 0.6em; margin: 0.8em 0; }
.small { font-size: 0.85em; color: #444; }
.screen { text-align: center; margin: 0.4em 0; page-break-inside: avoid; }
.screen img { width: 90%; max-width: 768px; height: auto; border: 3px solid #555; }
.rx img { border-color: #1B9E3E; } .tx img { border-color: #D32F2F; }
.mode { font-weight: bold; margin: 0.2em 0; }
.tx .mode { color: #B71C1C; } .rx .mode { color: #1B5E20; }
ul.keys { margin: 0.2em 0 0.6em 1.2em; padding: 0; } ul.keys li { margin: 0.1em 0; }
table { border-collapse: collapse; width: 100%; margin: 0.6em 0; }
td, th { border-bottom: 1px solid #aaa; padding: 0.25em 0.3em; vertical-align: top; text-align: left; font-size: 0.9em; }
td.ic img { height: 1.6em; width: auto; }
.cover { text-align: center; margin: 0; padding: 0; } .cover img { max-width: 100%; max-height: 100%; height: auto; }
"""


def page(title, body):
    return ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
            f'<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="{LANG}" lang="{LANG}">\n'
            f'<head><meta charset="utf-8"/><title>{html.escape(title)}</title><link rel="stylesheet" type="text/css" href="style.css"/></head>\n'
            f'<body>\n{body}\n</body></html>\n')


# ---------------------------------------------------------------- couverture
cov_png = SCR + "covers/cover_epub_overlay_%s.png" % LANG if os.path.exists(SCR + "covers/cover_epub_overlay_%s.png" % LANG) else SCR + "covers/cover_epub_overlay_fr.png"
add("images/cover.jpg", jpg(cov_png, q=85), "image/jpeg", props="cover-image")
add("cover.xhtml", page(L("Couverture", "Cover"), '<div class="cover"><img src="images/cover.jpg" alt="' + L("Couverture : Annexe Overlay App, applications UV-K1 · UV-K5 V3", "Cover: Overlay App annex, UV-K1 · UV-K5 V3 applications") + '"/></div>'),
    "application/xhtml+xml", sp=True, title=L("Couverture", "Cover"))
add("style.css", CSS, "text/css")

# ---------------------------------------------------------------- présentation
pres = f"""<h1>Livret : les applications overlay</h1>
<p><b>OpenBookRadio · Guide d'écoute radio</b></p>
<p>UV-K1 · UV-K5 V3 — toutes les applications overlay de F4HWN Fusion v7 et de la communauté, avec leur écran, leurs touches et leur rôle.</p>
<p>Extrait de l'annexe UV-K1 / UV-K5 V3 du « Guide d'écoute radio » (OpenBookRadio) : fiche K16. Les numéros de fiche cités renvoient au livre complet (PDF).</p>
<div class="note"><p><b>Réception ou émission.</b> Chaque application porte la mention <b>« Réception seule »</b> ou <b>« ÉMET : licence requise »</b>. Sur une liseuse en couleur, le cadre de l'écran est vert (réception) ou rouge (émission). Les applications qui émettent exigent un indicatif radioamateur ou un usage autorisé.</p></div>
<p><b>Touches.</b> {rl2x(TT(c15.CAP))}</p>
<p class="small">Version {VER} · Gratuit, non commercial, ne pas vendre · licence Creative Commons BY-NC-SA 4.0. Auteur du guide : Aymeric (ic3ric4), documentation rédigée à l'aide d'une IA. Applications et logos : F4HWN et les auteurs cités.</p>"""
if LANG == "pt":
    pres = f"""<h1>Livrete: as aplicações overlay</h1>
<p><b>OpenBookRadio · Guia de escuta de rádio</b></p>
<p>UV-K1 · UV-K5 V3 — todas as aplicações overlay do F4HWN Fusion v7 e da comunidade, com o seu ecrã, as suas teclas e a sua função.</p>
<p>Extrato do anexo UV-K1 / UV-K5 V3 do «Guia de escuta de rádio» (OpenBookRadio): ficha K16. Os números de ficha citados remetem para o livro completo (PDF).</p>
<div class="note"><p><b>Receção ou emissão.</b> Cada aplicação tem a menção <b>«Só receção»</b> ou <b>«EMITE: licença necessária»</b>. Num leitor a cores, o quadro do ecrã é verde (receção) ou vermelho (emissão). As aplicações que emitem exigem um indicativo de radioamador ou um uso autorizado.</p></div>
<p><b>Teclas.</b> {rl2x(TT(c15.CAP))}</p>
<p class="small">Versão {VER} · Gratuito, não comercial, não vender · licença Creative Commons BY-NC-SA 4.0. Autor do guia: Aymeric (ic3ric4), documentação redigida com a ajuda de uma IA. Aplicações e logótipos: F4HWN e os autores citados.</p>"""
elif LANG == "de":
    pres = f"""<h1>Heft: die Overlay-Apps</h1>
<p><b>OpenBookRadio · Hörfunk-Leitfaden</b></p>
<p>UV-K1 · UV-K5 V3 — alle Overlay-Apps von F4HWN Fusion v7 und aus der Community, mit Bildschirm, Tasten und Aufgabe.</p>
<p>Auszug aus dem Anhang UV-K1 / UV-K5 V3 des „Hörfunk-Leitfadens“ (OpenBookRadio): Blatt K16. Die genannten Blattnummern beziehen sich auf das vollständige Buch (PDF).</p>
<div class="note"><p><b>Empfang oder Senden.</b> Jede App trägt den Hinweis <b>„Nur Empfang“</b> oder <b>„SENDET: Lizenz erforderlich“</b>. Auf einem Farb-E-Reader ist der Bildschirmrahmen grün (Empfang) oder rot (Senden). Apps, die senden, erfordern ein Amateurfunkrufzeichen oder eine erlaubte Nutzung.</p></div>
<p><b>Tasten.</b> {rl2x(TT(c15.CAP))}</p>
<p class="small">Version {VER} · Kostenlos, nicht kommerziell, nicht verkaufen · Lizenz Creative Commons BY-NC-SA 4.0. Autor des Leitfadens: Aymeric (ic3ric4), Dokumentation mit Hilfe einer KI verfasst. Apps und Logos: F4HWN und die genannten Autoren.</p>"""
elif LANG == "nl":
    pres = f"""<h1>Boekje: de overlay-apps</h1>
<p><b>OpenBookRadio · Radioluistergids</b></p>
<p>UV-K1 · UV-K5 V3 — alle overlay-apps van F4HWN Fusion v7 en van de community, met hun scherm, toetsen en rol.</p>
<p>Uittreksel uit de bijlage UV-K1 / UV-K5 V3 van de „Radioluistergids” (OpenBookRadio): blad K16. De vermelde bladnummers verwijzen naar het volledige boek (PDF).</p>
<div class="note"><p><b>Ontvangen of zenden.</b> Elke app draagt de vermelding <b>„Alleen ontvangst”</b> of <b>„ZENDT: licentie vereist”</b>. Op een kleuren-e-reader is het schermkader groen (ontvangst) of rood (zenden). Apps die zenden, vereisen een amateurroepnaam of toegestaan gebruik.</p></div>
<p><b>Toetsen.</b> {rl2x(TT(c15.CAP))}</p>
<p class="small">Versie {VER} · Gratis, niet-commercieel, niet verkopen · licentie Creative Commons BY-NC-SA 4.0. Auteur van de gids: Aymeric (ic3ric4), documentatie opgesteld met hulp van een AI. Apps en logo's: F4HWN en de vermelde auteurs.</p>"""
elif LANG == "cs":
    pres = f"""<h1>Brožura: aplikace overlay</h1>
<p><b>OpenBookRadio · Průvodce poslechem rádia</b></p>
<p>UV-K1 · UV-K5 V3 — všechny aplikace overlay F4HWN Fusion v7 a komunity, s displejem, tlačítky a úlohou.</p>
<p>Výňatek z přílohy UV-K1 / UV-K5 V3 „Průvodce poslechem rádia“ (OpenBookRadio): list K16. Uvedená čísla listů odkazují na úplnou knihu (PDF).</p>
<div class="note"><p><b>Příjem nebo vysílání.</b> Každá aplikace nese označení <b>„Jen příjem“</b> nebo <b>„VYSÍLÁ: nutná licence“</b>. Na barevné čtečce je rámeček displeje zelený (příjem) nebo červený (vysílání). Aplikace, které vysílají, vyžadují radioamatérskou značku nebo povolené použití.</p></div>
<p><b>Tlačítka.</b> {rl2x(TT(c15.CAP))}</p>
<p class="small">Verze {VER} · Zdarma, nekomerční, neprodávat · licence Creative Commons BY-NC-SA 4.0. Autor průvodce: Aymeric (ic3ric4), dokumentace sepsaná s pomocí AI. Aplikace a loga: F4HWN a uvedení autoři.</p>"""
elif LANG == "es":
    pres = f"""<h1>Cuadernillo: las aplicaciones overlay</h1>
<p><b>OpenBookRadio · Guía de escucha de radio</b></p>
<p>UV-K1 · UV-K5 V3 — todas las aplicaciones overlay de F4HWN Fusion v7 y de la comunidad, con su pantalla, sus teclas y su función.</p>
<p>Extracto del anexo UV-K1 / UV-K5 V3 de la «Guía de escucha de radio» (OpenBookRadio): ficha K16. Los números de ficha citados remiten al libro completo (PDF).</p>
<div class="note"><p><b>Recibir o emitir.</b> Cada aplicación lleva la indicación <b>«Solo recepción»</b> o <b>«EMITE: licencia necesaria»</b>. En un lector electrónico en color, el marco de la pantalla es verde (recepción) o rojo (emisión). Las aplicaciones que emiten exigen un indicativo de radioaficionado o un uso autorizado.</p></div>
<p><b>Teclas.</b> {rl2x(TT(c15.CAP))}</p>
<p class="small">Versión {VER} · Gratuito, no comercial, no vender · licencia Creative Commons BY-NC-SA 4.0. Autor de la guía: Aymeric (ic3ric4), documentación redactada con ayuda de una IA. Aplicaciones y logos: F4HWN y los autores citados.</p>"""
elif LANG == "uk":
    pres = f"""<h1>Брошура: застосунки overlay</h1>
<p><b>OpenBookRadio · Посібник із прослуховування радіо</b></p>
<p>UV-K1 · UV-K5 V3 — усі застосунки overlay F4HWN Fusion v7 і спільноти, з їхнім екраном, клавішами і роллю.</p>
<p>Уривок із додатка UV-K1 / UV-K5 V3 «Посібника із прослуховування радіо» (OpenBookRadio): аркуш K16. Наведені номери аркушів відсилають до повної книги (PDF).</p>
<div class="note"><p><b>Приймати чи передавати.</b> Кожен застосунок має позначку <b>«Лише прийом»</b> або <b>«ПЕРЕДАЄ: потрібна ліцензія»</b>. На кольоровому рідері рамка екрана зелена (прийом) або червона (передавання). Застосунки, що передають, вимагають аматорського позивного або дозволеного використання.</p></div>
<p><b>Клавіші.</b> {rl2x(TT(c15.CAP))}</p>
<p class="small">Версія {VER} · Безкоштовно, некомерційно, не продавати · ліцензія Creative Commons BY-NC-SA 4.0. Автор посібника: Aymeric (ic3ric4), документацію складено за допомогою ШІ. Застосунки і логотипи: F4HWN і згадані автори.</p>"""
elif LANG == "ru":
    pres = f"""<h1>Брошюра: приложения overlay</h1>
<p><b>OpenBookRadio · Руководство по прослушиванию радио</b></p>
<p>UV-K1 · UV-K5 V3 — все приложения overlay F4HWN Fusion v7 и сообщества, с их экраном, клавишами и ролью.</p>
<p>Отрывок из приложения UV-K1 / UV-K5 V3 «Руководства по прослушиванию радио» (OpenBookRadio): лист K16. Указанные номера листов отсылают к полной книге (PDF).</p>
<div class="note"><p><b>Принимать или передавать.</b> Каждое приложение имеет пометку <b>«Только приём»</b> или <b>«ПЕРЕДАЁТ: нужна лицензия»</b>. На цветной читалке рамка экрана зелёная (приём) или красная (передача). Приложения, которые передают, требуют любительского позывного или разрешённого использования.</p></div>
<p><b>Клавиши.</b> {rl2x(TT(c15.CAP))}</p>
<p class="small">Версия {VER} · Бесплатно, некоммерчески, не продавать · лицензия Creative Commons BY-NC-SA 4.0. Автор руководства: Aymeric (ic3ric4), документация составлена с помощью ИИ. Приложения и логотипы: F4HWN и упомянутые авторы.</p>"""
elif EN:
    pres = f"""<h1>Booklet: the overlay applications</h1>
<p><b>OpenBookRadio · Radio Listening Guide</b></p>
<p>UV-K1 · UV-K5 V3 — all the overlay applications from F4HWN Fusion v7 and the community, with their screen, keys and role.</p>
<p>Taken from the UV-K1 / UV-K5 V3 annex of the “Radio Listening Guide” (OpenBookRadio): sheet K16. The sheet numbers quoted refer to the full book (PDF).</p>
<div class="note"><p><b>Receive or transmit.</b> Each application is marked <b>“Receive only”</b> or <b>“TRANSMITS: licence required”</b>. On a color e-reader, the screen frame is green (receive) or red (transmit). Applications that transmit require an amateur call sign or an authorized use.</p></div>
<p><b>Keys.</b> {rl2x(TT(c15.CAP))}</p>
<p class="small">Version {VER} · Free, non-commercial, not for sale · Creative Commons BY-NC-SA 4.0 licence. Author of the guide: Aymeric (ic3ric4), documentation written with the help of an AI. Applications and logos: F4HWN and the authors credited.</p>"""
add("presentation.xhtml", page(L("Présentation", "Introduction"), pres), "application/xhtml+xml", sp=True, title=L("Présentation", "Introduction"))

# ---------------------------------------------------------------- K16 liste
rows = []
for n, fn in c15.LIST:
    ic = c15._ICON_ID.get(n)
    cell = f'<img src="{img("ic", ic, IMG + f"app_{ic}.png")}" alt=""/>' if ic and os.path.exists(IMG + f"app_{ic}.png") else ""
    em = L(" <b>(émission)</b>", " <b>(transmit)</b>") if "(émission)" in n or n in c15.TX_EXTRA else ""
    rows.append(f'<tr><td class="ic">{cell}</td><td><b>{html.escape(c15._title(n))}</b>{em}</td><td>{rl2x(TT(fn))}</td></tr>')
k16 = (L("<h1>Fiche K16 · Overlay : toutes les applications</h1>", "<h1>Sheet K16 · Overlay: all the applications</h1>")
       + L("<p>Depuis la v7, les applications sont dans Fusion : elles se lancent par <b>F + 7</b>, après avoir réglé le VFO de réception. Elles sont données ici par ordre alphabétique ; "
           "les pages suivantes présentent chacune avec son écran, ses touches et son rôle.</p>",
           "<p>Since v7, the applications are part of Fusion: they are launched with <b>F + 7</b>, after setting the receive VFO. They are listed here in alphabetical order; "
           "the following pages present each one with its screen, keys and role.</p>")
       + '<table><tr><th></th><th>Application</th><th>' + L("Fonction", "Function") + '</th></tr>' + "".join(rows) + "</table>"
       + L("<p class=\"small\">Les applications officielles de la v7.0.0, sans les jeux (Sonde M10, M20 et RS41 sont trois applications réunies sur une ligne). Les deux démonstrations graphiques n'ont pas de page. Logos : catalogue d'applications d'UV Studio (F4HWN).</p>",
           "<p class=\"small\">The official v7.0.0 applications, without the games (Sonde M10, M20 and RS41 are three applications on one line). The two graphic demos have no page of their own. Logos: UV Studio application catalog (F4HWN).</p>"))
rows = "".join(f"<tr><td><b>{html.escape(c[1])}</b> {c[3]}</td><td>{html.escape(c[2])}</td><td>{rl2x(TT(c[4]))}</td></tr>" for c in c15.COMMUNITY)
k16 += (L("<h2>Applications des utilisateurs</h2>", "<h2>User applications</h2>")
        + L("<div class=\"note\"><p><b>À lire avant d'installer.</b> Ces applications viennent du dépôt « fusion-community » (onglet Community de UV Studio). Elles sont proposées par leurs auteurs et <b>ne sont pas vérifiées par F4HWN</b>. "
            "N'installe que celles d'un auteur de confiance et n'émets que là où ta licence le permet.</p></div>",
            "<div class=\"note\"><p><b>Read before installing.</b> These applications come from the “fusion-community” repository (Community tab of UV Studio). They are offered by their authors and <b>are not checked by F4HWN</b>. "
            "Only install those from an author you trust and only transmit where your licence allows.</p></div>")
        + f"<table><tr><th>Application</th><th>{L('Auteur', 'Author')}</th><th>{L('Fonction', 'Function')}</th></tr>{rows}</table>")
add("k16.xhtml", page(L("Fiche K16", "Sheet K16"), k16), "application/xhtml+xml", sp=True, title=L("K16 · Toutes les applications", "K16 · All the applications"))


def card(n, com=None):
    tx = "(émission)" in n or n in c15.TX_EXTRA
    if com:
        tx = com[6] is not False
    fn, tk = (com[4], com[5]) if com else c15._DETAIL[n]
    fn, tk = TT(fn), TT(tk)
    ic = None if com else c15._ICON_ID.get(n)
    icon = f'<img src="{img("ic", ic, IMG + f"app_{ic}.png")}" alt=""/>' if ic and os.path.exists(IMG + f"app_{ic}.png") else ""
    scr = IMG + (f"screens/community_{com[0]}.png" if com else f"screens/{c15._slug(n)}.png")
    shot = (f'<div class="screen"><img src="{img("sc", (com[0] if com else c15._slug(n)), scr)}" alt="{L('Écran de', 'Screen of')} {html.escape(c15._title(n))}"/></div>'
            if os.path.exists(scr) else "")
    if tx:
        mode = L("ÉMISSION POSSIBLE : non vérifié", "MAY TRANSMIT: not checked") if (com and com[6] is None) else L("ÉMET : licence requise", "TRANSMITS: licence required")
    else:
        mode = L("Réception seule (selon l'auteur)", "Receive only (according to the author)") if com else L("Réception seule", "Receive only")
    keys = "".join(f"<li>{rl2x(k.strip())}</li>" for k in tk.split(" · "))
    by = f" <b>{html.escape(com[2])}</b>, version {com[3]}." if com else ""
    return (f'<div class="{"tx" if tx else "rx"}"><h3>{icon}{html.escape(c15._title(n))}</h3>{shot}'
            f'<p class="mode">{mode}</p><ul class="keys">{keys}</ul><p class="small">{rl2x(fn)}{by}</p></div>')


for i, names in enumerate(c15._chunks(), 1):
    t = L("Fiche K16 · Applications overlay", "Sheet K16 · Overlay applications")
    body = (f"<h1>{html.escape(t)}</h1>" if i == 1 else "") + "".join(card(n) for n in names)
    add(f"k17_{i}.xhtml", page(t, body), "application/xhtml+xml", sp=True, title=f"K16 · {c15._title(names[0])} {L('à', 'to')} {c15._title(names[-1])}")

body = (L("<h1>Fiche K16 · Applications des utilisateurs</h1>", "<h1>Sheet K16 · User applications</h1>")
        + L("<p>Applications <b>non vérifiées par F4HWN</b>, publiées par leurs auteurs pour Fusion v6.3.0 ou v7.0.0 selon l'application. « Réception seule » d'après leur description ; "
            "« émission possible » quand elles peuvent émettre ou qu'on ne le sait pas. Les touches non indiquées restent à compléter.</p>",
            "<p>Applications <b>not checked by F4HWN</b>, published by their authors for Fusion v6.3.0 or v7.0.0 depending on the application. “Receive only” according to their description; "
            "“may transmit” when they can transmit or it is not known. Keys not shown are still to be completed.</p>")
        + "".join(card(c[1], c) for c in c15.COMMUNITY)
        + L("<p class=\"small\">Sources : dépôt github.com/armel/fusion-community et sa liste apps.json ; les auteurs gardent les droits de leur application.</p>",
            "<p class=\"small\">Sources: github.com/armel/fusion-community repository and its apps.json list; the authors keep the rights to their application.</p>"))
add("k17_u.xhtml", page(L("Fiche K16", "Sheet K16"), body), "application/xhtml+xml", sp=True, title=L("K16 · Applications des utilisateurs", "K16 · User applications"))

# ---------------------------------------------------------------- 4e de couverture
add("images/back.jpg", jpg(SCR + "covers/back_v7_sans_logos.jpg", maxw=1024, q=82), "image/jpeg")
add("back.xhtml", page(L("Quatrième de couverture", "Back cover"), '<div class="cover"><img src="images/back.jpg" alt="' + L("Ensemble, on va plus loin : merci à tous les contributeurs.", "Together we go further: thanks to all the contributors.") + '"/></div>'
                       '<p class="small" style="text-align:center">' + L("Annexe", "Annex") + ' · Overlay App · UV-K1 · UV-K5 V3</p>'),
    "application/xhtml+xml", sp=True, title=L("Quatrième de couverture", "Back cover"))

# ---------------------------------------------------------------- navigation (EPUB 3) et NCX (EPUB 2)
nav = "<nav epub:type=\"toc\" id=\"toc\"><h1>" + L("Sommaire", "Contents") + "</h1><ol>" + "".join(f'<li><a href="{h}">{html.escape(t)}</a></li>' for h, t in toc) + "</ol></nav>"
nav += '<nav epub:type="landmarks" hidden="hidden"><ol><li><a epub:type="cover" href="cover.xhtml">' + L("Couverture", "Cover") + '</a></li><li><a epub:type="bodymatter" href="k16.xhtml">' + L("Début", "Start") + '</a></li></ol></nav>'
add("nav.xhtml", page(L("Sommaire", "Contents"), nav), "application/xhtml+xml", props="nav")
TITLE = L("OpenBookRadio · Livret : les applications overlay (UV-K1 · UV-K5 V3)", "OpenBookRadio · Booklet: the overlay applications (UV-K1 · UV-K5 V3)")
ncx = ('<?xml version="1.0" encoding="utf-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">'
       f'<head><meta name="dtb:uid" content="{BOOKID}"/><meta name="dtb:depth" content="1"/><meta name="dtb:totalPageCount" content="0"/><meta name="dtb:maxPageNumber" content="0"/></head>'
       f'<docTitle><text>{html.escape(TITLE)}</text></docTitle><navMap>'
       + "".join(f'<navPoint id="n{i}" playOrder="{i}"><navLabel><text>{html.escape(t)}</text></navLabel><content src="{h}"/></navPoint>' for i, (h, t) in enumerate(toc, 1))
       + "</navMap></ncx>")
add("toc.ncx", ncx, "application/x-dtbncx+xml")

man = "\n".join(f'<item id="{i}" href="{h}" media-type="{m}"' + (f' properties="{p}"' if p else "") + "/>" for i, h, m, p in manifest)
cover_id = [i for i, h, m, p in manifest if h == "images/cover.jpg"][0]
opf = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" xml:lang="{LANG}">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="bookid">{BOOKID}</dc:identifier>
<dc:title>{html.escape(TITLE)}</dc:title>
<dc:language>{LANG}</dc:language>
<dc:creator>Aymeric (ic3ric4)</dc:creator>
<dc:publisher>OpenBookRadio</dc:publisher>
<dc:rights>Creative Commons BY-NC-SA 4.0 · {L("gratuit, non commercial, ne pas vendre", "free, non-commercial, not for sale")}</dc:rights>
<dc:description>{L("Toutes les applications overlay des radios Quansheng UV-K1 et UV-K5 V3 (F4HWN Fusion v7 et communauté) : écran, touches et rôle.", "All the overlay applications of the Quansheng UV-K1 and UV-K5 V3 radios (F4HWN Fusion v7 and community): screen, keys and role.")} Version {VER}.</dc:description>
<meta property="dcterms:modified">{NOW}</meta>
<meta name="cover" content="{cover_id}"/>
</metadata>
<manifest>
{man}
</manifest>
<spine toc="{[i for i, h, m, p in manifest if h == 'toc.ncx'][0]}">
""" + "\n".join(f'<itemref idref="{s}"/>' for s in spine) + """
</spine>
<guide><reference type="cover" title="Cover" href="cover.xhtml"/><reference type="toc" title="Contents" href="nav.xhtml"/></guide>
</package>
"""
container = ('<?xml version="1.0" encoding="utf-8"?>\n<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
             '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')

with zipfile.ZipFile(OUT, "w") as z:
    z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
    z.writestr("META-INF/container.xml", container, compress_type=zipfile.ZIP_DEFLATED)
    z.writestr("OEBPS/content.opf", opf, compress_type=zipfile.ZIP_DEFLATED)
    for h, d in files.items():
        z.writestr("OEBPS/" + h, d, compress_type=zipfile.ZIP_DEFLATED if not h.endswith(".jpg") else zipfile.ZIP_STORED)
print("ok", OUT, len(files), "fichiers", sum(len(d) for d in files.values()) // 1024, "Ko")
if _LMISS and os.environ.get("OBR_LMISS"): json.dump(sorted(_LMISS), open(os.environ["OBR_LMISS"], "w"), ensure_ascii=False, indent=0)
