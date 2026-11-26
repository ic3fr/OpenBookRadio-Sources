# -*- coding: utf-8 -*-
"""Vérifie les liens d'un PDF OpenBookRadio : chaque lien interne pointe vers une page existante, et quand le texte du lien
cite une fiche (« fiche 24 », « K03 », « DIY20 »…), la page visée est bien cette fiche (en-tête « Fiche X »). Usage : check_links.py PDF"""
import sys, re, pdfplumber, pikepdf, collections
PDF = sys.argv[1]
pk = pikepdf.open(PDF); idx = {pg.objgen: i for i, pg in enumerate(pk.pages)}
pl = pdfplumber.open(PDF)
head, foot = {}, {}
for i, pg in enumerate(pl.pages):
    top = pg.crop((0, 0, pg.width, 60)).extract_text() or ""
    m = re.search(r"(?:Fiche|Sheet|Ficha|Blatt|Blad|List|Аркуш|Лист) ([0-9A-Za-z]+(?: bis| ter)?) ·", top)
    head[i] = m.group(1) if m else None
    bot = pg.crop((0, pg.height - 45, pg.width, pg.height)).extract_text() or ""
    mm_ = re.search(r"(?:Page|Página|Seite|Pagina|Strana|Сторінка|Страница) (\d+)", bot); foot[i] = int(mm_.group(1)) if mm_ else None
NUM = re.compile(r"\b(DIY\d{2}|[KMRP]\d{2}b?|\d{1,2}(?: bis| ter)?)\b")
bad, ok, broken, other = [], 0, [], collections.Counter()
for i, pg in enumerate(pk.pages):
    H = float(pg.mediabox[3])
    for a in pg.obj.get("/Annots", []):
        if a.get("/Subtype") != "/Link": continue
        A = a.get("/A")
        if A is not None and A.get("/S") == "/URI":
            other["URI"] += 1; continue
        D = a.get("/Dest") if A is None else A.get("/D")
        if D is None or not isinstance(D, pikepdf.Array):
            broken.append((i + 1, "dest absente")); continue
        t = idx.get(D[0].objgen)
        if t is None:
            broken.append((i + 1, "page inexistante")); continue
        x0, y0, x1, y1 = [float(v) for v in a.Rect]
        try:
            ch = [c for c in pl.pages[i].chars if x0 - 0.5 <= (c["x0"] + c["x1"]) / 2 <= x1 + 0.5 and H - y1 - 0.5 <= (c["top"] + c["bottom"]) / 2 <= H - y0 + 0.5]
            ch.sort(key=lambda c: (round(c["top"]), c["x0"])); txt = ""; last = None
            for c in ch:
                if last is not None and (round(c["top"]) != round(last["top"]) or c["x0"] - last["x1"] > 1.2): txt += " "
                txt += c["text"]; last = c
        except Exception:
            txt = ""
        mp = re.fullmatch(r"\s*[pS]\.\s*(\d+)\s*", txt)
        if mp:  # numéro de page du sommaire ou de l'index : doit être le numéro imprimé en bas de la page visée
            if foot.get(t) == int(mp.group(1)): ok += 1
            else: bad.append((i + 1, txt.strip(), t + 1, "pied de page %s" % foot.get(t)))
            continue
        m = NUM.findall(txt.replace("\n", " "))
        if not m or head.get(t) is None:
            other["sans numéro vérifiable"] += 1; continue
        want = head[t]
        if want in m or any(x.replace(" ", "") == want.replace(" ", "") for x in m):
            ok += 1
        else:
            bad.append((i + 1, txt.strip()[:40], t + 1, want))
print(f"{PDF}: {ok} renvois vérifiés, {len(bad)} faux, {len(broken)} cassés, autres : {dict(other)}")
for b in bad[:40]: print("  FAUX page", b[0], repr(b[1]), "-> page", b[2], "fiche", b[3])
for b in broken[:20]: print("  CASSÉ page", b[0], b[1])
