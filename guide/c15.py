# -*- coding: utf-8 -*-
"""Chapitre 9 : applications overlay Labs, 6 par fiche (39 à 43)."""
from lib import *
from reportlab.platypus import Image as RLImage
import c12

APPS = {}
for _g, _rows in c12.GROUPS:
    for r in _rows:
        APPS[r[0]] = r

SHEETS = [
    ("K17", "Chercher une source", ["Sig Finder", "FoxHunt", "Beacon (émission)", "Beam (émission)", "EPIRB 406", "QR Map"]),
    ("K18", "Avions, bateaux et sondes", ["ACARS RX", "AIS RX", "ATIS RX", "ATIS DSC RX", "Sonde M10, M20, RS41", "GeoNav"]),
    ("K19", "POCSAG, APRS et KISS", ["POCSAG RX", "APRS RX", "APRS TX (émission)", "APRS Edit", "APRS DIGI (émission)", "KISS TNC"]),
    ("K20", "Tons, Morse et SSTV", ["ToneCall (émission)", "CW Decode", "CW Keyer (émission)", "CW USB (émission)", "SSTV (émission)", "AF Scope"]),
    ("K21", "Mesure, utilitaires et démonstrations", ["AF Spectro", "Spectrum3D", "SystemInfo", "Flash Map", "Resistor", "Cube3D, Plasma"]),
]

# logos des applications, repris du catalogue UV Studio (icônes SVG d'app-catalog.js, F4HWN)
ICON = {
    "Sig Finder": ["sigfinder"], "FoxHunt": ["foxhunt"], "Beacon (émission)": ["beacon"], "Beam (émission)": ["beam"],
    "EPIRB 406": ["epirb406"], "QR Map": ["qrmap"], "ACARS RX": ["acarsrx"], "AIS RX": ["aisrx"], "ATIS RX": ["atisrx"],
    "ATIS DSC RX": ["atisdscrx"], "Sonde M10, M20, RS41": ["sonders41"], "GeoNav": ["geonav"], "POCSAG RX": ["pocsagrx"],
    "APRS RX": ["aprsrx"], "APRS TX (émission)": ["aprstx"], "APRS Edit": ["aprsedit"], "APRS DIGI (émission)": ["aprsdigi"],
    "KISS TNC": ["kisstnc"], "ToneCall (émission)": ["tonecall"], "CW Decode": ["cwdecode"], "CW Keyer (émission)": ["cwkeyer"],
    "CW USB (émission)": ["cwusb"], "SSTV (émission)": ["sstv"], "AF Scope": ["afscope"], "AF Spectro": ["afspectro"],
    "Spectrum3D": ["spectrum3d"], "SystemInfo": ["systeminfo"], "Flash Map": ["flashmap"], "Resistor": ["resistor"],
    "Cube3D, Plasma": ["cube3d", "plasma"],
}
# applications du catalogue v6.3.0 non détaillées dans les fiches K17 à K21
EXTRA = [
    ("broadcastfm", "Broadcast FM", "Écoute les stations de radio FM"),
    ("cwmem", "CW Mem (émission)", "Envoie des messages Morse enregistrés, depuis CW Keyer ou CW USB (paddle : fiche DIY18)"),
    ("cwmemedit", "CW Mem Edit", "Modifie l'indicatif et les messages utilisés par CW Mem"),
    ("cwqsoauto", "CW QSO Auto (émission)", "Envoie et répète automatiquement 16 messages Morse personnalisables pour les contacts CW"),
    ("cwtrainer", "CW Trainer", "Apprend et fait pratiquer le Morse : manipulation libre avec décodage en direct, exercices de copie et d'écoute-répétition"),
    ("scan406", "Scan 406", "Balaie les onze canaux Cospas-Sarsat 406 MHz et passe les salves de balises de première génération à EPIRB 406 (fiche 29). Version 1.9 (branche v7) : seuil qui suit le bruit de plus près, plus de blocage sur le bruit ; une balise proche, qui déborde sur tous les canaux, est rattachée à son vrai canal ; une porteuse continue est traitée comme un brouillage ; la touche 1 ajoute la veille de la sirène des balises ELT ou PLB sur 121,500 et 121,375 MHz (exercices), avec passage à Sig Finder. Un filtre coupe-bande FM (88-108 MHz) entre l'antenne et la radio aide beaucoup sur 121 MHz"),
    ("sondemrz", "Sonde MRZ", "Décode les radiosondes MRZ-N1 / MP3-H1 : identifiant, position, altitude, température, humidité, vitesse et cap (fiche 22)"),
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
_DETAIL["CW Mem Edit"] = ("Modifie l'indicatif et les messages utilisés par CW Mem", "UP / DN : choisir un message · MENU : modifier · EXIT : enregistrer et quitter")
_DETAIL["CW Trainer"] = ("Apprend et fait pratiquer le Morse : manipulation libre avec décodage en direct, exercices de copie et d'écoute-répétition",
                         "0 : mode · 1 : manipulateur (KEY) · 2 : vitesse (WPM) · 3 : tonalité (HZ) · 5 : inverser les contacts (SWAP) · 6 : effacer")
_DETAIL["ChannelBook"] = ("Parcourt les canaux mémoire par liste de scan, par lettre ou par numéro, puis règle le VFO sur le canal choisi. Demande la V7 (API 4)",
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
SCREEN = {}
import re as _re
def _slug(n):
    return _re.sub(r"[^a-z0-9]+", "_", n.replace(" (émission)", "").lower()).strip("_")
def _title(n):
    return n.replace(" (émission)", "")
SHEET_KEYS = ["K18", "K19", "K20", "K21"]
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
    ("temp433", "Temp 433", "Maciekbac", "0.4", "Lit les capteurs sans fil de température et d'humidité sur 433 MHz (Nexus, inFactory, Rubicson, Bresser, Auriol et autres).", NOKEYS, False),
    ("wrcx212cb40", "WRCX212 CB-40", "WRCX212", "0.3", "Récepteur CB expérimental de 40 canaux en AM, FM et BLU, avec balayage et squelch ; émission bloquée.", "M : mode · 5 : scan · * : écoute (MON)", False),
    ("cwpractice", "CW PRACTICE", "Claudiu Panga", "1.2", "Entraînement simple au Morse : la lettre et son code s'affichent en grand. Annoncée pour « ReFleX v6.3.0 ».", "MENU : mode · EXIT : quitter", False),
    ("doppler", "Doppler", "MBHG", "0.3", "Suit le décalage Doppler d'un satellite (ISS…) ou d'un avion et recentre l'accord tout seul pendant le passage, à partir de l'heure de lever, de la durée, de l'élévation maximale et de l'altitude (fiche 38). Réception seule ; accord à ±2 MHz du VFO. Source et licence : github.com/MarcBoettinger/uv-k1-k5v3_Doppler.",
     "4 : préparer un passage · NAV : accord (correction gardée) · 1 / 3 : RIT · 0 : remise à zéro · 8 : « c'est le point le plus proche » · 9 : battement nul auto · * : pas · F : approche / éloignement · MENU : saisir F0 et la vitesse", False),
    ("selcall", "SelCall", "Nosen92", "1.0", "Décode les appels sélectifs CCIR à 5 tons (3 à 10 chiffres, ton de répétition E) et garde un petit historique ; l'audio reçu passe en FM étroite. Testée sur UV-K1 avec Labs 6.0.0. Apache 2.0.", "3 : moniteur on/off · MENU : efface l'historique · EXIT : quitter", False),
    ("tpmseu", "TPMS EU", "M3COL", "0.3", "Liste en direct les capteurs de pression des pneus (Ford, Toyota, Schrader MRXGG4) sur 433,92 MHz (ou 315 MHz) : modèle, identifiant, pression, température, signal. Réception seule. Source : github.com/swooningfish/uv-k1-k5v3_tpmsrx.", "1 : haut-parleur · 2 : bande 315 / 433,92 MHz · * : FSK / OOK / AUTO · 0 : rétroéclairage", False),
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


def story():
    s = []
    chunks = _chunks()
    # K17 : liste alphabétique, sans les touches
    s += Fiche("k17", 9, "K17", "Applications overlay : liste alphabétique", "Labs, F + 7 : toutes les applications et leur fonction", "guide")
    s += [Note("Lecture.", "Les applications Labs sont lancées par <b>F + 7</b>, après avoir réglé le VFO de réception. Cette fiche les donne toutes, par ordre alphabétique. "
               "Les fiches K18 à K22 présentent ensuite chacune par un pavé : écran, touches et rôle. Les applications « émission » exigent un indicatif radioamateur ou un usage autorisé.")]
    rows = [["", "Application", "Fonction"]] + [["", n, _DETAIL[n][0]] for n in ALL]
    t = Tab(rows, [0.7, 1.9, 5.9])
    for r, n in enumerate(ALL, 1):
        ic = _ICON_ID.get(n)
        if ic:
            t._cellvalues[r][0] = RLImage(IMG + f"app_{ic}.png", width=6 * mm, height=6 * mm)
    t.setStyle(TableStyle([("VALIGN", (0, 1), (-1, -1), "MIDDLE")]))
    s += [Sp(2), t, Sp(2), P("Le catalogue compte aussi des jeux (Breakout, Hell Maze, Minesweeper, Rapid Roll, Snake, Sokoban, Space Impact, Tetris) et des démonstrations graphiques (Cube3D, Plasma), non décrits ici. "
                             "Logos : catalogue d'applications d'UV Studio (F4HWN).", st_cap)]
    s += [Note("Déjà dans la branche v7 (pas encore publiée).",
               "Relevé du 12 novembre 2026 : <b>Beacon 1.5</b> et <b>FoxHunt 1.3</b> émettent au choix en F2A (porteuse modulée par une tonalité) ou en A1A (porteuse manipulée, Morse pur), avec une correction du quartz (XTAL, en ppm) ; "
               "<b>Sig Finder 2.1</b> : touche 7, sortie série sur l'USB-C des mesures (une ligne SF,… par tour de boucle) pour un ordinateur ; un câble USB branché peut monter le bruit jusqu'à 15 dB ; "
               "<b>EPIRB 406 3.6</b> : la lampe clignote après un décodage jusqu'à l'appui sur une touche ; <b>Scan 406 1.9</b> : seuil plus près du bruit ; <b>Spectrum3D</b> : son, visualisation et réglage du haut-parleur corrigés. "
               "Ces versions arriveront avec Fusion v7 ; les pavés décrivent celles du catalogue v6.3.0.")]
    s += [H("Applications des utilisateurs"),
          Note("À lire avant d'installer.", "Ces applications viennent du dépôt « fusion-community » (onglet Community de UV Studio). Elles sont proposées par leurs auteurs et <b>ne sont pas vérifiées par F4HWN</b> : une application overlay exécute du code natif avec un accès complet à la radio, émetteur compris. "
               "N'installe que celles d'un auteur de confiance et n'émets que là où ta licence le permet. La liste évolue vite (état au 12 novembre 2026), les pavés sont à la fiche K22."),
          Sp(2), Tab([["Application", "Auteur", "Fonction"]] + [[c[1] + " " + c[3], c[2], c[4]] for c in COMMUNITY], [1.9, 1.3, 5.3])]
    # K18 à K21 : pavés
    CW = (FW - 2 * 3 * mm) / 3
    for key, names in zip(SHEET_KEYS, chunks):
        s += Fiche(key.lower(), 9, key, "Overlay, pavés : " + _title(names[0]) + " à " + _title(names[-1]),
                   "Écran, touches et rôle de chaque application", "guide")
        s += [Paragraph(fix("Liseré <font color='#1B9E3E'><b>vert</b></font> : l'application ne fait que recevoir. Liseré <font color='#D32F2F'><b>rouge</b></font> : elle peut émettre (indicatif radioamateur ou usage autorisé requis). "
                            "NAV = UP / DOWN (UV-K5 V3) ou LEFT / RIGHT (UV-K1) ; F puis X = F puis la touche ; EXIT quitte l'application."), _S("lg", 7, 9.5)), Spacer(1, 2.5 * mm)]
        rows = []
        for i in range(0, len(names), 3):
            row = [_card(n, CW) for n in names[i:i + 3]]
            row += [""] * (3 - len(row))
            rows.append(row)
        tb = Table(rows, colWidths=[CW] * 3, hAlign="LEFT")
        tb.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 3 * mm),
                                ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5 * mm)]))
        s += [tb]
    # K22 : applications des utilisateurs
    s += Fiche("k22", 9, "K22", "Overlay, pavés : applications des utilisateurs", "Écran, touches et rôle des applications proposées par la communauté (dépôt fusion-community)", "guide")
    s += [Paragraph(fix("Applications <b>non vérifiées par F4HWN</b>, publiées par leurs auteurs pour Fusion v6.3.0. Liseré <font color='#1B9E3E'><b>vert</b></font> : l'application ne fait que recevoir, d'après sa description ; "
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
