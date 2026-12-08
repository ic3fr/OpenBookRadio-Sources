# -*- coding: utf-8 -*-
from lib import *


def story():
    s = []
    s += Fiche("51", 7, "51", "Morse, alphabet, codes Q et CB, préfixes", "Aide-mémoire du radioamateur et de l'écouteur", "de mémoire, à vérifier")
    L = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    mo = ["•—", "—•••", "—•—•", "—••", "•", "••—•", "——•", "••••", "••", "•———", "—•—", "•—••", "——",
          "—•", "———", "•——•", "——•—", "•—•", "•••", "—", "••—", "•••—", "•——", "—••—", "—•——", "——••"]
    ic = ["Alfa", "Bravo", "Charlie", "Delta", "Echo", "Foxtrot", "Golf", "Hotel", "India", "Juliett", "Kilo", "Lima", "Mike",
          "November", "Oscar", "Papa", "Quebec", "Romeo", "Sierra", "Tango", "Uniform", "Victor", "Whiskey", "X-ray", "Yankee", "Zulu"]
    fr = ["Anatole", "Berthe", "Célestin", "Désiré", "Émile", "François", "Gaston", "Henri", "Irma", "Joseph", "Kléber", "Louis", "Marcel",
          "Nicolas", "Oscar", "Pierre", "Quintal", "Raoul", "Suzanne", "Thérèse", "Ursule", "Victor", "William", "Xavier", "Yvonne", "Zoé"]
    rows = [["", "Morse", "OACI", "", "Morse", "OACI"]]
    for i in range(13):
        j = i + 13
        rows.append([L[i], mo[i], ic[i], L[j], mo[j], ic[j]])
    s += [H("Alphabet, Morse et épellation"), Tab(rows, [0.5, 1.5, 1.8, 0.5, 1.5, 1.8], bold_first=False), Sp(3),
          Tab([["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"],
               ["—————", "•————", "••———", "•••——", "••••—", "•••••", "—••••", "——•••", "———••", "————•"]],
              [0.8] * 10, bold_first=False, hl_rows=[0]), Sp(2),
          P("Chiffres à l'international : Zero, Wun, Too, Tree, Fower, Fife, Six, Seven, Ait, Niner.", st_cap)]
    s += [H("Ponctuation et signaux de service"), Tab([
        ["Signe", "Morse", "Signal", "Sens", "Morse"],
        [".", "•—•—•—", "AR", "Fin de message", "•—•—•"],
        [",", "——••——", "SK", "Fin de contact", "•••—•—"],
        ["?", "••——••", "BT", "Pause (=)", "—•••—"],
        ["/", "—••—•", "KN", "À toi seul", "—•——•"],
        ["=", "—•••—", "AS", "Attendez", "•—•••"],
        ["+", "•—•—•", "CT", "Début de message", "—•—•—"],
        ["-", "—••••—", "SOS", "Détresse", "•••———•••"],
        ["(  )", "—•——•  /  —•——•—", "Erreur", "Correction", "••••••••"],
        [":  \"  '  @", "———•••  /  •—••—•  /  •————•  /  •——•—•", "", "", ""],
    ], [1.1, 2.6, 0.9, 1.9, 1.5], bold_first=False), Sp(2),
        P("Rythme : point = 1 unité, trait = 3, espace entre signes = 1, entre lettres = 3, entre mots = 7. Durée d'un point (ms) = 1200 / vitesse en mots par minute : 60 ms à 20 mots/min.", st_cap)]
    s += [H("Rapports RST et abréviations CW")]
    s += Bul([
        "RST : R = lisibilité (1 à 5), S = force (1 à 9), T = tonalité (1 à 9, CW seulement). 599 = parfait en CW ; 59 en phonie.",
        "Appel type : CQ CQ CQ DE F4ABC F4ABC K ; réponse : F4ABC DE DL1XYZ K.",
        "<b>Où écouter la CW</b> : bas de chaque bande (fiche 11). Fréquences de rendez-vous QRP (faible puissance) : 1836, 3560, 7030, 10 116, 14 060, 18 086, 21 060, 24 906, 28 060 kHz (plan de bandes IARU région 1) ; 50,096 et 144,060 MHz (qrpedia.com, d'après QRP ARCI). Ce sont des centres d'activité : écoute de part et d'autre.",
    ])
    s += [Tab([
        ["Abr.", "Sens", "Abr.", "Sens", "Abr.", "Sens"],
        ["CQ", "Appel général", "73", "Amitiés", "UR", "Ton, ta"],
        ["DE", "De (« ici »)", "88", "Baisers", "FB", "Parfait"],
        ["K", "À toi", "GM / GA / GE", "Bonjour / après-midi / soir", "DX", "Longue distance"],
        ["KN", "À toi seul", "YL / XYL", "Opératrice / épouse", "ES", "Et"],
        ["AR", "Fin de message", "RIG / ANT", "Station / antenne", "BK", "Retour de la parole"],
        ["SK", "Fin de contact", "PWR", "Puissance", "R", "Reçu"],
        ["PSE", "S'il te plaît", "WX", "Météo", "OM", "Ami (vieux copain)"],
        ["TNX / TKS / TU", "Merci", "AGN", "Encore, répète", "", ""],
    ], [1.1, 1.4, 1.3, 1.9, 0.6, 1.7], bold_first=False)]
    s += [H("Code Q (les plus utiles)"), Tab([
        ["Code", "Sens", "Code", "Sens"],
        ["QRA", "Nom de la station", "QRU", "Je n'ai rien pour toi"],
        ["QRG", "Fréquence exacte", "QRV", "Je suis prêt"],
        ["QRH", "Ma fréquence varie", "QRX", "Attends, je rappelle"],
        ["QRI", "Qualité de la tonalité", "QRZ", "Qui m'appelle ?"],
        ["QRK", "Lisibilité des signaux", "QSA", "Force des signaux (1 à 5)"],
        ["QRL", "Fréquence occupée", "QSB", "Évanouissements (fading)"],
        ["QRM", "Brouillage par d'autres stations", "QSL", "Bien reçu ; carte QSL"],
        ["QRN", "Parasites atmosphériques", "QSO", "Liaison radio"],
        ["QRO", "Augmente la puissance", "QSP", "Relais de message"],
        ["QRP", "Réduis la puissance / faible puissance", "QSY", "Change de fréquence"],
        ["QRQ", "Transmets plus vite", "QTC", "Messages à transmettre"],
        ["QRS", "Transmets plus lentement", "QTH", "Position, lieu"],
        ["QRT", "Cesse l'émission, fin de trafic", "QTR", "Heure exacte"],
    ], [0.8, 3.2, 0.8, 3.2], bold_first=True), Sp(2),
        P("Un code Q suivi de « ? » est une question (QRZ ? = qui m'appelle ?). QNH, QFE, QFU, QDM et QDR sont des codes Q aéronautiques (fiche 14).", st_cap)]
    s += [H("Code CB (codes 10 et jargon)"),
          P("Sur la CB (27 MHz, canaux dans la fiche 13), on utilise les « codes 10 » venus des États-Unis, souvent mêlés au jargon. L'usage varie selon les régions et les groupes : ce sont des repères, pas une norme."),
          Tab([
        ["Code", "Sens", "Code", "Sens"],
        ["10-1", "Réception mauvaise", "10-20", "Position (ta position ?)"],
        ["10-2", "Réception bonne", "10-21", "Téléphone-moi"],
        ["10-3", "Cesse d'émettre", "10-22", "Rejoins-moi sur place"],
        ["10-4", "Bien reçu, d'accord", "10-23", "Reste à l'écoute"],
        ["10-5", "Relaie le message", "10-24", "Mission terminée"],
        ["10-6", "Occupé, attends", "10-26", "Ignore la dernière information"],
        ["10-7", "Hors service, je quitte l'écoute", "10-27", "Je passe sur le canal ..."],
        ["10-8", "En service, à l'écoute", "10-28", "Donne ton identification"],
        ["10-9", "Répète", "10-32", "Test de réception (radio check)"],
        ["10-10", "Fin de transmission, je reste à l'écoute", "10-33", "Trafic d'urgence"],
        ["10-13", "État de la route ou de la météo", "10-36", "Heure exacte"],
        ["10-16", "Prends en charge, ramasse", "10-42", "Accident de la route"],
        ["10-18", "Quelque chose pour nous ?", "10-62", "Illisible, téléphone-moi"],
        ["10-19", "Rien pour toi, retourne à la base", "10-70", "Incendie"],
    ], [0.8, 3.2, 0.8, 3.2], bold_first=True), Sp(2),
        Tab([
        ["Mot de jargon", "Sens"],
        ["Break (break 19)", "Je demande la parole (sur le canal 19, par exemple)"],
        ["Over / à toi", "Fin de message, la parole est à toi ; « out » : fin de contact"],
        ["Copy, roger", "Bien reçu"],
        ["Affirmatif, négatif", "Oui, non"],
        ["Radio check", "Demande de test de réception"],
        ["Mobile, base", "Station dans un véhicule, station fixe"],
    ], [2.4, 5.6]), Sp(2),
        P("Valeurs de mémoire, à vérifier : plusieurs codes sont différents d'un groupe à l'autre. Le canal 9 sert de canal d'urgence par convention (fiche 28). Les ponctuations et abréviations CW (73, 88, QSL...) se trouvent plus haut.", st_cap)]
    s += [H("Indicatifs radioamateur"),
          P("Structure : préfixe (pays) + chiffre + suffixe. F4ABC = F (France), 4, ABC. Suffixes : /P portable, /M mobile, /MM bateau en mer, /AM avion."),
          Tab([
              ["Préfixe", "Territoire", "Préfixe", "Territoire"],
              ["F", "France métropolitaine", "TK", "Corse"],
              ["FM", "Martinique", "FG", "Guadeloupe"],
              ["FS", "Saint-Martin", "FY", "Guyane"],
              ["FR", "La Réunion", "FH", "Mayotte"],
              ["FP", "Saint-Pierre-et-Miquelon", "FK", "Nouvelle-Calédonie"],
              ["FO", "Polynésie française", "FW", "Wallis-et-Futuna"],
              ["FT", "Terres australes (TAAF)", "TM / TO", "Indicatifs spéciaux français"],
          ], [0.9, 3.1, 0.9, 3.1])]
    pays = [("Allemagne", "DL"), ("Royaume-Uni", "G/M"), ("Espagne", "EA"), ("Italie", "I"), ("Belgique", "ON"), ("Pays-Bas", "PA"), ("Suisse", "HB9"),
            ("Luxembourg", "LX"), ("Portugal", "CT"), ("Irlande", "EI"), ("Autriche", "OE"), ("Pologne", "SP"), ("Suède", "SM"), ("Norvège", "LA"),
            ("Danemark", "OZ"), ("Finlande", "OH"), ("Grèce", "SV"), ("Rép. tchèque", "OK"), ("Hongrie", "HA"), ("Roumanie", "YO"), ("Croatie", "9A"),
            ("Slovénie", "S5"), ("Bulgarie", "LZ"), ("Russie", "UA"), ("Ukraine", "UR"), ("Turquie", "TA"), ("Monaco", "3A"), ("Andorre", "C3"),
            ("Maroc", "CN"), ("Algérie", "7X"), ("Tunisie", "3V"), ("Sénégal", "6W"), ("Côte d'Ivoire", "TU"), ("Madagascar", "5R"),
            ("Afrique du Sud", "ZS"), ("États-Unis", "K/W/N"), ("Canada", "VE"), ("Mexique", "XE"), ("Brésil", "PY"), ("Argentine", "LU"),
            ("Chili", "CE"), ("Japon", "JA"), ("Chine", "BY"), ("Inde", "VU"), ("Corée du Sud", "HL"), ("Thaïlande", "HS"), ("Indonésie", "YB"),
            ("Israël", "4X"), ("Australie", "VK"), ("Nouvelle-Zélande", "ZL")]
    while len(pays) % 3: pays.append(("", ""))
    n = len(pays) // 3
    rows = [["Pays", "Préf.", "Pays", "Préf.", "Pays", "Préf."]]
    for i in range(n):
        rows.append([pays[i][0], pays[i][1], pays[n + i][0], pays[n + i][1], pays[2 * n + i][0], pays[2 * n + i][1]])
    s += [Sp(3), Tab(rows, [1.6, 0.9, 1.6, 0.9, 1.6, 0.9], bold_first=False)]
    s += [Sp(4), H("Encadré · Apprendre la morse : méthode Koch et espacement Farnsworth"),
          P("La morse s'apprend à l'oreille, pas avec un tableau : on reconnaît le rythme d'une lettre entière, comme un mot, sans compter les points et les traits. Le tableau ci-dessus sert à vérifier, pas à apprendre.")]
    s += Bul([
        "<b>Méthode Koch</b> : commencer avec deux caractères seulement, à vitesse réelle (18 - 20 mots par minute), et en ajouter un nouveau dès que tu en recopies 90 % sans erreur. Ordre courant (LCWO) : K M U R E S N A P T L W I . J Z = F O Y , V G 5 / Q 9 2 H 3 8 B ? 4 7 C 1 D 6 0 X.",
        "<b>Espacement Farnsworth</b> : les caractères gardent leur vitesse rapide, mais les blancs entre caractères et entre mots sont allongés, pour une vitesse moyenne de 5 à 10 mots par minute au début. On réduit les blancs au fil des semaines, jamais la vitesse des lettres.",
        "<b>Rythme</b> : 10 à 15 minutes par jour valent mieux qu'une heure le dimanche. Compte environ deux mois, à ce rythme, pour l'alphabet et les chiffres.",
        "<b>Sans Internet</b> : le mode Code Practice et les exercices d'indicatifs du firmware Brass (fiche K14), les applications CW et Morse de l'UV-K1 (fiche K16), fldigi sur ordinateur (fiche 50).",
        "<b>Ensuite</b> : écoute du vrai trafic vers 7,030 et 14,060 MHz (fiche 11), puis apprends à recopier de tête les mots courants (CQ, DE, RST, 73, TNX).",
    ])
    s += [Sp(6), Note("Petit défi.", "Décode ce message (lettres séparées par un espace, mots par /) : <b>.. -.-. ...-- .-. .. -.-. ....- / .. -.-. . .-. .. -.-. -.-</b>. Indice : la suite est sur GitHub, chez <b>ic3fr</b>.")]
    return s
