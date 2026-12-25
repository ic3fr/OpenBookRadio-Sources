# -*- coding: utf-8 -*-
"""M04 : guide utilisateur Falcon 4K v4.1.0, version française d'origine (docs/Falcon_v4.1.0_User_Guide_FR.pdf du dépôt
github.com/P-E-lab/Falcon-firmware-UV-K1-K5v3, Apache 2.0), repris en entier (14 pages), mis en page pour le livre.
Seule coupe : le jeu FSnake (règle du livre : pas de jeux). L'édition anglaise reprend le guide anglais officiel."""
from lib import *
from reportlab.platypus import CondPageBreak

CH = 13


def K(rows, w=(2.2, 5.8), h=("Touche", "Fonction")):
    return [Tab([list(h)] + rows, list(w)), Sp(2)]


def m04():
    s = Fiche("m04", CH, "M04", "Manuel Falcon 4K",
              "Guide utilisateur Falcon 4K v4.1.0, version française d'origine : référence des touches et guide détaillé",
              "guide FR v4.1.0")
    s += [H("Ce guide"), Tab([["Point", "Détail"],
        ["Firmware", "Falcon 4K v4.1.0 (10 décembre 2026) pour Quansheng UV-K5 (V3) et UV-K1, dérivé de Sonic et compatible avec F4HWN v7 et UV Studio. Fiche du guide : K11."],
        ["Guide", "« Falcon 4K v4.1.0 — Guide FR, référence des touches + guide détaillé », 14 pages, en français dans le dépôt (versions anglaise, espagnole et russe aussi). Repris tel quel ; seule la mise en page change, et le jeu FSnake n'est pas repris (le livre ne parle pas des jeux)."],
        ["Dépôt", "github.com/P-E-lab/Falcon-firmware-UV-K1-K5v3 : firmwares, modules CHIRP, guides, sources des applications Falcon."],
        ["Licence", "Apache 2.0 (fichiers LICENSE et NOTICE du dépôt). Falcon dérive de Sonic (Robby69400 et contributeurs) et reprend des travaux d'Armel F4HWN, Dual Tachyon, egzumer et nToivola ; ce n'est pas une version officielle des projets Sonic ou F4HWN."]],
        [1.9, 6.1]), Sp(3)]

    # ---------------------------------------------------------------- changelog
    s += [H("Changelog 4.1.0 (depuis la 4.0.0)"), P("<b>Nouveautés</b>")]
    s += Bul([
        "Single Scope Watch (SSW) : VFO avec un scope en dessous (SGL SCOPE dans RXMOD). Audio RX uniquement sur la fréquence du VFO ; LED et rétroéclairage pour un signal du scope, bip optionnel, étendue optionnelle. Menu SSWBip : OFF / ON. Menu SSWRng : NORMAL / NARROW.",
        "Décodeur et scan POCSAG intégrés au VFO : réception fixe sur une fréquence POCSAG ; scan de la liste POCSAG avec Long *, jusqu'à 25 fréquences POCSAG ; détection automatique 512 / 1200 Bd ; messages jusqu'à 230 caractères, environ 120 messages gardés (230 caractères), 450 (40 caractères) ; raccourci F1 / F2 / M Long vers les messages POCSAG ; LED, bip et enveloppe à la réception ; fonctionne en Single, Dual et Full Watch.",
        "Bandes preset (Spectre, Sentinelle) : bandes regroupées en quatre presets ; 1 et 3 changent de preset, 7 enregistre la sélection de bandes courante. Gestion dans CHIRP, Settings > Band Presets (les bandes doivent exister au préalable).",
        "Menu ChSort : parcourir les mémoires du VFO par liste (LIST) ou par numéro CHIRP (NUMBER).",
        "ScanLst Up / Dw : chaque liste revient à la dernière mémoire affichée dans cette liste.",
        "Gros chiffres de fréquence en Dual VFO et SGL SCOPE pour une fréquence non mémorisée."])
    s += [P("<b>Modifications</b>")] + Bul(["BAND SCAN et SPECTRE VFO supprimés au profit du décodeur POCSAG et du Single Scope Watch."])
    s += [P("<b>Corrigé</b>")] + Bul(["Sortie de la réception APRS.", "Installation en slot 0 après un DFU sur un firmware non multiboot."])
    s += [P("<b>Apps</b>")] + Bul([
        "FMessage 4.1.0 : écrit le mot de synchro d'origine de la puce au démarrage, pour que les messages atteignent de nouveau les autres radios après le passage du pager POCSAG 4.1.0. FMessage Option 4.1.0.",
        "FKeys, FGuide 4.1.0 : mis à jour.", "Pilotes CHIRP 4.1.0 (Falcon 4K et Falcon 1K)."])
    s += [Note("Rappel de la 4.0.0 (ajouté par ce livre).", "La V4 a changé l'organisation de la mémoire externe : sur une même radio, tous les Falcon installés en multiboot doivent être en V4. Et ne mélange pas Falcon 4.1.0 avec F4HWN v8 : voir la fiche K11.")]
    s += [H("Installation"),
          P("<b>Slot principal</b> : flasher f4hwn.falcon-4k.v4.1.0.bin (Falcon 1K : f4hwn.falcon-1k.v4.1.0.bin) avec UV Studio en mode DFU, puis attendre la fin de l'installation "
            "automatique après le redémarrage."),
          P("<b>Slot multiboot</b> : démarrer sur F4HWN (ou un firmware multiboot compatible UV Studio), supprimer l'ancien slot Falcon s'il y en a un, installer Falcon sur un slot libre "
            "(ou le même), éteindre, démarrer sur Falcon et attendre la fin de l'installation automatique."),
          Note("À savoir.", "Falcon v4.1.0 est testé avec l'architecture mémoire de F4HWN 7.0.0. Une future mise à jour de F4HWN qui la modifierait pourrait perturber le multiboot ou les apps en ligne d'UV Studio."),
          P("<b>Apps Falcon incluses</b> :")]
    s += Bul(["<b>FGuide</b> : guide de toutes les touches et raccourcis de Falcon, dans une app", "<b>FSystemInfos</b> : informations système de Falcon",
              "<b>FCatch</b> : capture Close Call des émetteurs proches, avec tonalité, nom du canal, modes VHF/UHF et historique sauvegardé",
              "<b>FKeys</b> : réattribue les touches longues et F+ de l'écran VFO",
              "<b>FMessage + FMessageOption 4.1.0</b> : messagerie entre radios et ses réglages (installer les deux)",
              "<b>FirstAid</b> : gestes de premiers secours (ERC 2025) et métronome de RCP", "<b>FSurvival</b> : conseils de survie et balise SOS à la lampe",
              "<b>FMorse</b> : messages en Morse, à la lampe ou par radio (anciennement Morse)",
              "Traductions : FirstAid et FSurvival en français, espagnol et polonais"])

    # ---------------------------------------------------------------- référence des touches
    s += [CondPageBreak(60 * mm), H("Référence des touches"),
          P("Firmware pour les Quansheng UV-K5 (V3) et UV-K1, dérivé de Sonic et compatible avec F4HWN v7 et UV Studio. <b>Notation</b> : Long X = appui long sur X. F + X = appui bref "
            "sur F, puis sur X. ◄ / ► = touches fléchées. SK1 / SK2 = touches latérales (F1 / F2). F (#) ouvre la fenêtre « Keys Infos » sur les écrans qui la proposent."),
          H("1. Touches principales du VFO")]
    s += K([["0–9", "Saisie d'une fréquence (mode fréquence) ou d'un numéro de canal (mode mémoire). Six chiffres = XXX.xxx MHz, validés automatiquement ; MENU valide plus tôt."],
            ["* (pendant la saisie)", "Insère la virgule décimale (ex. 1000 * 0 = 1000,0 MHz)."],
            ["◄/►", "Mode fréquence : change de fréquence selon le pas choisi. Mode mémoire : parcourt les canaux liste par liste, puis les mémoires sans liste (NONE) et les copies Monitor (MONI) ; une mémoire sans liste reste aussi à sa place. ChSort (menu) choisit l'ordre en mode mémoire : LIST (par liste, par défaut) ou NUMBER (par numéro de mémoire, comme dans CHIRP)."],
            ["MENU", "Ouvre le menu principal. Pendant une saisie : valide la fréquence."],
            ["EXIT", "Efface le dernier chiffre saisi. Rétroéclairage éteint : le premier appui le rallume seulement."],
            ["Long EXIT", "Commence une nouvelle saisie de fréquence (efface la saisie en cours)."],
            ["Long 1", "Canal mémoire → mode fréquence, sur la même fréquence et avec les mêmes réglages."],
            ["Long 2", "Bascule VFO A ↔ B (DUAL, FULL WATCH et ML WATCH)."], ["Long 3", "Bascule mode fréquence ↔ mode mémoire."],
            ["Long 4", "Change le pas. En mode mémoire, le nouveau pas est enregistré dans le canal."], ["Long 5", "Bascule WIDE / NARROW (le FM Narrow suit SetNFM)."],
            ["Long 6", "Change la puissance d'émission (LOW 1–5, MID, HIGH)."], ["Long 7", "Active / désactive le mode Falcon (SINGLE ou DUAL)."],
            ["Long 8", "Squelch 1 → 9, en boucle. Niveau 0 et réglage fin : menu Sql."], ["Long 9", "Rétroéclairage ON / OFF, ou à la demande."],
            ["Long 0", "Modulation FM → AM → USB."],
            ["Long MENU", "Action réglée dans le menu « M Long » (par défaut : lampe ; appuis répétés en moins de 3 s pour changer de mode)."],
            ["Long *", "Sur un canal mémoire : scanne sa liste à vitesse normale, avec les fréquences Monitor. A et B en mode fréquence (DUAL) : scanne la plage entre A et B. Sur la liste POCSAG : scanne les fréquences de bipeurs et les décode (13. Décodeur POCSAG)."],
            ["Long F", "Verrouillage du clavier (SetLck : touches seules, ou touches + PTT)."]])
    s += [P("Un appui long sur un chiffre annule la saisie en cours avant d'agir. En SINGLE, Long 2 est sans effet. Dans la barre d'état, SW / SSW / DW / FW / MW indique le mode de réception "
            "(Single, Dual, Full Watch, ML Watch) et VX indique que le VOX est actif. SSW = Single Scope.", st_cap), H("2. Raccourcis F + touche")]
    s += K([["F + MENU", "En mode fréquence : crée un canal à partir des réglages en cours. Sur un canal mémoire : EDIT / NEW / DEL CH. Sur un emplacement de bande (4067–4096) : actions de bande (BND)."],
            ["F + EXIT", "Canaux mémoire seulement : ajoute / retire sa fréquence du groupe Monitor (« MONI ADD » / « MONI DEL », 50 au plus). Sans effet sur une fréquence VFO non enregistrée."],
            ["F + 0", "Entre dans la radio FM / la quitte."],
            ["F + 1 à F + 4", "Fait du canal mémoire affiché le canal prioritaire PRICH1 à PRICH4 (« CH PRI n »), ou le retire s'il l'est déjà."],
            ["F + 5", "Menu des apps."], ["F + 6", "Ouvre la Sentinelle (LIST / BAND / RANGE, au choix avec la touche 6)."],
            ["F + 7 / 8 / 9", "Ouvre le Spectre en mode LIST / BAND / RANGE."],
            ["F + ◄/►", "Règle le seuil de squelch en dBm du VFO (SQLSCN). La valeur s'affiche un instant."],
            ["F + SK1 / SK2", "Augmente / diminue le pas (enregistré dans le canal en mode mémoire)."],
            ["F + *", "Sur un canal mémoire : scan rapide (FastScan) de tous les canaux éligibles, hors groupe Monitor et bandes. En mode fréquence : scan rapide depuis la fréquence du VFO, avec sa modulation, sa bande passante et son pas."]],
           h=("Combinaison", "Fonction"))
    s += [P("Appuyer brièvement sur F : l'icône F apparaît, puis appuyer sur la touche voulue. Les canaux prioritaires servent au mode Full Watch (voir le guide détaillé, section 2).", st_cap),
          H("3. Touches latérales programmables et M Long"),
          P("Menus F1Shrt, F1Long, F2Shrt, F2Long (appui bref / long sur SK1 et SK2) et M Long (appui long sur MENU). Actions disponibles :")]
    s += K([["NONE", "Aucune action."], ["FLASHLIGHT", "Lampe (modes ON, SOS, BEACON réglés dans le menu LIGHT)."], ["POWER", "Change la puissance d'émission."],
            ["MONITOR", "Ouvre le squelch tant que la touche est maintenue."], ["FM RADIO", "Entre dans la radio FM / la quitte."], ["LOCK KEYPAD", "Verrouille / déverrouille le clavier."],
            ["FREQ / MEM", "Bascule mode fréquence ↔ mode mémoire."], ["MODE", "Change la modulation."],
            ["PTT TOGGLE", "Change le mode PTT : maintenir pour parler, ou un appui pour émettre et un autre pour arrêter."], ["WIDE NARROW", "Bascule WIDE / NARROW."],
            ["ScanLst Up / Dw", "Passe à la liste mémoire suivante / précédente, puis à NONE (sans liste), MONI (Monitor) et BAND (mémoires de bande). Chaque liste revient à la dernière mémoire affichée dans cette liste."],
            ["RXMOD", "Enchaîne SINGLE → SGL SCOPE → DUAL → FULL WATCH → ML WATCH (les modes indisponibles sont sautés)."],
            ["SCAN / SCAN ALL", "Mêmes fonctions que Long * et F + * dans le VFO."], ["PTT 2", "Émet sur le VFO non sélectionné ; le PTT principal reste sur le VFO actif."],
            ["HISTORY", "Ouvre l'Historique depuis le VFO, sans écoute ; * passe à la page MESSAGES."], ["MESSAGES", "Ouvre l'Historique directement sur la page MESSAGES."], ["POCSAG", "Ouvre la page des messages POCSAG (13. Décodeur POCSAG)."],
            ["FMESSAGE", "Ouvre l'app FMessage (double bip si elle n'est pas installée)."], ["VOX", "Active / désactive le VOX."],
            ["REVERSE FQ", "Le VFO reçoit sur sa fréquence d'émission et émet sur sa fréquence de réception. Enregistré avec le canal ; « R » sur l'écran principal."],
            ["VFO A/B", "Bascule VFO A ↔ B (non proposé pour M Long)."]], h=("Action", "Fonction"))
    s += [P("Réglages d'usine : F1 bref = ScanLst Up, F1 long = MONITOR, F2 bref = ScanLst Dw, F2 long = RXMOD, M Long = FLASHLIGHT.", st_cap), H("4. Spectre et Sentinelle")]
    s += K([["1", "Saute la réception en cours (temporaire, rien n'est supprimé)."],
            ["2", "Rétroéclairage ON / OFF. ON : suit BLTime et s'allume en réception et à l'appui des touches. OFF : reste éteint jusqu'au prochain appui sur 2 ou à la réouverture du scan."],
            ["3", "Vitesse Normal ↔ FastScan."],
            ["4", "Spectre BAND / RANGE : zoom autour de la dernière réception de la session (sinon NO SIGNAL YET), de ±800 à ±50 kHz en boucle. EXIT sort du zoom."],
            ["5", "Écran de détail de la fréquence en cours ou de la dernière reçue."], ["6", "Enchaîne LIST → BAND → RANGE dans la vue en cours."],
            ["7", "SKIP MEM on / off (BAND, RANGE) : saute les fréquences enregistrées en mémoire ; SM s'affiche tant qu'il est actif."], ["8", "Spectre : cascade ON / OFF."], ["9", "Ouvre l'Historique."],
            ["0", "Change la modulation pour la session de scan (canaux et bandes ne sont pas modifiés)."],
            ["* / F", "Spectre : monte / baisse le squelch en dBm (ligne pointillée). Sentinelle : monte / baisse le squelch relatif (valeurs en boucle)."],
            ["◄/►", "Liste ou bande précédente / suivante, même pendant une réception. En RANGE : décale toute la plage de sa propre largeur. En zoom : décale la fenêtre zoomée de sa propre largeur."],
            ["SK1", "NORMAL → FREQ LOCK (reste sur la dernière fréquence reçue) → MONITOR (squelch ouvert)."], ["SK2", "Met la fréquence reçue en liste noire et reprend le scan."],
            ["MENU", "Choix de la liste ou de la bande ; en RANGE, l'éditeur SCANRANGE."], ["Long MENU", "Page des paramètres du scanner (F (#) pour l'aide), avec SKIP MEM et SKIPMEM TOL (±0 à 25 kHz)."],
            ["PTT", "Émet selon l'option PTT : CHANNEL (VFO sélectionné avant d'entrer) ou LAST RX (dernière fréquence reçue). PTT 2 a sa propre option."],
            ["EXIT", "Retour au VFO."]])
    s += [P("Le Spectre applique un seuil en dBm en plus de la détection relative ; la Sentinelle n'utilise que la détection relative. Chaque mode garde ses propres réglages et ses propres "
            "sélections. Les réglages sont enregistrés automatiquement.", st_cap), H("5. Choix des listes et des bandes")]
    s += K([["◄/►", "Parcourt les entrées (les entrées sélectionnées sont affichées en premier)."], ["4", "Ajoute / retire l'entrée en surbrillance de la sélection multiple."],
            ["1 / 3 (BAND)", "Rappelle le preset de bandes précédent / suivant (P1 à P4) : ses bandes deviennent les bandes cochées."], ["7 (BAND)", "Enregistre les bandes cochées dans le preset affiché (popup « SAVED Pn »)."],
            ["MENU", "Sélectionne seulement cette entrée et lance le scan."], ["Long MENU", "EDIT / NEW / DEL pour la liste ou la bande."], ["*", "Tout sélectionner / tout désélectionner."],
            ["EXIT", "Lance le scan de la sélection multiple (vide : « SELECT A LIST » ou « SELECT A BAND »)."], ["F (#)", "Keys Infos."]])
    s += [H("6. Historique")]
    s += K([["9 (dans le scanner)", "Ouvre l'Historique : jusqu'à 200 fréquences détectées, avec code reçu, durée, nombre de réceptions et liste noire."],
            ["◄/►", "Sélectionne une entrée et l'écoute avec sa propre modulation et sa bande passante ; le scan se met en pause."],
            ["MENU", "Menu : CLEAR HISTORY, CLEAR BLACKLIST, CLEAR NON BLACKLIST, SAVE HISTORY, SAVE HIST TO CH (lancer avec MENU ou 1)."],
            ["Long MENU", "Crée un canal prérempli (fréquence, pas, modulation, bande passante, code) ; MENU l'enregistre."], ["*", "Passe à la page MESSAGES, puis à la page POCSAG."],
            ["Long *", "Lance / arrête le scan des fréquences de l'Historique."], ["6", "Supprime l'entrée (un canal déjà enregistré n'est pas touché)."],
            ["Long 1", "Envoie l'entrée au VFO en mode fréquence, avec sa modulation, sa bande passante et son code, et ferme le scanner."],
            ["SK2", "Ajoute / retire l'entrée de la liste noire."], ["SK1", "NORMAL → FREQ LOCK → MONITOR."], ["0", "Change la modulation."], ["F (#)", "Keys Infos."],
            ["EXIT", "Pendant le scan de l'Historique : l'arrête et reste sur la page. Sinon : retour au scanner, ou au VFO."]])
    s += [P("Ouvert depuis le Spectre ou la Sentinelle, l'Historique s'affiche par-dessus le scanner, qui continue de tourner : de nouvelles entrées arrivent tant qu'aucune n'est sélectionnée. "
            "Ouvert depuis le VFO (action HISTORY), il n'écoute rien : ni en arrière-plan, ni sur l'entrée sélectionnée, et la LED reste éteinte ; seul le scan de l'Historique (Long *) écoute. "
            "SAVE HISTORY garde l'Historique pour les sessions suivantes ; SAVE HIST TO CH copie chaque entrée dans des canaux libres.", st_cap), H("7. MESSAGES et POCSAG")]
    s += K([["* (dans l'Historique)", "Ouvre la page MESSAGES ; * à nouveau ouvre la page POCSAG, puis revient à l'Historique. Le scan et le récepteur sont en pause sur ces pages."], ["◄/►", "Sélectionne un message."],
            ["F puis ◄ / ►", "Va au message le plus récent ou le plus ancien."], ["MENU", "Affiche le message sélectionné en entier, sous « FROM » et l'indicatif de l'expéditeur."],
            ["6", "Supprime le message : fenêtre DELETE?, MENU confirme, EXIT annule. Fonctionne aussi sur un message ouvert."],
            ["Long 6", "Efface tous les messages : fenêtre CLEAR ALL?, MENU confirme."], ["EXIT", "Ferme le message ouvert ; sur la liste : quitte (retour au scanner ou au VFO)."]])
    s += [P("Les messages reçus par l'app FMessage sont enregistrés automatiquement en mémoire externe. La page liste les 32 plus récents, du plus récent au plus ancien : numéro, indicatif de "
            "l'expéditeur et début du texte. Le raccourci F1/F2/M long MESSAGES ouvre cette page directement depuis le VFO. "
            "Pas de scan, pas d'écoute et pas de LED sur cette page. La page POCSAG liste les pages décodées par la radio (jusqu'à 230 caractères), gardées après extinction : nom du canal, âge et début du texte ; les mêmes touches s'appliquent. Une ligne pointillée marque seulement une mise sous tension.", st_cap), H("8. Mode Falcon")]
    s += K([["Activer", "Long 7 en SINGLE ou DUAL : 3 éclairs verts. Le rétroéclairage et la lampe s'éteignent."], ["Désactiver", "EXIT bref ou Long 7 : les commandes normales reviennent."],
            ["Basculer A / B", "En DUAL, Long 2 : 1 éclair rouge = VFO A, 2 éclairs rouges plus lents = VFO B."],
            ["Touches actives", "PTT et Long 2 (en DUAL) seulement ; toutes les autres touches sont bloquées."], ["Indications", "Réception : bref éclair vert. Émission : LED rouge, limitée à 1 s."]],
           h=("Action", "Comment faire"))
    s += [H("9. Radio FM")]
    s += K([["F + 0 / EXIT", "Entre dans la radio FM / revient au VFO."], ["◄/►", "Mode auto : station suivante. Mode manuel : pas de 0,1 MHz, en boucle aux limites de la bande."],
            ["*", "Bascule recherche auto ↔ réglage manuel."], ["1–9", "Rappelle un favori (sans effet s'il est vide)."],
            ["Long 1 – 9", "Enregistre la station dans ce favori (remplace le précédent)."], ["MENU", "Affiche / masque le nom de la station."],
            ["0", "Active / désactive la réception VFO en arrière-plan ; la radio FM continue de jouer."], ["PTT", "Émet sur le VFO radio (jamais sur la station FM), puis l'écoute FM reprend."]])
    s += [P("Pendant l'écoute FM, les actions qui modifieraient les réglages radio du VFO sont bloquées ; la lampe et les autres actions compatibles restent disponibles.", st_cap),
          H("10. Éditeurs (canal, liste, bande)")]
    s += K([["◄/►", "Champ précédent / suivant."], ["1 / 3", "Valeur précédente / suivante. Sur NAME : déplace le curseur."], ["4 / 6 (NAME)", "Fait défiler les lettres (maintenir pour répéter)."],
            ["7 / 9 (NAME)", "Fait défiler l'espace, les chiffres et les symboles."], ["Chiffres (fréquence)", "Saisit la fréquence ou le décalage, jusqu'à 5 décimales."],
            ["* (fréquence)", "Insère la virgule décimale. Saisir les 5 décimales évite l'arrondi au pas."], ["MENU", "Vérifie, enregistre et quitte. En cas d'erreur, l'éditeur reste ouvert pour corriger."],
            ["EXIT", "Efface le chiffre en attente ; sinon quitte sans enregistrer."], ["Long EXIT", "Quitte sans enregistrer."], ["F (#)", "Keys Infos (sauf dans SCANRANGE)."],
            ["PTT", "Quitte sans enregistrer et émet."], ["Long 4 / Long MENU", "Dans la liste des canaux d'une liste (EDIT LST) : met le canal dans Monitor / l'ouvre pour le gérer."]])

    # ---------------------------------------------------------------- guide détaillé
    s += [CondPageBreak(60 * mm), H("Guide détaillé"), H("1. VFO simple et double"),
          P("Chaque VFO fonctionne en mode fréquence (fréquence libre) ou en mode mémoire. Long 3 bascule entre les deux en gardant l'état mémorisé ; Long 1 copie exactement le canal affiché "
            "en mode fréquence, avec ses réglages. En DUAL, FULL WATCH et ML WATCH, Long 2 change le VFO actif (A ou B)."),
          P("La saisie directe à six chiffres fonctionne dans les deux dispositions. 5, 50 et 500 sont validés comme 5, 50 et 500 MHz ; * insère la virgule décimale pour les fréquences à quatre "
            "chiffres en MHz (1000 * 0). En mode mémoire, les flèches parcourent les canaux regroupés par liste, sans renuméroter la mémoire, puis les mémoires sans liste et les copies Monitor ; "
            "NONE, MONI ou BAND remplace le numéro de liste à l'écran. En mode fréquence, le titre affiche le nom de la mémoire de cette fréquence (ou CH-0012) à la place de VFO A / B."),
          P("<b>SGL SCOPE</b> (RxMode, ou RXMOD) : un seul VFO dessiné comme le VFO du haut du DUAL, avec un scope dans la moitié basse : une barre par canal autour de la fréquence du VFO "
            "(15 canaux de chaque côté, ou 8 avec SSWRng NARROW). La radio n'écoute que le VFO ; un signal sur un autre canal du scope allume la LED et le rétroéclairage, affiche sa fréquence et le nom de la "
            "mémoire pendant 3 s, et émet un bip si SSWBip est sur ON. Une fréquence qui n'est pas une mémoire s'affiche en gros chiffres, en SGL SCOPE et en DUAL."),
          H("2. Full Watch et Multilist Watch"),
          P("Régler RxMode = FULL WATCH : la radio surveille A, B et jusqu'à quatre canaux prioritaires (PRICH1 à PRICH4), six canaux au plus. ML WATCH scanne en arrière-plan les listes mémoire de A et de B.")]
    s += K([["PRICH1 à PRICH4", "Canaux mémoire ordinaires (pas des bandes) ou NONE. Réglés dans le menu ou avec F + 1 à F + 4 depuis le VFO."],
            ["Affichage", "En Full Watch, les canaux prioritaires apparaissent en bulles numérotées au milieu de l'écran. ML WATCH n'affiche pas de bulles."],
            ["Réception", "Un canal surveillé qui reçoit passe sur le VFO actif ; celui qu'il remplace reste dans le cycle de surveillance."],
            ["Long 2", "Change le VFO sélectionné A / B, sans effacer les priorités."], ["Cycle", "Les canaux sont vérifiés l'un après l'autre, pas en même temps : il n'y a qu'un récepteur."],
            ["Restrictions", "Le mode Falcon n'est disponible qu'en SINGLE et DUAL."]], h=("Élément", "Fonction"))
    s += [P("<b>Règles du Multilist Watch</b>")] + Bul([
        "RXMOD enchaîne Single → Dual → Full Watch → ML Watch → Single ; les modes indisponibles sont sautés.",
        "Avec deux listes différentes : liste A → Monitor → PRICH1 → … → PRICH4 → liste B → Monitor → PRICH1 → … → PRICH4, puis on recommence. Chaque liste garde sa position.",
        "Si A et B sont dans la même liste, elle n'est scannée qu'une fois (par A).",
        "La liste nommée POCSAG est scannée comme n'importe quelle autre liste ; le ML Watch ne décode pas le POCSAG (13. Décodeur POCSAG).",
        "Une mémoire sans liste sélectionne les canaux hors liste. Les emplacements de bande et les copies Monitor internes sont exclus.",
        "Un VFO en mode fréquence n'apporte aucune liste ; l'autre peut quand même être scanné. Sans aucune liste, la radio revient en Dual.",
        "Les priorités valides qui ne sont pas dans les listes scannées sont vérifiées entre les listes ; un doublon n'est vérifié qu'une fois.",
        "Au repos, A et B affichent leur fréquence d'origine. Une réception affiche le canal reçu sur son VFO, puis l'affichage revient à la fin de la réception.",
        "Le PTT utilise toujours le VFO sélectionné et ses réglages d'émission, jamais le canal reçu temporairement.",
        "Changer de VFO n'interrompt pas la réception sur l'autre ; agir sur le VFO qui reçoit, ou EXIT, peut l'interrompre.",
        "SQLSCN règle le seuil d'ouverture du scan ; SQLHYS ajoute une marge de maintien de 0 à 8 dBm (ouvre au seuil, ferme sous seuil − SQLHYS).",
        "Le scan manuel, le Spectre, la Sentinelle, la radio FM, les menus et les apps prennent la main ; le ML Watch reprend au retour sur l'écran du VFO.",
        "Le mode Falcon est désactivé à l'entrée en ML Watch. Le scan tourne en continu en FastScan, sans le cycle d'économie d'énergie du Dual Watch."])
    s += [H("3. Mode Falcon"),
          P("Le mode Falcon rend l'écran et les touches silencieux. Le rétroéclairage reste éteint, les touches ne font rien sauf PTT, et les LED indiquent la réception et l'émission. "
            "La radio continue de recevoir et d'émettre normalement (touches : référence des touches, section 8)."), P("Usages typiques :")]
    s += Bul(["Discrétion : la nuit ou quand la radio ne doit pas se voir (chasse, observation de la faune, airsoft, recherche de nuit). L'écran ne s'allume pas et la lampe ne peut pas s'allumer par erreur.",
              "Batterie : avec le rétroéclairage éteint en permanence, la radio tient plus longtemps lors d'un long événement, d'une randonnée de plusieurs jours ou dans un kit de secours.",
              "Radio dans une poche ou sur un harnais : les touches appuyées par erreur ne changent rien ; seul PTT fonctionne.",
              "Canal de groupe à faible volume : un bref flash vert montre que quelqu'un émet. Pendant que vous émettez, la LED rouge s'allume 1 s au plus.",
              "Deux canaux en DUAL : Long 2 change le canal d'émission sans regarder l'écran. Un flash rouge indique le VFO A, deux le VFO B.",
              "Radio prêtée à quelqu'un : seul PTT fonctionne, les réglages ne peuvent donc pas être changés par erreur."])
    s += [P("Le mode est conservé après extinction."), H("4. Apps"), P("<b>FMessage / FMessOption</b>")]
    s += Bul(["Courts messages texte entre radios Falcon, par les ondes, sans téléphone ni réseau.",
              "Utile quand parler est difficile (bruit, silence nécessaire) ou quand l'information doit rester écrite : un point de rendez-vous, une position, une fréquence. Les messages sont gardés dans l'historique MESSAGES.",
              "Chaque utilisateur choisit dans FMessOption une sonnerie d'appel parmi 17 mélodies, et un indicatif de deux lettres. PTT dans FMessage joue cette mélodie sur les ondes : les autres reconnaissent qui appelle.",
              "FMessOption règle aussi le son d'un message reçu.",
              "Un message contient jusqu'à 64 caractères. La page MESSAGES de l'historique affiche les 32 messages les plus récents, gardés après extinction."])
    s += [P("<b>FCatch</b>")] + Bul(["Trouve la fréquence d'un émetteur proche sans la connaître à l'avance.",
              "Usages : rejoindre un groupe dont on ne connaît pas le canal, copier une fréquence depuis une autre radio, vérifier la fréquence qu'utilise un PMR, une télécommande ou un babyphone.",
              "Le résultat va dans une mémoire ou dans le VFO. Un historique garde les captures précédentes, et une source peut être bloquée."])
    s += [P("<b>FirstAid</b>")] + Bul(["Fiches de premiers secours en anglais, français, espagnol et polonais : arrêt cardiaque, hémorragie, étouffement, brûlures, AVC, allergie, numéros d'urgence.",
              "Lisibles sans réseau téléphonique : les gestes principaux et ce qu'il faut dire en appelant les secours."])
    s += [P("<b>FSurvival</b>")] + Bul(["Fiches de survie : eau, feu, abri, froid et chaleur, foudre, signalisation, se perdre, animaux, et fréquences radio utiles.",
              "Pour la randonnée, le bivouac et les kits de secours."])
    s += [P("<b>FMorse</b>")] + Bul(["Envoie du Morse avec la lampe ou en tonalité radio.",
              "Usages : un SOS lumineux la nuit, un signal sur un canal quand on ne peut pas parler, l'entraînement au Morse, de courts signaux convenus (OK, STOP, NO).",
              "Un message peut se répéter automatiquement."])
    s += [P("<b>FKeys</b>")] + Bul(["Affiche et change les raccourcis des touches (appuis longs et touches F+), pour avoir les fonctions les plus utilisées à portée d'un appui."])
    s += [P("<b>FGuide</b>")] + Bul(["Le guide des touches dans la radio, écran par écran. Utile sans le manuel, ou quand on prête la radio."])
    s += [P("<b>FSystemInfo</b>")] + Bul(["Versions du firmware et des apps, état et capacité de la batterie.", "Pour vérifier la radio avant de partir, et savoir quoi indiquer en demandant de l'aide."])
    s += [P("Le guide d'origine présente aussi le jeu FSnake : il n'est pas repris ici (le livre ne parle pas des jeux).", st_cap), H("5. Spectre et Sentinelle")]
    s += K([["LIST", "Scanne les canaux d'une ou plusieurs listes. Chaque canal apporte sa modulation et son pas ; la bande passante d'écoute vient de ListenBW."],
            ["BAND", "Scanne une ou plusieurs bandes enregistrées : limites, modulation et pas."], ["RANGE", "Scanne une plage temporaire ; MENU ouvre SCANRANGE (FSTART, FSTOP, STEP, MOD, BANDW)."],
            ["Spectre", "Graphique d'activité pleine largeur, avec un bandeau en bas (listes ou bandes sélectionnées, ou limites de la plage)."],
            ["Sentinelle", "Affichage compact : fréquence active, progression ou S-mètre, dernière réception, compteur. Le chronomètre compte le temps depuis la dernière réception."],
            ["Normal / FastScan", "La touche 3 change la vitesse. FastScan mesure le signal plus brièvement ; la vitesse réelle dépend du scan et des signaux."],
            ["Cascade", "Spectre, touche 8 : sous le graphe, une ligne par balayage ; seules les colonnes mesurées sont dessinées, et elle défile pendant les réceptions."],
            ["Zoom", "Spectre BAND / RANGE, touche 4 : centré sur la dernière réception de la session ; démarre au premier niveau plus étroit que la plage affichée, puis ±800 → ±50 kHz en boucle. ◄ / ► décalent la fenêtre, EXIT sort du zoom. Pas en LIST."]],
           h=("Mode / vue", "Description"))
    s += [P("<b>Scans lancés depuis le VFO.</b> Long * scanne la liste du canal à vitesse normale ; F + * scanne tous les canaux éligibles en FastScan ; en mode fréquence, F + * part de la "
            "fréquence du VFO avec ses réglages. L'affichage du VFO est conservé et seul le VFO scanné est redessiné : 1 saute la réception (SKIPPED), SK2 met la fréquence dans la liste noire "
            "du Spectre (BL …) ou, dans un scan de mémoires, retire la mémoire du scan ; ces messages durent le temps des popups du Spectre. EXIT ou une autre touche arrête le scan. Avec A et B "
            "en mode fréquence, Long * scanne la plage entre les deux ; la liste noire de ce scan est temporaire et distincte de celle de l'Historique."),
          P("<b>Réglages des scans VFO</b> (menu SCAN) : NoiLvOf est le niveau de bruit qui ferme une réception ; MaxRX la durée maximale d'écoute d'une émission avant de reprendre le scan ; "
            "RxHold le temps passé sur la fréquence après la fin du signal ; ScanPS le sommeil du récepteur entre deux passages. PopTim (menu DISPLAY) règle la durée des popups du Spectre, "
            "de la Sentinelle et des scans VFO."),
          H("6. Historique et listes noires"),
          P("L'Historique garde jusqu'à 200 détections du scanner : fréquence, code reçu, liste noire, durée et nombre de réceptions. Les réceptions du VFO en SINGLE, DUAL ou FULL WATCH n'y sont "
            "pas ajoutées. SK2 bascule la liste noire, Long MENU crée un canal prérempli, Long 1 envoie l'entrée au VFO."),
          H("7. Messages et POCSAG"),
          P("La page MESSAGES garde les messages reçus par FMessage (voir la référence des touches, section 7), dans la zone de mémoire externe que F4HWN v7 laisse libre. Installez FMessage et "
            "FMessageOption pour envoyer et recevoir des messages ; le raccourci FMESSAGE ouvre l'app depuis le VFO. Le journal POCSAG garde les pages décodées par la radio : jusqu'à "
            "230 caractères par page ; les plus anciennes sont supprimées en premier (13. Décodeur POCSAG)."),
          H("8. VOX"),
          P("Menu VOX : OFF ou niveaux 1 à 10. Le VOX fonctionne en FM et affiche « VX » dans la barre d'état ; une touche latérale peut l'activer ou le couper avec l'action VOX. La sensibilité "
            "dépend aussi du gain du micro (menu Mic) : si des clics de touches déclenchent de courtes émissions, baissez Mic ou choisissez un autre niveau de VOX."),
          H("9. Éditeurs de canaux, de listes et de bandes"),
          P("<b>Créer ou modifier un canal.</b> Depuis un VFO en mode fréquence, F + MENU crée un canal à partir des réglages en cours. Depuis une mémoire, F + MENU propose EDIT CH, NEW CH et "
            "DEL CH : choisir avec les flèches et valider avec MENU (DEL demande une seconde confirmation). Un nouveau canal attribué à une liste est placé après les canaux de cette liste s'il "
            "reste de la place.")]
    s += K([["LIST et NAME", "Appartenance à une liste (ou destination BAND / MONITOR quand elle est proposée) et nom du canal (7 caractères ; listes : 6, bandes : 8)."],
            ["STEP et FREQ", "Pas et fréquence de réception. Une saisie incomplète peut être arrondie au pas ; 5 décimales gardent la valeur exacte."],
            ["MOD et BAND", "FM, AM ou USB, puis bande passante WIDE / NARROW."], ["POWER", "LOW 1–5, MID ou HIGH (la puissance réelle dépend de la calibration et de la fréquence)."],
            ["OFFSET", "Décalage d'émission et direction OFF, + ou −."],
            ["REVERSE", "OFF ou ON : reçoit sur la fréquence d'émission et émet sur la fréquence de réception (comme le raccourci REVERSE FQ) ; « R » sur l'écran principal."],
            ["CTCSS RX / TX", "OFF ou une tonalité, séparément pour la réception et l'émission ; remplace un code DCS dans le même sens."],
            ["DCS RX / TX", "OFF ou un code DCS normal / inversé, séparément en RX et en TX ; remplace une tonalité CTCSS dans le même sens."]], h=("Champ", "Fonction"))
    s += [P("<b>Créer ou modifier une liste.</b> En mode LIST du Spectre ou de la Sentinelle, MENU ouvre la sélection ; Long MENU propose EDIT LST, NEW LST et DEL LST. NEW demande un numéro "
            "libre de 1 à 30 et un nom de 6 caractères au plus. Changer le numéro d'une liste y déplace ses canaux sans changer leurs fréquences. DEL LST supprime la liste et ses canaux, après "
            "confirmation. Dans EDIT LST, Long 4 met un canal dans Monitor ou l'en retire, Long MENU l'ouvre pour le gérer."),
          P("<b>Créer ou modifier une bande.</b> En mode BAND du Spectre ou de la Sentinelle, Long MENU dans la sélection propose EDIT BND, NEW BND et DEL BND. Les mêmes actions s'ouvrent avec "
            "F + MENU sur les mémoires 4067 à 4096, qui contiennent les 30 définitions de bandes.")]
    s += K([["Emplacement et NAME", "Emplacement de la bande et nom facultatif (8 caractères). Une nouvelle bande demande un emplacement libre."], ["STEP", "Pas de balayage."],
            ["FSTART / FSTOP", "Limites de réception valides, FSTOP strictement supérieur à FSTART."], ["MOD / BANDW", "Modulation et bande passante utilisées pour scanner la bande."],
            ["Enregistrer / supprimer", "MENU enregistre. DEL BND demande une confirmation et n'efface pas les canaux contenus dans la bande."]], h=("Champ", "Fonction"))
    s += [P("<b>Plage temporaire (SCANRANGE).</b> En RANGE, MENU ouvre SCANRANGE : FSTART, FSTOP, STEP, MOD et BANDW. Les flèches changent de champ, 1 / 3 changent les valeurs, MENU applique "
            "la plage. EXIT efface d'abord le chiffre en attente, puis annule."),
          P("<b>Fréquences Monitor et canaux prioritaires.</b> Sur un canal mémoire, F + EXIT crée une copie Monitor dans un emplacement libre, en gardant la liste du canal d'origine ; un second "
            "F + EXIT la retire. Le groupe contient 50 fréquences au plus (« MONI FULL »), selon la place libre ; les emplacements de bande ne peuvent pas être ajoutés. Activer MONITOR CH dans "
            "les paramètres du scanner pour l'inclure dans les scans. F + 1 à F + 4 attribuent de la même façon le canal affiché à PRICH1 à PRICH4."),
          H("10. Radio FM"),
          P("Entrée avec F + 0 ou une touche latérale réglée sur FM RADIO. Neuf favoris, séparés des canaux radio, recherche auto ou pas de 0,1 MHz, nom de la station et mesures de réception. "
            "La réception VFO peut rester active en arrière-plan (touche 0)."),
          H("11. Entrées de menu propres à Falcon")]
    s += K([["RxMode", "SINGLE, SGL SCOPE (VFO unique avec un scope), DUAL, FULL WATCH ou ML WATCH."], ["SSWBip", "SGL SCOPE : bip sur un nouveau signal hors du VFO (OFF / ON)."],
            ["SSWRng", "SGL SCOPE : NORMAL (15 canaux de chaque côté) ou NARROW (8, barres plus larges)."], ["ChSort", "Ordre des flèches en mode mémoire : LIST (par liste, par défaut) ou NUMBER (par numéro de mémoire)."], ["PRICH1 à PRICH4", "Canaux prioritaires pour Full Watch et ML Watch."],
            ["F1Shrt … M Long", "Actions des touches latérales et de l'appui long sur MENU (référence des touches, section 3)."], ["POWER", "Puissance LOW 1–5, MID ou HIGH."],
            ["Sql / SQLSCN / SQLHYS", "Squelch par niveaux (VFO fixe) ; seuil d'ouverture en dBm pour le VFO et ses scans ; marge de maintien de 0–8 dBm."], ["VOX", "OFF ou niveaux 1 à 10."],
            ["Roger / AUROG", "Bip de fin d'émission (OFF, STARWARS, R2D2, FALCON, ROGGER, OURO) ; émission Roger automatique toutes les 10 s, 30 s, 2, 5, 10 ou 30 min."],
            ["Tone", "OFF ou 1750 Hz : SK2 envoie la tonalité pendant l'émission."], ["LIGHT", "Mode de la lampe : ON, SOS, BEACON, OFF."],
            ["SetCtr / SetVol / SetMet", "Contraste de l'écran (10 par défaut) ; volume de réception ; style du S-mètre."], ["BatTyp", "Modèle et capacité de la batterie (UV-K1 / UV-K5)."],
            ["ListenBW FM / AM", "Dans les paramètres du scanner : bande passante d'écoute FM (25k / 12.5k / 6.25k) et AM (Wide / Narrow)."],
            ["NoiLvOf / MaxRX / RxHold / ScanPS", "Scans VFO : niveau de bruit qui ferme la réception, durée maximale d'écoute, maintien après le signal, sommeil du récepteur entre deux passages."],
            ["PopTim", "Durée des popups du Spectre, de la Sentinelle et des scans VFO (de OFF à 10 s)."],
            ["SetRxF / SetRxA", "Profil audio de réception en FM / en AM (SetRxA suivait avant la modulation du VFO). AM AUDIO n'est plus dans les paramètres du scanner."],
            ["SKIP MEM / SKIPMEM TOL", "Dans les paramètres du scanner : saute les fréquences en mémoire en BAND et RANGE (touche 7), tolérance de ±0 à 25 kHz."]], h=("Menu", "Fonction"))
    s += [H("12. CHIRP"),
          P("Falcon se programme avec CHIRP (chirp-next) grâce à son propre pilote, un par édition : falcon4k.chirp.v4.1.0.py pour Falcon 4K, falcon1k.chirp.v4.1.0.py pour Falcon 1K. "
            "Les deux éditions ne rangent pas leurs canaux au même endroit : chaque pilote vérifie la version annoncée par la radio et refuse l'autre édition."),
          P("<b>Charger le pilote.</b> Dans CHIRP, activez Help > Developer Mode, redémarrez CHIRP, puis File > Load Module et choisissez le fichier du pilote. Ensuite Radio > Download From "
            "Radio : marque Quansheng, modèle UV-K1 / UV-K5 V3 Falcon 4K v4.1.0 (ou Falcon 1K). Le module est à recharger à chaque lancement de CHIRP."),
          P("<b>Avant d'écrire dans la radio.</b> Commencez toujours par lire la radio et enregistrez l'image (.img) comme sauvegarde, puis modifiez-la et écrivez-la. N'écrivez qu'une image "
            "lue sur la même radio, avec la même édition et la même version de Falcon. CHIRP dialogue avec le firmware en cours : sur une radio multiboot, démarrez Falcon depuis le menu de "
            "démarrage avant de la brancher."),
          P("<b>Canaux.</b> Les mémoires 1 à 4066 sont les canaux sur Falcon 4K, 1 à 994 sur Falcon 1K. Noms : 8 caractères. Modes FM, NFM, AM, NAM et USB ; tonalités Tone, TSQL, DTCS et "
            "Cross. Les propriétés Extra d'un canal contiennent BusyCL, FreqRev, Compander et Scanlists, la liste du canal : OFF, une liste de 1 à 30, ou Monitor."),
          P("<b>Listes de scan.</b> Falcon a 30 listes. Leurs noms (6 caractères) se règlent dans Settings > Scan Lists et apparaissent ensuite dans le choix Scanlists des canaux sous la "
            "forme « NOM [n] ». Un canal appartient à une seule liste. Default Scan Lists (SList) choisit les listes utilisées par le scan des mémoires. Les listes se créent et se modifient "
            "aussi sur la radio (9. Éditeurs de canaux, de listes et de bandes)."),
          P("<b>Monitor.</b> Un canal dont Scanlists vaut Monitor fait partie du groupe Monitor au lieu d'une liste (50 fréquences au plus). Les copies faites sur la radio avec F + EXIT "
            "apparaissent dans CHIRP comme de tels canaux. Les emplacements de bandes ne peuvent pas être mis en Monitor. Le groupe est scanné quand MONITOR CH est activé dans les "
            "paramètres du scanner."),
          P("<b>Emplacements des bandes.</b> Les mémoires 4067 à 4096 sur Falcon 4K, 995 à 1024 sur Falcon 1K, ne sont pas des canaux : elles contiennent les 30 bandes utilisées par "
            "Spectre et Sentinelle. Dans CHIRP, la fréquence est le début de la bande (FSTART), Extra > Band stop (MHz) en est la fin (FSTOP), le nom est celui de la bande, et le "
            "pas, le mode et la largeur de bande sont ceux du scan de la bande. Leur Scanlists ne peut pas être modifié. N'utilisez pas ces emplacements pour des canaux."),
          P("<b>Bandes preset.</b> Settings > Band Presets contient, pour chacun des quatre presets (Preset 1 à 4), une case par bande : une bande cochée appartient au preset. Les emplacements de bandes affichent aussi une "
            "colonne BndPres en lecture seule. Les bandes doivent exister au préalable (emplacements de bandes ci-dessus) ; les presets peuvent aussi s'enregistrer sur la radio (14. Bandes preset)."),
          P("<b>Radio FM.</b> Settings > FM Broadcast Receiver contient les neuf favoris de la radio FM (Ch 1 à 9, 87,5 à 108 MHz) et la liste des stations FM avec leurs noms. Ils sont "
            "séparés des canaux de la radio."),
          P("<b>Réglages.</b> Les autres groupes de réglages (Basic, Advanced, Programmable Keys, Unlock, Calibration) reprennent les menus de la radio, y compris les entrées Falcon décrites "
            "en 11. Entrées de menu propres à Falcon. Ne modifiez les valeurs de calibration que si vous savez ce qu'elles font."),
          P("<b>Ce que CHIRP ne touche pas.</b> CHIRP ne lit ni n'écrit les slots de firmware, les apps (installées avec UV Studio ou les outils Falcon) ni leurs réglages, la page MESSAGES "
            "ni l'historique. Une image CHIRP n'est pas une sauvegarde complète de la radio.")]
    s += [CondPageBreak(50 * mm), H("13. Décodeur POCSAG"),
          P("Falcon 4.1.0 décode lui-même les messages de bipeurs POCSAG, sans app, sur le VFO ou en scannant une liste. Il lit le 512 et le 1200 Bd et détecte la vitesse automatiquement."),
          P("<b>Ce qu'il faut</b>")]
    s += Bul(["Une liste mémoire nommée POCSAG (6 caractères, définie dans CHIRP : Settings > Scan Lists, ou sur la radio). Y placer les fréquences de bipeurs comme mémoires FM : elles sont reçues en large, sans sous-ton.",
              "25 fréquences au maximum. Les mémoires au-delà de la 25e sont ignorées ; si la liste en contient davantage, le scan affiche « POCSAG 25 MAX » une fois à son début."])
    s += [P("<b>Réception</b>")] + Bul(["Fixe : se placer sur une mémoire POCSAG sur le VFO ; le décodeur écoute dessus.",
              "Scan : Long * dans la liste POCSAG. Le scan s'arrête sur un signal, décode la page, puis reprend.",
              "Fonctionne en SINGLE, DUAL et FULL WATCH. Le ML WATCH scanne la liste comme une autre et ne décode pas.",
              "La vitesse (1200 ou 512 Bd) est détectée à partir du préambule ; rien à régler."])
    s += [P("<b>À la réception</b>")] + Bul(["Double bip, icône d'enveloppe dans la barre d'état et flash vert de la LED, jusqu'à la lecture de la page.",
              "Un message contient jusqu'à 230 caractères. Le journal est gardé après extinction : environ 105 à 120 messages de 230 caractères, 450 de 40 ; les plus anciens sont supprimés en premier. Il est partagé avec les messages FMessage.",
              "La même page (même code, même fonction, même texte) reçue de nouveau dans les 10 minutes est ignorée : pas de bip, pas de nouvelle entrée.",
              "Les pages reçues en 512 Bd sont marquées dans le journal."])
    s += [P("<b>Lire les messages</b>")] + Bul(["L'action de touche latérale POCSAG (menus F1 / F2 / M Long) ouvre directement la page POCSAG.",
              "Depuis l'historique : * passe de HISTORY à MESSAGES puis POCSAG. Touches comme dans la référence des touches, section 7."])
    s += [H("14. Bandes preset"),
          P("La sélection BAND de Spectre et Sentinelle peut regrouper les bandes en quatre presets (P1 à P4), pour passer d'un ensemble de bandes à un autre en une touche.")]
    s += Bul(["1 / 3 : preset précédent / suivant ; ses bandes deviennent les bandes cochées.", "4 : coche / décoche la bande surlignée ; * : toutes ou aucune.",
              "7 : enregistre les bandes cochées dans le preset affiché (« SAVED Pn »).",
              "Le titre affiche « Pn x/y » tant que les bandes cochées sont exactement celles du preset affiché (x bandes cochées sur y).",
              "Une bande peut appartenir à plusieurs presets. Les bandes doivent exister au préalable (9. Éditeurs de canaux, de listes et de bandes).",
              "Dans CHIRP : Settings > Band Presets, et la colonne BndPres des emplacements de bandes (12. CHIRP, Bandes preset)."])
    s += [P("Guide écrit pour Falcon 4K v4.1.0 à partir du Falcon USER GUIDE et du code du firmware. À utiliser comme aide-mémoire : vérifiez toujours le comportement sur votre radio.", st_cap)]
    return s
