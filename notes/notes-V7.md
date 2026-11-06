# Notes pour la V7.0 du livre (sortie de Fusion v7)

**Décision du 4/11 : la version du livre s'aligne sur Fusion.** La prochaine édition stable sera la **V7.0**, à la sortie de Fusion 7.0. Ensuite, peu de mises à jour, surtout des ajouts d'applications overlay. L'auteur fait une relecture de la V5.0 ; **prochaine génération : V7**.

**4/11, 11 h 26 : V5.0 générée à la demande de l'auteur** (édition intermédiaire avant la V7.0) : FrOpenBookRadioLite-V5.0.PDF (201 pages, 12 Mo) livré, avec EN-listofchange-OBRadio.pdf (ligne V5.0 en haut). La version normale FrOpenBookRadio-V5.0.PDF est faite (scratchpad v50/) mais n'a pas été demandée ; pas d'édition Man ni de livrets en V5.0. Le sommaire cite désormais « FrBookUVK-AltFw (même version que le livre) ». Vérifications du 4/11 : UV Studio 2.4.0, F4HWN 6.3.0 (v7 toujours dans la branche de travail), GOGUFW 3.3.5, Apex 1.4, fusion-community inchangé depuis le 3/11, **Sonic passé en V75** (fiches A03, A13, tableaux de touches mis à jour).

**4/11, après la V5.0 (dans les sources, pas encore dans un livre généré)** :
- Page « Notes à la future IA » : partie « 6. Signer ton travail » **supprimée** (pas indispensable, selon l'auteur) ; ligne Langues : livrets **au minimum en français, anglais et espagnol** (règle de l'auteur) ; phrase anglaise du début raccourcie ; « Bonne écoute, et 73 ! » gardé en fin de page.
- Crédits, tableau « Projets et logiciels » : **dernière ligne** « Documentation du guide (rédigée à l'aide d'une IA) : Aymeric (ic3ric4) » (à la fin, pas au début : demande de l'auteur).

## À rappeler à l'auteur
- **Livrets en espéranto** : idée validée par l'auteur (« rappelle-le moi »), à faire à la V7 avec les autres livrets.
- **Version EPUB** pour liseuse (l'auteur en a une) : **à prévoir** (décision du 4/11). Format « recomposable », noir et blanc lisible (pastilles et cadres de couleur doublés d'un mot ou d'un symbole), tableaux larges à simplifier, écrans et schémas en images, liens entre fiches gardés. Demander à l'auteur le modèle de sa liseuse (Kobo, Kindle, PocketBook…) avant de commencer.
- **Version en braille** : faisable (voir plus bas) ; **pas d'essai pour le moment** (décision du 4/11).
- **Distribution gratuite** (question du 4/11) : conseillé GitHub (dépôt OpenBookRadio, Releases) comme maison principale, Internet Archive comme copie durable, Zenodo possible (DOI) ; annonces r/Quansheng, discussions GitHub F4HWN, 4PDA, REF (Radio-REF, radio-clubs) ; prévenir F4HWN. Wikibooks et Wikimedia Commons refusent la clause NC. EPUB gratuit possible chez Kobo et Google Play Livres, pas permanent chez Amazon. **Avant diffusion publique : vérification complète des droits** (édition Man, guide Falcon sans auteur ni licence connus, logos d'applications, images des projets), proposée pour la V7.

## Séparation du livre (validée par l'auteur le 4/11, à faire après la V7 et la sortie de l'UV-K10 Pro)
- **Livre principal** (socle stable), dans cet ordre : introduction (notice, licence, « Respecter la loi », « Comment lire une fiche »…) ; **rubrique R « Réglementation et émission »** = ex-annexe A00, juste après l'introduction : **R01** (ex-A00a Émettre : licences, bandes libres et procédures), **R02** (ex-A00b Plan de communication de crise PACE) ; chapitres 1 à 9 ; **chapitre 10 « DIY »** = ex-annexe A3, fiches numérotées **DIY01, DIY02…** (ex-A25 à A42, même ordre ; choix de l'auteur, plutôt que 50 à 67) ; Crédits ; « Notes à la future IA ». La règle « DIY toujours la dernière des annexes » devient « **DIY = dernier chapitre du livre** ».
- **M5Stack (ex-A22)** : validé, **coupé en deux** — partie générale (ce qu'est M5Stack, Cardputer, Tab5, Grove, flashage ESP32 avec ESP Launchpad, module GPS) dans le chapitre DIY, juste après la radio ESP32 (ex-A37) ; partie K1Viewer (liaison à l'UV-K, touches, position GPS vers la radio, Fusion v7) dans l'annexe UV-K, avec renvoi. Le DIY passe de 18 à 19 fiches.
- **Annexe UV-K1 / UV-K5 V3** (ex-annexe A1, ~38 pages : firmwares, multiboot, Fusion, Labs, menu, applications overlay, Si4732, Bluetooth, K1Viewer ; détail des fiches 6, 7 et 7 bis ; rubrique M et édition Man ; livrets Overlay et AltFw) + **annexe UV-K10 Pro** (ex-annexe A2).
- **Règles de l'auteur** : **garder toutes les références aux annexes dans le livre, même non cliquables** (par ex. « voir l'annexe UV-K, fiche K11 ») ; **le livre se lit seul, sans les annexes** ; **les annexes ne se lisent pas sans le livre** (elles renvoient au livre pour les notions, les bandes, la loi, les modes, sans les répéter) : le livre reste indispensable. Chaque annexe : petite page d'entrée « complète le livre OpenBookRadio, version X ».
- Travail prévu : renumérotation automatique (R01–R02, DIY01…, renvois) ; adapter lib._NUM et les liens pour les préfixes R et DIY ; ~50 renvois des chapitres vers l'annexe A1 et ~150 phrases avec des touches UV-K à réécrire (phrase générale dans le livre, manipulation exacte et renvoi dans l'annexe) ; numérotation propre à chaque annexe (K01…, P01… proposés, non validés) ; versions : livre stable, annexe UV-K suit Fusion, annexe UV-K10 Pro sa propre série ; liste des modifications unique, avec une colonne « fichier » ; couvertures, sommaires, index et niveaux par fichier ; mise à jour de la page « Notes à la future IA » et des livrets traduits.

### Noms de fichiers (validés par l'auteur le 4/11)
- **Livre principal** : FrOpenBookRadio-V7.0.PDF (poids normal) et FrOpenBookRadioLite-V7.0.PDF ; FrOpenBookRadio-V7.0.epub (à prévoir). **Seul le livre principal garde une version à poids normal.** FrOpenBookRadioMan disparaît (manuels dans l'annexe UV-K).
- **Annexes : uniquement en fichier allégé** (réduites avec reduce_pdf.py), donc **sans « Lite » dans le nom** ; « An » collé avant le tiret de la version, « K5V3 » pour éviter toute confusion avec l'UV-K5 V1 :
  - FrBookUVK1-K5V3An-V7.0.PDF
  - FrBookUVK1-K5V3AnMan-V7.0.PDF (avec les manuels, rubrique M)
  - FrBookUVK10ProAn-V1.0.PDF
- **Livrets** : « K5V3 » aussi dans leur nom : {Lg}BookUVK1-K5V3-Overlay-V7.0.PDF et {Lg}BookUVK1-K5V3-AltFw-V7.0.PDF (Fr, En, Es au minimum + De, Pl, It, Pt, Nl, Cz, Ua, Ru, Cn, Jp, Eo). Ils restent en fichier allégé.
- **Liste des modifications** : EN-listofchange-OBRadio.pdf, une seule pour tous les fichiers, colonne « fichier ».
- Si le livre n'est pas encore séparé à la V7, garder les noms actuels (FrOpenBookRadio, Lite, Man) ; les livrets pourront déjà prendre le nom « BookUVK1-K5V3 » (à confirmer à ce moment).

Relevé le 3 novembre 2026 dans la branche publique `feature_update_v7` du dépôt github.com/armel/uv-k1-k5v3-firmware-custom (470 commits, mise à jour le 3/11 à 0 h 25). Le code publié sur `main` et le tag le plus récent restent en v6.3.0. Vérifié de nouveau le 4/11 : rien de neuf.

## Contenu entré dans la V5.0 (4/11)
- Fiches A10 Menu (d'après le manuel v6 et la branche v7), A22 M5Stack / K1Viewer, ChannelBook, mises à jour Fusion, Labs, A03, UV Studio : à vérifier et compléter à la publication de la V7.
- Fiches 37 POCSAG, 38 voix numérique, stations radiofax JMH / NMG / NOJ.
- A06 Si4732 refaite (tutoriel IOTCU), A16 firmware F4HWN Si4732 (IOTCU), A23 module Bluetooth.
- Couverture « UV-K » et paragraphe de présentation.
- Applications de la communauté FLEX RX 0.1, Horus RX 0.3, MESSENGER 1.6, NOISE FIND 1.7 ; Temp 433 0.3.
- Falcon n'a pas de dépôt GitHub (confirmé par l'auteur du livre) ; fiches A03, A12 et M04 : « pas de dépôt GitHub public, diffusé directement par l'auteur ».
- Page « Notes à la future IA » (guide/cfutur.py, 1 page) après les Crédits, avant la 4e de couverture.
- Données QRPedia : fiche 9 (ligne JS8, PSK31 corrigé, FT4 160 m retiré, WSPR 6 m R2/R3, variantes hors région 1, repères 2 m, sources) ; fiche 26 (renvoi, FT8 2 m) ; fiche 39 (fréquences QRP CW).
- Fiche **A42 Pont de mesure du ROS** (guide/cpont.py, schéma original imgs/pont_ros.png par gen/gen_pont_ros.py) ; A36 « Améliorer la voie ondes courtes » ; fiche 46 tableau LM317 ; rien de protégé repris de QRPedia / EMRFD. **Commande de build : `cpont` après `cpaddle`.**
- Fiche **7 bis « Le kit hors ligne »** (guide/ckit.py, appelée à la fin de cuvs.py, clé 7bis).
- **Badge de niveau** (guide/levels.py, répartition laissée au jugement de Claude ; draw_page dans lib.py ; pastilles dans le sommaire ; explication dans « Comment lire une fiche »). À traduire dans build_tr.py (« Niveau … ») avant de régénérer les livrets.
- Commande complète : `python3 guide/build.py OUT.pdf c1 c2 c3 c4 c5 c17 c19 c21 c6 c7 c8 cnum c9 celec c22 c24 cspectre c14 c15 ck1view c28 c16 c20 c23 c26 cpaddle cpont cman`, puis reduce_pdf.py pour la Lite.

## Décisions à attendre
- Braille : outil libre **liblouis** (dépôt GitHub accessible, tables françaises fr-bfu-comp6 intégral, fr-bfu-g2 abrégé ; à compiler, pas de paquet pip/apt ici). Sortie BRF (embosseuse, plage braille) ; il faut un texte linéarisé (tableaux en listes, images et écrans décrits). Volume braille environ 3 à 4 fois le papier : commencer par un extrait. La version EPUB servira aussi de base accessible (lecteur d'écran).

## Sources à garder
- Fréquences QRP : qrpedia.com/reference/qrp-frequencies.html (QRPedia, NT7S, © 2026, pas de licence ; sources : QRP ARCI, Flying Pigs QRP Club, WSJT-X, JS8Call, liste ARAC/IARU). Citée fiches 9, 26, 39 et page « Notes à la future IA ».
- Bibliothèque de montages qrpedia.com/circuits (tirés d'EMRFD, ARRL ; © 2026) : seulement citée « pour aller plus loin » dans A36 et A42.
- UV Studio hors ligne : README du dossier uvstudio, dépôt github.com/armel/armel.github.io (Apache 2.0).

## Livrets UVK (4/11)
- Deux livrets : {Lg}BookUVK-Overlay-V4.0.PDF (fiches A17 à A21b) et {Lg}BookUVK-AltFw-V4.0.PDF (firmwares alternatifs, L01–L02). Version alignée sur les livres (encore en V4.0 ; à régénérer en même version que le livre quand l'auteur le demande). Futur nom : {Lg}BookUVK1-K5V3-Overlay / -AltFw (voir « Noms de fichiers »).
- **Règle de l'auteur : au minimum en français, anglais et espagnol.**
- Faits en 13 langues : Fr, En, Es, De, Pl, It, Pt (portugais européen), Nl, Cz (tchèque), Ua (ukrainien), Ru (russe), Cn (chinois simplifié), Jp (japonais). Préfixes Cz, Ua, Cn, Jp = codes pays (choix de l'auteur pour Cz et Ua). Ukrainien et russe faits tous les deux, pour ne froisser personne. Le livre complet reste en français ; les couvertures traduites le disent (« édition française »).
- Chinois et japonais : polices WenQuanYi Zen Hei et IPA P Gothic, sans gras ; coupure de ligne CJK.
- À ajouter : **espéranto** (validé, à rappeler). Autres proposées : turc, indonésien, coréen (en priorité), arabe (écriture de droite à gauche), hindi, portugais du Brésil ; roumain, hongrois, grec, langues nordiques, slovaque, slovène, croate / serbe, bulgare, baltes ; vietnamien, thaï, chinois traditionnel, persan.
- Les livrets ne figurent pas dans la liste des modifications (décision de l'auteur, 4/11).
- Traductions dans des dictionnaires par langue (scratchpad tr/<code>.py : en es de pl it pt nl cs uk ru zh ja, indexés sur tr/fr_strings.json, construits par build_tr.py ; noms de sortie cs→Cz, uk→Ua, zh→Cn, ja→Jp) ; toute phrase française changée ou ajoutée dans c15.py ou calt.py doit être retraduite dans les 12 langues.

## API des applications overlay : niveau 4 (ABI 1)
- `mr` : lecture des canaux mémoire (fréquence, nom de 10 caractères, liste de scan), nom des 24 listes de scan, sélection d'une mémoire appliquée à la sortie de l'app (1024 mémoires).
- `tx_power` : puissance d'émission des émissions de l'app (niveau 0 USER à 7 HIGH).
- `gps_position` : position GPS fournie par un hôte K1Viewer connecté (M5Stack).
- Les niveaux 1 à 3 restent valables. UV Studio et fusion-community demandent déjà le niveau 4.

## Livret « firmwares alternatifs » (idée de l'auteur, à lui rappeler)
- Forme voulue : **une liste des firmwares, avec ce qu'ils font, et deux colonnes oui / non : compatible multiboot, compatible Fusion (applications)**, pour éviter les bêtises.
- À y mettre : N7SIX, Karina v3 (github.com/autumn1rain/karina-v3-k1, base fagci v1.2.1, Apache 2.0, manuel PDF anglais / russe à récupérer), KA50, KA52, KA52M, PrepperRadio (chiffrement : rappeler la loi), BD1AHN (3 VFO), Delta, E25WOP, F4HWN 8K de busybin (conflit possible avec l'API 4 officielle), Calypso, HAWK, Matoz. Source de départ : github.com/Dim0s/quansheng-UV-K5v3-K1-firmware-pack (relevé le 4/11).
- **IJV : exclu** (décision de l'auteur : pas open source et payant).

## Autres idées gardées
- Vérification des fiches de base encore marquées « de mémoire, à vérifier » (9, 10, 39, 26…) avant la V7 : proposée, non lancée.
- Parcours « fiches essentielles à imprimer d'abord » : proposé.

## À faire à la V7
- Vérifier sur la version publiée tout ce qui vient de la branche (menu, API 4, 64 emplacements, applications, K1Viewer) et retirer les mentions « à confirmer ».
- Vérifier UV Studio, les firmwares et les applications (règle permanente).
- VERSION du livre : « Version V7.0 · (mois de sortie) ». Ligne V7.0 en haut de la liste des modifications.
- Livrer : FrOpenBookRadio-V7.0.PDF, FrOpenBookRadioLite-V7.0.PDF, FrOpenBookRadioMan-V7.0.PDF (tant que le livre n'est pas séparé), EN-listofchange-OBRadio.pdf, et les livrets UVK (au minimum Fr, En, Es ; 13 langues à ce jour, plus l'espéranto). EPUB : à prévoir (voir « À rappeler »).
- Corrections du livre entre deux versions de Fusion : proposé V7.0-2, V7.0-3… (à confirmer par l'auteur le moment venu).
- Manques encore ouverts : auteur et licence du guide Falcon ; points 10 (version SigID) et 11 (Si4732 de l'UV-K10 Pro) de la relecture ; touches de CW Mem, CW QSO Auto, Scan 406, Sonde MRZ ; noms des crédits ; firmware « ReFleX » (annoncé par MESSENGER et NOISE FIND) non identifié.
