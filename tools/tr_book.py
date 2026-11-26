# -*- coding: utf-8 -*-
"""Traduction du livre à partir des sources françaises (guide/), seule source du contenu (décision de l'auteur, 7/11/2026).

Principe : chaque texte passé à lib.fix() (paragraphes, titres, puces, cellules, légendes) et chaque titre de fiche
(Marker) reçoit une CLÉ = empreinte du texte français. Les traductions sont rangées par clé dans tr/book/<lg>.json :
    { "clé": ["texte français", "traduction"], ... }
Si une phrase française change, sa clé change : seule cette phrase redevient « à traduire » ; le reste est gardé.

Commandes (depuis la racine du dépôt) :
  python3 tools/tr_book.py collect                 → tr/book/fr.json (tous les textes français, avec la fiche)
  python3 tools/tr_book.py harvest-en              → reprend les traductions de l'ancienne copie guide_en/ dans tr/book/en.json
  python3 tools/tr_book.py status                  → avancement par langue et par fiche
  python3 tools/tr_book.py todo LG FICHIER.json    → textes à traduire pour une langue (lot à remplir)
  python3 tools/tr_book.py merge LG FICHIER.json   → ajoute un lot traduit dans tr/book/<lg>.json
  python3 tools/tr_book.py build LG SORTIE.pdf     → livre dans la langue LG (texte manquant = français, listé)
LG = code interne : en, es, de, nl, cs, pt, it, pl, ru, uk, zh, ja (voir tr/covers_i18n.py pour les codes de fichier)."""
import os, sys, json, hashlib, re, runpy, importlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRDIR = os.path.join(ROOT, "tr", "book")
MODS = "c1 c2 c3 c4 c5 c17 c19 c21 c6 c7 c8 cnum c9 celec c16 c20 c23 c26 cpaddle cpont ccable c22 @uvk c24 cspectre c14 c15 ck1view @man cman".split()
MODS_EN = "c1 c2 c3 c4 c5 c17 c19 c21 c6 c7 c8 cnum c9 celec c16 c20 c23 c26 cpaddle cpont ccable c22 @uvk c24 cspectre c14 c15 ck1view @man cman".split()


def key(t):
    t = re.sub(r"\s+", " ", t.strip())
    return hashlib.sha1(t.encode("utf-8")).hexdigest()[:12]


def load(lg):
    p = os.path.join(TRDIR, lg + ".json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def save(lg, d):
    os.makedirs(TRDIR, exist_ok=True)
    json.dump(dict(sorted(d.items())), open(os.path.join(TRDIR, lg + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)


def _run_build(src, out, mods, patch):
    """Lance guide/build.py (ou guide_en) avec lib patché ; patch(lib) installe les crochets."""
    os.environ["OBR_DOC"] = "all"
    sys.path.insert(0, os.path.join(ROOT, src)); sys.path.insert(1, ROOT)
    for m in list(sys.modules):
        if m in ("lib", "extras", "front", "covers_ov", "credits", "cfutur") or re.match(r"^c\w+$", m):
            del sys.modules[m]
    lib = importlib.import_module("lib")
    patch(lib)
    sys.argv = ["build.py", out] + mods
    runpy.run_path(os.path.join(ROOT, src, "build.py"), run_name="__main__")


def _recorder(lib, seq):
    """Crochets qui relèvent, dans l'ordre et pendant la 1re passe seulement, les textes et la fiche en cours."""
    st = {"sheet": "front", "pass": 0, "seen": set()}
    of = lib.fix
    def fix(t):
        if st["pass"] == 0 and isinstance(t, str) and t.strip():
            seq.append((st["sheet"], t))
        return of(t)
    lib.fix = fix
    oi = lib.Marker.__init__
    def mi(self, k, ch, num, title, sub, badge):
        if st["pass"] == 0:
            if k in st["seen"]: st["pass"] = 1
            else:
                st["seen"].add(k); st["sheet"] = k
                for x in (title, sub, badge):
                    if isinstance(x, str) and x.strip(): seq.append((k, x))
        oi(self, k, ch, num, title, sub, badge)
    lib.Marker.__init__ = mi


def collect():
    seq = []
    _run_build("guide", "/dev/null", MODS, lambda lib: _recorder(lib, seq))
    d = {}
    for sh, t in seq:
        d.setdefault(key(t), {"t": t, "s": sh})
    os.makedirs(TRDIR, exist_ok=True)
    json.dump(d, open(os.path.join(TRDIR, "fr.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    json.dump(seq, open(os.path.join(TRDIR, "_fr_seq.json"), "w", encoding="utf-8"), ensure_ascii=False)
    print(len(seq), "textes,", len(d), "différents, dans", len({s for s, _ in seq}), "fiches → tr/book/fr.json")


def harvest_en():
    """Aligne, fiche par fiche, la suite des textes français et celle de l'ancienne copie anglaise (guide_en).
    Une fiche n'est reprise que si les deux suites ont la même longueur (sinon la fiche a changé depuis la traduction)."""
    fr = json.load(open(os.path.join(TRDIR, "_fr_seq.json"), encoding="utf-8"))
    seq = []
    try:
        _run_build("guide_en", "/dev/null", MODS_EN, lambda lib: _recorder(lib, seq))
    except Exception as e:  # l'ancienne copie anglaise peut ne plus se construire : les textes sont déjà relevés
        print("(construction anglaise interrompue :", str(e)[:90], ")")
    by = lambda s: {k: [t for sh, t in s if sh == k] for k in dict.fromkeys(sh for sh, _ in s)}
    F, E = by(fr), by(seq)
    en = load("en"); ok, ko = [], []
    part = []
    for sh, ft in F.items():
        et = E.get(sh) or []
        f2 = [t for t in ft if "(simulation, fiche 5 bis)" not in t]   # vignettes waterfall ajoutées après la traduction
        if et and len(et) == len(ft):
            pairs = list(zip(ft, et))
        elif et and len(et) == len(f2):
            pairs = list(zip(f2, et))
        else:
            pairs = _align(f2, et)
        for a, b in pairs:
            en.setdefault(key(a), [a, b])
        (ok if len(pairs) == len(f2) else ko).append(sh if len(pairs) == len(f2) else f"{sh} ({len(pairs)}/{len(ft)})")
    save("en", en)
    print("fiches reprises :", len(ok), "· à retraduire :", len(ko)); print("  " + ", ".join(ko))


def _sig(t):
    """Signature qui survit à la traduction : nombres, balises, symboles."""
    return " ".join(re.findall(r"\d+(?:[.,]\d+)?|</?[a-z]+|[§•→±°%]", t))


def _align(fr, en):
    """Alignement prudent : ancres = textes dont la signature (nombres, balises) est identique et non vide ;
    entre deux ancres, les textes sont appariés seulement si les deux trous ont la même longueur."""
    import difflib
    a, b = [_sig(t) for t in fr], [_sig(t) for t in en]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    anchors = [(-1, -1)]
    for i, j, n in sm.get_matching_blocks():
        for k in range(n):
            if a[i + k]: anchors.append((i + k, j + k))
    anchors.append((len(fr), len(en)))
    out = []
    for (i0, j0), (i1, j1) in zip(anchors, anchors[1:]):
        if 0 <= i0 < len(fr): out.append((fr[i0], en[j0]))
        if i1 - i0 == j1 - j0:
            out += [(fr[i0 + k], en[j0 + k]) for k in range(1, i1 - i0)]
    return out


def status():
    fr = json.load(open(os.path.join(TRDIR, "fr.json"), encoding="utf-8"))
    for lg in ["en", "es", "de", "nl", "cs", "pt", "it", "pl", "ru", "uk", "zh", "ja"]:
        d = load(lg); n = sum(1 for k in fr if k in d)
        print(f"{lg} : {n}/{len(fr)} textes traduits ({100 * n // max(len(fr), 1)} %)")


def todo(lg, out):
    fr = json.load(open(os.path.join(TRDIR, "fr.json"), encoding="utf-8")); d = load(lg)
    lot = {k: {"fr": v["t"], "fiche": v["s"], "trad": ""} for k, v in fr.items() if k not in d}
    json.dump(lot, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(lot), "textes à traduire →", out)


def merge(lg, src):
    lot = json.load(open(src, encoding="utf-8")); d = load(lg); n = 0
    for k, v in lot.items():
        if v.get("trad"):
            d[k] = [v["fr"], v["trad"]]; n += 1
    save(lg, d); print(n, "traductions ajoutées à tr/book/%s.json" % lg)


REFWORDS = r"fiches?|sheets?|fichas?|hojas?|Blatt|Blätter|blad|bladen|listy?|listů|listu|listech|listem|karty?|kart|schede?|листы?|листов|аркуші?|аркушів|页|シート"


def _ui(lib, lg):
    """Habillage des pages (tr/book/ui.json) et images traduites (imgs_<lg>/, anglais imgs_en_all/)."""
    import inspect, tempfile
    U = json.load(open(os.path.join(TRDIR, "ui.json"), encoding="utf-8")).get(lg)
    if U:
        lib.CHAPS[:] = [(c[0],) + tuple(U["chaps"].get(c[0], c[1:3])) + tuple(c[3:]) for c in lib.CHAPS]
        ok = lib.chap_kind; lib.chap_kind = lambda i: U["kind"].get(ok(i), ok(i))
        lib.PART_NAME.update(U["part_name"])
        for k, v in U["part_ver"].items():
            lib.PART_VER[k] = re.sub(r"^.*?(V\d+\.\d+.*)$", v + r" \1", lib.PART_VER[k])
        import levels; levels.NAMES.update({int(k): v for k, v in U["levels"].items()})
        src = inspect.getsource(lib.draw_page)
        for a, b in U["page"]: src = src.replace(a, b)
        exec(src, lib.__dict__)
        lib.BANNER_CAP = U["banner"]
        d = lib.NotesBox.__defaults__; lib.NotesBox.__defaults__ = (d[0], U["notes"])
        fsrc = inspect.getsource(lib.FillNotes).replace('"Notes personnelles"', '"%s"' % U["notes"])
        exec(fsrc, lib.__dict__)
        msrc = inspect.getsource(lib.Marker).replace('f"Fiche {self.num}', 'f"%s {self.num}' % U["outline_sheet"]).replace('("Annexe", "Livret")', '("%s", "%s")' % (U["kind"]["Annexe"], U["kind"]["Livret"]))
        exec(msrc, lib.__dict__)
    tdir = os.path.join(ROOT, "imgs_" + lg)
    if lg == "en" or not os.path.isdir(tdir): tdir = os.path.join(ROOT, "imgs_en_all")   # pas d'images traduites : images anglaises
    if os.path.isdir(tdir):   # dossier d'images mêlé : traduites d'abord, sinon françaises
        mix = tempfile.mkdtemp(prefix="imgs_" + lg + "_")
        for base in (lib.IMG, tdir + "/"):
            for r, ds, fs in os.walk(base):
                rel = os.path.relpath(r, base); os.makedirs(os.path.join(mix, rel), exist_ok=True)
                for f in fs:
                    dst = os.path.join(mix, rel, f)
                    if os.path.lexists(dst): os.remove(dst)
                    os.symlink(os.path.join(r, f), dst)
        lib.IMG = mix + "/"


LGCODE = {"en": "En", "es": "Es", "de": "De", "nl": "Nl", "cs": "Cz", "pt": "Pt", "it": "It", "pl": "Pl", "ru": "Ru", "uk": "Ua", "zh": "Cn", "ja": "Jp"}


USED = set()   # clés trouvées pendant une construction (OBR_TR_USED=fichier : liste écrite à la fin)


def install(lib, lg, miss):
    """Crochets de traduction (livre PDF et EPUB) : habillage, textes, titres de fiches, renvois, noms des fichiers."""
    d = load(lg)
    _ui(lib, lg)          # d'abord : il redéfinit Marker, que la suite patche
    of = lib.fix
    code = LGCODE.get(lg, lg.capitalize())
    DIRECT = []
    def tr(t):
        if not isinstance(t, str) or not t.strip(): return t
        v = d.get(key(t))
        if v: USED.add(key(t))
        if v: return re.sub(r"\bFr(OpenBookRadio|BookUVK)", code + r"\1", v[1])
        if lg in SHEETW and not re.search(r"[A-Za-zÀ-ÿ]{2,}", re.sub(r"<[^>]+>|\b(?:à|et|K\d\d|M\d\d|DIY\d\d|R\d\d)\b", "", t)):
            # renvois et plages calculés (« 1 à 222 », « K01 à K24 ») : seuls « à » et « et » changent
            W = SHEETW[lg]
            return re.sub(r"(?<=[\s>\d]) à (?=[\s<\w])", f" {W[4]} ", re.sub(r"(?<=[\s>\d]) et (?=[\s<\w])", f" {W[3]} ", t))
        return DIRECT[0](t) if DIRECT else (miss.append(t) or t)
    lib.fix = lambda t: of(tr(t))
    oi = lib.Marker.__init__
    lib.Marker.__init__ = lambda self, k, ch, num, title, sub, badge: oi(self, k, ch, num, tr(title), tr(sub), tr(badge))
    if lg == "de":   # « bis » veut dire « à » en allemand (et il n'y a plus de numéros bis) : « Blätter 52 bis 64 » est une plage
        lib._NUM = r"(?:DIY\d{2}|[KkMmRrPp]\d{2}b?|\d+)"
    lib._REF = re.compile(r"(?i)\b(" + REFWORDS + r")(\s+)(" + lib._NUM + r")((?:\s*(?:,|et|à|and|to|y|a|und|bis|en|tot|a|až|e|i|и|до|та|і)\s*" + lib._NUM + r")*)")
    lib.TOME_FILES = {k: (v[0], re.sub(r"^Fr", code, v[1])) for k, v in getattr(lib, "TOME_FILES", {}).items()}
    lib.LG = lg
    if lg == "en":   # page de titre de la rubrique M (covers_ov.draw_man)
        lib.MAN_T = {"ANNEX": "ANNEX", "T1": "MANUALS", "T2": "FIRMWARES", "SUB": "SONIC · GOGUFW · BRASS · FALCON · KARINA",
                     "SUB2": "TUTORIALS: TARSAT ANTENNA · IOTCU SI4732 BOARD", "TAG": "The original manuals and tutorials, in English",
                     "LIC2": "use with the book Radio Listening Guide · Free, not for sale · CC BY-NC-SA 4.0"}
    if lg == "pt":
        lib.MAN_T = {"ANNEX": "ANEXO", "T1": "MANUAIS", "T2": "FIRMWARES", "SUB": "SONIC · GOGUFW · BRASS · FALCON · KARINA",
                     "SUB2": "TUTORIAIS: ANTENA TARSAT · PLACA IOTCU SI4732", "TAG": "Os manuais e tutoriais originais, em português",
                     "LIC2": "a usar com o livro Guia de escuta de rádio · Gratuito, proibida a venda · CC BY-NC-SA 4.0"}
    if lg == "de":
        lib.MAN_T = {"ANNEX": "ANHANG", "T1": "HANDBÜCHER", "T2": "FIRMWARES", "SUB": "SONIC · GOGUFW · BRASS · FALCON · KARINA",
                     "SUB2": "ANLEITUNGEN: TARSAT-ANTENNE · IOTCU-PLATINE SI4732", "TAG": "Die Originalhandbücher und -anleitungen, auf Deutsch",
                     "LIC2": "zur Nutzung mit dem Buch Hörfunk-Leitfaden · Kostenlos, nicht verkaufen · CC BY-NC-SA 4.0"}
    if lg == "nl":
        lib.MAN_T = {"ANNEX": "BIJLAGE", "T1": "HANDLEIDINGEN", "T2": "FIRMWARES", "SUB": "SONIC · GOGUFW · BRASS · FALCON · KARINA",
                     "SUB2": "TUTORIALS: TARSAT-ANTENNE · IOTCU-PRINT SI4732", "TAG": "De originele handleidingen en tutorials, in het Nederlands",
                     "LIC2": "te gebruiken met het boek Radioluistergids · Gratis, niet verkopen · CC BY-NC-SA 4.0"}
    if lg == "cs":
        lib.MAN_T = {"ANNEX": "PŘÍLOHA", "T1": "MANUÁLY", "T2": "FIRMWARY", "SUB": "SONIC · GOGUFW · BRASS · FALCON · KARINA",
                     "SUB2": "NÁVODY: ANTÉNA TARSAT · DESKA IOTCU SI4732", "TAG": "Původní manuály a návody, v češtině",
                     "LIC2": "používá se s knihou Průvodce poslechem rádia · Zdarma, neprodávat · CC BY-NC-SA 4.0"}
    if lg == "es":
        lib.MAN_T = {"ANNEX": "ANEXO", "T1": "MANUALES", "T2": "FIRMWARES", "SUB": "SONIC · GOGUFW · BRASS · FALCON · KARINA",
                     "SUB2": "TUTORIALES: ANTENA TARSAT · PLACA IOTCU SI4732", "TAG": "Los manuales y tutoriales originales, en español",
                     "LIC2": "para usar con el libro Guía de escucha de radio · Gratuito, no comercial, no vender · CC BY-NC-SA 4.0"}
    if lg == "uk":
        lib.MAN_T = {"ANNEX": "ДОДАТОК", "T1": "ПОСІБНИКИ", "T2": "ПРОШИВКИ", "SUB": "SONIC · GOGUFW · BRASS · FALCON · KARINA",
                     "SUB2": "ІНСТРУКЦІЇ: АНТЕНА TARSAT · ПЛАТА IOTCU SI4732", "TAG": "Оригінальні посібники та інструкції, українською",
                     "LIC2": "для використання з книгою Посібник із прослуховування радіо · Безкоштовно, некомерційно, не продавати · CC BY-NC-SA 4.0"}
    if lg == "ru":
        lib.MAN_T = {"ANNEX": "ПРИЛОЖЕНИЕ", "T1": "РУКОВОДСТВА", "T2": "ПРОШИВКИ", "SUB": "SONIC · GOGUFW · BRASS · FALCON · KARINA",
                     "SUB2": "ИНСТРУКЦИИ: АНТЕННА TARSAT · ПЛАТА IOTCU SI4732", "TAG": "Оригинальные руководства и инструкции, на русском",
                     "LIC2": "для использования с книгой Руководство по прослушиванию радио · Бесплатно, некоммерчески, не продавать · CC BY-NC-SA 4.0"}
    DIRECT.append(_hook_direct(d, lg, code, miss))
    return tr


FRW = re.compile(r"[éèàùçêâôîœ]|\b(le|la|les|des|du|et|ou|pour|avec|fiches?|une?|est|sont|dans|sur|tu|ton|ta|tes|pas)\b", re.I)
FRW_DE = re.compile(r"[éèàùçêâôîœ]|\b(le|la|les|et|ou|pour|avec|fiches?|une?|est|sont|dans|sur|tes|pas)\b", re.I)   # « des », « du », « ton » sont aussi allemands
FRW_CS = re.compile(r"[èàùçêâôîœ]|\b(le|la|les|des|du|et|ou|pour|avec|fiches?|une?|est|sont|dans|sur|ton|tes)\b", re.I)   # « tu », « ta », « pas » et « é » sont aussi tchèques
FRW_ES = re.compile(r"[èàùçêâôîœ]|\b(des|du|et|ou|pour|avec|fiches?|une|est|sont|dans|ton|ta|tes|pas)\b", re.I)   # « la », « le », « les », « un », « sur », « tu » et « é » sont aussi espagnols
FRW_NL = re.compile(r"[àùçâôîœ]|\b(le|la|du|et|ou|pour|avec|fiches?|une?|est|sont|dans|sur|tu|ta|tes)\b", re.I)   # « pas », « des », « les », « ton », « één », « privé » sont aussi néerlandais
IDXAPP = {"en": {"application overlay": "overlay app", "application des utilisateurs": "user app", "application": "app"},
          "pt": {"application overlay": "aplicação overlay", "application des utilisateurs": "aplicação dos utilizadores", "application": "aplicação"},
          "de": {"application overlay": "Overlay-App", "application des utilisateurs": "Nutzer-App", "application": "App"},
          "nl": {"application overlay": "overlay-app", "application des utilisateurs": "gebruikersapp", "application": "app"},
          "cs": {"application overlay": "aplikace overlay", "application des utilisateurs": "uživatelská aplikace", "application": "aplikace"},
          "es": {"application overlay": "aplicación overlay", "application des utilisateurs": "aplicación de usuarios", "application": "aplicación"},
          "uk": {"application overlay": "застосунок overlay", "application des utilisateurs": "застосунок користувачів", "application": "застосунок"},
          "ru": {"application overlay": "приложение overlay", "application des utilisateurs": "пользовательское приложение", "application": "приложение"}}
SHEETW = {"en": ("Sheet", "sheet", "sheets", "and", "to"), "pt": ("Ficha", "ficha", "fichas", "e", "a"),
          "de": ("Blatt", "Blatt", "Blätter", "und", "bis"),
          "nl": ("Blad", "blad", "bladen", "en", "tot"),
          "cs": ("List", "list", "listy", "a", "až"),
          "es": ("Ficha", "ficha", "fichas", "y", "a"),
          "uk": ("Аркуш", "аркуш", "аркуші", "і", "-"),
          "ru": ("Лист", "лист", "листы", "и", "-")}


def _hook_direct(d, lg, code, miss):
    """Textes posés directement (Paragraph, canvas) sans passer par fix() : page d'information, sommaire, index,
    pavés overlay, couvertures. Recherche dans le même dictionnaire, plus quelques formes calculées."""
    from reportlab.platypus import paragraph as _pp
    from reportlab.pdfgen import canvas as _cv
    W = SHEETW.get(lg)
    FRW = FRW_DE if lg == "de" else FRW_NL if lg == "nl" else FRW_CS if lg == "cs" else FRW_ES if lg == "es" else globals()["FRW"]
    _nl = lambda t: re.sub(r"</?(?:a|u)\b[^>]*>", "", t)
    VALS = {_nl(v[1]) for v in d.values()}   # textes déjà traduits (repassés par Paragraph, liens ajoutés) : rien à chercher
    def look(t):
        v = d.get(key(t))
        if v: USED.add(key(t))
        return re.sub(r"\bFr(OpenBookRadio|BookUVK)", code + r"\1", v[1]) if v else None
    def trp(t):
        if not isinstance(t, str) or not t.strip():
            return t
        v = look(t)
        if v: return v
        m = re.match(r"^(.+) \((application overlay|application des utilisateurs|application)\)$", t, re.S)   # entrées de l'index (front.py)
        if m and lg in IDXAPP:
            return f"{m.group(1)} ({IDXAPP[lg][m.group(2)]})"
        if _nl(re.sub(r"\b%s(OpenBookRadio|BookUVK)" % code, r"Fr\1", t)) in VALS: return t
        if SUBS and lg != "en":   # formes composées (« <b>Auteur</b>, version 1.3. ») : remplacements d'abord
            u = t
            for a, b in SUBS: u = u.replace(a, b)
            if u != t and not FRW.search(re.sub(r"<[^>]+>", " ", u)): return u
        if not FRW.search(re.sub(r"<[^>]+>", " ", t)):
            if os.environ.get("OBR_DUMP"): open(os.environ["OBR_DUMP"], "a", encoding="utf-8").write(json.dumps(t, ensure_ascii=False) + "\n")   # contrôle : textes laissés tels quels
            return t
        if W:
            m = re.match(r'^(<a [^>]*>)<b>Fiche ([^<]+)</b> · (.*)</a>$', t, re.S)   # ligne du sommaire
            if m:
                ti = look(m.group(3)) or m.group(3)
                if ti == m.group(3) and FRW.search(ti): miss.append(ti)
                return f"{m.group(1)}<b>{W[0]} {m.group(2)}</b> · {ti}</a>"
            m = re.match(r'^(fiches?) (.*)$', t, re.S)   # renvois de l'index
            if m and not re.search(r"[A-Za-zÀ-ÿ]{3,}", re.sub(r"<[^>]+>|\b(?:et|à|K\d\d\w?|M\d\d|DIY\d\d|R\d\d|P\d\d)\b", "", m.group(2))):
                rest = re.sub(r"(?<=[\s>\d]) et (?=[\s<\w])", f" {W[3]} ", re.sub(r"(?<=[\s>\d]) à (?=[\s<\w])", f" {W[4]} ", m.group(2)))
                return (W[2] if m.group(1) == "fiches" else W[1]) + " " + rest
        if SUBS:
            u = t
            for a, b in SUBS: u = u.replace(a, b)
            if u != t:
                u = re.sub(r"(?<=[\s>\d\w]) à (?=[\s<\w])", f" {W[4]} " if W else " à ", u)
                if not FRW.search(re.sub(r"<[^>]+>", " ", u)): return u
                miss.append(t); return u
        miss.append(t)
        return t
    sp = os.path.join(TRDIR, "subs_%s.json" % lg)
    SUBS = json.load(open(sp, encoding="utf-8")) if os.path.exists(sp) else []
    oi = _pp.Paragraph.__init__
    def pinit(self, text, *a, **k):
        oi(self, trp(text), *a, **k)
    _pp.Paragraph.__init__ = pinit
    for name in ("drawString", "drawCentredString", "drawRightString"):
        f0 = getattr(_cv.Canvas, name)
        def mk(f0):
            def g(self, x, y, text, *a, **k):
                return f0(self, x, y, trp(text), *a, **k)
            return g
        setattr(_cv.Canvas, name, mk(f0))
    _oe = _cv.Canvas.addOutlineEntry   # signets du PDF (« Crédits », « Notes à la future IA »…)
    def oe(self, title, *a, **k):
        v = look(title) if isinstance(title, str) else None
        return _oe(self, v or title, *a, **k)
    _cv.Canvas.addOutlineEntry = oe
    if lg == "de":   # numéros de page du sommaire : « p. 12 » devient « S. 12 »
        _trp0 = trp
        def trp(t):
            u = _trp0(t)
            return re.sub(r"(>)p\. (\d)", r"\1S. \2", u) if isinstance(u, str) else u
    return trp


def build(lg, out):
    """Livre traduit. OBR_TR_MODS (variable d'environnement) remplace la liste des modules (tomes : sans c15)."""
    miss = []
    mods = os.environ.get("OBR_TR_MODS", "").split() or MODS
    _run_build("guide", out, mods, lambda lib: install(lib, lg, miss))
    m = sorted(set(miss))
    json.dump(m, open(out + ".manquants.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    if os.environ.get("OBR_TR_USED"):
        json.dump(sorted(USED), open(os.environ["OBR_TR_USED"], "w"), indent=0)
    print(len(m), "textes encore en français (liste :", out + ".manquants.json)")


if __name__ == "__main__":
    cmd = sys.argv[1]
    {"collect": collect, "harvest-en": harvest_en, "status": status}.get(cmd, lambda: None)()
    if cmd == "todo": todo(sys.argv[2], sys.argv[3])
    if cmd == "merge": merge(sys.argv[2], sys.argv[3])
    if cmd == "build": build(sys.argv[2], sys.argv[3])
