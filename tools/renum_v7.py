# -*- coding: utf-8 -*-
"""Renumérotation V7 (12/11/2026) : plus de bis, ter ni b.
Fiches 1 à 49 (avec 5 bis, 7 bis, 14 bis, 26 bis, 26 ter, 28 bis, 32 bis, 35 bis, 38 bis, 41 bis, 41 ter) -> 1 à 60, à la suite ;
K21b -> K22, K22 -> K23, K23 -> K24. Les fiches R, DIY, M, P et L ne changent pas.
Usage : python3 tools/renum_v7.py FICHIER.py [...]   (réécrit les fichiers ; --dry pour voir les changements)
Le texte des chaînes Python est transformé :
  - après « fiche(s) / sheet(s) » : chaque numéro de la liste (« fiches 9, 26 et 26 bis ») ;
  - partout : K21b, K22, K23 ;
  - en contexte (repérés par l'arbre du code) : clés et numéros de Fiche(), sommaire et index de front.py, colonne « Fiche(s) » des Tab(),
    listes de levels.py, clés de BANNERS."""
import ast, io, re, sys, tokenize

OLD = (["1", "2", "3", "4", "5", "5 bis", "6", "7", "7 bis", "8", "9", "10", "11", "12", "13", "14", "14 bis", "15", "16", "17", "18", "19", "20",
        "21", "22", "23", "24", "25", "26", "26 bis", "26 ter", "27", "28", "28 bis", "29", "30", "31", "32", "32 bis", "33", "34", "35", "35 bis",
        "36", "37", "38", "38 bis", "39", "40", "41", "41 bis", "41 ter"] + [str(i) for i in range(42, 50)])
NEW = {o: str(i + 1) for i, o in enumerate(OLD)}
assert len(OLD) == 60
KMAP = {"K21b": "K22", "K22": "K23", "K23": "K24"}

SP = r"(?:\s|&nbsp;| )"
UNIT = r"(?!" + SP + r"?(?:[kMG]?Hz|dB|W\b|V\b|m\b|cm|mm|km|%|s(?![\w'’])|ms|h(?![\w'’])|min\b|°|×|x\b|Ω|bits?|bauds?|Bd|ko|Ko|Mo|caract|canaux|pages?|ans?\b|jours?))"
NUMRE = r"(?<![\w.,])(\d{1,2})(?:(" + SP + r"?)(bis|ter))?(?![\w]|[.,]\d)" + UNIT
OTHER = r"(?:[Kk]\d{2}b?|[RMPLrmpl]\d{2}|DIY\d{2}|diy\d{2})"
ITEM = r"(?:" + OTHER + r"|\d{1,2}(?:" + SP + r"?(?:bis|ter))?(?![\w]|[.,]\d)" + UNIT + r")"
SEP = r"(?:" + SP + r"*(?:,|;|et|ET|à|À|ou|and|to|or|/|–)" + SP + r"*)"
WORD = r"(?:[Ff]iches?|FICHES?|[Ss]heets?|SHEETS?)"
REF = re.compile(r"\b(" + WORD + r")(" + SP + r"+)(" + ITEM + r"(?:" + SEP + ITEM + r")*)")
KRE = re.compile(r"\b([Kk])(21b|22|23)\b")


def mapnum(n, sp, suf):
    """« 26 », « 26 bis », « 26bis » -> nouveau numéro (garde la forme sans espace pour les clés)."""
    old = n + (" " + suf if suf else "")
    new = NEW.get(old)
    if new is None:
        return n + (sp or "") + (suf or "")
    return new


def kmap(m):
    k = m.group(1) + m.group(2)
    new = KMAP.get(k.upper().replace("21B", "21b"))
    if not new:
        return k
    return new if m.group(1) == "K" else new.lower()


def nums_in(t):
    return re.sub(NUMRE, lambda m: mapnum(m.group(1), m.group(2), m.group(3)), t)


def refs(t):
    def rep(m):
        return m.group(1) + m.group(2) + nums_in(m.group(3))
    t = REF.sub(rep, t)
    return KRE.sub(kmap, t)


def cell(t):
    """Cellule d'une colonne « Fiche(s) », entrée d'index, numéro de Fiche() : tous les numéros."""
    return KRE.sub(kmap, nums_in(t))


def key(t):
    """Clé d'ancre : « 26bis » -> « 30 », « 10b » -> « 12b », « k21b » -> « k22 »."""
    m = re.fullmatch(r"(\d{1,2})(bis|ter|b)?", t)
    if m:
        if m.group(2) == "b":
            return NEW[m.group(1)] + "b"
        return NEW.get(m.group(1) + (" " + m.group(2) if m.group(2) else ""), t)
    return KRE.sub(kmap, t) if re.fullmatch(r"[Kk](21b|22|23)", t) else t


def _strnodes(n):
    return [x for x in ast.walk(n) if isinstance(x, ast.Constant) and isinstance(x.value, str)]


def contexts(tree):
    """Positions (ligne, colonne en caractères à calculer) des chaînes à traiter en mode clé ou cellule."""
    keyn, celln = set(), set()

    def add(s, n):
        for x in _strnodes(n):
            s.add(id(x))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and getattr(node.func, "id", getattr(node.func, "attr", None)) in ("Fiche", "Marker"):
            if len(node.args) >= 3:
                if isinstance(node.args[0], ast.Constant):
                    keyn.add(id(node.args[0]))
                add(celln, node.args[2])
        if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "Tab" and node.args:
            rows = node.args[0]
            while isinstance(rows, ast.BinOp):
                rows = rows.left
            if isinstance(rows, ast.List) and rows.elts and isinstance(rows.elts[0], ast.List):
                hdr = [e.value.strip().lower() if isinstance(e, ast.Constant) and isinstance(e.value, str) else "" for e in rows.elts[0].elts]
                cols = [i for i, h in enumerate(hdr) if h in ("fiche", "fiches", "sheet", "sheets")]
                for r in rows.elts[1:]:
                    if isinstance(r, ast.List):
                        for ci in cols:
                            if ci < len(r.elts):
                                add(celln, r.elts[ci])
        if isinstance(node, ast.Call) and node.args and isinstance(node.args[-1], ast.Constant) and isinstance(node.args[-1].value, str) \
                and re.fullmatch(r"\d{1,2}( bis| ter)?((, | et )(\d{1,2}( bis| ter)?|K\d\db?|R0\d|DIY\d\d))*", node.args[-1].value):
            celln.add(id(node.args[-1]))
    return keyn, celln


def transform(src, fname, comments_only=False):
    tree = ast.parse(src)
    keyn, celln = contexts(tree)
    special = {}
    lines = src.splitlines(keepends=True)

    def charcol(ln, bcol):
        return len(lines[ln - 1].encode("utf-8")[:bcol].decode("utf-8"))
    for x in ast.walk(tree):
        if isinstance(x, ast.Constant) and isinstance(x.value, str) and (id(x) in keyn or id(x) in celln):
            special[(x.lineno, charcol(x.lineno, x.col_offset))] = "key" if id(x) in keyn else "cell"
    # cas propres à certains fichiers
    if fname.endswith("front.py") or fname.endswith("levels.py"):
        default = "cell_if_short"
    else:
        default = None
    out = []
    toks = list(tokenize.generate_tokens(io.StringIO(src).readline))
    for tk in toks:
        if tk.type == tokenize.COMMENT:
            n2 = refs(tk.string)
            if n2 != tk.string:
                out.append((tk.start, tk.end, n2))
            continue
        if comments_only:
            continue
        if tk.type == getattr(tokenize, "FSTRING_MIDDLE", -1):
            n2 = refs(tk.string)
            if n2 != tk.string:
                out.append((tk.start, tk.end, n2))
            continue
        if tk.type != tokenize.STRING:
            continue
        mode = special.get(tk.start)
        s = tk.string
        if mode == "key":
            m = re.match(r"([rbuRBUfF]*)(['\"])(.*)\2$", s, re.S)
            new = m.group(1) + m.group(2) + key(m.group(3)) + m.group(2) if m else s
        elif mode == "cell":
            new = cell(s)
        elif default == "cell_if_short" and re.fullmatch(r"([rbuRBUfF]*)(['\"])([0-9A-Za-z ]{1,9})\2", s):
            m = re.fullmatch(r"([rbuRBUfF]*)(['\"])([0-9A-Za-z ]{1,9})\2", s)
            body = m.group(3)
            nb = key(body) if " " not in body and re.fullmatch(r"\d{1,2}(bis|ter|b)?|[Kk](21b|22|23)", body) else cell(body) if re.fullmatch(r"\d{1,2}( bis| ter)?|K(21b|22|23)", body) else body
            new = m.group(1) + m.group(2) + nb + m.group(2)
        else:
            new = refs(s)
        if new != s:
            out.append((tk.start, tk.end, new))
    # application des changements, de la fin vers le début
    res = lines[:]
    for (sl, sc), (el, ec), new in sorted(out, reverse=True):
        if sl == el:
            L = res[sl - 1]
            res[sl - 1] = L[:sc] + new + L[ec:]
        else:
            first = res[sl - 1][:sc]
            last = res[el - 1][ec:]
            res[sl - 1:el] = [first + new + last]
    return "".join(res), len(out)


def banners(src):
    """Clés du dictionnaire BANNERS de lib.py."""
    def rep(m):
        return m.group(1) + key(m.group(2)) + m.group(3)
    for name in ("BANNERS = {", "WFIMG = {"):
        if name not in src:
            continue
        a = src.index(name); b = src.index("\n}", a) if name == "WFIMG = {" else src.index("}", a)
        seg = re.sub(r'(")([0-9]{1,2}(?:bis|ter)?|diy\d\d|r\d\d)(":)', rep, src[a:b])
        src = src[:a] + seg + src[b:]
    return src


if __name__ == "__main__":
    dry = "--dry" in sys.argv; co = "--comments" in sys.argv
    for f in [a for a in sys.argv[1:] if not a.startswith("--")]:
        src = open(f, encoding="utf-8").read()
        new, n = transform(src, f, comments_only=co)
        if f.endswith("lib.py") and "BANNERS = {" in new:
            new = banners(new)
        if new != src:
            if dry:
                import difflib
                for l in difflib.unified_diff(src.splitlines(), new.splitlines(), lineterm="", n=0):
                    if l.startswith(("+", "-")) and not l.startswith(("+++", "---")):
                        print(f, l[:220])
            else:
                open(f, "w", encoding="utf-8").write(new)
                print(f, n, "chaînes changées")
