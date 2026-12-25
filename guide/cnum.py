# -*- coding: utf-8 -*-
"""Fiches 46 (POCSAG) et 38 (voix numérique), à la fin du chapitre 7 « Modes DATA et images »."""
from lib import *
from reportlab.platypus import CondPageBreak

CH = 6


def f37():
    s = Fiche("46", CH, "46", "POCSAG : les messageurs",
              "Le protocole des bipeurs : signal, structure, où l'entendre, décodage dans la radio et avec une clé SDR",
              "vérifié en partie")
    s += [Note("C'est quoi ?",
               "Le <b>POCSAG</b> (Post Office Code Standardisation Advisory Group, norme UIT-R M.584) est le protocole des <b>messageurs</b> ou « bipeurs » : "
               "un émetteur puissant envoie de courts messages vers de petits récepteurs de poche, sans voie de retour. "
               "Il sert encore aux pompiers, aux hôpitaux, à des alarmes techniques, et au réseau radioamateur <b>DAPNET</b>.")]
    s += [Sp(3), H("Le signal")]
    s += [Tab([
        ["Paramètre", "Valeur"],
        ["Modulation", "FSK en FM étroite : 2FSK direct à 512 bauds, FFSK à 1200 et 2400 bauds ; excursion d'environ ±4,5 kHz"],
        ["Débits", "512, 1200 (le plus courant) ou 2400 bauds"],
        ["Préambule", "au moins 576 bits alternés 1010… pour caler l'horloge du récepteur"],
        ["Lot (batch)", "un mot de synchronisation de 32 bits (0x7CD215D8), puis 8 trames de 2 mots de 32 bits : 544 bits"],
        ["Adresse", "21 bits (le « RIC » du récepteur) : 18 bits dans le mot, 3 bits donnés par le numéro de la trame ; 2 bits de fonction (4 types d'alerte)"],
        ["Messages", "numériques (chiffres en BCD, 4 bits) ou alphanumériques (ASCII 7 bits, souvent jusqu'à 80 caractères) ; tonalité seule possible"],
        ["Protection", "code correcteur BCH (31,21) et un bit de parité par mot"],
    ], [1.7, 6.3])]
    s += [P("À l'oreille, en FM : un « grésillement » régulier et rapide de quelques secondes, qui commence par un ton plus pur (le préambule). "
            "Dans un waterfall, deux raies serrées qui alternent (fiche 5).", st_cap)]
    s += [H("Où l'entendre")]
    s += [Tab([
        ["Usage", "Fréquence", "Remarque"],
        ["DAPNET (radioamateurs)", "439,9875 MHz", "réseau libre de messages radioamateur (Allemagne, Pays-Bas, Belgique, Suisse, et relais locaux) ; à l'écouter sans souci"],
        ["P2000 (Pays-Bas)", "169,650 MHz", "bipeurs des secours néerlandais, protocole FLEX : application communautaire FLEX RX (fiche K16)"],
        ["Messageurs professionnels", "bandes VHF (vers 146 à 170 MHz) et UHF (vers 440 à 470 MHz) selon les pays", "fréquences à relever au spectre (fiche K07) ou au waterfall ; contenu privé"],
    ], [2.2, 2.4, 3.4])]
    s += [Note("La loi.", "Les messages professionnels (secours, santé, entreprises) relèvent du secret des correspondances : on peut reconnaître le signal, mais <b>ni noter, ni garder, ni diffuser</b> le contenu. "
                         "Pour s'exercer à décoder, DAPNET et un messageur qu'on possède soi-même sont les bons terrains (voir « Respecter la loi », au début du livre).")]

    s += [CondPageBreak(60 * mm), H("Décoder")]
    s += [Tab([
        ["Outil", "Comment"],
        ["UV-K1 / UV-K5 V3 : application <b>POCSAG RX</b>", "Fusion, F + 7 (fiches K10 et K16) : 512 et 1200 bauds, une centaine de messages gardés à l'extinction depuis la v8, vue compacte, détails et statistiques, option pour garder les pages à tonalité seule. VFO en <b>FM large</b> sur la fréquence."],
        ["UV-K1 / UV-K5 V3 : <b>Falcon 4.1.0</b>, décodeur intégré", "Décode sur le VFO, ou en balayant une liste mémoire nommée POCSAG (25 fréquences au plus) ; 512 et 1200 bauds reconnus tout seuls, messages jusqu'à 230 caractères, gardés dans la page POCSAG de l'historique (touche *) (fiches K11 et M04)."],
        ["UV-K1 / UV-K5 V3 : firmware <b>Sonic SPOC SP8</b>", "Récepteur POCSAG autonome tiré de Sonic : balaie jusqu'à 30 canaux, avec trois listes (512 bauds, 1200 bauds, 1200 bauds en texte), et garde jusqu'à 500 messages courts (fiche K12). L'application des utilisateurs <b>FLEX RX</b> lit le protocole FLEX (fiche K16)."],
        ["Clé SDR + multimon-ng", "rtl_fm -f 439.9875M -M fm -s 22050 - | multimon-ng -t raw -a POCSAG512 -a POCSAG1200 -a POCSAG2400 -f alpha /dev/stdin"],
        ["Clé SDR + PC", "SDR++ ou SDR# en NFM, sortie audio vers PDW (Windows) ou multimon-ng ; gain audio modéré, pas de filtre"],
    ], [2.6, 5.4])]
    s += [Code("rtl_fm -f 439.9875M -M fm -s 22050 -g 40 - | multimon-ng -t raw -a POCSAG1200 -f alpha /dev/stdin")]
    s += Bul([
        "<b>Rien ne sort ?</b> Essaie l'autre polarité (option d'inversion du décodeur, « invert » dans PDW) et les trois débits.",
        "<b>Message illisible</b> : choisis le bon type (-f numeric, -f alpha ou auto) ; un message numérique affiché en alpha donne des symboles.",
        "<b>Signal faible</b> : un pic de bruit casse un mot de 32 bits, mais le code BCH corrige 2 bits par mot ; une antenne extérieure aide beaucoup.",
    ])
    s += [Sp(2), P("Sources : norme UIT-R M.584, documentation POCSAG de Wavecom, page DAPNET (Wikipédia), application POCSAG RX de Fusion (F4HWN), firmware Sonic V77 SPOC, guide utilisateur de Falcon 4.0.0.", st_cap)]
    s += [Sp(3)] + NotesBox(4)
    return s


def f38():
    s = Fiche("47", CH, "47", "Voix numérique : DMR, D-STAR, Fusion, M17…",
              "Reconnaître les modes de phonie numérique, savoir ce qu'on peut écouter, et avec quoi",
              "vérifié en partie")
    s += [Note("En bref.",
               "Une radio numérique transforme la voix en données (un <b>vocodeur</b>, souvent AMBE), puis les envoie en FSK. "
               "Les UV-K1 et UV-K5 V3 <b>ne décodent aucun de ces modes</b> : tu entends un bourdonnement ou un crépitement, ou rien si le squelch reste fermé. "
               "Pour les écouter, il faut une clé SDR et un logiciel décodeur, ou une radio du même mode. Chez les radioamateurs, ces modes sont faits pour être écoutés ; "
               "les réseaux professionnels sont souvent chiffrés et protégés par la loi.")]
    s += [Sp(3), H("Les principaux modes")]
    s += [Tab([
        ["Mode", "Technique", "Largeur", "Qui l'utilise", "À l'oreille / au waterfall"],
        ["DMR", "4FSK, 2 voies TDMA par canal, vocodeur AMBE+2", "12,5 kHz", "radioamateurs (réseau Brandmeister…), entreprises, transports ; PMR446 numérique (DMR Tier 1)", "bourdonnement haché, rafales à 30 ms ; bloc plein sur 12,5 kHz"],
        ["D-STAR", "GMSK 4800 bit/s, AMBE (Icom, JARL)", "6,25 kHz", "radioamateurs", "souffle dur continu, sans hachage"],
        ["C4FM / System Fusion", "4FSK, AMBE+2 (Yaesu)", "12,5 kHz", "radioamateurs (relais Wires-X)", "souffle continu, proche du DMR sans le hachage"],
        ["NXDN · dPMR", "4FSK étroit (FDMA)", "6,25 kHz", "professionnels ; dPMR en PMR446 numérique (446,1 à 446,2 MHz)", "souffle fin et continu"],
        ["P25", "C4FM, IMBE ou AMBE+2", "12,5 kHz", "secours d'Amérique du Nord", "souffle continu"],
        ["TETRA · TETRAPOL", "TETRA : π/4-DQPSK, 4 voies TDMA ; TETRAPOL : GMSK", "25 kHz · 12,5 kHz", "secours et réseaux publics (en France : 380 à 400 MHz, fiche 28)", "bloc bruité permanent ; chiffré"],
        ["M17", "4FSK, vocodeur libre Codec2", "9 kHz", "radioamateurs : projet ouvert et sans brevet", "souffle continu"],
    ], [1.3, 1.9, 0.9, 2.2, 1.7])]

    s += [CondPageBreak(60 * mm), H("Écouter avec une clé SDR")]
    s += Bul([
        "<b>SDR++</b> ou <b>SDR#</b> en NFM, sortie audio sans désaccentuation ni filtre, vers un décodeur : <b>DSD-FME</b> (DMR, D-STAR, NXDN, dPMR, P25, YSF, M17), <b>DSDPlus</b> (Windows) ou <b>SDRTrunk</b> (DMR, P25, suit les réseaux à ressources partagées).",
        "Le vocodeur AMBE est breveté : certains décodeurs ne le livrent pas, ou demandent un module à part. Le M17 utilise Codec2, libre.",
        "Règle bien le <b>gain</b> et la <b>fréquence</b> : un décalage de 1 à 2 kHz suffit à faire échouer le décodage en 4FSK. Corrige le décalage de la clé (PPM, fiche 3).",
        "Pour le DMR, choisis la bonne <b>voie (slot)</b> 1 ou 2 et le <b>code couleur</b> du relais : un relais transporte deux conversations à la fois.",
    ])
    s += [H("Où écouter")]
    s += [Tab([
        ["Bande", "Ce qu'on trouve"],
        ["2 m et 70 cm radioamateur", "relais DMR, D-STAR et Fusion, souvent reliés à Internet ; listes des relais sur les sites des associations (REF en France)"],
        ["PMR446", "446,1 à 446,2 MHz : canaux numériques dPMR et DMR Tier 1 (fiche 13)"],
        ["Professionnels", "VHF et UHF : souvent chiffrés ; leur contenu est protégé, même quand il ne l'est pas"],
    ], [2.4, 5.6])]
    s += [Note("La loi.", "Écouter les relais radioamateur est libre. Les communications professionnelles et de sécurité relèvent du secret des correspondances : "
                         "ne cherche pas à les décoder, et ne note ni ne diffuse rien de ce que tu entendrais par hasard. Casser un chiffrement est interdit.")]
    s += [Sp(2), P("Le livre ne détaille pas le décodage des réseaux professionnels. Sources : spécifications ETSI (DMR, dPMR, TETRA), documentations de DSD-FME, SDRTrunk et du projet M17.", st_cap)]
    s += [Sp(3), FillNotes()]  # zone de notes seulement s'il reste de la place (vignette waterfall au début)
    return s


def story():
    import cdata3
    import cradio_astro
    import csousmarin
    return f37() + f38() + csousmarin.detail() + cradio_astro.story() + cdata3.decodeurs()
