# -*- coding: utf-8 -*-
"""Fiche d'essai « 5 bis » : les modulations en courbes et en waterfall (signaux simulés, gen/gen_modulations.py)."""
from lib import *
from reportlab.platypus import CondPageBreak, KeepTogether

MODES = [
    ("Voix analogique", None, None, None),
    ("AM : modulation d'amplitude", "mod_am.png",
     "La force de la porteuse suit le son : la courbe « gonfle » et « dégonfle ».",
     "Un trait fixe au centre (la porteuse), avec deux bandes latérales identiques de chaque côté. Environ 6 à 9 kHz de large. Radio en ondes courtes et petites ondes, aviation (fiches 10 et 12)."),
    ("BLU / SSB : bande latérale unique", "mod_ssb.png",
     "Il ne reste qu'une bande latérale, sans porteuse : rien quand on se tait.",
     "Pas de trait central, une seule bande d'environ 2,7 kHz qui ne vit que quand on parle. USB au-dessus de 10 MHz, LSB en dessous (radioamateurs). Mal calée, la voix devient « canard » (fiches 9 et 26)."),
    ("FM : modulation de fréquence", "mod_fm.png",
     "L'amplitude reste fixe ; ce sont les oscillations qui se serrent ou s'écartent avec le son.",
     "Le signal danse autour de sa fréquence, plus large quand le son est fort : 12,5 kHz par canal en FM étroite (talkies, relais), 200 kHz en radio FM (fiches 2 et 11)."),
    ("Télégraphie", None, None, None),
    ("CW : Morse", "mod_cw.png",
     "La porteuse est allumée et éteinte : des traits et des points.",
     "Un trait très fin qui s'interrompt au rythme du Morse ; un bip à l'oreille. Ici « CQ » (fiche 39)."),
    ("Données", None, None, None),
    ("FSK / RTTY : deux fréquences", "mod_rtty.png",
     "La fréquence saute entre deux valeurs, une pour 0, une pour 1.",
     "Deux traits parallèles : 170 Hz d'écart chez les radioamateurs (45,45 bauds), 450 ou 850 Hz pour les bulletins météo. Un « tidilidi » régulier (fiche 27)."),
    ("AFSK 1200 bauds : APRS et packet", "mod_afsk.png",
     "Deux tonalités audio, 1200 et 2200 Hz, envoyées dans un émetteur FM.",
     "Vu après le récepteur FM (son du haut-parleur) : une bande de 1200 à 2200 Hz, en salves courtes. À l'oreille, un « grrrt » d'une seconde (fiches 29 et 30)."),
    ("PSK31 : modulation de phase", "mod_psk31.png",
     "La fréquence ne bouge pas, c'est la phase qui s'inverse ; l'amplitude se creuse à chaque inversion.",
     "Un trait très fin d'environ 60 Hz, un peu « tressé ». Des dizaines de stations tiennent dans 3 kHz (fiche 26)."),
    ("MFSK / FT8 : huit tonalités", "mod_ft8.png",
     "La fréquence monte et descend par marches de 6,25 Hz, 0,16 s par marche.",
     "Des bandes d'environ 50 Hz qui durent 12,6 s et reviennent toutes les 15 s, calées sur l'heure : plusieurs stations à la fois dans 3 kHz, par exemple sur 7,074 MHz (fiche 26)."),
    ("4FSK : DMR, C4FM (Fusion), NXDN, dPMR", "mod_4fsk.png",
     "Quatre niveaux de fréquence : chaque symbole porte deux bits.",
     "Un bloc rectangulaire de 6 à 12,5 kHz, plein comme du bruit, souvent en salves (le DMR partage le canal en deux créneaux). Un « frrr » rauque à l'oreille (fiche 38)."),
    ("LoRa : rampes de fréquence (chirps)", "mod_lora.png",
     "La fréquence balaie toute la largeur, puis repart du bas : la position du saut porte les données.",
     "Des diagonales parallèles, faciles à reconnaître : Meshtastic et MeshCore sur 869,525 MHz ou 433 MHz, capteurs LoRaWAN (fiches 11, 20 et 21)."),
    ("Images", None, None, None),
    ("SSTV : images en audio", "mod_sstv.png",
     "Un top de synchro à 1200 Hz, puis la fréquence suit la luminosité de la ligne, de 1500 (noir) à 2300 Hz (blanc).",
     "Des traits de synchro réguliers et un nuage qui varie avec l'image ; un son qui « gazouille » pendant une à deux minutes. 14,230 MHz, ISS sur 145,800 MHz (fiche 31)."),
    ("Fax météo : 1500 Hz noir, 2300 Hz blanc", "mod_fax.png",
     "La fréquence passe du noir au blanc en continu, 120 lignes par minute.",
     "Deux bandes fixes à 1500 et 2300 Hz (800 Hz d'écart), un « tic-tac » régulier. Les fréquences publiées sont celles de la porteuse : écoute en USB 1,9 kHz plus bas (fiche 32)."),
    ("Large bande", None, None, None),
    ("OFDM : des dizaines de sous-porteuses", "mod_ofdm.png",
     "Beaucoup de porteuses très serrées, chacune lente : la somme ressemble à du bruit.",
     "Un rectangle plat aux bords nets, toujours là : DRM en ondes courtes (10 kHz), DAB+ (1,5 MHz), TNT, Wi-Fi. Un souffle continu à l'oreille (fiches 10 et 22)."),
    ("Étalement de spectre (DSSS) : GPS, Wi-Fi 802.11b", "mod_dsss.png",
     "Les données sont mélangées à un code très rapide : l'énergie s'étale sur une grande largeur.",
     "Une bosse large, à peine au-dessus du bruit ; le GPS est même sous le bruit et ne se voit pas sans traitement (fiches 22 et 23)."),
]


def story():
    s = []
    s += Fiche("5bis", 0, "5 bis", "Les modulations en courbes et en waterfall",
               "La forme du signal à gauche, son allure sur l'écran d'un SDR à droite", "essai · signaux simulés")
    s += [Note("En bref.",
               "Pour chaque type de modulation : à gauche, ce que fait le signal (la porteuse est ralentie pour qu'on voie ses oscillations, "
               "ou bien on trace sa <b>fréquence instantanée</b>) ; à droite, son <b>waterfall</b> : la fréquence en travers, le temps qui descend, "
               "la couleur pour la force (bleu nuit = rien, orange = fort). Signaux <b>simulés</b> pour ce guide, pas des captures : l'allure est juste, "
               "les échelles sont simplifiées. Pour l'écoute, voir aussi la fiche 5.")]
    for name, img, curve, wf in MODES:
        if img is None:
            s += [CondPageBreak(70 * mm), H(name)]
            continue
        st = ParagraphStyle("mh", fontName="DV-B", fontSize=9.6, leading=12, textColor=cc(), spaceBefore=1.5 * mm, spaceAfter=0.6 * mm)
        s += [KeepTogether([Paragraph(fix(name), st), Img(img, width=FW, max_h=42 * mm),
                            P("<b>Courbe.</b> " + curve + " <b>Waterfall.</b> " + wf)])]
    s += [Sp(2), P("Images calculées pour ce guide (gen/gen_modulations.py) à partir de signaux simulés : bruit, vitesses et largeurs réalistes, échelles simplifiées.", st_cap)]
    return s
