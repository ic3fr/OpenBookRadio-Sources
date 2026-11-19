# -*- coding: utf-8 -*-
"""EPUB du livret Overlay (français), pour le plus grand nombre de liseuses.
EPUB 3 avec table NCX (EPUB 2) en plus ; XHTML et CSS simples, sans script ni police intégrée ;
couleurs doublées d'un texte (lisible en noir et blanc) ; images en niveaux de gris JPEG pour l'encre électronique.
Usage : python3 make_epub_overlay.py SORTIE.epub [VERSION]"""
import sys, os, re, io, zipfile, uuid, datetime, html
SCR = "/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad/"
sys.path.insert(0, SCR + "guide_en")
import lib
lib.fix = lambda t: t
lib.linknums = lambda t: t
import c15
from PIL import Image

OUT = sys.argv[1]
VER = sys.argv[2] if len(sys.argv) > 2 else "V7.0"
IMG = SCR + "imgs_en_all/"
LANG = "en"
BOOKID = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "openbookradio/overlay/en"))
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
cov_png = SCR + "covers/cover_epub_overlay_en.png"
add("images/cover.jpg", jpg(cov_png, q=85), "image/jpeg", props="cover-image")
add("cover.xhtml", page("Cover", '<div class="cover"><img src="images/cover.jpg" alt="Cover: Overlay App annex, UV-K1 · UV-K5 V3 applications"/></div>'),
    "application/xhtml+xml", sp=True, title="Cover")
add("style.css", CSS, "text/css")

# ---------------------------------------------------------------- présentation
pres = f"""<h1>Booklet: overlay applications</h1>
<p><b>OpenBookRadio · Radio Listening Guide</b></p>
<p>UV-K1 · UV-K5 V3 — all the overlay applications from F4HWN Fusion v7 and from the community, with their screen, keys and role.</p>
<p>Taken from the UV-K1 / UV-K5 V3 annex of the “Radio Listening Guide” (OpenBookRadio): sheets K17 to K22. The sheet numbers quoted refer to the full book (PDF).</p>
<div class="note"><p><b>Receive or transmit.</b> Each application is marked <b>“Receive only”</b> or <b>“TRANSMITS: licence required”</b>. On a color e-reader, the screen frame is green (receive) or red (transmit). Applications that transmit require an amateur radio callsign or an authorized use.</p></div>
<p><b>Keys.</b> {rl2x(c15.CAP)}</p>
<p class="small">Version {VER} · Free, non-commercial, not for sale · Creative Commons BY-NC-SA 4.0 licence. Author of the guide: Aymeric (ic3ric4), documentation written with the help of an AI. Applications and logos: F4HWN and the authors credited.</p>"""
add("presentation.xhtml", page("Introduction", pres), "application/xhtml+xml", sp=True, title="Introduction")

# ---------------------------------------------------------------- K17 liste
rows = []
for n in c15.ALL:
    ic = c15._ICON_ID.get(n)
    cell = f'<img src="{img("ic", ic, IMG + f"app_{ic}.png")}" alt=""/>' if ic and os.path.exists(IMG + f"app_{ic}.png") else ""
    em = " <b>(TX)</b>" if ("(TX)" not in n) and n in c15.TX_EXTRA else ""
    rows.append(f'<tr><td class="ic">{cell}</td><td><b>{html.escape(c15._title(n))}</b>{em}</td><td>{rl2x(c15._DETAIL[n][0])}</td></tr>')
k17 = ("<h1>Sheet K17 · Overlay apps: alphabetical list</h1>"
       "<p>Since v7, the apps are part of Fusion: they are started with <b>F + 7</b>, after setting the receive VFO. They are listed here in alphabetical order; "
       "the following pages show each one with its screen, keys and role.</p>"
       '<table><tr><th></th><th>App</th><th>Function</th></tr>' + "".join(rows) + "</table>"
       "<p class=\"small\">The catalog also has games (Breakout, Hell Maze, Minesweeper, Rapid Roll, Snake, Sokoban, Space Impact, Tetris) and graphics demos (Cube3D, Plasma), not described here. Logos: UV Studio app catalog (F4HWN).</p>")
rows = "".join(f"<tr><td><b>{html.escape(c[1])}</b> {c[3]}</td><td>{html.escape(c[2])}</td><td>{rl2x(c[4])}</td></tr>" for c in c15.COMMUNITY)
k17 += ("<h2>User apps</h2>"
        "<div class=\"note\"><p><b>Read before installing.</b> These apps come from the “fusion-community” repository (Community tab of UV Studio). They are offered by their authors and <b>are not checked by F4HWN</b>. "
        "Only install those from an author you trust, and only transmit where your licence allows it.</p></div>"
        f"<table><tr><th>App</th><th>Author</th><th>Function</th></tr>{rows}</table>")
add("k17.xhtml", page("Sheet K17", k17), "application/xhtml+xml", sp=True, title="K17 · Alphabetical list")


def card(n, com=None):
    tx = "(TX)" in n or n in c15.TX_EXTRA
    if com:
        tx = com[6] is not False
    fn, tk = (com[4], com[5]) if com else c15._DETAIL[n]
    ic = None if com else c15._ICON_ID.get(n)
    icon = f'<img src="{img("ic", ic, IMG + f"app_{ic}.png")}" alt=""/>' if ic and os.path.exists(IMG + f"app_{ic}.png") else ""
    scr = IMG + (f"screens/community_{com[0]}.png" if com else f"screens/{c15._slug(n)}.png")
    shot = (f'<div class="screen"><img src="{img("sc", (com[0] if com else c15._slug(n)), scr)}" alt="Screen of {html.escape(c15._title(n))}"/></div>'
            if os.path.exists(scr) else "")
    if tx:
        mode = "MAY TRANSMIT: not checked" if (com and com[6] is None) else "TRANSMITS: licence required"
    else:
        mode = "Receive only (according to the author)" if com else "Receive only"
    keys = "".join(f"<li>{rl2x(k.strip())}</li>" for k in tk.split(" · "))
    by = f" <b>{html.escape(com[2])}</b>, version {com[3]}." if com else ""
    return (f'<div class="{"tx" if tx else "rx"}"><h3>{icon}{html.escape(c15._title(n))}</h3>{shot}'
            f'<p class="mode">{mode}</p><ul class="keys">{keys}</ul><p class="small">{rl2x(fn)}{by}</p></div>')


for key, names in zip(c15.SHEET_KEYS, c15._chunks()):
    t = f"Sheet {key} · Overlay: {c15._title(names[0])} to {c15._title(names[-1])}"
    body = f"<h1>{html.escape(t)}</h1>" + "".join(card(n) for n in names)
    add(f"{key.lower()}.xhtml", page(t, body), "application/xhtml+xml", sp=True, title=f"{key} · {c15._title(names[0])} to {c15._title(names[-1])}")

body = ("<h1>Sheet K22 · Overlay: user apps</h1>"
        "<p>Apps <b>not checked by F4HWN</b>, published by their authors for Fusion v6.3.0. “Receive only” according to their description; "
        "“may transmit” when they can transmit or when we do not know. Keys not given are still to be completed.</p>"
        + "".join(card(c[1], c) for c in c15.COMMUNITY)
        + "<p class=\"small\">Sources: github.com/armel/fusion-community repository and its apps.json list; the authors keep the rights to their apps.</p>")
add("k22.xhtml", page("Sheet K22", body), "application/xhtml+xml", sp=True, title="K22 · User apps")

# ---------------------------------------------------------------- 4e de couverture
add("images/back.jpg", jpg(SCR + "covers/back_v7_sans_logos.jpg", maxw=1024, q=82), "image/jpeg")
add("back.xhtml", page("Back cover", '<div class="cover"><img src="images/back.jpg" alt="Together, we go further: thank you to all contributors."/></div>'
                       '<p class="small" style="text-align:center">Annex · Overlay App · UV-K1 · UV-K5 V3</p>'),
    "application/xhtml+xml", sp=True, title="Back cover")

# ---------------------------------------------------------------- navigation (EPUB 3) et NCX (EPUB 2)
nav = "<nav epub:type=\"toc\" id=\"toc\"><h1>Contents</h1><ol>" + "".join(f'<li><a href="{h}">{html.escape(t)}</a></li>' for h, t in toc) + "</ol></nav>"
nav += '<nav epub:type="landmarks" hidden="hidden"><ol><li><a epub:type="cover" href="cover.xhtml">Cover</a></li><li><a epub:type="bodymatter" href="k17.xhtml">Start</a></li></ol></nav>'
add("nav.xhtml", page("Contents", nav), "application/xhtml+xml", props="nav")
TITLE = "OpenBookRadio · Booklet: overlay applications (UV-K1 · UV-K5 V3)"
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
<dc:rights>Creative Commons BY-NC-SA 4.0 · free, non-commercial, not for sale</dc:rights>
<dc:description>All the overlay applications of the Quansheng UV-K1 and UV-K5 V3 radios (F4HWN Fusion v7 and community): screen, keys and role. Version {VER}.</dc:description>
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
