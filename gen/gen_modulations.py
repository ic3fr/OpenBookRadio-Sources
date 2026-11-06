# -*- coding: utf-8 -*-
"""Courbes et waterfalls des principaux types de modulation, calculés à partir de signaux simulés (numpy).
Une image par mode : à gauche la forme du signal, à droite le waterfall (temps vers le bas, fréquence en abscisse),
comme sur l'écran d'un SDR. Schémas originaux pour le guide. Usage : python3 gen_modulations.py DOSSIER_IMAGES [fr|en]"""
import sys, os
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

OUT = sys.argv[1] if len(sys.argv) > 1 else "imgs"; LANG = sys.argv[2] if len(sys.argv) > 2 else "fr"
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(7)
INK = "#0B2A4A"; GRID = "#C9D6E4"
WF = LinearSegmentedColormap.from_list("wf", ["#020818", "#0B2A4A", "#1A5FB4", "#3FA9F5", "#9BE7FF", "#FFE08A", "#FF8A3D"])
T = {"fr": dict(t="temps", f="fréquence", hz="Hz", sig="signal", fi="fréquence instantanée", env="enveloppe", wf="waterfall (temps vers le bas)"),
     "en": dict(t="time", f="frequency", hz="Hz", sig="signal", fi="instantaneous frequency", env="envelope", wf="waterfall (time downwards)")}[LANG]


def noise(n, lvl):
    return lvl * rng.standard_normal(n)


def fm_from_freq(f_inst, fs, amp=1.0):
    ph = 2 * np.pi * np.cumsum(f_inst) / fs
    return amp * np.cos(ph)


def ssb(msg, fc, fs, upper=True):
    # signal analytique par FFT (transformée de Hilbert)
    n = len(msg); X = np.fft.fft(msg); h = np.zeros(n); h[0] = 1; h[1:(n + 1) // 2] = 2
    if n % 2 == 0: h[n // 2] = 1
    a = np.fft.ifft(X * h); t = np.arange(n) / fs
    return np.real(a * np.exp(2j * np.pi * fc * t * (1 if upper else -1))) if upper else np.real(np.conj(a) * np.exp(2j * np.pi * fc * t))


def voice(n, fs):
    t = np.arange(n) / fs
    syl = (np.sin(2 * np.pi * 2.2 * t) > -0.2).astype(float); syl = np.convolve(syl, np.ones(int(fs * 0.04)) / int(fs * 0.04), "same")
    f0 = 140 + 30 * np.sin(2 * np.pi * 0.7 * t)
    ph = 2 * np.pi * np.cumsum(f0) / fs
    v = sum((1 / k) * np.sin(k * ph) * (1 + 0.6 * np.sin(2 * np.pi * (0.9 + 0.3 * k) * t)) for k in range(1, 18) if 180 * k < 2900)
    return syl * v / np.max(np.abs(v))


def plot(name, x, fs, curve, curve_kind, span, nfft, hop, file, mark=None, step=False, pad=1):
    fig = plt.figure(figsize=(9.6, 2.15), dpi=170)
    ax1 = fig.add_axes([0.02, 0.17, 0.40, 0.76]); ax2 = fig.add_axes([0.47, 0.17, 0.51, 0.76])
    cx, cy = curve
    ax1.plot(cx, cy, color=INK, lw=1.1, drawstyle="steps-post" if curve_kind == "freq" and step else "default")
    ax1.set_xlim(cx[0], cx[-1]); m = np.max(np.abs(cy)) or 1
    if curve_kind == "freq":
        lo, hi = np.min(cy), np.max(cy); mg = (hi - lo) * 0.15 + 1; ax1.set_ylim(lo - mg, hi + mg)
        ax1.set_ylabel(T["fi"], fontsize=7, color=INK)
    else:
        ax1.set_ylim(-1.15 * m, 1.15 * m); ax1.set_ylabel(T["sig"] if curve_kind == "wave" else T["env"], fontsize=7, color=INK)
    ax1.set_xlabel(T["t"] + " →", fontsize=7, color=INK); ax1.set_xticks([]); ax1.set_yticks([])
    for s in ax1.spines.values(): s.set_color(GRID)
    ax1.axhline(0, color=GRID, lw=0.6, zorder=0) if curve_kind != "freq" else None
    # waterfall
    w = np.hanning(nfft); rows = []
    for i in range(0, len(x) - nfft, hop):
        S = np.abs(np.fft.rfft(x[i:i + nfft] * w, n=nfft * pad)) ** 2; rows.append(10 * np.log10(S + 1e-12))
    Z = np.array(rows); f = np.fft.rfftfreq(nfft * pad, 1 / fs)
    sel = (f >= span[0]) & (f <= span[1]); Z = Z[:, sel]
    vmax = np.percentile(Z, 99.7); vmin = vmax - 55
    ax2.imshow(Z, aspect="auto", cmap=WF, vmin=vmin, vmax=vmax, extent=[span[0], span[1], Z.shape[0], 0], interpolation="bilinear")
    ax2.set_yticks([]); ax2.tick_params(axis="x", labelsize=6.5, colors=INK, length=2)
    ax2.set_xlabel(T["f"] + " (" + T["hz"] + ") · " + T["wf"], fontsize=7, color=INK)
    for s in ax2.spines.values(): s.set_color(GRID)
    if mark:
        for fx, lab in mark:
            ax2.annotate(lab, (fx, 0), xytext=(0, 3), textcoords="offset points", ha="center", va="bottom", fontsize=6, color=INK, annotation_clip=False)
    fig.savefig(os.path.join(OUT, file), facecolor="white"); plt.close(fig)


def bits(n): return rng.integers(0, 2, n)


fs = 12000; dur = 4.0; N = int(fs * dur); t = np.arange(N) / fs
FC = 3000  # porteuse simulée (fréquence intermédiaire) au milieu de l'écran

# 1. CW : porteuse manipulée (« CQ » en Morse)
code = "-.-. --.-"; sig = []; u = int(fs * 0.08)
for ch in code:
    if ch == ".": sig += [1] * u + [0] * u
    elif ch == "-": sig += [1] * (3 * u) + [0] * u
    else: sig += [0] * (2 * u)
env = np.array(sig + [0] * (N - len(sig)))[:N]; env = np.convolve(env, np.ones(60) / 60, "same")
x = env * np.cos(2 * np.pi * (FC + 400) * t) + noise(N, 0.02)
pat = np.repeat([1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 0], 220)[:3000]; pat = np.pad(pat, (0, 3000 - len(pat)))
plot("CW", x, fs, (tc := np.linspace(0, 1, 3000), pat * np.sin(2 * np.pi * 70 * np.linspace(0, 1, 3000))), "wave", (2000, 4600), 2048, 256, "mod_cw.png")

# 2. AM : porteuse + deux bandes latérales identiques
v = voice(N, fs); x = (1 + 0.8 * v) * np.cos(2 * np.pi * FC * t) + noise(N, 0.01)
tc = np.linspace(0, 1, 3000); vc = np.sin(2 * np.pi * 3 * tc) * 0.7
plot("AM", x, fs, (tc, (1 + vc) * np.sin(2 * np.pi * 60 * tc)), "wave", (0, 6000), 1024, 160, "mod_am.png")

# 3. BLU / SSB : une seule bande, pas de porteuse (USB à gauche du mélange, LSB à droite)
x = ssb(v, FC, fs, True) + noise(N, 0.01)
plot("SSB", x, fs, (tc, np.convolve(rng.standard_normal(3000), np.ones(25) / 25, "same") * 3 * (np.sin(2 * np.pi * 2 * tc) > -0.3)), "wave", (0, 6000), 1024, 160, "mod_ssb.png",
     mark=[(FC, "porteuse supprimée" if LANG == "fr" else "suppressed carrier"), (FC + 1500, "USB")])

# 4. FM (bande étroite) : la fréquence suit le son
fi = FC + 1800 * v; x = fm_from_freq(fi, fs) + noise(N, 0.01)
plot("FM", x, fs, (tc, np.sin(2 * np.pi * np.cumsum(60 + 35 * vc) / 3000)), "wave", (0, 6000), 1024, 160, "mod_fm.png")

# 5. FSK / RTTY : deux fréquences, 170 Hz d'écart, 45,45 bauds
bd = 45.45; sb = bits(int(dur * bd) + 2); fi = FC + 85 * (2 * np.repeat(sb, int(fs / bd))[:N] - 1)
x = fm_from_freq(fi, fs) + noise(N, 0.05)
b2 = np.repeat([0, 1, 1, 0, 1, 0, 0, 1], 375); plot("RTTY", x, fs, (tc, np.sin(2 * np.pi * np.cumsum(np.where(b2 > 0, 75, 45)) / 3000)), "wave", (2700, 3300), 4096, 256, "mod_rtty.png",
     mark=[(FC - 85, "2915"), (FC + 85, "3085")])

# 6. AFSK 1200 bauds (APRS, packet) : deux tonalités audio 1200 / 2200 Hz dans un émetteur FM
bd = 1200; sb = bits(int(dur * bd) + 2); fi = np.where(np.repeat(sb, 10)[:N] > 0, 1200, 2200)
x = fm_from_freq(fi, fs) * (t % 1.3 < 0.9) + noise(N, 0.02)
plot("AFSK", x, fs, (tc, np.sin(2 * np.pi * np.cumsum(np.where(b2 > 0, 90, 50)) / 3000)), "wave", (0, 4000), 1024, 120, "mod_afsk.png",
     mark=[(1200, "1200"), (2200, "2200")])

# 7. BPSK / PSK31 : la phase s'inverse, enveloppe arrondie, 31,25 bauds
bd = 31.25; ns = int(fs / bd); sb = bits(int(dur * bd) + 2); ph = np.cumsum(1 - sb) % 2
amp = np.ones(N); x = np.zeros(N)
for k in range(int(N / ns)):
    seg = slice(k * ns, (k + 1) * ns); rev = ph[k] != ph[k - 1] if k else False
    a = np.abs(np.cos(np.pi * np.arange(ns) / ns)) if rev else np.ones(ns)
    x[seg] = a * np.cos(2 * np.pi * (FC + 0) * t[seg] + np.pi * ph[k])
x += noise(N, 0.03)
cc_ = np.repeat([0, 0, 1, 1, 0, 1], 500); envc = np.ones(3000)
for k in range(1, 6):
    if cc_[k * 500] != cc_[k * 500 - 1]: envc[k * 500 - 250:k * 500 + 250] = np.abs(np.cos(np.pi * np.arange(500) / 500 - np.pi / 2))
plot("PSK31", x, fs, (tc, envc * np.sin(2 * np.pi * 40 * tc + np.pi * cc_)), "wave", (2800, 3200), 2048, 192, "mod_psk31.png", pad=4)

# 8. MFSK / FT8 : 8 tonalités espacées de 6,25 Hz, 0,16 s par symbole ; sur le waterfall, chaque station est une bande
# d'environ 50 Hz pendant 12,6 s, toutes les 15 s (courbe : fréquence instantanée d'une station, en escalier)
bd = 6.25; fs8 = 6000; D8 = 30; N8 = fs8 * D8; t8 = np.arange(N8) / fs8; x = noise(N8, 0.08)
for f0, slot in ((420, 0), (760, 1), (1130, 0), (1490, 1), (1720, 0), (2050, 0), (2380, 1), (2600, 1)):
    sy = rng.integers(0, 8, int(D8 * bd) + 2); fi = f0 + 6.25 * sy[(t8 * bd).astype(int)]
    on = (((t8 - 0.5 - 15 * slot) % 30) < 12.64) & (t8 >= 0.5 + 15 * slot)
    x += rng.uniform(0.3, 1.0) * fm_from_freq(fi, fs8) * on
sy1 = rng.integers(0, 8, 26)
plot("FT8", x, fs8, (np.arange(26), 6.25 * sy1), "freq", (200, 2900), 2048, 384, "mod_ft8.png", step=True)

# 9. 4FSK (DMR, C4FM / Fusion, NXDN) : quatre niveaux de fréquence, 4800 bauds
bd = 4800; sy = rng.integers(0, 4, int(dur * bd) + 2); lv = np.array([-1944, -648, 648, 1944])
fi = FC + np.convolve(lv[sy[(t * bd).astype(int)]], np.ones(2) / 2, "same")
x = fm_from_freq(fi, fs) * ((t % 1.0) < 0.6) + noise(N, 0.02)
plot("4FSK", x, fs, (np.arange(41), lv[np.append(sy[:40], sy[39])]), "freq", (0, 6000), 512, 96, "mod_4fsk.png", step=True)

# 10. SSTV (Martin, Scottie, Robot) : synchro 1200 Hz puis lignes 1500 - 2300 Hz
fi = np.zeros(N); i = 0; line = int(fs * 0.12)
while i < N:
    s = int(fs * 0.005); fi[i:i + s] = 1200; i += s
    pix = 1900 + 400 * np.sin(np.linspace(0, 6 * np.pi, line) + i / 3000.0) * np.sin(i / 9000.0 + 1)
    fi[i:i + line] = pix[:max(0, min(line, N - i))]; i += line
x = fm_from_freq(fi, fs) + noise(N, 0.02)
plot("SSTV", x, fs, (np.linspace(0, 1, 400), fi[:400 * 6:6]), "freq", (900, 2600), 1024, 160, "mod_sstv.png",
     mark=[(1200, "1200 sync"), (1500, "1500"), (2300, "2300")])

# 11. Fax météo (HF) : 1500 Hz = noir, 2300 Hz = blanc, en FM continue
lvl = (np.sin(2 * np.pi * 1.1 * t) * np.sin(2 * np.pi * 7 * t) > 0.1).astype(float)
fi = 1500 + 800 * np.convolve(lvl, np.ones(30) / 30, "same"); x = fm_from_freq(fi, fs) + noise(N, 0.03)
plot("FAX", x, fs, (np.linspace(0, 1, 400), fi[:4000:10]), "freq", (1200, 2600), 1024, 160, "mod_fax.png", mark=[(1500, "1500"), (2300, "2300")])

# 12. LoRa (CSS) : des rampes de fréquence (chirps) qui balaient toute la largeur
bw = 4000; sf_t = 0.25; fi = np.zeros(N)
for k in range(int(dur / sf_t)):
    n0 = int(k * sf_t * fs); n1 = int((k + 1) * sf_t * fs); s0 = rng.integers(0, 8) / 8 if k > 4 else 0
    fr = (np.linspace(0, 1, n1 - n0, endpoint=False) + s0) % 1
    fi[n0:n1] = FC - bw / 2 + bw * fr
x = fm_from_freq(fi, fs) + noise(N, 0.05)
plot("LoRa", x, fs, (np.linspace(0, 1, 800), fi[:int(fs * 1.0):int(fs * 1.0) // 800][:800]), "freq", (0, 6000), 512, 96, "mod_lora.png")

# 13. OFDM (DRM, DAB, Wi-Fi, DVB) : beaucoup de sous-porteuses serrées, un bloc plat
K = 60; x = np.zeros(N)
for k in range(K):
    fk = FC - 2000 + k * (4000 / K); x += np.cos(2 * np.pi * fk * t + rng.uniform(0, 2 * np.pi, 1)[0] + np.pi * np.repeat(bits(int(dur * 40) + 2), int(fs / 40))[:N])
x = x / K * 4 + noise(N, 0.02)
plot("OFDM", x, fs, (tc, np.convolve(rng.standard_normal(3000), np.ones(4) / 4, "same")), "wave", (0, 6000), 1024, 160, "mod_ofdm.png")

# 14. Étalement de spectre (DSSS, GPS) : énergie étalée, à peine au-dessus du bruit
chips = 2 * np.repeat(bits(N // 6 + 1), 6)[:N] - 1
x = 0.5 * chips * np.cos(2 * np.pi * FC * t) + noise(N, 0.35)
plot("DSSS", x, fs, (tc, np.convolve(rng.standard_normal(3000), np.ones(6) / 6, "same")), "wave", (0, 6000), 1024, 160, "mod_dsss.png")
print("ok", OUT)
