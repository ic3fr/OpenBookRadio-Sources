# -*- coding: utf-8 -*-
from lib import *


def story():
    s = []
    # ------------------------------------------------------------------ FICHE 11
    s += Fiche("11", 1, "11", "Bandes radioamateur", "Attributions (IARU région 1 / France), sous-bandes, modes et fréquences repères", "valeurs de mémoire")
    # --- Carte des régions IARU (avant le tableau de la fiche 11)
    s += [P("Le monde radioamateur est découpé en <b>trois régions</b>, celles de l'UIT (Union internationale des télécommunications) : "
            "l'IARU y a une organisation par région. Les attributions de fréquences, les sous-bandes et certaines habitudes changent "
            "d'une région à l'autre : les tableaux de la fiche 11 et de la fiche 12 sont ceux de la <b>région 1</b> (Europe, France). "
            "Les bandes des régions 2 et 3 sont après la fiche 12."),
          Sp(3), Img("iaru_regions.png", max_h=58 * mm, caption="Les trois régions IARU / UIT. Carte simplifiée : les contours sont approximatifs ; les traits pointillés sont les lignes A, B et C qui définissent les régions."),
          H("Les trois régions"), Tab([
        ["Région", "Zone couverte", "Exemples", "À retenir"],
        ["<b>1</b>", "Europe, Afrique, Moyen-Orient à l'ouest du golfe Persique (Irak compris), Russie et ex-URSS, Turquie, Mongolie", "France métropolitaine, Allemagne, Royaume-Uni, Maroc, Arabie saoudite, Russie", "Ligne A à l'est (40° E puis 60° E), ligne B à l'ouest (10° O puis 20° O). L'Iran est exclu."],
        ["<b>2</b>", "Amériques, Groenland et une partie du Pacifique oriental", "États-Unis, Canada, Mexique, Brésil, Argentine, Hawaï, Antilles françaises, Guyane", "Seule région avec les bandes 1,25 m (222 MHz) et 33 cm (902 MHz)."],
        ["<b>3</b>", "Asie à l'est de la ligne A (Iran compris) et Océanie", "Japon, Chine, Inde, Corée, Australie, Nouvelle-Zélande, Nouvelle-Calédonie, Polynésie française", "Allocations proches de la région 1 en HF, plus larges en VHF (2 m : 144 - 148 MHz)."],
    ], [0.6, 2.6, 2.6, 2.6]),
        H("Ce qui change le plus d'une région à l'autre"), Tab([
        ["Bande", "Région 1", "Région 2", "Région 3"],
        ["160 m", "1810 - 2000 kHz", "1800 - 2000 kHz", "1800 - 2000 kHz"],
        ["80 m", "3500 - 3800 kHz", "3500 - 4000 kHz", "3500 - 3900 kHz"],
        ["40 m", "7000 - 7200 kHz", "7000 - 7300 kHz", "7000 - 7200 kHz"],
        ["6 m", "50 - 52 MHz en général (50 - 54 MHz dans certains pays)", "50 - 54 MHz", "50 - 54 MHz"],
        ["2 m", "144 - 146 MHz", "144 - 148 MHz", "144 - 148 MHz"],
        ["1,25 m", "pas attribuée en général", "220 - 225 MHz (222 - 225 aux États-Unis)", "pas attribuée en général"],
        ["70 cm", "430 - 440 MHz", "420 - 450 MHz", "430 - 440 MHz (plus large dans certains pays)"],
        ["33 cm", "pas attribuée en général", "902 - 928 MHz", "pas attribuée en général"],
        ["Autres HF (30, 20, 17, 15, 12, 10 m)", "identiques", "identiques", "identiques"],
    ], [1.2, 2, 2, 2]), Sp(3)]
    s += Bul([
        "<b>Dans quelle région suis-je ?</b> Une île ou un territoire suit sa position, pas son pays : la France métropolitaine est en région 1, "
        "mais la Guadeloupe, la Martinique, la Guyane et Saint-Pierre-et-Miquelon sont en région 2, et la Nouvelle-Calédonie, la Polynésie française et Wallis-et-Futuna en région 3. "
        "La Réunion et Mayotte sont en région 1.",
        "<b>Pour écouter</b> : tu entends les stations de toutes les régions en HF. En VHF et UHF, les fréquences du pays où tu es suffisent ; ce sont les repères de ta région qui comptent.",
        "<b>Pour émettre</b> : seule l'attribution de ton pays et de ta licence compte (fiche R01). Le plan de bandes IARU est une recommandation d'usage, pas une loi.",
    ])
    s += [PageBreak()]

    hdr = ["Bande", "Plage", "Segments usuels", "Fréquences repères", "Mode / remarque"]
    fr = [0.8, 1.3, 3.2, 2.2, 1.9]
    s += [Tab([hdr,
        ["<b>LF, MF et HF</b>", "", "", "", ""],
        ["2200 m", "135,7 - 137,8 kHz", "CW et modes lents (WSPR, QRSS)", "136,000 kHz (WSPR)", "Secondaire, puissance limitée"],
        ["630 m", "472 - 479 kHz", "CW et modes lents", "474,2 kHz (WSPR, dial)", "Secondaire, puissance limitée"],
        ["160 m", "1810 - 2000 kHz", "CW 1810-1838 · numérique 1838-1843 · phonie 1843-2000", "—", "LSB. Bande de nuit, bruit atmosphérique"],
        ["80 m", "3500 - 3800 kHz", "CW 3500-3570 · numérique 3570-3600 · phonie 3600-3800", "3580 (RTTY) · 3730 (SSTV)", "LSB. Nuit et régional"],
        ["60 m", "5351,5 - 5366,5 kHz", "CW, numérique et phonie sur la plage étroite", "—", "USB. Secondaire, puissance limitée"],
        ["40 m", "7000 - 7200 kHz", "CW 7000-7040 · numérique 7040-7060 · phonie 7060-7200", "7110 (secours) · 7171 (SSTV)", "LSB. Jour et nuit"],
        ["30 m", "10 100 - 10 150 kHz", "CW 10 100-10 130 · numérique 10 130-10 150", "—", "Pas de phonie. Puissance réduite"],
        ["20 m", "14 000 - 14 350 kHz", "CW 14 000-14 070 · numérique 14 070-14 099 · balises IBP 14 100 · phonie 14 101-14 350", "14 080 (RTTY) · 14 230 (SSTV) · 14 300 (secours)", "USB. La plus active en DX"],
        ["17 m", "18 068 - 18 168 kHz", "CW 18 068-18 095 · numérique 18 095-18 109 · phonie 18 111-18 168", "—", "USB. Bande WARC"],
        ["15 m", "21 000 - 21 450 kHz", "CW 21 000-21 070 · numérique 21 070-21 149 · phonie 21 151-21 450", "21 340 (SSTV)", "USB. Selon le cycle solaire"],
        ["12 m", "24 890 - 24 990 kHz", "CW 24 890-24 915 · numérique 24 915-24 929 · phonie 24 931-24 990", "—", "USB. Bande WARC"],
        ["10 m", "28,000 - 29,700 MHz", "CW 28,000-28,070 · numérique 28,070-28,190 · balises 28,190-28,225 · phonie 28,225-29,100 · FM simplex 29,100-29,200 · satellites 29,300-29,510 · relais 29,520-29,700", "28,680 (SSTV) · 29,600 (appel FM)", "USB ; FM au-dessus de 29,1 MHz"],
        ["<b>VHF, UHF et micro-ondes</b>", "", "", "", ""],
        ["6 m", "50 - 52 MHz (France : 50,2 - 51,2 MHz, à vérifier)", "CW 50,0-50,1 · SSB 50,1-50,5 · balises 50,4-50,5 · numérique 50,3-50,4", "50,150 (appel SSB) · 51,510 (appel FM)", "Ouverte par la propagation sporadique en été"],
        ["2 m", "144 - 146 MHz", "CW 144,000-144,150 · SSB 144,150-144,400 · balises 144,400-144,491 · FM 145,200-145,5875 · relais 145,600-145,7875 · satellites 145,800-146,000", "144,300 (appel SSB) · 145,500 (appel FM) · 144,800 (APRS)", "FM, décalage -600 kHz. ISS : 145,800 (voix) et 145,825 (APRS)"],
        ["70 cm", "430 - 440 MHz", "SSB/CW 432,000-432,100 · balises 432,400-432,500 · FM 433,400-433,575 · relais et numérique 430-431,9 et 438-440 · satellites 435-438", "432,200 (appel SSB) · 433,500 (appel FM) · 433,775 (LoRa APRS)", "FM, relais décalés de -7,6 MHz (IARU région 1) ; une partie des relais français utilise +9,4 MHz. Aussi DMR, D-STAR, Fusion"],
        ["23 cm", "1240 - 1300 MHz", "Relais, ATV, satellites, EME", "1296,200 MHz (appel SSB)", "FM, numérique, TV amateur"],
        ["13 cm", "2300 - 2450 MHz", "Liaisons, ATV, EME", "2320,200 MHz (appel SSB)", "Partage avec le Wi-Fi 2,4 GHz"],
        ["5 cm", "5650 - 5850 MHz", "Liaisons, ATV, satellites", "5760,200 MHz (appel SSB)", "Partage avec le Wi-Fi 5 GHz"],
        ["3 cm", "10 - 10,5 GHz", "Liaisons, EME, balises", "10 368,200 MHz (appel SSB)", "Le plus pratiqué des micro-ondes"],
        ["24 GHz et plus", "24 - 24,25 · 47 - 47,2 · 76 - 81 · 122,25 - 123 GHz", "Liaisons expérimentales", "24 048,200 MHz (appel SSB)", "Matériel spécialisé"],
    ], fr, hl_rows=(1, 14), spans=(1, 14), zebra=False)]
    s += [H("Fréquences repères pour les modes numériques (kHz, USB sauf indication)"), Tab([
        ["Mode", "160 m", "80 m", "40 m", "30 m", "20 m", "17 m", "15 m", "12 m", "10 m", "6 m"],
        ["FT8", "1840", "3573", "7074", "10 136", "14 074", "18 100", "21 074", "24 915", "28 074", "50 313"],
        ["FT4", "-", "3575", "7047,5", "10 140", "14 080", "18 104", "21 140", "24 919", "28 180", "50 318"],
        ["QRP CW", "1836", "3560", "7030", "10 116", "14 060", "18 086", "21 060", "24 906", "28 060", "50 096"],
        ["QRP BLU (R1)", "1843", "3690", "7090", "-", "14 285", "18 130", "21 285", "24 950", "28 365", "50 185"],
        ["WSPR", "1836,6", "3568,6", "7038,6", "10 138,7", "14 095,6", "18 104,6", "21 094,6", "24 924,6", "28 124,6", "50 293 (R2, R3)"],
        ["JS8", "1842", "3578", "7078", "10 130", "14 078", "18 104", "21 078", "24 922", "28 078", "50 318"],
        ["PSK31", "1838,15", "3580,15", "7035,15", "10 140,15", "14 070,15", "18 100,15", "21 080,15", "24 920,15", "28 120,15", "-"],
    ], [0.8] + [1] * 10), Sp(3),
        P("Fréquences du dial en USB : des centres d'activité, pas des canaux réservés ; écoute autour. QRP = faible puissance (environ 5 W). CW QRP : centres d'activité du plan de bandes IARU région 1 (QRP ARCI, surtout en Amérique du Nord : 1810, 10 106 et 18 096 kHz). Hors région 1 : BLU QRP 3985, 7285, 21 385 et 28 385 kHz (région 2), PSK31 vers 7080 kHz (région 2). WSPR : le signal est 1400 à 1600 Hz au-dessus du dial ; FT8 : la plupart des stations entre 200 et 3000 Hz au-dessus.", st_cap),
        P("<b>En 2 m</b> (à l'écoute avec l'UV-K en USB) : CW QRP 144,060 · BLU QRP 144,285 · FT4 144,170 · FT8 144,174 · JS8 144,178 · WSPR 144,489 MHz. "
          "Sources : qrpedia.com, « QRP Frequencies » (2026), plan de bandes IARU région 1 (CW QRP de 160 à 10 m), QRP ARCI et le Flying Pigs QRP Club (6 m, 2 m, BLU), les listes par défaut de WSJT-X (FT8, FT4, WSPR) et de JS8Call (JS8), et la liste IARU publiée par l'ARAC (PSK31).", st_cap)]
    s += [H("Usages, appels et conventions")]
    s += Bul([
        "<b>Bande latérale</b> : LSB sous 10 MHz (160, 80, 40 m), USB à partir de 10 MHz. Exception : 60 m en USB.",
        "<b>Appels</b> : « CQ » appel général ; « QRZ ? » qui m'appelle ; réseaux de secours sur 3760 et 7110 kHz (région 1) et 14 300 kHz (monde).",
        "<b>Indicatifs, rapports RST, abréviations CW et code Q</b> : fiche 51. Modes numériques : fiche 30.",
        "<b>Puissance</b> : selon la classe de licence et la bande, avec des limites plus basses en secondaire (2200 m, 630 m, 60 m). À vérifier dans la décision ARCEP.",
        "<b>Émission</b> : elle exige un indicatif (examen ANFR). Pour écouter, l'UV-K1 couvre le VHF/UHF en FM et la HF avec son Si4732 (fiche K05).",
    ])
    s += [Sp(3), H("Encadré · Les relais radioamateurs"),
          P("Un relais est une station automatique placée sur un point haut. Il reçoit sur une fréquence d'<b>entrée</b> et réémet en même temps sur une fréquence de <b>sortie</b> : deux portatifs qui ne s'entendent pas, séparés par une colline, se parlent à travers lui sur 50 km ou plus. L'écart entre les deux fréquences s'appelle le <b>décalage</b> (shift).")]
    s += [Tab([
        ["Bande", "Sorties (région 1)", "Entrée"],
        ["10 m", "29,620 - 29,680 MHz", "100 kHz plus bas"],
        ["6 m", "51,810 - 51,990 MHz", "600 kHz plus bas"],
        ["2 m", "145,600 - 145,7875 MHz", "600 kHz plus bas (145,000 - 145,1875)"],
        ["70 cm", "438,650 - 439,425 MHz ; en France 430,000 - 430,375 MHz", "7,6 MHz plus bas ; en France 9,4 MHz plus haut"],
    ], [1.0, 3.6, 3.4]), Sp(2)]
    s += Bul([
        "<b>Écouter</b> : règle simplement la radio sur la <b>sortie</b>, en FM étroite : tu entends tout le monde, puisque le relais réémet chaque station. L'écoute ne demande aucun réglage de décalage.",
        "<b>Écouter l'entrée</b> (fonction « reverse » de la radio) : tu n'entends que les stations assez proches pour être reçues en direct. C'est le moyen de savoir si un correspondant est à portée sans le relais.",
        "<b>Ce que tu entends</b> : un indicatif en morse ou en voix toutes les dix minutes environ, un petit bip de fin de passage (courtoisie), et une coupure si quelqu'un parle trop longtemps (minuterie).",
        "<b>Ouverture</b> : beaucoup de relais ne réémettent que si l'entrée porte un sous-ton CTCSS (fiche 10) ou, sur les anciens, un ton de 1750 Hz. Certains sont reliés entre eux ou à Internet (EchoLink) ; les relais numériques (DMR, C4FM, D-STAR) sont à la fiche 47.",
        "<b>Émettre</b> sur un relais exige un indicatif : décalage et sous-ton se programment alors dans CHIRP (fiche 7). Les listes de relais sont publiées par les associations nationales (en France, le REF).",
    ])

    # ------------------------------------------------------------------ FICHE 12
    s += Fiche("12", 1, "12", "Bandes broadcast", "Radio et télévision : fréquences, modulation et écoute (région 1 / Europe)", "valeurs de mémoire")
    s += [H("Radio AM (HF et en dessous)"), Tab([
        ["Bande", "Plage", "Modulation / format", "Pas", "Remarques"],
        ["Grandes ondes (GO / LW)", "148,5 - 283,5 kHz (Europe : 153 - 279 kHz)", "AM, DRM", "9 kHz", "Portée de plusieurs centaines de km. De nombreux émetteurs ont été arrêtés."],
        ["Petites ondes (PO / MW)", "526,5 - 1606,5 kHz (région 1 : 531 - 1602 kHz)", "AM, DRM, HD Radio (Amériques)", "9 kHz (10 kHz aux Amériques)", "Onde de sol de jour, onde de ciel la nuit."],
        ["Ondes courtes (OC / SW)", "2,3 - 26,1 MHz (14 bandes ci-dessous)", "AM, DRM, BLU en utilitaire", "5 kHz", "Diffusion internationale, selon la propagation."],
    ], [1.4, 2.2, 1.8, 1.2, 3])]
    s += [H("Ondes courtes : les bandes de radiodiffusion (kHz)"), Tab([
        ["Bande", "Plage", "Format", "Meilleure période", "Remarques"],
        ["120 m", "2300 - 2495", "AM", "Tropicale", "Surtout régions tropicales"],
        ["90 m", "3200 - 3400", "AM", "Tropicale", "Surtout régions tropicales"],
        ["75 m", "3900 - 4000", "AM", "Nuit", "Europe, nuit et régional"],
        ["60 m", "4750 - 5060", "AM", "Tropicale / nuit", "Stations régionales"],
        ["49 m", "5900 - 6200", "AM, DRM", "Nuit", "La plus active en soirée"],
        ["41 m", "7200 - 7450", "AM, DRM", "Jour et nuit", "Juste au-dessus de la bande 40 m radioamateur (7000-7200) en région 1 ; partagée avec 7200-7300 en région 2"],
        ["31 m", "9400 - 9900", "AM, DRM", "Jour et nuit", "Bande la plus utilisée"],
        ["25 m", "11 600 - 12 100", "AM, DRM", "Jour", "Bonne portée en journée"],
        ["22 m", "13 570 - 13 870", "AM, DRM", "Jour", ""],
        ["19 m", "15 100 - 15 800", "AM, DRM", "Jour", "Selon le cycle solaire"],
        ["16 m", "17 480 - 17 900", "AM, DRM", "Jour", "Selon le cycle solaire"],
        ["15 m", "18 900 - 19 020", "AM, DRM", "Jour", "Bande étroite"],
        ["13 m", "21 450 - 21 850", "AM, DRM", "Jour", "Selon le cycle solaire"],
        ["11 m", "25 670 - 26 100", "AM, DRM", "Jour", "Peu utilisée"],
    ], [0.8, 1.6, 1.2, 1.4, 3.4])]
    s += [H("Radio FM, numérique et TV"), Tab([
        ["Bande", "Plage", "Modulation / format", "Pas / canal", "Remarques"],
        ["FM (bande II)", "87,5 - 108 MHz", "FM large (WFM), +/-75 kHz", "100 kHz (grille européenne)", "Stéréo : pilote 19 kHz ; RDS : sous-porteuse 57 kHz ; préaccentuation 50 μs."],
        ["VOR / ILS (aviation)", "108 - 118 MHz", "AM (VOR : 30 Hz)", "50 kHz", "Radionavigation, pas de la radio publique : VOR (radiophare omnidirectionnel) et ILS (fiche 18)."],
        ["DAB / DAB+ (bande III)", "174 - 240 MHz (blocs 5A à 13F)", "OFDM, COFDM", "1,536 MHz par bloc", "5A : 174,928 MHz ; 13F : 239,200 MHz."],
        ["TNT (UHF)", "470 - 694 MHz (France)", "DVB-T / DVB-T2 selon les multiplex, MPEG-4 (H.264)", "8 MHz par canal", "Bande 700 MHz libérée en 2019 pour la téléphonie mobile."],
        ["TV historique VHF", "47 - 68 · 174 - 230 MHz", "Analogique (arrêtée en France en 2011)", "7 / 8 MHz", "Les bandes sont maintenant réaffectées."],
        ["TV par satellite (Ku)", "10,7 - 12,75 GHz", "DVB-S2, QPSK / 8PSK", "Transpondeurs de 33 à 36 MHz (débit typique 27,5 Msym/s)", "Oscillateur local 9,75 / 10,6 GHz ; Astra 19,2 E, Hotbird 13 E."],
        ["TV par satellite (C)", "3,4 - 4,2 GHz", "DVB-S, FM analogique", "36 MHz", "Antennes plus grandes, résistant mieux à la pluie."],
    ], [1.5, 1.8, 2, 1.5, 3])]
    s += [H("Signaux horaires (indicatif)"), Tab([
        ["Station", "Fréquence", "Modulation / format", "Remarques"],
        ["WWV / WWVH", "2,5 · 5 · 10 · 15 MHz (WWV aussi 20 MHz)", "AM, annonces vocales", "Heure UTC, secondes et tons de service."],
        ["ALS162 (France, Allouis)", "162 kHz", "Modulation de phase, code horaire", "Signal horaire français (ex-France Inter grandes ondes), utilisé par des horloges et des automates."],
        ["DCF77 (Allemagne)", "77,5 kHz", "AM, code horaire BCD", "Utilisé par les horloges radio-pilotées en Europe."],
        ["MSF (Royaume-Uni)", "60 kHz", "AM, code horaire", "Également WWVB (États-Unis) sur 60 kHz."],
    ], [1.5, 2, 2, 3.5])]
    s += [H("Écoute avec l'UV-K1")]
    s += Bul([
        "<b>FM (87,5 - 108 MHz)</b> : reçue par le Si4732 comme par la partie VHF, en FM large. Le RDS (nom de la station, titre) n'est lisible que si le firmware le décode.",
        "<b>GO, PO, OC</b> : le Si4732 couvre 0,15 - 30 MHz en AM (bande passante 2 à 6 kHz) et en BLU avec correctif. La BLU sert aux utilitaires et radioamateurs, l'AM à la radiodiffusion.",
        "<b>Pas d'accord</b> : en PO, les canaux sont espacés de 9 kHz en Europe ; en OC, de 5 kHz. Règle le pas du firmware en conséquence.",
        "<b>DRM, DAB et TNT</b> sont numériques : l'UV-K1 n'en tire que du bruit, il faut un SDR ou un récepteur dédié.",
        "<b>Conseils</b> : écoute les PO la nuit et les OC selon l'heure (49 m le soir, 25 et 19 m le jour). Les horaires et fréquences des diffuseurs changent selon les saisons (A et B) : consulte les programmes HFCC.",
    ])

    # ------------------------------------------------------------------ SUITE FICHES 11 ET 12 : RÉGIONS 2 ET 3
    s += [PageBreak(), Marker("12b", 1, "12", "Régions 2 et 3 : radioamateur et broadcast",
                              "Compléments des fiches 11 et 12 pour les Amériques (région 2) et l'Asie-Pacifique (région 3)", "valeurs de mémoire")]
    hdr = ["Bande", "Plage", "Segments usuels", "Fréquences repères", "Mode / remarque"]
    fr = [0.8, 1.3, 3.3, 2.1, 1.9]
    s += [H("Région 2 (Amériques) : bandes radioamateur"),
          P("D'après le plan de bandes IARU région 2 (2020). Les segments sont des recommandations ; les règles nationales (FCC aux États-Unis, ISED au Canada...) prévalent."),
          Tab([hdr,
        ["<b>HF</b>", "", "", "", ""],
        ["160 m", "1800 - 2000 kHz", "Numérique 1800-1810 · CW 1810-1840 · CW/phonie 1840-1850 · tous modes 1850-2000", "—", "LSB. AM permise (6 kHz max)"],
        ["80 m", "3500 - 4000 kHz", "CW 3500-3570 · CW/numérique 3570-3600 · tous modes 3600-4000", "3750 et 3985 (secours)", "LSB. Les bandes 80 et 75 m sont réunies"],
        ["60 m", "5351,5 - 5366,5 kHz", "CW/numérique 5351,5-5354 · tous modes 5354-5366", "—", "USB. Pas autorisée partout"],
        ["40 m", "7000 - 7300 kHz", "CW 7000-7040 · CW/numérique 7040-7050 · tous modes 7050-7300", "7060 (secours) · 7240 et 7275 (secours)", "LSB. 7200-7300 : amateurs en région 2 seulement"],
        ["30 m", "10 100 - 10 150 kHz", "CW 10 100-10 130 · CW/numérique 10 130-10 150", "—", "Pas de phonie"],
        ["20 m", "14 000 - 14 350 kHz", "CW 14 000-14 070 · CW/numérique 14 070-14 099 · balises IBP 14 099-14 101 · tous modes 14 101-14 350", "14 300 (secours mondial)", "USB"],
        ["17 m", "18 068 - 18 168 kHz", "CW 18 068-18 095 · CW/numérique 18 095-18 109 · IBP 18 109-18 111 · tous modes 18 111-18 168", "18 160 (secours)", "USB. Bande WARC"],
        ["15 m", "21 000 - 21 450 kHz", "CW 21 000-21 070 · CW/numérique 21 070-21 149 · IBP 21 149-21 151 · tous modes 21 151-21 450", "21 360 (secours)", "USB"],
        ["12 m", "24 890 - 24 990 kHz", "CW 24 890-24 915 · CW/numérique 24 915-24 929 · IBP 24 929-24 931 · tous modes 24 931-24 990", "—", "USB. Bande WARC"],
        ["10 m", "28,000 - 29,700 MHz", "CW 28,000-28,070 · CW/numérique 28,070-28,190 · balises 28,190-28,225 · tous modes 28,225-29,300 · satellites 29,300-29,510 · relais FM 29,520-29,700", "29,600 (appel FM)", "USB ; FM au-dessus de 29 MHz"],
        ["<b>VHF, UHF et micro-ondes</b>", "", "", "", ""],
        ["6 m", "50 - 54 MHz", "CW et balises 50,000-50,100 · CW/SSB 50,100-50,400 · tous modes 50,500-51,000 · relais FM 51,1-52,0 · tous modes 52,1-54,0", "50,110 (appel SSB) · 50,305 (activité)", "Plus large qu'en région 1"],
        ["2 m", "144 - 148 MHz", "CW/SSB 144,000-144,400 · balises 144,400-144,500 · relais FM 144,6-145,0 et 145,2-145,5 · tous modes 145,5-145,8 · satellites 145,800-146,000 · relais FM 146,0-148,0", "144,200 (appel SSB) · 144,300 · 144,390 (APRS, États-Unis) · 146,520 (appel FM)", "FM, décalage +/-600 kHz"],
        ["1,25 m", "220 - 225 MHz", "Tous modes 220-222 · signaux faibles 222,000-222,150 · relais FM 222,250-223,380 (entrée) et 223,850-225,000 (sortie)", "222,100 (appel SSB/CW)", "Région 2 seulement. Décalage 1,6 MHz"],
        ["70 cm", "420 - 450 MHz", "TV amateur 420-432 · signaux faibles 432,000-432,400 · balises 432,300-432,420 · satellites 435-438 · le reste en option locale", "432,100 (appel SSB/CW)", "Relais selon les plans nationaux (décalage souvent 5 MHz)"],
        ["33 cm", "902 - 928 MHz", "Signaux faibles 902,075-902,125 et 903,100-903,400 · relais FM 902,125-903,000 / 927,125-928,000 · multimédia large bande 909-927", "902,100 et 903,100 (appel)", "Région 2 seulement. Décalage 25 MHz"],
        ["23 cm", "1240 - 1300 MHz", "TV amateur · liaisons · relais FM 1270-1276 / 1282-1288 · signaux faibles 1295,8-1296,4 · balises 1296,2-1296,4", "1294,5 (appel FM) · 1296,100 (appel SSB)", "FM, numérique, TV amateur"],
    ], fr, hl_rows=(1, 12), spans=(1, 12), zebra=False),
          Sp(2),
          P("Les fréquences repères FT8, FT4 et WSPR sont presque les mêmes dans le monde entier (tableau de la fiche 11) ; exception notable : PSK31 sur 40 m se trouve vers 7070 kHz en régions 2 et 3.")]

    s += [PageBreak(), H("Région 3 (Asie-Pacifique) : bandes radioamateur"),
          P("D'après le plan de bandes IARU région 3 (révision 2, 2024). Les allocations varient beaucoup d'un pays à l'autre (Japon, Chine, Inde, Australie...) : vérifie la réglementation nationale."),
          Tab([hdr,
        ["<b>HF</b>", "", "", "", ""],
        ["160 m", "1800 - 2000 kHz", "CW 1800-1830 · CW/bande étroite 1830-1840 · tous modes 1840-2000", "1836,6 (WSPR) · 1840 (FT8)", "LSB"],
        ["80 m", "3500 - 3900 kHz", "CW 3500-3535 · CW/phonie/numérique 3535-3600 · tous modes 3600-3775 · DX 3775-3800 · tous modes 3800-3900", "3600 (secours) · 3690 (voix numérique) · 3573 (FT8)", "LSB"],
        ["60 m", "5351,5 - 5366,5 kHz", "CW/numérique 5351,5-5354 · tous modes 5354-5366 · signaux faibles 5366-5366,5", "—", "USB. Secondaire"],
        ["40 m", "7000 - 7200 kHz", "CW 7000-7030 · CW/bande étroite 7030-7040 · tous modes 7040-7200", "7110 (secours) · 7074 (FT8)", "LSB"],
        ["30 m", "10 100 - 10 150 kHz", "CW 10 110-10 130 · bande étroite numérique 10 130-10 150", "10 136 (FT8)", "Secondaire. Phonie permise dans certains pays"],
        ["20 m", "14 000 - 14 350 kHz", "CW 14 000-14 070 · CW/bande étroite 14 070-14 100 · balise IBP 14 100 · CW/phonie 14 112-14 350", "14 074 (FT8) · 14 300 (secours mondial)", "USB"],
        ["17 m", "18 068 - 18 168 kHz", "CW 18 068-18 095 · numérique 18 095-18 110 · balise 18 110 · CW/phonie 18 110-18 168", "18 160 (secours) · 18 100 (FT8)", "USB. Bande WARC"],
        ["15 m", "21 000 - 21 450 kHz", "CW 21 000-21 070 · bande étroite 21 070-21 150 · CW/phonie 21 150-21 450", "21 074 (FT8) · 21 360 (secours)", "USB. Montée satellite 21 125-21 450"],
        ["12 m", "24 890 - 24 990 kHz", "CW 24 890-24 915 · bande étroite 24 915-24 930 · CW/phonie 24 930-24 990", "24 915 (FT8)", "USB. Bande WARC"],
        ["10 m", "28,000 - 29,700 MHz", "CW 28,000-28,070 · CW/bande étroite 28,070-28,190 · balises 28,190-28,225 · tous modes 28,225-29,100 · large 29,100-29,300 · satellites 29,300-29,510 · relais FM 29,510-29,700", "28,074 (FT8) · 29,600 (appel FM)", "USB ; FM au-dessus de 29,1 MHz"],
        ["<b>VHF, UHF et micro-ondes</b>", "", "", "", ""],
        ["6 m", "50 - 54 MHz", "CW 50,000-50,100 (balises 50,020-50,080) · CW/SSB/numérique 50,100-50,500 · tous modes 50,5-54,0", "50,110 (DX) · 50,313 (FT8)", "Vérifie la réglementation nationale"],
        ["2 m", "144 - 148 MHz", "Numérique étroit/satellites 144,000-144,025 · signaux faibles 144,025-144,035 · tous modes 144,035-145,800 · satellites 145,800-146,000 · tous modes 146-148", "144,100 (appel DX) · 144,800 (APRS) · 145,825 (APRS satellite)", "FM. Le décalage dépend du pays"],
        ["70 cm", "430 - 440 MHz", "Tous modes 430-431,9 · signaux faibles 431,9-432,24 · tous modes 432,24-435 · satellites 435-438 · tous modes 438-440", "435 (début des satellites)", "Secondaire, partagé avec l'ISM"],
        ["23 cm", "1240 - 1300 MHz", "Tous modes 1240-1260 · satellites (montée) 1260-1270 · tous modes 1270-1296 · signaux faibles 1296-1297 · tous modes 1297-1300", "—", "Secondaire"],
    ], fr, hl_rows=(1, 12), spans=(1, 12), zebra=False),
          Sp(2),
          P("Les bandes 70 cm, 23 cm et 60 m sont en usage secondaire dans une grande partie de la région 3 : le droit de les utiliser varie beaucoup.")]

    s += [PageBreak(), H("Régions 2 et 3 : radio et télévision (broadcast)"),
          P("Les bandes d'ondes courtes de radiodiffusion sont les mêmes dans le monde entier (tableau de la fiche 12). Ce qui change : la gamme des ondes moyennes, le pas des canaux, la FM et la télévision."),
          Tab([
        ["Service", "Région 1 (rappel)", "Région 2 (Amériques)", "Région 3 (Asie-Pacifique)"],
        ["Grandes ondes", "148,5 - 283,5 kHz (Europe : 153 - 279)", "Pas de radiodiffusion (balises NDB aviation 190 - 535 kHz)", "Pas de radiodiffusion en général"],
        ["Ondes moyennes", "531 - 1602 kHz, pas de 9 kHz", "530 - 1700 kHz, pas de 10 kHz. AM et HD Radio (IBOC) aux États-Unis", "531 - 1602 kHz, pas de 9 kHz dans la plupart des pays (Australie : jusqu'à 1701 kHz)"],
        ["Ondes courtes", "Mêmes bandes (120 m à 11 m), pas de 5 kHz", "Mêmes bandes", "Mêmes bandes"],
        ["FM (bande II)", "87,5 - 108 MHz, pas de 100 kHz (200 kHz selon les pays)", "88 - 108 MHz, pas de 200 kHz : fréquences impaires de 87,9 à 107,9 MHz (États-Unis, Canada, Mexique). Brésil : 76 - 108 MHz (bande étendue depuis 2021)", "87,5 - 108 MHz en Australie et Nouvelle-Zélande ; Japon : 76 - 95 MHz"],
        ["Pré-accentuation FM", "50 µs", "75 µs (États-Unis, Canada, Brésil)", "50 µs au Japon, Chine, Inde, Australie ; 75 µs en Corée"],
        ["RDS", "RDS", "RBDS (version américaine, codes différents)", "RDS, mais pas au Japon"],
        ["Radio numérique", "DAB / DAB+, DRM", "HD Radio (États-Unis, Mexique), DRM", "DAB+ (Australie), DRM (Inde)"],
        ["Télévision", "DVB-T / DVB-T2, canaux de 7 et 8 MHz", "ATSC 1.0 / 3.0 (États-Unis, Canada, Mexique), ISDB-Tb (Brésil, Amérique du Sud), canaux de 6 MHz", "ISDB-T (Japon, Philippines), DTMB (Chine), DVB-T / DVB-T2 (Australie, Inde), ATSC (Corée)"],
    ], [1.4, 2, 3, 3]), Sp(3)]
    s += [H("Signaux horaires (régions 2 et 3)"), Tab([
        ["Station", "Fréquence", "Modulation / format", "Remarques"],
        ["WWV (Colorado) et WWVH (Hawaï)", "2,5 · 5 · 10 · 15 MHz (WWV aussi 20 MHz)", "AM, annonces vocales", "Déjà citées plus haut dans la fiche 12. Heure UTC."],
        ["WWVB (États-Unis)", "60 kHz", "Code horaire", "Horloges radio-pilotées d'Amérique du Nord."],
        ["CHU (Canada)", "3,330 · 7,850 · 14,670 MHz", "USB, annonces en français et en anglais", "Heure d'Ottawa, annonces en voix et signal FSK."],
        ["JJY (Japon)", "40 kHz et 60 kHz", "Code horaire", "Deux émetteurs : Fukushima (40 kHz) et Kyushu (60 kHz)."],
        ["BPC (Chine)", "68,5 kHz", "Code horaire", "Horloges radio-pilotées en Chine."],
        ["BPM (Chine)", "2,5 · 5 · 10 · 15 MHz", "AM, tons et annonces", "Heure UTC et heure de Chine."],
    ], [1.6, 1.8, 1.8, 3.4]), Sp(2)]
    s += [H("Écoute avec l'UV-K1 / UV-K5 V3 en région 2 ou 3")]
    s += Bul([
        "<b>Pas des canaux</b> : en Amérique, les ondes moyennes sont espacées de 10 kHz (9 kHz ailleurs). Règle le pas du firmware sur 10 kHz, sinon tu tombes entre deux stations.",
        "<b>FM</b> : en Amérique, les stations sont sur les fréquences impaires (88,1 - 88,3 - 88,5...) ; règle le pas sur 200 kHz si le firmware le propose. Au Japon, la bande 76 - 87,5 MHz n'est pas dans la plage FM habituelle : vérifie que le firmware l'accepte.",
        "<b>VHF-UHF amateur</b> : en région 2, les relais en 2 m ont un décalage de 600 kHz ; vérifie le décalage du relais, qui change selon le pays.",
        "<b>Numérique</b> : HD Radio, ATSC et ISDB sont numériques ; l'UV-K1 n'en tire que du bruit, il faut un SDR ou un récepteur dédié.",
    ])
    s += [Sp(2), Note("Sources.", "Plans de bandes IARU région 2 (2020) et région 3 (rév. 2, 2024) ; répartition des régions UIT. Les bandes de radiodiffusion et les signaux horaires sont des valeurs de mémoire, à vérifier pour le pays concerné.")]

    # ------------------------------------------------------------------ FICHE 13
    s += Fiche("13", 1, "13", "Radio libre : PMR446, CB, LPD433, LoRa", "Radio en usage libre en France : fréquences et écoute", "valeurs de mémoire")
    s += [H("Comparatif"), Tab([
        ["Service", "Fréquences", "Mode", "Puissance", "Portée"],
        ["PMR446", "446,00625 - 446,19375 MHz (16 canaux)", "FM étroite, ou numérique (dPMR / DMR Tier 1)", "0,5 W", "1 à 3 km"],
        ["CB 27 MHz", "26,965 - 27,405 MHz (40 canaux)", "AM, FM, BLU", "AM : 1 W de porteuse (4 W crête) ; FM : 4 W ; BLU : 12 W crête", "Quelques km, plus avec la propagation"],
        ["LPD433", "433,075 - 434,775 MHz (69 canaux)", "FM", "10 mW", "Moins de 1 km"],
        ["LoRa", "863 - 870 MHz (et 433 MHz)", "Étalement de spectre (chirp)", "~25 mW, 1 % d'émission", "Plusieurs km à dizaines de km"],
    ], [1, 2.4, 2.2, 1.6, 1.8]), Sp(3),
        P("PMR446, CB, LPD433 et LoRa sont d'usage libre en France : ni licence ni redevance, avec un matériel conforme à la réglementation (appareils homologués).")]
    s += [H("PMR446 : les 16 canaux (FM étroite, pas de 12,5 kHz)"), Tab([
        ["Canal 1", "Canal 2", "Canal 3", "Canal 4", "Canal 5", "Canal 6", "Canal 7", "Canal 8"],
        ["446,00625", "446,01875", "446,03125", "446,04375", "446,05625", "446,06875", "446,08125", "446,09375"],
        ["Canal 9", "Canal 10", "Canal 11", "Canal 12", "Canal 13", "Canal 14", "Canal 15", "Canal 16"],
        ["446,10625", "446,11875", "446,13125", "446,14375", "446,15625", "446,16875", "446,18125", "446,19375"],
    ], [1] * 8, bold_first=False, hl_rows=(2,), zebra=False)]
    s += Bul([
        "Les utilisateurs ajoutent des codes CTCSS ou DCS (sous-tons) : le squelch les masque, donc désactive-les pour tout entendre (fiches 2 et 10).",
        "Le numérique (dPMR, DMR) n'est pas décodé par l'UV-K1 : tu entends un « buzz » ou rien (fiche 47).",
    ])
    s += [H("CB 27 MHz : canaux repères"), Tab([
        ["Canal", "Fréquence", "Usage habituel"],
        ["1", "26,965 MHz", "Début de bande"],
        ["9", "27,065 MHz", "Canal d'urgence par convention (fiche 28). Veille non garantie."],
        ["19", "27,185 MHz", "Routiers et info trafic"],
        ["40", "27,405 MHz", "Fin de bande"],
    ], [0.6, 1.2, 4]), Sp(2),
        P("La BLU (USB/LSB) se pratique sur certains canaux hauts de la bande, avec de la longue distance quand la propagation s'ouvre (été, jour).")]
    s += [H("LPD433 et bande ISM 433 MHz")]
    s += Bul([
        "69 canaux de 25 kHz de 433,075 à 434,775 MHz, FM, 10 mW. Canal 1 : 433,075 MHz.",
        "La bande 433 MHz abrite aussi télécommandes, stations météo, sonnettes et capteurs : 433,920 MHz est la fréquence la plus courante. Ils émettent en OOK ou FSK, par courtes salves (fiche 23).",
        "La bande chevauche la bande radioamateur 70 cm (usage secondaire).",
    ])
    s += [H("LoRa : fréquences habituelles"), Tab([
        ["Usage", "Fréquence", "Paramètres courants"],
        ["LoRaWAN EU868", "868,1 / 868,3 / 868,5 MHz", "BW 125 kHz, SF7 à SF12"],
        ["Meshtastic (Europe 868)", "869,525 MHz", "LongFast : BW 250 kHz, SF11"],
        ["LoRaWAN EU433", "433,175 / 433,375 / 433,575 MHz", "BW 125 kHz"],
        ["LoRa APRS", "433,775 MHz", "BW 125 kHz, SF12 (indicatif radioamateur requis pour émettre)"],
    ], [1.6, 2.2, 3.2])]
    s += Bul([
        "LoRa module la fréquence en balayage rapide (« chirp ») : SF7 est rapide et courte portée, SF12 est lent et longue portée.",
        "<b>Détection seule</b> : l'UV-K1 n'entend au mieux qu'un souffle bref. Pour décoder, il faut un SDR ou un module LoRa (SX127x) configuré sur les mêmes réglages (SF, BW).",
    ])
    s += [H("Écoute avec l'UV-K1 / UV-K5 V3")]
    s += Bul([
        "<b>PMR446 et LPD433</b> : FM étroite, pas de 12,5 kHz (PMR) ou 25 kHz (LPD). Mets les canaux en mémoire et balaye.",
        "<b>CB</b> : 26,965 - 27,405 MHz en AM ou BLU avec le récepteur HF (Si4732, modification de l'UV-K1). La FM CB n'est reçue que si le firmware descend assez bas en VHF.",
        "Le PMR446 et la CB exigent des appareils homologués pour émettre.",
    ])
    return s
