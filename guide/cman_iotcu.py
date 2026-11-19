# -*- coding: utf-8 -*-
"""M06 : tutoriel d'installation de la carte IOTCU V1.2B / V2.0B (Si4732 + Bluetooth) dans l'UV-K1, traduit du chinois en entier,
avec ses photos (étiquettes chinoises traduites dans les légendes)."""
from lib import *
from reportlab.platypus import Table, TableStyle

CH = 13
TRAD = ("Traduction française intégrale réalisée pour ce guide, fidèle au texte chinois d'origine. Les noms de touches et les "
        "messages de l'écran restent comme sur la radio. En cas de doute, le texte d'origine fait foi.")


def I(n):
    return "man_iotcu_%02d.jpg" % n


def row(items, h=50 * mm):
    w = FW / len(items) - 2 * mm
    t = Table([[[Img(I(n), width=w, max_h=h), Cap(c)] for n, c in items]], colWidths=[FW / len(items)] * len(items))
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "BOTTOM"), ("LEFTPADDING", (0, 0), (-1, -1), 1), ("RIGHTPADDING", (0, 0), (-1, -1), 1)]))
    return [t, Sp(2)]


def one(n, cap, w=0.6, h=60 * mm):
    return [Img(I(n), width=FW * w, max_h=h, caption=cap), Sp(2)]


def m06():
    s = Fiche("m06", CH, "M06", "Tutoriel IOTCU : carte Si4732 et Bluetooth",
              "Installation de la carte ondes courtes et Bluetooth IOTCU V1.2B / V2.0B dans l'UV-K1 (K1, K17), traduite du chinois",
              "tutoriel traduit")
    s += [H("Ce tutoriel"), Tab([["Point", "Détail"],
        ["Carte", "Carte de modification IOTCU (Si4732 ondes courtes, AM, BLU, FM + Bluetooth), versions V1.2B et V2.0B, qui remplace la puce radio BK1080 de l'UV-K1 ou de l'UV-K18. Fiches du guide : K05 (la modification), K15 (firmware F4HWN Si4732 IOTCU) et K18 (module Bluetooth)."],
        ["Document", "« IOTCU_V1.2B 蓝牙短波板改装安装教程 » (tutoriel d'installation de la carte ondes courtes Bluetooth IOTCU V1.2B), fichier Word."],
        ["Site", "k1.iotcu.cn (tutoriels, firmwares F4HWN Si4732 en chinois et en anglais, outil de flashage). Vidéos : rechercher « iotcu » sur Douyin, Bilibili, Xiaohongshu."],
        ["Firmware", "F4HWN Si4732 (version chinoise ou anglaise), à flasher avant la modification : k1.iotcu.cn/#k1 ou UV Studio, armel.github.io/uvstudio/#flash."],
        ["Droits", "Tutoriel partagé librement par son auteur (IOTCU), qui accepte qu'on le reprenne ; photos du document d'origine."],
        ["Traduction", TRAD]], [1.9, 6.1]), Sp(3)]
    s += one(1, "La radio ouverte, la carte IOTCU et l'antenne ondes courtes.", w=0.55, h=50 * mm)

    s += [H("Consignes importantes de sécurité et d'utilisation"),
          P("Cette modification demande de la soudure de précision et le démontage de la radio. Il faut des outils professionnels "
            "(perceuse à main, station à air chaud, fer à souder, tournevis…) et une certaine habileté. Une expérience de base de la "
            "soudure de circuits et du démontage est conseillée : une mauvaise manipulation peut endommager l'appareil pour toujours."),
          P("Avant de commencer, assure-toi que le plan de travail est propre et bien éclairé. L'opération comprend de la soudure et "
            "du démontage de précision : sois très prudent."),
          P("Avant toute opération, retire la batterie de la radio, pour qu'elle soit complètement hors tension. Ne suis ce guide, "
            "à la lettre, qu'après t'être assuré que tu as les compétences nécessaires.")]

    s += [H("1. Préparation"), P("<b>1. Flasher le firmware modifié.</b>")]
    s += Bul(["<b>À faire en premier</b> : <b>avant</b> la modification du matériel, flashe impérativement le <b>firmware F4HWN "
              "Si4732 ondes courtes en chinois</b> (ou en anglais) dans la radio, sinon tu ne pourras ni tester ni utiliser la carte. "
              "Adresse de flashage : k1.iotcu.cn/#k1",
              "Télécharge et lis attentivement le « <b>Manuel d'utilisation F4HWN Si4732</b> » ; pour l'utilisation de la radio "
              "Si4732, suis la « <b>vidéo de démonstration F4HWN Si4732</b> ». Adresse : k1.iotcu.cn/#k1",
              "À la première utilisation d'un firmware <b>F4HWN v5</b>, allume la radio en tenant <b>PTT</b> et la <b>touche latérale 1</b> "
              "pour entrer dans le menu caché, <b>restaure tous les réglages d'usine</b> et choisis le bon <b>modèle de radio</b> (K1 ou "
              "K6), sinon la radio Si4732 ne fonctionne pas (voir la vidéo de démonstration)."])

    s += [H("2. Démonter la radio")]
    s += Bul(["<b>Retirer le bouton</b> : tire le <b>bouton de volume</b> du dessus (tu peux faire levier avec un tournevis plat).",
              "<b>Ouvrir le dos</b> : dévisse toutes les vis du dos, puis ouvre doucement le boîtier par le <b>bas</b> de la radio avec un levier.",
              "<b>Sortir le bloc électronique</b> : sépare lentement le bloc du boîtier. ⚠ <b>Opération délicate</b> : la nappe du clavier, "
              "sur la carte mère, est très fragile. <b>Ouvre le verrou du connecteur</b> (en le relevant), puis retire doucement la nappe. "
              "<b>Ne tire jamais en force</b>, pour ne pas abîmer ni plier la nappe. Sors complètement le bloc.",
              "<b>Retirer le cache des prises</b> : enlève le <b>cache plastique des prises casque</b> du bloc et range-le pour le remonter à la fin."])
    s += row([(2, "Ouverture par le bas."), (3, "Verrou de la nappe du clavier."), (4, "Le bloc sorti.")], h=40 * mm)
    s += [Note("⚠ Vérifie la version du matériel.",
               "Deux versions sont en vente : <b>après le démontage</b>, regarde le numéro de version de la carte mère et suis les "
               "étapes de ta version. À gauche : <b>ancienne carte B</b>, carte mère <b>K1-V8.0 et avant</b>. À droite : <b>nouvelle "
               "carte A</b>, carte mère <b>K1-V9.0 et après</b>.")]
    s += one(5, "À gauche, carte B (K1-V8.0 et avant) ; à droite, carte A (K1-V9.0 et après). Le numéro est dans le cadre rouge.", w=0.6, h=45 * mm)

    s += [H("3. Déclipser l'écran et retirer la puce radio")]
    s += Bul(["<b>Déclipser l'écran</b> : avec un tournevis plat, fais levier doucement à l'encoche <b>en bas à gauche</b> de l'écran. "
              "⚠ <b>Important</b> : dose ta force pendant toute l'opération, <b>ne déchire pas, n'abîme pas et ne plie pas la nappe de l'écran</b>."])
    s += one(6, "Point de levier de l'écran (flèche rouge).", w=0.4, h=40 * mm)
    s += Bul(["<b>Retirer la puce radio d'origine (BK1080)</b>. <b>Méthode A (air chaud, conseillée)</b> : chauffe uniformément les pattes de "
              "la puce à l'air chaud (vers 350 °C) ; quand l'étain fond, retire doucement la puce à la pince (vidéo de référence : "
              "bilibili.com/video/BV1qX4y177SS).",
              "<b>Méthode B (fer à souder)</b> : charge en étain les deux rangées de pattes, puis déplace vite la panne d'avant en arrière pour "
              "faire fondre toutes les pattes en même temps, et retire vite la puce (vidéo de référence : bilibili.com/video/BV1ML411s7NH).",
              "<b>Attention</b> : cette étape demande patience et soin ; évite qu'une forte chaleur reste longtemps sur la carte, qui pourrait "
              "abîmer les pastilles ou les composants voisins."])

    s += [H("4. Souder la carte de modification (selon la version A ou B)")]
    s += [P("<b><i>Ancienne version B</i> (carte mère K1-V8.0 et avant)</b>")]
    s += Bul(["<b>Souder la carte</b> : place la carte en face des pastilles de la carte mère. Il y a <b>10 soudures</b> à faire solidement : "
              "les <b>8 points</b> qui remplacent la puce BK1080 d'origine ; un <b>point de détection des touches</b>, soudé avec la pastille "
              "ronde du dessus ; un <b>point de détection du squelch</b>, soudé avec le bas de la résistance du dessus."])
    s += row([(7, "Carte V1.2B soudée : détection du squelch, détection des touches, 8 points de soudure."), (8, "Vue d'ensemble de la carte soudée.")], h=55 * mm)
    s += Bul(["<b>Traiter l'antenne Bluetooth</b> : sous la <b>zone de l'antenne Bluetooth</b> de la carte, <b>surélève-la d'environ 0,5 à 1 mm</b> "
              "avec un isolant (mousse adhésive, ruban d'électricien). <b>But</b> : éviter que l'antenne soit trop proche du circuit du dessous, "
              "ce qui affaiblirait fortement le signal Bluetooth."])
    s += row([(9, "Zone à surélever sous l'antenne Bluetooth."), (10, "Carte en place.")], h=50 * mm)
    s += Bul(["<b>Souder le fil audio</b> : soude le fil de liaison audio comme sur la photo. <b>⚡ À vérifier</b> : la <b>soudure tout à droite du "
              "bouton de volume</b> ne doit pas toucher la <b>pastille GND (masse)</b> du dessus, sinon le haut-parleur et le Bluetooth sont "
              "<b>complètement muets</b>."])
    s += one(11, "Fil audio (en rouge).", w=0.45, h=45 * mm)

    s += [P("<b><i>Nouvelle version A</i> (carte mère K1-V9.0 et après)</b>"),
          Note("⚠ Deux versions de la carte.", "Pour la version A, la carte de modification existe en <b>V1.2B</b> et en <b>V2.0B</b> : "
               "regarde le numéro imprimé sur la petite carte pour suivre les bonnes étapes."),
          P("<b>⚠ Installation de la V1.2B ⚠</b>")]
    s += Bul(["<b>Retirer les résistances audio</b> : au fer à souder, retire les <b>deux résistances audio</b> de la photo (<b>⚡</b> attention au "
              "condensateur vertical juste en dessous, ne le fais pas tomber : c'est très important, s'il est abîmé, il n'y a plus de son)."])
    s += one(12, "Les deux résistances audio à retirer (cadre rouge).", w=0.45, h=40 * mm)
    s += Bul(["<b>Préparer la carte</b> : sous la <b>zone de l'antenne Bluetooth</b>, <b>surélève d'au moins 1 mm environ</b> avec un isolant "
              "(mousse adhésive, ruban d'électricien). <b>But</b> : éviter que l'antenne soit trop proche du circuit du dessous, ce qui "
              "affaiblirait fortement le signal Bluetooth.",
              "Colle de l'<b>adhésif double face</b> sous la <b>puce Bluetooth</b> de la carte. <b>But</b> : garder la partie radio Bluetooth bien "
              "plaquée contre la carte mère, pour éviter les fuites de rayonnement Bluetooth qui créent des parasites.",
              "Ailleurs sur la carte, l'adhésif double face est conseillé mais pas obligatoire.",
              "<b>Souder la carte</b> : retire la protection de l'adhésif, place la carte en face des pastilles. Il y a <b>12 soudures</b> à faire "
              "solidement : les <b>8 points</b> qui remplacent la BK1080 ; un <b>fil de détection des touches</b>, soudé aux deux points de la "
              "photo (<b>fil aussi court que possible, contre les parasites radio : voir la photo de droite</b>) ; un <b>point d'entrée audio</b>, "
              "soudé avec les pastilles de droite des deux résistances ; un <b>point de détection du squelch</b>, soudé avec le bas de la "
              "résistance du dessus."])
    s += row([(13, "V1.2B : fil de détection des touches, détection du squelch, entrée audio."), (14, "Fil court, comme conseillé.")], h=55 * mm)

    s += [P("<b>⚠ Installation de la V2.0B ⚠</b>")]
    s += Bul(["<b>Retirer les résistances audio</b> : au fer à souder, retire les <b>deux résistances audio</b> de la photo de la V1.2B "
              "(<b>⚡</b> attention au condensateur vertical juste en dessous : s'il est abîmé, il n'y a plus de son).",
              "<b>Préparer la carte</b> : sous la <b>zone de l'antenne Bluetooth</b>, <b>surélève d'au moins 1 mm environ</b> avec un isolant. "
              "<b>But</b> : éviter que l'antenne Bluetooth soit trop proche du circuit du dessous.",
              "<b>Souder la carte</b> : place-la en face des pastilles. Il y a <b>15 soudures</b> : les <b>8 points</b> qui remplacent la BK1080 ; "
              "un <b>fil de détection du PTT</b>, soudé aux deux points de la photo (<b>fil aussi court que possible</b>) ; un <b>fil de sortie "
              "de données</b>, soudé aux deux points de la photo ; un <b>point d'entrée audio</b>, avec les pastilles de droite des deux "
              "résistances ; un <b>point de détection du squelch</b>, avec le bas de la résistance du dessus ; un <b>point de masse</b>, avec "
              "la pastille du dessous."])
    s += row([(15, "V2.0B : sortie de données, détection du squelch, détection du PTT, point de masse, entrée audio."), (16, "V2.0B soudée.")], h=55 * mm)
    s += Bul(["<b>Fixer la carte</b> : la partie <b>puce Bluetooth</b> doit rester plaquée contre la carte mère (tu peux la tenir au ruban adhésif, "
              "voir la photo). <b>But</b> : éviter les fuites de rayonnement Bluetooth qui créent des parasites.",
              "<b>⚠</b> Pour la V2.0B, <b>ne mets pas d'adhésif double face</b> sous la petite carte : le résultat est moins bon, car l'adhésif "
              "augmente l'écart entre les deux cartes et les fuites de rayonnement."])
    s += one(17, "V2.0B : la puce Bluetooth plaquée par un ruban adhésif noir.", w=0.45, h=45 * mm)

    s += [H("5. Premier essai sous tension (avant le remontage)"),
          P("Une fois la soudure finie, <b>fais d'abord cet essai</b>, et ne continue le montage qu'après avoir vérifié que tout marche.")]
    s += Bul(["<b>Contrôle visuel</b> : vérifie toutes les soudures : <b>pas de soudure sèche, pas de pont d'étain, pas de court-circuit</b>.",
              "<b>Mise sous tension</b> : mets la batterie, rebranche la nappe du boîtier (sans remonter le boîtier) et allume.",
              "<b>Mode radio</b> : appuie sur <b>F + 0</b> pour entrer dans la fonction radio.",
              "<b>Essai en FM (vidéo de référence)</b> : passe en <b>mode FM</b>. Règle une fréquence de radio locale (touche <b>5</b> pour taper "
              "la fréquence, * pour la virgule, M pour valider). Touche avec une pince métallique <b>l'âme de la prise d'antenne UV d'origine</b>. "
              "<b>✓ Normal</b> : on entend nettement le grésillement changer dans le haut-parleur : la voie FM marche.",
              "<b>Essai en AM (vidéo de référence)</b> : appui court sur <b>0</b> pour passer en <b>mode AM</b>. Touche avec la pince <b>l'âme de "
              "la prise IPEX (prise d'antenne ondes courtes)</b> de la carte. <b>✓ Normal</b> : on entend un grésillement : la voie AM et "
              "ondes courtes marche."])
    s += row([(18, "Prise IPEX de la carte V1.2B."), (19, "Prise IPEX de la carte V2.0B.")], h=45 * mm)
    s += [Note("Attention.", "Si l'écran indique un <b>échec de chargement du Si4732 ou du Bluetooth</b>, coupe l'alimentation, redémarre la radio "
               "et réessaie (le module Si4732 se charge à la mise sous tension, et ce chargement échoue parfois). Si la radio Si4732 "
               "<b>n'a pas de son</b> ou <b>marche mal</b>, vérifie d'abord le <b>modèle de radio</b> (allume en tenant <b>PTT</b> et la "
               "<b>touche latérale 1</b> pour entrer dans le menu caché, et choisis le bon <b>modèle</b>, K1 ou K6)."),
          P("<b>Résultat de l'essai</b> : <b>tout est normal</b> → passe à l'étape suivante. <b>Un essai reste muet</b> → <b>arrête tout de suite</b> ! "
            "L'installation a un problème. Prends des <b>photos nettes, en haute définition, des soudures</b> et une <b>vidéo de l'essai</b>, et "
            "contacte la personne qui t'aide pour chercher la panne.")]

    s += [H("6. Préparer le boîtier et monter l'antenne")]
    s += Bul(["<b>Percer</b> : sur le dessus du boîtier, <b>derrière la lampe LED</b>, perce un trou rond de <b>6,5 mm</b> de diamètre pour la prise "
              "d'antenne SMA. Tu peux repérer à peu près le centre du trou avec la <b>rondelle crantée</b>."])
    s += row([(20, "Repérage avec la rondelle crantée."), (21, "Le trou de 6,5 mm, derrière la lampe.")], h=40 * mm)
    s += Bul(["<b>Essai et retouche</b> : mets la prise SMA (avec écrou, rondelle élastique et rondelle crantée) dans le trou par le dessus du boîtier "
              "et essaie de la fixer. <b>UV-K1</b> : il faut très probablement retailler un peu le métal de la base de la prise SMA (voir la photo "
              "de gauche). <b>UV-K18</b> : il faudra peut-être retailler la rondelle crantée. Une fois l'essai réussi, <b>retire à nouveau la "
              "prise SMA du boîtier</b>."])
    s += row([(22, "UV-K1 : base de la prise retaillée."), (23, "UV-K1 : prise en place."), (24, "UV-K18 : rondelle crantée."), (25, "UV-K18 : prise en place.")], h=36 * mm)
    s += Bul(["<b>Passer le câble</b> : fais entrer le câble de la prise SMA par le <b>grand trou carré en haut du bloc</b>, et fais-le ressortir "
              "<b>sous la prise casque K</b> (tu peux t'aider d'une pince sous le trou du casque)."])
    s += row([(26, "Le câble passe par le trou carré du haut."), (27, "Il ressort sous la prise casque."), (28, "Vue de côté.")], h=50 * mm)
    s += Bul(["Fais passer le câble sur le devant de la carte mère et clipse-le sur la <b>prise IPEX</b> de la carte de modification.",
              "<b>Fixe le câble au ruban adhésif</b> : il ne doit <b>ni gêner les trous de fixation de l'écran, ni toucher les composants du "
              "dessous</b> ; câble à plat et bien tenu."])
    s += row([(29, "Câble clipsé sur la prise IPEX."), (30, "Câble tenu au ruban adhésif, écran en place.")], h=50 * mm)

    s += [H("7. Remontage et essai final")]
    s += Bul(["<b>Remettre l'écran</b> : clipse l'écran, en vérifiant que les clips tiennent tout autour. Refais l'<b>« essai en AM »</b>, cette fois en "
              "touchant avec la pince <b>l'âme de la prise SMA</b> : tu dois entendre le grésillement, ce qui confirme le bon branchement du câble.",
              "<b>Remettre le bloc</b> : tiens le bloc sur la tranche, contre un côté du boîtier. Mets la prise SMA dans le boîtier, pose dans l'ordre "
              "la rondelle crantée et la rondelle élastique, et serre l'écrou."])
    s += one(31, "Le bloc tenu sur la tranche, prise SMA en place.", w=0.45, h=45 * mm)
    s += Bul(["<b>Brancher la nappe et fermer</b> : remets le <b>cache plastique des prises casque</b>. Mets d'abord <b>le haut du bloc</b> dans le "
              "boîtier. <b>Ferme à moitié le boîtier</b>, insère avec une pince la <b>nappe du clavier</b> dans son connecteur, et <b>verrouille le "
              "connecteur</b> (on l'oublie très facilement : vérifie bien). Ferme complètement le boîtier et serre toutes les vis."])
    s += one(32, "Insertion de la nappe du clavier, boîtier à moitié fermé.", w=0.45, h=45 * mm)
    s += Bul(["<b>Vérification finale</b> : allume, refais l'<b>« essai en FM »</b> (pince sur l'âme de la prise UV d'origine) et l'<b>« essai en AM »</b> "
              "(pince sur l'âme de la prise SMA montée sur le boîtier). Si les deux essais donnent un net grésillement, toute la voie du signal, de "
              "l'antenne intérieure à l'antenne extérieure, fonctionne : <b>la modification est réussie</b>."])

    s += [H("Résumé des points clés et des précautions")]
    s += Bul(["<b>Les nappes sont vitales</b> : pour les nappes de l'écran et du clavier, la règle d'or est <b>douceur, délicatesse, précision</b>.",
              "<b>La soudure est la clé</b> : des soudures pleines, brillantes, sans court-circuit. Sous l'antenne Bluetooth de la carte, il faut "
              "<b>absolument surélever</b>.",
              "<b>Tester par étapes, c'est plus sûr</b> : suis strictement l'ordre « souder, tester, remonter, retester », pour trouver vite un problème.",
              "<b>Garder des preuves pour le dépannage</b> : en cas de problème, des photos nettes et des vidéos sont le seul moyen d'un diagnostic à distance."])
    s += [Note("⚠ ⚠ À lire absolument ⚠ ⚠",
               "Avant usage, lis attentivement les « <b>Notes du firmware ondes courtes F4HWN Si4732 et de ses mises à jour</b> ». Pour les menus et "
               "l'utilisation de la radio UV, vois le manuel original anglais du firmware F4HWN : github.com/armel/uv-k1-k5v3-firmware-custom/wiki. "
               "Pour <b>émettre en VHF/UHF</b>, il faut <b>retirer l'antenne de réception ondes courtes</b> ou la <b>replier</b> à l'écart de "
               "l'antenne UV : une antenne ondes courtes dressée parallèlement à côté de l'antenne UV perturbe son ROS ; à l'émission, la radio peut "
               "mal fonctionner, et dans le pire des cas la puissance réfléchie peut griller des composants internes. Si le chargement du Si4732 ou "
               "du Bluetooth échoue, coupe et redémarre. Sans son, vérifie le modèle de radio dans le menu caché (PTT + touche latérale 1). "
               "Le Bluetooth allumé peut perturber le <b>Si4732</b> ou les <b>appareils audio</b> : 1. un <b>léger bourdonnement</b> continu dans "
               "l'audio ; 2. des parasites <b>continus</b> ou en <b>impulsions</b> sur le Si4732. Garde le <b>Bluetooth éteint</b> quand tu ne "
               "t'en sers pas, pour réduire les <b>parasites</b> et la <b>consommation</b>."),
          P("<b>Félicitations, la modification est terminée !</b> Avec les « Notes du firmware ondes courtes F4HWN Si4732 et de ses mises à jour » "
            "et le « Mode d'emploi du Bluetooth » de ta radio, profite pleinement de l'écoute améliorée."),
          P("Antennes télescopiques, prise SMA et accessoires SMA : liens Taobao dans le document d'origine.", st_cap)]

    s += [H("En plus")]
    s += [P("<b>Améliorer le son</b> : à l'endroit de la photo, soude en parallèle au-dessus de la résistance un condensateur de 1 nF (102, boîtier "
            "0603) : le son s'améliore nettement.")]
    s += row([(33, "Emplacement du condensateur (cadre rouge)."), (34, "Détail.")], h=50 * mm)
    s += [P("<b>Parasites internes</b> : si un « tac-tac-tac » régulier apparaît sur les bandes ondes courtes, ce sont peut-être des parasites de la "
            "radio elle-même. Ils viennent en partie des communications internes, en partie de l'écran. Deux solutions pour l'instant :")]
    s += Bul(["<b>Appui court sur 4</b> : coupe les communications habituelles et le rafraîchissement de l'écran. <b>Appui long sur #</b> : mode "
              "économie d'énergie, écran éteint, seule la petite carte fonctionne.",
              "<b>(Pas obligatoire)</b> Comme sur la photo, couvre la partie LNA de la petite carte d'un blindage (feuille de cuivre, papier "
              "d'aluminium ou autre métal) relié à la masse."])
    s += one(35, "Blindage de la partie LNA (cuivre relié à la masse).", w=0.4, h=45 * mm)
    s += [P("<b>Parasites du Bluetooth</b> : le Bluetooth allumé peut perturber le <b>Si4732</b> ou les <b>appareils audio</b> : 1. un <b>léger "
            "bourdonnement</b> continu dans l'audio ; 2. des parasites <b>continus</b> ou en <b>impulsions</b> sur le Si4732. Garde le "
            "<b>Bluetooth éteint</b> quand tu ne t'en sers pas, pour réduire les <b>parasites</b> et la <b>consommation</b>.")]
    return s
