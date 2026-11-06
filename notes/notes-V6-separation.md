# Livre intégré en trois parties (+ 1 à venir) (décisions du 5/11/2026) — remplace la séparation en plusieurs fichiers de la V6.0

## Décision de l'auteur (5/11)
- **Un seul PDF**, en normal et en Lite : {Lg}OpenBookRadio-V7.0.PDF et {Lg}OpenBookRadioLite-V7.0.PDF. Les annexes et les manuels sont **dedans** (plus de fichiers An, AnMan, ProAn, plus d'édition Man à part).
- **3 + 1 parties** (décision de l'auteur, 5/11, 9 h 16) : 1. Livre, 2. Annexe UV-K1 / UV-K5 V3 (K01–K23), 3. **Annexe Manuels** (M01–M04, avec sa couverture). La **4e partie, Annexe UV-K10 Pro** (P01, source c28.py gardée), rejoindra le lot si des firmwares open source sortent pour cette radio ; en attendant elle n'est pas dans le PDF (dit dans le README, le livre et les « Notes à la future IA »). Quand elle revient : ajouter « @pro c28 » à la fin de la commande (lib.PARTS suit les « @partie »).
- Chaque partie a sa page de titre, sa **numérotation de pages qui repart à 1**, **sa propre version** en bas de page et **sa propre 4e de couverture à la fin**. Le lecteur peut découper le PDF lui-même (tableau « Les parties de ce fichier » dans le sommaire, pages PDF de début et de fin, 4e de couverture comprise).
- Ordre de la partie Livre : introduction, chapitres 1 à 9, chapitre 10 DIY, **rubrique R après le chapitre 10**, Crédits, « Notes à la future IA », 4e de couverture. Puis Annexe UV-K1 / UV-K5 V3 + 4e de couverture, Annexe Manuels + 4e de couverture, Annexe UV-K10 Pro + 4e de couverture.
- Tous les renvois sont cliquables, y compris d'une partie à l'autre.
- Mise à jour : on ne fait monter que la version de la partie qui change.
- Les livrets Overlay et AltFw restent à part (encore en V4.0, à refaire à la V7 avec les numéros K).
- **Langues (règle de l'auteur, 5/11)** : ne générer que la langue demandée. « Fais le projet en anglais » = tout en anglais seulement : En…OpenBookRadio (normal + Lite), les deux livrets En, la liste des modifications (toujours en anglais) et README-OBRadio.txt. Pas de livrets dans les autres langues sans demande.
- **README-OBRadio.txt** : composition du livre (3 parties + la 4e, UV-K10 Pro, à venir), noms de fichiers, découpage, en 13 langues, **anglais en premier** puis français ; copie dans le projet (claude/README-OBRadio.txt). Écrit pour la V7.0.

## ZIP à chaque génération (décision de l'auteur, 5/11)
- **ZIP de distribution** pour la langue demandée : {Lg}OpenBookRadio-V7.0.zip = livre normal + Lite + **EPUB** ({Lg}OpenBookRadio-V7.0.epub), livret Overlay en PDF + **EPUB** ({Lg}BookUVK1-K5V3-Overlay-V7.0.epub), livret AltFw en PDF, EN-listofchange-OBRadio.pdf, README-OBRadio.txt.
- **EPUB** (5/11) : make_epub_overlay.py (EPUB 3 + NCX EPUB 2, XHTML/CSS simples, sans script ni police, couleurs doublées d'un texte) ; validé EPUBCheck 5.1.0 (dl_epc/, `java -jar dl_epc/epubcheck-5.1.0/epubcheck.jar`). Essai envoyé : test/epub/Essai_FrBookUVK1-K5V3-Overlay.epub. Livre principal en EPUB à faire (même méthode, tableaux larges simplifiés). Kindle : via Send to Kindle.
- **ZIP des sources** seulement pour la version française : FrOpenBookRadio-V7.0-Sources.zip (modules guide/*.py, images, outils de construction et de traduction, polices non incluses si elles sont installées par le système).

## Manuels (règles)
- Manuels d'origine des firmwares de la communauté (Sonic, GOGUFW, Apex, Falcon), traduits fidèlement en français ; touches, menus et messages restent en anglais ; le texte d'origine fait foi. Pas F4HWN (fiches K09, K11). Source et version citées, pas les compteurs du dépôt. Pas de niveau. Crédits et licences d'origine ; Falcon : auteur et licence inconnus, à vérifier avant diffusion publique. Le manuel suit la version du firmware du livre (M01 Sonic encore en V72, firmware V75 : à retraduire).

## Livrets (5/11)
- **Livret Overlay** : couverture image de l'auteur (cover_overlay_bg.png, 864 × 1200) avec textes « ANNEXE / OVERLAY APP / Applications UV-K1 · UV-K5 V3 / Installer • Utiliser • Décoder » (scratchpad covers_ov.py, textes traduits par les clés OVC_* dans tr/*.py) ; page 2 = présentation (renvoie à K17–K21b) ; **4e de couverture du livre à la fin** (française pour Fr, anglaise pour les autres langues) avec « ANNEXE · OVERLAY APP · UV-K1 · UV-K5 V3 » en bas à droite. « LIVRE ANNEXE » est dans l'image, en français : demander une image sans texte pour les livrets étrangers. Essai : test/Essai_livret_overlay_fr.pdf (13 pages).
- **Livret AltFw** : **pas de 4e de couverture** (décision de l'auteur). C'est le **suivi de tous les firmwares existants : ce qu'ils font et leur historique** (anciennes versions comprises, retirées du livre à la V7). **Chercher sur le web et l'enrichir à chaque version**. Règle ajoutée à la page « Notes à la future IA ».
- Outils : build_apps.py (Fr, argument 2 = version) et build_tr.py (autres langues) ; lib.DOC = "booklet" ; lib.kind renommé chap_kind (il écrasait la variable kind de build_tr.py).

## À faire à la sortie de la V7 (demande de l'auteur, 5/11)
- **Retirer du livre toutes les anciennes versions de firmware** : ne garder que la version en cours de chaque firmware. Les anciennes versions **alimentent le livret AltFw** (historique).
- Repérés le 5/11 dans les sources : K09 (« depuis la v6.0.0 », version 6.3.0, ligne « V7 en préparation », 48 emplacements en 6.x), K11 (« apparue avec la v6.0.0 », niveaux d'API par version), K03 (tableau, 6.3.0), K14 et M02 (mises à jour depuis 3.3.x, API expérimentales 4 à 9), K16 / csifw (6.3.0), K17–K21 (« v6.3.0 »), M01 (manuel Sonic V72).

## Couvertures du livre (5/11)
- Annexe UV-K1 : **couverture de l'auteur avec les deux radios** (cover_uvk.png, 864 × 1200) ; l'ancienne dans covers/cover_uvk_v1.png. Pleine page + ligne discrète version / licence.
- Annexe Manuels : page de titre provisoire (image Overlay de l'auteur, couleurs d'origine, textes ANNEXE / MANUELS / FIRMWARES, covers_ov.draw_man). **L'auteur génère dans la journée une image avec des liseuses empilées, écran bleu phosphore, mêmes couleurs** (prompt fourni).
- Annexe UV-K10 Pro : image de l'auteur « UVK10 Pro, le guide complet » mise en A4 (cover_pro.png) + texte en bas. Images petites : l'auteur les retravaillera pour la V7.
- Remarques faites à l'auteur : « UVK5-3 » sur l'image au lieu de « UV-K5 V3 » ; image Overlay montre un ordinateur ; UV-K10 Pro pas encore sortie (appareil inventé).

## Essai du 5/11
- test/Essai_livre_integre.pdf (244 pages PDF en 3 parties : Livre 1–164, UV-K 165–208, Manuels 209–244) et Essai_livre_integre_Lite.pdf.
- Versions affichées en essai : « Livre V6.1 essai », « Annexe UV-K1 / UV-K5 V3 V6.1 essai », « Annexe Manuels V6.1 essai », « Annexe UV-K10 Pro V1.0 » (lib.PART_VER).
- La V6.0 en fichiers séparés reste dans v60/ (livrée le 4/11). Sources V6.0 sauvegardées dans guide_v6bak/.

## Vérification des mises à jour du 5/11 (7 h 30)
- **GOGUFW 3.6.0** (4/11) : intégré (K14, tableau K03, manuel M02 + « Nouveautés de la 3.6.0 »).
- Applications overlay : catalogue UV Studio (48 apps) = livre, sauf les jeux (exclus exprès). Scan 406 1.5 (branche v7) intégré (c15). fusion-community : 9 apps, versions identiques au livre.
- Fusion v7 non publiée (dernier tag v6.3.0). Apex / NR7Y : changements non publiés (sidetone 400–900 Hz, WPM jusqu'à 60 en essai). Sans changement : UV Studio 2.4.0, Sonic V75.
- Méthode qui marche : `git ls-remote` et `git clone --bare --filter=blob:none --depth=N` (API GitHub et gh bloqués).

## Numérotation
- R01, R02 ; K01–K23, K21b ; P01 ; DIY01–DIY19 (DIY14 = M5Stack, guide/cm5.py) ; M01–M04.

## Technique
- OBR_DOC=all (défaut) : MAN forcé ; PartMark (build.py) pose STATE["part"] et part_start ; une 4e de couverture est insérée avant chaque « @partie » ; parties book / uvk / man / pro (lib.PART_ORDER, PART_NAME, PART_VER ; part_of : m… → man) ; pages de titre extras.draw_part (uvk, pro) et covers_ov.draw_man (man).
- Commande : `OBR_DOC=all python3 guide/build.py OUT.pdf c1 c2 c3 c4 c5 c17 c19 c21 c6 c7 c8 cnum c9 celec c16 c20 c23 c26 cpaddle cpont c22 @uvk c24 cspectre c14 c15 ck1view @man cman`, puis reduce_pdf.py pour la Lite.
- Liste des modifications : la ligne de la prochaine version devra décrire le fichier unique en 4 parties, ajouter une colonne « Partie » et citer GOGUFW 3.6.0.

## Édition anglaise V6.5 (5/11/2026, demande de l'auteur)
- Traduction par 11 assistants en parallèle dans scratchpad/guide_en/ (brief TRANSLATE_BRIEF.md : glossaire sheet/annex/section, orthographe US sauf « licence », point décimal). Images anglaises : imgs_en_new/ (50 schémas refaits depuis les gen_*_en.py) + imgs_en/ + imgs_en2/bk1080_schema.png, réunies dans imgs_en_all/.
- Livrés (v65en/) : EnOpenBookRadio-V6.5.PDF (237 pages PDF : Livre 1–160, UV-K 161–202, Manuels 203–237), Lite, EPUB du livre (make_epub_book.py, EPUBCheck sans erreur), livrets Overlay (PDF + EPUB, make_epub_overlay_en.py) et AltFw (build_booklets_en.py), EN-listofchange-OBRadio.pdf (ligne V6.5 en haut), README-OBRadio.txt (noms en V6.5), EnOpenBookRadio-V6.5.zip.
- Couvertures : Overlay hors français = image de l'auteur avec textes effacés (cover_overlay_notext.png, inpainting OpenCV) + textes traduits + pastille ; Manuels = liseuses (cover_man_bg.png ; cover_man_notext.png pour les autres langues). La couverture UV-K (cover_uvk.png) garde ses textes français : demander une version sans texte.
- Correction : covers_ov.py ajoutait guide/ en tête du chemin et faisait charger la bibliothèque française ; il l'ajoute maintenant en dernier.
- Le README dit maintenant « le livre existe en français et en anglais ».

## EssentialPrint (décision de l'auteur, 5/11)
- Fichier à imprimer et coller au-dessus du bureau (« laboratoire radio ») : {Lg}OpenBookRadioEssentialPrint-V7.0.PDF, **12 pages** (nombre pair), généré avec la V7, petite page de garde qui renvoie à la fiche d'origine.
- Choix de l'auteur, par fiche (pages relevées dans l'anglais V6.5) : fiche 1 page 1 (frise des ondes + stations de référence), fiche 9 (bandes radioamateur, 3 pages, région 1), fiche 10 (broadcast, 2 pages, région 1), fiche 24 (fréquences d'urgence, 2 pages), fiche 25 (balises de détresse, 1 page), fiche 39 (morse, alphabet, codes Q et CB, préfixes, 3 pages). Page « longueurs d'antenne » (fiche 1) écartée.

- **Règle (5/11)** : tous les PDF, sauf le livre en poids normal, sont générés allégés (reduce_pdf.py) sans « Lite » dans le nom ; seul {Lg}OpenBookRadioLite garde « Lite ». README mis à jour (EssentialPrint + cette règle, 13 langues).

- **Structure figée (décision de l'auteur, 5/11, 16 h 14)** : la structure du livre ne bougera plus. Seuls changeront : les erreurs signalées, les changements de firmwares et les nouvelles applications overlay. L'auteur relit et attend les retours des lecteurs sur la V6.5 avant la V7.

- **Karina v3** (5/11, lien donné par l'auteur : github.com/autumn1rain/karina-v3-k1) : ajouté aux sources du livret AltFw (FR et EN). Base fagci v1.2.1, version 2026.11.02, UV-K5 V3 / UV-K1 / UV-K1(8), manuel et guide d'installation en anglais et en russe, README en 5 langues, site autumn1rain.github.io/karina-v3-k1, Apache 2.0 ; version V1 dans un autre dépôt (karina-v1). build_alt.py : lib.DOC = booklet, version en argument.

- **Falcon a enfin son dépôt** (5/11, lien de l'auteur) : github.com/P-E-lab/Falcon-firmware-UV-K1-K5v3, auteur P-E-lab, **Apache 2.0** (NOTICE : dérivé de Sonic, code F4HWN), version 3.1.1 du 5/11, guide EN 3.1.1 dans docs/. Le problème de droits du manuel M04 est levé. Sources mises à jour (FR et EN) : K03 (tableau), K12 (dépôt, version 3.1.1 + nouveautés, applications Falcon FCatch, FMessage, FMorse, FirstAid, FSurvival…), M04 (auteur, licence). À la V7 : retraduire M04 depuis le guide 3.1.1. Le dépôt contient aussi un dossier « Radio Listening Guide » avec une ancienne version anglaise du guide de l'auteur (v1.3, 26/10) et « Special thanks to iC3 Ri4 for the radio listening guides ».

## Mises à jour du 6/11 (reportées dans les sources FR et EN, rien de généré)
- UV Studio **2.5.0** (retrouve la radio après un flash ; invite « Sélectionner la radio ») : fiche 7 (cuvs.py : version, nouveautés 2.4.0 et 2.5.0, ligne de dépannage), K03 (c24.py).
- Temp 433 **0.4** (c15.py, K21b).
- Livret AltFw (calt.py) : KA52M, applications OURO retirées du pack de Dim0s le 6/11 ; nouvelle partie « Karina en détail » (d'après le manuel anglais 2026.11.02) ; avertissement légal Karina en L02 point 4 (brouilleur SCR, balises automatiques RXTX, randomiseur r) ; nouveau tableau « Historique du suivi » (à compléter à chaque relevé) ; relevé du 6 novembre 2026 (calt.py, build_alt.py, build_booklets_en.py).
- F4HWN branche v7 : réénumération USB au démarrage, contraste LCD par défaut (issue #779) ; pas de sortie v7, rien à changer.
- Essai : livre FR 244 pages, pagination inchangée ; livret AltFw 4 pages. Sauvegardes guide.bak0611 et guide_en.bak0611.
- **6/11, fiche DIY20 « Câble de programmation pour UV-K1 et UV-K5 V3 »** (guide/ccable.py et guide_en/ccable.py, schéma original gen/gen_cable_prog.py → imgs/cable_prog.png et imgs_en_all/cable_prog.png). Plan A : câble USB-C de données (test du port). Plan B : double jack type Kenwood + module USB-série 3,3 V (TXD → manchon 3,5 mm, RXD ← bague 2,5 mm, GND → manchon 2,5 mm ; sources miklor.com et CHIRP CableGuide) ; variante Arduino Uno (RESET à GND, pont diviseur 1 k / 2,2 k, non essayée). Dans le texte, « jack 3,5 mm » et pas « fiche 3,5 mm » (sinon lien automatique vers les fiches 3 et 5). Sommaire, index, « DIY01 à DIY20 » (front FR/EN) et README (13 langues) mis à jour. **Commande de build : `ccable` après `cpont`.** Essai : livre FR 246 pages (DIY20 p. 157-158), EN 240 pages.
- **6/11, DIY18 corrigée** (FR et EN, demande de l'auteur) d'après miklor : MIC → bague du jack 3,5 mm ; PTT = manchon du 3,5 mm relié au manchon du 2,5 mm (collecteur de Q1 au manchon 3,5 mm, masse du montage au manchon 2,5 mm) ; tableau, paragraphe « Brochage » et schéma paddle_audio (gen_paddle.py, gen_paddle_en.py, copié dans imgs_en_all) mis à jour ; renvoi vers DIY20. Pagination inchangée (FR 246, EN 240).
- **6/11, nouvelle couverture de l'annexe UV-K** : image de l'auteur sans texte (cover_uvk.jpg, 1064 × 1478) ; le titre est dessiné par extras.draw_part (FR et EN) : « GUIDE D'ÉCOUTE RADIO · PARTIE 2 », « ANNEXE », « UV-K1 / UV-K5 V3 », filet orange, « Fiches K01 à K23 · … », bande sombre en dégradé derrière ; ligne version / licence en bas. Ancienne image avec texte rangée dans covers/cover_uvk_v2_texte.png. Prête pour les autres langues (il suffit de traduire 3 lignes).
- **6/11, nouvelle couverture de l'annexe Manuels** : image de l'auteur sans texte (liseuses, satellite, planètes, pylône ; cover_man.jpg, 864 × 1200) ; covers_ov.draw_man l'utilise si elle existe (sinon anciennes images cover_man_bg / cover_man_notext) : titre centré en haut sur une bande sombre en dégradé, textes MANFR / MAN_EN inchangés, plus de pictogramme « LIVRE ANNEXE ». Sauvegarde patches/covers_ov.bak0611.
- **6/11 : 4e de couverture sans texte (et sans logos, ou logos à part) à fournir par l'auteur avant la V7** ; elle sera reprise comme les annexes (titre, texte, remerciements dessinés par langue). Image UV-K10 Pro sans texte : plus tard.
- **6/11, bandeaux d'images IA (choix de l'auteur)** : 17 photos IA de l'auteur (originaux dans imgs/ia/src/ et imgs_en_all/ia/src/, recadrages automatiques dans ia/c/) en haut des fiches 2, 5, 10, 11, 12, 17, 24, 25, 29, 31, 32, 34, 39, 7 bis, R02, DIY01, DIY16 (lib.BANNERS : fichier + centre du recadrage). Présentation retenue (style 4, corrigée par l'auteur à 17 h 29 : modèle 1 sans fondu) : bandeau pleine largeur de **40 mm** **collé sous l'en-tête bleu**, séparé par un **filet de la couleur du chapitre de 1,2 mm + 1 point**, sans fondu, légende blanche « Illustration générée par IA » sur l'image (EN « AI-generated illustration ») ; **sur cette page, pas de frise ni de numéro de rubrique** ; les autres pages gardent leur numéro. Styles 1 à 3 gardés dans le code (OBR_BANNER_STYLE) pour mémoire.
- **Bandeaux seulement dans le livre plein poids** (OBR_BANNERS=1) ; jamais dans la Lite, l'EssentialPrint (reste à 12 pages), l'EPUB ni les livrets. La Lite se construit donc à part, sans bandeaux, puis reduce_pdf.py.
- **Fiche allongée par son bandeau** : une zone « Notes personnelles » remplit le bas de sa dernière page (lib.FillNotes, si au moins 32 mm libres). Pour savoir quelles fiches s'allongent, la construction sans bandeaux écrit les pages (OBR_PAGES_OUT=ref.json) et la construction avec bandeaux les lit (OBR_PAGES_REF=ref.json). Fiches concernées le 6/11 : 2, 5, 11, 25, 29, 31, 32.
- **Ordre de construction V7** : 1) `OBR_DOC=all OBR_PAGES_OUT=ref.json python3 build.py Lite-brut.pdf …` puis reduce_pdf.py → Lite (et source de l'EssentialPrint) ; 2) `OBR_DOC=all OBR_BANNERS=1 OBR_PAGES_REF=ref.json python3 build.py OpenBookRadio.pdf …` → plein poids. Essai 6/11 : FR 246 pages sans bandeaux, 251 avec ; EN 240 et 244.
- À refaire par l'auteur : images 2, 5, 10, 11 en paysage (sorties en portrait) ; 24 avec un hélicoptère civil ; 31 station plus réaliste (facultatif). Icônes reçues : ic_ecoute, ic_emission (imgs/ia/, recadrées au carré), emplacement à décider.
