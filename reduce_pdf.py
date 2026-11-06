# -*- coding: utf-8 -*-
"""Version réduite d'un livre OpenBookRadio : retire l'ASCII85, recompresse en Flate niveau 9,
et passe en JPEG (qualité 85) les grandes photos RGB sans transparence. Usage : python3 reduce_pdf.py entree.pdf sortie.pdf"""
import sys, io, zlib, pikepdf
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
pdf = pikepdf.open(src)
for o in pdf.objects:
    if isinstance(o, pikepdf.Stream) and o.get("/Subtype") == "/Image":
        flt = o.get("/Filter"); flt = [str(f) for f in (flt if isinstance(flt, pikepdf.Array) else [flt] if flt else [])]
        if "/DCTDecode" in flt:  # image déjà en JPEG (couvertures .jpg, bandeaux) : on garde le JPEG, on retire seulement l'ASCII85
            jpg = o.read_raw_bytes()
            if flt[0] == "/ASCII85Decode":
                jpg = __import__("base64").a85decode(jpg.strip(), adobe=jpg.strip().startswith(b"<~") or jpg.strip().endswith(b"~>"))
            o.write(jpg, filter=pikepdf.Name.DCTDecode)
            continue
        raw = o.read_bytes(); w, h = int(o.Width), int(o.Height)
        if str(o.get("/ColorSpace")) == "/DeviceRGB" and "/SMask" not in o and w * h >= 700_000 and len(o.read_raw_bytes()) > 900_000:
            b = io.BytesIO(); Image.frombytes("RGB", (w, h), raw).save(b, "JPEG", quality=85)
            o.write(b.getvalue(), filter=pikepdf.Name.DCTDecode)
        else:
            o.write(zlib.compress(raw, 9), filter=pikepdf.Name.FlateDecode)
pdf.save(dst, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
print("ok", dst)
