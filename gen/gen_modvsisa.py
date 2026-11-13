# -*- coding: utf-8 -*-
"""Fiche 6, signaux ajoutés le 13/11/2026 : les signaux de radio de VSISA (identificateur de modes radio, tools/identificateur)
qui n'avaient pas encore de vignette. Les signaux sont calculés par les générateurs JavaScript de VSISA eux-mêmes (exécutés
dans node), puis dessinés comme ceux de gen_modulations.py : à gauche le spectre moyen, à droite le waterfall.
Usage : python3 gen/gen_modvsisa.py DOSSIER_IMAGES [fr|en]   (node doit être installé)"""
import sys, os, re, json, subprocess, tempfile
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else "imgs"; LANG = sys.argv[2] if len(sys.argv) > 2 else "fr"
os.makedirs(OUT, exist_ok=True)
SR = 12000
INK = "#0B2A4A"; GRID = "#C9D6E4"
WF = LinearSegmentedColormap.from_list("wf", ["#020818", "#0B2A4A", "#1A5FB4", "#3FA9F5", "#9BE7FF", "#FFE08A", "#FF8A3D"])
T = {"fr": dict(f="fréquence", hz="Hz", sp="spectre moyen (dB)", wf="waterfall (temps vers le bas)"),
     "en": dict(f="frequency", hz="Hz", sp="average spectrum (dB)", wf="waterfall (time downwards)")}[LANG]
# signaux de VSISA déjà dessinés par gen_modulations.py
HAVE = set("am ssb fm cw rtty afsk psk31 ft8 4fsk mt63 lora sstv fax elt 406 adsb acars ais navtex hfdl ctcss dtmf selcall pocsag ale "
           "rs41 ook fhss wspr qrss texte vara chirp oth parasites mpx dcf77 ofdm dsss".split())
FIRST_NON_RADIO = 12  # rubriques 12 et suivantes : sons sous-marins, sons de la Terre, son numérique (pas de la radio)
UNDERWATER = 12       # rubrique 12, sons sous-marins : dessinés aussi, pour la fiche « Communiquer sous l'eau » (13/11/2026)

STUB = """global.location={hostname:'x'};global.navigator={language:'fr'};global.localStorage={getItem:()=>null,setItem(){}};
global.document={createElement:()=>({getContext:()=>({fillRect(){},fillText(){},getImageData:(a,b,w,h)=>({data:new Uint8ClampedArray(w*h*4)}),measureText:()=>({width:10})}),width:0,height:0}),getElementById:()=>null};
const fs=require('fs'); let rs=7; Math.random=()=>{ rs=(rs*16807)%2147483647; return rs/2147483647; };
const BM=JSON.parse(fs.readFileSync(process.argv[3]+'/bm.json','utf8'));
eval(fs.readFileSync(process.argv[2],'utf8')+'\\n;textBitmap=(txt)=>BM[txt];global.G=G;');
for(const id of process.argv[4].split(',')){ const r=G[id](); const x=(r&&r.x)?r.x:r; fs.writeFileSync(process.argv[3]+'/'+id+'.f32',Buffer.from(Float32Array.from(x).buffer)); }
"""


def bitmaps(d):
    """textBitmap de VSISA dessine avec un canvas : ici avec PIL (même police à chasse fixe, mêmes dimensions)."""
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 12)
    out = {}
    for txt, w, h in (("CQ DE OBR 73", 12 * 7 + 4, 14),):
        im = Image.new("L", (w, h), 0); ImageDraw.Draw(im).text((1, 12), txt, fill=255, font=font, anchor="ls")
        a = np.array(im) > 100; out[txt] = [[int(v) for v in row] for row in a]
    json.dump(out, open(os.path.join(d, "bm.json"), "w"))


def catalogue():
    t = open(os.path.join(ROOT, "tools/identificateur/template.html"), encoding="utf-8").read()
    a = t.index("<script>") + len("<script>\n(function(){"); b = t.index("/* ================= catalogue")
    rows = re.findall(r'\["([\w-]+)",0,0,\[([\d., -]+)\],(\d+),(\d+),(\{[^}]*\})\]', t)
    todo = []
    for i, span, nfft, rps, o in rows:
        o = json.loads(o)
        if (o["gi"] >= FIRST_NON_RADIO and o["gi"] != UNDERWATER) or i in HAVE:
            continue
        todo.append(dict(id=i, span=[float(v) for v in span.split(",")], nfft=int(nfft), rps=int(rps), scale=o.get("scale", 1)))
    return t[a:b], todo


def plot(m, x, file):
    rng = np.random.default_rng(11)
    x = 0.8 * x / (np.max(np.abs(x)) or 1) + 0.012 * rng.standard_normal(len(x))
    nfft, hop, (f0, f1), sc = m["nfft"], max(1, SR // m["rps"]), m["span"], m["scale"]
    k_ = np.arange(nfft) / (nfft - 1)
    w = 0.35875 - 0.48829 * np.cos(2 * np.pi * k_) + 0.14128 * np.cos(4 * np.pi * k_) - 0.01168 * np.cos(6 * np.pi * k_)
    rows = [np.abs(np.fft.rfft(x[i:i + nfft] * w)) ** 2 for i in range(0, len(x) - nfft, hop)]
    P = np.array(rows); f = np.fft.rfftfreq(nfft, 1 / SR); sel = (f >= f0) & (f <= f1)
    Z = 10 * np.log10(P[:, sel] + 1e-12); fs_ = f[sel] * sc
    vmax = np.percentile(Z, 99.7); vmin = max(vmax - 55, np.median(Z) - 4)  # contraste : le bruit de fond reste sombre
    fig = plt.figure(figsize=(9.6, 2.15), dpi=170)
    ax1 = fig.add_axes([0.02, 0.17, 0.40, 0.76]); ax2 = fig.add_axes([0.47, 0.17, 0.51, 0.76])
    spec = 10 * np.log10(np.mean(P[:, sel], axis=0) + 1e-12)
    ax1.fill_between(fs_, spec, spec.min() - 3, color="#3FA9F5", alpha=0.25, lw=0); ax1.plot(fs_, spec, color=INK, lw=0.9)
    ax1.set_xlim(fs_[0], fs_[-1]); ax1.set_ylim(max(spec.min(), spec.max() - 60) - 2, spec.max() + 4)
    ax1.set_yticks([]); ax1.tick_params(axis="x", labelsize=6.5, colors=INK, length=2)
    ax1.set_ylabel(T["sp"], fontsize=7, color=INK); ax1.set_xlabel(T["f"] + " (" + T["hz"] + ")", fontsize=7, color=INK)
    ax2.imshow(Z, aspect="auto", cmap=WF, vmin=vmin, vmax=vmax, extent=[f0 * sc, f1 * sc, Z.shape[0], 0], interpolation="bilinear")
    ax2.set_yticks([]); ax2.tick_params(axis="x", labelsize=6.5, colors=INK, length=2)
    ax2.set_xlabel(T["f"] + " (" + T["hz"] + ") · " + T["wf"], fontsize=7, color=INK)
    for ax in (ax1, ax2):
        for s in ax.spines.values(): s.set_color(GRID)
    fig.savefig(os.path.join(OUT, file), facecolor="white", pil_kwargs={"quality": 86}); plt.close(fig)


if __name__ == "__main__":
    js, todo = catalogue()
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, "core.js"), "w", encoding="utf-8").write(js)
        open(os.path.join(d, "dump.js"), "w", encoding="utf-8").write(STUB); bitmaps(d)
        subprocess.run(["node", os.path.join(d, "dump.js"), os.path.join(d, "core.js"), d, ",".join(m["id"] for m in todo)], check=True)
        for m in todo:
            x = np.fromfile(os.path.join(d, m["id"] + ".f32"), dtype=np.float32).astype(float)
            plot(m, x, "mod_" + m["id"] + ".jpg")
            print("mod_" + m["id"] + ".jpg", round(len(x) / SR, 1), "s")
