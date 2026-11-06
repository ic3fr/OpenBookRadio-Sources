# -*- coding: utf-8 -*-
"""Fiche DIY14 : M5Stack, la partie générale (ex-partie de la fiche A22). La partie K1Viewer reste en annexe UV-K (fiche K22)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("diy14", 10, "DIY14", "M5Stack : des modules ESP32 prêts à l'emploi",
               "Écran, batterie et connecteur Grove : monter un petit appareil radio sans souder",
               "vérifié en partie")
    s += [Note("En bref.",
               "<b>M5Stack</b> fabrique de petits appareils fermés autour des puces <b>ESP32</b> d'Espressif (la même famille que la fiche DIY13) : écran, boutons, batterie et prise USB-C sont déjà montés. "
               "On ajoute des modules (GPS, capteurs, écran, radio LoRa) par un câble <b>Grove</b> à 4 fils, sans soudure. "
               "C'est une bonne porte d'entrée vers l'électronique programmable : on flashe un programme tout fait, puis on apprend à écrire le sien. "
               "Avec une UV-K1 ou une UV-K5 V3, deux de ces appareils servent d'écran déporté : voir la fiche K22 de l'annexe UV-K1 / UV-K5 V3.")]
    s += [Sp(2), H("Quelques appareils utiles pour la radio")]
    s += [Tab([
        ["Appareil", "Ce que c'est", "Usage dans ce guide"],
        ["Cardputer", "Mini-ordinateur de la taille d'une carte bancaire : écran couleur, petit clavier, batterie, ESP32-S3, lecteur de carte microSD", "Écran et clavier déportés de la radio (fiche K22) ; petit terminal de terrain"],
        ["Tab5", "Tablette tactile de 5 pouces (ESP32-P4), port USB-A pour brancher un appareil, ports Grove", "Radio dessinée et tactile (fiche K22) ; tableau de bord"],
        ["Mini GPS/BDS (U032)", "Module GPS et BeiDou en Grove, sortie série NMEA", "Position pour l'APRS (fiches 23 et 29)"],
        ["Unit Glass (U158, U158-B)", "Petit écran OLED transparent en Grove", "Recopie d'un écran"],
    ], [1.7, 3.7, 2.6])]
    s += [H("Le connecteur Grove")]
    s += Bul([
        "Prise à 4 fils, avec détrompeur : <b>masse</b>, <b>5 V</b>, et deux fils de signal (bus <b>I²C</b> SDA / SCL, ou liaison série, ou entrées et sorties simples selon le port).",
        "Sur M5Stack, le <b>port A</b> (rouge) est en général l'I²C, le <b>port B</b> (noir) des entrées et sorties, le <b>port C</b> (bleu) la liaison série : vérifie toujours la page de l'appareil, cela change d'un modèle à l'autre.",
        "Les signaux sont en <b>3,3 V</b> : un module 5 V sur un fil de signal peut abîmer l'ESP32 (fiche 45 pour les niveaux logiques).",
    ])
    s += [CondPageBreak(55 * mm), H("Flasher un programme tout fait")]
    s += Bul([
        "<b>Depuis le navigateur</b> : <b>ESP Launchpad</b> (espressif.github.io/esp-launchpad), dans Chrome ou Edge (API Web Serial, comme UV Studio, fiche 7). On choisit le port, l'adresse et le fichier .bin, puis on programme.",
        "<b>Avec l'outil du fabricant</b> : <b>M5Burner</b> (Windows, macOS, Linux) propose un catalogue de programmes pour chaque appareil.",
        "<b>En ligne de commande</b> : esptool (Python, libre), utile hors ligne : garde-le dans le kit (fiche 7 bis) avec les fichiers .bin.",
        "<b>Mode de téléchargement</b> : chaque appareil a sa méthode (bouton à maintenir en branchant, ou appui long sur Reset) ; elle est donnée dans la notice du programme à flasher.",
        "<b>Programmer soi-même</b> : Arduino IDE ou PlatformIO avec les bibliothèques M5Stack ; ou UIFlow, programmation par blocs, pour débuter.",
    ])
    s += [Note("Attention.",
               "Avant de flasher, regarde la <b>révision</b> de ton appareil : un programme fait pour une révision peut ne pas marcher sur une autre (c'est le cas de la Tab5 pour K1Viewer, fiche K22). "
               "Garde une copie du programme d'origine si le fabricant la fournit.")]
    s += [Sp(2), P("Sources : documentation M5Stack (docs.m5stack.com) et Espressif (ESP Launchpad, esptool), consultées le 4 novembre 2026. Texte écrit pour ce guide ; détails des ports à vérifier sur la page de chaque appareil.", st_cap)]
    s += [Sp(3)] + NotesBox(4)
    return s
