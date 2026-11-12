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
    k_ = np.arange(nfft) / (nfft - 1)  # fenêtre de Blackman-Harris : lobes secondaires à -92 dB, pas de traînées sur les salves
    w = 0.35875 - 0.48829 * np.cos(2 * np.pi * k_) + 0.14128 * np.cos(4 * np.pi * k_) - 0.01168 * np.cos(6 * np.pi * k_); rows = []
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
    file = file.replace(".png", ".jpg")  # JPEG : le bruit du waterfall se compresse mal en PNG
    fig.savefig(os.path.join(OUT, file), facecolor="white", pil_kwargs={"quality": 86}); plt.close(fig)


def bits(n): return rng.integers(0, 2, n)


def ramp(L, fs, r=0.005):
    k = np.arange(L); return np.minimum(1, np.minimum(k, k[::-1]) / (r * fs))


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

# ======================= signaux de service et curiosités =======================
# 15. Sirène ELT / PLB sur 121,5 MHz : AM, tonalité qui balaie vers le bas (1600 -> 300 Hz) 2 à 4 fois par seconde
sw = 3.0; ft = 1600 - 1300 * ((t * sw) % 1); x = (1 + 0.9 * np.cos(2 * np.pi * np.cumsum(ft) / fs)) * np.cos(2 * np.pi * FC * t) + noise(N, 0.05)
plot("ELT", x, fs, (np.linspace(0, 1, 600), 1600 - 1300 * ((np.linspace(0, 1, 600) * 3) % 1)), "freq", (1000, 5000), 1024, 128, "mod_elt.png",
     mark=[(FC, "porteuse" if LANG == "fr" else "carrier")])

# 16. Balise 406 MHz : salve de 0,52 s (porteuse pure 160 ms, puis BPSK ±1,1 rad à 400 bit/s), toutes les 50 s
x = noise(N, 0.05); b0, b1 = int(fs * 1.2), int(fs * 1.72); nb = b1 - b0; tb = np.arange(nb) / fs
bb = np.repeat(2 * bits(int(0.36 * 400) + 4) - 1, int(fs / 400)); ph = np.zeros(nb); ph[int(fs * 0.16):] = 1.1 * bb[:nb - int(fs * 0.16)]
x[b0:b1] += np.cos(2 * np.pi * FC * tb + ph)
plot("406", x, fs, (np.linspace(0, 0.52, 1300), np.cos(2 * np.pi * 40 * np.linspace(0, 1, 1300) + np.where(np.linspace(0, 0.52, 1300) > 0.16, 1.1 * np.repeat(2 * bits(28) - 1, 50)[:1300], 0))),
     "wave", (2000, 4000), 512, 64, "mod_406.png")

# 17. ADS-B / mode S (1090 MHz) : impulsions de 0,5 µs (PPM), des centaines de messages par seconde (échelle changée)
x = noise(N, 0.05)
for k in range(140):
    i = rng.integers(0, N - 400); L = rng.integers(60, 240); x[i:i + L] += rng.uniform(0.5, 2) * rng.standard_normal(L)
pp = np.zeros(1200); [pp.__setitem__(slice(j, j + 8), 1) for j in (40, 70, 160, 190) + tuple(240 + 20 * k for k in range(45) if rng.random() > 0.5)]
plot("ADS-B", x, fs, (np.linspace(0, 1, 1200), pp), "env", (0, 6000), 256, 64, "mod_adsb.png")

# 18. ACARS (131,725 MHz…) : AM, données MSK 2400 bit/s (tonalités 1200 et 2400 Hz), en salves d'une demi-seconde
x = noise(N, 0.03)
for s0 in (0.3, 1.9, 3.1):
    a, b = int(s0 * fs), int((s0 + 0.55) * fs); tt_ = np.arange(b - a) / fs; bb = np.repeat(bits(int(0.55 * 2400) + 4), 5)[:b - a]
    au = np.cos(2 * np.pi * np.cumsum(np.where(bb > 0, 2400, 1200)) / fs); x[a:b] += (1 + 0.8 * au) * np.cos(2 * np.pi * FC * tt_)
plot("ACARS", x, fs, (tc, (1 + 0.8 * np.cos(2 * np.pi * np.cumsum(np.where(np.repeat(bits(10), 300) > 0, 24, 12)) / 3000)) * np.sin(2 * np.pi * 90 * tc)), "wave", (0, 6000), 512, 96, "mod_acars.png")

# 19. AIS (161,975 et 162,025 MHz) : GMSK 9600 bauds, salves de 26 ms en alternance sur deux canaux (échelle réduite)
x = noise(N, 0.03)
for k in range(18):
    c = (1800, 4200)[k % 2]; a = int((0.1 + k * 0.21 + rng.uniform(0, 0.05)) * fs); L = int(fs * 0.06); bb = np.repeat(bits(L // 20 + 2), 20)[:L]
    f_ = c + 500 * np.convolve(2 * bb - 1, np.hanning(24) / np.hanning(24).sum(), "same"); x[a:a + L] += 1.5 * fm_from_freq(f_, fs) * ramp(L, fs)
plot("AIS", x, fs, (np.arange(60), np.convolve(2 * bits(60) - 1, np.ones(3) / 3, "same")), "freq", (0, 6000), 256, 64, "mod_ais.png", step=False,
     mark=[(1800, "AIS 1"), (4200, "AIS 2")])

# 20. NAVTEX et ASN HF (518 kHz, 490 kHz, 2187,5 kHz…) : FSK 170 Hz à 100 bauds, en continu
bd = 100; sb = bits(int(dur * bd) + 2); fi = FC + 85 * (2 * sb[(t * bd).astype(int)] - 1); x = fm_from_freq(fi, fs) + noise(N, 0.05)
plot("NAVTEX", x, fs, (np.arange(41), 85 * (2 * np.append(bits(40), 0) - 1)), "freq", (2700, 3300), 1024, 128, "mod_navtex.png", step=True,
     mark=[(FC - 85, "-85"), (FC + 85, "+85")])

# 21. POCSAG (466,075 MHz, DAPNET 439,9875 MHz…) : FSK ±4,5 kHz, préambule 1010… puis données (échelle réduite)
bd = 1200; n1 = int(fs * 1.2); sb = np.concatenate([np.tile([1, 0], int(1.2 * bd / 2)), bits(int((dur - 1.2) * bd) + 4)])
fi = (FC + 1800 * (2 * sb[(t * bd).astype(int)] - 1)).astype(float); fi[(t < 0.3) | (t > 3.7)] = np.nan
x = np.where(np.isnan(fi), 0, fm_from_freq(np.nan_to_num(fi, nan=FC), fs)) + noise(N, 0.03)
plot("POCSAG", x, fs, (np.arange(41), np.append(np.tile([1, -1], 10), 2 * bits(21) - 1)), "freq", (0, 6000), 512, 96, "mod_pocsag.png", step=True)

# 22. Radiosonde RS41 (400 - 406 MHz) : GFSK 4800 bauds en continu, la fréquence dérive lentement avec la température
bd = 4800; sb = bits(int(dur * bd) + 4); fi = FC - 900 + 1800 * t / dur + 450 * np.convolve(2 * sb[(t * bd).astype(int)] - 1, np.ones(3) / 3, "same")
x = fm_from_freq(fi, fs) + noise(N, 0.05)
plot("RS41", x, fs, (np.arange(80), np.convolve(2 * bits(80) - 1, np.ones(3) / 3, "same")), "freq", (0, 6000), 512, 96, "mod_rs41.png")

# 23. Capteurs 433 MHz (rtl_433) : OOK, rafales d'impulsions courtes, le même message répété 3 fois
x = noise(N, 0.04)
for s0 in (0.4, 2.2):
    for r in range(3):
        a = int((s0 + r * 0.12) * fs); bb = bits(36)
        for k, b in enumerate(bb):
            i = a + k * int(fs * 0.0025); L = int(fs * (0.0016 if b else 0.0008)); x[i:i + L] += np.cos(2 * np.pi * (FC + 600) * np.arange(L) / fs)
pk = np.zeros(1500)
for k, b in enumerate(bits(40)): pk[k * 36:k * 36 + (22 if b else 11)] = 1
plot("OOK", x, fs, (np.linspace(0, 1, 1500), pk), "env", (2000, 5000), 256, 48, "mod_ook.png")

# 24. Bluetooth (2,4 GHz) : sauts de fréquence (FHSS), 1600 sauts par seconde sur 79 canaux (échelle réduite)
x = noise(N, 0.03); hop = int(fs * 0.09)
for k in range(N // hop):
    if rng.random() < 0.8:
        c = rng.uniform(300, 5700); a = k * hop; L = int(hop * 0.6); bb = bits(L // 60 + 2)
        x[a:a + L] += fm_from_freq(c + 120 * np.convolve(2 * np.repeat(bb, 60)[:L] - 1, np.hanning(40) / np.hanning(40).sum(), "same"), fs) * ramp(L, fs)
plot("FHSS", x, fs, (np.arange(31), rng.uniform(0, 79, 31)), "freq", (0, 6000), 256, 64, "mod_fhss.png", step=True)

# 25. CTCSS : un sous-ton fixe (ici 88,5 Hz) sous la voix, dans le son du récepteur FM
fa = 12000; x = 0.6 * voice(N, fa) + 0.15 * np.sin(2 * np.pi * 88.5 * t) + noise(N, 0.005)
plot("CTCSS", x, fa, (np.linspace(0, 0.2, 2000), np.sin(2 * np.pi * 88.5 * np.linspace(0, 0.2, 2000))), "wave", (0, 3200), 4096, 256, "mod_ctcss.png",
     mark=[(88.5, "88,5" if LANG == "fr" else "88.5"), (1500, "voix" if LANG == "fr" else "voice")])

# 26. DTMF : deux tonalités à la fois, une grave (697 - 941 Hz) et une aiguë (1209 - 1633 Hz), 100 ms par touche
lowf = [697, 770, 852, 941]; highf = [1209, 1336, 1477, 1633]; x = noise(N, 0.005); seq = "0612345678*#"
KEY = {"1": (0, 0), "2": (0, 1), "3": (0, 2), "4": (1, 0), "5": (1, 1), "6": (1, 2), "7": (2, 0), "8": (2, 1), "9": (2, 2), "*": (3, 0), "0": (3, 1), "#": (3, 2)}
for k, ch in enumerate(seq):
    a = int((0.2 + k * 0.3) * fs); L = int(0.1 * fs); r, c = KEY[ch]; tt_ = np.arange(L) / fs
    x[a:a + L] += 0.5 * (np.sin(2 * np.pi * lowf[r] * tt_) + np.sin(2 * np.pi * highf[c] * tt_))
plot("DTMF", x, fs, (np.linspace(0, 0.02, 800), np.sin(2 * np.pi * 697 * np.linspace(0, 0.02, 800)) + np.sin(2 * np.pi * 1209 * np.linspace(0, 0.02, 800))), "wave", (500, 1800), 1024, 96, "mod_dtmf.png",
     mark=[(697, "697"), (941, "941"), (1209, "1209"), (1633, "1633")])

# 27. Selcall CCIR : cinq tonalités successives de 100 ms (ici 1 2 3 4 5)
CCIR = [1981, 1124, 1197, 1275, 1358, 1446, 1540, 1640, 1747, 1860]; x = noise(N, 0.005)
for rep_ in range(3):
    for k, d in enumerate([1, 2, 3, 4, 5]):
        a = int((0.3 + rep_ * 1.2 + k * 0.1) * fs); L = int(0.1 * fs); x[a:a + L] += np.sin(2 * np.pi * CCIR[d] * np.arange(L) / fs)
plot("Selcall", x, fs, (np.arange(6), [CCIR[d] for d in (1, 2, 3, 4, 5, 5)]), "freq", (1000, 2100), 1024, 64, "mod_selcall.png", step=True)

# 28. WSPR : quatre tonalités espacées de 1,46 Hz, 0,68 s par symbole, 110,6 s d'émission : un trait de 6 Hz de large
fw = 200; Dw = 140; Nw = fw * Dw; tw = np.arange(Nw) / fw; bdw = 1.4648; syw = rng.integers(0, 4, int(Dw * bdw) + 2)
fiw = 60 + 1.4648 * syw[(tw * bdw).astype(int)]; xw = fm_from_freq(fiw, fw) * ((tw > 10) & (tw < 120.6)) + noise(Nw, 0.3)
xw += 0.6 * fm_from_freq(52 + 1.4648 * rng.integers(0, 4, int(Dw * bdw) + 2)[(tw * bdw).astype(int)], fw) * ((tw > 12) & (tw < 122.6))
plot("WSPR", xw, fw, (np.arange(31), 1.4648 * np.append(syw[:30], syw[29])), "freq", (45, 70), 512, 64, "mod_wspr.png", step=True, pad=4)

# 29. Texte dans le waterfall : chaque ligne d'une image devient un groupe de tonalités (« spectrum painting », fiche 40)
from PIL import Image, ImageDraw, ImageFont
img = Image.new("L", (120, 28), 0); ImageDraw.Draw(img).text((6, 4), "OBR 73", fill=255, font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20))
bm = np.array(img)[::-1].T  # colonnes = fréquences, lignes = temps (le haut du texte s'émet en premier)
bm = np.array(img); rows_ = bm.shape[0]; x = noise(N, 0.02); Lr = N // rows_
fr_ = np.linspace(1500, 4500, bm.shape[1])
for r in range(rows_):
    on = np.where(bm[r] > 100)[0]
    if len(on): x[r * Lr:(r + 1) * Lr] += sum(np.cos(2 * np.pi * fr_[c] * t[r * Lr:(r + 1) * Lr] + c) for c in on) / 6
plot("Texte", x, fs, (tc, np.convolve(rng.standard_normal(3000), np.ones(3) / 3, "same")), "wave", (1200, 4800), 512, 96, "mod_texte.png")

# 30. Données HF modernes (VARA, Pactor, ARDOP) : salves OFDM ou PSK de 2,4 kHz, puis réponses courtes de l'autre station
x = noise(N, 0.03); K = 40
for a0, a1, w in ((0.1, 1.6, 2400), (1.75, 1.95, 500), (2.1, 3.6, 2400), (3.75, 3.95, 500)):
    a, b = int(a0 * fs), int(a1 * fs); tt_ = t[a:b]
    for k in range(K):
        fk = FC - w / 2 + k * w / K; x[a:b] += np.cos(2 * np.pi * fk * tt_ + rng.uniform(0, 6.28) + np.pi * np.repeat(bits(int((a1 - a0) * 40) + 2), int(fs / 40))[:b - a]) / K * 3
plot("VARA", x, fs, (tc, np.convolve(rng.standard_normal(3000), np.ones(4) / 4, "same") * ((tc % 0.5) < 0.38)), "wave", (0, 6000), 1024, 128, "mod_vara.png")

# 31. Radio FM stéréo et RDS : le son démodulé contient L+R (0 - 15 kHz), le pilote 19 kHz, L-R (23 - 53 kHz) et le RDS (57 kHz)
fb = 128000; Db = 1.5; Nb = int(fb * Db); tb_ = np.arange(Nb) / fb
mono = np.convolve(rng.standard_normal(Nb), np.ones(9) / 9, "same") * (0.6 + 0.4 * np.sin(2 * np.pi * 1.3 * tb_))
diff = np.convolve(rng.standard_normal(Nb), np.ones(9) / 9, "same") * 0.5
rds = (2 * bits(int(Db * 1187.5) + 4) - 1)[(tb_ * 1187.5).astype(int)]; rds = np.convolve(rds, np.ones(40) / 40, "same")
x = mono + 0.1 * np.sin(2 * np.pi * 19000 * tb_) + diff * np.sin(2 * np.pi * 38000 * tb_) + 0.05 * rds * np.sin(2 * np.pi * 57000 * tb_) + noise(Nb, 0.002)
plot("MPX", x, fb, (np.linspace(0, 1, 2000), mono[:2000] + 0.1 * np.sin(2 * np.pi * 19000 * tb_[:2000])), "wave", (0, 62000), 2048, 512, "mod_mpx.png",
     mark=[(7500, "L+R"), (19000, "19 kHz"), (38000, "L-R"), (57000, "RDS")])

# 32. Signal horaire DCF77 (77,5 kHz) : la porteuse tombe à 15 % pendant 0,1 s (bit 0) ou 0,2 s (bit 1), une fois par seconde
env = np.ones(N)
for s_ in range(4):
    a = int(s_ * fs); env[a:a + int(fs * (0.2 if rng.random() > 0.5 else 0.1))] = 0.15
x = env * np.cos(2 * np.pi * FC * t) + noise(N, 0.01)
plot("DCF77", x, fs, (t[::40], env[::40]), "env", (2800, 3200), 1024, 64, "mod_dcf77.png", pad=4)

# 33. Sondeur ionosphérique (chirp sounder) : une rampe qui traverse toute la bande HF ; les échos font des traits décalés
x = noise(N, 0.03); fi = 200 + 1400 * t
for dl, a_ in ((0, 1.0), (0.12, 0.5), (0.3, 0.3)):
    m_ = (t > dl) & (t < dl + 4); x += a_ * m_ * np.cos(2 * np.pi * np.cumsum(np.where(m_, 200 + 1400 * (t - dl), 0)) / fs)
plot("Chirp", x, fs, (t[::40], 200 + 1400 * t[::40]), "freq", (0, 6000), 512, 96, "mod_chirp.png")

# 34. Radar transhorizon (« woodpecker ») : impulsions répétées 10 à 50 fois par seconde, sur une large bande
x = noise(N, 0.03)
for k in range(int(dur * 20)):
    a = int(k * fs / 20); L = int(fs * 0.012); tt_ = np.arange(L) / fs; x[a:a + L] += np.cos(2 * np.pi * (1000 * tt_ + 4000 * tt_ ** 2 / 0.024 * 0.5 + 1500 * tt_) + 0)
plot("OTH", x, fs, (np.linspace(0, 0.25, 3000), np.cos(2 * np.pi * 60 * np.linspace(0, 1, 3000)) * ((np.linspace(0, 0.25, 3000) % 0.05) < 0.012)), "wave", (0, 6000), 256, 32, "mod_oth.png")

# 35. Parasites d'une alimentation à découpage : un peigne de raies régulières (ici tous les 450 Hz) qui dérive, sur un fond de bruit
x = noise(N, 0.08); f0d = 450 + 15 * np.sin(2 * np.pi * 0.2 * t)
for h in range(1, 14):
    x += (0.6 / h ** 0.3) * np.cos(2 * np.pi * h * np.cumsum(f0d) / fs)
plot("Parasites", x, fs, (np.linspace(0, 0.02, 2000), np.sign(np.sin(2 * np.pi * 450 * np.linspace(0, 0.02, 2000))) * 0.7 + 0.05 * rng.standard_normal(2000)), "wave", (0, 6000), 1024, 160, "mod_parasites.png")

# 36. MT63 (NBEMS) : 64 tonalités sur 2 kHz (MT63-2000), chacune modulée lentement ; un bloc plat centré sur 1500 Hz
x = noise(N, 0.02); K = 64
for k in range(K):
    fk = 500 + k * 31.25; x += np.cos(2 * np.pi * fk * t + np.pi * (2 * bits(int(dur * 20) + 2) - 1)[(t * 20).astype(int)] / 2 + rng.uniform(0, 6.28)) / K * 3
x *= ((t > 0.3) & (t < 3.7))
plot("MT63", x, fs, (tc, np.convolve(rng.standard_normal(3000), np.ones(5) / 5, "same")), "wave", (0, 3000), 1024, 128, "mod_mt63.png",
     mark=[(500, "500"), (1500, "1500"), (2500, "2500")])

# 37. ALE 2G (MIL-STD-188-141A) : 8 tonalités de 750 à 2500 Hz (pas de 250 Hz), 125 bauds, en rafales d'une à deux secondes
x = noise(N, 0.02); tones = 750 + 250 * np.arange(8)
for a0, a1 in ((0.2, 1.6), (2.2, 3.0), (3.3, 3.9)):
    a, b = int(a0 * fs), int(a1 * fs); n_ = b - a; sy = rng.integers(0, 8, n_ // 96 + 2)
    x[a:b] += fm_from_freq(tones[sy[np.arange(n_) // 96]], fs) * ramp(n_, fs)
plot("ALE", x, fs, (np.arange(31), tones[np.append(rng.integers(0, 8, 30), 0)]), "freq", (500, 2800), 512, 64, "mod_ale.png", step=True,
     mark=[(750, "750"), (2500, "2500")])

# 38. HFDL (aviation HF) : PSK à 1800 bauds sur une sous-porteuse de 1440 Hz, 2,4 kHz de large, en salves
x = noise(N, 0.02)
for a0, a1 in ((0.15, 1.9), (2.4, 3.8)):
    a, b = int(a0 * fs), int(a1 * fs); n_ = b - a; tt_ = np.arange(n_) / fs
    sy = (2 * bits(int(n_ / fs * 1800) + 4) - 1)[(tt_ * 1800).astype(int)]
    sy = np.convolve(sy, np.hanning(9) / np.hanning(9).sum(), "same")
    x[a:b] += sy * np.cos(2 * np.pi * 1440 * tt_) * ramp(n_, fs)
plot("HFDL", x, fs, (tc, np.convolve(2 * np.repeat(bits(60), 50) - 1, np.hanning(15) / np.hanning(15).sum(), "same") * np.cos(2 * np.pi * 60 * tc)), "wave", (0, 3200), 512, 96, "mod_hfdl.png",
     mark=[(1440, "1440")])

# 39. QRSS : du Morse très lent (points de 3 à 10 s) en deux fréquences (DFCW), lu sur un écran de dix minutes ; quelques Hz de large
fq = 50; Dq = 600; Nq = fq * Dq; tq = np.arange(Nq) / fq; x = noise(Nq, 0.3)
code = ".-. -.-. --...   .-. -.-. --..."; fi = np.zeros(Nq); on = np.zeros(Nq); i = int(15 * fq); dot = int(5 * fq)
for ch in code:
    if ch == " ": i += 2 * dot; continue
    L = dot * (3 if ch == "-" else 1); fi[i:i + L] = 20 + (2 if ch == "-" else 0); on[i:i + L] = 1; i += L + dot
x += 0.8 * on * np.cos(2 * np.pi * np.cumsum(np.where(on > 0, fi, 20)) / fq)
plot("QRSS", x, fq, (tq[::50], on[::50] * np.where(fi[::50] > 21, 1.0, 0.6)), "env", (16, 26), 1024, 64, "mod_qrss.png", pad=2)
print("ok", OUT)
