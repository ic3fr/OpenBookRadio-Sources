# -*- coding: utf-8 -*-
"""Fiche K05 : récepteur Si4732, la carte de modification IOTCU pas à pas.
Sources : tutoriel IOTCU « V1.2B : installation de la carte Bluetooth et ondes courtes » (fourni par l'auteur, traduit),
site k1.iotcu.cn, fiche technique Si4732 (Silicon Labs)."""
from lib import *
from reportlab.platypus import CondPageBreak


def k05():
    s = []
    s += Fiche("k05", 9, "K05", "Récepteur Si4732 : la modification", "La carte IOTCU pas à pas : dessouder le BK1080, souder la carte, tester, poser l'antenne ondes courtes", "tutoriel IOTCU, traduit")
    s += [Note("Ce que ça change.",
               "Le Si4732-A10 (Silicon Labs) <b>n'est pas dans l'UV-K1 d'origine</b>. Une carte de modification, comme celle d'IOTCU (site K1WEB), le pose <b>à la place de la puce FM BK1080</b> (fiche K04) : "
               "la radio reçoit alors les ondes longues, moyennes et courtes de 0,15 à 30 MHz en AM et en BLU, et la FM de 65 à 108 MHz, avec une <b>antenne séparée</b> pour les ondes courtes. "
               "La carte ajoute un préamplificateur (sensibilité annoncée meilleure que 0,16 µV, soit −123 dBm), un amplificateur audio, trois filtres, un quartz compensé en température, des protections et, selon la version, un module Bluetooth (fiche K18). "
               "Il faut le firmware F4HWN Si4732 d'IOTCU (fiche K15). L'application HF Receiver et le firmware CECHWN (fiches K15 et K16) ne sortent pas le son du Si4732 avec cette carte (essai du 10 décembre 2026). Le futur <b>UV-K10 Pro</b> doit avoir un Si4732 sans modification.")]
    s += [Note("Avant de commencer.",
               "C'est une modification de <b>soudure fine</b> : il faut un fer à souder, idéalement une station à air chaud, des pinces fines, une perceuse et de la patience. Une erreur peut abîmer la radio pour de bon. "
               "Retire la batterie, travaille sur une table propre et bien éclairée, et <b>flashe d'abord le firmware Si4732</b> (sans lui, impossible de tester). "
               "Les photos de chaque étape sont dans le tutoriel IOTCU (k1.iotcu.cn), traduit en entier avec ses photos dans la fiche M06 : garde-le ouvert à côté de cette fiche.")]

    s += [Sp(3), H("Quelle version ?")]
    s += [Tab([
        ["Carte de la radio (marquage)", "Carte IOTCU", "Points à souder"],
        ["B, ancienne : K1-V8.0 et avant", "toutes", "10 : les 8 du BK1080, la détection des touches (sur le point rond au-dessus), la détection du squelch (sur le bas de la résistance au-dessus), plus un pont audio"],
        ["A, nouvelle : K1-V9.0 et après", "V1.2B", "12 : les 8 du BK1080, un fil de détection des touches, l'entrée audio (sur les pastilles de droite des deux résistances retirées), la détection du squelch"],
        ["A, nouvelle : K1-V9.0 et après", "V2.0B (Bluetooth SPP)", "15 : les 8 du BK1080, un fil de détection du PTT, un fil de sortie de données, l'entrée audio, la détection du squelch, une masse"],
    ], [2.3, 1.6, 4.1])]
    s += [P("Le numéro de version de la carte de la radio se lit après démontage ; celui de la carte IOTCU est imprimé dessus.", st_cap)]

    s += [CondPageBreak(70 * mm), H("Les étapes")]
    s += Bul([
        "<b>1. Démonter.</b> Retire le bouton de volume (un petit tournevis plat aide), les vis du dos, puis ouvre le boîtier par l'arrière avec un outil de levier. "
        "Sors le châssis doucement : <b>la nappe du clavier est fragile</b>, soulève d'abord le verrou de son connecteur, puis tire-la sans forcer. Garde le cache plastique de la prise casque.",
        "<b>2. Écarter l'écran.</b> Déclipse-le par l'ergot en bas à gauche avec un tournevis plat, sans tirer sur sa nappe.",
        "<b>3. Dessouder le BK1080.</b> À l'air chaud (environ 350 °C), chauffe les pattes en tournant puis soulève la puce à la pince ; ou au fer, en noyant les deux rangées de pattes de soudure et en déplaçant vite la panne. Ne chauffe pas trop longtemps : les pastilles se décollent.",
        "<b>4. Préparer (carte A).</b> Retire au fer les deux résistances audio indiquées, <b>sans toucher le condensateur vertical juste en dessous</b> (sinon plus de son).",
        "<b>5. Isoler l'antenne Bluetooth.</b> Glisse sous la zone de l'antenne Bluetooth de la carte une cale isolante d'au moins 1 mm (mousse adhésive, ruban d'électricien) : trop près de la carte de la radio, le signal Bluetooth s'effondre. "
        "En V1.2B, colle aussi la puce Bluetooth avec de l'adhésif double face ; en V2.0B, plaque-la contre la carte avec du ruban, <b>sans double face</b>.",
        "<b>6. Souder la carte.</b> Aligne-la sur les pastilles du BK1080 et soude tous les points du tableau ; fils les plus courts possible (les parasites HF y entrent). "
        "Sur la carte B, vérifie que la pastille la plus à droite du bouton de volume ne touche pas la masse au-dessus : sinon plus de son, ni au haut-parleur ni en Bluetooth.",
    ])
    s += [CondPageBreak(60 * mm), H("Tester avant de refermer")]
    s += Bul([
        "Contrôle chaque soudure à la loupe : ni soudure sèche, ni pont, ni court-circuit.",
        "Remets la batterie et la nappe, boîtier ouvert, et allume. <b>F + 0</b> ouvre la radio Si4732.",
        "<b>FM</b> : accorde une station locale (5, la fréquence, M), puis touche la broche centrale de la prise d'antenne VHF/UHF avec une pince métallique : le grésillement doit changer.",
        "<b>AM</b> (touche 0) : touche avec la pince la broche centrale de la petite prise IPEX de la carte (antenne ondes courtes) : un grésillement doit apparaître.",
        "Si l'un des deux tests reste muet, <b>arrête</b> : prends des photos nettes des soudures et cherche l'erreur avant d'aller plus loin. Si la radio dit que le Si4732 n'a pas pu se charger, éteins et rallume ; s'il reste muet, vérifie le modèle de radio choisi dans le menu caché (fiche K15).",
    ])
    s += [H("Poser l'antenne ondes courtes")]
    s += Bul([
        "Perce un trou de <b>6,5 mm</b> sur le dessus du boîtier, derrière la lampe, pour une embase SMA (la rondelle crantée aide à centrer).",
        "Fais un essai : sur l'UV-K1, il faut souvent raboter la base métallique de l'embase SMA ; sur l'UV-K18, parfois la rondelle crantée.",
        "Passe le câble de l'embase par la grande ouverture carrée du haut du châssis, ressors-le sous la prise casque K (une pince aide), ramène-le devant la carte et clipse-le sur la prise IPEX. Fixe-le au ruban, à plat, sans gêner l'écran ni toucher les composants.",
        "Remets l'écran (tous les ergots clipsés) et refais le test AM en touchant cette fois la broche de l'embase SMA.",
    ])
    s += [H("Remonter")]
    s += Bul([
        "Place le châssis de côté contre le boîtier, monte l'embase SMA avec sa rondelle, sa lamelle et son écrou.",
        "Remets le cache de la prise casque, engage le haut du châssis, puis, boîtier entrouvert, <b>remets la nappe du clavier et referme son verrou</b> : c'est l'oubli le plus fréquent.",
        "Ferme, revisse, et refais les deux tests (FM par la prise VHF/UHF, AM par l'embase SMA) : s'ils passent, la modification est réussie.",
    ])
    s += [Note("Avant d'émettre.", "<b>Retire ou replie l'antenne ondes courtes</b> loin de l'antenne VHF/UHF : debout à côté d'elle, elle dérègle le ROS, et la puissance réfléchie peut griller l'étage d'émission.")]
    s += [CondPageBreak(40 * mm), H("Pour aller plus loin")]
    s += Bul([
        "<b>Meilleur son</b> : le tutoriel conseille de souder un condensateur de 1 nF (boîtier 0603, marquage 102) en parallèle sur la résistance qu'il indique.",
        "<b>Tic-tic régulier en ondes courtes</b> : ce sont des parasites internes (échanges du microcontrôleur, écran). Touche 4 : affichage figé ; # long : écran éteint, seule la carte travaille. "
        "En option, un blindage (feuille de cuivre ou d'aluminium) au-dessus du préamplificateur de la carte, <b>relié à la masse</b>.",
        "<b>Bluetooth</b> : éteins-le quand tu ne t'en sers pas, il ajoute un sifflement et des parasites sur le Si4732 (fiche K18).",
        "<b>Antenne</b> : une antenne télescopique sur SMA suffit pour la radiodiffusion ; pour la BLU radioamateur, un long fil dehors fait beaucoup mieux (chapitre 10 du livre, fiches DIY01 à DIY10).",
    ])
    s += [Sp(3),
          H("Le Si4732 : schéma de la puce"),
          Img("si4732_diagram.png", width=FW * 0.5, max_h=46 * mm, caption="Schéma fonctionnel du Si4732-A10 (Silicon Labs) : de l'antenne au signal audio numérique ou analogique."),
          Tab([
        ["Bloc", "Ce qu'il fait"],
        ["Entrées FM / SW et AM / LW", "Deux entrées d'antenne : une pour la FM et les ondes courtes, une pour les ondes moyennes et longues."],
        ["LNA et AGC", "Amplificateur à faible bruit et contrôle automatique de gain : il évite la saturation sur les signaux forts."],
        ["Mélangeurs, multiplexeur, ADC", "Le signal est transposé à une fréquence intermédiaire basse, puis numérisé."],
        ["DSP", "Filtrage, démodulation (FM, AM, SSB avec le correctif), RDS, réglage de bande passante : tout se fait par calcul."],
        ["DAC, sorties ROUT / LOUT", "Sortie audio stéréo analogique vers l'amplificateur de la radio. Une sortie numérique (DOUT, DFS) existe aussi."],
        ["AFC, horloge RCLK", "Correction automatique de fréquence et horloge de référence fournie à la puce."],
        ["Commande SEN, SCLK, SDIO, RST", "Bus de commande du microcontrôleur et remise à zéro. Le firmware envoie ici fréquence, mode et volume."],
        ["LDO, alimentation VDD 2,7 à 3,6 V", "Régulateur interne : la puce se contente d'une alimentation 3 V."],
    ], [2.6, 5.4]),
          P("Plages usuelles de la famille Si473x (fiche technique, de mémoire, à confirmer) : FM 64 à 108 MHz, ondes longues 153 à 279 kHz, ondes moyennes 520 à 1710 kHz, ondes courtes 2,3 à 26,1 MHz. Les firmwares et les modifications peuvent étendre l'écoute.", st_cap), Sp(3)]
    return s
