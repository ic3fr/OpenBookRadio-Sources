"""Rend l'écran 128 x 64 d'une application du dépôt fusion-community (champ « screen » d'apps.json, base64)
au format des écrans du livre (768 x 448). Usage : python3 lcd_screen.py apps.json ID OUT.png [--compare REF.png]"""
import sys, json, base64
from PIL import Image
INK, BG, GAP = (42, 33, 63), (229, 224, 236), (220, 214, 227)


def render(b, layout):
    im = Image.new("RGB", (768, 448), BG); px = im.load()
    for y in range(64):
        for x in range(128):
            if layout == "page":
                on = (b[(y // 8) * 128 + x] >> (y % 8)) & 1
            else:
                on = (b[y * 16 + x // 8] >> (7 - x % 8)) & 1
            for dy in range(7):
                for dx in range(6):
                    px[x * 6 + dx, y * 7 + dy] = INK if on else (GAP if (dx < 5 and dy < 6) else BG)
    return im


d = json.load(open(sys.argv[1])); L = d if isinstance(d, list) else d.get("apps", d)
a = [x for x in L if x["id"] == sys.argv[2]][0]
b = base64.b64decode(a["screen"]); print(len(b))
if "--compare" in sys.argv:
    ref = Image.open(sys.argv[sys.argv.index("--compare") + 1]).convert("RGB")
    for lay in ("page", "row"):
        im = render(b, lay); diff = sum(1 for p, q in zip(im.get_flattened_data(), ref.get_flattened_data()) if p != q)
        print(lay, diff)
else:
    render(b, sys.argv[4] if len(sys.argv) > 4 else "page").save(sys.argv[3])
