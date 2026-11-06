# -*- coding: utf-8 -*-
from lib import *


def story():
    s = []
    # ---------------------------------------------------------------- FICHE 24
    s += Fiche("24", 5, "24", "Fréquences d'urgence", "Écoutables de 1 kHz à 20 GHz : fréquence, modulation, codage, écoute avec l'UV-K1 ou l'UV-K5 V3", "de mémoire, à vérifier")
    s += [Note("Lecture du tableau.",
               "<b>Direct</b> : la phonie s'écoute telle quelle (AM, FM, BLU). <b>Décodage externe</b> : on entend des sons de données à passer à un décodeur (PC, smartphone, SDR). "
               "<b>Détection seule</b> : une salve ou une impulsion, sans contenu lisible. <b>Non écoutable</b> : chiffré ou hors de portée d'un récepteur courant."),
          Sp(3)]
    hdr = ["Fréquence", "Modulation", "Codage / format", "Usage", "Écoute"]
    W5 = [1.7, 1.2, 2, 2.2, 0.9]
    s += [Tab([hdr,
        ["LF, MF ET HF (30 kHz à 30 MHz) : rien d'écoutable sous 457 kHz", "", "", "", ""],
        ["457 kHz", "OOK", "Impulsion brève environ chaque seconde", "ARVA : détecteurs de victimes d'avalanche", "Détection seule"],
        ["500 kHz", "A1A (CW)", "Morse", "Ancienne détresse, abandonnée en 1999", "Historique"],
        ["518 · 490 · 4209,5 kHz", "FSK 100 bd, 170 Hz", "SITOR-B, 7 éléments", "NAVTEX : avis, détresse et SAR relayés (fiche 17)", "Décodage externe"],
        ["2174,5 kHz", "FSK 100 bd", "NBDP (télex radio)", "Détresse imprimante MF", "Décodage externe"],
        ["2182 kHz", "BLU, USB", "Phonie", "Détresse et appel MF", "Direct"],
        ["2187,5 kHz", "FSK 100 bd", "DSC (UIT-R M.493)", "Alerte numérique MF (fiche 17)", "Décodage externe"],
        ["3023 · 5680 kHz", "BLU, USB", "Phonie", "SAR sur zone, avions et navires", "Direct"],
        ["4125 · 6215 · 8291 · 12290 · 16420 kHz", "BLU, USB", "Phonie", "Détresse voix HF maritime (4125 aussi SAR)", "Direct"],
        ["4177,5 · 6268 · 8376,5 · 12520 · 16695 kHz", "FSK 100 bd", "NBDP", "Détresse imprimante HF", "Décodage externe"],
        ["4207,5 · 6312 · 8414,5 · 12577 · 16804,5 kHz", "FSK 100 bd", "DSC", "Alertes DSC HF, portée mondiale (fiche 17)", "Décodage externe"],
        ["8364 kHz", "BLU, USB", "Phonie", "Canots et radeaux de survie", "Direct"],
        ["3760 · 7110 (LSB) · 14 300 kHz (USB)", "BLU", "Phonie", "Réseaux de secours radioamateurs IARU région 1 ; 18 160 et 21 360 kHz en USB", "Direct"],
        ["27,065 MHz (CB 9)", "AM ou FM", "Phonie", "Urgence par convention en CB, veille non garantie", "Direct"],
        ["VHF (30 - 300 MHz)", "", "", "", ""],
        ["121,500 MHz", "AM", "Phonie ; balises ELT : sirène 1600 → 300 Hz", "Détresse aviation, guidage final des balises", "Direct"],
        ["123,100 MHz", "AM", "Phonie", "SAR sur zone, aviation", "Direct"],
        ["156,800 MHz (canal 16)", "FM", "Phonie", "Détresse, urgence, sécurité maritimes ; CROSS en veille", "Direct"],
        ["156,525 MHz (canal 70)", "FM, AFSK 1200 bd", "DSC", "Alerte numérique maritime (fiche 17)", "Décodage externe"],
        ["156,300 MHz (canal 6)", "FM", "Phonie", "Entre bateaux ; coordination SAR", "Direct"],
        ["161,975 · 162,025 MHz", "GMSK 9600 bd", "AIS (fiche 16)", "AIS-SART, MOB AIS, EPIRB AIS en détresse", "Décodage externe"],
        ["144,800 MHz", "AFSK 1200 bd", "AX.25 (APRS)", "Positions et messages utilisés en secours", "Décodage externe"],
        ["145,500 MHz", "FM", "Phonie", "Appel radioamateur VHF, réseaux de secours", "Direct"],
        ["162,400 - 162,550 MHz", "FM", "SAME : AFSK 520,83 bd", "NOAA Weather Radio, alertes (États-Unis, pas en France)", "Décodage externe"],
        ["UHF (300 MHz - 3 GHz)", "", "", "", ""],
        ["243,000 MHz", "AM", "Phonie", "Détresse militaire", "Direct"],
        ["225 - 400 MHz", "AM ; HAVE QUICK", "Phonie, parfois chiffrée", "Aviation et urgences militaires", "Direct (partiel)"],
        ["380 - 400 MHz", "TETRAPOL / TETRA", "Numérique chiffré", "Secours français (ANTARES, INPT, puis RRF) : SDIS, SAMU, police", "Non écoutable"],
        ["406,0 - 406,1 MHz", "BPSK ±1,1 rad, 400 bit/s", "Manchester, 112 ou 144 bits, BCH", "EPIRB, PLB, ELT : Cospas-Sarsat (fiche 25)", "Détection seule"],
        ["433,500 MHz", "FM", "Phonie", "Appel radioamateur UHF, réseaux de secours", "Direct"],
        ["1090 MHz", "PPM, 1 Mbit/s", "Mode S, 112 bits, CRC-24", "ADS-B : urgence (squawk 7700, fiche 13)", "Décodage externe"],
        ["1537 - 1545 MHz", "BPSK 1200 symboles/s (600 bit/s)", "Inmarsat-C, SafetyNET", "Alertes maritimes par satellite", "Antenne dédiée"],
        ["1544,1 · 1544,5 MHz", "Liaison satellite", "Transposition du 406 MHz", "Descente Cospas-Sarsat", "Non écoutable"],
        ["SHF (3 - 30 GHz) : rien d'écoutable avec un récepteur courant", "", "", "", ""],
        ["9,2 - 9,5 GHz", "Radar bande X", "Réponse : 12 points sur l'écran radar", "SART radar", "Non écoutable"],
    ], W5, spans=[1, 14, 25, 34]), Sp(3)]
    s += [Note("Les secours français : d'ANTARES au RRF.", "Les sapeurs-pompiers, le SAMU et les forces de l'ordre utilisent aujourd'hui des réseaux numériques chiffrés (ANTARES, INPT) : inaudibles avec une radio du commerce. Le <b>Réseau radio du futur (RRF)</b>, un réseau mobile 4G/5G réservé et prioritaire pour la sécurité et le secours, les remplace par étapes ; son calendrier varie selon les services. Il n'y a donc rien à écouter de ce côté : la radio civile reste la VHF marine, l'aviation et les balises."), Sp(2)]
    s += [H("Avec l'UV-K1 / UV-K5 V3"),
          P("VHF et UHF en AM et FM selon la plage du firmware ; HF avec le Si4732 (UV-K1 modifié) en AM et BLU. La FM ne s'écoute que sur la partie VHF/UHF. Les sons de données passent par câble audio ou micro vers un décodeur (fiche 3).")]
    s += [H("Les trois niveaux d'appel vocal (dits trois fois)"), Tab([
        ["Mot", "Sens"],
        ["MAYDAY", "Détresse : vie ou navire en danger grave et immédiat"],
        ["PAN-PAN", "Urgence : situation grave sans danger immédiat"],
        ["SÉCURITÉ", "Avis important de sécurité (météo, obstacle)"],
    ], [1.6, 6.4])]
    s += [H("Si tu entends une vraie détresse")]
    s += Bul([
        "Note l'heure, la position, le nom du bateau ou le MMSI et la nature du problème.",
        "Écoute si un CROSS ou un navire accuse réception.",
        "Sans accusé de réception : appelle le CROSS au 196 (en mer) ou le 112, par téléphone.",
        "Respecte la confidentialité des autres échanges : n'en divulgue pas le contenu.",
    ])
    s += [Note("Rappel.", "N'émets jamais sur une fréquence de détresse sans nécessité réelle : les fausses alertes sont sanctionnées et mobilisent les secours.")]

    # ---------------------------------------------------------------- FICHE 25
    s += Fiche("25", 5, "25", "Balises de détresse", "EPIRB, PLB, ELT, AIS-SART, SART radar : signaux, alerte et écoute", "de mémoire, à vérifier")
    s += [H("Les familles de balises"), Tab([
        ["Type", "Pour qui", "Activation", "Signal", "Fréquence"],
        ["EPIRB", "Navires, bateaux", "Automatique (hydrostatique) ou manuelle", "Salve numérique + guidage", "406 MHz ; guidage 121,5 MHz"],
        ["PLB", "Personnes (montagne, randonnée, bateau)", "Manuelle", "Salve numérique + guidage", "406 MHz ; 121,5 MHz"],
        ["ELT", "Aéronefs", "Automatique à l'impact ou manuelle", "Salve numérique + guidage", "406 MHz ; 121,5 MHz (anciennes : 243 MHz)"],
        ["AIS-SART", "Radeaux et embarcations de survie", "Manuelle", "Message AIS « SART ACTIVE » (MMSI 970xxxxxx)", "161,975 et 162,025 MHz"],
        ["MOB AIS / EPIRB-AIS", "Homme à la mer, balise de bateau", "Manuelle ou automatique", "Message AIS (MMSI 972 / 974xxxxxx)", "161,975 et 162,025 MHz"],
        ["SART radar", "Radeaux, canots", "Manuelle", "Répond à un radar : 12 points alignés", "9,2 - 9,5 GHz (bande X)"],
    ], [1.1, 1.8, 1.6, 2, 1.5])]
    s += [H("Le signal 406 MHz"), Tab([
        ["Paramètre", "Valeur"],
        ["Bande", "406,0 - 406,1 MHz (canaux de balises vers 406,025 - 406,076 MHz)"],
        ["Modulation", "BPSK, phase ±1,1 rad, 400 bit/s ; Manchester ; pas de FM exploitable"],
        ["Salve", "Environ 0,5 s, répétée toutes les ~50 s (intervalle un peu aléatoire)"],
        ["Trame", "112 ou 144 bits, correction BCH : identifiant unique, pays (MID), type de balise, position si GPS"],
        ["Position", "Avec GPS : quelques dizaines de mètres. Sans GPS : effet Doppler, quelques km"],
        ["Guidage final", "121,5 MHz en AM : tonalité balayée descendante, en continu, pour les sauveteurs avec goniomètre"],
    ], [1.6, 6.4])]
    s += [H("Balises de deuxième génération (SGB)"), Tab([
        ["", "Balise classique", "Balise SGB (deuxième génération)"],
        ["Modulation", "BPSK, 400 bit/s", "Spectre étalé (DSSS, O-QPSK), environ 300 bit/s"],
        ["Message", "112 ou 144 bits", "Environ 250 bits, avec plus d'informations (identifiant, position GNSS)"],
        ["Ce que ça change", "Doppler (quelques km) ou GPS ; plusieurs minutes", "Position plus précise et détection plus rapide (satellites en orbite moyenne) ; retour d'information possible (Galileo)"],
        ["Écoute", "Détection seule, décodage possible avec dec406", "Détection seule ; les décodeurs de balises classiques ne la décodent pas"],
    ], [1.2, 2.8, 4.0]), Sp(2),
        P("Les deux types coexistent, les balises classiques restent en service. Les deux sont sur 406 MHz ; vérifie le calendrier Cospas-Sarsat avant d'acheter une balise neuve.", st_cap)]
    s += [H("Le chemin de l'alerte"), Tab([
        ["Étape", "Rôle"],
        ["1. Balise", "Émet la salve sur 406 MHz"],
        ["2. Satellites Cospas-Sarsat", "Orbite basse (Doppler), géostationnaire (alerte immédiate), orbite moyenne (position précise)"],
        ["3. Station sol et centre de contrôle", "Calculent la position, identifient le propriétaire dans la base d'enregistrement"],
        ["4. CROSS en mer, ARCC à terre et en vol (en France)", "Contacte le propriétaire pour écarter une fausse alerte, puis engage les secours"],
    ], [2.4, 5.6])]
    s += [H("Écoute avec l'UV-K1 / UV-K5 V3 et la clé SDR")]
    s += Bul([
        "<b>406 MHz</b> : détection seule. En FM sur 406,025 - 406,076 MHz, tu entends au mieux un bref crachement et le S-mètre saute. Le BPSK ne se décode qu'avec un SDR et un décodeur type dec406. Un détecteur de salve (squelch + chrono de 50 s) tient dans une petite application (fiche 35).",
        "<b>121,5 MHz</b> : mode AM (AIR) ; tonalité balayée descendante en continu.",
        "<b>AIS-SART</b> (161,975 / 162,025 MHz) : pas décodable à l'UV-K1 ; SDR + décodeur AIS (fiche 16).",
        "Enregistrement obligatoire (en France : balise de navire avec MMSI via l'ANFR ; balise personnelle PLB au registre 406 du FMCC, au CNES) ; pile d'environ 5 ans ; test uniquement avec la fonction « self-test », jamais en déclenchant la balise.",
        "N'émets jamais sur 406 MHz. Si tu captes une vraie alerte, ce n'est pas un test : préviens le CROSS (196) ou le 112.",
    ])
    return s
