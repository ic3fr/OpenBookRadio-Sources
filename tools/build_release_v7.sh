#!/bin/bash
# Génère tous les fichiers d'une version au format V7 (AIO + quatre tomes Lite), en français ou en anglais.
# Usage : bash tools/build_release_v7.sh V6.98 DOSSIER_DE_SORTIE [--sans-kit] [--lg en|pt|de|nl|cs|es|uk|ru]
# À lancer depuis la racine du dépôt OpenBookRadio-Sources. Le dossier Kit se fait à part (tools/kit_build.py).
# Anglais : textes du livre dans tr/book/en.json (tools/tr_book.py), livrets par build_tr.py, EPUB avec OBR_TR=en.
set -e -o pipefail
VER="$1"; OUT="$2"; shift 2 || true
NOKIT=""; LG=fr
while [ $# -gt 0 ]; do case "$1" in --sans-kit) NOKIT=--sans-kit;; --lg) LG="$2"; shift;; esac; shift; done
[ -z "$VER" ] || [ -z "$OUT" ] && { echo "Usage : bash tools/build_release_v7.sh V6.98 SORTIE [--sans-kit] [--lg en]"; exit 1; }
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
bash "$ROOT/tools/setup_paths.sh" || true
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
MODS="c1 c2 c3 c4 c5 c17 c19 c21 c6 c7 c8 cnum c9 celec c16 c20 c23 c26 cpaddle cpont ccable c22 @uvk c24 cspectre c14 c15 ck1view @man cman"
MODS_T="${MODS/ c15/}"
BOOK="${MODS%% @uvk*}"
TITLE="OpenBookRadio"
case "$LG" in
  fr) L=Fr; TOMEW="tome"; unset OBR_TR;;
  en) L=En; TOMEW="volume"; export OBR_TR=en;;
  pt) L=Pt; TOMEW="tomo"; export OBR_TR=pt;;
  de) L=De; TOMEW="Band"; export OBR_TR=de;;
  nl) L=Nl; TOMEW="deel"; export OBR_TR=nl;;
  cs) L=Cz; TOMEW="díl"; export OBR_TR=cs;;
  es) L=Es; TOMEW="tomo"; export OBR_TR=es;;
  uk) L=Ua; TOMEW="том"; export OBR_TR=uk;;
  ru) L=Ru; TOMEW="том"; export OBR_TR=ru;;
  *) echo "Langue non prise en charge : $LG"; exit 1;;
esac
W="$OUT/_tmp"; mkdir -p "$W"

book() {  # book SORTIE.pdf MODULES… (variables OBR_* passées par l'appelant)
  local out="$1"; shift
  if [ "$LG" != fr ]; then OBR_TR_MODS="$*" python3 tools/tr_book.py build "$LG" "$out" | tail -2 | cut -c1-90
  else OBR_DOC=all python3 guide/build.py "$out" "$@" | tail -1 | cut -c1-70; fi
}

echo "1/9 AIO : référence des pages, puis livre plein poids (bandeaux)"
OBR_PAGES_OUT="$W/ref.json" book "$W/aio_brut.pdf" $MODS
OBR_BANNERS=1 OBR_PAGES_REF="$W/ref.json" book "$OUT/${L}OpenBookRadioAIO-$VER.PDF" $MODS

echo "2/9 Tomes 1, 2 et 4 : fichier en tomes, découpé par partie (signets et liens gardés), puis allégé"
OBR_TOMES=1 book "$W/tomes.pdf" $MODS_T
python3 - "$W/tomes.pdf" "$W" <<'EOF'
import sys
from pypdf import PdfReader, PdfWriter
r = PdfReader(sys.argv[1]); starts = []
for o in r.outline:
    if not isinstance(o, list) and (o.title.startswith(("PARTIE ·", "PART ·", "PARTE ·", "TEIL ·", "DEEL ·", "DÍL ·", "TOMO ·", "ТОМ ·"))):
        starts.append(r.get_destination_page_number(o))
starts = sorted(set(starts)); assert len(starts) == 3, starts
ends = starts[1:] + [len(r.pages)]
for name, a, b in zip(["t1", "t2", "t4"], starts, ends):
    w = PdfWriter(); w.append(r, pages=(a, b), import_outline=True)
    w.write(f"{sys.argv[2]}/{name}.pdf"); print(name, a + 1, "à", b)
EOF
python3 reduce_pdf.py "$W/t1.pdf" "$OUT/${L}OpenBookRadioLiteT1-$VER.PDF"
python3 reduce_pdf.py "$W/t2.pdf" "$OUT/${L}OpenBookRadioLiteUvkT2-$VER.PDF"
python3 reduce_pdf.py "$W/t4.pdf" "$OUT/${L}OpenBookRadioLiteManT4-$VER.PDF"

echo "3/9 Tome 3 : applications overlay (PDF et EPUB)"
if [ "$LG" != fr ]; then python3 build_tr.py "$LG" overlay "$OUT/${L}OpenBookRadioLiteOverlayT3-$VER.PDF" "$VER" | sed -n 1p
else python3 build_apps.py "$OUT/${L}OpenBookRadioLiteOverlayT3-$VER.PDF" "Version $VER" >/dev/null; fi
python3 make_epub_overlay.py "$OUT/${L}OpenBookRadioLiteOverlayT3-$VER.epub" "$VER" >/dev/null

echo "4/9 EPUB (AIO et tomes 1, 2, 4)"
python3 guide/back_v7.py "$W/back.pdf" "$LG" >/dev/null
pdftoppm -f 1 -l 1 -r 110 -png -singlefile "$W/back.pdf" "$W/back"
pdftoppm -f 1 -l 1 -r 110 -png -singlefile "$W/aio_brut.pdf" "$W/c_aio"
python3 make_epub_book.py guide "$OUT/${L}OpenBookRadioAIO-$VER.epub" "$LG" "$VER" "$TITLE" "$W/c_aio.png" "$W/back.png" "$MODS" | tail -1
for t in t1 t2 t4; do pdftoppm -f 1 -l 1 -r 110 -png -singlefile "$W/$t.pdf" "$W/c_$t"; done
OBR_TOMES=1 python3 make_epub_book.py guide "$OUT/${L}OpenBookRadioLiteT1-$VER.epub" "$LG" "$VER" "$TITLE · $TOMEW 1" "$W/c_t1.png" "$W/back.png" "$BOOK" | tail -1
OBR_TOMES=1 OBR_EPUB_PART=uvk python3 make_epub_book.py guide "$OUT/${L}OpenBookRadioLiteUvkT2-$VER.epub" "$LG" "$VER" "$TITLE · $TOMEW 2" "$W/c_t2.png" "$W/back.png" "@uvk c24 cspectre c14 ck1view" | tail -1
OBR_TOMES=1 OBR_EPUB_PART=man python3 make_epub_book.py guide "$OUT/${L}OpenBookRadioLiteManT4-$VER.epub" "$LG" "$VER" "$TITLE · $TOMEW 4" "$W/c_t4.png" "$W/back.png" "@man cman" | tail -1

echo "5/9 EssentialPrint"
python3 tools/essential_print.py "$OUT/${L}OpenBookRadioLiteT1-$VER.PDF" "$OUT/${L}OpenBookRadioEssentialPrint-$VER.PDF" "$VER" "$LG"

echo "6/9 Poster A3 et livret AltFw"
python3 tools/poster_a3.py "$OUT/${L}OpenBookRadioPosterA3-$VER.PDF" "$LG" "$VER" >/dev/null
if [ "$LG" != fr ]; then python3 build_tr.py "$LG" alt "$OUT/${L}BookUVK1-K5V3-AltFw-$VER.PDF" "$VER" | sed -n 1p
else python3 build_alt.py "$OUT/${L}BookUVK1-K5V3-AltFw-$VER.PDF" "Version $VER" >/dev/null; fi
python3 tools/channels_annex.py "$OUT/${L}OpenBookRadioChannels-$VER.PDF" "$VER" "$LG" >/dev/null

echo "7/9 Liste des modifications et README"
python3 gen_changes_en.py >/dev/null && mv EN-listofchange-OBRadio.pdf "$OUT/"
python3 tools/make_readme.py "$VER" "$OUT/README-OBRadio.txt" $L $NOKIT

echo "8/9 Vérification des liens"
for f in AIO LiteT1 LiteUvkT2 LiteManT4; do echo "· $f"; python3 tools/check_links.py "$OUT/${L}OpenBookRadio$f-$VER.PDF" 2>&1 | tail -1 | sed 's/.*: //' || true; done

echo "9/9 Nettoyage"
rm -rf "$W"
ls -la "$OUT"
