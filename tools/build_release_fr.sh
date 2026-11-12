#!/bin/bash
# Génère tous les fichiers d'une version française du livre.
# Usage : bash tools/build_release_fr.sh V6.9 DOSSIER_DE_SORTIE
# À lancer depuis la racine du dépôt OpenBookRadio-Sources.
set -e -o pipefail
VER="$1"; OUT="$2"
[ -z "$VER" ] || [ -z "$OUT" ] && { echo "Usage : bash tools/build_release_fr.sh V6.9 SORTIE"; exit 1; }
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
bash "$ROOT/tools/setup_paths.sh"          # chemins historiques des scripts
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
MODS="c1 c2 c3 c4 c5 c17 c19 c21 c6 c7 c8 cnum c9 celec c16 c20 c23 c26 cpaddle cpont ccable c22 @uvk c24 cspectre c14 c15 ck1view @man cman"
L=Fr

echo "1/8 Livre sans bandeaux (base de la Lite)"
OBR_DOC=all OBR_PAGES_OUT="$OUT/ref.json" python3 guide/build.py "$OUT/brut.pdf" $MODS | tail -1 | cut -c1-60
echo "2/8 Lite"
python3 reduce_pdf.py "$OUT/brut.pdf" "$OUT/${L}OpenBookRadioLite-$VER.PDF"
echo "3/8 Livre plein poids (bandeaux IA)"
OBR_DOC=all OBR_BANNERS=1 OBR_PAGES_REF="$OUT/ref.json" python3 guide/build.py "$OUT/${L}OpenBookRadioAIO-$VER.PDF" $MODS | tail -1 | cut -c1-60
echo "4/8 EssentialPrint"
python3 tools/essential_print.py "$OUT/${L}OpenBookRadioLite-$VER.PDF" "$OUT/${L}OpenBookRadioEssentialPrint-$VER.PDF" "$VER"
echo "5/8 EPUB du livre"
pdftoppm -f 1 -l 1 -r 110 -png -singlefile "$OUT/brut.pdf" "$OUT/epub_cover"
python3 guide/back_v7.py "$OUT/back.pdf" fr >/dev/null
pdftoppm -f 1 -l 1 -r 110 -png -singlefile "$OUT/back.pdf" "$OUT/epub_back"
python3 make_epub_book.py guide "$OUT/${L}OpenBookRadioAIO-$VER.epub" fr "$VER" "OpenBookRadio" "$OUT/epub_cover.png" "$OUT/epub_back.png" "$MODS"
echo "6/8 Livrets Overlay et AltFw"
python3 build_apps.py "$OUT/${L}BookUVK1-K5V3-Overlay-$VER.PDF" "Version $VER" >/dev/null
python3 make_epub_overlay.py "$OUT/${L}BookUVK1-K5V3-Overlay-$VER.epub" "$VER" >/dev/null
python3 build_alt.py "$OUT/${L}BookUVK1-K5V3-AltFw-$VER.PDF" "Version $VER" >/dev/null
echo "7/8 Liste des modifications et README"
python3 gen_changes_en.py >/dev/null && mv EN-listofchange-OBRadio.pdf "$OUT/"
sed "s/-V7\.0\./-$VER./g; s/-V7\.0-/-$VER-/g; s/V7\.0 = the version/$VER = the version/" notes/README-OBRadio-V6.txt > "$OUT/README-OBRadio.txt"
echo "8/8 Vérification des liens"
python3 tools/check_links.py "$OUT/${L}OpenBookRadioAIO-$VER.PDF" 2>&1 | tail -2 || true
rm -f "$OUT/brut.pdf" "$OUT/back.pdf" "$OUT/epub_cover.png" "$OUT/epub_back.png" "$OUT/ref.json"
ls -la "$OUT"
