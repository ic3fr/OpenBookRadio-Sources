# Reprendre le travail (Mac, iPhone ou nouvelle séance Claude)

**Règle de l'auteur** : avant de commencer, toujours récupérer la dernière version de ce dépôt (il travaille aussi depuis son iPhone), et la renvoyer à la fin de la séance.

## 1. Préparer la séance
```
git clone https://github.com/ic3fr/openbookradio-sources   # ou : git pull
cd openbookradio-sources
bash tools/setup_paths.sh        # relie l'ancien chemin des scripts au dépôt (obligatoire une fois par séance)
```
Puis lire `notes.md` (décisions et historique, le plus récent en bas) et `notes/notes-V7.md`.

## 2. Générer une version française
```
bash tools/build_release_fr.sh V6.9 SORTIE/
```
Produit : livre plein poids (bandeaux IA), Lite, EssentialPrint, EPUB, livrets Overlay (PDF + EPUB) et AltFw, `EN-listofchange-OBRadio.pdf`, `README-OBRadio.txt`, puis vérifie les liens.
Avant : monter la version dans `guide/lib.py` (PART_VER) et ajouter une ligne en haut de `gen_changes_en.py` (liste des modifications, en anglais).
Ne générer le livre que quand l'auteur le demande.

## 3. Couvertures (jaquettes) dans toutes les langues
```
python3 tools/covers_all.py En V6.9 SORTIE/EnOpenBookRadio-Covers-V6.9.pdf
```
Langues : Fr, En, Es, De, Nl, Cz, Pt, It, Pl, Ru, Ua, Cn, Jp. Textes : `tr/covers_i18n.py` (+ `OVC_*` de `tr/<langue>.py` pour le livret Overlay).
Pages : couverture du livre, annexe UV-K, annexe Manuels, 4e de couverture avec texte, couverture Overlay, 4e des livrets (image seule).

## 4. Traductions du livre (système du 7/11/2026)
Le **français (`guide/`) est la seule source**. Les autres langues sont des fichiers de traduction, phrase par phrase :
- `tr/book/fr.json` : tous les textes du livre (clé = empreinte du texte français, fiche) — refait par `python3 tools/tr_book.py collect` après chaque modification du français.
- `tr/book/<lg>.json` : `{clé: [texte français, traduction]}`. Une phrase française modifiée change de clé : seule elle est à retraduire.
- `tr/book/ui.json` : en-têtes, pieds de page, noms des chapitres, niveaux, par langue.
- Images traduites : `imgs_<lg>/` (anglais : `imgs_en_all/`), même nom de fichier que dans `imgs/` ; sinon l'image française est prise.

Commandes :
```
python3 tools/tr_book.py status                 # avancement par langue
python3 tools/tr_book.py todo es lot_es.json    # textes à traduire (remplir "trad")
python3 tools/tr_book.py merge es lot_es.json   # ranger le lot traduit
python3 tools/tr_book.py build es Es-essai.pdf  # livre en espagnol ; les textes manquants restent en français et sont listés
```
Langues prévues (décision de l'auteur) : d'abord **En, Es, De, Nl, Cz, Pt**, puis **Cn, Jp, Ua, Ru, It**.
Codes internes : en, es, de, nl, cs, pt, zh, ja, uk, ru, it (pl : booklets seulement pour l'instant).

État au 7/11/2026 : anglais repris de l'ancienne copie `guide_en/` à 91 % (fiches nouvelles à traduire : 5 bis, 14 bis, 26 bis, 26 ter, 28 bis, 32 bis, 35 bis, 38 bis, 41 bis, 41 ter, et des morceaux des fiches 1, 7 bis, 30, DIY13, DIY20, K22, M04). Autres langues : 0 %.
`guide_en/` est l'ancienne méthode (copie complète) : ne plus la modifier, elle disparaîtra quand l'anglais sera à 100 % dans `tr/book/en.json`.

Reste à brancher dans le système (textes dessinés directement sur la page, hors `fix()`) : `extras.py` (page d'information), `front.py`, `credits.py`, `csymb.py` (noms des symboles, déjà prévus par langue), `cmodul.py`, `c15.py`, et l'EPUB (`make_epub_book.py`).
