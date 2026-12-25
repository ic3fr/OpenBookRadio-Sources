# -*- coding: utf-8 -*-
"""Annexe UV-K, fiche K16 : applications overlay de Fusion v8 (ancienne édition Labs) et applications des utilisateurs."""
from lib import *
from reportlab.platypus import PageBreak, CondPageBreak
from reportlab.platypus import Image as RLImage
import c12

APPS = {}
for _g, _rows in c12.GROUPS:
    for r in _rows:
        APPS[r[0]] = r

SHEETS = [
    ("K16", "Chercher une source", ["Sig Finder", "FoxHunt", "Beacon (émission)", "Beam (émission)", "EPIRB 406", "QR Map", "PMR446 (émission)", "AirCopy (émission)"]),
    ("K16", "Avions, bateaux et sondes", ["ACARS RX", "AIS RX", "ATIS RX", "DSC RX", "Sonde", "GeoNav"]),
    ("K16", "POCSAG, APRS et KISS", ["POCSAG RX", "APRS (émission)", "KISS TNC"]),
    ("K16", "Tons, Morse et SSTV", ["ToneCall (émission)", "CW Decode", "CW Keyer (émission)", "CW USB (émission)", "SSTV (émission)", "AF Scope"]),
    ("K16", "Mesure, utilitaires et démonstrations", ["Spectrum", "RF Log", "AF Spectro", "Spectrum3D", "SystemInfo", "Flash Map", "Resistor", "Cube3D, Plasma"]),
]

# logos des applications, repris du catalogue UV Studio (icônes SVG d'app-catalog.js, F4HWN)
ICON = {
    "Sig Finder": ["sigfinder"], "FoxHunt": ["foxhunt"], "Beacon (émission)": ["beacon"], "Beam (émission)": ["beam"],
    "EPIRB 406": ["epirb406"], "QR Map": ["qrmap"], "ACARS RX": ["acarsrx"], "AIS RX": ["aisrx"], "ATIS RX": ["atisrx"],
    "DSC RX": ["dscrx"], "Sonde": ["sonde"], "Spectrum": ["spectrum"], "RF Log": ["rflog"], "PMR446 (émission)": ["pmr446"], "AirCopy (émission)": ["aircopy"], "GeoNav": ["geonav"], "POCSAG RX": ["pocsagrx"],
    "APRS (émission)": ["aprs"],
    "KISS TNC": ["kisstnc"], "ToneCall (émission)": ["tonecall"], "CW Decode": ["cwdecode"], "CW Keyer (émission)": ["cwkeyer"],
    "CW USB (émission)": ["cwusb"], "SSTV (émission)": ["sstv"], "AF Scope": ["afscope"], "AF Spectro": ["afspectro"],
    "Spectrum3D": ["spectrum3d"], "SystemInfo": ["systeminfo"], "Flash Map": ["flashmap"], "Resistor": ["resistor"],
    "Cube3D, Plasma": ["cube3d", "plasma"],
}
# applications du catalogue v8.0.0 non détaillées dans la fiche K16
EXTRA = [
    ("broadcastfm", "Broadcast FM", "Écoute les stations de radio FM"),
    ("cwmem", "CW Mem (émission)", "Envoie des messages Morse enregistrés, depuis CW Keyer ou CW USB (paddle : fiche DIY18)"),
    ("cwmemedit", "CW Mem Edit", "Modifie l'indicatif (MyCall depuis la v8) et les messages utilisés par CW Mem"),
    ("cwtrainer", "CW Trainer", "Apprend et fait pratiquer le Morse : manipulation libre avec décodage en direct, exercices de copie et d'écoute-répétition"),
    ("scan406", "Scan 406", "Balaie les onze canaux Cospas-Sarsat 406 MHz et passe les salves de balises de première génération à EPIRB 406 (fiche 29). Version 1.9 (v7) : seuil qui suit le bruit de plus près, plus de blocage sur le bruit ; une balise proche, qui déborde sur tous les canaux, est rattachée à son vrai canal ; une porteuse continue est traitée comme un brouillage ; la touche 1 ajoute la veille de la sirène des balises ELT ou PLB sur 121,500 et 121,375 MHz (exercices), avec passage à Sig Finder. Un filtre coupe-bande FM (88-108 MHz) entre l'antenne et la radio aide beaucoup sur 121 MHz"),
]


def head(n):
    ids = ICON.get(n, [])
    if not ids:
        return [H(n)]
    cells = [RLImage(IMG + f"app_{i}.png", width=7 * mm, height=7 * mm) for i in ids]
    st = ParagraphStyle("hi", fontName="DV-B", fontSize=11, leading=14, textColor=cc())
    t = Table([cells + [Paragraph(fix(n), st)]], colWidths=[8.6 * mm] * len(ids) + [FW - 8.6 * mm * len(ids)])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5)]))
    t.keepWithNext = 1
    return [Spacer(1, 2.2 * mm), t]


CAP = ("NAV = UP / DOWN (UV-K5 V3) ou LEFT / RIGHT (UV-K1). F puis X = F puis la touche, en général l'action inverse. EXIT quitte l'application. "
       "Les applications « émission » exigent un indicatif radioamateur ou un usage autorisé.")


GREEN = colors.HexColor("#1B9E3E")
RED = colors.HexColor("#D32F2F")
TX_EXTRA = {"KISS TNC"}          # reçoit et peut émettre via un TNC KISS
NOKEYS = "Touches à compléter."

# (nom affiché, nom dans APPS/EXTRA, fichier d'écran)
_DETAIL = {n: (r[1], r[2]) for n, r in APPS.items()}
for _i, _n, _d in EXTRA:
    _DETAIL.setdefault(_n, (_d, NOKEYS))
_DETAIL["CW Mem Edit"] = ("Modifie l'indicatif (MyCall depuis la v8) et les messages utilisés par CW Mem", "UP / DN : choisir un message · MENU : modifier · EXIT : enregistrer et quitter")
_DETAIL["CW Trainer"] = ("Apprend et fait pratiquer le Morse : manipulation libre avec décodage en direct, exercices de copie et d'écoute-répétition",
                         "0 : mode · 1 : manipulateur (KEY) · 2 : vitesse (WPM) · 3 : tonalité (HZ) · 5 : inverser les contacts (SWAP) · 6 : effacer")
_DETAIL["ChannelBook"] = ("Parcourt les canaux mémoire par liste de scan, par lettre ou par numéro, puis règle le VFO sur le canal choisi. Demande la v7 ou plus (API 4)",
                          "NAV : défile (maintenu : répète) · M : ouvre le groupe, choisit le canal · F : répertoire suivant (listes, ALPHANUM, numéros) · 0 à 9 : numéro de mémoire · * : efface un chiffre · EXIT : efface, remonte ou quitte")
_ICON_ID = {n: ids[0] for n, ids in ICON.items() if ids}
for _i, _n, _d in EXTRA:
    _ICON_ID[_n] = _i
_ICON_ID["CW Mem Edit"] = "cwmemedit"; _ICON_ID["CW Trainer"] = "cwtrainer"; _ICON_ID["Broadcast FM"] = "broadcastfm"

# Les applications, par ordre alphabétique (sans Cube3D et Plasma, ni les jeux)
ALL = sorted(set(list(_DETAIL.keys())) - {"Cube3D, Plasma"},
             key=lambda n: n.replace(" (émission)", "").casefold())
for _need in ("Broadcast FM",):
    if _need not in ALL:
        ALL.append(_need)
    _DETAIL[_need] = ("Écoute les stations de radio FM",
                      "0 à 9 : saisir la fréquence ou le canal · NAV : accorder · * : recherche manuelle · MENU : enregistrer ou supprimer · F puis 1 : changer de bande · F puis 3 : VFO ou mémoires · F puis * : recherche automatique · EXIT : quitter")
ALL = sorted(set(ALL), key=lambda n: n.replace(" (émission)", "").casefold())
CARDS_ORDER = [n for n in ALL]
# jeux et démonstrations du catalogue v8 : dans la liste de K16, sans pavé
# règle de l'auteur (19/11/2026, permanente) : jamais de jeux dans le livre ; les deux démonstrations graphiques restent dans la liste, sans pavé
GAMES = [("Cube3D", "Démonstration graphique : un cube en 3D qui tourne en temps réel"), ("Plasma", "Démonstration graphique : effet plasma animé")]
_ICON_ID.setdefault("Cube3D", "cube3d"); _ICON_ID.setdefault("Plasma", "plasma")
LIST = sorted([(n, _DETAIL[n][0]) for n in ALL] + GAMES, key=lambda x: x[0].replace(" (émission)", "").casefold())
SCREEN = {}
import re as _re
def _slug(n):
    return _re.sub(r"[^a-z0-9]+", "_", n.replace(" (émission)", "").lower()).strip("_")
def _title(n):
    return n.replace(" (émission)", "")
SHEET_KEYS = ["K16", "K16", "K16", "K16"]
# applications des utilisateurs (dépôt fusion-community, onglet Community de UV Studio) : (id, nom, auteur, version, fonction, touches, émet ?)
COMMUNITY = [
    ("bandscan", "BandScan", "atakusi", "1.0", "Scanner UHF « large bande » avec AM.", NOKEYS, False),
    ("flexrx", "FLEX RX", "Bob Strijk", "0.1", "Reçoit les messages P2000 néerlandais (bipeurs des secours, protocole FLEX, proche du POCSAG : fiche 46).", NOKEYS, False),
    ("horusrx", "Horus RX", "Alex", "0.3", "Reçoit la télémétrie Horus Binary (4FSK) des ballons stratosphériques amateurs : position, altitude, synchro et CRC (fiche 22).", NOKEYS, False),
    ("cwtxrx", "CW Tx Rx (émission)", "BernieMad", "1.3", "Émission et réception du Morse dans une seule application : texte tapé envoyé en CW, vitesse en mots par minute.", "PTT : émettre · MENU : mode · F : réception · * : effacer · UP / DOWN : vitesse (WPM)", True),
    ("cbskaner", "CBSkaner", "SP6HAX", "1.0", "Scanner CB pour l'UV-K1.", NOKEYS, False),
    ("invaudio", "InvAudio", "DO7OO", "1.2.1", "Inverseur audio, de 2 kHz à 5 kHz.", NOKEYS, None),
    ("messenger", "MESSENGER", "Claudiu Panga", "1.8", "Envoie et reçoit de courts messages par modem FSK. Annoncée pour un firmware « ReFleX v6.3.0 » (non identifié).", "MENU : écrire / envoyer · 0 : espace · * : ABC / abc / 123 · F : effacer · EXIT : quitter", True),
    ("noisefind", "NOISE FIND", "Claudiu Panga", "1.7", "Chasse aux parasites : le bip s'accélère et monte en approchant de la source ; surveille 8 fréquences fixes, sans accord. Annoncée pour « ReFleX v6.3.0 ».", NOKEYS, False),
    ("rttyrx", "RTTY RX", "Alex", "0.1", "Décode le RTTY (ASCII ou Baudot, 45 à 300 bauds, shift automatique), avec la télémétrie UKHAS des ballons et le passage de la position à QR Map (fiche 22).", NOKEYS, False),
    ("temp433", "Temp 433", "Maciekbac", "0.5", "Lit les capteurs sans fil de température et d'humidité sur 433 MHz (Nexus, inFactory, Rubicson, Bresser, Auriol et autres) ; réception seule (fiche 23).", "1 : haut-parleur · 2 : efface · 3 : sensibilité · 4 : °C / °F · 5 : AUTO / VFO · MENU : détails", False),
    ("wrcx212cb40", "WRCX212 CB-40", "WRCX212", "0.3", "Récepteur CB expérimental de 40 canaux en AM, FM et BLU, avec balayage et squelch ; émission bloquée.", "M : mode · 5 : scan · * : écoute (MON)", False),
    ("cwpractice", "CW PRACTICE", "Claudiu Panga", "1.2", "Entraînement simple au Morse : la lettre et son code s'affichent en grand. Annoncée pour « ReFleX v6.3.0 ».", "MENU : mode · EXIT : quitter", False),
    ("doppler", "Doppler", "MBHG", "1.0", "Suit le décalage Doppler d'un satellite (ISS…) ou d'un avion et recentre l'accord tout seul pendant le passage, à partir de l'heure de lever, de la durée, de l'élévation maximale et de l'altitude (fiche 42). Réception seule ; accord à ±2 MHz du VFO. Source et licence : github.com/MarcBoettinger/uv-k1-k5v3_Doppler.",
     "4 : préparer un passage · NAV : accord (correction gardée) · 1 / 3 : RIT · 0 : remise à zéro · 8 : « c'est le point le plus proche » · 9 : battement nul auto · * : pas · F : approche / éloignement · MENU : saisir F0 et la vitesse", False),
    ("selcall", "SelCall", "Nosen92", "1.0", "Décode les appels sélectifs CCIR à 5 tons (3 à 10 chiffres, ton de répétition E) et garde un petit historique ; l'audio reçu passe en FM étroite. Écrite pour Labs 6.0.0 à 6.3.0 (API 1), pas encore republiée pour la v7. Apache 2.0.", "3 : moniteur on/off · MENU : efface l'historique · EXIT : quitter", False),
    ("tpmseu", "TPMS EU", "M3COL", "1.3.2", "Liste en direct les capteurs de pression des pneus (Ford, Toyota, Schrader MRXGG4) sur 433,92 MHz (ou 315 MHz) : modèle, identifiant, pression, température, signal. Réception seule. Source : github.com/swooningfish/uv-k1-k5v3_tpmsrx.", "1 : haut-parleur · 2 : bande 315 / 433,92 MHz · * : FSK / OOK / AUTO · 0 : rétroéclairage", False),
    ("hfreceiver", "HF Receiver", "Kosta", "1.3.2", "Reprend l'application radio FM pour piloter le récepteur Si4732 ajouté par modification (fiches K05 et K15) : AM et ondes courtes. Sur une radio non modifiée, elle affiche un code d'erreur. Ne fonctionne pas avec la carte IOTCU : le Si4732 reçoit mais aucun son ne sort (essai de l'auteur du livre, 10 décembre 2026).", NOKEYS, False),
    ("marinevhf", "Marine VHF", "Nosen92", "1.3", "Canaux de la VHF marine par leur numéro, avec double veille sur le canal 16 (fiche 19). Écrite pour Fusion v7.0.0 (API 4).", NOKEYS, None),
    ("subghzread", "SubGHz Read", "Alex", "0.1", "Lecteur, en réception seule, des télécommandes de portail, sonnettes et capteurs, à la manière d'un Flipper : plus de 35 protocoles reconnus par leur nom, les signaux inconnus affichés en hexadécimal (PWM, PPM, Manchester) (fiche 23). Écrite pour Fusion v7.0.0.", NOKEYS, False),
    ("cwqsotrainer", "CW QSO Trainer", "anthony m7taw", "0.2", "Entraînement au contact (QSO) en Morse avec ton manipulateur : écoute la station, puis réponds en suivant le texte affiché. Annoncée pour Brass (fiche K14).", "MENU : vérifier · * : effacer · 1 : réécouter", None),
    ("tpmseu2", "TPMS EU2", "M3COL", "1.3.2", "Capteurs de pression des pneus Vauxhall, Opel, Saab, et BMW / Mini à capteur Schrader, sur 433,92 MHz. Réception seule.", "MENU : réglages · 0 : rétroéclairage", False),
    ("tpmsna", "TPMS NA, TPMS NA2", "M3COL", "1.3.2", "Variantes pour l'Amérique du Nord, sur 315 MHz (hors région 1) : Ford, Toyota, Schrader MRXGG4 (NA) ; Chevrolet et autres GM, Subaru, Nissan et Infiniti (NA2). Réception seule.", "2 : bande · * : FSK / OOK · 0 : rétroéclairage", False),
    ("smsforfun", "SMS for fun", "14GCF1375 Fabrice", "2.3", "Envoie et reçoit de courts messages texte entre radios. Écrite pour Fusion v7.0.0 (API 4). L'écran d'exemple est sur 446,500 MHz : en PMR446, seule une radio agréée peut émettre, ce que ne sont ni l'UV-K1 ni l'UV-K5 V3.", "PTT : envoyer (long : rappel) · F : effacer · 0 : espace · * : ABC / abc / 123 (long : fréquence)", True),
    ("sondedfm17", "Sonde DFM17", "KE9DTJ (jjlamont)", "0.1", "Décode les radiosondes Graw DFM17 et DFM09 (fiche 22) : numéro de série, position GPS, altitude, vitesses, cap, température de l'air et tension de la pile. VFO en FM large sur la fréquence de la sonde (400 à 406 MHz). Réception seule. Écrite pour Fusion v7.0.0 (API 3).", "1 : haut-parleur · 2 / F + 2 : +5 / -5 kHz · 3 / F + 3 : atténuation · 4 : décalage à zéro · 5 : bip · 7 : QR Map · MENU : GeoNav", False),
    ("tpmseu3", "TPMS EU3", "M3COL", "1.3.2", "Capteurs de pression des pneus Renault et Ford sur 433,92 MHz (FSK). Réception seule.", NOKEYS, False),
    ("chspectrum", "Ch Spectrum", "PixelOrange", "2.0", "Balayage rapide des canaux mémoire, en barres de niveau, inspiré du balayage de canaux de kamilsss655. Écrite pour Fusion v7.0.0 (API 4).", NOKEYS, False),
    ("cssfinder", "CSS Finder", "TA6YCE", "0.1", "Détecte le sous-ton CTCSS ou le code DCS d'un signal FM (fiche 10), garde les derniers résultats et écrit le code choisi dans le VFO. Réception seule.", NOKEYS, False),
    ("fcscan", "FC Scan", "SP5WP", "1.0", "Copie de fréquence en continu : trouve la fréquence d'un émetteur proche et son CTCSS / DCS, seuil RSSI réglable, arrêt ou reprise automatique.", NOKEYS, False),
    ("aprslink", "APRS Link (émission)", "TA6YCE", "0.1", "Réception APRS (fiche 36) qui envoie aussi des balises de position quand le canal est libre, puis revient à l'écoute. S'installe avec APRS Link TX (l'émetteur) et APRS Link Ed (l'éditeur du profil : indicatif, SSID, position, chemin, symbole, commentaire).", NOKEYS, True),
    ("aprsmap", "APRS MAP", "zengdingguang", "2.6.1", "Carte des stations APRS entendues, sur une grille à l'échelle, avec indicatifs et symboles : convois, randonnées, équipes de recherche. Demande l'application APRS officielle ; version 2.6.1 pour la v8, 2.5.15 pour la v7.", NOKEYS, False),
    ("simpliham", "SimpliHam", "Darkbulb", "1.8", "Récepteur APRS facile à lire : les stations proches avec vitesse, cap, altitude et statut, au lieu des paquets bruts (fiche 36).", NOKEYS, False),
    ("simpliship", "SimpliShip", "Darkbulb", "0.4", "Récepteur AIS facile à lire : les navires proches avec nom, route, vitesse et pavillon (fiche 19).", NOKEYS, False),
    ("kchat", "KChat (émission)", "dobrishinov", "3.4", "Messagerie texte entre UV-K1 / UV-K5 V3 sur une fréquence simplex, à tous ou à une station, avec accusés de réception.", NOKEYS, True),
    ("klink", "KLink (émission)", "dobrishinov", "2.3", "Montre les stations alentour et la qualité de la liaison dans les deux sens, avec niveau de batterie et taux de réponse (PING / PONG sur une fréquence simplex).", NOKEYS, True),
    ("krelay", "KRelay (émission)", "dobrishinov", "1.4", "Fait d'une radio placée en hauteur un relais à un saut pour KChat et KLink : deux groupes qui ne s'entendent pas peuvent quand même échanger.", NOKEYS, True),
    ("satfm", "Sat FM", "Laurent F4ALT", "1.0", "Gère l'effet Doppler pendant le passage d'un satellite FM (fiche 42, encadré Doppler) : heures de lever et de coucher, fréquences de réception et d'émission corrigées, sous-ton. Émettre vers un satellite demande un indicatif.", NOKEYS, None),
    ("cwtx", "CW TX (émission)", "CD4OGN", "1.0", "Émission en Morse depuis la radio (fiche 51).", NOKEYS, True),
    ("spectrumlink", "SpectrumLink", "鸽子TechLife", "0.2", "Envoie par USB des balayages de 64 points de niveau reçu vers une page web de tableau de bord. Réception seule.", NOKEYS, False),
    ("thermo", "Thermo", "dobrishinov", "1.1", "Température de la pièce d'après le capteur de la radio, corrigée de son échauffement : tendance, minimum et maximum, courbe sur deux heures, étalonnage.", NOKEYS, False),
    ("cpr110", "CPR110", "Onyx93", "2.2", "Métronome de massage cardiaque à 110 compressions par minute, avec compteur et pauses (premiers secours : voir FirstAid, fiche K11). Écrite pour Falcon 4K.", NOKEYS, False),
    ("acarsxl", "ACARS XL", "ON7MHZ", "0.6", "Variante d'ACARS RX (fiche 16) avec un écran de message plus grand et 8 messages. Écrite pour la v8.", NOKEYS, False),
    ("aprssat", "APRS SAT", "zengdingguang", "4.7.1", "Suit le passage d'un satellite : réception et émission corrigées du Doppler, et décodage des balises APRS (fiche 42, encadré Doppler). Demande l'application APRS officielle ; version 4.7.1 pour la v8.", NOKEYS, None),
    ("callprefix", "Call.Prefix", "E25WOP", "1.1.4", "Donne le pays, le territoire ou l'organisation d'après le préfixe d'un indicatif.", NOKEYS, False),
    ("digistv", "DigiSTV (émission)", "zenithlab", "0.2", "Envoie et reçoit des images en numérique, dans l'esprit de la SSTV (fiche 38). Écrite pour la v6.3.0.", NOKEYS, True),
    ("dtracradio", "DTrac Radio", "BG6UD", "1.4", "Fréquence, mode et sous-ton commandés depuis les applications de suivi de satellites DTrac ou ARPT.", NOKEYS, None),
    ("fmradio", "FMRadio", "steranian", "1.2", "Radio FM qui affiche le nom des stations : jusqu'à 100 stations dans une liste de balayage.", "F puis 2, ou 2 long : liste suivante", False),
    ("fmstep", "FM Step", "skyview555", "1.4", "Radio FM au pas de 100 ou 200 kHz.", NOKEYS, False),
    ("griddistance", "GridDistance", "E25WOP", "1.0.0", "Distance et cap vrai entre deux locators Maidenhead (fiche 31), sur une carte hors ligne.", NOKEYS, False),
    ("idec", "IDE C", "CD4OGN", "1.0", "Éditeur et interpréteur d'une partie du langage C, directement sur la radio.", NOKEYS, None),
    ("kisstncble", "KISS TNC BLE", "BG7LNO", "1.0", "KISS TNC (fiche 37) par un adaptateur Bluetooth sur la prise K, pour les logiciels APRS en Bluetooth LE. Écrite pour la v8.", NOKEYS, None),
    ("kscopepc", "KScope-PC", "dobrishinov", "1.0.1", "Spectre, cascade et balayage pilotés depuis un ordinateur (page web dans Chrome ou Edge), les 1024 canaux et le son de la radio par USB.", NOKEYS, None),
    ("learncw", "Learn CW", "otaviozordan", "1.1", "Apprend le Morse (fiche 51) : tableau des signes, arbre des lettres qui s'allume quand on manipule au PTT, décodeur et questionnaire à 10 niveaux. N'émet jamais.", NOKEYS, False),
    ("learncwota", "Learn CW OTA (émission)", "otaviozordan", "1.0", "La même méthode, mais en émettant : l'arbre des lettres suit ta manipulation au PTT et écrit ce que tu envoies.", NOKEYS, True),
    ("morsequiz", "Morse Quiz", "E25WOP", "1.0.0", "Entraînement au Morse à l'oreille (fiche 51), avec quatre réponses au choix ; vitesse, tonalité et longueur des groupes réglables.", NOKEYS, False),
    ("on1mstnc", "ON1MS TNC", "ON1MS", "1.0", "Variante de KISS TNC (fiche 37) que l'ordinateur peut fermer par une commande.", NOKEYS, None),
    ("sondeims100", "Sonde IMS100, IMS100 TR", "aryawisnu", "0.1", "Deux applications pour la radiosonde Meisei IMS-100, surtout utilisée au Japon (fiche 22) : position, altitude, vitesses et cap pour la première ; température et humidité pour la seconde (TR).", NOKEYS, False),
    ("stopwatch", "STOPWATCH", "FR4NI0", "1.4", "Chronomètre. Écrite pour la v8.", "MENU : départ · LEFT / DOWN : remise à zéro", False),
]


def _chunks():
    k = len(CARDS_ORDER)
    size = -(-k // 4)
    return [CARDS_ORDER[i:i + size] for i in range(0, k, size)]


def _S(n, sz, lead, col=colors.black, f="DV"):
    return ParagraphStyle(n, fontName=f, fontSize=sz, leading=lead, textColor=col)


def _card(n, CW, com=None):
    tx = "(émission)" in n or n in TX_EXTRA
    if com:
        tx = com[6] is not False
    col = RED if tx else GREEN
    fn, tk = (com[4], com[5]) if com else _DETAIL[n]
    ic = None if com else _ICON_ID.get(n)
    icon = RLImage(IMG + f"app_{ic}.png", width=6.5 * mm, height=6.5 * mm) if ic else ""
    head_t = Table([[icon, Paragraph(fix(_title(n)), _S("ct", 9, 11, f="DV-B"))]], colWidths=[8 * mm, CW - 12 * mm])
    head_t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                                ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    w = CW - 4 * mm
    iw = (w - 1.2 * mm) * 0.86
    img = RLImage(IMG + (f"screens/community_{com[0]}.png" if com else f"screens/{_slug(n)}.png"), width=iw, height=iw * 448 / 768)
    frame = Table([[img]], colWidths=[iw + 1.2 * mm], hAlign="LEFT")
    frame.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 2.2, col), ("LEFTPADDING", (0, 0), (-1, -1), 0.6 * mm), ("RIGHTPADDING", (0, 0), (-1, -1), 0.6 * mm),
                               ("TOPPADDING", (0, 0), (-1, -1), 0.6 * mm), ("BOTTOMPADDING", (0, 0), (-1, -1), 0.6 * mm)]))
    mode = Paragraph(("<b>ÉMISSION POSSIBLE : non vérifié</b>" if (com and com[6] is None) else "<b>ÉMET : licence requise</b>") if tx else ("<b>Réception seule (selon l'auteur)</b>" if com else "<b>Réception seule</b>"), _S("cm", 6.2, 8, col))
    keys = [Paragraph(fix(k.strip()), _S("ck", 5.9, 7.1)) for k in tk.split(" · ")]
    desc = Paragraph(fix(fn) + (f" <b>{com[2]}</b>, version {com[3]}." if com else ""), _S("cd", 5.4, 6.6, colors.HexColor("#555555"), "DV-I"))
    c = Table([[head_t], [frame], [mode], [keys], [desc]], colWidths=[CW])
    c.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 2 * mm), ("RIGHTPADDING", (0, 0), (-1, -1), 2 * mm),
                           ("TOPPADDING", (0, 0), (-1, -1), 0.7 * mm), ("BOTTOMPADDING", (0, 0), (-1, -1), 0.7 * mm), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    return c


NEW_V8 = ("<b>Les applications de la v7 ne tournent pas en v8</b> (le lanceur affiche UPDATE APP) : réinstalle-les toutes avec UV Studio ; les réglages sont gardés quand le nom ne change pas. "
               "Elles se partagent une réserve de 768 Ko, jusqu'à 96 applications, sans emplacements fixes (fiche K10). <b>APRS</b> remplace APRS RX, APRS TX, APRS Edit et APRS DIGI, et ajoute les messages avec accusé de réception. "
               "<b>Sonde</b> réunit M10, M20, MRZ et RS41, avec recherche automatique du type. <b>Spectrum</b>, <b>RF Log</b> et <b>AirCopy</b> étaient des fonctions du firmware : ce sont maintenant des applications à installer. "
               "<b>PMR446</b> est nouvelle ; ATIS DSC RX devient <b>DSC RX</b> ; CW QSO Auto est retirée. <b>ACARS RX</b> et <b>POCSAG RX</b> gardent leurs messages à l'extinction (une mise à jour de l'application les efface). "
               "L'indicatif se règle une seule fois, dans le menu <b>MyCall</b> (fiche K09), pour APRS, Beacon, CW Mem et KISS TNC.")


def story():
    s = []
    chunks = _chunks()
    # K16 : liste alphabétique, sans les touches
    s += Fiche("k16", 9, "K16", "Overlay : toutes les applications", "Fusion (F + 7) et applications des utilisateurs : la liste, puis un pavé par application (écran, touches, rôle)", "guide")
    s += [Note("Lecture.", "Les applications sont dans <b>Fusion</b> : elles se lancent par <b>F + 7</b>, après avoir réglé le VFO de réception (fiche K10). Prends toujours celles qui sont publiées avec ta version du firmware. Cette fiche les donne toutes par ordre alphabétique, sans les jeux. "
               "Plus bas, chaque application radio ou outil a son pavé : écran, touches et rôle. Les applications « émission » exigent un indicatif radioamateur ou un usage autorisé.")]
    s += [Note("Nouveautés de la v8 (22 décembre 2026).", NEW_V8)]
    rows = [["", "Application", "Fonction"]] + [["", n, f] for n, f in LIST]
    t = Tab(rows, [0.7, 1.9, 5.9])
    for r, (n, _f) in enumerate(LIST, 1):
        ic = _ICON_ID.get(n)
        if ic:
            t._cellvalues[r][0] = RLImage(IMG + f"app_{ic}.png", width=6 * mm, height=6 * mm)
    t.setStyle(TableStyle([("VALIGN", (0, 1), (-1, -1), "MIDDLE")]))
    s += [Sp(2), t, Sp(2), P("Les applications officielles de la v8.0.0, sans les jeux ni le film Bad Apple. Les deux démonstrations graphiques n'ont pas de pavé. "
                             "Logos : catalogue d'applications d'UV Studio (F4HWN).", st_cap)]
    s += [PageBreak(), H("Applications des utilisateurs"),
          Note("À lire avant d'installer.", "Ces applications viennent du dépôt « fusion-community » (onglet Community de UV Studio). Elles sont proposées par leurs auteurs et <b>ne sont pas vérifiées par F4HWN</b> : une application overlay exécute du code natif avec un accès complet à la radio, émetteur compris. "
               "N'installe que celles d'un auteur de confiance et n'émets que là où ta licence le permet. La liste évolue vite (état au 25 décembre 2026) ; beaucoup ont été publiées pour la v6.3.0 ou la v7.0.0 : UV Studio 4.0.0 les adapte à la réserve de la v8 en les installant, sauf celles qui sont faites de plusieurs pages, à reprendre dans leur version v8 ; leurs pavés sont à la fin de cette fiche."),
          Sp(2), Tab([["Application", "Auteur", "Fonction"]] + [[c[1] + " " + c[3], c[2], c[4]] for c in COMMUNITY], [1.9, 1.3, 5.3])]
    # pavés, à la suite dans la même fiche (anciennes fiches K17 à K22 fusionnées dans K16 le 15/11/2026)
    CW = (FW - 2 * 3 * mm) / 3
    # tous les pavés à la suite, sans titre par groupe (demande de l'auteur, 19/11/2026) : une seule légende au début
    s += [CondPageBreak(70 * mm), H("Applications overlay")]
    s += [Paragraph(fix("Liseré <font color='#1B9E3E'><b>vert</b></font> : l'application ne fait que recevoir. Liseré <font color='#D32F2F'><b>rouge</b></font> : elle peut émettre (indicatif radioamateur ou usage autorisé requis). "
                        "NAV = UP / DOWN (UV-K5 V3) ou LEFT / RIGHT (UV-K1) ; F puis X = F puis la touche ; EXIT quitte l'application."), _S("lg", 7, 9.5)), Spacer(1, 2.5 * mm)]
    names = [n for ch in chunks for n in ch]
    rows = []
    for i in range(0, len(names), 3):
        row = [_card(n, CW) for n in names[i:i + 3]]
        row += [""] * (3 - len(row))
        rows.append(row)
    tb = Table(rows, colWidths=[CW] * 3, hAlign="LEFT")
    tb.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 3 * mm),
                            ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5 * mm)]))
    s += [tb]
    # applications des utilisateurs
    s += [CondPageBreak(70 * mm), H("Applications des utilisateurs (dépôt fusion-community)")]
    s += [Paragraph(fix("Applications <b>non vérifiées par F4HWN</b>, publiées par leurs auteurs pour Fusion v6.3.0, v7.0.0 ou v8.0.0 selon l'application. Liseré <font color='#1B9E3E'><b>vert</b></font> : l'application ne fait que recevoir, d'après sa description ; "
                        "liseré <font color='#D32F2F'><b>rouge</b></font> : elle peut émettre ou on ne le sait pas. Les touches non indiquées restent à compléter."), _S("lg2", 7, 9.5)), Spacer(1, 2.5 * mm)]
    rows = []
    for i in range(0, len(COMMUNITY), 3):
        row = [_card(c[1], CW, c) for c in COMMUNITY[i:i + 3]]
        row += [""] * (3 - len(row))
        rows.append(row)
    tb = Table(rows, colWidths=[CW] * 3, hAlign="LEFT")
    tb.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 3 * mm),
                            ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5 * mm)]))
    s += [tb, Sp(3), P("Sources : dépôt github.com/armel/fusion-community et sa liste apps.json ; les auteurs gardent les droits de leur application.", st_cap)]
    return s
