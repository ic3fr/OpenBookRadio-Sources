# -*- coding: utf-8 -*-
"""Fiche K17 : M5Stack et K1Viewer, écran déporté de l'UV-K1 / UV-K5 V3 (Fusion v8.0.0)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("k17", 9, "K17", "M5Stack et K1Viewer : un écran déporté",
               "Afficher et piloter la radio sur un Cardputer ou une tablette Tab5, et lui donner une position GPS",
               "vérifié en ligne (v8.0.0)")
    s += [Note("En bref.",
               "<b>M5Stack</b> fabrique de petits appareils prêts à l'emploi autour des puces ESP32 (présentation générale, connecteur Grove et flashage : fiche DIY14 du livre). "
               "Avec le programme <b>K1Viewer</b> de F4HWN, deux d'entre eux deviennent l'écran et le clavier déportés d'une UV-K1 ou d'une UV-K5 V3, reliés par un simple câble USB. "
               "La radio doit tourner sur <b>Fusion v7 ou v8</b> (K1Viewer est dans le dossier tools/m5stack du dépôt).")]

    s += [Sp(3), H("Les deux appareils")]
    s += [Tab([
        ["", "Cardputer", "Tab5"],
        ["Ce que c'est", "Mini-ordinateur de la taille d'une carte bancaire, avec écran et vrai clavier (ESP32-S3). Cardputer d'origine ou V1.1", "Tablette tactile de 5 pouces (ESP32-P4). <b>Seulement les premières séries, puce révision 1.x</b> : ne pas flasher sur la révision 3.x"],
        ["Ce qu'il montre", "L'écran de la radio sur toute la largeur, avec une ligne d'état", "Une UV-K1 complète dessinée : écran, LED RX / TX, lampe, clavier tactile ; en paysage, grand écran avec ou sans clavier (rotation automatique)"],
        ["Liaison à la radio", "Câble USB-C vers USB-C (de données)", "Câble USB-A vers USB-C (de données) sur la prise USB-C de la radio, <b>ou</b> câble de programmation à double jack type Kenwood sur la prise accessoires (fiche DIY20 du livre), à 38 400 bauds, avec un convertisseur CH340 / CH341, CP210x, PL2303, FT231 / FT232 ou CDC-ACM. Toujours sur le port USB-A de la Tab5, pas sur son port USB-C de programmation"],
        ["Options", "Écran OLED Unit Glass (U158) ou Glass2 (U158-B) en Grove, qui recopie l'écran de la radio", "Module Mini GPS/BDS (U032) ou Unit GPS v1.1 (U032-V11) sur le port Grove A : position envoyée à la radio"],
        ["Licence", "GPL-3.0 ou plus (Armel F4HWN)", "GPL-3.0 ou plus (Armel F4HWN), version 1.2.6 avec la v8.0.0 (reconnaît les deux générations d'écran de la Tab5)"],
    ], [1.5, 3.2, 3.3])]
    s += [Img("k1viewer_tab5.png", width=FW * 0.32, max_h=78 * mm,
              caption="L'UV-K1 dessinée par K1Viewer sur la Tab5 : l'écran est celui de la radio en direct, les touches sont tactiles (image du projet, F4HWN).")]

    s += [CondPageBreak(60 * mm), H("Installer K1Viewer")]
    s += Bul([
        "1. Compile l'image avec le script build-local.sh du dossier tools/m5stack du dépôt (étiquette v8.0.0) : il installe seul ses outils au premier lancement (Internet nécessaire) et écrit un fichier .bin prêt à flasher (Tab5 : dist/tab5-k1viewer-esp32p4-rev1.bin).",
        "2. Mets l'appareil en mode de téléchargement. <b>Cardputer</b> : interrupteur sur OFF, maintiens <b>G0</b>, branche le câble USB-C à l'ordinateur, relâche G0. "
        "<b>Tab5</b> : branche le câble, maintiens <b>Reset</b> environ 2 secondes, relâche quand la LED verte interne clignote vite.",
        "3. Ouvre <b>ESP Launchpad</b> (espressif.github.io/esp-launchpad) dans Chrome ou Edge, onglet <b>DIY</b>, puis <b>Connect</b> et choisis le port.",
        "4. Dans <b>Flash Address</b>, remplace la valeur par défaut par <b>0x0</b> (pas 0x1000), choisis le fichier .bin, puis <b>Program</b>.",
        "5. Redémarre l'appareil et branche la radio : « K1 CONNECTED » s'affiche sur le Cardputer, la Tab5 fait apparaître la radio.",
    ])
    s += [P("Le Cardputer n'a qu'un port USB-C : il ne peut pas rester branché à l'ordinateur pendant qu'il pilote la radio.", st_cap)]

    s += [H("Clavier du Cardputer")]
    s += [Tab([
        ["Touche du Cardputer", "Touche de la radio"],
        ["M ou Entrée", "MENU, valider"],
        ["Retour arrière ou `", "EXIT"],
        ["0 à 9", "chiffres"],
        ["F, - ou Fn seule", "F (#)"],
        ["=", "* (scan)"],
        [", ou ;  ·  / ou .", "monter  ·  descendre"],
        ["Fn + 1 · Fn + 2", "touche latérale 1 · touche latérale 2"],
        ["Touche tenue 500 ms (ou Shift)", "appui long"],
        ["G, O, B, W, X · P · I · K", "couleur de l'écran · effet pixels · inversion · rémanence"],
    ], [3.0, 5.0])]

    s += [CondPageBreak(50 * mm), H("La position GPS vers la radio")]
    s += Bul([
        "Branche le module <b>Mini GPS/BDS (U032)</b> ou <b>Unit GPS v1.1 (U032-V11)</b> sur le port Grove A de la Tab5 : aucun réglage, la vitesse du module est trouvée seule (9600 bauds pour l'ancien, 115 200 pour le v1.1, et d'autres vitesses courantes). Chaque position valide est envoyée à la radio tant que le câble est branché. Après un changement de module, redémarre la Tab5.",
        "La radio garde la position 15 secondes en mémoire vive (service <b>gps_position</b> de l'API 4, fiche K10) : l'application <b>APRS</b> l'utilise à chaque balise, <b>GeoNav</b> s'en sert comme position « maison » (fiches 36 et 22).",
        "Sans réception GPS, les deux applications reprennent la position saisie dans l'écran EDIT d'APRS, qui n'est jamais écrasée.",
        "Le premier calage du module peut demander une vue dégagée du ciel.",
    ])
    s += [H("Bon à savoir")]
    s += Bul([
        "En attendant la radio, la Tab5 affiche alternativement les deux façons de la brancher (câble USB-C ou câble à double jack) et la version de K1Viewer (1.2.6 avec la v8.0.0).",
        "Pendant la liaison, la Tab5 baisse son rétroéclairage à 10 % quand la radio se met en veille profonde, et le remonte à son réveil.",
        "La lampe dessinée suit la vraie lampe de la radio, clignotement et SOS compris.",
        "La compatibilité du Cardputer Adv n'est pas annoncée par l'auteur tant qu'elle n'a pas été vérifiée sur un vrai appareil.",
        "K1Viewer n'émet rien par lui-même : c'est la radio qui émet, avec ses réglages et dans le cadre de ta licence.",
    ])
    s += [Sp(2), P("Sources : README de tools/m5stack/cardputer-k1viewer et tools/m5stack/tab5-k1viewer, dépôt github.com/armel/uv-k1-k5v3-firmware-custom, étiquette v8.0.0 (22 décembre 2026 ; Tab5 K1Viewer 1.2.6).", st_cap)]
    s += [Sp(3)] + NotesBox(4)
    import csifw as _csifw
    s += _csifw.bt()
    return s
