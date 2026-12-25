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
    s += Fiche("k08", 9, "K08", "Firmware Fusion (F4HWN)", "Le firmware de référence : installer la v8, touches, copier une radio avec AirCopy", "vérifié en ligne")
    s += ident([
        ["Origine", "Projet d'Armel (F4HWN) et muzkr pour UV-K1 et UV-K5 V3."],
        ["Dépôt", "github.com/armel/uv-k1-k5v3-firmware-custom (pilote CHIRP : github.com/armel/uv-k5-chirp-driver)"],
        ["Outils", "UV Studio (flash, calibration, Live Viewer), pilote CHIRP livré avec chaque version."],
        ["Points forts", "Spectre F + 5 (fiche K07), APRS, applications overlay (F + 7, fiche K10), menu caché 76 / 77 (SetNav). C'est la base de GOGUFW, Brass et Falcon."],
        ["Une seule édition (depuis la v8.0.0)", "<b>Fusion</b> est la seule édition publiée. <b>Service n'existe plus</b> : AirCopy (copie d'une radio à l'autre, par radio ou par câble) et Beam (envoi d'un canal) sont des applications à installer ; la sauvegarde et la restauration de la flash externe et le retour au firmware d'usine se font avec UV Studio, radio sous Fusion. Labs, FieldOps et Transfer avaient déjà disparu avec la v7."],
        ["Multiboot (depuis la v6.0.0)", "La flash externe garde une sauvegarde « Main » du premier firmware installé et <b>quatre emplacements</b> de firmware, chacun avec sa banque de configuration (menu SetCfg). Arrêt de la radio, MENU maintenu pendant l'allumage, relâche quand l'écran multiboot apparaît : UP / DOWN choisit, MENU restaure, EXIT quitte sans changer. Depuis la v7, chaque emplacement a aussi sa zone de 16 Ko pour les polices, les textes des menus et les QR codes (fiche K02). <b>Ne coupe jamais l'alimentation pendant une restauration.</b>"],
        ["Version", "<b>8.0.0</b> (22 décembre 2026) : fichier f4hwn.fusion.v8.0.0.bin, pilote CHIRP f4hwn.chirp.k1-k5v3.v8.0.0.py, 51 applications .app. Vérifie la dernière version avant de flasher."],
        ["Nouveautés v8", "<b>Réserve d'applications</b> de 768 Ko à la place des 64 emplacements fixes : jusqu'à 96 applications, qui peuvent être plus grosses (fiche K10). <b>APRS en arrière-plan</b> : la radio reçoit, garde un journal de 40 à 80 trames, accuse réception et envoie ta balise, application fermée (menus AprsRx, AprsAk, AprsBn, fiches K09 et 36). <b>MyCall</b> : un seul indicatif pour toutes les applications. <b>RfLog</b> : le journal RX/TX est éteint par défaut. Le spectre, le journal RF et AirCopy deviennent des applications : <b>sans Spectrum installée, F + 5 n'ouvre plus rien</b>. BatCal règle enfin dans le bon sens."],
        ["Installer la v8", "<b>Uniquement avec UV Studio à jour</b> (fiche 8) : il écrit le firmware, redémarre la radio, puis écrit les <b>ressources</b> (polices, textes des menus, QR codes). Garde le câble branché jusqu'à la confirmation. Si cette étape est coupée, l'écran reste vide : rallume la radio normalement, choisis le même .bin dans UV Studio et lance <b>Install firmware assets</b>. <b>Depuis la v7</b> : sauvegarde les canaux et la calibration, flashe, puis réinstalle toutes les applications en version v8 (celles de la v7 ne tournent pas) ; pas de remise à zéro. Charge ensuite le pilote CHIRP de la v8 et relis la radio avant toute modification. <b>Depuis le firmware d'usine ou une version d'avant la 5</b> : exporte les canaux en CSV (pilote CHIRP du firmware installé), sauvegarde la calibration, flashe, puis allume en tenant <b>PTT + touche latérale 1</b> et lance <b>RESET ALL</b> dans le menu caché ; recolle les canaux dans une image fraîchement lue."],
    ])
    s += [Sp(3), Note("Lire les tableaux.", LEGEND)]
    s += [H("Pavé numérique"), Tab(keys(PAVE, 1, "Fusion (F4HWN) : appui long, puis F +"), [1.0, 7.0])]
    s += [H("Touches de commande"), Tab(keys(CMD, 1, "Fusion"), [1.2, 6.8]), Sp(2),
          P("SetLck : KEYS verrouille le clavier ; KEYS + ACTIONS verrouille aussi les raccourcis latéraux et M Long ; KEYS + PTT verrouille l'émission ; KEYS + ACTIONS + PTT verrouille tout.", st_cap)]
    s += [CondPageBreak(60 * mm), H("Copier une radio : l'application AirCopy")]
    s += [P("Depuis la v8, AirCopy est une application : installe-la sur les deux radios avec UV Studio, dans la même version, avec le même firmware. Elle ne dialogue pas avec l'AirCopy des versions d'avant. Ce que la radio qui reçoit avait dans la partie choisie est remplacé : sauvegarde-la d'abord.")]
    s += Bul([
        "<b>Lancer</b> : F + 7, AirCopy, sur les deux radios. <b>1</b> choisit le sens (RX sur celle qui reçoit, TX sur celle qui envoie), <b>2</b> choisit la liaison (AIR par radio, LINK par câble).",
        "<b>Choisir quoi copier</b> avec NAV, la même chose sur les deux radios : une des huit tranches de 128 mémoires, Settings (réglages) ou All Mem+Set (tout). Par câble, FLASH 2M ajoute la copie de toute la flash externe.",
        "<b>Copier</b> : M sur la radio qui reçoit, puis M sur celle qui envoie. Attends la fin sur les deux écrans. Seuls les blocs différents sont transmis ; un bloc perdu est redemandé jusqu'à trois fois.",
        "<b>Par radio</b> : 434,500 MHz, FM étroite, puissance la plus basse, sans toucher à ton VFO. <b>Les deux radios émettent</b> (celle qui reçoit répond à chaque bloc) : vérifie que tu as le droit d'utiliser cette fréquence, et garde-les côte à côte.",
        "<b>Par câble</b> : prises K reliées, niveaux 3,3 V, TX de l'une vers RX de l'autre dans les deux sens, et masse avec masse (460 800 bauds).",
        "<b>FLASH 2M</b> écrase firmwares des emplacements, configurations, applications et logo de la radio qui reçoit ; sa calibration est gardée. EXIT la redémarre à la fin.",
        "<b>Beam</b> (autre application) envoie un seul canal ou le VFO à une radio compatible.",
    ])
    s += [Sp(3)] + notes(5)
    s += [P("Sources : wiki F4HWN (Recent changes, Button functions, AirCopy) et notes de version 8.0.0 (22 décembre 2026).", st_cap)]

    import cmenu as _cmenu
    s += _cmenu.story()

    # ---------------------------------------------------------------- 29 Fusion : applications overlay (ancienne édition Labs)
    s += Fiche("k10", 9, "K10", "Fusion (F4HWN) : applications overlay", "Lanceur F + 7 et applications installées avec UV Studio", "vérifié en ligne")
    s += ident([
        ["Origine", "Plateforme d'applications de F4HWN, apparue en v6.0.0 dans l'édition expérimentale Labs et intégrée à <b>Fusion</b> depuis la v7.0.0 (18 novembre 2026) : les applications sont rangées en flash externe et chargées dans 4 Ko de RAM au lancement ; depuis la v8, une grosse application se charge par morceaux."],
        ["Dépôt", "github.com/armel/uv-k1-k5v3-firmware-custom (même dépôt que Fusion)"],
        ["Lancement", "Règle d'abord le VFO de réception (modulation, fréquence). <b>F + 7</b> ouvre le lanceur : tape le numéro affiché de l'emplacement (un deuxième chiffre dans la seconde pour un numéro à deux chiffres), ou choisis avec NAV puis M. EXIT revient en arrière et rend le VFO d'avant."],
        ["Reprise", "À l'extinction, l'application ouverte est gardée et revient au prochain allumage (son état est noté en flash externe environ deux secondes après un changement). <b>EXIT maintenu à l'allumage</b> : démarrage sur l'écran principal."],
        ["Installation", "Avec UV Studio (fiche 8), radio allumée sous Fusion : page Apps, onglet Catalog (recherche, catégories, bouton pour tout installer), Install ; ou un fichier .app local. <b>Les applications de la v7 ne tournent pas en v8</b> : le lanceur affiche UPDATE APP, réinstalle celles de la v8 (51 officielles). Les réglages sont gardés si le nom ne change pas ; les historiques sont effacés par une mise à jour."],
        ["Place (v8)", "Une <b>réserve de 768 Ko</b>, en 192 pages de 4 Ko, remplace les emplacements fixes : une petite application prend 2 pages, une application avec historique (ACARS RX) 4, une grosse (APRS, Spectrum) ce qu'il lui faut. 96 applications au plus ; toutes les officielles tiennent ensemble. Rien à défragmenter."],
        ["Niveau d'API", "Chaque application déclare le niveau de services dont elle a besoin : 1 (v6.0.0), 2, 3 (v6.3.0), 4 (v7.0.0), <b>5 (v8.0.0)</b>. Le niveau 5 ajoute les applications en plusieurs pages, les journaux gardés à l'extinction, l'indicatif commun MyCall et la liaison série de la prise K. Le niveau 4 ajoute la lecture des 1024 canaux mémoire et des 24 listes de scan, le choix d'une mémoire en quittant, la puissance d'émission propre à l'application, la position GPS d'un K1Viewer (fiche K17) et les touches latérales. Même si une ancienne application se lance, prends celle qui est publiée avec ton firmware."],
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
    s += Fiche("k11", 9, "K11", "Firmware Falcon", "Spectre, cascade et zoom, SKIP MEM, Sentinel, Full Watch, veille multiliste, messages et POCSAG, radio FM", "guide utilisateur 4.1.0")
    s += ident([
        ["Dépôt", "github.com/P-E-lab/Falcon-firmware-UV-K1-K5v3 , auteur P-E-lab, licence Apache 2.0, sources complètes, attributions dans le fichier NOTICE. Dossiers firmware (fichiers .bin 1K et 4K), chirp (modules CHIRP) et docs (guide utilisateur en français, anglais, espagnol et russe)."],
        ["Version", "<b>Falcon 4K v4.1.0</b> (10 décembre 2026 ; fichiers f4hwn.falcon-4k.v4.1.0.bin et f4hwn.falcon-1k.v4.1.0.bin, modules CHIRP falcon4k / falcon1k.chirp.v4.1.0.py). UV-K5 V3 et UV-K1. Dérivé de Sonic, compatible F4HWN v7 (API niveau 4) et UV Studio. Nouveautés 4.1.0 : <b>décodeur POCSAG intégré</b> au VFO et au balayage (liste mémoire nommée POCSAG, 25 fréquences au plus, 512 et 1200 bauds détectés tout seuls, messages jusqu'à 230 caractères) ; mode <b>SGL SCOPE</b> (un VFO avec un petit spectre dessous) ; <b>bandes preset</b> P1 à P4 (1 et 3 pour changer, 7 pour enregistrer) ; menu ChSort. BAND SCAN et SPECTRE VFO sont supprimés pour faire la place."],
        ["Attention avec F4HWN v8", "<b>Ne mélange pas Falcon 4.1.0 et Fusion v8 dans le même multiboot.</b> Le guide de Falcon ne garantit que l'organisation mémoire de F4HWN 7.0.0. D'après les sources des deux projets, Falcon range ses modules dans la zone de la flash externe (0x18C000 à 0x1C7FFF) que la v8 donne à sa réserve d'applications (0x18A000 à 0x1C9FFF) : installer des applications v8 peut effacer des modules de Falcon, et l'inverse. Constat fait à la lecture du code, pas essayé sur une radio. Attends une version de Falcon annoncée pour la v8, ou reste en v7 avec lui."],
        ["Installation", "Emplacement principal : flashe le fichier avec UV Studio en mode DFU, puis attends la fin de l'installation automatique après le redémarrage. Emplacement multiboot : démarre sur F4HWN, supprime l'ancien emplacement Falcon s'il existe, installe Falcon sur un emplacement libre, éteins, démarre sur Falcon et attends la fin de l'installation. Testé par l'auteur avec l'organisation mémoire de F4HWN 7.0.0."],
        ["Applications fournies", "FGuide (touches de Falcon), FSystemInfos (informations système), FCatch 1.7 (capture des émetteurs proches, historique sauvegardé), <b>FKeys</b> (réattribue les appuis longs et les touches F + du VFO), FMessage et FMessageOption 4.1.0 (messagerie entre radios, à installer ensemble), FMorse (Morse à la lampe ou par radio), FirstAid (premiers secours ERC 2025, métronome de RCP), FSurvival (survie, balise SOS à la lampe). Elles se lancent par F + 5 dans Falcon ; dans ce menu, le numéro d'une application la choisit directement, comme dans F4HWN v7."],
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
        ["Décoder les bipeurs POCSAG", "Se placer sur une mémoire de la liste POCSAG, ou la balayer par appui long sur * (fiche 46) ; messages : action POCSAG sur F1, F2 ou M long"],
        ["Un VFO avec un petit spectre", "Action RXMOD, ou menu RxMode = SGL SCOPE"],
        ["Changer d'ensemble de bandes", "Dans le spectre ou Sentinel en BAND : 1 / 3 (presets P1 à P4), 7 pour enregistrer"],
        ["Seuil de squelch en dBm", "Menus SQLSCN et SQLHYS, ou F + gauche / droite"],
        ["Radio FM broadcast", "F + 0 ; neuf favoris, appui long 1 à 9 pour enregistrer"],
        ["Mode Falcon (discret, rétroéclairage éteint)", "Appui long sur 7 en SINGLE ou DUAL"],
    ], [4.2, 3.8])]
    s += [H("Pavé numérique et commandes"), Tab(keys(PAVE, 2, "Falcon : appui long, puis F +"), [1.0, 7.0]), Sp(3),
          Tab(keys(CMD, 2, "Falcon (en plus de Fusion)"), [1.2, 6.8])]
    s += [H("Dans le spectre et Sentinel"), Tab(SPEC, [1.6, 6.4]), Sp(2),
          P("Dans le spectre et Sentinel, 9 ouvre l'historique, SK1 verrouille ou ouvre l'audio, SK2 met la fréquence en liste noire. Touches relevées dans le guide utilisateur de Falcon 4K v4.1.0 (fiche M04).", st_cap), Sp(3)]
    s += notes(5)

    # ---------------------------------------------------------------- 31 Sonic
    s += Fiche("k12", 9, "K12", "Firmware Sonic (Robby69400)", "Spectre rapide, ULTRA WATCH, historique et close call", "manuel")
    s += ident([
        ["Origine", "Fork de F4HWN avec du code de NTOIVOLA, egzumer et Dual Tachyon. Versions Sonic 1K et 4K. UV-K1 (USB-C) et versions RS232."],
        ["Dépôt", "github.com/Robby69400/Sonic (fichiers dans le dossier .DOWNLOAD_HERE : f4hwn.sonic1k / sonic4k, pilotes CHIRP 1024 et 4096 canaux, manuel)"],
        ["Version", "<b>V76</b> (15 novembre 2026), en deux tailles : Sonic 1K et 4K (canaux). Sonic 10K, en conflit avec le multiboot, n'est plus proposé. Sonic 1K garde ses réglages dans son emplacement multiboot (ou celui choisi par SetCfg) ; plusieurs Sonic 4K partagent la même zone de canaux, que F4HWN v8 lui réserve toujours. Variante <b>SPOC SP8</b> (13 décembre 2026, fichier f4hwn.spoc1k.SP8.bin) : récepteur <b>POCSAG</b> autonome, voir ci-dessous. L'auteur prépare aussi deux applications pour Fusion v8, SonicSpectrum et SonicPOCSAG (dossier FusionApps du dépôt), pas encore annoncées comme terminées."],
        ["SPOC (POCSAG)", "Après le flash, remise à zéro complète (PTT + FN2 à l'allumage, 4 secondes). 200 canaux au plus. Dans CHIRP (pilote Sonic 1K), crée <b>trois listes de balayage</b> : 1 POC_512 (512 bauds), 2 POC_1200 (1200 bauds), 3 POC_ALPHA (1200 bauds en lisant tout comme du texte, là où l'on ne reçoit que des chiffres) ; la touche 7 passe d'une liste à l'autre. La radio balaie jusqu'à 30 canaux dès le démarrage. Les messages (254 caractères au plus) restent en flash externe, jusqu'à 500 de 50 caractères. 4 : filtre (messages courts, purement numériques, doublons) · * : nom ou fréquence, petite ou grande police · 1 : écoute · 2 : efface les messages · EXIT : VFO, retour au balayage par F + 7. LED : verte lente en balayage, jaune fixe pendant la réception, rouge rapide quand un message n'est pas lu (fiche 46)."],
        ["Points forts", "Spectre à ~300 canaux/s avec 50 listes de scan et 50 bandes personnalisées (CHIRP), ULTRA WATCH ~600 canaux/s, historique de 200 détections, close call, pas de menu caché."],
        ["Limites", "Pas d'applications ; logo et calibration à gérer avec F4HWN."],
        ["Réinitialisation", "Allumer avec PTT + SK2 maintenus (écran d'avertissement, tenir 4 secondes)."],
        ["LED", "Rouge en émission, verte en réception, jaune clignotante pendant un scan ou un close call."],
    ])
    s += [H("Écran principal"), Tab(SONIC1, [2.6, 5.4])]
    s += [H("Dans le spectre / ULTRA WATCH"), Tab(SONIC2, [2.6, 5.4]), Sp(3)]
    s += notes(4)
    s += [P("Source : manuels Sonic et Sonic POCSAG (SPOC) et README du dépôt (firmware V76 et SPOC SP8, vérifié le 25 décembre 2026).", st_cap)]

    # ---------------------------------------------------------------- 32 GOGUFW
    s += Fiche("k13", 9, "K13", "Firmware GOGUFW", "Messenger FSK entre radios, HEARD, Range Check", "vérifié en ligne (version 5.1.0)")
    s += ident([
        ["Origine", "Fork de F4HWN pour UV-K1 et UV-K5 V3 (PY32F071 et BK4829 seulement). Depuis la <b>5.0.0</b> (6 décembre 2026), il repose sur <b>F4HWN 7.0.0 Fusion</b> (avant : 6.3.0 avec une partie de la 7.0). Version stable : <b>5.1.0</b> (13 décembre 2026), toujours sur la v7."],
        ["Dépôt", "github.com/Gogu-Qs/GOGUFW-UV-K1-Messenger (release v5.1.0) ; manuel traduit : fiche M02"],
        ["Messenger", "Messages texte en FSK entre radios GOGUFW."],
        ["Autres fonctions", "HEARD, Auto Check, Range Check, CALLTX (mélodies), RF Log Lite, Full Watch, mémoires FM nommées."],
        ["Fichiers 5.1.0", "GOGUFW-5.1.0.bin, qui réunit l'exécutable et ses ressources assorties (UV Studio écrit l'exécutable en DFU, puis installe les ressources au redémarrage), et module CHIRP de la 5.1.0 (1024 mémoires). Les applications FM VFO, FM Memory, Search, ACARS RX GOGU et APRS (Edit 1.3, RX 1.2, TX 1.9) sont à réinstaller depuis UV Studio."],
        ["Mise à jour", "Sauvegarde avec CHIRP avant la mise à jour et garde une image de récupération DFU. Utilise le module CHIRP de la même version : un ancien module peut écraser des réglages qu'il ne connaît pas. Messenger garde désormais 32 messages reçus, 16 envoyés et 8 brouillons en flash externe, conservés à l'extinction."],
        ["Applications", "64 emplacements d'applications (disposition de la v7), installées depuis la page Apps d'UV Studio ; multiboot et banques de configuration de la v7. API 4 officielle de F4HWN plus l'extension GOGU ; les anciennes applications GOGUFW prises en charge restent compatibles."],
        ["Nouveautés 5.1.0", "<b>F + 2</b> fait défiler A, B et les canaux prioritaires C / D du Full Watch. Radiosondes : <b>Sonde Find</b> 0.15 balaie au pas de 5 kHz et range jusqu'à six signaux par force ; <b>Sonde MTS01</b> 1.17 décode la MTS01 (fiche 22). APRS Map et KISS TNC partent de la fréquence d'APRS Edit. Messagerie APRS (APRS MSG TX 0.6 et RX 0.8) en essai : la réception par radio n'est pas vérifiée, selon l'auteur. UV Studio lui propose les applications de la <b>v7.0.0</b>, pas celles de la v8. Le PTT marche de nouveau en AM au-dessus de 137 MHz : l'aviation est plus bas, et émettre en AM n'est permis que dans les bandes de ta licence."],
        ["Nouveautés 5.0.0 à 5.0.2", "Passage sur F4HWN 7.0.0 (menus par catégories) ; F long verrouille aussi Messenger, HEARD, Range Check et la FM, réglage <b>SetLck</b> pour verrouiller ou non le PTT ; MENU sur le spectre bascule entre VFO et mémoires ; messages d'avant le redémarrage marqués OLD ; Action Picker retiré pour tenir en flash ; APRS Map peut mettre à jour la position du profil APRS TX. Spectre jusqu'à 1024 échantillons et ACARS RX sur 131,725 MHz AM gardés."],
    ])
    s += [H("Raccourcis (README 5.1.0)"), Tab([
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
    s += Fiche("k14", 9, "K14", "Firmware Brass (ex-NR7Y CW)", "Firmware Morse : manipulateur iambic, Code Practice, RIT / XIT, multiboot", "dépôt v3.1 en ligne")
    s += ident([
        ["Origine", "Firmware CW (Morse) de NR7Y, nommé <b>Brass</b> depuis la v2.0 (appelé « Apex » dans les éditions précédentes de ce guide). Basé sur F4HWN <b>v7.0.0</b> depuis la v3.0 (v6.3.0 avant). UV-K1 et UV-K5 V3."],
        ["Dépôt", "github.com/briand/uv-k1-k5v3-firmware-custom (doc. : briand.github.io/cw-firmware-docs, traduite dans la fiche M03)"],
        ["Version", "<b>v3.1</b> (22 décembre 2026 ; v3.0 la veille) : un .bin qui contient aussi les polices et les textes, et le module CHIRP de la même version. <b>Plus de fichier .uf2</b>."],
        ["Calibration : à refaire", "Sous Brass ou NR7Y <b>jusqu'à la v2.0</b>, UV Studio et UV Tools lisaient et écrivaient la calibration <b>à la mauvaise adresse</b>. Une sauvegarde faite sous ces versions n'est pas ta calibration : jette-la et refais-en une sous Brass v3.0 ou plus, ou sous Fusion. Si tu en as restauré une, la vraie calibration n'a pas bougé, mais les <b>canaux 481 à 512</b> ont été écrasés : vérifie-les."],
        ["Nouveautés 3.0 et 3.1", "<b>CWenun</b> : la radio lit ses menus en Morse, pour s'en servir sans l'écran (allumer en tenant la touche latérale 2 seule l'active ; la radio envoie RRR quand elle est prête) ; action <b>CW READ ITEM</b>. Tonalité locale sans claquements, retour en réception plus doux, fin de signe adoucie à pleine puissance. Colonne CW Keyer dans CHIRP. Applications : prends celles de F4HWN <b>v7.0.0</b>."],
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
          P("1) Sauvegarde la calibration (nom du fichier = numéro de série de la radio). 2) Allume en maintenant PTT (LED allumée, écran noir). 3) Flashe <b>avec UV Studio</b> (fichier local) et laisse-le finir ses trois étapes : firmware, redémarrage, ressources. Avec un autre outil, ou si on débranche avant la fin, l'écran reste noir : rien n'est cassé, recommence avec UV Studio. Le flashage met aussi à jour l'emplacement Main du multiboot (fiche K02).")]
    s += [P("<b>CHIRP-next</b> : active Help > Developer Mode (une fois), puis File > Load Module avec le module de la même version que le firmware. Radio > Download from radio : fabricant Quansheng, modèle « UV-K1 & UV-K5 V3 (F4HWN Fusion) », variante <b>Brass</b>. Le module n'est chargé que pour la session : recharge-le à chaque ouverture. Les modèles Quansheng intégrés ne gèrent pas les réglages CW. Le module v2.0 refuse d'écrire sur un firmware v1.x : flashe d'abord.")]
    s += [H("Touches CW"), Tab(CW, [2.0, 6.0]), Sp(3)]
    s += notes(5)
    import csifw as _csifw
    s += _csifw.fw()
    return s
