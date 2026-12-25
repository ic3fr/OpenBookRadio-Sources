# -*- coding: utf-8 -*-
"""Fiche 9 : le kit hors ligne (chapitre 1, juste après UV Studio).
Ce qu'il faut garder sur une clé USB pour flasher, programmer et décoder sans Internet."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("9", 0, "9", "Le kit hors ligne",
               "Tout garder sur une clé USB pour flasher, programmer et décoder quand Internet ne marche plus",
               "vérifié le 4 novembre 2026")
    s += [Note("En bref.",
               "Le jour où Internet tombe, on ne peut plus télécharger un firmware, une application ou un logiciel. "
               "Le kit hors ligne se prépare <b>avant</b> : une clé USB (et sa copie), un ordinateur portable et les bons câbles. "
               "Bonne nouvelle : <b>UV Studio marche sans Internet</b>. C'est une application web statique : on garde son dossier et on ouvre le fichier <b>index.html</b> dans le navigateur, sans serveur ni installation (fiche 8).")]
    s += [Sp(2), H("1. UV Studio hors ligne")]
    s += Bul([
        "<b>Déjà dans le ZIP du livre</b> : dossier <b>Kit/UVStudio</b>, UV Studio 4.0.0 de F4HWN, avec sa licence Apache 2.0 (fichiers LICENSE et NOTICE) : tu peux le copier et le donner. Seuls les firmwares et le logo d'usine de Quansheng (dossier assets/factory), qui ne sont pas libres, en sont retirés : la remise en état d'usine (Factory reset) demande la version en ligne. Pour une version plus récente : le dossier <b>uvstudio</b> du dépôt github.com/armel/armel.github.io (bouton Code, puis Download ZIP, et garder seulement ce dossier), ou la page armel.github.io/uvstudio.",
        "<b>Ouvrir</b> : double-clic sur <b>index.html</b>, dans Chrome, Edge, Brave, Opera, Chromium ou Firefox 151 et plus (il faut l'API Web Serial). Sous Linux, ajoute ton utilisateur au groupe <b>dialout</b> pour accéder au port série.",
        "<b>Ce qui marche sans réseau</b> : écran en direct, clavier virtuel, journal RF, flashage d'un fichier <b>.bin</b>, emplacements du multiboot (fichiers .bin), installation d'applications à partir d'un fichier <b>.app</b>, sauvegarde et restauration de la calibration (<b>.dat</b>), logo de démarrage.",
        "<b>Firmwares et applications, déjà dans le ZIP</b> : dossier <b>Kit</b> à côté du livre : <b>Firmwares</b> (F4HWN Fusion v8.0.0, GOGUFW, Brass, Sonic, Falcon, N7SIX ApeXLabs, deltafw ; rangés en Multiboot et Non-multiboot), <b>Apps</b> (applications F4HWN sans les jeux, et applications Falcon), <b>CHIRP</b> (pilotes de F4HWN v8.0.0, Sonic, Falcon, GOGUFW, Brass et N7SIX ApeXLabs) et <b>Outils</b> (quansheng_toolkit, flash.py de Sonic), sous licence Apache 2.0, ou GPL avec le texte de la licence et les sources (deltafw, pilote CHIRP de F4HWN), avec les empreintes SHA-256, <b>dans la version décrite par ce livre</b> (la dernière publiée à sa date de génération) ; les anciennes versions restent sur les dépôts des auteurs. "
        "Restent à télécharger avant la panne, car publiés seulement dans les « Releases » de leurs dépôts : les fichiers .bin de CECHWN, de Look4Sat L4S et de Karina. GOGUFW, Brass et Falcon demandent les applications de la <b>v7</b> : elles sont dans archive/apps/v7.0.0 du dépôt F4HWN, pas dans le ZIP. Les applications des contributeurs (onglet Community) n'ont pas de licence : elles ne sont pas dans le ZIP.",
        "<b>Fréquences du livre, déjà dans le ZIP</b> : dossier <b>Kit/Frequences</b>, en CSV au format de CHIRP : les canaux de 18 à 1300 MHz (plage de l'UV-K1 et de l'UV-K5 V3), les canaux HF sous 18 MHz, et les bandes avec leur début et leur fin. Ouvre le fichier dans CHIRP, copie les lignes voulues et colle-les dans l'image de ta radio (fiche 7). Noms de 10 caractères, émission bloquée (Duplex « off »).",
        "<b>Ce qui demande Internet</b> : les catalogues (firmwares officiels, applications de Fusion et onglet Community) et le compteur de flashages. Hors ligne, UV Studio propose simplement de charger un fichier local : d'où l'intérêt de les avoir gardés.",
    ])
    s += [CondPageBreak(70 * mm), H("2. Ce qu'il faut mettre sur la clé")]
    s += [Tab([
        ["Dossier", "Contenu", "Où le prendre (avant la panne)"],
        ["1-Radio", "Le dossier Kit du ZIP du livre (UV Studio, firmwares, applications, modules CHIRP, outils), puis les compléments : firmwares .bin : Fusion, Service, multiboot, et ceux que tu utilises (fiches K03, K08 à K15) ; applications .app (fiche K16)", "Dossier <b>archive</b> du dépôt github.com/armel/uv-k1-k5v3-firmware-custom : tous les firmwares .bin et, dans archive/apps, les applications .app de chaque version (environ 6 Mo) ; dossier apps de github.com/armel/fusion-community ; pages des autres auteurs"],
        ["2-Sauvegardes", "Calibration de chaque radio (.dat, nommée avec le numéro de série) ; fichier de canaux CHIRP (.img et export .csv) ; tes logos", "UV Studio (fiche 8) et CHIRP (fiche 7)"],
        ["3-Logiciels", "Installeurs hors ligne pour ton système : CHIRP, navigateur compatible, SDR++, pilote de clé SDR (Zadig sous Windows), WSJT-X, JS8Call, fldigi, multimon-ng, rtl_433, DSD-FME", "Sites officiels des projets ; prends l'installeur complet, pas un installeur « web »"],
        ["4-Téléphone", "Fichiers APK des applications Android du guide (APRSdroid, FT8CN…) et cartes hors ligne (OsmAnd ou Organic Maps, région à télécharger)", "F-Droid, GitHub ou sites des auteurs"],
        ["5-Documents", "Ce livre (version normale et Lite), ses annexes UV-K1 / UV-K5 V3 et Manuels, les livrets UVK1-K5V3, les manuels des firmwares, tes listes de fréquences locales, les fiches techniques des composants", "Le site du livre et les pages des projets"],
    ], [1.4, 3.9, 2.7])]
    s += [H("3. Le matériel qui va avec")]
    s += Bul([
        "Un <b>câble USB-C de données</b> (pas un câble de charge seule) et un de rechange ; le câble double jack type Kenwood si ta radio en a besoin (fiches 7 et 8).",
        "Un adaptateur <b>USB OTG</b> pour brancher une clé SDR ou la radio sur un téléphone Android.",
        "Une batterie et un câble pour l'ordinateur et le téléphone (fiches DIY16 et DIY17) ; la clé USB et sa copie dans deux endroits différents.",
    ])
    s += [H("4. Tester le kit, deux fois par an")]
    s += Bul([
        "<b>Coupe le Wi-Fi et les données</b>, puis ouvre UV Studio depuis la clé, connecte la radio et fais une sauvegarde de calibration : si ça marche, le kit est bon.",
        "Vérifie que chaque installeur s'ouvre et que les fichiers ne sont pas abîmés : note leur empreinte <b>SHA-256</b> dans un fichier texte à côté (sha256sum sous Linux, certutil -hashfile sous Windows).",
        "Mets à jour le kit à chaque nouvelle version de Fusion, mais <b>garde l'ancienne version</b> qui marche, dans un dossier daté.",
        "Note sur papier, dans la zone ci-dessous, la version de chaque firmware installé sur chaque radio.",
    ])
    s += [Note("La loi ne change pas hors ligne.",
               "Un kit complet ne donne aucun droit nouveau : sans licence, on écoute ; on n'émet que sur les bandes libres avec une radio conforme, ou en cas de détresse (fiches R01 et 28).")]
    s += [Sp(3), H("Encadré · Protéger le matériel : foudre, surtensions, impulsions"),
          P("Un kit ne sert à rien s'il a grillé. Les menaces réelles sont, dans l'ordre : la foudre qui tombe près de l'antenne, les surtensions du réseau électrique, puis, beaucoup plus rares, les fortes perturbations électromagnétiques. Une tempête solaire menace surtout les longues lignes (réseau électrique, câbles) ; une radio portative débranchée et rangée ne craint presque rien.")]
    s += Bul([
        "<b>Orage</b> : débranche le câble d'antenne de la radio et de la clé SDR, pose la fiche loin du matériel ou relie-la à la terre, et ne touche pas l'antenne ni le mât pendant l'orage.",
        "<b>Antenne fixe</b> : mât et blindage du coaxial reliés à la terre par le chemin le plus court (fil de cuivre d'au moins 16 mm²), parafoudre coaxial à éclateur à gaz à l'entrée de la maison. Il protège des surtensions induites, pas d'un coup direct.",
        "<b>Secteur</b> : parasurtenseur sur la multiprise, et pendant les orages, alimentation sur batterie, débranchée du réseau (fiche DIY16).",
        "<b>Ranger le kit</b> : boîte en métal fermée (boîte à biscuits, caisse à munitions, poubelle galvanisée à couvercle) dont le couvercle touche bien le corps (gratte la peinture ou pose du ruban aluminium sur le bord). À l'intérieur, emballe chaque objet dans un sac ou du carton pour qu'il ne touche pas le métal.",
        "<b>Tester la boîte</b> : enferme un téléphone ou une radio FM allumés. Si l'appel arrive encore ou si la station s'entend, la boîte fuit. Le test est indicatif, mais une boîte qui le réussit protège bien des décharges proches.",
        "<b>Dans la boîte</b> : une copie de la clé USB du kit, une radio, une clé SDR, les câbles, les piles hors des appareils, les batteries lithium chargées à 40 - 60 % et rechargées tous les six mois.",
    ])
    s += [Sp(2), P("Source : README et code de UV Studio (dépôt github.com/armel/armel.github.io, dossier uvstudio, consulté le 4 novembre 2026) : « Open index.html directly in a compatible browser. A local web server is not required. »", st_cap)]
    s += [Sp(3)] + NotesBox(4, "Notes personnelles (versions installées, contenu de la clé, date du dernier test)")
    return s
