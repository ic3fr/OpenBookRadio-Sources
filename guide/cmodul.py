# -*- coding: utf-8 -*-
"""Fiche 5 bis « Visualiser un signal » : la méthode, puis 39 modulations et signaux en courbes et en waterfall (signaux simulés, gen/gen_modulations.py)."""
from lib import *
from reportlab.platypus import CondPageBreak, KeepTogether

MODES = [
    ("Voix analogique", None, None, None),
    ("AM : modulation d'amplitude", "mod_am.jpg",
     "La force de la porteuse suit le son : la courbe « gonfle » et « dégonfle ».",
     "Un trait fixe au centre (la porteuse), avec deux bandes latérales identiques de chaque côté. Environ 6 à 9 kHz de large. Radio en ondes courtes et petites ondes, aviation (fiches 10 et 12)."),
    ("BLU / SSB : bande latérale unique", "mod_ssb.jpg",
     "Il ne reste qu'une bande latérale, sans porteuse : rien quand on se tait.",
     "Pas de trait central, une seule bande d'environ 2,7 kHz qui ne vit que quand on parle. USB au-dessus de 10 MHz, LSB en dessous (radioamateurs). Mal calée, la voix devient « canard » (fiches 9 et 26)."),
    ("FM : modulation de fréquence", "mod_fm.jpg",
     "L'amplitude reste fixe ; ce sont les oscillations qui se serrent ou s'écartent avec le son.",
     "Le signal danse autour de sa fréquence, plus large quand le son est fort : 12,5 kHz par canal en FM étroite (talkies, relais), 200 kHz en radio FM (fiches 2 et 11)."),
    ("Télégraphie", None, None, None),
    ("CW : Morse", "mod_cw.jpg",
     "La porteuse est allumée et éteinte : des traits et des points.",
     "Un trait très fin qui s'interrompt au rythme du Morse ; un bip à l'oreille. Ici « CQ » (fiche 39)."),
    ("Données", None, None, None),
    ("FSK / RTTY : deux fréquences", "mod_rtty.jpg",
     "La fréquence saute entre deux valeurs, une pour 0, une pour 1.",
     "Deux traits parallèles : 170 Hz d'écart chez les radioamateurs (45,45 bauds), 450 ou 850 Hz pour les bulletins météo. Un « tidilidi » régulier (fiche 27)."),
    ("AFSK 1200 bauds : APRS et packet", "mod_afsk.jpg",
     "Deux tonalités audio, 1200 et 2200 Hz, envoyées dans un émetteur FM.",
     "Vu après le récepteur FM (son du haut-parleur) : une bande de 1200 à 2200 Hz, en salves courtes. À l'oreille, un « grrrt » d'une seconde (fiches 29 et 30)."),
    ("PSK31 : modulation de phase", "mod_psk31.jpg",
     "La fréquence ne bouge pas, c'est la phase qui s'inverse ; l'amplitude se creuse à chaque inversion.",
     "Un trait très fin d'environ 60 Hz, un peu « tressé ». Des dizaines de stations tiennent dans 3 kHz (fiche 26)."),
    ("MFSK / FT8 : huit tonalités", "mod_ft8.jpg",
     "La fréquence monte et descend par marches de 6,25 Hz, 0,16 s par marche.",
     "Des bandes d'environ 50 Hz qui durent 12,6 s et reviennent toutes les 15 s, calées sur l'heure : plusieurs stations à la fois dans 3 kHz, par exemple sur 7,074 MHz (fiche 26)."),
    ("4FSK : DMR, C4FM (Fusion), NXDN, dPMR", "mod_4fsk.jpg",
     "Quatre niveaux de fréquence : chaque symbole porte deux bits.",
     "Un bloc rectangulaire de 6 à 12,5 kHz, plein comme du bruit, souvent en salves (le DMR partage le canal en deux créneaux). Un « frrr » rauque à l'oreille (fiche 38)."),
    ("MT63 : messages d'urgence (NBEMS)", "mod_mt63.jpg",
     "64 tonalités à la fois, chacune modulée lentement, avec beaucoup de redondance.",
     "Un bloc plat de 1 ou 2 kHz centré sur 1500 Hz, avec des bords nets ; un souffle régulier. Passe même par un micro collé à un haut-parleur (fiche 26 ter)."),
    ("LoRa : rampes de fréquence (chirps)", "mod_lora.jpg",
     "La fréquence balaie toute la largeur, puis repart du bas : la position du saut porte les données.",
     "Des diagonales parallèles, faciles à reconnaître : Meshtastic et MeshCore sur 869,525 MHz ou 433 MHz, capteurs LoRaWAN (fiches 11, 20 et 21)."),
    ("Images", None, None, None),
    ("SSTV : images en audio", "mod_sstv.jpg",
     "Un top de synchro à 1200 Hz, puis la fréquence suit la luminosité de la ligne, de 1500 (noir) à 2300 Hz (blanc).",
     "Des traits de synchro réguliers et un nuage qui varie avec l'image ; un son qui « gazouille » pendant une à deux minutes. 14,230 MHz, ISS sur 145,800 MHz (fiche 31)."),
    ("Fax météo : 1500 Hz noir, 2300 Hz blanc", "mod_fax.jpg",
     "La fréquence passe du noir au blanc en continu, 120 lignes par minute.",
     "Deux bandes fixes à 1500 et 2300 Hz (800 Hz d'écart), un « tic-tac » régulier. Les fréquences publiées sont celles de la porteuse : écoute en USB 1,9 kHz plus bas (fiche 32)."),
    ("Aviation, marine et secours", None, None, None),
    ("Sirène ELT / PLB sur 121,5 MHz", "mod_elt.jpg",
     "Une AM dont la tonalité descend de 1600 à 300 Hz, deux à quatre fois par seconde.",
     "Une porteuse fixe et des bandes latérales qui glissent en éventail : le « wou-wou » des balises de détresse, aussi sur 121,375 MHz pour les exercices (fiches 24 et 25)."),
    ("Balise 406 MHz : salve BPSK", "mod_406.jpg",
     "Une demi-seconde d'émission : 160 ms de porteuse pure, puis la phase bascule de ±1,1 radian à 400 bit/s.",
     "Un petit trait court qui revient toutes les 50 s, entre 406,0 et 406,1 MHz ; rien à entendre d'utile, il faut un décodeur (EPIRB 406, fiche 25)."),
    ("ADS-B / mode S (1090 MHz) : impulsions", "mod_adsb.jpg",
     "Des impulsions de 0,5 µs dont la position porte les bits (PPM) ; ici l'échelle de temps est très ralentie.",
     "Des traits horizontaux très courts sur toute la largeur, des centaines par seconde près d'un aéroport ; il faut une clé SDR (fiche 13)."),
    ("ACARS : AM et données MSK", "mod_acars.jpg",
     "Une AM qui transporte deux tonalités, 1200 et 2400 Hz, à 2400 bit/s.",
     "Des salves d'une demi-seconde avec porteuse et bandes latérales, sur 131,525, 131,725 ou 131,825 MHz en Europe : un « brrrt » à l'oreille (fiche 14)."),
    ("AIS : GMSK 9600 bauds sur deux canaux", "mod_ais.jpg",
     "Une FSK adoucie (GMSK) en salves de 26 ms, une fois sur 161,975 MHz, une fois sur 162,025 MHz (échelle réduite).",
     "Deux colonnes de petits traits brefs, 50 kHz d'écart, un claquement régulier ; plus il y a de navires, plus c'est serré (fiche 16)."),
    ("NAVTEX et ASN en ondes moyennes et courtes : FSK 170 Hz", "mod_navtex.jpg",
     "Comme le RTTY : deux fréquences à 170 Hz d'écart, mais à 100 bauds.",
     "Deux traits parallèles en continu pendant le bulletin, sur 518 et 490 kHz (NAVTEX) ou 2187,5 kHz (appel sélectif numérique) (fiche 17)."),
    ("HFDL : les avions en ondes courtes", "mod_hfdl.jpg",
     "Une PSK à 1800 bauds sur une sous-porteuse de 1440 Hz.",
     "Des salves d'environ 2,4 kHz entre 2,9 et 22 MHz ; un chuintement de modem qui part et revient (fiche 14 bis)."),
    ("Appel, sous-tons et messagerie", None, None, None),
    ("CTCSS : sous-ton sous la voix", "mod_ctcss.jpg",
     "Une tonalité grave et continue (67 à 254 Hz, ici 88,5 Hz) ajoutée à la voix.",
     "Vu dans le son du récepteur FM : un trait fixe tout en bas, sous la voix ; il ouvre le squelch des relais et des talkies (fiche 8)."),
    ("DTMF : deux tonalités par touche", "mod_dtmf.jpg",
     "Chaque touche du clavier envoie une tonalité grave (697 à 941 Hz) et une aiguë (1209 à 1633 Hz) en même temps.",
     "Des paires de points alignés sur huit colonnes fixes ; le « bip-bip » des numéros de téléphone et des commandes de relais (fiche 8)."),
    ("Selcall CCIR : tonalités en séquence", "mod_selcall.jpg",
     "Cinq tonalités de 100 ms l'une après l'autre, une par chiffre.",
     "Un petit escalier de points, répété ; un « tululululu » rapide pour appeler une radio précise (fiche 28)."),
    ("POCSAG et FLEX : bipeurs", "mod_pocsag.jpg",
     "Une FSK à ±4,5 kHz ; un préambule 1010… puis les données (échelle réduite).",
     "Deux traits nets pendant le préambule, puis une bande pleine ; un « brrrrt » strident. 466,075 MHz, DAPNET 439,9875 MHz (fiche 37)."),
    ("ALE : l'appel automatique en ondes courtes", "mod_ale.jpg",
     "Huit tonalités de 750 à 2500 Hz, 125 bauds, en rafales.",
     "Un bloc d'environ 2 kHz fait de petits points, une à deux secondes, parfois sur plusieurs fréquences voisines ; un gazouillis aigu (fiche 28 bis)."),
    ("Radiosondes, capteurs et objets connectés", None, None, None),
    ("Radiosonde RS41 : GFSK en continu", "mod_rs41.jpg",
     "Une FSK adoucie à 4800 bauds, sans arrêt ; la fréquence dérive lentement quand la sonde monte et se refroidit.",
     "Une bande d'environ 10 kHz qui glisse en biais pendant tout le vol, entre 400 et 406 MHz (fiche 18)."),
    ("Capteurs 433 MHz : OOK", "mod_ook.jpg",
     "La porteuse s'allume et s'éteint en impulsions courtes ou longues (tout ou rien) ; le message est répété trois fois.",
     "Des rafales de petits points, souvent en triple, sur 433,92 MHz : stations météo, sondes de température, télécommandes (fiche 19)."),
    ("Bluetooth : sauts de fréquence (FHSS)", "mod_fhss.jpg",
     "La fréquence change 1600 fois par seconde parmi 79 canaux (échelle réduite).",
     "De petits traits éparpillés partout sur 80 MHz de large, jamais au même endroit, vers 2,4 GHz (fiche 22)."),
    ("Modes HF et curiosités", None, None, None),
    ("WSPR : balises de propagation", "mod_wspr.jpg",
     "Quatre tonalités espacées de 1,46 Hz, 0,68 s par symbole, pendant 110,6 s.",
     "Un trait très fin d'environ 6 Hz qui dure presque deux minutes, toutes les deux minutes paires : il faut zoomer très fort (fiche 26)."),
    ("QRSS : Morse très lent", "mod_qrss.jpg",
     "Une porteuse allumée et éteinte, avec des points de 3 à 10 s, souvent sur deux fréquences voisines (DFCW).",
     "Des traits de quelques Hz de large qu'on lit sur un écran de dix minutes ; inaudible à l'oreille (fiche 26 bis)."),
    ("Texte dans le waterfall", "mod_texte.jpg",
     "Chaque ligne d'une image devient un groupe de tonalités : le son ressemble à du bruit.",
     "Le texte ou le dessin apparaît directement sur l'écran du SDR (fiche 33)."),
    ("Données HF modernes : VARA, Pactor, ARDOP", "mod_vara.jpg",
     "De longues salves pleines (OFDM ou PSK) et, entre deux, de courtes réponses de l'autre station.",
     "Un rectangle d'environ 2,4 kHz qui s'arrête et repart, avec un petit accusé de réception au milieu ; un chuintement haché (fiche 26)."),
    ("Sondeur ionosphérique (chirp sounder)", "mod_chirp.jpg",
     "Une rampe de fréquence lente qui traverse toute la bande HF ; les échos de l'ionosphère arrivent un peu plus tard.",
     "Une diagonale qui balaie l'écran, doublée de traits parallèles (les échos) ; un « ffuit » qui passe en une fraction de seconde."),
    ("Radar transhorizon (« woodpecker »)", "mod_oth.jpg",
     "Des impulsions répétées 10 à 50 fois par seconde, chacune large de plusieurs kHz.",
     "Un bloc large strié, qui couvre des bandes entières ; un claquement de pic-vert très régulier en ondes courtes."),
    ("Parasites d'une alimentation à découpage", "mod_parasites.jpg",
     "Un signal carré : sa fréquence et toutes ses harmoniques sortent en même temps.",
     "Un peigne de raies régulières qui dérivent ensemble, sur un fond de bruit : à chercher avec NOISE FIND ou un récepteur portable (fiche K21b)."),
    ("Diffusion et temps", None, None, None),
    ("Radio FM stéréo et RDS", "mod_mpx.jpg",
     "Le son démodulé (multiplex) contient la voie L+R, un pilote à 19 kHz, la voie L-R autour de 38 kHz et le RDS à 57 kHz.",
     "Vu sur 0 à 60 kHz après la démodulation : un bloc grave, un trait fin à 19 kHz, un bloc plus faible au milieu et le RDS tout en haut (fiche 10)."),
    ("Signal horaire DCF77 (77,5 kHz)", "mod_dcf77.jpg",
     "Une porteuse qui baisse à 15 % pendant 0,1 s (bit 0) ou 0,2 s (bit 1), au début de chaque seconde.",
     "Un trait fixe avec une coupure noire chaque seconde ; la 59e seconde n'en a pas, pour marquer la minute (fiche 10)."),
    ("Large bande", None, None, None),
    ("OFDM : des dizaines de sous-porteuses", "mod_ofdm.jpg",
     "Beaucoup de porteuses très serrées, chacune lente : la somme ressemble à du bruit.",
     "Un rectangle plat aux bords nets, toujours là : DRM en ondes courtes (10 kHz), DAB+ (1,5 MHz), TNT, Wi-Fi. Un souffle continu à l'oreille (fiches 10 et 22)."),
    ("Étalement de spectre (DSSS) : GPS, Wi-Fi 802.11b", "mod_dsss.jpg",
     "Les données sont mélangées à un code très rapide : l'énergie s'étale sur une grande largeur.",
     "Une bosse large, à peine au-dessus du bruit ; le GPS est même sous le bruit et ne se voit pas sans traitement (fiches 22 et 23)."),
]


def story():
    s = []
    s += Fiche("5bis", 0, "5 bis", "Visualiser un signal",
               "Reconnaître un signal à sa forme sur le waterfall d'un SDR : la méthode, puis 39 exemples", "signaux simulés, allures à valider")
    s += [Note("En bref.",
               "Le <b>waterfall</b> (cascade) d'un SDR ou d'un logiciel de décodage montre la fréquence en travers, le temps qui descend et la force en couleur "
               "(ici bleu nuit = rien, orange = fort). Chaque modulation y laisse une forme reconnaissable. La fiche 5 reconnaît un signal à l'oreille ; "
               "celle-ci le reconnaît à l'œil. Les deux se complètent.")]
    s += [H("La méthode : cinq regards sur le waterfall")]
    s += Bul([
        "<b>1. Quelle largeur ?</b> Mesure-la avec le curseur du logiciel. Moins de 100 Hz : CW, PSK31, FT8, WSPR. 2 à 3 kHz : BLU, RTTY, SSTV, fax, données HF. "
        "6 à 12,5 kHz : AM, FM étroite, DMR et voix numérique, POCSAG. Plus de 100 kHz : radio FM, DAB+, Wi-Fi, Bluetooth.",
        "<b>2. Comment ça vit dans le temps ?</b> En continu (porteuse, radio, radiosonde, OFDM), au rythme de la voix (BLU, FM), en salves brèves (APRS, AIS, ACARS, DMR), "
        "ou en cycles réguliers : 15 s pour le FT8, 2 minutes pour le WSPR, 50 s pour une balise 406 MHz.",
        "<b>3. Quels traits ?</b> Un seul trait fin (CW, porteuse), deux traits parallèles (FSK : RTTY, NAVTEX, POCSAG), plusieurs traits fixes (DTMF, Selcall, MFSK), "
        "un bloc plat aux bords nets (OFDM, 4FSK), une diagonale (LoRa, sondeur), des points éparpillés (Bluetooth, capteurs 433 MHz, ADS-B).",
        "<b>4. Que se passe-t-il au centre ?</b> Une porteuse fixe avec deux côtés symétriques : AM, ACARS, sirène ELT. Rien au centre et un seul côté : BLU. "
        "Un signal qui danse autour de sa fréquence : FM.",
        "<b>5. Où, et qu'est-ce qu'on entend ?</b> La bande donne déjà le service (fiches 9 et 10), le son confirme (fiche 5). Pour trancher : SigID (fiche 35) ou le décodeur du mode, "
        "et compare avec les exemples ci-dessous.",
    ])
    s += [Tab([
        ["Ce que tu vois", "Pense d'abord à", "Exemples ci-dessous"],
        ["Trait fin, allumé et éteint", "Morse", "CW"],
        ["Porteuse au centre, deux côtés pareils", "AM", "AM, ACARS, ELT"],
        ["Un seul côté, sans porteuse", "BLU", "BLU"],
        ["Deux traits parallèles", "FSK", "RTTY, NAVTEX, POCSAG"],
        ["Bandes de 50 Hz, toutes les 15 s", "FT8", "FT8"],
        ["Rectangle plein, bords nets", "OFDM ou 4FSK", "OFDM, 4FSK, VARA"],
        ["Diagonales", "Chirp", "LoRa, sondeur"],
        ["Petits points partout", "Sauts ou impulsions", "Bluetooth, OOK, ADS-B"],
    ], [2.9, 2.0, 3.1])]
    s += [Sp(2), P("<b>Lire les exemples.</b> À gauche, ce que fait le signal : la porteuse est ralentie pour qu'on voie ses oscillations, ou bien on trace sa <b>fréquence instantanée</b>. "
            "À droite, son waterfall. Signaux <b>simulés</b> pour ce guide, pas des captures : l'allure est juste, les échelles sont simplifiées ; "
            "quand l'échelle a dû être changée (ADS-B, AIS, POCSAG, Bluetooth), le texte le dit.")]
    for name, img, curve, wf in MODES:
        if img is None:
            s += [CondPageBreak(70 * mm), H(name)]
            continue
        st = ParagraphStyle("mh", fontName="DV-B", fontSize=9.6, leading=12, textColor=cc(), spaceBefore=1.5 * mm, spaceAfter=0.6 * mm)
        s += [KeepTogether([Paragraph(fix(name), st), Img(img, width=FW, max_h=42 * mm),
                            P("<b>Courbe.</b> " + curve + " <b>Waterfall.</b> " + wf)])]
    return s
