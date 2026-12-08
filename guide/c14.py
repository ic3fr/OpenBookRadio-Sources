# -*- coding: utf-8 -*-
"""Chapitre 9 : une fiche par firmware (28 à 33)."""
from lib import *
import cap
from reportlab.platypus import CondPageBreak

_sec = cap.sections(cap.capture("c10", "body"))


def _tab(name, i=0):
    return [x for x in _sec[name] if x[0] == "T"][i][1]


PAVE = _tab("Pavé numérique")
CMD = _tab("Touches de commande")
SPEC = _tab("Dans le spectre et Sentinel (Falcon)")
SONIC1 = _tab("Sonic V76 : touches différentes", 0)
SONIC2 = _tab("Sonic V76 : touches différentes", 1)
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
    s += Fiche("k08", 9, "K08", "Firmware Fusion (F4HWN)", "Le firmware de référence et son édition Service : installer la v7, touches, copier une radio", "vérifié en ligne")
    s += ident([
        ["Origine", "Projet d'Armel (F4HWN) et muzkr pour UV-K1 et UV-K5 V3."],
        ["Dépôt", "github.com/armel/uv-k1-k5v3-firmware-custom (pilote CHIRP : github.com/armel/uv-k5-chirp-driver)"],
        ["Outils", "UV Studio (flash, calibration, Live Viewer), pilote CHIRP livré avec chaque version."],
        ["Points forts", "Spectre F + 5 (fiche K07), APRS, applications overlay (F + 7, fiche K10), menu caché 76 / 77 (SetNav). C'est la base de GOGUFW, Brass et Falcon."],
        ["Éditions (depuis la v7.0.0)", "<b>Fusion</b> : l'édition de tous les jours, recommandée : fonctions radio, RescueOps et <b>applications overlay</b> lancées par F + 7 (fiche K10, liste en K16). Fox Hunt, Beacon, Broadcast FM et Beam y sont des applications à installer. <b>Service</b> : l'édition de maintenance et de copie : <b>AirCopy</b> (copie des canaux et des réglages d'une radio à l'autre, par radio ou par câble), <b>Beam</b> (envoi d'un canal ou d'un VFO), sauvegarde et restauration de la flash externe, retour au firmware d'usine avec UV Studio ; elle n'a pas de lanceur d'applications. Les éditions Labs, FieldOps et Transfer de la v6 n'existent plus : Labs est devenue Fusion, Transfer est devenue Service."],
        ["Multiboot (depuis la v6.0.0)", "La flash externe garde une sauvegarde « Main » du premier firmware installé et <b>quatre emplacements</b> de firmware, chacun avec sa banque de configuration (menu SetCfg). Arrêt de la radio, MENU maintenu pendant l'allumage, relâche quand l'écran multiboot apparaît : UP / DOWN choisit, MENU restaure, EXIT quitte sans changer. En v7, chaque emplacement a aussi sa zone de 16 Ko pour les polices, les textes des menus et les QR codes (fiche K02). <b>Ne coupe jamais l'alimentation pendant une restauration.</b>"],
        ["Version", "<b>7.0.0</b> (18 novembre 2026), en deux éditions : fichiers f4hwn.fusion.v7.0.0.bin et f4hwn.service.v7.0.0.bin, pilote CHIRP de la v7, 49 applications .app et le fichier calibration.dat produit par UV Studio. Vérifie la dernière version avant de flasher."],
        ["Nouveautés v7", "<b>64 emplacements d'applications</b> (48 en 6.x) et choix d'une application par son numéro ; police Block et menu <b>SetFnt</b> (12 combinaisons de polices) ; menu <b>SetRxG</b> (porte de bruit en réception, badge COMPND quand le compandeur la force) ; correction du compandeur de la BK4829 ; reprise de l'application ouverte après une extinction ; neuf nouvelles applications (fiche K16) ; écran déporté K1Viewer sur M5Stack (fiche K17). Tous les réglages du menu : fiche K09."],
        ["Installer la v7", "<b>Uniquement avec UV Studio à jour</b> (fiche 8) : il écrit le firmware, redémarre la radio, puis écrit les <b>ressources</b> (polices, textes des menus, QR codes). Garde le câble branché jusqu'à la confirmation. Si cette étape est coupée, rallume la radio normalement, choisis le même .bin dans UV Studio et lance <b>Install firmware assets</b> : sans ressources, textes et caractères restent vides. Depuis une Fusion 5.x ou 6.x : sauvegarde les canaux et la calibration, puis flashe. Depuis le firmware d'usine ou une version plus ancienne : exporte les canaux en CSV (pilote CHIRP du firmware installé), sauvegarde la calibration, flashe, puis allume en tenant <b>PTT + touche latérale 1</b> et lance <b>RESET ALL</b> dans le menu caché ; recharge les canaux avec le pilote CHIRP de la v7, collés dans une image fraîchement lue de la radio. Réinstalle ensuite les applications de la même version."],
    ])
    s += [Sp(3), Note("Lire les tableaux.", LEGEND)]
    s += [H("Pavé numérique"), Tab(keys(PAVE, 1, "Fusion (F4HWN) : appui long, puis F +"), [1.0, 7.0])]
    s += [H("Touches de commande"), Tab(keys(CMD, 1, "Fusion"), [1.2, 6.8]), Sp(2),
          P("SetLck : KEYS verrouille le clavier ; KEYS + ACTIONS verrouille aussi les raccourcis latéraux et M Long ; KEYS + PTT verrouille l'émission ; KEYS + ACTIONS + PTT verrouille tout.", st_cap)]
    s += [CondPageBreak(60 * mm), H("Édition Service : copier une radio (AirCopy)")]
    s += [P("Les deux radios tournent sous <b>Service</b>, de la même version. Ce que la radio qui reçoit avait dans la partie choisie est remplacé : sauvegarde-la d'abord.")]
    s += Bul([
        "<b>Lancer AirCopy</b> : radio éteinte, tiens <b>PTT + touche latérale 2</b> et allume ; relâche quand l'écran AirCopy apparaît. Fais-le sur les deux radios.",
        "<b>Fréquence</b> : 434,000 MHz par défaut, à très faible puissance ; tu peux taper une autre fréquence permise avant de commencer.",
        "<b>Choisir quoi copier</b>, la même chose sur les deux radios : une des huit tranches de 128 mémoires (MEM 001-128 à 897-1024), Settings (réglages, noms des listes de scan) ou All (Mem+Set).",
        "<b>Copier</b> : sur la radio qui reçoit, appuie d'abord sur EXIT ; puis sur celle qui envoie, appuie sur M. Attends AIR COPY OK sur les deux.",
        "<b>Par câble</b> : sur l'écran prêt, * SCAN bascule entre radio et câble (liaison série directe entre les deux radios, sans émission). L'option Flash 2M du mode câble recopie toute la flash externe sauf la calibration : emplacements de firmware, configurations, applications et logo de la radio qui reçoit sont écrasés.",
        "<b>Beam</b> : envoie un seul canal ou le VFO à une radio compatible ; l'action se met sur une touche (menu des touches).",
        "<b>Ensuite</b> : Service n'a pas les applications ; repasse en Fusion (UV Studio, ou multiboot si tu as rangé l'autre édition dans un emplacement, fiche K02).",
    ])
    s += [Sp(3)] + notes(5)
    s += [P("Sources : wiki F4HWN (Button functions, AirCopy) et notes de version 7.0.0 (18 novembre 2026).", st_cap)]

    import cmenu as _cmenu
    s += _cmenu.story()

    # ---------------------------------------------------------------- 29 Fusion : applications overlay (ancienne édition Labs)
    s += Fiche("k10", 9, "K10", "Fusion (F4HWN) : applications overlay", "Lanceur F + 7 et applications installées avec UV Studio", "vérifié en ligne")
    s += ident([
        ["Origine", "Plateforme d'applications de F4HWN, apparue en v6.0.0 dans l'édition expérimentale Labs et intégrée à <b>Fusion</b> depuis la v7.0.0 (18 novembre 2026) : les applications sont rangées en flash externe et chargées dans 4 Ko de RAM au lancement. L'édition Service n'a pas de lanceur."],
        ["Dépôt", "github.com/armel/uv-k1-k5v3-firmware-custom (même dépôt que Fusion)"],
        ["Lancement", "Règle d'abord le VFO de réception (modulation, fréquence). <b>F + 7</b> ouvre le lanceur : tape le numéro affiché de l'emplacement (un deuxième chiffre dans la seconde pour un numéro à deux chiffres), ou choisis avec NAV puis M. EXIT revient en arrière et rend le VFO d'avant."],
        ["Reprise", "À l'extinction, l'application ouverte est gardée et revient au prochain allumage (son état est noté en flash externe environ deux secondes après un changement). <b>EXIT maintenu à l'allumage</b> : démarrage sur l'écran principal."],
        ["Installation", "Avec UV Studio (fiche 8), radio allumée sous Fusion : page Apps, onglet Catalog (recherche et catégories), Install ; ou un fichier .app local. 64 emplacements, que UV Studio range, renumérote et vide. <b>Les applications sont liées à la version du firmware</b> : après une mise à jour, réinstalle celles de la même version (49 applications officielles avec la v7.0.0)."],
        ["Niveau d'API", "Chaque application déclare le niveau de services dont elle a besoin : 1 (v6.0.0), 2, 3 (v6.3.0), <b>4 (v7.0.0)</b>. Le niveau 4 ajoute la lecture des 1024 canaux mémoire et des 24 listes de scan, le choix d'une mémoire en quittant, la puissance d'émission propre à l'application, la position GPS d'un K1Viewer (fiche K17) et les touches latérales. Même si une ancienne application se lance, prends celle qui est publiée avec ton firmware."],
        ["Touches communes", "<b>NAV</b> = UP / DOWN sur UV-K5 V3, LEFT / RIGHT sur UV-K1. <b>F puis X</b> = F puis la touche, en général l'action inverse. <b>EXIT</b> quitte toutes les applications."],
        ["Émission", "Les applications marquées « émission » envoient un signal : indicatif radioamateur ou usage autorisé obligatoire."],
    ])
    import c15 as _c15
    _rows = [["Partie de la fiche K16", "Applications"], ["Liste", "Liste alphabétique de toutes les applications et de leur fonction"]]
    _rows.append(["Applications overlay", "Un pavé par application, par ordre alphabétique : " + ", ".join(_c15._title(n) for _ch in _c15._chunks() for n in _ch)])
    _rows.append(["Applications des utilisateurs", "Liste, puis un pavé par application : " + ", ".join(c[1] for c in _c15.COMMUNITY)])
    s += [H("Où trouver chaque application"), Tab(_rows, [1.6, 6.4]), Sp(2),
        P("Les jeux ne sont pas repris. Les touches dépendent de la version de l'application installée.", st_cap), Sp(3)]
    s += notes(5)

    # ---------------------------------------------------------------- 30 Falcon
    s += Fiche("k11", 9, "K11", "Firmware Falcon", "Spectre, cascade et zoom, SKIP MEM, Sentinel, Full Watch, veille multiliste, messages et POCSAG, radio FM", "guide utilisateur 4.0.0")
    s += ident([
        ["Dépôt", "github.com/P-E-lab/Falcon-firmware-UV-K1-K5v3 , auteur P-E-lab, licence Apache 2.0, sources complètes, attributions dans le fichier NOTICE. Dossiers firmware (fichiers .bin 1K et 4K), chirp (modules CHIRP) et docs (guide utilisateur en français, anglais, espagnol et russe)."],
        ["Version", "<b>Falcon 4K v4.0.0</b> (19 novembre 2026 ; fichiers f4hwn.falcon-4k.v4.0.0.bin et f4hwn.falcon-1k.v4.0.0.bin, modules CHIRP falcon4k / falcon1k.chirp.v4.0.0.py). UV-K5 V3 et UV-K1. Dérivé de Sonic, compatible F4HWN v7 (API niveau 4) et UV Studio. Nouveautés 4.0.0 : <b>SKIP MEM</b> (touche 7 du spectre et de Sentinel, en BAND et RANGE : saute les fréquences déjà en mémoire, tolérance SKIPMEM TOL) ; raccourci <b>SPECTRE VFO</b> (±800 kHz autour du VFO) ; processeur en sommeil entre deux tâches (autonomie) ; page <b>POCSAG</b> dans l'historique ; 30 listes de scan ; menus NoiLvOf, MaxRX, RxHold, ScanPS (scans VFO) et PopTim ; SetRxA séparé en SetRxF (FM) et SetRxA (AM). <b>Attention</b> : la V4 change l'organisation de la mémoire externe : tous les Falcon d'un même multiboot passent en V4 ensemble, et POCSAG Scan, FCatch, FKeys et FMessage se mettent à jour avec elle."],
        ["Installation", "Emplacement principal : flashe le fichier avec UV Studio en mode DFU, puis attends la fin de l'installation automatique après le redémarrage. Emplacement multiboot : démarre sur F4HWN, supprime l'ancien emplacement Falcon s'il existe, installe Falcon sur un emplacement libre, éteins, démarre sur Falcon et attends la fin de l'installation. Testé avec l'organisation mémoire de F4HWN 7.0.0 : une future mise à jour qui la change pourrait gêner le multiboot ou les applications en ligne d'UV Studio."],
        ["Applications fournies", "FGuide (touches de Falcon), FSystemInfos (informations système), FCatch 1.7 (capture des émetteurs proches, historique sauvegardé), <b>POCSAG Scan 2.1F</b> (messages de bipeurs à 1200 et 512 bauds sur une liste mémoire nommée POCSAG, journal dans l'historique, fiche 46), <b>FKeys</b> (réattribue les appuis longs et les touches F + du VFO), FMessage et FMessageOption (messagerie entre radios, à installer ensemble), FMorse (Morse à la lampe ou par radio), FirstAid (premiers secours ERC 2025, métronome de RCP), FSurvival (survie, balise SOS à la lampe). Elles se lancent par F + 5 dans Falcon ; dans ce menu, le numéro d'une application la choisit directement, comme dans F4HWN v7."],
        ["Points forts", "Spectre et Sentinel (LIST, BAND, RANGE), cascade et zoom, historique de 200 détections, page MESSAGES (32 derniers messages FMessage), veille Full Watch (A, B et 4 canaux prioritaires) et Multilist Watch, mode Falcon discret, VOX, radio FM. Guide utilisateur complet (version française d'origine) : fiche M04."],
    ])
    s += [H("Pour écouter"), Tab([
        ["Action", "Touches (VFO)"],
        ["Spectre LIST / BAND / RANGE", "F + 7 / F + 8 / F + 9 ; Sentinel : F + 6"],
        ["Scanner la liste du canal / toutes les mémoires (rapide)", "Appui long sur * / F + *"],
        ["Scanner entre deux fréquences libres (VFO A et B)", "Appui long sur * quand A et B sont libres"],
        ["Surveiller une fréquence (groupe Monitor)", "F + EXIT sur un canal mémoire (jusqu'à 50)"],
        ["Veille Full Watch ou multiliste", "Menu RxMode = FULL WATCH ou ML WATCH ; canaux prioritaires PRICH1 à PRICH4 (F + 1 à F + 4)"],
        ["Messages reçus (FMessage) et pages POCSAG", "Dans l'historique (9 dans le scanner, ou action HISTORY), touche * (MESSAGES, puis POCSAG) ; ou action MESSAGES"],
        ["Ne voir que l'activité inconnue", "Touche 7 dans le spectre ou Sentinel (BAND, RANGE) : SKIP MEM"],
        ["Scanner une bande depuis le VFO", "Action BAND SCAN sur F1, F2 ou M long"],
        ["Seuil de squelch en dBm", "Menus SQLSCN et SQLHYS, ou F + gauche / droite"],
        ["Radio FM broadcast", "F + 0 ; neuf favoris, appui long 1 à 9 pour enregistrer"],
        ["Mode Falcon (discret, rétroéclairage éteint)", "Appui long sur 7 en SINGLE ou DUAL"],
    ], [4.2, 3.8])]
    s += [H("Pavé numérique et commandes"), Tab(keys(PAVE, 2, "Falcon : appui long, puis F +"), [1.0, 7.0]), Sp(3),
          Tab(keys(CMD, 2, "Falcon (en plus de Fusion)"), [1.2, 6.8])]
    s += [H("Dans le spectre et Sentinel"), Tab(SPEC, [1.6, 6.4]), Sp(2),
          P("Dans le spectre et Sentinel, 9 ouvre l'historique, SK1 verrouille ou ouvre l'audio, SK2 met la fréquence en liste noire. Touches relevées dans le guide utilisateur de Falcon 4K v4.0.0 (fiche M04).", st_cap), Sp(3)]
    s += notes(5)

    # ---------------------------------------------------------------- 31 Sonic
    s += Fiche("k12", 9, "K12", "Firmware Sonic (Robby69400)", "Spectre rapide, ULTRA WATCH, historique et close call", "manuel")
    s += ident([
        ["Origine", "Fork de F4HWN avec du code de NTOIVOLA, egzumer et Dual Tachyon. Versions Sonic 1K et 4K. UV-K1 (USB-C) et versions RS232."],
        ["Dépôt", "github.com/Robby69400/Sonic (fichiers dans le dossier .DOWNLOAD_HERE : f4hwn.sonic1k / sonic4k, pilotes CHIRP 1024 et 4096 canaux, manuel)"],
        ["Version", "<b>V76</b> (15 novembre 2026), en trois tailles : Sonic 1K, 4K et 10K (canaux). Sonic 1K garde ses réglages dans son emplacement multiboot (ou celui choisi par SetCfg) ; plusieurs Sonic 4K partagent la même zone de canaux ; Sonic 10K entre en conflit avec les autres firmwares du multiboot : à n'utiliser que si nécessaire. Variante <b>SPOC V83</b> (29 novembre 2026, fichier f4hwn.spoc1k.v83.bin, mises au point jusqu'au 8 décembre) : récepteur <b>POCSAG</b> autonome, voir ci-dessous."],
        ["SPOC (POCSAG)", "Après le flash, remise à zéro complète (PTT + FN2 à l'allumage, 4 secondes). Dans CHIRP (pilote Sonic 1K), crée la liste de balayage 1 avec jusqu'à 30 canaux : la radio les balaie au démarrage et décode le POCSAG à 512 bauds (canal en AM) ou 1200 bauds (canal en FM). Les 200 derniers messages restent en flash externe (254 caractères au plus). 4 : filtre (messages courts, purement numériques, doublons) · * : nom ou fréquence, petite ou grande police · 2 : efface les messages · EXIT : VFO, retour au balayage par F + 7. LED : clignotement lent en balayage, jaune fixe pendant la réception, rapide quand un message n'est pas lu (fiche 46)."],
        ["Points forts", "Spectre à ~300 canaux/s avec 50 listes de scan et 50 bandes personnalisées (CHIRP), ULTRA WATCH ~600 canaux/s, historique de 200 détections, close call, pas de menu caché."],
        ["Limites", "Pas d'applications ; logo et calibration à gérer avec F4HWN."],
        ["Réinitialisation", "Allumer avec PTT + SK2 maintenus (écran d'avertissement, tenir 4 secondes)."],
        ["LED", "Rouge en émission, verte en réception, jaune clignotante pendant un scan ou un close call."],
    ])
    s += [H("Écran principal"), Tab(SONIC1, [2.6, 5.4])]
    s += [H("Dans le spectre / ULTRA WATCH"), Tab(SONIC2, [2.6, 5.4]), Sp(3)]
    s += notes(4)
    s += [P("Source : manuels Sonic et Sonic POCSAG (SPOC) et README du dépôt (firmware V76 et SPOC V83, vérifié le 8 décembre 2026).", st_cap)]

    # ---------------------------------------------------------------- 32 GOGUFW
    s += Fiche("k13", 9, "K13", "Firmware GOGUFW", "Messenger FSK entre radios, HEARD, Range Check", "vérifié en ligne (README 5.0.2)")
    s += ident([
        ["Origine", "Fork de F4HWN pour UV-K1 et UV-K5 V3 (PY32F071 et BK4829 seulement). Depuis la <b>5.0.0</b> (6 décembre 2026), il repose sur <b>F4HWN 7.0.0 Fusion</b> (avant : 6.3.0 avec une partie de la 7.0). Version stable : <b>5.0.2</b> (7 décembre 2026)."],
        ["Dépôt", "github.com/Gogu-Qs/GOGUFW-UV-K1-Messenger (release v5.0.2) ; manuel traduit : fiche M02"],
        ["Messenger", "Messages texte en FSK entre radios GOGUFW."],
        ["Autres fonctions", "HEARD, Auto Check, Range Check, CALLTX (mélodies), RF Log Lite, Full Watch, mémoires FM nommées."],
        ["Fichiers 5.0.2", "GOGUFW-5.0.2.bin, qui réunit l'exécutable et ses ressources assorties (UV Studio écrit l'exécutable en DFU, puis installe les ressources au redémarrage), et module CHIRP GOGUFW_5.0.2_chirp_module.py (1024 mémoires). Les applications FM VFO, FM Memory, Search, ACARS RX GOGU et APRS (Edit 1.3, RX 1.2, TX 1.9) sont à réinstaller depuis UV Studio."],
        ["Mise à jour", "Sauvegarde avec CHIRP avant la mise à jour et garde une image de récupération DFU. Utilise le module CHIRP de la même version : un ancien module peut écraser des réglages qu'il ne connaît pas. Messenger garde désormais 32 messages reçus, 16 envoyés et 8 brouillons en flash externe, conservés à l'extinction."],
        ["Applications", "64 emplacements d'applications (disposition de la v7), installées depuis la page Apps d'UV Studio ; multiboot et banques de configuration de la v7. API 4 officielle de F4HWN plus l'extension GOGU ; les anciennes applications GOGUFW prises en charge restent compatibles."],
        ["Nouveautés 5.0.0 à 5.0.2", "Passage sur F4HWN 7.0.0 (menus par catégories) ; F long verrouille aussi Messenger, HEARD, Range Check et la FM, réglage <b>SetLck</b> pour verrouiller ou non le PTT ; MENU sur le spectre bascule entre VFO et mémoires ; messages d'avant le redémarrage marqués OLD ; Action Picker retiré pour tenir en flash ; APRS Map peut mettre à jour la position du profil APRS TX. Spectre jusqu'à 1024 échantillons et ACARS RX sur 131,725 MHz AM gardés."],
    ])
    s += [H("Raccourcis (README 5.0.2)"), Tab([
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

    # ---------------------------------------------------------------- K14 Brass (ex-NR7Y CW, ex-« Apex »)
    s += Fiche("k14", 9, "K14", "Firmware Brass (ex-NR7Y CW)", "Firmware Morse : manipulateur iambic, Code Practice, RIT / XIT, multiboot", "doc. v2.0 en ligne")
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
