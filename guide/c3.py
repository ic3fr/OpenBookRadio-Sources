# -*- coding: utf-8 -*-
from lib import *


def story():
    s = []
    # ------------------------------------------------------------------ FICHE 14
    s += Fiche("14", 2, "14", "Aviation et météo aéronautique", "Écoute de l'air : bandes, trafic, ATIS, VOLMET, METAR, militaire, ballons et sondes", "valeurs de mémoire")
    s += [H("Les bandes à connaître"), Tab([
        ["Plage", "Mode", "Usage"],
        ["118,000 - 136,975 MHz", "AM", "Aviation civile : tours, approches, centres, ATIS"],
        ["138 - 144 MHz", "AM / FM", "Militaire dans plusieurs pays (selon les États)"],
        ["225,000 - 399,975 MHz", "AM", "Aviation militaire (OTAN)"],
        ["400,15 - 406,0 MHz", "FM étroite (GFSK)", "Radiosondes météo (fiche 22)"],
        ["406,0 - 406,1 MHz", "BPSK", "Balises de détresse (fiche 29)"],
        ["1090 MHz", "Impulsions", "ADS-B : positions des avions, SDR requis (fiche 15)"],
    ], [2, 1.4, 4.6]), Sp(3),
        P("<b>Urgences aviation</b> : fréquences 121,500 et 243,000 MHz, recherche et sauvetage : fiche 28. Les codes transpondeur <b>7700</b> (urgence), <b>7600</b> (panne radio) et <b>7500</b> (détournement) sont visibles en ADS-B (fiche 15).")]
    s += [H("Trafic civil (répartition indicative, à vérifier dans l'AIP)"), Tab([
        ["Plage", "Usage typique"],
        ["118,0 - 121,4 MHz", "Tours de contrôle et approches"],
        ["121,6 - 121,975 MHz", "Sol : roulage, clairances au départ"],
        ["122,0 - 123,65 MHz", "Auto-information, planeurs, ULM, air-air. 123,450 MHz : air-air, officiel en zone océanique et isolée, très utilisé ailleurs"],
        ["124 - 136 MHz", "Approches et centres en route (Reims, Brest, Paris, Bordeaux, Marseille) : les avions en croisière"],
        ["131,5 - 131,9 MHz", "ACARS (fiche 16)"],
        ["136,7 - 136,975 MHz", "VDL Mode 2, données (fiche 16)"],
    ], [2, 6])]
    s += Bul([
        "<b>Indicatifs</b> : AFR (Air France), RYR (Ryanair), EZY (easyJet), DLH (Lufthansa). Langues : anglais et français.",
        "<b>Pas de 8,33 kHz</b> : depuis 2018, beaucoup de canaux ont ce pas. Le nom du canal n'est pas la fréquence exacte : règle l'UV-K1 au plus proche (pas de 6,25 kHz), méthode ci-dessous.",
        "<b>Portée</b> : ligne de vue seulement. Un avion à 10 000 m s'entend jusqu'à ~400 km ; au sol, seulement les aéroports proches.",
    ])
    s += [H("Météo à l'écoute : ATIS, VOLMET et tour"), Tab([
        ["Service", "Contenu", "Où"],
        ["ATIS", "Météo et infos d'un aérodrome en boucle : piste en service, vent, visibilité, nuages, température, QNH. Identifié par une lettre (Alpha, Bravo...).", "VHF 118 - 137 MHz, AM, une fréquence par aérodrome"],
        ["VOLMET", "Messages METAR (observations) et parfois TAF (prévisions) d'une liste d'aéroports, lus en continu.", "HF en USB (longue portée) ou VHF selon les pays"],
        ["Tour / approche", "Messages météo donnés aux équipages (vent, QNH).", "VHF AM, local"],
    ], [1.2, 4.6, 2.4]), Sp(3),
        Tab([["VOLMET HF (kHz, USB)", "Fréquences", "Zone"],
             ["Shannon VOLMET (Irlande)", "3413 · 5505 · 8957 · 13264", "Europe, Atlantique Nord"],
             ["Tokyo VOLMET (Japon)", "8828 (à vérifier)", "Asie, Pacifique Nord"], ["Hong Kong VOLMET", "8828 (à vérifier)", "Asie du Sud-Est"], ["Auckland VOLMET (Nouvelle-Zélande)", "8828 (à vérifier)", "Pacifique Sud"]], [2.4, 3, 2.6]),
        Sp(2), P("Fréquences VOLMET de mémoire, à vérifier. Les basses passent surtout la nuit, les hautes le jour. Pour les ATIS et le VOLMET VHF en France, voir l'AIP (SIA).", st_cap)]
    s += [H("Lire un METAR (exemple fictif)"), Code("METAR LFPG 081930Z 24012KT 9999 FEW040 BKN090 18/12 Q1015 NOSIG"), Sp(3), Tab([
        ["Élément", "Sens"],
        ["LFPG", "Aéroport, code OACI (Paris-Charles de Gaulle)"],
        ["081930Z", "Jour 08, 19h30 UTC (Z = heure UTC)"],
        ["24012KT", "Vent de provenance 240°, 12 nœuds (G25 = rafales à 25 kt ; VRB = variable)"],
        ["9999", "Visibilité de 10 km ou plus (en mètres). CAVOK = bonne visibilité, pas de nuage bas"],
        ["FEW040 BKN090", "Nuages épars à 4000 ft, fragmentés à 9000 ft (hauteur en centaines de pieds)"],
        ["18/12", "Température 18 °C, point de rosée 12 °C"],
        ["Q1015", "Pression QNH 1015 hPa"],
        ["NOSIG", "Pas de changement significatif attendu dans les 2 h"],
    ], [1.6, 6.4]), Sp(4)]
    s += [KeepTogether([Tab([["Nuages", "Couverture"], ["FEW", "1 à 2 huitièmes"], ["SCT", "3 à 4 huitièmes"], ["BKN", "5 à 7 huitièmes"], ["OVC", "8 huitièmes (couvert)"]], [1, 2]),]), Sp(3),
          Tab([["Code", "Phénomène"], ["RA / DZ", "Pluie / bruine"], ["SN", "Neige"], ["FG / BR", "Brouillard / brume"], ["TS / SH", "Orage / averse"]], [1, 2]),
          Sp(3),
          P("Intensité : « - » faible, « + » fort (ex. +RA = forte pluie). TAF : prévision sur 9 à 30 h, avec BECMG (évolution), TEMPO (temporaire), PROB30 / PROB40 (probabilité). Codes Q aéronautiques : QNH, QFE, QFU, QDM, QDR (fiche 51).")]
    s += [H("Militaire")]
    s += Bul([
        "Bande UHF 225 - 400 MHz en AM : exercices, patrouilles, ravitaillement en vol, bases aériennes. Les fréquences sont publiées dans l'AIP militaire et dans des bases d'amateurs d'écoute.",
        "<b>Écoute partielle</b> : beaucoup d'échanges utilisent le saut de fréquence (HAVE QUICK) ou le chiffrement : on entend des salves, un souffle ou rien.",
        "243,000 MHz reste la veille d'urgence militaire : programme-la en mémoire avec 121,500 MHz.",
    ])
    s += [H("Montgolfières, ballons et sondes"), Tab([
        ["Type", "Fréquence / bande", "Remarque"],
        ["Montgolfière (équipe au sol)", "PMR446 : 446,0 - 446,2 MHz (FM) ; CB 27 MHz", "Usage courant, non officiel : écoute de l'équipe de récupération (fiche 13)."],
        ["Montgolfière (en vol)", "VHF aviation 118 - 137 MHz, AM", "Quand l'engin est équipé d'une radio, sur la fréquence locale."],
        ["Radiosondes météo", "400,15 - 406,0 MHz", "Réception, modèles et suivi : fiche 22."],
        ["Ballons stratosphériques amateurs", "434 MHz (RTTY, LoRa) ; APRS 144,800 MHz ; WSPR 14,0956 MHz", "Suivi sur SondeHub Amateur (habhub est arrêté depuis 2022) (fiches 33 et 36)."],
    ], [2, 2.8, 3.2])]
    s += [H("Le pas de 8,33 kHz : du nom du canal à la fréquence réglée"),
          P("Depuis 2018, un canal de 25 kHz est découpé en trois canaux de 8,33 kHz. Les contrôleurs et les cartes donnent le <b>nom du canal</b> (6 chiffres, comme 124,835), qui n'est pas la fréquence réelle émise. Une radio qui ne règle que des pas de 25, 12,5 ou 6,25 kHz ne peut pas afficher ce nom : il faut le convertir."),
          Tab([
        ["Fin du nom (mod 25 kHz)", "Type de canal", "Fréquence réelle (porteuse)", "Exemples"],
        ["00, 25, 50, 75", "25 kHz", "le nom lui-même", "118,000 → 118,000 ; 121,500 → 121,500"],
        ["05, 30, 55, 80", "8,33 kHz", "bloc de 25 kHz, + 0 kHz", "118,005 → 118,000 ; 124,830 → 124,825"],
        ["10, 35, 60, 85", "8,33 kHz", "bloc de 25 kHz, + 8,333 kHz", "118,010 → 118,0083 ; 124,835 → 124,8333"],
        ["15, 40, 65, 90", "8,33 kHz", "bloc de 25 kHz, + 16,667 kHz", "118,015 → 118,0167 ; 124,840 → 124,8417"],
    ], [1.9, 1.3, 2.4, 2.4]), Sp(2),
          P("<b>Méthode</b> : 1) prends les deux derniers chiffres du nom ; 2) retire le reste de la division par 25 pour retrouver le début du bloc (35 donne 25 + 10) ; 3) ajoute 0, 8,333 ou 16,667 kHz selon le reste (5, 10 ou 15) ; 4) arrondis au pas de ta radio."),
          Note("Exemple : la tour de ton aérodrome est annoncée sur 124,835.",
               "Le reste est 10 : début de bloc 124,825, plus 8,333 kHz = <b>124,8333 MHz</b> réels. Ta radio ne propose pas cette valeur. Pas de 6,25 kHz : tu peux régler <b>124,83125</b> (écart 2,1 kHz, bonne écoute en AM). Pas de 12,5 kHz : <b>124,8375</b> (écart 4,2 kHz, à la limite mais audible). Pas de 25 kHz seulement : 124,825 (écart 8,3 kHz), le son est faible ou déformé. Programme de préférence une mémoire par canal avec le nom en étiquette."),
          Tab([
        ["Nom du canal", "Reste", "Réel (MHz)", "Pas 6,25 kHz", "Pas 12,5 kHz"],
        ["118,005", "5", "118,0000", "118,00000", "118,0000"],
        ["118,010", "10", "118,0083", "118,00625", "118,0125"],
        ["118,015", "15", "118,0167", "118,01875", "118,0125"],
        ["127,440", "15", "127,4417", "127,44375", "127,4375"],
    ], [1.6, 1.0, 1.7, 1.8, 1.9]), Sp(2),
          P("Réception seulement. Un canal voisin plus fort peut se mêler (récepteur AM large). Si ton firmware propose un pas de 8,33 kHz (à vérifier), saisis la valeur réelle.", st_cap)]
    s += [H("Réglages et conseils UV-K1 / UV-K5 V3")]
    s += Bul([
        "<b>Aviation</b> : mode AM (AIR), squelch bas, pas de 25 kHz (8,33 kHz sur les canaux récents). Programme en mémoire : 121,500 / 243,000 MHz, ton aéroport proche (tour, ATIS), un centre en route. Balaye 118 - 137 MHz : note la fréquence, l'heure et l'indicatif de chaque échange.",
        "<b>ATIS et VOLMET</b> : ATIS en AM sur la fréquence de l'aérodrome (portée de ligne de vue). VOLMET HF en USB avec le Si4732 (UV-K1 modifié) ; la voix est lue vite, en anglais : note l'aéroport, l'heure UTC, le vent et le QNH.",
        "<b>ADS-B et ACARS</b> : non décodables dans la radio, voir les fiches 15 et 16 (SDR).",
        "<b>N'émets jamais</b> sur les fréquences aéronautiques : cela met en danger les équipages. Pour préparer un vol, utilise les sources officielles (Météo-France Aéro, aviationweather.gov) : l'écoute radio n'est pas fiable pour la navigation.",
    ])

    # ------------------------------------------------------------------ FICHE 15
    s += Fiche("15", 2, "15", "ADS-B", "Positions des avions sur 1090 MHz : impulsions, trame, décodage, réception", "vérifié en ligne")
    s += [Note("En bref.",
               "L'ADS-B (Automatic Dependent Surveillance-Broadcast) est un système où chaque avion équipé diffuse automatiquement, en clair, son identité, sa position GNSS, son altitude et sa vitesse, environ une fois par seconde ou plus. "
               "Il utilise surtout 1090 MHz (« 1090ES », une extension du transpondeur Mode S). Aux États-Unis, l'aviation générale volant sous 18 000 ft peut aussi utiliser 978 MHz (UAT). "
               "L'équipement est obligatoire dans de nombreux espaces aériens : depuis le 1er janvier 2020 aux États-Unis, et en Europe depuis juin 2020 pour les avions de plus de 5,7 t ou volant à plus de 250 kt (à vérifier). Les messages ne sont ni chiffrés ni authentifiés : tout récepteur à portée peut les lire."),
          Sp(4), Kpi([("1090 MHz", "fréquence de l'ADS-B (1090ES)"), ("1 Mbit/s", "débit, modulation par position d'impulsion"), ("112 bits", "longueur d'une trame ADS-B"), ("24 bits", "adresse ICAO de l'avion")])]
    s += [H("Comment ça circule"), Img("p17_0.png", width=FW * 0.95),
          P("Le récepteur numérise la bande autour de 1090 MHz, détecte les préambules, démodule les impulsions et ne garde que les trames dont le CRC est valide. Le logiciel regroupe ensuite les messages par avion (adresse ICAO) et les publie sur une carte ou sur le réseau.")]
    s += [H("Installer et lancer"), Tab([
        ["Élément", "Détail"],
        ["Récepteur", "Clé RTL-SDR (fiche 3). Un filtre 1090 MHz et un amplificateur faible bruit près de l'antenne améliorent la portée (optionnels)"],
        ["Antenne", "Verticale quart d'onde (taille : fiche 1, ligne ADS-B). La placer haut, dégagée, avec un câble court"],
        ["Logiciels", "readsb ou dump1090 (dont la variante dump1090-fa) pour décoder, tar1090 pour la carte web"],
        ["Premier essai", "dump1090 --interactive --net : tableau des avions reçus. rtl_adsb affiche les trames brutes en hexadécimal"],
        ["Partager", "FlightAware, FlightRadar24, ADS-B Exchange, OpenSky ou airplanes.live acceptent les flux de récepteurs personnels"],
    ], [1.2, 6.8])]
    s += [H("Les impulsions"), Img("p18_0.png", width=FW * 0.95)]
    s += Bul([
        "Le <b>préambule</b> dure 8 microsecondes : quatre impulsions de 0,5 microseconde, à 0, 1, 3,5 et 4,5 microsecondes. Il permet de détecter un message et de se synchroniser.",
        "Chaque <b>bit</b> dure 1 microseconde : un 1 est une impulsion dans la première demi-microseconde, un 0 dans la seconde (modulation par position d'impulsion).",
        "Les trames ADS-B sont longues : 112 bits, soit 120 microsecondes avec le préambule. Les réponses Mode S courtes font 56 bits.",
    ])
    s += [H("La trame"), Img("p18_1.png", width=FW * 0.95),
          P("Pour une trame DF 17, le champ de 24 bits en fin de trame est un CRC (polynôme générateur 0xFFF409) : en divisant les 112 bits, le reste doit être nul. Une trame abîmée est rejetée. DF 17 désigne l'ADS-B émis par un transpondeur, DF 18 celui des équipements sans transpondeur ou relayé par TIS-B.")]
    s += [H("Types de messages (type code)"), Tab([
        ["Type code", "Contenu", "Détail"],
        ["1 à 4", "Identification", "Indicatif (8 caractères) et catégorie de l'avion"],
        ["5 à 8", "Position au sol", "Position, vitesse et route sur la piste ou les taxiways"],
        ["9 à 18", "Position en vol", "Altitude barométrique, latitude et longitude en CPR"],
        ["19", "Vitesse en vol", "Vitesse sol, route, vitesse verticale"],
        ["20 à 22", "Position en vol", "Hauteur GNSS, latitude et longitude en CPR"],
        ["28, 29, 31", "État de l'avion, consigne et état de la cible, état opérationnel", "Urgence, consignes, capacités de l'équipement"],
    ], [1, 3, 4])]
    s += [H("La position : le décodage CPR"), Img("p19_0.png", width=FW * 0.95)]
    s += Bul([
        "Latitude et longitude tiennent sur 17 bits chacune : c'est compact, mais ambigu. Le <b>CPR</b> (Compact Position Reporting) code la position dans une zone.",
        "L'avion alterne trames paires et impaires, qui utilisent 60 et 59 zones de latitude. En combinant une trame de chaque, le récepteur retrouve la zone.",
        "Avec une position de référence proche (récepteur ou précédente), une seule trame peut suffire.",
    ])
    s += [H("Un exemple décodé pas à pas"), Tab([
        ["Trame", "Contenu décodé"],
        ["8D4840D6202CC371C32CE0576098", "Identification : ICAO 4840D6, type code 4, indicatif KLM1023, CRC valide"],
        ["8D40621D58C382D690C8AC2863A7", "Position, trame paire : ICAO 40621D, altitude 38 000 ft, latitude CPR 93000, longitude CPR 51372"],
        ["8D40621D58C386435CC412692AD6", "Position, trame impaire : même avion, latitude CPR 74158, longitude CPR 50194"],
        ["paire + impaire", "Position : 52,2572° N, 3,9194° E (trame paire la plus récente)"],
        ["8D485020994409940838175B284F", "Vitesse : ICAO 485020, type code 19 : 159 kt, route 182,9°, vitesse verticale -832 ft/min"],
    ], [2.6, 5.4], bold_first=False), Sp(2),
        P("Altitude : code de 12 bits ; si le bit Q vaut 1, altitude = N × 25 - 1000 ft. Vitesse (sous-type 1) : composantes Est-Ouest et Nord-Sud, d'où la vitesse sol et la route. Valeurs vérifiées par un décodage complet de ces trames.", st_cap)]
    s += [H("Les autres messages Mode S"), Tab([
        ["DF", "Message", "Remarque"],
        ["17", "ADS-B (extended squitter)", "Diffusé spontanément par le transpondeur, 112 bits"],
        ["18", "ADS-B hors transpondeur, TIS-B", "Équipements qui ne répondent pas aux interrogations"],
        ["11", "Réponse de veille (all-call)", "Annonce la présence de l'avion aux radars et à l'anticollision"],
        ["4, 5", "Réponses d'altitude et d'identité", "Réponses à une interrogation radar, 56 bits"],
        ["20, 21", "Réponses Comm-B", "Données de bord renvoyées sur interrogation radar"],
        ["0, 16", "Anticollision (ACAS)", "Dialogue entre avions proches"],
    ], [0.8, 3, 4.2]), Sp(2),
        P("Les formats autres que DF 17 et 18 dépendent d'interrogations radar : un récepteur passif en capte surtout les réponses, pas toujours leur contexte.", st_cap)]
    s += [H("Portée et limites")]
    s += Bul([
        "<b>Portée optique</b> : environ 200 à 250 milles nautiques pour un avion en croisière avec une bonne antenne bien dégagée. Elle chute au ras des collines et des bâtiments.",
        "<b>Avions invisibles</b> : les appareils sans ADS-B Out (anciens, certains militaires) n'apparaissent pas ; certains réseaux les localisent par multilatération (MLAT).",
        "<b>Encombrement</b> : 1090 MHz est partagée avec les radars secondaires et l'anticollision ; en zone dense, des messages se chevauchent et se perdent.",
    ])
    s += [H("Dépannage"), Tab([
        ["Symptôme", "Pistes"],
        ["Aucun avion", "Antenne dehors et verticale, câble court, gain en automatique, vérifier que la clé est bien détectée"],
        ["Portée courte", "Monter l'antenne, ajouter un filtre 1090 MHz et un amplificateur faible bruit près de l'antenne"],
        ["Beaucoup de trames rejetées", "Gain trop fort (saturation) : réduire. Éloigner la clé de l'ordinateur avec une rallonge USB"],
        ["Positions fausses ou en retard", "Une seule trame de position reçue : attendre la paire, ou fournir une position de référence"],
    ], [2, 6])]
    s += [H("Pour aller plus loin")]
    s += Bul([
        "<b>mode-s.org</b> : livre en ligne sur le Mode S et l'ADS-B (formats de trames, décodage détaillé).",
        "<b>pyModeS</b> : bibliothèque Python pour décoder les trames Mode S et ADS-B.",
        "<b>tar1090</b> et <b>graphs1090</b> : carte web et statistiques de réception.",
    ])
    s += [Sp(3), Note("À savoir.", "Les messages ADS-B sont publics, mais ils restent sensibles : des programmes de protection de la vie privée existent (LADD aux États-Unis, adresse ICAO temporaire PIA) et certains pays restreignent ou surveillent les récepteurs ADS-B. "
                      "Renseigne-toi sur la législation locale. <b>N'émets jamais sur 1090 MHz</b> : cette fréquence sert à la sécurité aérienne (radars, anticollision), et diffuser de fausses positions est illégal et dangereux.")]

    # ------------------------------------------------------------------ FICHE 16
    s += Fiche("16", 2, "16", "ACARS", "Messages texte avions-sol en VHF : liaisons, modulation, trame, réception", "vérifié en ligne")
    s += [Note("En bref.",
               "L'ACARS est une messagerie texte numérique entre les avions et le sol, créée en 1978 par ARINC. Elle sert surtout aux compagnies aériennes (opérations, maintenance, météo) et, via des applications dédiées, aux services de contrôle. "
               "Ce n'est pas la voix pilote/ATC : ce sont de courts messages automatiques ou saisis par l'équipage, transportés par plusieurs types de liaisons radio."),
          Sp(4), Kpi([("1978", "année de création"), ("2400 bit/s", "débit de l'ACARS VHF classique"), ("131,550 MHz", "fréquence VHF mondiale"), ("~220 car.", "texte max. par bloc")])]
    s += [H("Comment ça circule"), Img("p21_0.png", width=FW * 0.95),
          P("L'équipement de bord (unité de gestion ACARS) choisit la liaison disponible. Les stations sol ou le satellite transmettent au fournisseur de service de données (DSP, par ex. SITA ou ARINC), qui route le message vers la compagnie ou l'organisme concerné.")]
    s += [H("Les liaisons utilisées"), Tab([
        ["Liaison", "Bande", "Débit", "Usage"],
        ["VHF (ACARS classique)", "129 - 132 MHz", "2400 bit/s (AM, MSK)", "Zones continentales, le plus répandu"],
        ["VDL Mode 2", "136,7 - 136,975 MHz", "31,5 kbit/s (D8PSK)", "Remplace progressivement la VHF classique"],
        ["HFDL (HF)", "2 - 22 MHz", "300 à 1800 bit/s", "Océans et zones polaires, hors portée VHF"],
        ["Satellite", "Inmarsat ~1545 MHz ; Iridium ~1616 - 1626 MHz", "variable", "Couverture mondiale"],
    ], [1.6, 2.4, 1.6, 2.4])]
    s += [H("Fréquences VHF classiques"), Tab([
        ["Zone", "Fréquences"],
        ["Monde (commune)", "131,550 MHz"],
        ["Europe", "131,725 / 131,525 / 131,825 MHz"],
        ["États-Unis", "129,125 / 130,025 / 130,425 / 130,450 MHz"],
    ], [2, 6]), Sp(2),
        P("Canaux de 25 kHz, modulation d'amplitude (AM). Les fréquences varient selon les régions et évoluent avec le temps : vérifier les attributions locales avant de programmer un récepteur.", st_cap)]
    s += [H("La modulation : MSK sur sous-porteuse"), Img("p22_0.png", width=FW * 0.95)]
    s += Bul([
        "Les bits modulent une sous-porteuse audio (tons de 1200 et 2400 Hz), transmise en AM sur la porteuse VHF.",
        "Un bit à 1 correspond à 1200 Hz (une demi-période par bit), un bit à 0 à 2400 Hz (une période entière).",
        "La phase reste continue aux changements de bit : c'est ce qui définit la MSK et limite l'étalement spectral.",
    ])
    s += [H("La trame"), Img("p22_1.png", width=FW * 0.95),
          P("Le préambule sert à la synchronisation du récepteur. L'immatriculation identifie l'avion, le label (2 caractères) indique le type de message, et le CRC-16 permet de détecter les erreurs de transmission.")]
    s += [H("Ce que contiennent les messages"), P("Les événements <b>OOOI</b> rythment un vol et sont envoyés automatiquement : OUT (départ de la porte), OFF (décollage), ON (atterrissage), IN (arrivée à la porte)."),
          Sp(2)]
    s += Bul([
        "Météo (demandes et rapports), positions et heures estimées d'arrivée (ETA)",
        "Clairances de départ (PDC) et messages liés au contrôle aérien",
        "Données moteurs et maintenance, rapports d'anomalies",
        "Texte libre entre l'équipage et la compagnie",
    ])
    s += [Tab([
        ["Label", "Signification usuelle"],
        ["Q0", "Test de liaison (link test)"],
        ["SQ", "Identification de la station sol (squitter)"],
        ["H1", "Messages de données (rapports, applications ATC selon le contexte)"],
        ["5Z", "Message défini par la compagnie"],
    ], [1, 7]), Sp(2), P("Liste non exhaustive : l'usage varie selon les compagnies.", st_cap)]
    s += [H("Les décoder"), Tab([
        ["Besoin", "Détail"],
        ["Récepteur", "Clé RTL-SDR (ou autre SDR couvrant 130 MHz), fiche 3"],
        ["Antenne", "Quart d'onde VHF (taille : fiche 1, ligne ACARS)"],
        ["acarsdec", "Décodeur ACARS VHF classique (ligne de commande)"],
        ["dumpvdl2", "Décodeur VDL Mode 2"],
        ["JAERO", "Décodeur ACARS par satellite (Inmarsat)"],
        ["acarshub", "Interface web pour visualiser et archiver les messages reçus"],
        ["airframes.io", "Site communautaire qui agrège les messages reçus par des volontaires"],
    ], [1.4, 6.6]), Sp(3),
        Note("Légalité.", "La simple réception de ces signaux est en général tolérée, mais la divulgation du contenu des messages peut être encadrée (secret des correspondances). Les règles varient selon les pays : renseigne-toi sur la législation locale avant de publier ou de partager ce que tu décodes.")]

    # ------------------------------------------------------------------ FICHE 18
    import cdata3
    s += cdata3.hfdl()
    s += Fiche("18", 2, "18", "ILS et VOR", "Radionavigation en VHF : atterrissage ILS (localizer, glide, DDM, marqueurs) et radiophare VOR", "vérifié en ligne")
    s += [Note("En bref.",
               "L'ILS est un système d'atterrissage aux instruments : il guide l'avion avec précision, latéralement (localizer) et verticalement (glide), jusqu'à la piste, même sans visibilité. "
               "Le principe repose sur deux faisceaux radio modulés en amplitude par deux tons, 90 Hz et 150 Hz. L'avion mesure la différence de profondeur de modulation (DDM) entre ces deux tons : elle est nulle sur l'axe et change de signe de part et d'autre. "
               "Le pilote, ou le pilote automatique, corrige pour ramener l'aiguille au centre. Le système est normalisé par l'OACI (annexe 10)."),
          Sp(4), Kpi([("108 - 112 MHz", "localizer (VHF)"), ("329 - 335 MHz", "glide (UHF)"), ("90 / 150 Hz", "les deux tons de modulation"), ("3°", "pente nominale")])]
    s += [H("Vue d'ensemble"), Img("p24_0.png", width=FW * 0.8),
          P("Les deux faisceaux sont rayonnés depuis le sol. Le localizer matérialise l'axe de piste, le glide matérialise la pente de descente. Vus depuis l'avion en approche, le 90 Hz domine à gauche (ou au-dessus), le 150 Hz à droite (ou en dessous).")]
    s += [H("Les composants"), Tab([
        ["Élément", "Rôle", "À retenir"],
        ["Localizer (LOC)", "Guidage latéral, axe de piste", "VHF, 108,10 à 111,95 MHz. Antenne au bout de la piste"],
        ["Glide (GS)", "Guidage vertical, pente", "UHF, 329,15 à 335,00 MHz. Antenne près du seuil, décalée de l'axe"],
        ["Marqueurs", "Repères de distance au seuil", "75 MHz. De moins en moins utilisés"],
        ["DME", "Distance à la piste", "Fréquence appariée à celle du LOC, remplace souvent les marqueurs"],
        ["Balisage d'approche", "Passage au guidage visuel", "Lumières alignées sur l'axe, avant le seuil"],
        ["Moniteurs", "Surveillance en continu", "Basculent sur l'émetteur de secours ou coupent l'émission si le signal sort des tolérances"],
    ], [1.6, 2.4, 4])]
    s += [H("Le principe : deux tons")]
    s += Bul([
        "La profondeur de modulation de chaque ton varie avec la position de l'avion dans le faisceau.",
        "Sur l'axe, les deux tons ont la même profondeur : la DDM est nulle. Sur le côté, l'un des tons prend le dessus.",
        "Le récepteur sépare les deux tons par filtrage, mesure leurs amplitudes et en déduit la déviation.",
    ])
    s += [Img("p25_0.png", width=FW * 0.95, caption="Ce que reçoit l'avion : porteuse VHF modulée en amplitude par 90 Hz et 150 Hz."), Sp(2)]
    s += [H("La DDM en fonction de l'écart"), Img("p25_1.png", width=FW * 0.95),
          P("Près de l'axe, la DDM croît linéairement avec l'écart : c'est ce qui donne un guidage proportionnel. Au-delà de la pleine échelle, elle continue d'augmenter lentement, ce qui garde le sens de la correction jusqu'aux grands écarts.")]
    s += [H("Lecture dans le cockpit"), Tab([
        ["Situation de l'avion", "Ton dominant", "Aiguille", "Correction"],
        ["À gauche de l'axe", "90 Hz", "Aiguille de cap à droite", "Corriger vers la droite"],
        ["À droite de l'axe", "150 Hz", "Aiguille de cap à gauche", "Corriger vers la gauche"],
        ["Au-dessus de la pente", "90 Hz", "Aiguille de pente en bas", "Descendre"],
        ["Sous la pente", "150 Hz", "Aiguille de pente en haut", "Monter ou réduire la descente"],
    ], [2, 1.2, 2.4, 2.4]), Sp(2),
        P("L'aiguille indique où se trouve la trajectoire à suivre : elle « va vers l'axe ». Voler vers l'aiguille ramène l'avion sur le faisceau.", st_cap)]
    s += [H("La radio en chiffres"), Tab([
        ["", "Localizer", "Glide"],
        ["Bande", "108,10 à 111,95 MHz (VHF)", "329,15 à 335,00 MHz (UHF)"],
        ["Canaux", "40 canaux. Le chiffre des 100 kHz est impair (108,10, 108,15, 108,30...)", "Fréquence appariée à chaque fréquence du localizer"],
        ["Modulation", "AM, 90 Hz et 150 Hz, 20 % chacun sur l'axe", "AM, 90 Hz et 150 Hz, 40 % chacun sur l'axe"],
        ["Ton dominant", "90 Hz à gauche, 150 Hz à droite (vu de l'approche)", "90 Hz au-dessus, 150 Hz en dessous"],
        ["Pleine échelle", "DDM 0,155 (secteur de cap d'environ 5°, réglable de 3° à 6°)", "DDM 0,175 (environ ±0,7° autour de la pente)"],
        ["Couverture", "±10° jusqu'à 25 NM, ±35° jusqu'à 17 NM", "±8° jusqu'à 10 NM, de 0,45 à 1,75 fois l'angle de pente"],
        ["Identification", "Code Morse de 2 ou 3 lettres, précédé de « I », tonalité de 1020 Hz", "Pas d'identification propre"],
        ["Polarisation", "Horizontale", "Horizontale"],
    ], [1.2, 3.4, 3.4]), Sp(2),
        P("Paires de fréquences : 108,10 MHz avec 334,70 MHz, 108,15 avec 334,55, 110,30 avec 335,00, 110,50 avec 329,60, 111,90 avec 331,10, 111,95 avec 330,95.", st_cap)]
    s += [H("Les marqueurs"), Tab([
        ["Marqueur", "Ton", "Voyant", "Position typique"],
        ["Extérieur (OM)", "400 Hz, tirets", "Bleu", "Environ 7 km du seuil"],
        ["Médian (MM)", "1300 Hz, points et tirets alternés", "Ambre", "Environ 1 km du seuil"],
        ["Intérieur (IM)", "3000 Hz, points", "Blanc", "Quelques centaines de mètres du seuil"],
    ], [1.6, 2.8, 1, 2.6]), Sp(2), P("Les positions varient selon les pistes et sont publiées dans les cartes d'approche.", st_cap)]
    s += [H("Les catégories d'approche"), Tab([
        ["Catégorie", "Hauteur de décision", "RVR (visibilité le long de la piste)"],
        ["CAT I", "60 m (200 ft) ou plus", "550 m ou plus (ou visibilité de 800 m)"],
        ["CAT II", "30 à 60 m (100 à 200 ft)", "300 m ou plus"],
        ["CAT IIIA", "Moins de 30 m, ou aucune", "Environ 200 m ou plus"],
        ["CAT IIIB", "Moins de 15 m, ou aucune", "50 à 200 m environ"],
        ["CAT IIIC", "Aucune", "Aucune (pas d'usage opérationnel courant)"],
    ], [1.2, 2.8, 4]), Sp(2),
        P("Valeurs indicatives (OACI et AESA), les règles exactes dépendent du pays et de l'exploitant. La catégorie réellement utilisable dépend à la fois de l'installation au sol, de l'équipement de l'avion et de la qualification de l'équipage.", st_cap)]
    s += [H("Pièges et limites")]
    s += Bul([
        "<b>Faux glides</b> : le glide rayonne aussi des lobes parasites au-dessus de la vraie pente (vers 6° et 9°). On intercepte donc le glide par en dessous.",
        "<b>Faisceau arrière</b> : le localizer rayonne aussi vers l'arrière, avec des indications inversées si on le suit sans précaution.",
        "<b>Zones critiques</b> : les véhicules et avions doivent rester derrière les points d'attente, car ils réfléchissent les faisceaux et les déforment.",
        "<b>Relief et obstacles</b> : les réflexions sur le sol ou les bâtiments créent des ondulations de l'axe ou de la pente.",
        "<b>Une seule trajectoire</b> : l'ILS impose une approche en ligne droite. Les approches GLS (GBAS) ou LPV (SBAS) sont des alternatives par satellite.",
    ])
    s += [H("Le VOR : le radiophare omnidirectionnel"),
          P("Le <b>VOR</b> (VHF Omnidirectional Range) est une balise au sol qui permet à un avion de connaître son <b>azimut</b> : l'angle sous lequel il voit la balise, compté de 0 à 360° depuis le nord magnétique (un <b>radial</b>). Deux ou trois VOR suffisent à se repérer sur une carte ; les routes aériennes se croisent souvent sur un VOR. Il vit dans la même bande que le localizer ILS.")]
    s += [Tab([
        ["", "VOR"],
        ["Bande", "108,00 à 117,95 MHz, canaux de 50 kHz. De 108 à 111,95 MHz, les dixièmes pairs (108,00, 108,20...) sont des VOR et les dixièmes impairs (108,10, 108,15...) des localizers ILS"],
        ["Principe", "La balise émet deux signaux de 30 Hz. Le signal de <b>référence</b> est le même dans toutes les directions (sous-porteuse de 9960 Hz modulée en fréquence à 30 Hz). Le signal <b>variable</b> tourne avec le diagramme d'antenne : son déphasage par rapport à la référence est égal à l'azimut de l'avion"],
        ["Modulation", "AM ; porteuse + 30 Hz variable + sous-porteuse 9960 Hz (FM, ±480 Hz) + identification Morse"],
        ["Identification", "Code Morse de 2 ou 3 lettres, tonalité de 1020 Hz, répété toutes les 30 s environ ; sur certaines balises, une voix en plus"],
        ["Polarisation", "Horizontale"],
        ["Portée", "Vue directe : jusqu'à 200 NM environ (370 km) à haute altitude, beaucoup moins à basse altitude ou au sol"],
        ["Variante", "Le <b>DVOR</b> (VOR Doppler) donne le même résultat avec un effet Doppler : plus précis, c'est le type des installations récentes. Côté récepteur, rien ne change"],
        ["Compagnon", "Le <b>DME</b> mesure la distance à la balise (UHF, 962 à 1213 MHz) : sa fréquence est appariée à celle du VOR"],
    ], [1.2, 6.8]), Sp(2),
        P("En Europe, le nombre de VOR est réduit peu à peu au profit du GNSS (fiche 27) : un réseau minimal est conservé en secours.", st_cap)]
    s += [H("Écouter un VOR")]
    s += Bul([
        "<b>Récepteur</b> : clé RTL-SDR en AM, ou UV-K1 en AM si la plage du firmware descend à 108 MHz (vérifie).",
        "<b>Antenne</b> : dipôle horizontal d'environ 1,25 m pour 113 MHz (taille dans la fiche 1, ligne « ILS : localizer »).",
        "<b>Ce qu'on entend</b> : le Morse d'identification à 1020 Hz, parfois une voix. Les 30 Hz et le 9960 Hz ne s'entendent pas (le premier est trop grave, le second est filtré) ; ils se voient dans une analyse FFT de l'audio.",
        "<b>Ce qu'on retire</b> : l'identification permet de reconnaître la balise (les lettres figurent sur les cartes aéronautiques) et donc d'estimer ta distance à un aéroport ou à une route aérienne.",
    ])
    s += [H("La balise NDB : le plus ancien radiophare")]
    s += [P("Le <b>NDB</b> (Non-Directional Beacon, radiophare non directionnel) émet une porteuse en ondes longues et moyennes, dans toutes les directions. "
            "Dans l'avion, le radiocompas (<b>ADF</b>) tourne son antenne cadre vers la balise et indique simplement « elle est par là ». Beaucoup ont fermé, mais il en reste des centaines en Europe, "
            "et chercher les plus lointaines est un loisir à part entière (le « NDB DX »).")]
    s += [Tab([
        ["Point", "Détail"],
        ["Fréquences", "190 à 535 kHz en général (en Europe surtout 255 à 526,5 kHz) ; quelques-unes au-dessus de 1600 kHz près des côtes"],
        ["Signal", "Porteuse continue ; identification de 2 ou 3 lettres en Morse, par une tonalité de 400 ou 1020 Hz modulée en AM (classe A2A), répétée toutes les 10 à 30 s"],
        ["Sur le waterfall", "Un trait fixe (la porteuse) avec, de chaque côté, deux petits traits qui s'allument au rythme du Morse, à ±400 ou ±1020 Hz"],
        ["Écouter", "AM, ou BLU / CW un peu à côté de la porteuse pour entendre le Morse en bip ; UV-K1 avec le Si4732 (fiche K05, ondes longues), clé SDR en échantillonnage direct (fiche 3), boucle ou fil long"],
        ["Identifier", "Les lettres et la fréquence se retrouvent dans les listes en ligne (par exemple rxdx.org, à vérifier) et sur les cartes aéronautiques"],
    ], [1.4, 6.6]), Sp(2),
        P("Portée : de 50 à plusieurs centaines de kilomètres, bien plus la nuit en hiver, quand l'onde de ciel revient (fiche 1).", st_cap)]
    s += [H("Recevoir et observer l'ILS"), Tab([
        ["Besoin", "Détail"],
        ["Récepteur", "Clé RTL-SDR, en mode AM (fiche 3)"],
        ["Antenne", "Dipôle horizontal (polarisation horizontale) : tailles dans la fiche 1, lignes ILS (deux brins égaux à la moitié de la longueur donnée)"],
        ["Logiciels", "SDR++, SDR# ou GQRX pour écouter, Audacity ou un script Python (FFT) pour mesurer"],
        ["Ce qu'on entend", "Le code Morse d'identification (1020 Hz) du localizer"],
        ["Ce qu'on mesure", "Dans le spectre audio, deux raies à 90 Hz et 150 Hz. Leur rapport d'amplitude varie avec la position dans le faisceau"],
    ], [1.4, 6.6]), Sp(2),
        P("La réception n'est possible qu'à proximité d'un aéroport et surtout dans l'axe d'approche : le localizer rayonne vers l'avant de la piste et peu sur les côtés. Le glide est encore plus directif.", st_cap),
        Sp(3), Note("À savoir.", "L'ILS est une aide à la navigation critique pour la sécurité. Ne l'utilise jamais pour naviguer et <b>n'émets jamais sur ces fréquences</b> : une interférence peut mettre des vies en danger et est lourdement sanctionnée.")]
    return s
