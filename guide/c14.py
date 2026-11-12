# -*- coding: utf-8 -*-
"""Chapitre 9 : une fiche par firmware (28 à 33)."""
from lib import *
import cap

_sec = cap.sections(cap.capture("c10", "body"))


def _tab(name, i=0):
    return [x for x in _sec[name] if x[0] == "T"][i][1]


PAVE = _tab("Pavé numérique")
CMD = _tab("Touches de commande")
SPEC = _tab("Dans le spectre et Sentinel (Falcon)")
SONIC1 = _tab("Sonic V75 : touches différentes", 0)
SONIC2 = _tab("Sonic V75 : touches différentes", 1)
CW = _tab("Brass (ex-NR7Y CW) : touches CW")

LEGEND = ("<b>Long</b> = appui long ; <b>F +</b> = touche F (ou F #) puis la touche. SK1 / SK2 = touches latérales. "
          "UP / DOWN s'appelle LEFT / RIGHT sur UV-K1 selon le réglage SetNav (menu caché 76 / 77).")


def col(rows, c, head):
    return [[head if i == 0 else r[0] if False else r[0], r[c]] if i else [rows[0][0], head] for i, r in enumerate(rows)]


def keys(rows, c, head):
    out = [[rows[0][0], head]]
    out += [[r[0], r[c]] for r in rows[1:]]
    return out


def ident(rows):
    return [H("En bref"), Tab([["Point", "Détail"]] + rows, [2.0, 6.0])]


def notes(n=6):
    return NotesBox(n, "Notes personnelles (versions, réglages, astuces)")


def story():
    s = []

    # ---------------------------------------------------------------- 28 Fusion
    s += Fiche("k09", 9, "K09", "Firmware Fusion (F4HWN)", "Le firmware de référence : touches, spectre, UV Studio", "vérifié en ligne")
    s += ident([
        ["Origine", "Projet d'Armel (F4HWN) et muzkr pour UV-K1 et UV-K5 V3."],
        ["Dépôt", "github.com/armel/uv-k1-k5v3-firmware-custom (pilote CHIRP : github.com/armel/uv-k5-chirp-driver)"],
        ["Outils", "UV Studio (flash, calibration, Live Viewer), pilote CHIRP livré avec chaque version."],
        ["Points forts", "Spectre F + 5 (fiche K08), APRS, menu caché 76 / 77 (SetNav). C'est la base de Labs, GOGUFW, Brass et Falcon."],
        ["Éditions (depuis la v6.0.0)", "<b>Fusion</b> : édition de référence, recommandée pour débuter et pour l'usage courant. <b>FieldOps</b> : Fusion plus RescueOps, Fox Hunt et Beacon, pour les chasses au renard (ARDF), SOTA / POTA et les communications d'urgence. <b>Transfer</b> : Fusion plus AirCopy et Beam, pour cloner des canaux d'une radio à l'autre (club, câble, flash complet). <b>Labs</b> : édition expérimentale avec les applications overlay (fiche K11). Fusion ne contient plus AirCopy / Beam, RescueOps, Fox Hunt / Beacon ni Breakout : ils sont dans les autres éditions."],
        ["Multiboot (depuis la v6.0.0)", "La flash externe garde une sauvegarde « Main » du premier firmware installé et <b>quatre emplacements</b> de firmware, chacun avec sa banque de configuration (menu SetCfg). Arrêt de la radio, MENU maintenu pendant l'allumage, relâche quand l'écran multiboot apparaît : UP / DOWN choisit, MENU restaure, EXIT quitte sans changer. <b>Ne coupe jamais l'alimentation pendant une restauration.</b>"],
        ["Version", "<b>6.3.0</b> (dernière publication du dépôt, vérifiée le 3 novembre 2026), en quatre éditions : Fusion, FieldOps, Labs et Transfer. Vérifie la dernière version avant de flasher."],
        ["V7 (en préparation)", "D'après la branche feature_update_v7 du dépôt, relevée le 3 novembre 2026 : à confirmer à la publication : <b>64 emplacements d'applications</b> (48 en 6.x) ; une zone de 16 Ko par emplacement de firmware pour les polices et les textes des menus ; nouvelle police Block et menu <b>SetFnt</b> (12 combinaisons de polices) ; menu <b>SetRxG</b> (porte de bruit en réception) et correction du compandeur de la BK4829 ; choix d'une application par son numéro au clavier ; reprise de l'application en cours après une extinction ; LED blanche du haut utilisée comme indicateur ; écran déporté K1Viewer sur M5Stack (fiche K23). Tous les réglages du menu : fiche K10."],
    ])
    s += [Sp(3), Note("Lire les tableaux.", LEGEND)]
    s += [H("Pavé numérique"), Tab(keys(PAVE, 1, "Fusion (F4HWN) : appui long, puis F +"), [1.0, 7.0])]
    s += [H("Touches de commande"), Tab(keys(CMD, 1, "Fusion"), [1.2, 6.8]), Sp(2),
          P("SetLck : KEYS verrouille le clavier ; KEYS + ACTIONS verrouille aussi les raccourcis latéraux et M Long ; KEYS + PTT verrouille l'émission ; KEYS + ACTIONS + PTT verrouille tout.", st_cap)]
    s += [Sp(3)] + notes(5)
    s += [P("Source : wiki F4HWN (Button functions).", st_cap)]

    import cmenu as _cmenu
    s += _cmenu.story()

    # ---------------------------------------------------------------- 29 Labs
    s += Fiche("k11", 9, "K11", "Firmware Labs (F4HWN) : applications overlay", "Lanceur F + 7 et applications installées avec UV Studio", "guide")
    s += ident([
        ["Origine", "Édition expérimentale de F4HWN (apparue avec la v6.0.0) : applications stockées en flash externe et chargées en RAM au lancement."],
        ["Dépôt", "github.com/armel/uv-k1-k5v3-firmware-custom (même dépôt que Fusion)"],
        ["Lancement", "F + 7 ouvre le lanceur d'applications. Règle d'abord le VFO de réception (modulation, fréquence), puis lance l'application."],
        ["Installation", "Applications installées avec UV Studio (fiche K03, page Apps). Elles demandent en général le firmware 6.3.0 ou plus et la version d'application qui correspond : une application se compile pour une version précise du firmware."],
        ["Niveau d'API", "Chaque application déclare le niveau de services dont elle a besoin : 1 (v6.0.0), 2, 3 (v6.3.0), <b>4 (v7)</b>. Le niveau 4 ajoute la lecture des canaux mémoire et des listes de scan, la puissance d'émission propre à l'application et la position GPS d'un K1Viewer (fiche K23). Une application de niveau 1 à 3 marche aussi en v7 ; une application de niveau 4, comme ChannelBook, est refusée en 6.3 (« Cette app demande le niveau d'API 4 »)."],
        ["Touches communes", "<b>NAV</b> = UP / DOWN sur UV-K5 V3, LEFT / RIGHT sur UV-K1. <b>F puis X</b> = F puis la touche, en général l'action inverse. <b>EXIT</b> quitte toutes les applications."],
        ["Émission", "Les applications marquées « émission » envoient un signal : indicatif radioamateur ou usage autorisé obligatoire."],
    ])
    import c15 as _c15
    _rows = [["Fiche", "Applications"], ["K17", "Liste alphabétique de toutes les applications et de leur fonction"]]
    for _k, _names in zip(_c15.SHEET_KEYS, _c15._chunks()):
        _rows.append([_k, ("Pavés (écran, touches, rôle) : " if _k == "K18" else "") + ", ".join(_c15._title(n) for n in _names)])
    _rows.append(["K22", "Applications des utilisateurs : " + ", ".join(c[1] for c in _c15.COMMUNITY)])
    s += [H("Où trouver chaque application"), Tab(_rows, [1.0, 7.0]), Sp(2),
        P("Les jeux ne sont pas repris. Les touches de Labs dépendent de la version de l'application installée.", st_cap), Sp(3)]
    s += notes(5)

    # ---------------------------------------------------------------- 30 Falcon
    s += Fiche("k12", 9, "K12", "Firmware Falcon", "Spectre, cascade et zoom, Sentinel, Full Watch, veille multiliste, messages, radio FM", "guide utilisateur 3.2.0")
    s += ident([
        ["Dépôt", "github.com/P-E-lab/Falcon-firmware-UV-K1-K5v3 , auteur P-E-lab, licence Apache 2.0, sources complètes, attributions dans le fichier NOTICE. Dossiers firmware (fichiers .bin 1K et 4K), chirp (modules CHIRP) et docs (guide utilisateur en français, anglais et espagnol)."],
        ["Version", "<b>Falcon 4K v3.2.0</b> (fichiers Falcon4K_v3.2.0-OA.bin et Falcon1K_v3.2.0-OA.bin, modules CHIRP falcon4k / falcon1k.chirp.v3.2.0.py). UV-K5 V3 et UV-K1. Dérivé de Sonic, compatible F4HWN v7 et UV Studio. Nouveautés 3.2.0 : cascade (touche 8) et zoom (touche 4) dans le spectre, raccourci VFO BAND SCAN, grille 8,33 kHz exacte, liste noire SK2 dans les scans VFO, USB reconnecté au démarrage, contraste 10 par défaut, FCatch 1.7. Depuis la 3.1.1, la page MESSAGES de l'historique remplace le journal RX / TX."],
        ["Installation", "Emplacement principal : flashe le fichier avec UV Studio en mode DFU, puis attends la fin de l'installation automatique après le redémarrage. Emplacement multiboot : démarre sur F4HWN, supprime l'ancien emplacement Falcon s'il existe, installe Falcon sur un emplacement libre, éteins, démarre sur Falcon et attends la fin de l'installation. Testé avec l'organisation mémoire de F4HWN 7.0.0 : une future mise à jour qui la change pourrait gêner le multiboot ou les applications en ligne d'UV Studio."],
        ["Applications fournies", "FGuide (touches de Falcon), FSystemInfos (informations système), FCatch 1.7 (capture des émetteurs proches, historique sauvegardé), FMessage et FMessageOption (messagerie entre radios, à installer ensemble), FMorse (Morse à la lampe ou par radio), FirstAid (premiers secours ERC 2025, métronome de RCP), FSurvival (survie, balise SOS à la lampe), FSnake (jeu). Elles se lancent par F + 5 dans Falcon."],
        ["Points forts", "Spectre et Sentinel (LIST, BAND, RANGE), cascade et zoom, historique de 200 détections, page MESSAGES (32 derniers messages FMessage), veille Full Watch (A, B et 4 canaux prioritaires) et Multilist Watch, mode Falcon discret, VOX, radio FM. Guide utilisateur complet (version française d'origine) : fiche M04."],
    ])
    s += [H("Pour écouter"), Tab([
        ["Action", "Touches (VFO)"],
        ["Spectre LIST / BAND / RANGE", "F + 7 / F + 8 / F + 9 ; Sentinel : F + 6"],
        ["Scanner la liste du canal / toutes les mémoires (rapide)", "Appui long sur * / F + *"],
        ["Scanner entre deux fréquences libres (VFO A et B)", "Appui long sur * quand A et B sont libres"],
        ["Surveiller une fréquence (groupe Monitor)", "F + EXIT sur un canal mémoire (jusqu'à 50)"],
        ["Veille Full Watch ou multiliste", "Menu RxMode = FULL WATCH ou ML WATCH ; canaux prioritaires PRICH1 à PRICH4 (F + 1 à F + 4)"],
        ["Messages reçus (FMessage)", "Dans l'historique (9 dans le scanner, ou action HISTORY), touche * ; ou action MESSAGES"],
        ["Scanner une bande depuis le VFO", "Action BAND SCAN sur F1, F2 ou M long"],
        ["Seuil de squelch en dBm", "Menus SQLSCN et SQLHYS, ou F + gauche / droite"],
        ["Radio FM broadcast", "F + 0 ; neuf favoris, appui long 1 à 9 pour enregistrer"],
        ["Mode Falcon (discret, rétroéclairage éteint)", "Appui long sur 7 en SINGLE ou DUAL"],
    ], [4.2, 3.8])]
    s += [H("Pavé numérique et commandes"), Tab(keys(PAVE, 2, "Falcon : appui long, puis F +"), [1.0, 7.0]), Sp(3),
          Tab(keys(CMD, 2, "Falcon (en plus de Fusion)"), [1.2, 6.8])]
    s += [H("Dans le spectre et Sentinel"), Tab(SPEC, [1.6, 6.4]), Sp(2),
          P("Dans le spectre et Sentinel, 9 ouvre l'historique, SK1 verrouille ou ouvre l'audio, SK2 met la fréquence en liste noire. Touches relevées dans le guide utilisateur de Falcon 4K v3.2.0 (fiche M04).", st_cap), Sp(3)]
    s += notes(5)

    # ---------------------------------------------------------------- 31 Sonic
    s += Fiche("k13", 9, "K13", "Firmware Sonic (Robby69400)", "Spectre rapide, ULTRA WATCH, historique et close call", "manuel")
    s += ident([
        ["Origine", "Fork de F4HWN avec du code de NTOIVOLA, egzumer et Dual Tachyon. Versions Sonic 1K et 4K. UV-K1 (USB-C) et versions RS232."],
        ["Dépôt", "github.com/Robby69400/Sonic (fichiers dans le dossier .DOWNLOAD_HERE : f4hwn.sonic1k / sonic4k, pilotes CHIRP 1024 et 4096 canaux, manuel)"],
        ["Version", "<b>V75</b> (publiée le 4 novembre 2026 : sortie du close call corrigée, police revue ; V74 du 2 novembre : police et spectre), manuel V72. Multiboot compatible Fusion : 5 emplacements, chacun avec son profil de réglages."],
        ["Points forts", "Spectre à ~300 canaux/s avec 50 listes de scan et 50 bandes personnalisées (CHIRP), ULTRA WATCH ~600 canaux/s, historique de 200 détections, close call, pas de menu caché."],
        ["Limites", "Pas d'applications ; logo et calibration à gérer avec F4HWN."],
        ["Réinitialisation", "Allumer avec PTT + SK2 maintenus (écran d'avertissement, tenir 4 secondes)."],
        ["LED", "Rouge en émission, verte en réception, jaune clignotante pendant un scan ou un close call."],
    ])
    s += [H("Écran principal"), Tab(SONIC1, [2.6, 5.4])]
    s += [H("Dans le spectre / ULTRA WATCH"), Tab(SONIC2, [2.6, 5.4]), Sp(3)]
    s += notes(4)
    s += [P("Source : manuel Sonic V72 et README du dépôt (firmware V75, vérifié le 4 novembre 2026).", st_cap)]

    # ---------------------------------------------------------------- 32 GOGUFW
    s += Fiche("k14", 9, "K14", "Firmware GOGUFW", "Messenger FSK entre radios, HEARD, Range Check", "vérifié en ligne (README 3.6.3)")
    s += ident([
        ["Origine", "Fork de F4HWN 6.3.0, avec une partie des services et corrections de F4HWN 7.0, pour UV-K1 et UV-K5 V3 (PY32F071 et BK4829 seulement). Version stable : <b>3.6.3</b> (9 novembre 2026)."],
        ["Dépôt", "github.com/Gogu-Qs/GOGUFW-UV-K1-Messenger (release v3.6.3) ; manuel traduit : fiche M02"],
        ["Messenger", "Messages texte en FSK entre radios GOGUFW."],
        ["Autres fonctions", "HEARD, Auto Check, Range Check, CALLTX (mélodies), RF Log Lite, Full Watch, mémoires FM nommées."],
        ["Fichiers 3.6.3", "GOGUFW-v3.6.3.bin (une seule image pour le flashage direct et le multiboot), module CHIRP Gogufw_3.6.3_chirp_module.py (1024 mémoires), Apps.zip (FMVFO.app et FMMemory.app pour la radio FM, à installer toutes les deux, et Search.app pour la recherche de fréquence et de ton, F + 4 / F + *), ACARS-APRS-Apps.zip (ACARS RX GOGU 0.2, APRS Edit 1.2, APRS RX 1.0, APRS TX 1.7, APRS Digi 0.2)."],
        ["Mise à jour", "Flashe la 3.6.3 ; les applications FM et Search de la 3.6.0 restent valables. Les très anciennes applications GOGUFW (API expérimentales 4 à 9, avant la 3.3.1) sont refusées. Image de 120 604 / 120 832 octets. Sauvegarde avec CHIRP avant la mise à jour."],
        ["Applications", "48 emplacements d'applications en mémoire flash externe, installées depuis la page Apps d'UV Studio ; multiboot au format officiel F4HWN. Depuis la 3.6.0, <b>API 4 officielle de F4HWN</b> (celle de Fusion v7) : accès aux mémoires, puissance d'émission par application, emplacement de position GPS (encore sans position réelle : les applications prennent leur position enregistrée)."],
        ["Nouveautés 3.6.0 à 3.6.3", "Spectre VFO de 16 à <b>1024 échantillons</b> (bande observée plus large, n'affiche que des balayages complets) ; <b>ACARS RX</b> s'ouvre directement sur 131,725 MHz en AM sans toucher au canal ; profils APRS corrigés ; réglage <b>SetRxG</b> (porte audio de réception du BK4829, venu de F4HWN 7.0) ; Scrambler par canal rétabli (à ne pas utiliser sur les bandes amateurs, L02) ; plus de mise en veille au retour d'une application ; Messenger : un AUTO CHECK qui ne peut pas émettre s'arrête et l'affiche."],
    ])
    s += [H("Raccourcis (README 3.6.3)"), Tab([
        ["Fonction", "Raccourci"],
        ["Messenger", "F + MENU (ou une touche latérale affectée à MESSENGER)"],
        ["HEARD / Range Check", "F + 7"],
        ["CALLTX (mélodie d'appel)", "F + 9"],
        ["Radio FM", "F + 0 ; demande FMVFO.app et FMMemory.app"],
        ["Recherche de fréquence / de ton", "F + 4 / F + * ; demande Search.app"],
        ["Spectre", "F + 5"],
        ["Rétroéclairage forcé", "F + 8 : toujours allumé, toujours éteint, réglage enregistré"],
        ["Verrouillage du clavier", "F long"],
        ["RF Log Lite", "touche latérale affectée à RF LOG"],
        ["Multiboot", "MENU maintenu à l'allumage"],
    ], [2.6, 5.4])]
    s += [Sp(3)] + notes(7)

    # ---------------------------------------------------------------- K15 Brass (ex-NR7Y CW, ex-« Apex »)
    s += Fiche("k15", 9, "K15", "Firmware Brass (ex-NR7Y CW)", "Firmware Morse : manipulateur iambic, Code Practice, RIT / XIT, multiboot", "doc. v2.0 en ligne")
    s += ident([
        ["Origine", "Firmware CW (Morse) de NR7Y, nommé <b>Brass</b> depuis la v2.0 (appelé « Apex » dans les éditions précédentes de ce guide). Basé sur le code v6.x de F4HWN, jusqu'à F4HWN v6.3.0. UV-K1 et UV-K5 V3."],
        ["Dépôt", "github.com/briand/uv-k1-k5v3-firmware-custom (doc. : briand.github.io/cw-firmware-docs, traduite dans la fiche M03)"],
        ["Version", "<b>v2.0</b> (dernière publication du dépôt, vérifiée le 12 novembre 2026) : brass.k1-k5v3.v2.0.bin (ou .uf2) et module CHIRP brass.k1-k5v3.chirp.v2.0.py."],
        ["Nouveautés 2.0", "Multiboot et banques de réglages (SetCfg, la radio redémarre), applications overlay (F puis 7), Live Viewer d'UV Studio ; CWwpm jusqu'à 60 mots par minute, CWfreq 400 à 900 Hz ; "
                           "nouveaux menus CWdisp (durée du texte décodé) et CWrtyp (Normal, Stutter, Skipping) ; PTT manipulateur droit dans les entrées USB Port ; indicateur d'entrée dans la barre d'état ; "
                           "entrées Port renommées TRS ; filtres large et étroit en CW et USB (F puis long 4, menu Filter). La radio FM et l'analyseur de spectre deviennent des applications ; DTMF et plages de scan retirés ; AM en réception seulement."],
        ["Avant de mettre à jour", "Depuis une v1.x : lis la radio avec le module CHIRP v1.x et <b>enregistre l'image</b> ; flashe la v2.0 ; Reset → ALL dans le menu caché (PTT + latérale 1 à l'allumage) ; "
                                   "ouvre l'image avec le module v2.0, qui la convertit ; envoie à la radio. Sans cela, réglages CW, messages et touches reviennent par défaut (détail : fiche M03)."],
        ["Paddle externe", "Avec modification matérielle (entrées TRS), ou par un câble USB-C vers TRS sans modification (entrées USB Port). Paddle à fabriquer : fiche DIY18."],
        ["Fonctions", "Manipulateur iambic automatique (modes A, B, Ultimatic, Bug), paddle sur PTT / Side1 ou externe, macros enregistrées au manipulateur, mode Code Practice (option lampe) et exercices d'indicatifs avec espacement Farnsworth, popup de vitesse CW, proper roger, délai limite si le manipulateur reste bloqué, RIT / XIT et actions rapides CW sur les touches latérales."],
        ["Licences", "Firmware Apache 2.0 ; documentation CC BY-NC-SA 4.0."],
    ])
    s += [H("Flasher et régler CHIRP"),
          P("1) Sauvegarde la calibration (nom du fichier = numéro de série de la radio). 2) Allume en maintenant PTT (LED allumée, écran noir). 3) Flashe avec UVTools2 d'Armel ou le Multi-firmware tool de n7six (mode K1 / K5 v2) ; la LED clignote au début de la mise à jour. Le flashage met aussi à jour l'emplacement Main du multiboot (fiche K02).")]
    s += [P("<b>CHIRP-next</b> : active Help > Developer Mode (une fois), puis File > Load Module avec le module de la même version que le firmware. Radio > Download from radio : fabricant Quansheng, modèle « UV-K1 & UV-K5 V3 (F4HWN Fusion) », variante <b>Brass</b>. Le module n'est chargé que pour la session : recharge-le à chaque ouverture. Les modèles Quansheng intégrés ne gèrent pas les réglages CW. Le module v2.0 refuse d'écrire sur un firmware v1.x : flashe d'abord.")]
    s += [H("Touches CW"), Tab(CW, [2.0, 6.0]), Sp(3)]
    s += notes(5)
    import csifw as _csifw
    s += _csifw.fw()
    return s
