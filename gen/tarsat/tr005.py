import os, sys
D = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, "..", "..", "imgs")
from PIL import Image, ImageDraw, ImageFont
import sys
im = Image.open(os.path.join(D, "src", "i-005.png")).convert("RGB"); d = ImageDraw.Draw(im)
F = "/usr/share/fonts/truetype/dejavu/"
fb = lambda s: ImageFont.truetype(F + "DejaVuSansCondensed-Bold.ttf", s)
fr = lambda s: ImageFont.truetype(F + "DejaVuSansCondensed.ttf", s)
RED = (230, 0, 0)
# zone du titre et de la légende
d.rectangle((0, 0, 905, 86), fill="white")
d.rectangle((0, 86, 770, 322), fill="white")
d.text((452, 6), "Schéma d'implantation des ensembles et des pièces", font=fb(30), fill="black", anchor="ma")
d.text((452, 44), "de l'antenne satellite TarSat STE", font=fb(30), fill="black", anchor="ma")
def box(x, y, w, title, abbr, lines, boxed=True):
    lh = 16.5
    h = 14 + lh * len(lines) + 6
    if boxed: d.rectangle((x, y, x + w, y + h), outline=RED, width=2)
    tw = d.textlength(abbr + " ", font=fb(14)) + d.textlength(title, font=fb(14))
    d.rectangle((x + 22, y - 9, x + 30 + tw, y + 9), fill="white")
    d.text((x + 26, y), abbr, font=fb(14), fill=RED, anchor="lm")
    d.text((x + 26 + d.textlength(abbr + " ", font=fb(14)), y), title, font=fb(14), fill="black", anchor="lm")
    yy = y + 14
    for l in lines:
        d.text((x + 8, yy), l, font=fr(14), fill="black", anchor="lm"); yy += lh
    return y + h
y = box(18, 96, 350, "", "TÊTE", ["01 Base de la tête", "02 Couvercle de la tête", "03 Boutons de verrouillage des pales",
                                       "04 Paliers lisses des pales", "05 Pales (vibrateurs)"])
d.text((26, y + 11), "06 Tube-boom", font=fr(14), fill="black", anchor="lm")
d.text((26, y + 27), "07 Connecteur d'alimentation", font=fr(14), fill="black", anchor="lm")
box(18, y + 46, 350, "Ensemble de pliage du réflecteur", "RÉFL.", ["08 Rayons du réflecteur", "09 Bague-corps du réflecteur",
                                                                    "10 Écrou du réflecteur", "11 Butée du réflecteur", "12 Supports des rayons"])
y2 = box(388, 92, 370, "Ensemble d'élévation", "ÉLÉV.", ["13 Collier", "14 Corps de l'ensemble d'élévation", "15 Molette de blocage de l'élévation"])
d.text((396, y2 + 11), "16 Pied principal du trépied", font=fr(14), fill="black", anchor="lm")
d.text((396, y2 + 27), "17 Pieds rabattables du trépied", font=fr(14), fill="black", anchor="lm")
y3 = box(388, y2 + 46, 370, "Ensemble de pliage du trépied", "TRÉP.", ["18 Pince à pinces (collet)", "19 Tige de pression", "20 Embout de pression",
                                                                    "21 Rotule de pression", "22 Corps de l'ensemble de pliage"])
d.text((396, y3 + 11), "23 Bouchons des pieds  ·  24 Manchon de pression", font=fr(14), fill="black", anchor="lm")
# abréviations sur le dessin
LAB = [((515, 333, 566, 357), (540, 345), "TÊTE"), ((72, 427, 130, 451), (100, 439), "RÉFL."), ((995, 599, 1094, 624), (1050, 611), "RÉFL."),
       ((205, 778, 250, 801), (227, 789), "ÉLÉV."), ((1055, 713, 1100, 736), (1077, 724), "ÉLÉV."),
       ((182, 808, 250, 833), (216, 820), "TRÉP."), ((1038, 829, 1124, 858), (1081, 844), "TRÉP.")]
for bx, c, t in LAB:
    d.rectangle(bx, fill="white"); d.text(c, t, font=fb(15), fill=RED, anchor="mm")
im.thumbnail((1400, 1400)); im.save(os.path.join(OUT, "man_tarsat_05.jpg"), quality=88)
