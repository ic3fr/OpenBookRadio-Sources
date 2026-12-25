# -*- coding: utf-8 -*-
"""Fiche K09 : menu de la radio (Fusion F4HWN), tous les réglages par catégorie.
D'après le manuel F4HWN (page Menu, v6) et la liste des menus de la v8.0.0 (ui/menu_list.def, ui/menu.c)."""
from lib import *
from reportlab.platypus import CondPageBreak

W4 = [1.25, 2.9, 2.15, 1.7]


def cat(title, rows):
    return [CondPageBreak(35 * mm), H(title), Tab([["Menu", "Rôle", "Valeurs", "Pour l'écoute"]] + rows, W4)]


def story():
    s = []
    s += Fiche("k09", 9, "K09", "Menu de la radio : tous les réglages",
               "Fusion (F4HWN) : chaque réglage, ses valeurs et le réglage conseillé pour l'écoute",
               "manuel F4HWN + v8.0.0")
    s += [Note("Ouvrir et parcourir le menu.",
               "<b>M</b> ouvre le menu sur la liste des <b>catégories</b> (Channels, Scan, Keys, Power, Display, Timers, Audio, Radio, DTMF, puis All). "
               "UP / DOWN choisit (LEFT / RIGHT sur UV-K1 selon SetNav), <b>M</b> ouvre la catégorie puis le réglage, <b>M</b> valide, <b>EXIT</b> remonte. "
               "La catégorie <b>All</b> garde l'ordre numéroté d'origine : sur l'écran des catégories, taper le numéro d'un réglage y mène directement. "
               "GOGUFW et Brass reprennent ce menu et y ajoutent leurs propres réglages (fiches K08, K13 et K14). Sonic et Falcon ont un menu à eux (fiches K12 et K11).")]
    s += [P("La colonne « Pour l'écoute » donne un point de départ, pas une règle. Les réglages notés <b>v7</b> sont apparus avec la version 7.0.0 (18 novembre 2026), les <b>v8</b> avec la 8.0.0 (22 décembre 2026).", st_cap)]

    s += cat("Channels : le canal ou le VFO en cours", [
        ["Step", "Pas de fréquence (UP / DOWN avancent de ce pas)", "0,01 à 500 kHz", "12,5 (PMR, marine) · 25 ou 8,33 (aviation) · 9 ou 10 (PO)"],
        ["Power", "Puissance d'émission", "USER, LOW 1 à 5, MID, HIGH", "sans effet en écoute"],
        ["SetPwr", "Valeur de la puissance USER", "&lt; 20 mW à 5 W", "—"],
        ["RxDCS / RxCTCS", "Code DCS ou sous-ton CTCSS attendu pour ouvrir le squelch ; * SCAN dans ce menu cherche le code reçu", "OFF ou un code", "OFF pour tout entendre (fiche 10)"],
        ["TxDCS / TxCTCS", "Code ou sous-ton envoyé en émission", "OFF ou un code", "—"],
        ["TxODir / TxOffs", "Sens et valeur du décalage d'émission (relais)", "OFF, +, − · MHz", "—"],
        ["W/N · SetNFM", "Largeur de bande · finesse de la FM étroite", "WIDE / NARROW · NARROW / NARROWER", "NARROW en PMR et radioamateur ; WIDE pour la FM large"],
        ["BusyCL", "Interdit l'émission quand le canal est occupé", "OFF / ON", "—"],
        ["Compnd", "Compandeur (compression à l'émission, expansion à la réception) ; les deux radios doivent l'avoir", "OFF, TX, RX, TX/RX", "OFF, sauf correspondant qui l'utilise"],
        ["Mode", "Démodulation", "FM, AM, USB (AM et USB : écoute)", "AM pour l'aviation, USB pour la BLU"],
        ["TXLock", "Autorise ou bloque l'émission sur ce canal (hors plan F Lock)", "OFF / ON", "ON sur les canaux d'écoute seule"],
        ["PTT ID", "Envoie le code DTMF de début ou de fin d'émission", "OFF, UP CODE, DOWN CODE, UP+DOWN, APOLLO QUINDAR", "—"],
        ["ChList", "Liste de scan du canal mémoire", "OFF, 1 à 24, ALL", "range chaque thème dans une liste"],
        ["ChSave / ChDele / ChName", "Enregistrer, effacer, nommer un canal mémoire", "1 à 1024 · 10 caractères", "—"],
        ["SetCfg", "Banque de configuration utilisée par le firmware (multiboot)", "CFG M, 1 à 4", "fiche K02"],
    ])
    s += cat("Scan : le balayage", [
        ["ScList", "Listes balayées en mode mémoire", "01 à 24, ALL, MIX (plusieurs listes)", "une liste par usage (aviation, marine…)"],
        ["ScPri · PriCh1 / PriCh2", "Canaux prioritaires vérifiés pendant le balayage", "OFF / ON · un canal", "le canal à ne pas manquer"],
        ["ScnRev", "Reprise après un signal", "CARRIER (0,25 à 20 s après la fin), STOP, TIMEOUT (5 s à 2 min)", "CARRIER 2 à 3 s"],
        ["SetScn", "Moteur de balayage", "NORMAL / FAST", "FAST pour balayer vite, NORMAL si des signaux sont manqués"],
    ])
    s += cat("Keys : touches et verrouillage", [
        ["F1Shrt, F1Long, F2Shrt, F2Long, M Long", "Action des touches latérales (court, long) et de M long", "liste d'actions (MONITOR, SCAN, lampe, spectre…)", "MONITOR sur une touche : ouvrir le squelch"],
        ["KeyLck · SetLck", "Verrouillage automatique · ce qui est verrouillé", "OFF, 15 s à 10 min · KEYS, + ACTIONS, + PTT", "KEYS + PTT pour une radio d'écoute"],
        ["SetKey", "Touche qui lance RescueOps à l'allumage (Fusion)", "MENU, UP, DOWN, EXIT…", "—"],
        ["SetPTT", "Comportement du PTT", "CLASSIC (tenir) / ONEPUSH (appui, appui)", "—"],
        ["1 Call", "Canal d'appel rappelé par 9 Call", "un canal", "ta fréquence d'écoute favorite"],
    ])
    s += cat("Power et Timers : énergie et minuteries", [
        ["BatSav", "Économie de batterie (rapport veille / écoute)", "OFF, 1:1 à 1:5", "1:2 ou 1:3 en veille longue ; OFF pour les signaux brefs"],
        ["BatTxt", "Indication de batterie en plus de l'icône", "NONE, VOLTAGE, PERCENT", "VOLTAGE"],
        ["SetOff", "Mise en veille profonde après inactivité", "OFF, 1 min à 2 h", "OFF pendant une veille radio"],
        ["SetSav", "Économiseur d'écran", "OFF, LOGO, LOGO+, MATRIX", "—"],
        ["TxTOut · SetTOT", "Durée maximale d'émission · alerte de fin", "secondes · OFF, SOUND, VISUAL, ALL", "—"],
        ["SetEOT", "Alerte de fin d'émission", "OFF, SOUND, VISUAL, ALL", "—"],
        ["SetTmr", "Affiche les minuteries RX et TX", "OFF / ON", "ON pour noter la durée d'un message"],
    ])
    s += cat("Display : l'écran", [
        ["ChDisp", "Affichage des canaux", "FREQ, CHANNEL NUMBER, NAME, NAME + FREQ", "NAME + FREQ"],
        ["POnMsg", "Écran de démarrage", "ALL, SOUND, FULL, MESSAGE, VOLTAGE, LOGO, NONE", "—"],
        ["BLTime · BLMin · BLMax", "Durée et luminosité du rétroéclairage", "OFF à toujours · 0 à 10", "BLMin bas pour la nuit et la batterie"],
        ["BLTxRx", "Rétroéclairage à l'émission ou à la réception", "OFF, TX, RX, TX/RX", "RX : l'écran s'allume quand ça parle"],
        ["SetCtr · SetInv", "Contraste · écran inversé", "valeur · OFF / ON", "SetInv ON la nuit"],
        ["SetMet · SetGUI", "Style du S-mètre · de l'interface", "TINY / CLASSIC", "—"],
        ["SetFnt (v7)", "Police de l'interface et des chiffres", "12 combinaisons (NORMAL, CAPS, BLOCK × TERMINUS, ALT, 7 SEGMENT, ORIGINAL)", "au goût ; un aperçu s'affiche"],
        ["SysInf", "Informations système en pages : firmware, compilation, batterie, mémoire, QR codes", "lecture", "vérifier la version et l'emplacement"],
    ])
    s += cat("Audio et Radio : le son et la réception", [
        ["Sql", "Niveau du squelch", "0 (ouvert) à 9", "2 à 4 ; 0 pour les signaux très faibles"],
        ["Mic · MicBar", "Gain du micro · barre de niveau à l'émission", "niveaux · OFF / ON", "—"],
        ["Beep", "Bip des touches", "OFF / ON", "OFF pour une écoute discrète"],
        ["SetVol", "Gain de l'audio de réception", "OFF, 1 à 63", "à monter si le haut-parleur est faible"],
        ["SetRxA", "Profil audio de réception (selon la modulation)", "FM : FLAT, CLEAN, MID, BOOST, MAX · AM : SHARP, STOCK, OPEN", "AM : OPEN pour l'aviation, SHARP si ça siffle"],
        ["SetRxG (v7)", "Porte de bruit de l'audio de réception", "OFF / ON (forcé ON si le compandeur RX est actif : badge COMPND)", "ON pour couper le souffle entre deux messages"],
        ["STE · RP STE", "Suppression du bruit de fin d'émission (direct · relais)", "OFF / ON · OFF, 1 à 10 × 100 ms", "ON"],
        ["Roger", "Bip de fin d'émission", "OFF, ROGER, MDC", "—"],
        ["VOX", "Émission à la voix", "OFF, niveaux", "OFF"],
        ["RxMode", "Usage des VFO du haut et du bas", "MAIN ONLY, DUAL RX RESPOND, CROSS BAND, MAIN TX DUAL RX, FULL RX RESPOND, MAIN TX FULL RX", "DUAL pour surveiller deux fréquences"],
        ["MyCall (v8)", "Ton indicatif, commun à APRS, Beacon, CW Mem et KISS TNC", "10 caractères au plus (A à Z, 0 à 9, /) ; APRS : 1 à 6 lettres ou chiffres, sans /", "à laisser vide sans licence"],
        ["AprsRx (v8)", "Reçoit et garde les trames APRS en arrière-plan, application fermée ; empêche l'économie de batterie", "OFF / ON", "ON sur 144,800 MHz (fiche 36)"],
        ["AprsAk (v8)", "<b>Fait émettre la radio toute seule</b> : accuse réception des messages APRS qui te sont adressés", "OFF / ON", "OFF sans indicatif"],
        ["AprsBn (v8)", "<b>Fait émettre la radio toute seule</b> : envoie ta balise APRS à l'intervalle réglé dans l'application (VFO en FM, squelch différent de 0)", "OFF / ON", "OFF sans indicatif"],
        ["RfLog (v8)", "Enregistre les réceptions et émissions ; l'application RF Log les montre", "OFF / ON (OFF par défaut)", "ON pendant une veille"],
    ])
    s += cat("DTMF : codes à touches", [
        ["UPCode · DWCode", "Code DTMF de début · de fin d'émission", "jusqu'à 16 caractères", "—"],
        ["D ST", "Entendre ses propres tonalités DTMF", "OFF / ON", "—"],
        ["D Prel", "Préchargement avant le DTMF", "× 10 ms", "—"],
        ["D Live", "Affiche les codes DTMF reçus au milieu de l'écran", "OFF / ON", "ON pour lire les codes entendus (fiche 10)"],
    ])

    s += [CondPageBreak(60 * mm), H("Menu caché (Service)")]
    s += [Note("Attention.",
               "Il s'ouvre en maintenant <b>PTT + touche latérale 1</b> à l'allumage, puis apparaît dans la catégorie <b>Service</b> et à la fin de All. "
               "<b>F Lock</b> règle les bandes où l'émission est autorisée : n'émets que dans le cadre de ta licence (fiche R01). <b>Reset ALL</b> efface aussi tous les canaux : sauvegarde avant (fiche 8).")]
    s += [Tab([["Menu", "Rôle", "Valeurs", "Conseil"],
               ["F Lock", "Plan des bandes d'émission", "DEFAULT+, FCC HAM, CA HAM, CE HAM, GB HAM, PMR 446, GMRS FRS MURS, DISABLE ALL, UNLOCK ALL…", "CE HAM (144-146, 430-440) en Europe"],
               ["350 En", "Réception de la bande 350 MHz", "OFF / ON", "—"],
               ["BatCal · BatTyp", "Étalonnage de la tension · type de batterie (calcul du %)", "valeur · 1600, 2200, 3500 mAh K5 ; 1400, 2500 mAh K1", "compare avec un multimètre"],
               ["SetNav", "Sens de navigation", "LEFT / RIGHT (UV-K1) ou UP / DOWN (UV-K5)", "selon ta radio"],
               ["Reset", "Remise à zéro", "VFO (canaux seulement) ou ALL (tout)", "sauvegarde d'abord"]], W4)]
    s += [Sp(2), P("Sources : manuel F4HWN en français (page « Menu », armel.github.io/manual) et liste des menus de l'étiquette v8.0.0 du dépôt github.com/armel/uv-k1-k5v3-firmware-custom (22 décembre 2026). "
                   "Certains réglages n'existent que dans certaines versions : s'il manque sur ta radio, c'est normal.", st_cap)]
    return s
