# -*- coding: utf-8 -*-
"""Fiches 17 (HFDL), 31 (NBEMS), 34 (ALE) et 47 (décodeurs).
Appelées depuis c3.py (après la fiche 16), c7.py (après les fiches 31 et 34) et cnum.py (après la fiche 47)."""
from lib import *
from reportlab.platypus import CondPageBreak

VP = "vérifié en partie"


def hfdl():
    s = []
    s += Fiche("17", 2, "17", "HFDL : les avions en ondes courtes",
               "L'ACARS des routes océaniques : positions et messages des avions entre 2,9 et 22 MHz", VP)
    s += [Note("En bref.",
               "Au-dessus des océans et des pôles, hors de portée de la VHF, les avions envoient leurs messages ACARS (fiche 16) en <b>ondes courtes</b>. "
               "Ce réseau, le <b>HFDL</b>, compte une quinzaine de stations au sol dans le monde. Comme les ondes courtes portent loin, on le reçoit de chez soi, "
               "même loin de tout aéroport : on voit passer des avions au milieu de l'Atlantique.")]
    s += [Img("mod_hfdl.jpg", width=FW, max_h=30 * mm, caption="HFDL sur le waterfall (simulation, fiche 6) : des salves PSK d'environ 2,4 kHz autour de 1440 Hz.")]
    s += [H("Le signal")]
    s += [Tab([
        ["Point", "Valeur"],
        ["Modulation", "PSK (BPSK, QPSK ou 8-PSK) à 1800 bauds, sur une sous-porteuse de 1440 Hz"],
        ["Débit", "300, 600, 1200 ou 1800 bit/s selon la qualité de la liaison"],
        ["Largeur", "Environ 2,4 kHz, en USB"],
        ["Contenu", "Messages ACARS, rapports de position ADS-C (latitude, longitude, altitude, heure), messages contrôleur-pilote (CPDLC)"],
        ["Fréquences", "De 2,9 à 22 MHz ; chaque station au sol en utilise plusieurs, qui changent avec l'heure et la propagation"],
    ], [1.5, 6.5])]
    s += [H("Les stations au sol")]
    s += [P("San Francisco, Molokai (Hawaï), <b>Reykjavik</b> (Islande), Riverhead (New York), Auckland, Hat Yai (Thaïlande), <b>Shannon</b> (Irlande), Johannesburg, "
            "Barrow (Alaska), Muan (Corée du Sud), Albrook (Panama), Santa Cruz (Bolivie), Krasnoïarsk (Russie), Al Muharraq (Bahreïn), Agana (Guam) et <b>Canarias</b> (Espagne). "
            "Depuis la France, Shannon, Reykjavik et les Canaries s'entendent le mieux. Les fréquences du moment sont publiées par les stations elles-mêmes (trames « squitter ») "
            "et tenues à jour par des sites comme hfdl.observer.")]
    s += [H("Écouter et décoder")]
    s += Bul([
        "<b>Avec une clé SDR</b> (échantillonnage direct ou convertisseur HF, fiche 3) : <b>dumphfdl</b> (Linux) décode plusieurs fréquences à la fois et affiche les positions.",
        "<b>Avec un récepteur HF</b> en USB (UV-K1 avec le Si4732, fiche K06) : une seule fréquence à la fois ; l'audio va vers un décodeur sur ordinateur (PC-HFDL sous Windows).",
        "<b>Où chercher</b> : les bandes aéronautiques HF (vers 5,5 · 6,6 · 8,9 · 10,0 · 11,3 · 13,3 · 17,9 MHz). La nuit, les basses fréquences ; le jour, les hautes.",
        "<b>À l'oreille</b> : un chuintement de modem qui part et revient, plus large qu'un signal BLU. Sur le waterfall, il ressemble à un petit radar, en plus étroit (fiche 44).",
    ])
    s += [H("SELCAL : l'appel sélectif des avions en ondes courtes")]
    s += [P("Au-dessus des océans, l'équipage ne garde pas la radio HF en écoute : le souffle serait insupportable pendant des heures. Le centre de contrôle (Shanwick, Gander, Santa Maria…) "
            "envoie un <b>code SELCAL</b> de quatre lettres, propre à l'avion ; le décodeur de bord fait sonner un carillon dans le cockpit, et le pilote répond en voix.")]
    s += Bul([
        "<b>Le signal</b> : deux paires de tonalités <b>jouées ensemble</b>, 1 s chacune, séparées de 0,2 s. Exemple : code « AB-CD » = tons A et B pendant 1 s, silence, puis C et D pendant 1 s.",
        "<b>Les 16 tons</b> (lettres A à S, sans I, N, O) vont de 312,6 Hz (A) à 1479,1 Hz (S), en progression régulière (environ +11 % par lettre). Sur le waterfall : deux paires de traits courts, l'une sous l'autre.",
        "<b>Où l'entendre</b> : sur les fréquences voix HF aéronautiques en USB (par exemple Shanwick vers 2899, 5616 et 8864 kHz, à vérifier), souvent juste avant « Speedbird 123, Shanwick… ». Le SELCAL sert aussi en VHF AM.",
        "<b>Décoder</b> : à l'oreille, un double « bip-bip » grave puis aigu ; logiciels de décodage des tonalités (MultiPSK, ou un simple affichage de spectre). Ne pas confondre avec le <b>Selcall</b> CCIR des radios professionnelles (fiche 34), qui envoie ses tonalités une à une.",
    ])
    s += [Note("La loi.", "Comme pour l'ACARS, écouter est toléré, mais le contenu des messages relève du secret des correspondances : ne publie ni ne partage ce que tu décodes, à part les positions déjà publiques.")]
    s += [Sp(2), P("Sources : documentation Airframes (« Introduction to HFDL », liste des stations sol) ; Signal Identification Wiki (HFDL). Consultés le 7 novembre 2026. Fréquences des bandes aéronautiques de mémoire, à vérifier.", st_cap)]
    return s


def nbems():
    s = []
    s += Fiche("32", 6, "32", "NBEMS : messages et formulaires d'urgence sans Internet",
               "fldigi, flmsg et MT63 : envoyer un bilan, une liste de besoins ou un message écrit par n'importe quelle radio", VP)
    s += [Note("En bref.",
               "<b>NBEMS</b> (Narrow Band Emergency Messaging System) est un ensemble de logiciels libres qui fait passer du texte et des <b>formulaires</b> par la radio, "
               "sans Internet ni réseau. Il sert aux radioamateurs qui appuient les secours : le texte arrive exact, vérifié, prêt à imprimer. "
               "Avec le mode <b>MT63</b>, ça marche même en tenant le micro d'un talkie contre le haut-parleur d'un ordinateur ou d'un téléphone.")]
    s += [Img("mod_mt63.jpg", width=FW, max_h=30 * mm, caption="MT63-2000 sur le waterfall (simulation, fiche 6) : un bloc plat de 2 kHz, centré sur 1500 Hz.")]
    s += [H("Les logiciels")]
    s += [Tab([
        ["Logiciel", "Rôle", "Système"],
        ["fldigi", "Le modem : transforme le texte en son et le son en texte (MT63, PSK, Olivia, RTTY, CW…)", "Windows, Linux, Mac"],
        ["flmsg", "Les formulaires : message général ICS-213, radiogramme ARRL, modèles à soi ; vérifie que le message reçu est complet", "Windows, Linux, Mac"],
        ["flamp", "Envoie un fichier à plusieurs stations à la fois, et renvoie seulement les morceaux manqués", "Windows, Linux, Mac"],
        ["flarq", "Transfert fiable d'une station à une autre, avec accusé de réception", "Windows, Linux, Mac"],
        ["AndFlmsg", "Formulaires et modem sur un téléphone Android", "Android"],
    ], [1.3, 5.0, 1.7])]
    s += [H("Quel mode choisir")]
    s += [Tab([
        ["Liaison", "Mode conseillé", "Pourquoi"],
        ["VHF / UHF en FM (talkies, relais)", "MT63-2000 (long)", "Très robuste, supporte le couplage acoustique ; fréquence audio fixée à 1500 Hz, difficile à dérégler"],
        ["HF, bonnes conditions", "PSK-500R, PSK-250R, PSK-125R", "Rapides, avec correction d'erreurs"],
        ["HF, conditions difficiles", "MT63-1000, Olivia", "Plus lents mais passent dans le bruit et le fading"],
    ], [2.4, 2.1, 3.5])]
    s += [CondPageBreak(60 * mm), H("Pas à pas")]
    s += Bul([
        "<b>Avant la crise</b> : installe fldigi et flmsg (ou AndFlmsg) et mets les installateurs dans le kit hors ligne (fiche 9). Prépare tes modèles : bilan de situation, liste de besoins, liste de personnes.",
        "<b>Régler l'audio</b> : le niveau de sortie juste assez fort, sans saturer ; en réception, un niveau moyen sur le waterfall de fldigi.",
        "<b>Couplage acoustique</b> (sans câble) : micro du talkie à 2 ou 3 cm du haut-parleur, pièce calme, volume moyen. En réception, le téléphone écoute le haut-parleur du talkie.",
        "<b>Envoyer</b> : remplis le formulaire dans flmsg, choisis le mode, puis envoie : flmsg le passe à fldigi. Active le RSID : le récepteur reconnaît le mode tout seul.",
        "<b>Recevoir</b> : flmsg ouvre le formulaire et dit s'il est complet (somme de contrôle). Un message incomplet se redemande.",
        "<b>Taille</b> : reste court ; au-delà d'environ 2 Ko, découpe le fichier. N'envoie pas d'images.",
    ])
    s += [Note("La loi.", "Émettre demande une licence radioamateur ou une fréquence attribuée à ton organisation (par exemple une ADRASEC). Sans licence, tu peux écouter et décoder (fiche R01). "
                          "Les messages restent lisibles par tous : n'y mets ni données médicales ni informations personnelles sensibles.")]
    s += [Sp(2), P("Sources : ARRL, « Advanced NBEMS » (W3YJ) ; présentations NBEMS de clubs ARES (qsl.net). Consultés le 7 novembre 2026. Lien avec le plan de communication de crise : fiche R02.", st_cap)]
    return s


def ale():
    s = []
    s += Fiche("35", 6, "35", "ALE : l'appel automatique en ondes courtes",
               "Automatic Link Establishment : des stations qui se cherchent sur plusieurs fréquences et gazouillent pour se trouver", VP)
    s += [Note("En bref.",
               "L'<b>ALE</b> est un appel sélectif pour les ondes courtes, comme le Selcall (fiche 34) mais en plus malin : chaque radio <b>balaie</b> une liste de fréquences, "
               "et quand une autre l'appelle, elles essaient les fréquences jusqu'à trouver la meilleure, puis l'opérateur parle en BLU. "
               "Armées, ambassades, organisations humanitaires et radioamateurs l'utilisent. C'est un des sons les plus fréquents en HF.")]
    s += [Img("mod_ale.jpg", width=FW, max_h=30 * mm, caption="ALE sur le waterfall (simulation, fiche 6) : huit tonalités de 750 à 2500 Hz, en rafales d'une à deux secondes.")]
    s += [H("Le signal (ALE 2G, MIL-STD-188-141A)")]
    s += [Tab([
        ["Point", "Valeur"],
        ["Modulation", "8-FSK : huit tonalités de 750 à 2500 Hz, espacées de 250 Hz ; 3 bits par tonalité"],
        ["Vitesse", "125 bauds (8 ms par tonalité), environ 375 bit/s"],
        ["Largeur", "Environ 2 kHz, en USB"],
        ["Contenu", "Adresses des stations (appelant, appelé), qualité de la liaison, courts messages texte (AMD)"],
        ["Rythme", "Rafales d'une à quelques secondes ; « sounding » : chaque station se signale régulièrement sur ses fréquences"],
    ], [1.5, 6.5])]
    s += [H("Écouter")]
    s += Bul([
        "<b>À l'oreille</b> : un gazouillis rapide et aigu d'une à deux secondes, qui peut se répéter sur plusieurs fréquences voisines.",
        "<b>Sur le waterfall</b> : un bloc de 2 kHz fait de petits points, en rafales (fiche 6).",
        "<b>Récepteur</b> en USB : UV-K1 avec le Si4732 (fiche K06), récepteur HF ou SDR. L'audio va vers un décodeur.",
        "<b>Décodeurs</b> : PC-ALE, MARS-ALE et MultiPSK (Windows), Black Cat ALE (Windows, Mac, iOS), Sigmira ; ils affichent les adresses des stations qui s'appellent.",
        "<b>Radioamateurs</b> (réseau HFLink) : exemples de canaux en USB, 3596 · 7102 · 14 109 · 28 146 kHz (liste de la région 2, à vérifier pour l'Europe sur hflink.com).",
    ])
    s += [Note("Attention.", "Les adresses décodées disent qui appelle qui : comme pour tout trafic professionnel, garde-les pour toi (secret des correspondances). "
                             "N'émets jamais en ALE sur les fréquences professionnelles ; chez les radioamateurs, l'ALE demande une licence.")]
    s += [Sp(2), P("Sources : Signal Identification Wiki (« Automatic Link Establishment (2G ALE) ») ; HFLink (canaux radioamateur) ; VE3KBR (« HF ALE »). Consultés le 7 novembre 2026.", st_cap)]
    s += [Sp(3)] + NotesBox(3, "Notes personnelles (fréquences où tu entends de l'ALE)")
    return s


def decodeurs():
    s = []
    s += Fiche("50", 6, "50", "Décodeurs : quel logiciel pour quel mode",
               "Le tableau à garder dans le kit : quel programme décode quoi, sur quel système, et s'il marche sans Internet", VP)
    s += [Note("En bref.",
               "Presque tous les modes du chapitre se décodent avec des <b>logiciels libres et gratuits</b> qui marchent <b>sans Internet</b>. "
               "Télécharge-les avant d'en avoir besoin et range les installateurs sur la clé du kit hors ligne (fiche 9). Seules les cartes (avions, bateaux, APRS) demandent des fonds de carte enregistrés à l'avance.")]
    s += [Tab([
        ["Mode", "Windows", "Linux / Mac", "Android", "Fiche"],
        ["CW, RTTY, PSK, Olivia, MFSK16, MT63, Hell, NAVTEX, SITOR", "fldigi, MultiPSK", "fldigi", "AndFlmsg (MT63, Olivia…)", "20, 30, 33, 51"],
        ["FT8, FT4, WSPR, JT65, MSK144, Q65", "WSJT-X, JTDX", "WSJT-X", "FT8CN", "30, 31"],
        ["JS8", "JS8Call", "JS8Call", "–", "30"],
        ["NBEMS (formulaires)", "fldigi + flmsg", "fldigi + flmsg", "AndFlmsg", "32"],
        ["SSTV", "MMSSTV", "QSSTV", "Robot36", "38"],
        ["Fax météo", "fldigi, MultiPSK", "fldigi, HamFax", "–", "39"],
        ["APRS, packet 1200 bauds", "Direwolf, UZ7HO SoundModem", "Direwolf", "APRSdroid", "36, 37"],
        ["POCSAG, FLEX", "PDW", "multimon-ng", "–", "46"],
        ["DMR, C4FM, NXDN, dPMR", "DSD-FME, SDRTrunk", "DSD-FME, SDRTrunk", "–", "47"],
        ["ADS-B", "readsb / dump1090 (via WSL), Virtual Radar Server", "readsb, dump1090", "–", "15"],
        ["ACARS, VDL2, HFDL", "acarsdec, PC-HFDL", "acarsdec, dumpvdl2, dumphfdl", "–", "16, 17"],
        ["AIS", "AIS-catcher", "AIS-catcher", "–", "19"],
        ["Capteurs 433 MHz, pneus (TPMS)", "rtl_433", "rtl_433", "–", "23"],
        ["Radiosondes", "SondeMonitor", "radiosonde_auto_rx", "–", "22"],
        ["Satellites météo (Meteor LRPT), CubeSat", "SatDump, gr-satellites", "SatDump, gr-satellites", "SatDump", "42"],
        ["ALE", "PC-ALE, MARS-ALE, MultiPSK", "Black Cat ALE (Mac)", "–", "35"],
        ["DRM (radio numérique OC)", "DREAM", "DREAM", "–", "12, 30"],
        ["Radioastronomie, VLF, SID (spectre et moyenne)", "Spectrum Lab, SDR++", "SDR++, GNU Radio, Audacity", "–", "49"],
        ["Récepteur SDR (pour tout le reste)", "SDR++, SDR#", "SDR++, GQRX, SDRangel", "SDRangel, SDR++", "3"],
    ], [2.3, 1.9, 1.8, 1.2, 0.8])]
    s += [H("Conseils")]
    s += Bul([
        "<b>Un seul ordinateur</b> suffit pour presque tout : un vieux portable sous Linux fait tourner fldigi, WSJT-X, Direwolf, rtl_433 et SatDump.",
        "<b>L'audio</b> : un câble du casque du récepteur vers l'entrée micro (ou une petite carte son USB), ou à défaut le micro de l'ordinateur près du haut-parleur.",
        "<b>L'heure</b> : WSJT-X, JS8Call et le WSPR veulent une horloge à la seconde (fiche 40).",
        "<b>Identifier d'abord</b> : si tu ne sais pas quel mode c'est, regarde le waterfall (fiche 6) et essaie SigID (fiche 43) avant d'installer dix logiciels.",
    ])
    s += [Sp(2), P("Noms et systèmes d'après les sites des projets, de mémoire pour une partie : vérifie la version et le système avant de remplir la clé. Tous ces logiciels sont gratuits ; la plupart sont libres.", st_cap)]
    return s
