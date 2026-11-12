import os, sys
D = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, "..", "..", "imgs")
from PIL import Image, ImageDraw, ImageFont
im = Image.open(os.path.join(D, "src", "i-036.png")).convert("RGB"); W, H = im.size
im = im.resize((W * 2, H * 2), Image.LANCZOS); d = ImageDraw.Draw(im)
F = "/usr/share/fonts/truetype/dejavu/"
f = ImageFont.truetype(F + "DejaVuSansCondensed-Bold.ttf", 15); ft = ImageFont.truetype(F + "DejaVuSansCondensed.ttf", 34)
L = [(260, 13, 340, "Pied principal"), (472, 18, 616, "Pince à pinces [18]"), (482, 42, 616, "Corps de pliage [22]"),
     (483, 66, 616, "Rotule de pression [21]"), (486, 93, 616, "Manchon de pression [24]"), (487, 121, 616, "Tige de pression [19]"),
     (487, 149, 616, "Embout de pression [20]"), (487, 183, 616, "Pied rabattable [17]"), (467, 298, 616, "Ressort [25]")]
for x, y, x2, t in L:
    d.rectangle((x * 2 - 2, y * 2 - 15, x2 * 2, y * 2 + 9), fill="white")
    d.text((x * 2, y * 2 - 3), t, font=f, fill="black", anchor="ls")
d.rectangle((160, 790, W * 2, H * 2), fill="white")
d.text((W + 60, 842), "Ensemble de pliage du trépied intégré", font=ft, fill="black", anchor="ms")
im.thumbnail((1400, 1400)); im.save(os.path.join(OUT, "man_tarsat_36.jpg"), quality=88)
