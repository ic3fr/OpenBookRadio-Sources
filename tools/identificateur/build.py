# -*- coding: utf-8 -*-
"""Construit l'identificateur de modes radio VSISA (page HTML autonome, hors ligne, 20 langues).
- Textes français des 100 signaux du livre : repris de guide/cmodul.py (MODES), donc toujours à jour avec la fiche.
- Textes des autres langues et de l'interface : tools/identificateur/i18n/<langue>.json
  (fr, en, es, de, nl, cs, pt, it, pl, da, fi, hu, nb, ro, el, sv, ru, uk, zh, ja). Après une modification d'un texte français
  de cmodul.py, mettre à jour la même phrase dans les 19 autres fichiers.
Sortie : kit/VSISA/identificateur-modes-radio.html (dossier Kit/VSISA du ZIP).
La même page est publiée dans le dépôt public ic3fr/VSISA (index.html).
Usage : python3 tools/identificateur/build.py [SORTIE]"""
import ast, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
LANGS = ["fr", "en", "es", "de", "nl", "cs", "pt", "it", "pl", "da", "fi", "hu", "nb", "ro", "el", "sv", "ru", "uk", "zh", "ja"]
data = {l: json.load(open(os.path.join(HERE, "i18n", l + ".json"), encoding="utf-8")) for l in LANGS}
src = open(os.path.join(ROOT, "guide", "cmodul.py"), encoding="utf-8").read()
i = src.index("MODES = ["); j = src.index("\n]\n", i) + 2
n = 0
for m in ast.literal_eval(src[i + 8:j]):
    if m[1] is None: continue
    k = m[1][4:-4]; fr = data["fr"]["modes"].setdefault(k, {"nm": m[0], "sh": ""})
    fr.update(t=m[0], h=m[2], l=m[3]); n += 1
    for l in LANGS[1:]:
        if k not in data[l]["modes"]: print("à traduire :", l, k)
tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
assert "/*I18N*/{}" in tpl
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "kit", "VSISA", "identificateur-modes-radio.html")
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
open(out, "w", encoding="utf-8").write(tpl.replace("/*I18N*/{}", json.dumps(data, ensure_ascii=False, separators=(",", ":"))))
print("ok", n, "signaux du livre,", len(LANGS), "langues ->", out)
