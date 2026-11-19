# -*- coding: utf-8 -*-
from lib import *


def body():
    s = []
    s += [H("Touches de l'UV-K1 / UV-K5 V3 selon le firmware")]
    s += [Note("Comment lire.",
               "<b>Long</b> = appui long ; <b>F +</b> = touche F (ou F #) puis la touche. Fusion est la base (avec les applications overlay depuis la v7) : GOGUFW et Brass en dérivent, Falcon en reprend la logique avec ses ajouts. "
               "Les actions des touches latérales SK1 et SK2 et de « M Long » sont programmables dans le menu (F1Shrt, F1Long, F2Shrt, F2Long, M Long) : les valeurs ci-dessous sont celles de la documentation. Une flèche UP / DOWN s'appelle LEFT / RIGHT sur UV-K1 selon le réglage SetNav (menu caché 76 / 77)."),
          Sp(3)]
    s += [H("Pavé numérique"), Tab([
        ["Touche", "Fusion (F4HWN) : appui long, puis F +", "Falcon : appui long, puis F +"],
        ["1 BAND", "Long : comme F +. F + : change de bande 1 à 7 ; en mémoire, copie le canal vers le VFO", "Long : copie le canal affiché en mode fréquence, avec ses réglages. F + : canal prioritaire PRICH1 (ou le retire)"],
        ["2 A/B", "F + : bascule le VFO principal (haut / bas)", "Long : change de VFO A/B (DUAL, FULL WATCH, ML WATCH). F + : canal prioritaire PRICH2"],
        ["3 VFO/MR", "F + : bascule fréquence / mémoire", "Long : bascule fréquence / mémoire. F + : canal prioritaire PRICH3"],
        ["4 FC", "F + : copie de fréquence et CTCSS ; enregistrer avec M", "Long : change le pas (enregistré dans le canal en mode mémoire). F + : canal prioritaire PRICH4"],
        ["5 NOAA", "Long : en mémoire, cycle de liste de scan (OFF, 1 à 24, ALL) ; en fréquence, plage de scan. F + : analyseur de spectre", "Long : largeur de bande large / étroite (la FM étroite suit SetNFM). F + : menu des applications"],
        ["6 H/M/L", "F + : puissance du canal", "Long : puissance (LOW 1 à 5, MID, HIGH). F + : Sentinel (LIST / BAND / RANGE)"],
        ["7 VOX", "Long : VOX on/off. F + : lanceur d'applications overlay (fiche K10)", "Long : mode Falcon discret. F + : spectre LIST"],
        ["8 R", "Long : reverse (TX sur la fréquence RX). F + : rétroéclairage manuel on/off", "Long : squelch 1 à 9. F + : spectre BAND"],
        ["9 Call", "Long : canal d'appel. F + : fin du rétroéclairage manuel", "Long : rétroéclairage. F + : spectre RANGE"],
        ["0 FM", "F + : radio FM broadcast", "Long : modulation FM, AM, USB. F + : radio FM broadcast"],
        ["* SCAN", "Court : saisie DTMF. Long : scanner de canaux ou de fréquences. F + : scanner DCS / CTCSS", "Long : scan de la liste du canal, avec les fréquences Monitor (ou de la plage entre A et B en mode fréquence). F + : scan rapide (FastScan) de toutes les mémoires, ou depuis la fréquence du VFO"],
    ], [0.95, 3.6, 3.45])]
    s += [H("Touches de commande"), Tab([
        ["Touche", "Fusion", "Falcon (en plus)"],
        ["MENU (M)", "Court : menu. Long : action « M Long » ; en scan, exclut le canal. En scan, garde le dernier canal trouvé", "Long : action « M Long » (par défaut : lampe). F + MENU : crée un canal en mode fréquence ; sur un canal : EDIT / NEW / DEL CH ; sur 4067 à 4096 : actions de bande"],
        ["EXIT", "Court : quitte, efface un chiffre. Long : efface la saisie, quitte DTMF, moniteur et ScnRng", "Court : efface le dernier chiffre. Long : nouvelle saisie de fréquence. F + EXIT (canal mémoire) : ajoute ou retire sa fréquence du groupe Monitor (50 max.)"],
        ["UP / DOWN", "Menus et listes. F + : squelch", "F + gauche / droite : seuil de squelch en dBm (SQLSCN)"],
        ["F #", "Court : active F +. Long : verrouille le clavier (SetLck choisit ce qui est verrouillé)", "Idem"],
        ["PTT", "Émet (mode SetPTT : CLASSIC ou ONEPUSH). PTT + SK2 : tonalité 1750 Hz. PTT + touche : DTMF", "SK1 / SK2 : PTT 2 (émission sur le VFO non sélectionné)"],
        ["SK1 / SK2", "F1Shrt, F1Long, F2Shrt, F2Long programmables. F + SK1 / SK2 : change le pas. F + appui long : choisit l'action", "Idem + RXMOD, ScanLst Up / Dw, HISTORY, VOX, PTT 2, VFO A/B. Par défaut : F1 court ScanLst Up, F1 long MONITOR, F2 court ScanLst Dw, F2 long RXMOD"],
    ], [1, 3.6, 3.4]), Sp(2),
        P("SetLck : KEYS verrouille le clavier ; KEYS + ACTIONS verrouille aussi les raccourcis latéraux et M Long ; KEYS + PTT verrouille l'émission ; KEYS + ACTIONS + PTT verrouille tout.", st_cap)]
    s += [H("Dans le spectre et Sentinel (Falcon)"), Tab([
        ["Touche", "Action"],
        ["1 / SK2", "Saute la réception en cours / met la fréquence en liste noire"],
        ["2 · 3", "Rétroéclairage · vitesse normale / rapide"],
        ["4 · 8", "Spectre BAND / RANGE : zoom autour de la dernière réception (±800 à ±50 kHz) · cascade on/off"],
        ["5 · 6 · 7", "Écran détaillé de la fréquence · LIST / BAND / RANGE · SKIP MEM (saute les fréquences en mémoire, v4.0.0)"],
        ["9 · 0", "Historique (200 détections) · modulation de la session"],
        ["* / F", "Spectre : seuil de squelch en dBm plus ou moins ; Sentinel : squelch relatif"],
        ["SK1", "NORMAL, FREQ LOCK, MONITOR"],
        ["Gauche / droite", "Liste ou bande précédente / suivante ; en RANGE, décale la plage de sa largeur"],
        ["PTT · EXIT", "Émet selon l'option PTT (CHANNEL ou LAST RX) · retour au VFO"],
        ["MENU · long MENU", "Sélections de listes ou bandes · page des paramètres"],
    ], [1.6, 6.4])]
    s += [H("Sonic V76 : touches différentes"), Tab([
        ["Écran principal (L = appui long)", "Action"],
        ["L0 · L1 · L2", "MR : copie le canal vers le VFO · squelch plus fort · largeur de bande"],
        ["L3 · L4 · L5", "Modulation AM / FM / USB · puissance L / M / H · pas"],
        ["L6 · L7", "Bascule MR / VFO · MR : numéro de liste du canal"],
        ["L8 · L9", "Indication par la lampe en réception · rétroéclairage constant"],
        ["F2", "MR : supprime le canal ; VFO : conserve la fréquence"],
        ["F6 · F7 · F8", "Spectre en plage (RANGE) · en listes · en bandes"],
        ["F0", "Radio FM broadcast"],
    ], [2.6, 5.4]), Sp(3), Tab([
        ["Dans le spectre / ULTRA WATCH", "Action"],
        ["1 · 2 · 3", "Saute la fréquence · rétroéclairage · scan rapide ou lent"],
        ["4 · 5 · 6", "Listes ou bandes scannées · menu d'options (valeurs avec 1 et 3) · change de mode listes / bandes / plage"],
        ["7 · 8 · 9", "Enregistre les réglages · spectre brut ou lissé et ULTRA WATCH · modulation"],
        ["0", "Historique (200 entrées)"],
        ["* · #", "Seuil DYNSQL plus ou moins ; appui long : DYNSQL coupé"],
        ["SK1 · SK2", "Verrouille la fréquence (FL), puis moniteur · liste noire (# dans l'historique)"],
        ["MENU", "Registres bas niveau : LNA, PGA, MIX... (navigation avec 2 et 8)"],
        ["Dans l'historique", "1 : scanne l'historique · 2 : enregistre sur un canal libre · 3 : supprime · 5 : menu · 6 : close call · 8 : sauvegarde en flash"],
    ], [2.6, 5.4]), Sp(2),
        P("Sonic : réinitialisation complète en allumant avec PTT + SK2 maintenus (écran d'avertissement, tenir 4 secondes). LED rouge en émission, verte en réception, jaune clignotante pendant un scan ou un close call.", st_cap)]
    s += [H("Fusion : applications (F + 7)"), Tab([
        ["Application", "Touches principales"],
        ["Sig Finder (fiche 45)", "1 : FOLLOW / SWEEP · 2 : mode audio · 3 : atténuation · 4 : atténuation auto · 5 : vitesse de décroissance · M : remise à zéro · maintenir F : verrouille · EXIT : quitte"],
        ["ATIS RX (fiche 19)", "UP / LEFT et DOWN / RIGHT : station plus récente / plus ancienne · 1 : haut-parleur · 2 : efface · EXIT : quitte"],
    ], [1.8, 6.2])]
    s += [H("Brass (ex-NR7Y CW) : touches CW"), Tab([
        ["Touche (appui long)", "Action"],
        ["0 FM", "Modulation FM, AM, USB, CW (le squelch s'ouvre en USB et CW) ; F puis long 0 : application radio FM (si installée)"],
        ["4 FC", "Largeur du filtre large / étroit en CW et USB : F puis long 4 (W ou N sur la ligne d'état)"],
        ["5 NOAA", "Oscillateur d'entraînement CW (VFO en CW ; sur K1 : F puis long 5)"],
        ["7 VOX", "Break-in CW"],
        ["8 R", "Cross-mode SSB : émission décalée de la tonalité (CWfreq)"],
    ], [2, 6])]
    s += [Sp(3), Note("À compléter.",
                      "GOGUFW : raccourcis dans la fiche K13. Fusion : les touches détaillées du spectre ne sont pas reprises ici. Les touches des applications dépendent de la version de l'application installée. Sources : wiki F4HWN (Button functions), guide utilisateur Falcon (à vérifier sur la 3.0), manuel Sonic V72, documentation NR7Y CW.")]
    return s
