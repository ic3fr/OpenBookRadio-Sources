# -*- coding: utf-8 -*-
"""Fiche 8 : UV Studio (d'après le manuel F4HWN et UV Studio 4.0.0)."""
from lib import *


def story():
    s = []
    s += Fiche("8", 0, "8", "UV Studio", "L'atelier de la radio dans le navigateur : flasher, sauvegarder, voir l'écran, installer les applications", "vérifié en ligne")
    s += [Note("En bref.",
               "<b>UV Studio</b> est l'application web de F4HWN pour l'UV-K1 et l'UV-K5 V3 : <b>armel.github.io/uvstudio</b>. Elle parle directement à la radio par le câble USB "
               "(fonction Web Serial du navigateur) : rien à installer, pas de compte, les données restent sur ton ordinateur. Elle complète CHIRP (fiche 7) : "
               "CHIRP gère les canaux, UV Studio gère le programme de la radio, sa calibration et ses applications. Version décrite : <b>4.0.0</b> (25 décembre 2026) ; elle gère aussi l'UV-K10 Pro.")]
    s += [Sp(2), H("Ce qu'il faut")]
    s += Bul([
        "Une radio <b>UV-K1 ou UV-K5 V3</b> (microcontrôleur PY32F071).",
        "Un <b>câble USB-C de données</b> (pas un simple câble de charge), ou un câble USB-série de type Baofeng / Kenwood.",
        "Un <b>navigateur d'ordinateur</b> qui gère Web Serial : Chrome, Edge, Brave, Opera, ou Firefox 151 et plus. Pas Safari, ni un téléphone.",
    ])
    s += [H("Les outils")]
    s += [Tab([
        ["Outil", "Radio dans quel état", "Ce qu'il fait"],
        ["Live Viewer", "Allumée normalement", "Affiche l'écran de la radio (128 × 64) sur l'ordinateur, avec un clavier virtuel UV-K1 ou UV-K5 V3 ; capture d'écran. Il ne peut pas faire émettre la radio."],
        ["Journal RF", "Allumée normalement", "Sessions de réception et d'émission en direct (fréquence, durée, niveau, batterie) ; export des 512 dernières activités en CSV."],
        ["Flash Firmware", "Mode DFU", "Choisis d'abord le modèle (UV-K1 / UV-K5 V3 ou UV-K10 Pro) : la liste ne montre que ses firmwares, et une image faite pour l'autre radio est refusée. Installe un firmware du catalogue (stables F4HWN) ou un fichier .bin, puis, depuis la v7, reconnecte la radio en mode normal et écrit ses <b>ressources</b> (polices, textes des menus, QR codes) après avoir vérifié qu'elles vont avec l'image ; propose le pilote CHIRP de la version. Ne débranche rien avant la fin des deux étapes."],
        ["Install firmware assets", "Allumée normalement", "Réécrit seulement les ressources d'un firmware v7 ou v8 si l'étape a été coupée : choisis le même .bin. Sans elles, textes et caractères restent vides."],
        ["Firmware Slots", "Allumée normalement", "Gère les emplacements multiboot 1 à 4 : écrire un firmware, le nommer (15 caractères), effacer le firmware ou sa configuration (fiche K02)."],
        ["Calibration", "Allumée normalement", "Sauvegarde et restauration de la calibration. À n'utiliser qu'avec la même radio."],
        ["Logo de démarrage", "Allumée normalement", "Lire, convertir et écrire l'image affichée à l'allumage."],
        ["Apps", "Fusion, allumée", "Installe, met à jour, range, renumérote et retire les applications overlay, dans la réserve de 768 Ko de la v8 ou les 64 emplacements de la v7 ; un bouton installe toutes les applications officielles ; vue Installed et vue Catalog (recherche, catégories Radio & signals, Tools, Games, Demos, Other ; catalogue de la version choisi tout seul), onglet Community (fiche K16) ou fichier .app ; lien vers le manuel de chaque application."],
        ["External Flash", "Fusion v8 (ou Service v7), allumée", "Sauvegarde complète de la mémoire flash externe (2 Mio) et restauration ; la calibration de la radio est toujours préservée."],
        ["Factory reset", "Fusion v8 (ou Service v7), puis DFU", "Retour guidé au firmware Quansheng d'origine pour l'UV-K1 ou l'UV-K5 V3."],
    ], [1.4, 1.5, 5.1])]
    s += [H("Entrer en mode DFU (pour flasher)")]
    s += [P("Radio éteinte, <b>maintiens PTT</b> et allume-la sans relâcher ; relâche PTT, puis branche (ou rebranche) le câble. L'écran reste noir : c'est normal. "
            "Ouvre Flash Firmware, choisis le firmware, clique sur Flash et sélectionne le port série. Ne débranche rien avant la fin et le redémarrage (récupération après un échec : fiche K03).")]
    s += [H("Quelle sauvegarde pour quoi ?")]
    s += [Tab([
        ["Sauvegarde", "Contenu", "Quand"],
        ["Calibration (UV Studio)", "Réglages d'usine de ta radio", "Tout de suite, avant le premier flash ; à garder précieusement"],
        ["Image CHIRP", "Canaux et réglages", "Avant chaque mise à jour ; ne remplace pas la calibration"],
        ["External Flash (UV Studio)", "Toute la flash externe : configurations, emplacements, applications, journaux, logo", "Avant des essais de multiboot ou d'applications"],
    ], [2.0, 3.4, 2.6])]
    s += [H("Nouveautés des versions 2.4.0 à 4.0.0")]
    s += Bul([
        "<b>4.0.0</b> (25 décembre 2026, pour la v8) : réserve d'applications de la v8, avec la place prise par le code, les données et les historiques ; installation de toutes les applications officielles en un clic ; choix du modèle de radio avant de flasher ; External Flash et Factory reset marchent sous Fusion v8 ; l'UV-K1 et l'UV-K5 V3 sont reconnues aussi par le câble de programmation ; le pilote CHIRP n'est proposé qu'une fois le flashage vraiment terminé. L'ancien UVTools2 renvoie maintenant vers UV Studio : il n'écrivait pas les ressources, et la radio restait sur un écran vide.",
        "<b>2.8.0 à 3.0.0</b> (29 et 30 novembre 2026) : nouvelle page <b>Third-party projects</b> qui présente les projets d'autres auteurs (firmwares Sonic, GOGUFW, Brass, ApeX, Dondji ; UV Studio Mobile, client Android par câble USB-C OTG ; uvk1-app-bench, essai des applications overlay dans le navigateur), avec un catalogue de leurs firmwares ; le catalogue d'applications repasse sur une copie de secours quand le dépôt ne répond pas. Ces projets ne sont pas vérifiés par F4HWN.",
        "<b>2.7.0</b> (18 novembre 2026, pour la v7) : l'édition <b>Service</b> entre dans le catalogue de Flash Firmware ; dans Apps, une application déplacée d'un emplacement à l'autre garde ses réglages (avec Fusion 7.0.0) ; ChannelBook est rangée dans Tools.",
        "<b>2.6.0</b> : le catalogue de Flash Firmware ne propose plus que les éditions stables F4HWN. La version de développement et le firmware Quansheng d'origine en sont retirés : pour revenir au firmware d'usine, passe par <b>Factory reset</b> (Fusion v8, ou édition Service en v7).",
        "<b>2.5.0</b> : après un flash, UV Studio attend que la radio redémarre et la retrouve tout seul. Si le navigateur demande « Sélectionner la radio », choisis son port USB (absente de la liste : débranche et rebranche le câble). Si elle ne répond pas, éteins-la puis rallume-la normalement, sans PTT.",
        "Un firmware <b>v7</b> ne peut s'installer dans un emplacement multiboot que si le firmware principal est déjà en 7.0 ou plus : UV Studio le bloque et le signale.",
        "Les pavés d'applications affichent un lien vers le manuel de l'application.",
        "Flash Map (application) montre aussi les registres de sécurité de la flash.",
        "<b>Avec la v7</b> (depuis le 18 novembre 2026) : UV Studio gère <b>64 emplacements d'applications</b> (48 avant), installe les ressources du firmware (polices, textes des menus) après l'image, "
        "et contrôle le <b>niveau d'API</b> de chaque application (niveau 4 pour la V7 : fiche K10). Une application trop récente pour le firmware est refusée avec un message.",
    ])
    s += [H("Si ça ne marche pas")]
    s += [Tab([
        ["Symptôme", "Que faire"],
        ["Aucun port proposé", "Câble de données, autre port USB, navigateur compatible ; sous Linux, droits sur le port série (groupe dialout)"],
        ["Le flash ne démarre pas", "La radio doit être en mode DFU (écran noir), pas allumée normalement"],
        ["Les autres outils ne répondent pas", "Ils demandent la radio allumée normalement, pas en DFU"],
        ["Après un flash, « Sélectionner la radio »", "Clique et choisis le port USB de la radio ; si elle ne répond pas, éteins-la et rallume-la normalement (sans PTT)"],
        ["Une application refuse de s'installer", "La radio doit être sous Fusion ; choisis le catalogue de la version du firmware installé ; réinstalle les applications après une mise à jour"],
        ["Une application affiche UPDATE APP", "Elle vient de la v7 : réinstalle sa version v8"],
        ["Après un flash v7 ou v8, menus vides ou caractères manquants", "Les ressources n'ont pas été écrites : radio allumée normalement, même .bin, Install firmware assets"],
    ], [2.4, 5.6])]
    s += [P("Source : manuel F4HWN (armel.github.io/manual, page UV Studio) et UV Studio 4.0.0, vérifiés le 25 décembre 2026 (wiki F4HWN, page UV Studio, et notes de version 8.0.0). Les outils évoluent avec chaque version : le panneau Help de l'application donne les raccourcis à jour.", st_cap)]
    import ckit as _ckit
    s += _ckit.story()
    return s
