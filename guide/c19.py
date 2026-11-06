# -*- coding: utf-8 -*-
"""Fiche 22 : Bluetooth et Wi-Fi."""
from lib import *


def story():
    s = []
    s += Fiche("22", 4, "22", "Bluetooth et Wi-Fi", "La bande 2,4 GHz et le 5 / 6 GHz : canaux, puissances, ce qu'on peut observer", "valeurs usuelles")
    s += [Note("En bref.",
               "Le Bluetooth et le Wi-Fi sont les deux liaisons sans licence les plus répandues : ils vivent dans les bandes ISM <b>2,4 GHz</b> (partagées avec le Zigbee, les fours à micro-ondes, les drones...), puis <b>5 GHz</b> et <b>6 GHz</b> pour le Wi-Fi récent. "
               "Ni l'UV-K1 ni une clé RTL-SDR classique (limitée vers 1,7 GHz) n'arrivent à ces fréquences : pour les observer, on utilise un téléphone, une carte ESP32, un adaptateur Wi-Fi ou un SDR large bande."),
          Sp(3), Kpi([("2,4 GHz", "bande ISM : 2400 - 2483,5 MHz"), ("40", "canaux Bluetooth LE (2 MHz)"), ("13", "canaux Wi-Fi 2,4 GHz en Europe"), ("100 mW", "e.i.r.p. max. à 2,4 GHz")]), Sp(3)]
    s += [Img("wifi_ble_24.png", width=FW * 0.9)]
    s += [H("Bluetooth : classique et basse consommation"), Tab([
        ["", "Bluetooth classique (BR/EDR)", "Bluetooth Low Energy (BLE)"],
        ["Canaux", "79 canaux de 1 MHz, saut de fréquence (1600 par seconde)", "40 canaux de 2 MHz (2402 à 2480 MHz) : 3 de publicité (37, 38, 39) et 37 de données"],
        ["Modulation", "GFSK, puis PSK pour les débits plus rapides", "GFSK"],
        ["Usage", "Audio (casques, enceintes), voiture, manettes", "Capteurs, montres, balises (beacons), traceurs, nœuds Meshtastic et MeshCore (fiches 20 et 21)"],
        ["Puissance", "Classe 1 : 100 mW ; classe 2 : 2,5 mW ; classe 3 : 1 mW", "Jusqu'à 100 mW en Bluetooth 5, souvent 1 à 10 mW"],
        ["Portée", "Environ 10 m (classe 2)", "Quelques dizaines de mètres ; le mode « longue portée » du Bluetooth 5 va plus loin"],
    ], [1.0, 3.5, 3.5]), Sp(2),
        P("Le saut de fréquence adaptatif évite les canaux occupés par le Wi-Fi. Un appareil BLE se signale sur les trois canaux de publicité ; un scanner de téléphone les écoute et affiche le nom, le type d'appareil et la force du signal (RSSI), ce qui donne une idée très approximative de la distance.", st_cap)]
    s += [H("Wi-Fi : bandes et canaux en Europe")]
    s += [Img("wifi_5_6.png", width=FW * 0.9)]
    s += [Tab([
        ["Bande", "Canaux", "Puissance max.", "À savoir"],
        ["2,4 GHz", "1 à 13 (2412 à 2472 MHz), 20 MHz de large, un tous les 5 MHz ; le 14 (2484 MHz) n'existe qu'au Japon", "100 mW e.i.r.p.", "Très encombrée. Les canaux 1, 6 et 11 se chevauchent le moins"],
        ["5 GHz (5150 - 5350)", "Canaux 36 à 64, 20 à 160 MHz de large", "200 mW e.i.r.p.", "Intérieur seulement ; DFS à partir de 5250 MHz"],
        ["5 GHz (5470 - 5725)", "Canaux 100 à 140", "1 W e.i.r.p.", "DFS obligatoire : la borne quitte un canal où elle détecte un radar"],
        ["6 GHz (5945 - 6425)", "24 canaux de 20 MHz (jusqu'à 320 MHz groupés)", "LPI 200 mW (intérieur) ; VLP 25 mW (portable)", "Wi-Fi 6E et 7 ; pas de DFS ; il faut du matériel récent"],
    ], [1.5, 3.1, 1.6, 2.6]), Sp(2),
        P("Numéro de canal 5 GHz : fréquence centrale = 5000 + 5 × numéro (le canal 36 est à 5180 MHz). Les valeurs viennent de la réglementation européenne résumée par des guides techniques : confirme celles de ton pays auprès de ton régulateur.", st_cap)]
    s += [H("Les générations de Wi-Fi"), Tab([
        ["Nom", "Norme", "Bandes"],
        ["Wi-Fi 4", "802.11n", "2,4 et 5 GHz"],
        ["Wi-Fi 5", "802.11ac", "5 GHz"],
        ["Wi-Fi 6", "802.11ax", "2,4 et 5 GHz"],
        ["Wi-Fi 6E", "802.11ax", "2,4, 5 et 6 GHz"],
        ["Wi-Fi 7", "802.11be", "2,4, 5 et 6 GHz, canaux jusqu'à 320 MHz"],
    ], [1.2, 1.4, 5.4]), Sp(2)]
    s += [H("Observer sans rien casser"), Tab([
        ["Je veux voir...", "Outil", "Remarque"],
        ["Les appareils Bluetooth LE autour de moi", "Application de téléphone (nRF Connect, LightBlue), ou carte ESP32 qui scanne", "Nom, adresse, RSSI ; ne lit pas le contenu chiffré"],
        ["Les réseaux Wi-Fi et leurs canaux", "Application d'analyse Wi-Fi, ou analyseur sur ordinateur", "Choisir le canal le moins chargé"],
        ["Le détail des trames", "Adaptateur Wi-Fi en mode moniteur, Wireshark ou Kismet ; sniffer BLE (clé nRF52840) ; Ubertooth pour le Bluetooth classique", "Passif seulement ; voir la légalité plus bas"],
        ["Le signal en radio", "SDR large bande : HackRF One, PlutoSDR, bladeRF (environ 6 GHz). Une clé RTL-SDR classique s'arrête vers 1,7 GHz et exige un convertisseur", "Bande instantanée de 20 MHz environ : un canal à la fois"],
    ], [2.4, 3.6, 2.0]), Sp(2),
        P("Sur un waterfall, le Wi-Fi 2,4 GHz forme un bloc large d'environ 20 MHz qui s'allume par rafales ; le Bluetooth, plus étroit, saute d'un canal à l'autre ; le four à micro-ondes est un bloc très large autour de 2,45 GHz.", st_cap)]
    s += [H("Interférences fréquentes à 2,4 GHz")]
    s += Bul([
        "<b>Four à micro-ondes</b> (≈ 2,45 GHz), <b>Zigbee, Thread et Matter</b> (canaux 11 à 26, de 2405 à 2480 MHz), caméras et interphones sans fil, drones et liaisons vidéo, claviers et souris sans fil.",
        "<b>Conseils</b> : préférer le 5 GHz pour les appareils fixes proches de la borne ; sur 2,4 GHz, rester sur les canaux 1, 6 ou 11 ; éloigner la borne du four et des câbles USB 3.0 mal blindés.",
        "<b>Antenne</b> : à 2,44 GHz, un quart d'onde mesure environ 2,9 cm (formule de la fiche 1, coefficient 0,95) ; à 5,5 GHz, environ 1,3 cm.",
    ])
    s += [Note("Légalité.", "Capter les annonces publiques (noms de réseaux, publicité Bluetooth) est permis, mais <b>intercepter, enregistrer ou déchiffrer les échanges d'autrui est interdit</b> dans la plupart des pays, de même que se connecter à un réseau sans accord. Les brouilleurs, les attaques de désauthentification et les amplificateurs ou antennes qui font dépasser les puissances autorisées sont interdits. Les limites de puissance varient selon le pays ; vérifie celles de ton régulateur.")]
    s += [Sp(3)] + NotesBox(4, "Notes personnelles (canaux utilisés, appareils, mesures)")
    s += [P("Sources : spécifications et fiches techniques Bluetooth LE, SigID Wiki, résumés de la réglementation européenne Wi-Fi (rfessentials, Qorvo) ; à confirmer avec le régulateur de ton pays.", st_cap)]
    return s
