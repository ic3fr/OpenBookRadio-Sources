import os, sys
D = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, "..", "..", "imgs")
from PIL import Image, ImageDraw, ImageFont
im = Image.open(os.path.join(D, "src", "i-002.png")).convert("RGB"); d = ImageDraw.Draw(im)
F = "/usr/share/fonts/truetype/dejavu/"
fb = lambda s: ImageFont.truetype(F + "DejaVuSansCondensed-Bold.ttf", s)
fr = lambda s: ImageFont.truetype(F + "DejaVuSansCondensed.ttf", s)
fs = lambda s: ImageFont.truetype(F + "DejaVuSerifCondensed-Bold.ttf", s)
W = "white"
def rot(text, font, center, angle, wipe):
    tw = int(ImageDraw.Draw(im).textlength(text, font=font)) + 8; th = font.size + 10
    t = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); ImageDraw.Draw(t).text((4, 3), text, font=font, fill="black")
    t = t.rotate(angle, expand=True, resample=Image.BICUBIC)
    if wipe:
        w2 = Image.new("RGBA", (wipe[0], wipe[1]), (255, 255, 255, 255)).rotate(angle, expand=True)
        im.paste(w2, (center[0] - w2.width // 2, center[1] - w2.height // 2), w2)
    im.paste(t, (center[0] - t.width // 2, center[1] - t.height // 2), t)
# 1 sens de rotation
d.rectangle((739, 28, 856, 64), fill=W, outline=(80, 160, 230)); d.text((797, 37), "sens de rotation", font=fr(13), fill=(40, 120, 200), anchor="mm"); d.text((797, 54), "de la phase", font=fr(13), fill=(40, 120, 200), anchor="mm")
# 2 titre + logo
d.rectangle((880, 4, 1225, 44), fill=W); d.text((1052, 24), "ANTENNE SATCOM UHF : COTES", font=fb(26), fill="black", anchor="mm")
d.rectangle((1100, 38, 1180, 104), fill=W)
# 3, 4
d.rectangle((24, 142, 384, 168), fill=W); d.text((28, 155), "transformateur de déphasage et d'adaptation", font=fr(17), fill="black", anchor="lm")
d.rectangle((22, 175, 356, 201), fill=W); d.text((25, 188), "Ky : coefficient de raccourcissement du câble", font=fs(16), fill="black", anchor="lm")
# 5
d.rectangle((1160, 140, 1360, 186), fill=W); d.text((1258, 164), "Vibrateurs", font=fr(30), fill="black", anchor="mm")
# 6 diagonale DR
rot("longueur totale, mm", fs(16), (104, 352), 46, (175, 26))
# 7 verticale DV
rot("longueur totale, mm", fs(16), (426, 480), -90, (165, 24))
# 8
d.rectangle((70, 800, 365, 840), fill=W); d.text((76, 820), "Rayons du réflecteur", font=fr(30), fill="black", anchor="lm")
# 9 en-têtes du tableau
d.rectangle((511, 790, 573, 808), fill=W); d.text((542, 799), "fréq.", font=fb(12), fill="black", anchor="mm")
d.rectangle((511, 812, 573, 836), fill=W); d.text((542, 824), "MHz", font=fr(15), fill="black", anchor="mm")
d.rectangle((578, 789, 767, 806), fill=W); d.text((672, 797), "Transformateur, mm", font=fb(13), fill="black", anchor="mm")
d.rectangle((772, 789, 1021, 806), fill=W); d.text((896, 797), "Antenne, mm", font=fb(13), fill="black", anchor="mm")
# 11 tampon BEG retiré
d.rectangle((930, 625, 1135, 787), fill=W); d.rectangle((1023, 787, 1135, 822), fill=W); d.rectangle((940, 770, 1023, 787), fill=W); d.line((772, 788, 1022, 788), fill="black", width=1); d.rectangle((975, 790, 1020, 806), fill=W); d.rectangle((988, 807, 1030, 816), fill=W); d.line((960, 806, 1022, 806), fill="black", width=1); d.line((1022, 788, 1022, 830), fill="black", width=1); d.line((1022, 788, 1022, 808), fill="black", width=1)
d.text((1030, 760), "conçu par l'équipe BEG", font=fr(13), fill=(40, 40, 140), anchor="mm")
# 10 note
d.rectangle((440, 1058, 1075, 1110), fill=W)
d.text((757, 1072), "* ces dimensions doivent être multipliées par Ky (coefficient de raccourcissement),", font=fs(14), fill=(200, 0, 0), anchor="mm")
d.text((757, 1094), "propre à chaque type de câble ; en moyenne de 0,8 à 0,6", font=fs(14), fill=(200, 0, 0), anchor="mm")
im.thumbnail((1400, 1400)); im.save(os.path.join(OUT, "man_tarsat_02.jpg"), quality=88)
