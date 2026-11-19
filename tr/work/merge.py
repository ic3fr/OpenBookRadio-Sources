"""Fusionne les lots traduits (trpt/<lg>/lNNN.json) et les textes identiques dans tr/book/<lg>.json."""
import json, sys, glob, os
lg = sys.argv[1]; S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/openbookradio-sources/tools"); os.chdir("/home/claude/openbookradio-sources")
from tr_book import load, save
d = load(lg); idn = json.load(open(S + "/ident.json")); n = 0
for k, t in idn.items(): d.setdefault(k, [t, t])
for f in sorted(glob.glob(f"{S}/{lg}/l*.json")):
    lot = json.load(open(S + "/lots/" + os.path.basename(f))); tr = json.load(open(f))
    for i, (k, fr) in enumerate(lot):
        if str(i) in tr: d[k] = [fr, tr[str(i)]]; n += 1
save(lg, d); print(lg, n, "traduits +", len(idn), "identiques ;", len(d), "entrées")
