# -*- coding: utf-8 -*-
"""Décalage des numéros de fiche après l'insertion de fiches. Même moteur que renum_v7.py, autre table.
Usage : python3 tools/renum_shift.py --map 21:1,47:2 [--last 61] [--dry] FICHIER [...]
  --map DEPUIS:DECALAGE,... : à partir de la fiche DEPUIS, ajouter DECALAGE (le dernier seuil atteint s'applique).
  Exemples : 13/11/2026 matin, fiche 47 insérée : --map 47:1 --last 60
             13/11/2026 après-midi, fiches 21 (Sous l'océan) et 48 (Communiquer sous l'eau) : --map 21:1,47:2 --last 61
À ne lancer QU'UNE FOIS par fichier : un second passage décalerait encore (voir notes.md, 13/11)."""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import renum_v7 as R


def table(spec, last):
    steps = sorted((int(a), int(b)) for a, b in (x.split(":") for x in spec.split(",")))
    out = {}
    for i in range(1, last + 1):
        d = 0
        for a, b in steps:
            if i >= a:
                d = b
        out[str(i)] = str(i + d)
    return out


def setup(spec, last):
    R.NEW.clear(); R.NEW.update(table(spec, last))
    R.KMAP.clear(); R.KRE = re.compile(r"(?!x)x")  # pas de changement de fiche K


if __name__ == "__main__":
    a = sys.argv[1:]
    spec = a[a.index("--map") + 1] if "--map" in a else "47:1"
    last = int(a[a.index("--last") + 1]) if "--last" in a else 60
    setup(spec, last)
    dry = "--dry" in a
    skip = {x for i, x in enumerate(a) if i and a[i - 1] in ("--map", "--last")}
    for f in [x for x in a if not x.startswith("--") and x not in skip]:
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
