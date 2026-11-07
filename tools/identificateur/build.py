# -*- coding: utf-8 -*-
"""Construit l'identificateur de modes radio (page HTML autonome, hors ligne) à partir de la liste
des signaux de la fiche « Visualiser un signal » (guide/cmodul.py, MODES) et du modèle template.html.
Sortie : kit/programmes/Identificateur_modes_radio/identificateur-modes-radio.html (copiée dans Kit/Programmes du ZIP).
À relancer après toute modification des textes de guide/cmodul.py ou après la renumérotation V7.
Usage : python3 tools/identificateur/build.py"""
import ast, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
src = open(os.path.join(ROOT, "guide", "cmodul.py"), encoding="utf-8").read()
i = src.index("MODES = ["); j = src.index("\n]\n", i) + 2
book, g = {}, None
for m in ast.literal_eval(src[i + 8:j]):
    if m[1] is None: g = m[0]; continue
    book[m[1][4:-4]] = dict(g=g, t=m[0], how=m[2], look=m[3])
tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
assert "/*BOOK*/{}" in tpl
out = os.path.join(ROOT, "kit", "programmes", "Identificateur_modes_radio", "identificateur-modes-radio.html")
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w", encoding="utf-8").write(tpl.replace("/*BOOK*/{}", json.dumps(book, ensure_ascii=False)))
print("ok", len(book), "signaux du livre ->", out)
