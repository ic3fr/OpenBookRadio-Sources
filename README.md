# OpenBookRadio, sources (privé)

Dossier de travail du livre « Guide d'écoute radio » / *Radio Listening Guide* (OpenBookRadio), état du 6 novembre 2026 (sources V7 en préparation).
Licence du livre : CC BY-NC-SA 4.0, gratuit, ne pas vendre.

Ce dépôt ne contient **ni les PDF, ni les EPUB, ni les ZIP générés, ni les sauvegardes .bak**.

## Contenu
- `guide/` : sources françaises (reportlab Platypus). `guide/build.py` construit le livre en 3 parties.
- `guide_en/` : sources anglaises (même structure ; manuels en `cman_base.py`, `cman_a.py`, `cman_b.py`).
- `imgs/` : images et schémas français ; `imgs_en_all/` : jeu complet pour l'anglais.
- `covers/` : anciennes couvertures et essais ; à la racine, les images de couverture utilisées (`cover_uvk.jpg`, `cover_man.jpg`, `cover_img*.png`, `back_img*.png`, `cover_overlay_*.png`, `cover_pro.png`…).
- `gen/` et `gen_*.py` (racine) : générateurs des schémas originaux (matplotlib).
- `tr/` : dictionnaires de traduction des livrets (12 langues).
- `patches/` : scripts de mise à jour et copies d'avant-modification.
- Outils : `reduce_pdf.py` (allègement), `make_epub_book.py`, `make_epub_overlay.py`, `make_epub_overlay_en.py`, `build_tr.py`, `build_alt.py`, `build_apps.py`, `build_booklets_en.py`, `gen_changes_en.py`, `covers_ov.py`, `flags.py`.
- `notes/` : notes de décisions (`notes-V6-separation.md`, `notes-V7.md`), prompts des images IA, README de distribution en 13 langues.

## Construire le livre (français)
```
cd guide
M="c1 c2 c3 c4 c5 c17 c19 c21 c6 c7 c8 cnum c9 celec c16 c20 c23 c26 cpaddle cpont ccable c22 @uvk c24 cspectre c14 c15 ck1view @man cman"
# 1) sans bandeaux d'images (source de la Lite et de l'EssentialPrint), relève les pages des fiches
OBR_DOC=all OBR_PAGES_OUT=ref.json python3 build.py Lite-brut.pdf $M
python3 ../reduce_pdf.py Lite-brut.pdf OpenBookRadioLite.pdf
# 2) livre plein poids, avec les bandeaux d'images IA et les zones de notes des fiches allongées
OBR_DOC=all OBR_BANNERS=1 OBR_PAGES_REF=ref.json python3 build.py OpenBookRadio.pdf $M
```
Même commande dans `guide_en/` pour l'anglais. Ajouter `@pro c28` quand l'annexe UV-K10 Pro reviendra.

**Attention** : plusieurs scripts contiennent encore le chemin absolu du dossier de travail d'origine
(`/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad/`, variable `SCR` ou `sys.path`).
Pour construire ailleurs, remplace ce chemin par celui de ton clone (par exemple avec `grep -rl` puis `sed`).
Dépendances : Python 3, reportlab, Pillow, pikepdf, matplotlib, opencv-python (inpainting), polices DejaVu.
