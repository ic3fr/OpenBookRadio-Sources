# -*- coding: utf-8 -*-
from lib import *


def story():
    s = []
    # ------------------------------------------------------------------ FICHE 19
    s += Fiche("19", 3, "19", "AIS et ATIS", "Identification des navires par radio VHF : AIS et ATIS", "vérifié en ligne")
    s += [Note("En bref.",
               "L'AIS est un système d'identification et de localisation des navires par radio VHF. Chaque émetteur diffuse automatiquement, en clair, son identité, sa position, sa route et sa vitesse. "
               "Le but : éviter les collisions, aider les autorités à suivre le trafic et faciliter le sauvetage en mer. L'emport est rendu obligatoire par la convention SOLAS (OMI) pour les navires de commerce concernés depuis 2002, avec une mise en place progressive jusqu'en 2004."),
          Sp(4), Kpi([("2 canaux", "161,975 et 162,025 MHz"), ("9600 bit/s", "GMSK, canaux de 25 kHz"), ("2250", "créneaux par minute et par canal"), ("9 chiffres", "identifiant MMSI (fiche 20)")])]
    s += [H("Comment ça circule"), Img("p28_0.png", width=FW * 0.95),
          P("Il n'y a pas de destinataire : tous les émetteurs (navires, stations de base, bouées) diffusent et tous les récepteurs à portée décodent. Les stations côtières relaient les données vers les centres de trafic ; les satellites en orbite basse captent les mêmes signaux au-dessus des océans.")]
    s += [H("Les classes d'équipement"), Tab([
        ["Équipement", "Pour qui", "Puissance", "Accès", "Cadence d'émission"],
        ["Classe A", "Navires soumis à SOLAS : passagers, cargos de 300 GT et plus en international, 500 GT et plus sinon", "12,5 W", "SOTDMA", "2 s à 3 min selon vitesse et manœuvres"],
        ["Classe B (CS)", "Plaisance, pêche, petits navires", "2 W", "CSTDMA", "environ 30 s (3 min à l'arrêt)"],
        ["Classe B (SO)", "Idem, version plus performante", "5 W", "SOTDMA", "plus soutenue que le CS"],
    ], [1.2, 3.4, 0.9, 1, 2.2]), Sp(2),
        P("Cadence de la classe A : environ 3 min à l'ancre ou à quai, 10 s jusqu'à 14 nœuds, 6 s de 14 à 23 nœuds, 2 s au-delà, et plus rapide encore en cours de changement de cap.", st_cap)]
    s += [H("La couche radio"), Tab([
        ["Paramètre", "Valeur"],
        ["Canaux", "AIS 1 : 161,975 MHz (canal 87B) / AIS 2 : 162,025 MHz (canal 88B), l'émetteur alterne entre les deux"],
        ["Espacement", "25 kHz"],
        ["Modulation", "GMSK, BT = 0,4, écart de fréquence de ±2,4 kHz"],
        ["Débit", "9600 bit/s"],
        ["Codage", "Trame HDLC, codage NRZI, insertion de bits (bit stuffing)"],
        ["Portée", "Environ 20 à 40 milles nautiques entre navires (vue directe, selon la hauteur des antennes)"],
    ], [1.2, 6.8]), Sp(2),
        P("Les satellites captent les mêmes signaux (AIS satellite). En zone très dense, les émissions se chevauchent dans leur champ de vue, ce qui limite la détection. Le message 27 a été défini pour la longue portée.", st_cap)]
    s += [H("La modulation : GMSK"), Img("p29_0.png", width=FW * 0.95)]
    s += Bul([
        "La GMSK est une modulation de fréquence à phase continue : l'écart de fréquence passe de +2,4 à -2,4 kHz selon le bit.",
        "Un filtre gaussien (BT = 0,4) arrondit les transitions : le spectre reste assez étroit pour tenir dans un canal de 25 kHz, au prix d'un léger chevauchement entre bits consécutifs.",
        "Le codage NRZI fait qu'un bit 0 provoque un changement de fréquence, alors qu'un bit 1 n'en provoque pas.",
        "Le bit stuffing insère un 0 après cinq 1 consécutifs, pour que le fanion de trame (01111110, soit 7E en hexadécimal) n'apparaisse jamais par hasard dans les données.",
    ])
    s += [H("Identifier un émetteur : le MMSI"),
          P("Le MMSI compte 9 chiffres ; les trois premiers (MID) donnent le pays pour un navire. Les formats complets (navire, station côtière, aide à la navigation, balises AIS-SART) et la liste des MID sont dans la fiche 20.")]
    s += [H("Partage du temps : TDMA"), Img("p30_0.png", width=FW * 0.95)]
    s += Bul([
        "<b>SOTDMA</b> (classe A) : chaque station choisit un créneau libre et annonce ses créneaux futurs dans le champ d'état radio. Les stations sont synchronisées sur l'heure UTC, en général via le GPS.",
        "<b>CSTDMA</b> (classe B CS) : la station écoute avant d'émettre et n'utilise un créneau que s'il est libre.",
        "<b>ITDMA</b> : réservation ponctuelle, par exemple à l'entrée dans le réseau ou pour des messages plus longs.",
        "<b>FATDMA</b> : créneaux fixes réservés par les stations de base.",
    ])
    s += [H("Un message de position"), Img("p30_1.png", width=FW * 0.95),
          P("Un message de position tient dans un seul créneau (168 bits de données). Les messages plus longs, comme les données statiques du type 5 (424 bits), occupent plusieurs créneaux.")]
    s += [H("Les messages courants"), Tab([
        ["Type", "Contenu"],
        ["1, 2, 3", "Rapport de position de classe A"],
        ["4", "Rapport de station de base (heure UTC et position)"],
        ["5", "Données statiques et de voyage : nom, indicatif, type de navire, dimensions, tirant d'eau, destination, ETA (2 créneaux)"],
        ["9", "Position d'un aéronef de recherche et sauvetage"],
        ["14", "Message de sécurité en texte libre (utilisé aussi par les balises AIS-SART)"],
        ["18, 24", "Position et données statiques de classe B"],
        ["21", "Aide à la navigation (AtoN) : bouée, balise, y compris virtuelle"],
        ["27", "Rapport de position longue portée (détection par satellite)"],
    ], [0.8, 7.2])]
    s += [H("Exemple décodé"), Code("!AIVDM,1,1,,B,177KQJ5000G?tO`K>RA1wUbN0TKH,0*5C"), Sp(3), Tab([
        ["Élément", "Signification"],
        ["!AIVDM,1,1,,B", "Phrase NMEA AIS reçue, fragment 1 sur 1, sans numéro de séquence, canal B"],
        ["177KQJ5000G?...", "Données en ASCII 6 bits (168 bits)"],
        ["0*5C", "0 bit de bourrage, somme de contrôle (XOR) 5C"],
        ["Décodé", "Type 1, MMSI 477553000 (MID 477, Hong Kong), statut 5 (à quai), vitesse 0,0 nœud, position 47,58283 N et 122,34583 O, route fond 51,0 degrés, cap 181 degrés, heure UTC : seconde 15"],
    ], [1.6, 6.4], bold_first=False)]
    s += [H("Les recevoir"), Tab([
        ["Besoin", "Détail"],
        ["Récepteur", "Clé RTL-SDR (ou autre SDR couvrant 162 MHz), fiche 3"],
        ["Antenne", "Verticale quart d'onde (taille : fiche 1, ligne AIS)"],
        ["AIS-catcher", "Décodeur avec interface web, pour RTL-SDR"],
        ["rtl_ais", "Décodeur en ligne de commande, sortie NMEA"],
        ["OpenCPN", "Logiciel de cartographie nautique qui affiche les cibles AIS"],
        ["MarineTraffic, VesselFinder, AISHub", "Agrégateurs communautaires où partager ses données reçues"],
    ], [2, 6]), Sp(3),
        Note("À savoir.", "Émettre est une autre affaire que recevoir : il faut un équipement agréé et un MMSI attribué, et diffuser de fausses positions ou de fausses balises est illégal et dangereux. Les données sont saisies par les équipages : elles peuvent être erronées ou absentes (AIS éteint), il ne faut pas s'y fier seul pour naviguer.")]
    s += [H("Bonus : l'ATIS des voies navigables"),
          P("Sur les fleuves et canaux européens, un autre système d'identification coexiste avec l'AIS : l'ATIS (Automatic Transmitter Identification System). Au lieu d'émettre en continu comme l'AIS, le bateau envoie une courte rafale numérique à chaque relâchement du bouton d'émission (PTT) d'une communication vocale VHF, sur le même canal. "
            "Elle permet d'identifier qui vient de parler. Ne pas confondre avec l'ATIS aéronautique, le message vocal d'information des aéroports (fiche 14)."),
          Sp(3), Tab([
              ["", "AIS", "ATIS"],
              ["Usage", "Mondial, navires de mer", "Voies navigables intérieures européennes"],
              ["Émission", "Continue, balises périodiques", "Une rafale après chaque message vocal"],
              ["Fréquence", "161,975 et 162,025 MHz", "Le canal de travail utilisé pour la voix"],
              ["Modulation", "GMSK, 9600 bit/s", "FSK 1300 / 2100 Hz, 1200 bauds, environ 285 ms"],
              ["Contenu", "Position, route, vitesse, données du navire", "Identité seule (indicatif ou MMSI codé)"],
          ], [1.2, 3, 3.8]), Sp(2),
          P("La rafale est bâtie sur la signalisation DSC, mais sur le canal vocal. Les chiffres de modulation proviennent de sources générales (encyclopédie) et non de la documentation de l'application : à vérifier.", st_cap)]
    s += [H("ATIS RX sur UV-K1 / UV-K5 V3 (édition Labs)"),
          P("L'application ATIS RX du firmware expérimental Labs décode cette rafale directement sur la radio. Installe la version correspondant au firmware avec UV Studio (fiche K03), puis lance-la par <b>F + 7</b>. Choisis d'abord un canal de travail des voies navigables, en FM."),
          Sp(3), Tab([
              ["Élément", "Détail"],
              ["Décodage", "Identité à dix chiffres ; indicatif et pays reconstitués quand c'est possible. L'identité décodée fait foi, la reconstitution est un confort"],
              ["Liste", "Huit stations en mémoire vive, la dernière reçue passe en tête. La liste disparaît à la sortie de l'application"],
              ["Affichage", "Indicatif ou identité, pays, niveau de réception, nombre de réceptions, âge de la dernière rafale, fréquence, numéro de canal marine reconnu"],
              ["Haut-parleur", "Éteint par défaut et inutile pour décoder ; le réglage est enregistré"],
          ], [1.2, 6.8]), Sp(3), Tab([
              ["Touche", "Action"],
              ["UP / LEFT ou DOWN / RIGHT", "Station plus récente ou plus ancienne (UP / DOWN sur UV-K5 V3, LEFT / RIGHT sur UV-K1, selon SetNav)"],
              ["1", "Active ou coupe le son du haut-parleur, ouvert par le squelch"],
              ["2", "Efface la liste des stations et les compteurs"],
              ["EXIT", "Quitte l'application"],
          ], [2, 6])]

    # ------------------------------------------------------------------ FICHE 20
    s += Fiche("20", 3, "20", "DSC, MMSI et NAVTEX", "Appel sélectif numérique (UIT-R M.493) et avis aux navigateurs : signal, codes, réglages", "valeurs de mémoire")
    s += [H("DSC (Digital Selective Calling) : signaux par bande"), Tab([
        ["Bande", "Fréquence(s)", "Modulation", "Tons audio", "Débit", "Remarque"],
        ["VHF canal 70", "156,525 MHz", "FM, AFSK", "1300 Hz / 2100 Hz", "1200 baud", "Détresse, urgence, sécurité, appels individuels ou de groupe. Pas de phonie sur ce canal."],
        ["MF", "2187,5 kHz (détresse) ; 2177 kHz (navire à navire)", "FSK, BLU (J2B)", "1615 Hz / 1785 Hz (décalage 170 Hz)", "100 baud", "Portée de quelques centaines de km."],
        ["HF", "4207,5 · 6312 · 8414,5 · 12 577 · 16 804,5 kHz (détresse)", "FSK, BLU (J2B)", "1615 Hz / 1785 Hz (décalage 170 Hz)", "100 baud", "Portée mondiale. Alertes répétées toutes les 3,5 à 4,5 min jusqu'à l'accusé de réception."],
    ], [0.9, 2, 1.1, 1.5, 0.8, 2.6])]
    s += [H("Structure d'un appel de détresse (dans l'ordre)"), Tab([
        ["Élément de l'appel", "Contenu", "Détails"],
        ["Motif de points (dot pattern)", "Suite de 1 et 0 alternés", "Synchronisation des bits : 200 bits en MF/HF, 20 bits en VHF"],
        ["Séquence de phasage (phasing)", "6 symboles DX (125) et 8 symboles RX (111 à 104)", "Synchronisation de trame ; la voie DX et la voie RX portent le même message en diversité temporelle"],
        ["Indicateur de format (×2)", "112 = détresse", "Autres : 116 tous navires, 120 appel individuel, 123 individuel semi-automatique, 102 zone géographique, 114 groupe"],
        ["Adresse et catégorie", "Absentes d'une alerte de détresse", "Elles existent dans les autres appels : MMSI du destinataire (9 chiffres) et catégorie (112 dans un relais ou un accusé de détresse ; 100 routine, 108 sécurité, 110 urgence)"],
        ["Identité de l'appelant", "MMSI, 9 chiffres", "Les trois premiers chiffres (MID) donnent le pays"],
        ["Nature de la détresse", "Code à 3 chiffres", "100 incendie, 101 voie d'eau, 102 abordage, 103 échouement, 104 gîte, 105 naufrage, 106 en dérive, 107 non précisé, 108 abandon du navire, 109 piraterie, 110 homme à la mer, 112 balise EPIRB"],
        ["Position", "Quadrant + latitude et longitude", "5 symboles, en degrés et minutes (ex. 48°52' N, 002°20' E)"],
        ["Heure", "4 chiffres UTC", "HHMM ; 8888 = heure non disponible"],
        ["Communication suivante", "Code de mode", "100 = téléphonie FM (F3E/G3E, VHF 156,800 MHz) ; 109 = téléphonie BLU (J3E, 2182 kHz en MF) ; 126 = non précisé"],
        ["Fin de séquence (EOS)", "117, 122 ou 127", "117 : accusé de réception demandé ; 122 : accusé de réception ; 127 : fin sans accusé"],
        ["ECC", "Caractère de contrôle", "Contrôle d'erreur sur l'ensemble de l'appel"],
    ], [1.6, 2, 4.6]), Sp(2),
        P("Un symbole DSC est un mot de 10 bits : 7 bits d'information et 3 bits de contrôle (nombre de zéros dans les 7 bits). Une alerte de détresse est émise 5 fois de suite, puis répétée jusqu'à l'accusé de réception d'une station côtière ou d'un navire. La phonie suit sur le canal 16 ou sur 2182 kHz.", st_cap)]
    s += [H("Écoute et décodage du DSC")]
    s += Bul([
        "<b>VHF (canal 70)</b> : UV-K1 sur 156,525 MHz en FM. Tu entends un bref « bzzz » de quelques secondes (1200 baud, deux tons rapides). Un décodeur sur PC ou smartphone, alimenté par l'audio, lit le message.",
        "<b>HF</b> : USB ou LSB, tons à 1615 et 1785 Hz (centre vers 1700 Hz). La fréquence exacte du dial se règle 1700 Hz sous la porteuse indiquée, en USB.",
        "<b>Décodeurs</b> : YADD (Yet Another DSC Decoder) et MultiPSK sous Windows ; pour un décodeur maison, même approche que pour NAVTEX : détection FSK, synchro sur le dot pattern, vote DX / RX, vérification des 3 bits de contrôle. À vérifier : disponibilité de ces logiciels.",
        "Si tu décodes une vraie détresse (format 112), note le MMSI, la position et l'heure, puis préviens le CROSS (196) ou le 112 si aucun accusé de réception n'est entendu (fiche 28).",
    ])
    s += [H("MMSI et MID : lire un identifiant maritime"), Tab([
        ["Type d'identifiant", "Format", "Exemple / remarque"],
        ["Navire", "MID + 6 chiffres", "226 123456 : MID 226 = France"],
        ["Station côtière", "00 + MID + 4 chiffres", "00 226 1234 (France)"],
        ["Groupe de navires", "0 + MID + 5 chiffres", "Appel d'un groupe"],
        ["Aéronef SAR", "111 + MID + 3 chiffres", "Recherche et sauvetage aéronautique"],
        ["Aide à la navigation (AtoN)", "99 + MID + 4 chiffres", "Bouée, balise (fiche 19)"],
        ["AIS-SART / MOB AIS / EPIRB-AIS", "970 / 972 / 974 + 6 chiffres", "Appareils de détresse AIS (fiche 29)"],
    ], [2.2, 2.2, 3.4]), Sp(3),
        Tab([["MID courants", ""],
             ["France", "226, 227, 228"], ["Royaume-Uni", "232 à 235"], ["Allemagne", "211, 218"], ["Espagne", "224, 225"], ["Italie", "247"],
             ["Pays-Bas", "244 à 246"], ["Belgique", "205"], ["Irlande", "250"], ["États-Unis", "338, 366 à 369"], ["Canada", "316"]], [2, 3]),
        Sp(2), P("Le MID est le code de pays sur 3 chiffres.", st_cap)]
    s += [H("NAVTEX (avis aux navigateurs)"), Tab([
        ["Paramètre", "Valeur"],
        ["Fréquences", "518 kHz (anglais, international) ; 490 kHz (langue nationale) ; 4209,5 kHz (HF, transmissions complémentaires)"],
        ["Modulation", "FSK 100 baud, décalage 170 Hz, en LSB ou USB selon le décodeur (SITOR-B, mode FEC)"],
        ["Codage", "Code à 7 bits (CCIR 476) : chaque caractère contient 4 bits à 1 et 3 bits à 0, ce qui détecte les erreurs. Chaque caractère est envoyé deux fois : direct (DX), puis répété (RX) 4 caractères plus tard (diversité dans le temps)"],
        ["Format d'un message", "ZCZC B1 B2 B3 B4 (texte) NNNN : B1 = lettre de la station ; B2 = type (A avis nautiques, B météo - avis de coup de vent, C glaces, D SAR et piraterie, E prévisions météo, F pilotage, L avis supplémentaires, Z rien à diffuser) ; B3B4 = numéro de série 00 à 99 (00 = urgent)"],
        ["Horaires", "Chaque station émet dans un créneau de 10 minutes, toutes les 4 heures. Le créneau est décalé de 10 minutes par lettre (A à 00h00, B à 00h10, C à 00h20...) pour que deux stations ne se gênent pas. Les côtes françaises de l'Atlantique et de la Manche sont dans la zone NAVAREA II, la Méditerranée dans la zone NAVAREA III"],
        ["Décodage", "MultiPSK, YAND (Windows), fldigi (mode NAVTEX / SITOR-B dans les versions récentes, à vérifier) ; ou un décodeur FSK 100 baud maison avec détection de phase puis voting DX / RX"],
    ], [1.4, 6.6])]
    s += [H("SITOR-A : le télex maritime avec accusé de réception")]
    s += [P("Le NAVTEX utilise le <b>SITOR-B</b> : une diffusion, sans réponse, où chaque caractère est envoyé deux fois. Le <b>SITOR-A</b> (mode ARQ, aussi appelé AMTOR-A chez les radioamateurs) "
            "relie <b>deux</b> stations : la station qui émet envoie un bloc de 3 caractères, l'autre répond aussitôt par un court accusé de réception, ou demande de répéter.")]
    s += [Tab([
        ["Point", "Détail"],
        ["Modulation", "Même FSK que le NAVTEX : 100 bauds, 170 Hz d'écart, code CCIR 476 à 7 bits"],
        ["Rythme", "Cycle de 450 ms : un bloc de 210 ms (3 caractères), puis 240 ms de silence pendant lesquels l'autre station répond par un signal de 70 ms"],
        ["À l'oreille, sur le waterfall", "Un « tchip-tchip » haché, très régulier ; deux traits FSK en salves courtes, et, si les deux stations sont reçues, les petites réponses entre les blocs"],
        ["Où", "Bandes marines HF (4, 6, 8, 12, 16, 22 MHz), autour des canaux NBDP ; devenu rare depuis les liaisons par satellite (Inmarsat-C, fiche 42)"],
        ["Décoder", "MultiPSK, fldigi (selon la version, à vérifier) : on ne lit bien qu'une liaison où l'on reçoit la station émettrice ; le contenu relève du secret des correspondances"],
    ], [1.6, 6.4])]
    import csousmarin
    s += csousmarin.resume()
    return s
