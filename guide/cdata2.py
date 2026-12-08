# -*- coding: utf-8 -*-
"""Fiches 31 (WSPR et balises), 39 (signaux horaires) et 43 (radars, sondeurs et parasites), chapitre 7.
Appelées depuis c7.py (après les fiches 30 et 39) et c8.py (après la fiche 43)."""
from lib import *
from reportlab.platypus import CondPageBreak

VP = "vérifié en partie"


def wspr():
    s = []
    s += Fiche("31", 6, "31", "WSPR et balises de propagation",
               "Savoir où la bande est ouverte, en écoutant des émetteurs qui disent seulement « je suis là »", VP)
    s += [Note("En bref.",
               "Une <b>balise</b> est un émetteur automatique qui envoie toujours le même message, à heure fixe. En l'écoutant, on voit en direct "
               "jusqu'où la bande porte. Deux familles : le <b>WSPR</b>, décodé par un logiciel, et les balises en <b>Morse</b>, qu'on lit à l'oreille.")]
    s += [Img("mod_wspr.jpg", width=FW, max_h=34 * mm, caption="Deux balises WSPR sur le waterfall (simulation, fiche 6) : chacune est un trait d'environ 6 Hz qui dure presque deux minutes.")]
    s += [H("WSPR : le principe")]
    s += [Tab([
        ["Point", "Valeur"],
        ["Modulation", "4-FSK : quatre tonalités espacées de 1,46 Hz, 1,46 baud"],
        ["Durée", "110,6 s, en commençant au début d'une minute paire (UTC)"],
        ["Largeur", "Environ 6 Hz : des dizaines de balises tiennent dans 200 Hz"],
        ["Message", "Indicatif, carré locator (4 caractères), puissance en dBm (30 dBm = 1 W, 23 dBm = 200 mW)"],
        ["Sensibilité", "Décodé jusqu'à environ -28 dB sous le bruit (dans 2500 Hz) : on entend des balises de quelques centaines de mW à l'autre bout du monde"],
        ["Où", "Le signal est 1400 à 1600 Hz au-dessus de la fréquence du dial, en USB"],
    ], [1.6, 6.4])]
    s += [H("Fréquences du dial (USB)")]
    s += [Tab([
        ["160 m", "80 m", "60 m", "40 m", "30 m", "20 m", "17 m", "15 m", "12 m", "10 m", "6 m", "2 m"],
        ["1836,6", "3568,6", "5287,2", "7038,6", "10 138,7", "14 095,6", "18 104,6", "21 094,6", "24 924,6", "28 124,6", "50 293", "144 489"],
    ], [0.66] * 12), P("En kHz. Mêmes valeurs que les listes par défaut de WSJT-X et que la fiche 11.", st_cap)]
    s += [H("Écouter le WSPR")]
    s += Bul([
        "<b>Récepteur</b> en USB sur la fréquence du dial : SDR, récepteur ondes courtes, ou UV-K1 avec le Si4732 (fiche K05). Volume modéré, sans saturation.",
        "<b>Logiciel</b> : WSJT-X en mode WSPR, l'audio du récepteur sur l'entrée du PC. Le décodage se fait à la fin de chaque créneau de deux minutes.",
        "<b>Horloge à la seconde</b> : par Internet (NTP), par GPS, ou à la main avec un signal horaire (fiche 40).",
        "<b>Avec Internet</b>, les écoutes partent sur wsprnet.org et dessinent une carte mondiale. <b>Sans Internet</b>, WSJT-X garde ses décodages dans un journal (ALL_WSPR.TXT) : indicatif, locator, rapport signal/bruit, de quoi tracer sa propre carte.",
        "<b>Émettre</b> en WSPR demande une licence radioamateur ; 200 mW suffisent souvent pour être entendu sur un continent.",
    ])
    s += [CondPageBreak(60 * mm), H("Les balises NCDXF / IARU (projet IBP)")]
    s += [P("Dix-huit balises réparties sur la planète émettent à tour de rôle sur <b>cinq fréquences</b> : 14,100 · 18,110 · 21,150 · 24,930 · 28,200 MHz. "
            "Chaque balise parle <b>10 secondes</b> toutes les <b>3 minutes</b> : son indicatif en Morse à 22 mots par minute, puis <b>quatre traits</b> d'une seconde "
            "à 100 W, 10 W, 1 W et 0,1 W. Le nombre de traits entendus mesure la qualité de la propagation : les quatre, la bande est grande ouverte. "
            "D'une fréquence à la suivante, la même balise passe 10 secondes plus tard.")]
    s += [Tab([
        ["Ordre", "Indicatif", "Lieu", "Ordre", "Indicatif", "Lieu"],
        ["1", "4U1UN", "Nations unies (New York)", "10", "4S7B", "Sri Lanka"],
        ["2", "VE8AT", "Canada", "11", "ZS6DN", "Afrique du Sud"],
        ["3", "W6WX", "États-Unis", "12", "5Z4B", "Kenya"],
        ["4", "KH6RS", "Hawaï", "13", "4X6TU", "Israël"],
        ["5", "ZL6B", "Nouvelle-Zélande", "14", "OH2B", "Finlande"],
        ["6", "VK6RBP", "Australie", "15", "CS3B", "Madère"],
        ["7", "JA2IGY", "Japon", "16", "LU4AA", "Argentine"],
        ["8", "RR9O", "Russie", "17", "OA4B", "Pérou"],
        ["9", "VR2B", "Hong Kong (arrêtée)", "18", "YV5B", "Venezuela (arrêtée)"],
    ], [0.6, 1.0, 2.4, 0.6, 1.0, 2.4])]
    s += [P("4U1UN commence sur 14,100 MHz au début de chaque période de 3 minutes (00:00, 00:03…). Le tableau horaire complet est sur ncdxf.org.", st_cap)]
    s += [H("Autres balises à écouter")]
    s += Bul([
        "<b>Segments balises</b> du plan de bandes (fiche 11) : 28,190 - 28,225 MHz (10 m), 50,4 - 50,5 MHz (6 m), 144,400 - 144,491 MHz (2 m), 432,400 - 432,500 MHz (70 cm). Des balises en Morse y répètent leur indicatif et leur locator : en VHF, elles annoncent les ouvertures (tropo, sporadique E).",
        "<b>Reverse Beacon Network</b> : à l'inverse, des récepteurs automatiques (« skimmers ») décodent le Morse des stations et publient ce qu'ils entendent. Il faut Internet pour le consulter.",
        "<b>Sondeurs ionosphériques</b> : ils balaient toute la bande HF pour mesurer l'ionosphère (fiche 44).",
    ])
    s += [CondPageBreak(55 * mm), H("QRSS : le Morse qu'on lit à l'écran")]
    s += [Img("mod_qrss.jpg", width=FW, max_h=28 * mm, caption="QRSS en double fréquence (DFCW) sur dix minutes (simulation, fiche 6) : les points et les traits sont sur deux fréquences voisines, à quelques Hz.")]
    s += Bul([
        "Des balises de quelques <b>milliwatts</b> émettent du Morse <b>très lent</b> : un point dure 3 s (QRSS3) ou 10 s (QRSS10). Trop lent pour l'oreille, on le lit sur un waterfall réglé sur quelques Hz et plusieurs minutes.",
        "Variante <b>DFCW</b> : le point et le trait sont sur deux fréquences voisines, pour lire plus vite. D'autres dessinent leur indicatif en petite écriture (Hell lent).",
        "Où : sur 30 m, la fenêtre QRSS est juste sous les balises WSPR, vers 10,140 000 - 10,140 100 MHz ; d'autres fenêtres existent sur 40 et 20 m.",
        "Logiciels : Argo ou Spectrum Lab (Windows), ou n'importe quel waterfall réglable (fldigi, SDR++). Des « grabbers » publient sur Internet leurs captures toutes les dix minutes.",
    ])
    s += [Sp(3), H("Encadré · Calculer son locator (Maidenhead)"),
          P("Le locator résume une position en quelques caractères : WSPR, FT8, APRS et les concours l'utilisent. Il se découpe en <b>champ</b> (2 lettres A - R : 20° de longitude sur 10° de latitude), <b>carré</b> (2 chiffres : 2° sur 1°) et <b>sous-carré</b> (2 lettres a - x : 5 minutes sur 2,5 minutes, environ 6 × 4,6 km en France). Sans Internet, il se calcule à la main avec les coordonnées GPS (fiche 27).")]
    s += [Tab([
        ["Étape", "Longitude (première lettre de chaque paire)", "Latitude (seconde lettre de chaque paire)"],
        ["1. Décaler", "longitude + 180 (est positif, ouest négatif)", "latitude + 90 (nord positif, sud négatif)"],
        ["2. Champ", "diviser par 20 : partie entière = lettre (0 = A, 1 = B…)", "diviser par 10 : partie entière = lettre"],
        ["3. Carré", "reste ÷ 2 : partie entière = chiffre", "reste ÷ 1 : partie entière = chiffre"],
        ["4. Sous-carré", "nouveau reste × 12 : partie entière = lettre (0 = a)", "nouveau reste × 24 : partie entière = lettre"],
    ], [1.3, 3.4, 3.3]), Sp(2),
        Note("Exemple : Paris, 48,85° N et 2,35° E.", "Longitude 2,35 + 180 = 182,35 : 182,35 ÷ 20 = 9 (J), reste 2,35 ; 2,35 ÷ 2 = 1, reste 0,35 ; 0,35 × 12 = 4,2 (e). Latitude 48,85 + 90 = 138,85 : 138,85 ÷ 10 = 13 (N), reste 8,85 ; chiffre 8, reste 0,85 ; 0,85 × 24 = 20,4 (u). Locator : <b>JN18eu</b>. Les lettres et chiffres se lisent par paires : JN, 18, eu."), Sp(2),
        P("Repère : la France métropolitaine tient dans les champs IN, JN et un peu de JO ; la Corse est en JN41 et JN42. WSPR transmet 4 caractères (JN18), APRS et FT8 en utilisent 4 ou 6.", st_cap)]
    s += [Sp(2), P("Sources : wsprnet.org et WSJT-X (mode WSPR, fréquences par défaut) ; ncdxf.org (« Beacon schedule », projet IBP NCDXF / IARU), consultés le 6 novembre 2026.", st_cap)]
    s += [Sp(3)] + NotesBox(4, "Notes personnelles (bandes ouvertes, heures, balises entendues)")
    return s


def horaires():
    s = []
    s += Fiche("40", 6, "40", "Signaux horaires : l'heure exacte par radio",
               "Sans Internet ni GPS, l'heure UTC à la seconde arrive par les ondes longues et courtes", VP)
    s += [Note("En bref.",
               "Des stations officielles diffusent l'heure en continu, réglée sur des horloges atomiques. Elles servent à régler une montre, à dater un journal d'écoute, "
               "et surtout à caler l'ordinateur à la seconde pour le FT8 et le WSPR (fiches 30 et 31) quand il n'y a plus d'Internet. Les horloges « radio-pilotées » de la maison les reçoivent déjà.")]
    s += [Img("mod_dcf77.jpg", width=FW, max_h=34 * mm, caption="DCF77 sur le waterfall (simulation, fiche 6) : la porteuse baisse une fois par seconde, 0,1 s pour un bit 0, 0,2 s pour un bit 1.")]
    s += [H("Les stations")]
    s += [Tab([
        ["Station", "Fréquence", "Lieu", "Comment l'écouter"],
        ["ALS162", "162 kHz", "Allouis (France), 800 kW", "Porteuse continue ; l'heure est codée en modulation de phase, inaudible : il faut un décodeur. Arrêt de maintenance le mardi matin"],
        ["DCF77", "77,5 kHz", "Mainflingen (Allemagne)", "La porteuse baisse chaque seconde : « tic » audible en BLU ou CW avec un récepteur ondes longues"],
        ["MSF", "60 kHz", "Anthorn (Royaume-Uni)", "Porteuse coupée chaque seconde, code proche de DCF77"],
        ["WWV / WWVH", "2,5 · 5 · 10 · 15 MHz (WWV aussi 20 MHz)", "Fort Collins (États-Unis) / Kauai (Hawaï)", "AM : top chaque seconde, l'heure UTC annoncée en anglais chaque minute (voix d'homme WWV, de femme WWVH)"],
        ["CHU", "3,330 · 7,850 · 14,670 MHz", "Ottawa (Canada)", "AM : tops, heure annoncée en français et en anglais, code numérique en FSK"],
        ["RWM", "4,996 · 9,996 · 14,996 MHz", "Moscou (Russie)", "Tops en Morse, sans voix"],
        ["BPM", "5 · 10 · 15 MHz", "Pucheng (Chine)", "Tops et annonces, réception lointaine depuis l'Europe"],
    ], [1.2, 1.8, 1.9, 3.1])]
    s += [P("HBG (75 kHz, Suisse) s'est arrêté fin 2011. Les stations japonaises JJY (40 et 60 kHz) et américaine WWVB (60 kHz) ne s'entendent pas depuis la France. "
            "Portée des ondes longues : environ 1500 km (carte de la fiche 1).", st_cap)]
    s += [H("Lire le code de DCF77")]
    s += Bul([
        "Chaque seconde, la porteuse descend à 15 % de sa force : <b>0,1 s pour un 0</b>, <b>0,2 s pour un 1</b>.",
        "À la <b>59e seconde</b>, pas de baisse : le silence marque la minute qui commence.",
        "Les 59 bits donnent les minutes, les heures, le jour, le jour de la semaine, le mois et l'année, avec des bits de parité, en <b>heure légale allemande</b>, la même que la France (heure d'hiver ou d'été, signalée par un bit).",
        "Un petit module récepteur DCF77 (quelques euros) branché sur un Arduino ou un ESP32 donne l'heure sans aucun réseau (chapitre 10).",
    ])
    s += [H("Écoute avec ce que tu as")]
    s += Bul([
        "<b>Ondes courtes (WWV, CHU, RWM)</b> : UV-K1 avec le Si4732 (fiche K05) ou tout récepteur ondes courtes, en AM. Essaie 10 et 15 MHz le jour, 5 et 7,850 MHz la nuit.",
        "<b>Ondes longues</b> : le Si4732 descend jusqu'à environ 150 kHz, il reçoit donc ALS162 mais pas DCF77 ni MSF. Pour 60 et 77,5 kHz : une clé SDR en échantillonnage direct (fiche 3), une boucle ou un fil long, ou le module DCF77.",
        "<b>Régler l'horloge à la main</b> : écoute le top de la minute (WWV, CHU) ou le silence de la 59e seconde (DCF77), et ajuste l'heure du PC ou du téléphone à la seconde. Pour le FT8, ±1 s suffit.",
        "Le décalage du trajet est faible : environ 20 ms pour 6000 km, sans importance pour le FT8.",
    ])
    s += [Sp(2), P("Sources : BIPM, « Time signals » (rapport annuel 2025) ; British Astronomical Association, liste des signaux horaires ; article Wikipédia « ALS162 time signal ». Consultés le 6 novembre 2026.", st_cap)]
    return s


def radars():
    s = []
    s += Fiche("44", 6, "44", "Radars, sondeurs et parasites",
               "Les signaux qui ne portent pas de message : les reconnaître, et trouver d'où vient le bruit", VP)
    s += [Note("En bref.",
               "Une bonne partie de ce qu'on voit sur le waterfall n'est pas un message : radars militaires, sondeurs de l'ionosphère, et surtout <b>parasites de la maison</b>. "
               "Les reconnaître évite de chercher un décodeur qui n'existe pas, et permet souvent de retrouver puis de supprimer la source du bruit.")]
    s += [Img("mod_oth.jpg", width=FW, max_h=30 * mm, caption="Radar transhorizon (simulation, fiche 6) : un bloc large et strié, qui revient des dizaines de fois par seconde.")]
    s += [H("Radars et sondeurs en ondes courtes")]
    s += [Tab([
        ["Signal", "Sur le waterfall", "À l'oreille", "À savoir"],
        ["Radar transhorizon (OTH)", "Bloc de 10 à plus de 160 kHz, strié, parfois qui se déplace", "Claquement régulier de « pic-vert », souffle haché",
         "Radars militaires qui voient au-delà de l'horizon par l'ionosphère, surtout en Russie et en Chine ; ils débordent souvent sur le 40 m et les bandes voisines"],
        ["Sondeur ionosphérique (chirp)", "Une diagonale qui traverse toute la bande, parfois doublée par ses échos", "Un « ffuit » bref qui passe",
         "Mesure la hauteur et la densité de l'ionosphère ; les ionogrammes publiés aident à prévoir la propagation"],
        ["Intrus divers", "Traits ou blocs dans une bande radioamateur", "Morse lent, données, radio étrangère",
         "Balises de filets de pêche, liaisons militaires, radiodiffusion hors bande : l'IARU les recense"],
        ["Stations de nombres", "Porteuse AM ou BLU, ou Morse, à heure fixe", "Une voix qui lit des groupes de chiffres, parfois une petite musique avant",
         "Messages chiffrés à des agents, connus depuis la guerre froide ; on peut les écouter, mais pas les déchiffrer. Le site Priyom en tient la liste"],
    ], [1.6, 2.1, 1.7, 2.6])]
    s += [P("Les radioamateurs signalent ces intrus au système de surveillance de l'IARU (<b>IARUMS</b>), qui publie un bulletin mensuel ; en France, la demande passe par le REF. Ne jamais tenter de « répondre » à un radar : il n'écoute pas.", st_cap)]
    s += [CondPageBreak(60 * mm), H("Curiosités et signaux militaires des ondes courtes")]
    s += [Tab([
        ["Signal", "Où (USB ou AM)", "Ce qu'on voit et entend", "À savoir"],
        ["UVB-76, « The Buzzer »", "4625 kHz, jour et nuit", "Un bourdonnement grave d'environ 1 s, environ 25 fois par minute ; de temps en temps une voix lit un message en russe",
         "Station militaire russe connue depuis les années 1970 ; personne n'en a publié le rôle exact"],
        ["« The Pip »", "5448 kHz le jour, 3756 kHz la nuit (à vérifier)", "Des bips courts et rapides, sans fin", "Même famille que le Buzzer, rares messages vocaux"],
        ["« Squeaky Wheel »", "5473 kHz le jour, 3828 kHz la nuit (à vérifier)", "Un motif de deux tonalités qui « grince », répété en boucle", "Même famille ; le motif change parfois"],
        ["Balises à une lettre", "Fréquences fixes entre 3 et 17 MHz (par exemple 4558, 5154, 7039, 10 872, 13 528 et 16 332 kHz), en CW", "Une seule lettre en Morse (S, D, P, C…), répétée sans arrêt", "Réseau de balises de la marine russe ; une lettre par station"],
        ["CODAR (radars des courants marins)", "Bandes réservées entre 4 et 45 MHz (vers 4,5 · 5,3 · 13,5 · 16,1 · 24,5 MHz…)", "Des balayages en dents de scie qui reviennent une ou deux fois par seconde ; un « chouf-chouf » régulier",
         "Radars côtiers qui mesurent les courants de surface ; ils couvrent souvent plusieurs dizaines de kHz"],
        ["STANAG 4285", "Ondes courtes, fréquences militaires", "Un bloc plein d'environ 3 kHz, centré sur 1800 Hz ; un « brrr » continu", "Modem de l'OTAN (8-PSK à 2400 bauds) ; le contenu est chiffré"],
        ["Link-11", "Ondes courtes, marines militaires", "Seize tonalités en même temps : un peigne de quatorze raies de 935 à 2365 Hz, plus deux raies à l'écart, à 605 et 2915 Hz ; un ronflement musical", "Liaison de données entre navires (TADIL-A), 75 trames par seconde"],
    ], [1.6, 1.9, 2.4, 2.1])]
    s += [P("Ces signaux s'écoutent librement, mais on ne les décode pas (ou leur contenu est chiffré). Les listes à jour (fréquences, horaires) sont tenues par des sites d'amateurs comme Priyom et le Signal Identification Wiki. Tous sont simulés en fiche 6.", st_cap)]
    s += [CondPageBreak(70 * mm), H("Les parasites de la maison")]
    s += [Img("mod_parasites.jpg", width=FW, max_h=30 * mm, caption="Alimentation à découpage (simulation, fiche 6) : un peigne de raies régulières qui dérivent ensemble.")]
    s += [Tab([
        ["Source", "Signe sur le waterfall", "À l'oreille", "Remède"],
        ["Alimentation à découpage (chargeur, box, PC, écran)", "Peigne de raies régulières, souvent tous les 20 à 200 kHz, qui dérive", "Ronflement, grésillement, sifflements",
         "Tores de ferrite sur les câbles (fiche 58), l'éloigner, la remplacer"],
        ["Ampoule ou bandeau LED", "Bosses larges en HF et VHF", "Grésillement quand la lumière est allumée", "Changer d'ampoule, essayer un autre modèle"],
        ["CPL (Ethernet par le secteur)", "Bruit plat de 2 à 30 MHz, parfois avec des trous sur les bandes radioamateur", "« Chhhh » fort et continu", "Débrancher, préférer le Wi-Fi ou un câble"],
        ["Onduleur solaire", "Bruit large et peigne, le jour seulement", "Grésillement qui suit le soleil", "Ferrites, signaler à l'installateur"],
        ["Clôture électrique", "Trait vertical fin, une fois par seconde", "« Tac » régulier", "Isolateurs ou fils abîmés à réparer"],
        ["Moteur à balais (perceuse, aspirateur)", "Bruit large tant que le moteur tourne", "Crépitement", "Condensateur d'antiparasitage, ferrite"],
        ["Téléphone GSM (2G) près d'un haut-parleur, d'un ampli ou de la radio", "Dans le son : des raies régulières tous les 217 Hz (la trame TDMA du GSM), en salves", "« Dit-dit-didit-dit » bourdonnant, surtout quand un appel ou un SMS arrive",
         "Éloigner le téléphone d'un mètre, ferrite sur le câble audio ; ce n'est pas la radio qui reçoit, c'est l'audio qui redresse l'émission"],
    ], [1.9, 2.2, 1.7, 2.2])]
    s += [H("Trouver la source : la méthode")]
    s += Bul([
        "<b>1. Écoute sur piles.</b> Une radio portative en AM, sur une fréquence libre en PO ou en ondes courtes, ou l'UV-K1 avec NOISE FIND (fiche K16). Note l'heure : un bruit qui suit le soleil, la nuit ou le chauffage donne déjà un indice.",
        "<b>2. Coupe le disjoncteur général</b> en écoutant toujours sur piles. Si le bruit disparaît, il vient de chez toi ; s'il reste, il vient du voisinage.",
        "<b>3. Chez toi</b> : remets les disjoncteurs un par un, puis débranche les appareils un par un sur le circuit coupable.",
        "<b>4. Dehors</b> : marche avec la radio portative, le bruit monte en approchant. Une antenne directive (boucle, Yagi) ou Sig Finder (fiche 45) donne la direction.",
        "<b>5. Si la source n'est pas chez toi</b> : en parler poliment au voisin, un tore de ferrite suffit souvent. En France, l'ANFR (Agence nationale des fréquences) reçoit les plaintes en brouillage.",
    ])
    s += [Sp(2), P("Sources : ARRL News et bulletins IARUMS de la région 1 (radars transhorizon, intrus) ; expérience courante des radioamateurs pour les parasites. Consultés le 6 novembre 2026.", st_cap)]
    s += [Sp(3)] + NotesBox(3, "Notes personnelles (bruits repérés, sources trouvées)")
    return s
