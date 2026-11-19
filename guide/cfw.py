# -*- coding: utf-8 -*-
"""Fiche 4 : Firmware (porte d'entrée, le détail est dans K03 et K08 à K14)."""
from lib import *


def story():
    s = []
    s += Fiche("4", 0, "4", "Firmware", "Le programme de la radio : firmware d'origine ou libre, lequel choisir, et avant de flasher", "guide")
    s += [Note("En bref.",
               "Le <b>firmware</b> est le programme qui fait fonctionner la radio : menus, écran, réception, émission. Le changer s'appelle <b>flasher</b>. "
               "L'UV-K1 et l'UV-K5 V3 acceptent des firmwares libres, écrits par des radioamateurs, qui ajoutent un analyseur de spectre, des modes d'écoute, "
               "la HF avec le module Si4732 et des applications. Cette fiche aide à choisir ; la procédure complète est dans la fiche K03 et chaque firmware a sa fiche (K08 à K14).")]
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
        ["HF avec le Si4732", "Non", "Oui, avec le module ajouté (fiche K05) et un firmware qui le gère"],
        ["Applications", "Non", "Fusion v7 : applications overlay, lancées par F + 7 (fiches K10 et K16)"],
        ["Risque", "Aucun", "Un mauvais fichier peut bloquer la radio ; elle se récupère en général en mode DFU (fiche K03)"],
        ["Retour en arrière", "-", "Possible : UV Studio sait remettre le firmware d'origine, depuis l'édition Service (fiche 8)"],
    ], [1.4, 2.6, 4.0])]
    s += [H("Les firmwares du guide")]
    s += [Tab([
        ["Firmware", "Pour qui", "Ce qu'il apporte", "Fiche"],
        ["Fusion (F4HWN)", "Débuter, usage de tous les jours", "La référence : spectre, APRS, multiboot, applications overlay (F + 7), pilote CHIRP livré", "K08, K10"],
        ["Service (F4HWN)", "Clubs, plusieurs radios, entretien", "AirCopy, Beam, sauvegarde de la flash externe, retour au firmware d'origine ; pas d'applications", "K08"],
        ["Sonic", "Scanner rapide", "Spectre à environ 300 canaux par seconde, ULTRA WATCH", "K12"],
        ["GOGUFW", "Messages texte entre radios", "Messenger en FSK, HEARD, Range Check", "K13"],
        ["Brass (ex-NR7Y CW)", "Morse", "Manipulateur iambic, entraînement, RIT / XIT", "K14"],
        ["Falcon", "Veille et spectre", "Sentinel, Full Watch, veille multiliste, messages, mode discret", "K11"],
        ["N7SIX ApeXLabs", "Spectre avec waterfall et applications", "Applications overlay de F4HWN (celles de la v6) plus le waterfall de N7SIX, Morse, Roger MDC-1200", "K03"],
    ], [1.5, 1.8, 3.9, 0.7])]
    s += [H("Avant de flasher")]
    s += Bul([
        "<b>Le bon modèle</b> : UV-K1 ou UV-K5 V3 (fiche 3). Un firmware de ce guide sur une autre version peut rendre la radio inutilisable.",
        "<b>Sauvegarde la calibration</b> avec UV Studio dès le premier branchement, puis tes canaux avec CHIRP : ce sont les deux sauvegardes indispensables.",
        "<b>Choisis l'édition</b> : Fusion pour commencer et pour tous les jours ; Service seulement pour copier une radio ou entretenir la flash. Avec le multiboot (fiche K02), plusieurs firmwares cohabitent dans la radio et se choisissent à l'allumage.",
        "<b>La version compte</b> : les applications overlay et le pilote CHIRP se font pour une version précise. Vérifie la version installée (écran de démarrage, application SystemInfo) et prends le pilote et les applications de cette version. La v7 se flashe uniquement avec UV Studio à jour (fiche K08).",
        "<b>Les versions avancent vite</b> : ce guide décrit la dernière version publiée au moment de son édition (Fusion 7.0.0 du 18 novembre 2026). UV Studio propose toujours les versions à jour.",
    ])
    s += [Sp(2)] + NotesBox(2, "Notes personnelles (firmware installé, version, emplacements multiboot)")
    return s
