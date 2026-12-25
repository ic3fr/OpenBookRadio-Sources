# -*- coding: utf-8 -*-
"""Schéma du multiboot F4HWN v7 (fiche K02) : flash interne, flash externe avec Main + 4 emplacements,
pour chacun l'image du firmware, sa zone de ressources de 16 Ko (v7) et sa banque de configuration ; parties partagées.
Usage : python3 gen/gen_multiboot.py fr|en SORTIE.png"""
import sys
from PIL import Image, ImageDraw, ImageFont
LG, OUT = sys.argv[1], sys.argv[2]
F = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
def font(w, s): return ImageFont.truetype(F % w, s)
TX = {
 "fr": dict(intl="Flash interne", ext="Flash externe (puce de 2 Mo)", run="Firmware\nen cours\n(celui qui démarre)", arrow="MENU + allumage\n→ restaure",
            main="MAIN\nsauvegarde\nautomatique", slot="Emplace-\nment %d", res="ressources\n16 Ko (polices,\nmenus, QR)", cfg="banque de\nconfig.",
            sh="Partagé par tous : calibration, logo, journal RF, applications overlay (réserve de 768 Ko en v8)", row1="firmware", row2="v7", row3="réglages"),
 "en": dict(intl="Internal flash", ext="External flash (2 MB chip)", run="Running\nfirmware\n(the one that boots)", arrow="MENU + power on\n→ restores",
            main="MAIN\nautomatic\nbackup", slot="Slot %d", res="resources\n16 KB (fonts,\nmenus, QR)", cfg="config.\nbank",
            sh="Shared by all: calibration, logo, RF log, overlay applications (768 KB pool in v8)", row1="firmware", row2="v7", row3="settings"),
}[LG]
W, H = 1212, 520
im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
NAVY, BG1, BG2 = (22, 41, 78), (231, 238, 248), (241, 245, 251)
C_RUN, C_MAIN, C_SLOT, C_RES, C_CFG, C_SH = (255, 243, 224), (226, 241, 231), (231, 238, 248), (237, 231, 246), (254, 249, 227), (238, 240, 243)
def box(x0, y0, x1, y1, fill, r=14, w=3): d.rounded_rectangle((x0, y0, x1, y1), r, fill=fill, outline=NAVY, width=w)
def ctext(cx, cy, t, f): d.multiline_text((cx, cy), t, font=f, fill=NAVY, anchor="mm", align="center", spacing=4)
fb, fm, fs = font("Bold", 21), font("Regular", 18), font("Regular", 15)
# flash interne
box(24, 36, 310, 470, BG1); ctext(167, 66, TX["intl"], fb)
box(56, 150, 278, 290, C_RUN); ctext(167, 220, TX["run"], fm)
# flèche
d.line((486, 196, 322, 196), fill=NAVY, width=3); d.polygon([(318, 196), (334, 188), (334, 204)], fill=NAVY)
ctext(400, 102, TX["arrow"], fs)
# flash externe
box(486, 36, 1186, 470, BG2); ctext(836, 66, TX["ext"], fb)
cols = [TX["main"]] + [TX["slot"] % i for i in range(1, 5)]
x = 510; cw, gap = 120, 11
for i, c in enumerate(cols):
    box(x, 108, x + cw, 228, C_MAIN if i == 0 else C_SLOT, r=12); ctext(x + cw / 2, 168, c, fs if i == 0 else fm)
    box(x, 238, x + cw, 318, C_RES, r=12); ctext(x + cw / 2, 278, TX["res"], font("Regular", 13))
    box(x, 328, x + cw, 388, C_CFG, r=12); ctext(x + cw / 2, 358, TX["cfg"], fs)
    x += cw + gap
box(510, 400, 1162, 452, C_SH, r=12); ctext(836, 426, TX["sh"], fs)
im.save(OUT); print(OUT)
