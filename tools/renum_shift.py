# -*- coding: utf-8 -*-
"""Décalage des numéros de fiche après l'insertion d'une fiche (13/11/2026 : fiche 47 « Radioastronomie et radio naturelle VLF »).
Même moteur que renum_v7.py, avec une autre table : les fiches DEPUIS (47) à 60 prennent un numéro de plus.
Usage : python3 tools/renum_shift.py [--dry] FICHIER [...]
À ne lancer QU'UNE FOIS par fichier : un second passage décalerait encore (voir notes.md, 13/11)."""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import renum_v7 as R

DEPUIS, DERNIER = 47, 60
R.NEW.clear(); R.NEW.update({str(i): str(i + 1 if i >= DEPUIS else i) for i in range(1, DERNIER + 1)})
R.KMAP.clear(); R.KRE = re.compile(r"(?!x)x")  # pas de changement de fiche K

if __name__ == "__main__":
    dry = "--dry" in sys.argv
    for f in [a for a in sys.argv[1:] if not a.startswith("--")]:
        src = open(f, encoding="utf-8").read()
        new, n = R.transform(src, f)
        if f.endswith("lib.py") and "BANNERS = {" in new:
            new = R.banners(new)
        if new != src:
            if dry:
                import difflib
                for l in difflib.unified_diff(src.splitlines(), new.splitlines(), lineterm="", n=0):
                    if l.startswith(("+", "-")) and not l.startswith(("+++", "---")):
                        print(f, l[:220])
            else:
                open(f, "w", encoding="utf-8").write(new)
                print(f, n, "chaînes changées")
