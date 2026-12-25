# -*- coding: utf-8 -*-
"""Essai : firmware F4HWN Si4732 (IOTCU / K1WEB) et module Bluetooth de la carte de modification.
Source : « F4HWN si4732短波固件及更新说明 » (document fourni par l'auteur) et site k1.iotcu.cn (3 novembre 2026)."""
from lib import *
from reportlab.platypus import CondPageBreak

SRC = ("Source : notice d'IOTCU « F4HWN Si4732 : firmware ondes courtes et notes de mise à jour » (traduite du chinois pour ce guide) et site K1WEB, k1.iotcu.cn (consulté le 3 novembre 2026). "
       "Aucune licence n'est indiquée par l'éditeur ; le firmware de base est celui de F4HWN (Apache 2.0).")


def fw():
    s = Fiche("k15", 9, "K15", "Firmware F4HWN Si4732 (IOTCU)",
              "Le récepteur ondes courtes, PO, GO et FM de la carte de modification Si4732, dans F4HWN",
              "notice IOTCU, traduite")
    s += [Note("En bref.",
               "IOTCU (site K1WEB) vend une carte de modification pour UV-K1 et UV-K5 / K6 V3 qui ajoute un récepteur <b>Si4732</b> (fiche K05) et, selon la version, un module <b>Bluetooth</b> (fiche K18). "
               "Pour s'en servir, il faut le firmware F4HWN modifié par IOTCU, qui ajoute un mode « radio » complet : AM, BLU et FM de 0,15 à 30 MHz et de 65 à 108 MHz. "
               "Le reste de la radio (menus, touches, applications) est celui de F4HWN (fiches K08 et K09).")]
    s += [H("Les fichiers (relevés sur la 6.3.0)")]
    s += [Tab([
        ["Fichier", "Pour qui"],
        ["CN", "F4HWN d'origine traduit en chinois, sans Si4732"],
        ["SiCN · SiEN", "Si4732 ondes courtes, menus en chinois · en anglais"],
        ["MB", "version compatible multiboot F4HWN (MENU maintenu à l'allumage, fiche K02)"],
        ["SPP", "version qui gère le port série Bluetooth (module Bluetooth V2.0B)"],
    ], [1.6, 6.4])]
    s += Bul([
        "Fondé sur F4HWN : la page de téléchargement de k1.iotcu.cn propose maintenant la <b>8.0.0 b01</b> (relevée le 25 décembre 2026), qui suit Fusion v8 : réinstalle les applications en version v8 ; la liste des fichiers ci-dessus est celle de la 6.3.0 b02 (14 novembre 2026) : vérifie les noms sur la page. Il existe une version normale et une version multiboot. UV Studio sert à l'installer, ressources comprises (fiches 8 et K08).",
        "<b>Première installation</b> : allume la radio en maintenant <b>PTT + touche latérale 1</b> (menu caché), fais une remise à zéro complète et choisis le <b>bon modèle de radio (K1 ou K6)</b>. Sans cela, le Si4732 ne fonctionne pas.",
        "Depuis une version 5.x, la mise à jour <b>efface les canaux de la radio Si4732</b> : ils sont rangés ailleurs en mémoire. Note-les avant.",
        "Si la radio affiche que le Si4732 ou le Bluetooth n'a pas pu se charger, éteins-la et rallume-la : le module se charge à l'allumage et rate parfois.",
        "<b>Application overlay pour le Si4732</b> : <b>HF Receiver</b> (Kosta, version 1.3.2, application des utilisateurs, fiche K16) reprend l'application radio FM de F4HWN pour piloter le Si4732 d'une radio modifiée : AM et ondes courtes depuis Fusion, sans le firmware d'IOTCU. Sur une radio non modifiée, elle affiche un code d'erreur. <b>Essai de l'auteur du livre (10 décembre 2026), UV-K1 avec carte IOTCU</b> : le Si4732 reçoit (la diode verte s'allume sur un signal) mais <b>aucun son ne sort</b>, en FM comme en HF. L'auteur de l'application précise qu'aucun essai sur une vraie radio n'est enregistré. Elle a été publiée pour F4HWN v6.3.0 : vérifie dans UV Studio qu'elle est proposée pour ta version.",
    ])
    s += [Note("Autre firmware pour une radio modifiée Si473x : CECHWN.",
               "<b>CECHWN</b> (fastenaught-byte, version 8.1 du 23 décembre 2026, Apache 2.0, pour l'UV-K1 et l'UV-K5 V3) part de <b>F4HWN 8.0.0 Fusion</b> et y ajoute le récepteur HF Si4735 du firmware CEC. "
               "Depuis le VFO, <b>F + 0</b> ouvre l'écran HF ; <b>MENU</b> choisit le champ (bande, pas, gain, largeur, BFO), <b>SIDE1 / SIDE2</b> le règlent ; <b>F</b> passe de FM à AM ou de LSB à USB puis CW ; "
               "<b>4</b> lance l'application CW Decode ; en BLU, la fréquence se tape au 100 Hz près ; le S-mètre est en dBµV ; le PTT lance un balayage HF par pas de 15 kHz. <b>F + 5</b> ouvre l'application Spectrum de F4HWN, à installer. Dans les menus : <b>SetCW</b> (tonalité de réception, 300 à 1100 Hz), <b>SetDemo</b> (FM, AM, BLU ou CW en VFO normal), <b>SetCLK</b> (horloge du processeur). L'APRS en arrière-plan est désactivé. "
               "Il est multiboot. Vérifie la cible avant de flasher. Livret des firmwares alternatifs pour le détail. "
               "<b>Ne fonctionne pas avec la carte IOTCU</b> (essai de l'auteur du livre sur UV-K1 avec la 7.1.8, 10 décembre 2026 ; les notes de la 8.1 n'annoncent rien sur ce point, pas réessayé) : le Si4732 reçoit (la diode verte s'allume sur un signal) mais <b>aucun son ne sort</b>, en FM comme en HF. "+"La carte IOTCU semble demander une commande que seul le firmware d'IOTCU envoie pour laisser passer le son du Si4732. Avec cette carte, garde pour l'instant le firmware F4HWN Si4732 d'IOTCU.")]
    s += [Note("Attention à l'antenne.",
               "Le Si4732 a <b>sa propre antenne</b> pour les ondes courtes, moyennes et longues ; la FM utilise l'antenne VHF/UHF de la radio. "
               "<b>Avant d'émettre</b>, retire ou replie l'antenne ondes courtes loin de l'antenne VHF/UHF : collée à elle, elle dérègle le ROS et la puissance réfléchie peut griller l'étage d'émission.")]

    s += [CondPageBreak(70 * mm), H("Entrer, sortir, double veille")]
    s += Bul([
        "<b>F + 0</b> depuis l'écran normal : mode radio Si4732. <b>EXIT</b> court : retour à la radio VHF/UHF.",
        "<b>EXIT long</b> : double veille VHF/UHF et Si4732, avec « SI » en haut à gauche de l'écran normal.",
        "<b>4</b> : fige l'affichage, pour supprimer un bruit régulier venu de l'écran. <b>#</b> long : économie d'énergie, écran éteint et plus aucun échange interne (le bruit le plus faible) ; n'importe quelle touche longue réveille.",
    ])
    s += [H("Touches du mode radio")]
    s += [Tab([
        ["Touche", "Appui court", "Appui long"],
        ["0", "mode FM → AM → BLU", "—"],
        ["1 / 7", "pas + / pas − (en FM, 7 change la désaccentuation 50 / 75 µs)", "1 : enregistrer un canal · 7 : lampe"],
        ["2 / 8", "bande précédente / suivante (bandes de radiodiffusion en AM, bandes radioamateur en BLU)", "2 : effacer un canal"],
        ["3 / 9", "recherche rapide vers le haut / vers le bas", "3 : mode fréquence / mode canal"],
        ["5", "saisie d'une fréquence en MHz (* = virgule, M valide) ou d'un numéro de canal (jusqu'à 999)", "—"],
        ["6", "largeur de bande (FM : AUTO à 40 kHz · AM : 6 à 1 kHz, EQ · BLU : 4 à 0,5 kHz)", "—"],
        ["*", "gain du préamplificateur (AGC GAIN), −15 à +22 dB par 5 dB", "recherche et mémorisation automatiques des stations"],
        ["F (#)", "en BLU : USB / LSB", "économie d'énergie"],
        ["Flèches", "accord au pas choisi (en recherche : change de sens)", "accord rapide continu"],
        ["Touches latérales", "BFO : réglage fin de la BLU", "—"],
        ["M", "1 fois : réglages · 2 fois : aide des appuis courts · 3 fois : aide des appuis longs", "—"],
    ], [1.3, 4.4, 2.3])]

    s += [CondPageBreak(60 * mm), H("Réglages (M, puis une touche)")]
    s += [Tab([
        ["Touche", "Réglage", "Touche", "Réglage"],
        ["0", "recherche AM : toute la gamme (ALL) ou dans la bande (BAND)", "5", "largeur AM automatique"],
        ["1", "silencieux doux FM", "6", "commande automatique de gain"],
        ["2", "silencieux doux AM", "7", "LED de signalisation"],
        ["3", "accord rapide (FAST)", "8", "filtre secteur AM (bruit à 50 Hz)"],
        ["4", "coupe-aigus FM (multitrajets)", "9", "PO : pas de 9 kHz (522 à 1620 kHz, Europe) ou 10 kHz (520 à 1710, Amériques)"],
        ["*", "sensibilité de la recherche : DX (maximale), NORMAL, LOCAL", "", ""],
    ], [0.7, 3.3, 0.7, 3.3])]
    s += [H("Ce que dit l'écran")]
    s += [Tab([
        ["Signe", "Sens", "Signe", "Sens"],
        ["MU", "silencieux doux actif", "HC", "coupe-aigus FM actif"],
        ["MP", "multitrajets forts (FM) : son haché", "DX · NOR · LOC", "sensibilité de recherche"],
        ["EF", "signal valable, bien accordé", "SL · SA", "affichage figé · figé et échanges arrêtés"],
        ["AFC", "correction automatique de fréquence en cours", "ALL · BAND", "recherche sur toute la gamme · dans la bande"],
        ["DE", "le signal se dégrade (MU va suivre)", "SI", "double veille avec le Si4732"],
    ], [1.1, 2.9, 1.3, 2.7])]
    s += [H("Conseils d'écoute")]
    s += Bul([
        "Bande inconnue : cherche d'abord avec 3 / 9 ou change de bande avec 2 / 8, puis affine aux flèches.",
        "Bruit : change la largeur (6) ou active le silencieux doux ; son déformé sur une station forte : baisse le gain (*).",
        "BLU incompréhensible : bonne bande latérale (F : LSB sous 10 MHz, USB au-dessus), puis BFO aux touches latérales (fiche 11).",
        "Ronflement régulier : filtre secteur (M puis 8) ; bruit de l'écran : 4, ou # long pour tout éteindre.",
    ])
    s += [Sp(2), P(SRC, st_cap)]
    return s


def bt():
    s = Fiche("k18", 9, "K18", "Module Bluetooth de la carte Si4732",
              "Envoyer le son de la radio dans un casque, et programmer ou flasher sans fil (version SPP)",
              "notice IOTCU, traduite")
    s += [Note("En bref.",
               "La carte de modification IOTCU peut porter un module <b>Bluetooth</b>. Il envoie vers un casque ou une enceinte tout ce que tu entends : la radio VHF/UHF comme le récepteur Si4732. "
               "La version <b>V2.0B</b> ajoute un <b>port série SPP</b> : avec un téléphone ou un ordinateur, on programme et on flashe la radio sans câble (firmware « SPP », fiche K15). "
               "Les anciennes versions V9.1B et V1.2B n'ont que l'audio.")]
    s += [H("Ce qui passe par le Bluetooth")]
    s += Bul([
        "Tout ce qui sort du haut-parleur, squelch ouvert ; squelch fermé, le Bluetooth se tait aussi.",
        "Le bouton de volume de la radio ne règle que son haut-parleur : coupe-le pour écouter en toute discrétion au casque.",
        "La touche pause du casque coupe et rétablit l'envoi du son ; le volume du casque reste indépendant.",
        "Sans connexion pendant 90 secondes (après l'allumage ou une déconnexion), le module s'éteint ; rallume la radio pour le réutiliser.",
    ])
    s += [CondPageBreak(60 * mm), H("Version V2.0B (avec SPP)")]
    s += [P("Depuis l'écran normal, <b>0 long</b> ouvre le menu Bluetooth et allume le module.")]
    s += [Tab([
        ["Menu", "Effet"],
        ["Éteindre", "coupe le module (0 long le rallume)"],
        ["Chercher un appareil", "se connecte au premier casque ou à la première enceinte trouvés"],
        ["Visible", "reste détectable : le téléphone peut s'y connecter (nom « IOTCU »)"],
        ["Reconnecter", "revient au dernier appareil audio connecté"],
        ["Tout déconnecter", "coupe toutes les liaisons"],
        ["Volume + / −", "volume du son envoyé"],
    ], [2.3, 5.7])]
    s += [Tab([
        ["Signe en haut de l'écran", "Sens"],
        ["BT", "module allumé"],
        ["SCN", "recherche d'un appareil audio"],
        ["ACS", "casque ou enceinte connectés"],
        ["PCS", "téléphone connecté"],
        ["SPP", "port série connecté (programmation, flashage)"],
        ["DISC", "module visible"],
    ], [2.3, 5.7])]
    s += [H("Sans menu : avec le PTT (toutes versions)")]
    s += [Tab([
        ["Geste", "Effet"],
        ["Allumage", "reconnexion automatique au dernier appareil"],
        ["3 appuis rapides sur PTT (3 s après l'allumage)", "anciennes versions : déconnecte, cherche et se connecte au premier appareil trouvé · V2.0B : 3 appuis pour déconnecter, puis 3 autres une seconde après pour chercher"],
        ["1 appui · 2 appuis rapides", "volume du Bluetooth − · +"],
        ["Pause sur le casque", "coupe ou rétablit le son"],
        ["90 s sans connexion", "arrêt du module"],
    ], [3.0, 5.0])]
    s += [Note("Interférences.", "Allumé, le module Bluetooth peut ajouter un léger sifflement dans l'audio et des parasites sur le Si4732. Éteins-le quand tu ne t'en sers pas : moins de bruit et moins de consommation. "
                                "Sur la petite carte du module, les deux rangées de broches du haut et de droite sont reliées entre elles : c'est voulu, ce n'est pas un court-circuit.")]
    s += [Sp(2), P(SRC, st_cap)]
    return s


def story():
    return fw() + bt()
