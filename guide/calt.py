# -*- coding: utf-8 -*-
"""Livret à part : les firmwares pour UV-K1 / UV-K5 V3, avec leurs compatibilités (multiboot, applications Fusion).
Sources : pack de firmwares de Dim0s (github.com/Dim0s/quansheng-UV-K5v3-K1-firmware-pack, relevé le 4 novembre 2026),
dépôts et notices des projets cités. IJV est volontairement absent (ni libre, ni gratuit)."""
from lib import *
from reportlab.platypus import CondPageBreak

CH = 14
OUI, NON, NSP = "oui", "non", "?"


def l01():
    s = Fiche("l01", CH, "L01", "Quel firmware pour quoi ? Les compatibilités",
              "Tous les firmwares connus pour UV-K1 et UV-K5 V3, ce qu'ils font, et s'ils vont avec le multiboot et les applications de Fusion",
              "relevé le 25 décembre 2026")
    s += [Note("Pourquoi ce livret.",
               "Le livre principal ne détaille que les firmwares de la famille <b>F4HWN</b> et ceux qui s'installent dans son <b>multiboot</b>. Il en existe beaucoup d'autres. "
               "Ce livret les recense pour <b>éviter les bêtises</b> : flasher un firmware qui efface ton multiboot, perdre tes applications, ou mettre sur ta radio un firmware fait pour une autre version de carte. "
               "Les informations viennent surtout du pack de firmwares de Dim0s et des dépôts des auteurs : un « ? » veut dire « non vérifié ». Avant de flasher, relis toujours la page du projet.")]
    s += [Sp(2), H("Les deux questions à se poser")]
    s += Bul([
        "<b>Multiboot</b> : le firmware peut-il s'installer dans un emplacement du multiboot de F4HWN (MENU maintenu à l'allumage, fiche K02 du livre), à côté de Fusion ? Si c'est « non », il <b>remplace</b> tout le firmware de la radio, multiboot compris.",
        "<b>Applications Fusion</b> : peut-il lancer les applications overlay installées avec UV Studio (fiche K10 du livre) ? Si c'est « non », elles restent dans la mémoire mais ne servent pas tant que ce firmware tourne.",
    ])
    s += [CondPageBreak(60 * mm), H("Dans le livre principal")]
    s += [Tab([
        ["Firmware", "Ce qu'il fait", "Multiboot", "Applications Fusion"],
        ["Fusion (F4HWN v8)", "la référence, en une seule édition depuis la v8 : spectre, Full Watch, APRS en arrière-plan, applications overlay (fiches K08 et K10), copie d'une radio avec AirCopy", "oui (c'est lui qui le fournit)", "oui (API 5)"],
        ["GOGUFW (Gogu-Qs)", "Messenger, HEARD, Range Check, RF Log Lite ; depuis la version 5, sur la base F4HWN v7 (fiche K13)", "oui", "oui, celles de la v7 (API 4 + extension GOGU)"],
        ["Brass (NR7Y)", "CW complète, manipulateur iambique, paddle, menus lus en Morse (fiche K14) ; <b>calibration sauvegardée sous la v2.0 ou avant : à refaire</b>", "oui (depuis v2.0)", "oui, celles de la v7 (F + 7)"],
        ["F4HWN Si4732 (IOTCU)", "récepteur Si4732 de la carte IOTCU (fiche K15)", "oui (version MB)", NSP],
        ["Sonic (Robby69400)", "spectre, Ultra Watch, 1000 ou 4000 canaux (fiche K12) ; SPOC SP8 : récepteur POCSAG", "oui", "non (pas d'applications overlay)"],
        ["Falcon 4K", "Sentinel, Full Watch, cascade et zoom du spectre, décodeur POCSAG intégré (fiche K11)", "oui avec F4HWN v7 ; <b>pas avec la v8</b> : zones mémoire en conflit (fiche K11)", "celles de la v7 (64 emplacements)"],
    ], [2.3, 2.9, 1.3, 1.5])]
    s += [CondPageBreak(70 * mm), H("Les firmwares alternatifs")]
    s += [Tab([
        ["Firmware", "Base", "Ce qu'il fait", "Multiboot", "Applications Fusion"],
        ["N7SIX (ApeX, ApeXLabs)", "F4HWN", "édition ApeXLabs décrite en K03 et fournie dans le Kit (Firmwares et CHIRP) ; version 7.6.13 (14 novembre 2026) : spectre avec waterfall, décodage Morse sur la radio, encodage d'un texte tapé en Morse ; l'édition ApeXLabs lance des applications installées avec UV Studio (F + 7) ; Roger MDC-1200 (trois vrais paquets FFSK) ; indicateur de batterie corrigé", "oui", "oui (édition ApeXLabs, F + 7)"],
        ["F4HWN 8K (busybin)", "F4HWN 6.3.0", "fenêtre d'application de 8 Ko au lieu de 4 Ko, pour de plus grosses applications ; outil de flashage à lui", "oui", "en partie : celles de niveau d'API 3 ou moins ; ses applications 8K ne marchent pas ailleurs"],
        ["BD1AHN", "F4HWN 5.8.0", "trois VFO : PTT émet sur le premier, FN1 sur le deuxième, FN2 sur le troisième", NSP, NSP],
        ["deltafw (qshosfw, OpenTaiko)", "F4HWN", "version 1.6.0 (19 février 2026), GPLv3, github.com/qshosfw/deltafw-k1-k5v3, de l'organisation OpenTaiko (« firmwares libres pour radios Quansheng » ; groupe Telegram des développeurs, en anglais : t.me/quansheng_uvk5_en_dev) : correctif AM, spectre (F + 5), interface modernisée, touches configurables, AirCopy (copie des réglages par radio), application Mémoires avec saisie T9 ; selon l'édition compilée : mot de passe à l'allumage, mémoires chiffrées, décodage Morse. Éditions Fusion (radios à mémoire étendue) et Custom ; flashage avec UVTools2. Les sources prévoient aussi des éditions toutes prêtes : Default ; Pro (sans jeux ni bips, communications discrètes) ; Ham (spectre, manipulateur CW, DTMF, 1750 Hz, météo NOAA) ; Survive (urgence et survie : lampe, alarme, fonctions de secours, sans spectre ni radio FM) ; Explorer (spectre avec cascade, balayage rapide, réception large) ; Barebones (le minimum, pour la stabilité). En préparation dans le dépôt, pas encore publiée : version 1.8.7, avec la messagerie maillée Hermes (paquets AFSK 1200) dans les éditions Ham et Dev. Selon le pack de Dim0s (20 novembre 2026), deltafw n'évoluera plus : l'auteur prépare un nouveau firmware, écrit en Rust. <b>Dépôt archivé (lecture seule) par son auteur le 17 novembre 2026.</b>", "non (aucune trace dans les sources)", "non"],
        ["E25WOP", "F4HWN 5.8.0", "décodage Morse sur la radio (application CW TX/RX, F + 7), manipulateur iambique par USB-C", NSP, NSP],
        ["Karina v3 (autumn1rain)", "mod de fagci v1.2.1", "le spectre le plus rapide (plages ou plusieurs bandes) ; module CHIRP à lui ; UV-K5 V3, UV-K1 et UV-K1(8) ; version 2026.11.22 ; manuel et guide d'installation en anglais et en russe ; Apache 2.0", "non", "non"],
        ["KA50 · KA52 (série « KA », OURO)", "lignée Robzyl (Robby69400 et Zylka, d'après ses remerciements), avec du code de F4HWN", "auteur russe OURO (igimalek, chaîne YouTube IMOUROBOROS) ; jugés dépassés par l'auteur, KA50 et KA52 sont passés dans les archives de Dim0s (github.com/Dim0s/Archive) le 13 novembre 2026 ; KA52 : sources publiques sur github.com/igimalek/FW-KA52-K1-K5V3 (en-têtes Apache 2.0 de Dual Tachyon, OneOfEleven, F4HWN, muzkr ; pas de fichier LICENSE à la racine), dernière mise à jour en avril 2026 ; spectre rapide sur plages, listes et plusieurs bandes, bandes nommées, module CHIRP", "non", "non"],
        ["KA52M « Interceptor » (K-52)", "suite de KA50 et KA52", "<b>attention</b> : d'après le pack de Dim0s, après le flashage par-dessus un autre firmware, le VOX se met parfois en marche tout seul et la radio émet à pleine puissance ; coupe-le par F + 5, et flashe avec l'antenne en place. Version 8.6 (décembre 2026), seulement en fichiers .bin (pack de Dim0s). Deux familles : 2 VFO, ou 3 VFO en deux banques (A-B-C et D-E-F, soit 6 VFO). Depuis la 8.3, deux fichiers seulement (2 VFO et 3 VFO), et l'outil UV AIR TOOL de l'auteur compose une version à la carte. Éditions de la 7.5 : sans lettre (lanceur d'applications F + 0 ou F + FN2 selon l'édition), H et D (deux affichages de la radio FM), W (écran déporté « KA viewer » par USB-C ou câble Kenwood, avec les programmes UV AIR et UV AIR DROID du même auteur). Spectre qui filtre le bruit, sur plages, listes ou plusieurs bandes réglables sur la radio ; historique des fréquences captées ; FM, AM, DSB, NFM, CW ; Morse : texte tapé envoyé en CW ou manipulation au PTT, décodage par application externe ; second PTT pour le VFO inactif ; répondeur automatique qui renvoie le niveau reçu en dBm ; brouilleur (Scrambler) dans certaines éditions : voir L02. Les 12 applications « OURO » sont de nouveau dans le pack : 9 jeux, un calcul d'antenne (OUROANT), une calculatrice et un minuteur, installés avec UV AIR", "non", "non (lanceur et applications propres)"],
        ["PrepperRadio", "?", "messagerie FSK (600, 1200, 2400 bauds, FFSK) avec accusé de réception, carnet de contacts, envoi depuis un clavier d'ordinateur ; chiffrement annoncé", "non", "non"],
        ["Calypso (OURO)", "F4HWN 4.3.2", "affichage d'un seul VFO possible, spectre simple et lent, icônes de mode, FM, AM, USB ; VOX, brouilleur (voir L02) et correctif AM remis, jeu retiré ; puissance Low1 à Low5, MID, HIGH ou OFF par canal", "non", "non"],
        ["HAWK (fagci)", "k1-fw de fagci", "version alpha centrée sur l'analyseur de spectre et le balayage (pré-filtre par AGC RSSI, menu de réglage des registres) ; pilote Si4732 visible dans les sources, pas encore fonctionnel selon le pack", "non", "non"],
        ["Matoz (spm81)", "ancien F4HWN", "spectre avec cascade simple et balayage de listes (lent), FM, AM, USB, CW, BYP, RAW, appel sélectif, calculatrice, jeux", "non", "non"],
        ["CECHWN (fastenaught-byte)", "F4HWN 8.0.0 Fusion", "Fusion plus le récepteur HF Si4735 du firmware CEC (radio modifiée avec une puce Si473x) : écran HF par F + 0 depuis le VFO, MENU choisit le champ (bande, pas, gain, largeur, BFO), SIDE1 / SIDE2 le règlent, F : FM / AM ou LSB / USB / CW, 4 lance CW Decode, saisie directe au 100 Hz près en BLU, S-mètre en dBµV ; F + 5 ouvre l'application Spectrum ; réglages SetCW, SetDemo et SetCLK ; APRS en arrière-plan désactivé. Apache 2.0. <b>Ne fonctionne pas avec la carte IOTCU</b> sur UV-K1 : le Si4732 reçoit (diode verte) mais aucun son ne sort, en FM comme en HF (essai de l'auteur du livre avec la 7.1.8, 10 décembre 2026) ; garder le firmware d'IOTCU", "oui", "oui, celles de la v8 (API 5)"],
        ["Look4Sat L4S (Iu-yang1)", "F4HWN 6.3.0 + Brass (NR7Y CW)", "firmware satellite et CW : correction Doppler séparée en réception et en émission (encadré Doppler, fiche 42 du livre), 56 profils de satellites, spectre d'une bande satellite (application SatBand, depuis la 2.0.3), commande CAT par USB (téléphone Android en OTG), PTT depuis le téléphone, installateur web à lui ; Apache 2.0", "oui", NSP],
        ["TechnikWeber (APRS)", "F4HWN Fusion", "messagerie APRS en tâche de fond : boîte aux lettres en flash externe gardée à l'extinction, bip et enveloppe à chaque message, accusés de réception automatiques, réponses en T9 ; <b>version bêta, non testée sur radio par l'auteur</b> (pas dans le Kit) ; Apache 2.0", "oui", NSP],
        ["Dondji (EthanYan6)", "F4HWN", "firmware pour UV-K1 et UV-K5 / K6 V3, cité par UV Studio dans ses projets tiers ; Apache 2.0", "non (aucune trace dans les sources)", "non"],
    ], [1.6, 1.0, 3.2, 1.0, 1.2])]
    s += [P("« non » pour le multiboot veut dire que le pack ne les range pas parmi les firmwares compatibles ; vérifie sur la page de chaque projet. IJV n'est pas listé : il n'est ni libre ni gratuit.", st_cap)]
    s += [CondPageBreak(80 * mm), H("Versions, dates, radios et liens")]
    s += [P("Dernière version connue au jour du relevé, date de sa publication, radios prévues par l'auteur, et où la trouver. "
            "« Pack de Dim0s » : github.com/Dim0s/quansheng-UV-K5v3-K1-firmware-pack, dossier du même nom. Le pack précise que tous ses firmwares "
            "sont pour l'UV-K5 V3, l'UV-K1 et les radios à chargeur d'amorçage (bootloader) 7.x ; jamais pour l'UV-K5 V1.")]
    s += [Tab([
        ["Firmware", "Version · date", "Radios", "Où le trouver"],
        ["Fusion (F4HWN)", "8.0.0 · 22 décembre 2026 (édition Service arrêtée)", "UV-K1, UV-K5 V3", "github.com/armel/uv-k1-k5v3-firmware-custom ; UV Studio : armel.github.io/uvstudio"],
        ["GOGUFW", "5.1.0 · 13 décembre 2026 (base F4HWN v7)", "UV-K1, UV-K5 V3", "github.com/Gogu-Qs/GOGUFW-UV-K1-Messenger"],
        ["Brass (NR7Y)", "v3.1 · 22 décembre 2026 (base F4HWN v7)", "UV-K1, UV-K5 V3", "github.com/briand/uv-k1-k5v3-firmware-custom"],
        ["F4HWN Si4732 (IOTCU)", "8.0.0 b01 · vue le 25 décembre 2026 (7.0.0 b05 dans le pack)", "UV-K1 et UV-K18 avec la carte IOTCU", "k1.iotcu.cn ; pack de Dim0s (IOTCU)"],
        ["Sonic", "V76 · 15 novembre 2026 ; SPOC SP8 (POCSAG) · 13 décembre 2026", "UV-K1, UV-K5 V3", "github.com/Robby69400/Sonic"],
        ["Falcon 4K", "4.1.0 · 10 décembre 2026", "UV-K1, UV-K5 V3", "github.com/P-E-lab/Falcon-firmware-UV-K1-K5v3"],
        ["N7SIX (ApeX, ApeXLabs)", "7.6.13 · 14 novembre 2026", "UV-K1, UV-K5 V3", "github.com/N7SIX/UV-K1Series_ApeX-Edition_v7.6.0 ; pack de Dim0s (N7SIX)"],
        ["F4HWN 8K (busybin)", "v6.3.0 · 22 octobre 2026", "UV-K1, UV-K5 V3 (version 8 Ko)", "github.com/busybin/uv-k1-k5v3-firmware-f4hwn-8k"],
        ["BD1AHN", "sur F4HWN 5.8.0 · dans le pack depuis le 1er novembre 2026", "UV-K1, UV-K5 V3", "pack de Dim0s (BD1AHN) ; deux fichiers : celui de l'auteur et une version « fast-RX » refaite par Dim0s"],
        ["deltafw", "1.6.0 · 19 février 2026 (dépôt archivé le 17 novembre 2026)", "UV-K1, UV-K5 V3, testé sur UV-K1(8)", "github.com/qshosfw/deltafw-k1-k5v3 ; pack de Dim0s (Delta)"],
        ["E25WOP", "sur F4HWN 5.8.0 · dans le pack depuis le 31 octobre 2026", "UV-K1, UV-K5 V3", "pack de Dim0s (E25WOP) : compilé par Dim0s depuis les sources, l'auteur ne publie pas de fichier"],
        ["Karina v3", "2026.11.22 · 22 novembre 2026", "UV-K1, UV-K1(8), UV-K5 V3", "github.com/autumn1rain/karina-v3-k1 (site autumn1rain.github.io/karina-v3-k1)"],
        ["KA50 · KA52", "avril 2026 · archivés le 13 novembre 2026", "UV-K1, UV-K5 V3", "github.com/igimalek/FW-KA52-K1-K5V3 ; github.com/Dim0s/Archive"],
        ["KA52M « Interceptor »", "8.6 · décembre 2026 (dans le pack)", "UV-K1, UV-K5 V3", "pack de Dim0s (KA52M), fichiers .bin seulement"],
        ["PrepperRadio", "v2026-11-17 · 17 novembre 2026", "UV-K1, UV-K5 V3", "pack de Dim0s (PrepperRadio) ; s'installe avec le programme de l'auteur, PrepperDock"],
        ["Calypso (OURO)", "1.7.0 · dans le pack depuis le 31 octobre 2026", "UV-K1 et UV-K5 V3 (un fichier pour chacune)", "pack de Dim0s (Calypso) ; sur F4HWN 4.3.2"],
        ["HAWK (fagci)", "alpha du 19 juillet 2026", "UV-K1", "github.com/fagci/k1-fw ; pack de Dim0s (HAWK)"],
        ["Matoz", "V1.35.1D · dans le pack depuis le 31 octobre 2026", "UV-K1, UV-K5 V3", "github.com/spm81 (outil de l'auteur : spm81.github.io/Multi-UVTools) ; pack de Dim0s (Matoz)"],
        ["CECHWN", "8.1 · 23 décembre 2026", "UV-K1 et UV-K5 V3 modifiées avec une puce Si473x ; pas de son avec la carte IOTCU", "github.com/fastenaught-byte/UVK5-K1V3-FIRMWARE-CUSTOM-CEC-F4HWN"],
        ["Look4Sat L4S", "2.0.3 · 15 décembre 2026", "UV-K1, UV-K5 V3", "github.com/Iu-yang1/uv-k1-k5v3-firmware-custom-look4sat"],
        ["TechnikWeber (APRS)", "0.4.0 bêta 2 · 24 novembre 2026", "UV-K1, UV-K5 V3", "github.com/TechnikWeber/uv-k1-k5v3-firmware-custom"],
        ["Dondji", "5.3.1 · octobre 2026", "UV-K1, UV-K5 / K6 V3", "github.com/EthanYan6/Dondji"],
    ], [1.6, 2.0, 1.5, 3.1])]
    s += [P("Dates des versions publiées (tags GitHub) ; pour les fichiers qui n'existent que dans le pack de Dim0s, date de leur arrivée dans le pack. "
            "Les dépôts changent vite : relis la page du projet avant de flasher.", st_cap)]
    s += [CondPageBreak(60 * mm), H("Karina en détail")]
    s += [P("D'après le manuel anglais du projet (version 2026.11.02). Karina remplace tout le firmware : pas de multiboot, pas d'applications Fusion. Le manuel complet, traduit du russe, est la fiche M07 de l'annexe Manuels du livre.")]
    s += Bul([
        "<b>Spectre</b> très rapide sur une plage, des canaux ou plusieurs bandes, avec une « vue détaillée » qui se cale sur la fréquence active et une liste <b>Loot</b> des fréquences trouvées (4 long), avec liste noire jusqu'à l'arrêt.",
        "<b>Capture en arrière-plan</b> (1 long, symbole x) : la radio repère une fréquence active pendant que tu écoutes autre chose.",
        "<b>Double veille</b> (menu DW) : l'autre bande peut aussi balayer la liste de balayage.",
        "<b>Balayage</b> : trois listes (la troisième prend toute la mémoire), deux canaux prioritaires par liste (F + 9).",
        "<b>Réception</b> FM, AM et BLU (menu Modulat), CAG pour l'AM (menu AM_fix), volume dynamique (9 long).",
        "<b>Sous-tons</b> : le CTCSS ou DCS reçu s'affiche, et F + 0 très long reprend celui de la dernière réception.",
        "<b>Émission</b> : correction de fréquence par AFC pour le décalage Doppler (satellites), tonalité 1750 Hz, VOX, durée maximale (TxTime), blocage sur canal occupé (BusyCL).",
        "<b>Fonctions à ne pas utiliser</b> : brouilleur analogique, balises automatiques et « randomiseur » de fréquence : voir L02, point 4.",
    ])
    s += [CondPageBreak(40 * mm), H("Historique du suivi")]
    s += [Tab([
        ["Date", "Changement"],
        ["5 novembre 2026", "Karina v3 (version 2026.11.02) ajouté ; Falcon a son dépôt GitHub (P-E-lab, Apache 2.0, version 3.1.1)"],
        ["6 novembre 2026", "KA52M : les 12 applications OURO sont retirées du pack de Dim0s ; Temp 433 passe en 0.4 dans le pack"],
        ["7 novembre 2026", "Aucune nouvelle version publiée (Fusion 6.3.0, Sonic V75, GOGUFW 3.6.0, Falcon 3.1.1, Karina 2026.11.02). Falcon retire de son dépôt une ancienne version anglaise de ce guide. Pack de Dim0s : nouveaux fichiers IJV seulement"],
        ["12 novembre 2026", "Falcon 3.2.0 (cascade et zoom du spectre, VFO BAND SCAN ; guide français d'origine en fiche M04) ; GOGUFW 3.6.3 (ACARS RX et APRS, spectre jusqu'à 1024 échantillons) ; Brass v2.0 (ex-NR7Y CW) ; deltafw 1.6.0 (dépôt qshosfw, GPLv3) ; Karina inchangé (2026.11.02)"],
        ["13 novembre 2026", "KA52M (« K-52 ») détaillé : version 7.5, éditions 2 VFO et 3 VFO, sans lettre, H, D et W ; les applications OURO sont revenues dans le pack ; dépôt des sources de KA52 (igimalek)"],
        ["14 novembre 2026", "N7SIX 7.6.13 : l'édition ApeXLabs lance les applications de Fusion (F + 7) ; KA50 et KA52 archivés, KA52M reste ; liste des applications OURO ; firmware IOTCU 6.3.0 b02 dans le pack"],
        ["15 novembre 2026", "deltafw détaillé : organisation OpenTaiko, éditions prêtes à compiler (dont Survive), version 1.8.7 et messagerie Hermes en préparation ; rien de neuf ailleurs (UV Studio 2.6.0, Fusion 6.3.0 ; Sonic V75, avec un décodeur POCSAG en préparation)"],
        ["19 novembre 2026", "<b>F4HWN v7.0.0</b> (18 novembre) : deux éditions seulement, Fusion (avec les applications overlay, 64 emplacements, 49 applications) et Service (AirCopy, Beam, sauvegarde de la flash, retour au firmware d'usine) ; Labs, FieldOps et Transfer arrêtées ; flash uniquement avec UV Studio à jour (2.7.0), ressources comprises. Sonic V76 et V77 SPOC (balayage POCSAG). IOTCU 7.0.0 b00. Pack de Dim0s : dossier F4HWN v7.0.0 avec les applications officielles et 22 applications des utilisateurs. Falcon 4.0.0 (19 novembre : SKIP MEM, POCSAG Scan, API niveau 4, nouvelle mémoire externe). Rien de neuf pour GOGUFW, Brass, N7SIX, F4HWN 8K, deltafw, Karina, HAWK"],
        ["20 novembre 2026", "fusion-community : SMS for fun 2.3 (messages texte entre radios) et Sonde DFM17 0.1 (radiosondes Graw DFM17 et DFM09). Falcon 4.0.0 republié : dans le menu des applications, le numéro choisit directement l'application. Pack de Dim0s : Falcon 4.0.0, SMS for fun et Sonde DFM17 ; deltafw, selon le pack, n'évoluera plus : l'auteur prépare un nouveau firmware, écrit en Rust. Rien de neuf pour UV Studio 2.7.0, F4HWN v7.0.0, Sonic, GOGUFW, Brass, Karina"],
        ["8 décembre 2026", "<b>GOGUFW 5.0.2</b> sur la base F4HWN v7 ; nouveaux firmwares CECHWN 7.1.8 (Fusion + récepteur HF Si4735), Look4Sat L4S (satellites et CW), TechnikWeber (messagerie APRS, bêta), Dondji ; deltafw archivé par son auteur (17 novembre) ; Sonic SPOC V83 (récepteur POCSAG) ; UV Studio 3.0.0 (page des projets tiers) ; IOTCU 7.0.0 b02 ; Karina 2026.11.22 ; colonne multiboot vérifiée dans les sources pour chaque nouveau firmware"],
        ["25 décembre 2026", "<b>F4HWN v8.0.0</b> (22 décembre) : une seule édition, réserve de 768 Ko pour les applications (celles de la v7 sont à réinstaller), APRS en arrière-plan, AirCopy, Spectrum et RF Log en applications ; <b>UV Studio 4.0.0</b> (25 décembre). Brass v3.1 (base v7 ; calibration à refaire si elle vient de la v2.0 ou avant) ; Falcon 4.1.0 (décodeur POCSAG intégré ; à ne pas mélanger avec la v8) ; GOGUFW 5.1.0 (radiosondes) ; CECHWN 8.1 (base v8, UV-K1 comprise) ; Look4Sat L4S 2.0.3 ; Sonic SPOC SP8, Sonic 10K retiré ; IOTCU 8.0.0 b01 ; KA52M 8.6 dans le pack. Rien de neuf : N7SIX 7.6.13, Karina, F4HWN 8K, TechnikWeber, Dondji, HAWK"],
    ], [2.0, 6.0])]
    return s


def l02():
    s = Fiche("l02", CH, "L02", "Avant de flasher : les règles pour ne rien casser",
              "Calibration, version de la carte, outils, et ce que dit la loi sur les fonctions de ces firmwares",
              "conseils")
    s += [H("1. Sauvegarder la calibration")]
    s += [P("La calibration est propre à chaque radio : si elle est perdue, la puissance, le S-mètre et la batterie sont faux, et elle ne se récupère pas. Sauvegarde-la avant le premier flashage, avec UV Studio (fiche 8 du livre) ou l'outil du projet, et range le fichier sous le numéro de série de la radio. "
            "Certains firmwares (Karina) demandent d'écrire leur propre calibration après le flashage : garde quand même la tienne.")]
    s += [H("2. Vérifier la version de la radio")]
    s += Bul([
        "Ces firmwares visent les radios à <b>bootloader 7</b> : UV-K1, UV-K1(8) « Mini Kong » et UV-K5 V3 (microcontrôleur PY32F071).",
        "Un firmware fait pour une version de carte peut <b>bloquer</b> une autre version. Les UV-K5 d'avant (V1) ont leurs propres firmwares, à ne pas confondre (le livre n'en parle pas).",
        "Le premier chiffre du bootloader, affiché en mode de flashage par certains outils, indique la version de la radio.",
    ])
    s += [H("3. Choisir le bon chemin")]
    s += [Tab([
        ["Si le firmware est…", "Alors"],
        ["compatible multiboot", "installe-le dans un emplacement libre depuis la page Firmware Slots d'UV Studio : Fusion et tes applications restent en place ; MENU maintenu à l'allumage pour choisir"],
        ["non compatible", "il remplace tout : flashe en mode DFU (PTT maintenu à l'allumage). Pour revenir à Fusion, il faudra reflasher F4HWN, puis réinstaller le multiboot et les applications"],
        ["à fichier « .packed.bin »", "c'est le format de l'outil officiel de Quansheng ; les fichiers « .bin » simples vont avec UV Studio, k5prog ou les outils web"],
    ], [2.4, 5.6])]
    s += [H("4. La loi")]
    s += Bul([
        "<b>Chiffrement</b> : chiffrer des messages est <b>interdit sur les bandes radioamateur</b>, en France comme presque partout. Les messageries chiffrées (PrepperRadio, certaines applications) ne doivent donc pas servir à émettre sur ces bandes. "
        "Chiffrer les canaux <i>enregistrés</i> dans la radio (Delta) ne pose pas ce problème : rien n'est émis.",
        "<b>Émission</b> : un firmware « déverrouillé » ne donne aucun droit. N'émets que sur les fréquences, puissances et modes de ta licence, ou en PMR446 avec une radio conforme.",
        "<b>Karina</b> : trois fonctions sont à laisser éteintes. Le <b>brouilleur analogique</b> (menu Scrambl, symbole SCR) rend la parole incompréhensible : c'est un codage, interdit sur les bandes radioamateur. Les <b>balises automatiques</b> (F + 1, 2 ou 3 très long, symbole RXTX) émettent seules quand un appel arrive : une station qui émet sans opérateur demande une autorisation particulière. Le <b>randomiseur</b> (F + 8 très long, symbole r) émet sur des fréquences et à des puissances tirées au hasard, micro coupé : c'est du brouillage, interdit partout.",
        "<b>Écoute</b> : les règles du livre principal (« Respecter la loi ») valent aussi ici.",
    ])
    s += [H("5. Où trouver ces firmwares")]
    s += [Tab([
        ["Source", "Adresse"],
        ["Pack de firmwares de Dim0s (la plupart des alternatifs)", "github.com/Dim0s/quansheng-UV-K5v3-K1-firmware-pack"],
        ["Karina v3", "github.com/autumn1rain/karina-v3-k1 (site autumn1rain.github.io/karina-v3-k1 ; la version pour UV-K5 V1 est un autre dépôt, karina-v1 : à ne pas flasher sur une V3)"],
        ["F4HWN 8K", "github.com/busybin/uv-k1-k5v3-firmware-f4hwn-8k et son outil busybin.github.io/uvstudio-8k-flasher"],
        ["Discussion d'origine (en russe)", "forum 4PDA, sujet 1071343"],
    ], [3.2, 4.8])]
    s += [Sp(2), P("Relevé du 25 décembre 2026. Ces projets bougent vite : un firmware peut changer de nom, d'auteur ou de compatibilité. Les licences ne sont pas toutes indiquées : à vérifier avant de redistribuer.", st_cap)]
    s += [Sp(3)] + NotesBox(5)
    return s


def story():
    return l01() + l02()
