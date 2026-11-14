# -*- coding: utf-8 -*-
"""Fiche 4 : Firmware (porte d'entrée, le détail est dans K03 et K09 à K15)."""
from lib import *


def story():
    s = []
    s += Fiche("4", 0, "4", "Firmware", "Le programme de la radio : firmware d'origine ou libre, lequel choisir, et avant de flasher", "guide")
    s += [Note("En bref.",
               "Le <b>firmware</b> est le programme qui fait fonctionner la radio : menus, écran, réception, émission. Le changer s'appelle <b>flasher</b>. "
               "L'UV-K1 et l'UV-K5 V3 acceptent des firmwares libres, écrits par des radioamateurs, qui ajoutent un analyseur de spectre, des modes d'écoute, "
               "la HF avec le module Si4732 et des applications. Cette fiche aide à choisir ; la procédure complète est dans la fiche K03 et chaque firmware a sa fiche (K09 à K15).")]
    s += [Sp(2), H("Trois choses différentes dans la radio")]
    s += [Tab([
        ["Élément", "Ce que c'est", "Outil", "Fiche"],
        ["Firmware", "Le programme du microcontrôleur", "UV Studio, en mode DFU", "8, K03"],
        ["Canaux", "Fréquences, noms, tons et réglages enregistrés", "CHIRP, avec le pilote du firmware installé", "7"],
        ["Calibration", "Réglages d'usine propres à chaque exemplaire", "UV Studio (sauvegarde et restauration)", "8"],
    ], [1.3, 2.8, 2.6, 0.8])]
    s += [H("Firmware d'origine ou firmware libre ?")]
    s += [Tab([
        ["", "Firmware d'origine (Quansheng)", "Firmware libre (F4HWN et dérivés)"],
        ["Écoute", "FM et AM sur les bandes prévues", "Plages étendues, analyseur de spectre, modes de scan plus fins"],
        ["HF avec le Si4732", "Non", "Oui, avec le module ajouté (fiche K06) et un firmware qui le gère"],
        ["Applications", "Non", "Édition Labs : applications overlay (fiches K11, K17 à K22)"],
        ["Risque", "Aucun", "Un mauvais fichier peut bloquer la radio ; elle se récupère en général en mode DFU (fiche K03)"],
        ["Retour en arrière", "-", "Possible : UV Studio sait remettre le firmware d'origine (fiche 8)"],
    ], [1.4, 2.6, 4.0])]
    s += [H("Les firmwares du guide")]
    s += [Tab([
        ["Firmware", "Pour qui", "Ce qu'il apporte", "Fiche"],
        ["Fusion (F4HWN)", "Débuter, usage de tous les jours", "La référence : spectre, APRS, multiboot, pilote CHIRP livré", "K09"],
        ["Labs (F4HWN)", "Essayer les nouveautés", "Fusion plus les applications overlay, lancées par F + 7", "K11"],
        ["FieldOps (F4HWN)", "Terrain, chasse au renard", "RescueOps, Fox Hunt, Beacon", "K03"],
        ["Transfer (F4HWN)", "Clubs, plusieurs radios", "AirCopy, Beam, clonage de canaux", "K03"],
        ["Sonic", "Scanner rapide", "Spectre à environ 300 canaux par seconde, ULTRA WATCH", "K13"],
        ["GOGUFW", "Messages texte entre radios", "Messenger en FSK, HEARD, Range Check", "K14"],
        ["Brass (ex-NR7Y CW)", "Morse", "Manipulateur iambic, entraînement, RIT / XIT", "K15"],
        ["Falcon", "Veille et spectre", "Sentinel, Full Watch, veille multiliste, messages, mode discret", "K12"],
        ["N7SIX ApeXLabs", "Spectre avec waterfall et applications", "Labs (applications overlay) plus le waterfall de N7SIX, Morse, Roger MDC-1200", "K03"],
    ], [1.5, 1.8, 3.9, 0.7])]
    s += [H("Avant de flasher")]
    s += Bul([
        "<b>Le bon modèle</b> : UV-K1 ou UV-K5 V3 (fiche 3). Un firmware de ce guide sur une autre version peut rendre la radio inutilisable.",
        "<b>Sauvegarde la calibration</b> avec UV Studio dès le premier branchement, puis tes canaux avec CHIRP : ce sont les deux sauvegardes indispensables.",
        "<b>Choisis l'édition</b> : Fusion pour commencer. Avec le multiboot (fiche K02), plusieurs éditions cohabitent dans la radio et se choisissent à l'allumage.",
        "<b>La version compte</b> : les applications overlay et le pilote CHIRP se font pour une version précise. Vérifie la version installée (écran de démarrage, application SystemInfo) et prends le pilote et les applications de cette version.",
        "<b>Les versions avancent vite</b> : ce guide décrit la dernière version publiée au moment de son édition (Fusion 6.3.0, v7 annoncée). UV Studio propose toujours les versions à jour.",
    ])
    s += [Sp(2)] + NotesBox(2, "Notes personnelles (firmware installé, version, emplacements multiboot)")
    return s
