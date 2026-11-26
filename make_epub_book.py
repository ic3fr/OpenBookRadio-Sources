# -*- coding: utf-8 -*-
"""EPUB of the whole book (all parts), converted from the reportlab story: one XHTML file per sheet.
EPUB 3 + NCX (EPUB 2), simple XHTML/CSS, no script, no embedded font, images as JPEG/PNG.
Usage: python3 make_epub_book.py SRC_DIR OUT.epub LANG VERSION "Title" cover.png back.png "mod mod @uvk mod … @man cman"
"""
import sys, os, re, io, zipfile, uuid, datetime, html, importlib
SRC, OUT, LANG, VER, TITLE, COVER, BACK, MODS = sys.argv[1:9]
SCR = "/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad/"
sys.path.insert(0, SRC); sys.path.insert(1, SCR)
os.environ["OBR_DOC"] = "all"
import lib
TRLG = os.environ.get("OBR_TR", "")  # langue de traduction (tr/book/<lg>.json), vide = français
if TRLG:
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
    import tr_book; TRMISS = []; tr_book.install(lib, TRLG, TRMISS)
from lib import *
from reportlab.platypus import Paragraph, Table, Spacer, PageBreak, CondPageBreak, KeepTogether, NextPageTemplate, Flowable
from reportlab.platypus import Image as RLImage
from PIL import Image as PILImage
MODS = MODS.split()
lib.PARTS = {"book"} | {m[1:] for m in MODS if m.startswith("@")}
STATE.update(pages={}, part_start={}, total=0, ch=None, num="", title="", sub="", badge="", _outch=None, part="book")

# ------------------------------------------------------------------ story, as in build.py
import extras, front
EPART = os.environ.get("OBR_EPUB_PART", "")  # tomes (V6.98) : book, uvk ou man ; vide = tout le livre
if EPART and EPART != "book":
    STATE["part"] = EPART
    story = [("PART", EPART)] + extras.notice_story() + front.story_annex(EPART)
    for m in MODS:
        if not m.startswith("@"):
            story += importlib.import_module(m).story()
    MODS = []
    done_end = True
else:
    story = [("PART", "book")] + extras.notice_story() + front.story()
    done_end = False
def book_end():
    import credits, cfutur
    return credits.story() + cfutur.story()
for m in MODS:
    if m.startswith("@"):
        if not done_end:
            story += book_end(); done_end = True
        story += [("PART", m[1:])] + front.story_annex(m[1:])
        continue
    story += importlib.import_module(m).story()
if not done_end:
    story += book_end()

# ------------------------------------------------------------------ conversion
files, manifest, spine, toc = {}, [], [], []
def add(href, data, mt, props=None, sp=False):
    iid = "i" + re.sub(r"[^A-Za-z0-9]", "_", href)
    files[href] = data if isinstance(data, bytes) else data.encode("utf-8")
    manifest.append((iid, href, mt, props))
    if sp: spine.append(iid)
    return iid

_imgs = {}
def image(path, maxw=1000):
    if path in _imgs: return _imgs[path]
    im = PILImage.open(path)
    has_alpha = im.mode in ("RGBA", "LA", "P")
    im = im.convert("RGBA") if has_alpha else im.convert("RGB")
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), PILImage.LANCZOS)
    b = io.BytesIO()
    name = f"images/im{len(_imgs):03d}"
    if has_alpha or im.width * im.height < 120000:
        if has_alpha:
            bg = PILImage.new("RGB", im.size, (255, 255, 255)); bg.paste(im, mask=im.split()[3]); im = bg
        im.save(b, "PNG", optimize=True); name += ".png"; mt = "image/png"
    else:
        im.save(b, "JPEG", quality=82, optimize=True); name += ".jpg"; mt = "image/jpeg"
    add(name, b.getvalue(), mt)
    _imgs[path] = name
    return name

KEYFILE = {}   # bookmark key -> xhtml file
def x(t):
    """reportlab markup -> XHTML"""
    if t is None: return ""
    t = str(t)
    t = t.replace("&nbsp;", "&#160;")
    t = re.sub(r"&(?!(#\d+|#x[0-9a-fA-F]+|amp|lt|gt|quot|apos);)", "&amp;", t)
    t = re.sub(r"<a\s+href=\"#([^\"]+)\"[^>]*>", lambda m: f'<a href="@@{m.group(1)}@@">', t)
    t = re.sub(r"<a\s+href=\"(https?://[^\"]+)\"[^>]*>", r'<a href="\1">', t)
    t = re.sub(r"<font([^>]*)>", lambda m: "<span" + ((' style="color:' + re.search(r"color=['\"]?(#?\w+)", m.group(1)).group(1) + '"') if "color" in m.group(1) else "") + ">", t)
    t = t.replace("</font>", "</span>")
    t = re.sub(r"<(/?)super>", r"<\1sup>", t)
    t = re.sub(r"<(/?)strike>", r"<\1s>", t)
    t = re.sub(r"<br\s*/?>", "<br/>", t)
    t = re.sub(r"<(?!/?(b|i|u|span|a|sup|sub|s|br)\b)", "&lt;", t)
    return t

def ptext(p):
    return x(getattr(p, "text", "") or "")

def cell_html(c):
    if c is None: return ""
    if isinstance(c, str): return x(c)
    if isinstance(c, (list, tuple)): return "".join(cell_html(e) for e in c)
    return "".join(flow(c))

def flow(f):
    out = []
    if isinstance(f, tuple):
        return out
    if isinstance(f, (Spacer, PageBreak, CondPageBreak, NextPageTemplate)):
        return out
    if isinstance(f, KeepTogether):
        for e in f._content: out += flow(e)
        return out
    if isinstance(f, list):
        for e in f: out += flow(e)
        return out
    if isinstance(f, Paragraph):
        sn = f.style.name
        t = ptext(f)
        if not t.strip(): return out
        if sn == "h": out.append(f"<h3>{t}</h3>")
        elif sn == "b" or f.bulletText: out.append(f"<li>{t}</li>")
        elif sn == "cap": out.append(f'<p class="small">{t}</p>')
        elif sn == "code": out.append(f"<pre>{t.replace('<br/>', chr(10))}</pre>")
        elif sn in ("t",): out.append(f"<h1>{t}</h1>")
        elif sn in ("s",): out.append(f'<p class="lead">{t}</p>')
        elif str(getattr(f.style, "fontName", "")).endswith("-B") and getattr(f.style, "fontSize", 0) >= 9.5: out.append(f"<h3>{t}</h3>")
        else: out.append(f"<p>{t}</p>")
        return out
    if isinstance(f, RLImage):
        fn = getattr(f, "filename", None) or getattr(f, "fileName", None)
        if fn and os.path.exists(fn):
            out.append(f'<div class="fig"><img src="{image(fn)}" alt=""/></div>')
        return out
    if isinstance(f, Table):
        cv = f._cellvalues
        nr, nc = len(cv), len(cv[0]) if cv else 0
        allempty = all((c == "" or c is None) for r in cv for c in r)
        if allempty:   # zone de notes à la main
            out.append('<div class="notes">' + "".join('<p class="line">&#160;</p>' for _ in range(min(nr, 4))) + "</div>")
            return out
        if nr == 1 and nc == 1:
            c = cv[0][0]
            inner = cell_html(c)
            if isinstance(c, Paragraph) and c.style.name == "code":
                out.append(inner); return out
            out.append(f'<div class="note">{inner}</div>'); return out
        rows = []
        for ri, r in enumerate(cv):
            tag = "th" if (ri == 0 and r and isinstance(r[0], Paragraph) and r[0].style.name == "head") else "td"
            cells = "".join(f"<{tag}>{_wrapli(cell_html(c))}</{tag}>" for c in r)
            rows.append(f"<tr>{cells}</tr>")
        out.append('<table>' + "".join(rows) + "</table>")
        return out
    cls = f.__class__.__name__
    if cls == "Marker":
        out.append(("MARK", f))
        return out
    if cls == "CreditsMark":
        out.append(("CREDITS", f)); return out
    if cls in ("PartMark", "FuturMark"):
        out.append(("FUTUR", f) if cls == "FuturMark" else ("", None))
        return out
    if cls == "FillNotes":   # zone de notes qui remplit la page : inutile sur liseuse
        return out
    png = _raster(f)          # autre dessin (SymGrid, schémas faits par le code…) : rendu en image
    if png:
        out.append(f'<div class="fig"><img src="{image(png)}" alt=""/></div>')
        return out
    UNKNOWN.add(cls)
    return out
UNKNOWN = set()
_RAST = [0]

def _raster(f):
    """Dessine un Flowable inconnu sur une page à sa taille, puis le convertit en PNG (150 dpi)."""
    import tempfile, subprocess
    from reportlab.pdfgen import canvas as _cv
    try:
        w, h = f.wrap(FW, 2000)
        if w <= 0 or h <= 0: return None
        d = tempfile.mkdtemp(); _RAST[0] += 1
        pdf = os.path.join(d, "f.pdf"); c = _cv.Canvas(pdf, pagesize=(w, h))
        f.drawOn(c, 0, 0); c.showPage(); c.save()
        base = os.path.join(d, f"flow{_RAST[0]}")
        subprocess.run(["pdftoppm", "-r", "150", "-png", "-singlefile", pdf, base], check=True)
        return base + ".png"
    except Exception as e:
        return None

def _wrapli(h):
    return re.sub(r"((?:<li>.*?</li>)+)", r"<ul>\1</ul>", h, flags=re.S)

# ------------------------------------------------------------------ split into sections
sections = []   # (href, title, level, [html])
cur = None
part = "book"
PNAME = PART_NAME
def new(href, title, level=1, head_html=""):
    global cur
    cur = [href, title, level, [head_html] if head_html else []]
    sections.append(cur)
new("front.xhtml", {"en": "Read this first", "fr": "À lire avant de commencer", "pt": "Ler antes de começar", "de": "Vor dem Start lesen", "nl": "Eerst lezen", "cs": "Přečti si nejdřív", "es": "Léelo antes de empezar", "uk": "Прочитай, перш ніж почати", "ru": "Прочитай, прежде чем начать"}.get(LANG, "Start"), 1)
for f in story:
    if isinstance(f, tuple) and f and f[0] == "PART":
        part = f[1]
        if part != "book":
            KEYFILE["part_" + part] = f"part_{part}.xhtml"
            new(f"part_{part}.xhtml", PNAME[part], 0, f"<h1 class=\"part\" id=\"part_{part}\">{html.escape(PNAME[part])}</h1>")
        continue
    for e in flow(f):
        if isinstance(e, tuple):
            if e[0] == "MARK":
                m = e[1]
                href = f"s_{m.key}.xhtml"
                KEYFILE[m.key] = href
                lab = {"en": "Sheet", "fr": "Fiche", "pt": "Ficha", "de": "Blatt", "nl": "Blad", "cs": "List", "es": "Ficha", "uk": "Аркуш", "ru": "Лист"}.get(LANG, "Sheet")
                hh = (f'<p class="chap">{x(chlab(m.ch))}</p><h1 id="{m.key}">{lab} {x(m.num)} · {x(m.title)}</h1>'
                      f'<p class="sub">{x(m.sub)}</p>' + (f'<p class="badge">{x(m.badge)}</p>' if m.badge else ""))
                new(href, f"{lab} {m.num} · {m.title}", 2, hh)
            elif e[0] == "FUTUR":
                KEYFILE["futur"] = "futur.xhtml"
                new("futur.xhtml", {"en": "Notes to the future AI", "fr": "Notes à la future IA", "pt": "Notas para a futura IA", "de": "Notizen an die künftige KI", "nl": "Notities voor de toekomstige AI", "cs": "Poznámky pro budoucí AI", "es": "Notas para la futura IA", "uk": "Нотатки для майбутнього ШІ", "ru": "Заметки для будущего ИИ"}.get(LANG, "Notes"), 1, '<span id="futur"></span>')
            elif e[0] == "CREDITS":
                KEYFILE["credits"] = "credits.xhtml"
                new("credits.xhtml", {"en": "Credits", "fr": "Crédits", "pt": "Créditos", "de": "Danksagungen", "nl": "Dankwoord", "cs": "Poděkování", "es": "Créditos", "uk": "Подяки", "ru": "Благодарности"}.get(LANG, "Credits"), 1, '<span id="credits"></span>')
            continue
        cur[3].append(e)


CSS = """
body { margin: 0 3%; font-family: serif; line-height: 1.4; }
h1 { font-size: 1.35em; margin: 0.6em 0 0.3em; } h1.part { font-size: 1.8em; text-align: center; margin-top: 30%; }
h3 { font-size: 1.05em; margin: 1.1em 0 0.3em; page-break-after: avoid; }
p { margin: 0.35em 0; } p.chap { font-size: 0.75em; letter-spacing: 0.05em; color: #555; margin: 0.4em 0 0; }
p.sub { font-style: italic; margin-top: 0; } p.badge { font-size: 0.8em; color: #555; }
p.lead { font-size: 1.1em; } .small { font-size: 0.85em; color: #444; }
li { margin: 0.15em 0; } ul { margin: 0.3em 0 0.5em 1.2em; padding: 0; }
.note { border-left: 4px solid #888; background: #f3f3f3; padding: 0.4em 0.6em; margin: 0.7em 0; }
.fig { text-align: center; margin: 0.6em 0; } .fig img { max-width: 100%; height: auto; }
table { border-collapse: collapse; width: 100%; margin: 0.6em 0; font-size: 0.85em; }
th { background: #1F3A5F; color: #fff; text-align: left; padding: 0.25em; }
td { border-bottom: 1px solid #aaa; padding: 0.25em; vertical-align: top; }
td img { max-width: 100%; max-height: 3em; width: auto; height: auto; }
pre { font-size: 0.8em; white-space: pre-wrap; background: #eef1f5; padding: 0.4em; }
.notes p.line { border-bottom: 1px solid #999; margin: 0.9em 0; }
.cover { text-align: center; } .cover img { max-width: 100%; height: auto; }
"""
def page(title, body, wrap=True):
    body = re.sub(r'<a href="@@([^@]+)@@">(.*?)</a>', lambda m: (f'<a href="{KEYFILE[m.group(1)]}#{m.group(1)}">{m.group(2)}</a>' if m.group(1) in KEYFILE else m.group(2)), body, flags=re.S)
    if wrap:
        body = _wrapli(body)
    return ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
            f'<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="{LANG}" lang="{LANG}">\n'
            f'<head><meta charset="utf-8"/><title>{html.escape(title)}</title><link rel="stylesheet" type="text/css" href="style.css"/></head>\n<body>\n{body}\n</body></html>\n')

add("style.css", CSS, "text/css")
cov = add("images/cover.jpg", (lambda: (lambda b: (PILImage.open(COVER).convert("RGB").save(b, "JPEG", quality=85), b.getvalue())[1])(io.BytesIO()))(), "image/jpeg", props="cover-image")
add("cover.xhtml", page("Cover", '<div class="cover"><img src="images/cover.jpg" alt="Cover"/></div>'), "application/xhtml+xml", sp=True)
for href, title, level, parts in sections:
    if not parts: continue
    add(href, page(title, "\n".join(parts)), "application/xhtml+xml", sp=True)
    toc.append((href, title, level))
bk = image(BACK, 1024)
add("back.xhtml", page("Back cover", f'<div class="cover"><img src="{bk}" alt="Back cover"/></div>'), "application/xhtml+xml", sp=True)

# nav: parts (level 0/1) with sheets nested
def navlist():
    out, open_ = ["<ol>"], False
    for href, title, level in toc:
        if level == 2:
            if not open_: out.append("<ol>"); open_ = True
            out.append(f'<li><a href="{href}">{html.escape(title)}</a></li>')
        else:
            if open_: out.append("</ol></li>"); open_ = False
            else:
                if len(out) > 1: out.append("</li>")
            out.append(f'<li><a href="{href}">{html.escape(title)}</a>')
    if open_: out.append("</ol></li>")
    elif len(out) > 1: out.append("</li>")
    out.append("</ol>")
    return "".join(out)
CT = {"en": "Contents", "fr": "Sommaire", "pt": "Sumário", "de": "Inhalt", "nl": "Inhoud", "cs": "Obsah", "es": "Índice", "uk": "Зміст", "ru": "Содержание"}.get(LANG, "Contents")
nav = f'<nav epub:type="toc" id="toc"><h1>{CT}</h1>{navlist()}</nav>'
nav += '<nav epub:type="landmarks" hidden="hidden"><ol><li><a epub:type="cover" href="cover.xhtml">Cover</a></li></ol></nav>'
add("nav.xhtml", page(CT, nav, wrap=False), "application/xhtml+xml", props="nav", sp=False)
BOOKID = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, f"openbookradio/book/{LANG}"))
pts, n = [], 0
for href, title, level in toc:
    n += 1; pts.append(f'<navPoint id="n{n}" playOrder="{n}"><navLabel><text>{html.escape(title)}</text></navLabel><content src="{href}"/></navPoint>')
ncx = ('<?xml version="1.0" encoding="utf-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">'
       f'<head><meta name="dtb:uid" content="{BOOKID}"/><meta name="dtb:depth" content="1"/><meta name="dtb:totalPageCount" content="0"/><meta name="dtb:maxPageNumber" content="0"/></head>'
       f'<docTitle><text>{html.escape(TITLE)}</text></docTitle><navMap>' + "".join(pts) + "</navMap></ncx>")
ncxid = add("toc.ncx", ncx, "application/x-dtbncx+xml")
NOW = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
man = "\n".join(f'<item id="{i}" href="{h}" media-type="{m}"' + (f' properties="{p}"' if p else "") + "/>" for i, h, m, p in manifest)
opf = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" xml:lang="{LANG}">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="bookid">{BOOKID}</dc:identifier><dc:title>{html.escape(TITLE)}</dc:title><dc:language>{LANG}</dc:language>
<dc:creator>Aymeric (ic3ric4)</dc:creator><dc:publisher>OpenBookRadio</dc:publisher>
<dc:rights>Creative Commons BY-NC-SA 4.0</dc:rights><dc:description>Version {VER}</dc:description>
<meta property="dcterms:modified">{NOW}</meta><meta name="cover" content="{cov}"/>
</metadata>
<manifest>
{man}
</manifest>
<spine toc="{ncxid}">
""" + "\n".join(f'<itemref idref="{s}"/>' for s in spine) + "\n</spine>\n</package>\n"
container = ('<?xml version="1.0" encoding="utf-8"?>\n<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
             '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
with zipfile.ZipFile(OUT, "w") as z:
    z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
    z.writestr("META-INF/container.xml", container, compress_type=zipfile.ZIP_DEFLATED)
    z.writestr("OEBPS/content.opf", opf, compress_type=zipfile.ZIP_DEFLATED)
    for h, d in files.items():
        z.writestr("OEBPS/" + h, d, compress_type=zipfile.ZIP_STORED if h.endswith((".jpg", ".png")) else zipfile.ZIP_DEFLATED)
print("ok", OUT, len(sections), "sections,", len(_imgs), "images,", sum(len(d) for d in files.values()) // 1024, "KB; unknown flowables:", UNKNOWN)
