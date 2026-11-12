# -*- coding: utf-8 -*-
"""Chapitre 6a : émission et communication (deux fiches)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    # ------------------------------------------------------------------ émission
    s += Fiche("r01", 8, "R01", "Émettre : licences, bandes libres et procédures", "Qui peut émettre sur quoi, comment faire un appel et un message de détresse", "de mémoire, à vérifier")
    s += [Note("En bref.",
               "Écouter est libre ; <b>émettre ne l'est pas</b>. Selon le service, il faut un indicatif radioamateur (examen), un appareil agréé ou un certificat. "
               "Dans ce guide, l'émission sert à <b>se faire entendre au bon moment avec les bons moyens</b> : une bande libre à courte portée, ou la HF avec un indicatif. "
               "Les valeurs de cette fiche sont des ordres de grandeur pour la France : vérifie les textes en vigueur (ANFR, ARCEP) avant d'émettre.")]
    s += [Sp(3), H("Qui peut émettre où"), Img("emission_services.png", width=FW, max_h=70 * mm, caption="Ordre de grandeur des services : en vert, des appareils agréés sans licence ; en rouge, il faut un indicatif ; en gris, un certificat et un équipement dédié.")]
    s += [H("Les services sans licence"), Tab([
        ["Service", "Fréquences", "Limites usuelles", "À retenir"],
        ["PMR446", "446,0 à 446,2 MHz, 16 canaux analogiques (32 en numérique)", "0,5 W, antenne fixe, pas de relais", "Talkie-walkie du commerce, quelques centaines de mètres à quelques km (fiche 13)"],
        ["LPD433", "433,075 à 434,775 MHz, 69 canaux", "10 mW", "Très courte portée ; appareils agréés seulement (fiche 13)"],
        ["CB", "26,965 à 27,405 MHz, 40 canaux", "AM : 1 W de porteuse (4 W crête) ; FM : 4 W ; BLU : 12 W crête (à vérifier)", "Canal 9 : urgence par convention, canal 19 : route (fiche 27)"],
        ["LoRa, Meshtastic, MeshCore", "433 MHz et 868 MHz (bandes libres)", "Puissance et temps d'émission limités", "Réseau maillé de messages courts (fiches 23 et 24)"],
        ["Wi-Fi, Bluetooth", "2,4 et 5 GHz", "Puissance limitée, appareils agréés", "Fiche 25"],
    ], [1.3, 2.4, 2.1, 2.4]), Sp(2)]
    s += [Note("Pas d'émission avec l'UV-K1 ou l'UV-K5 V3 sur ces services.",
               "Ces radios savent émettre bien au-delà des bandes radioamateur avec un firmware déverrouillé, mais <b>ce ne sont pas des appareils agréés</b> pour la PMR446, la CB ou les bandes marine et aviation. "
               "Avec elles, n'émets que sur les bandes radioamateur et avec un indicatif. Pour les bandes libres, utilise un appareil prévu pour elles.")]
    s += [H("Devenir radioamateur")]
    s += Bul([
        "<b>Examen</b> : questions de réglementation et de technique passées auprès de l'ANFR ; une fois le certificat obtenu, un <b>indicatif</b> personnel est attribué et donne le droit d'émettre sur les bandes radioamateur (fiche 11).",
        "<b>Ce que ça ouvre</b> : le VHF/UHF (2 m et 70 cm) en FM avec relais et APRS (fiche 35), la HF en phonie, en CW (fiche 48) et en modes numériques (fiche 29), les satellites. Puissance et sous-bandes dépendent de la classe de licence.",
        "<b>Pourquoi le préparer maintenant</b> : c'est la seule voie légale pour émettre sur les bandes radioamateur : en VHF/UHF avec une radio comme l'UV-K1 (qui ne fait que recevoir en HF), et en HF avec un émetteur-récepteur HF. Les réseaux de secours radioamateurs (3760, 7110 et 14 300 kHz) sont déjà organisés (fiche 27).",
    ])
    s += [H("Deux autres voies : l'ADRASEC et la VHF marine")]
    s += Bul([
        "<b>ADRASEC</b> (Association départementale de radioamateurs au service de la sécurité civile) : un réseau de bénévoles radioamateurs, réuni au sein de la FNRASEC, qui assure des liaisons radio de secours quand les autres réseaux sont coupés, appuie la préfecture lors des crises et des exercices, et participe, à la demande des autorités, à la recherche de balises de détresse (121,5 et 406 MHz). Il faut être radioamateur pour y servir ; contacte l'association de ton département pour savoir comment la rejoindre.",
        "<b>VHF marine et CRR</b> : le <b>certificat restreint de radiotéléphoniste (CRR)</b> est un certificat passé auprès de l'ANFR, qui donne le droit d'utiliser une VHF marine (canal 16, appel DSC : fiche 20). Il s'accompagne d'un numéro <b>MMSI</b> et d'une licence pour la station du navire, délivrés par l'ANFR. Les règles précises (qui doit détenir le certificat, cas des portatifs) ont évolué : vérifie-les sur le site de l'ANFR avant d'acheter une VHF.",
        "<b>Écouter</b> la VHF marine ne demande rien : seule l'émission exige le certificat.",
    ])
    s += [H("Détresse, urgence, sécurité")]
    s += [Note("Règle de base.",
               "En détresse réelle (danger grave et immédiat), tout moyen est admis pour appeler du secours : c'est un principe du règlement des radiocommunications. Hors détresse, ne transmets <b>jamais</b> sur les fréquences de détresse (121,5 ; 156,8 ; 243 ; 406 MHz ; 2182 kHz), et ne simule jamais une alerte (fiches 27 et 28).")]
    s += [Tab([
        ["Signal", "Quand", "Exemple d'ouverture"],
        ["MAYDAY", "Détresse : danger grave et immédiat pour une vie ou un navire", "« MAYDAY, MAYDAY, MAYDAY. Ici… »"],
        ["PAN-PAN", "Urgence : situation grave mais sans danger immédiat", "« PAN-PAN, PAN-PAN, PAN-PAN. À tous… »"],
        ["SÉCURITÉ", "Avis de sécurité (météo, danger pour la navigation)", "« SÉCURITÉ, SÉCURITÉ, SÉCURITÉ. À tous… »"],
    ], [1.2, 3.8, 3.0])]
    s += [H("Faire un message de détresse en phonie")]
    s += Bul([
        "<b>1.</b> MAYDAY trois fois, puis « ICI » et ton nom ou indicatif trois fois, puis MAYDAY et ton nom une fois.",
        "<b>2.</b> <b>Où</b> : position (coordonnées, ou repère connu : route, point kilométrique, lieu-dit) et, si possible, ta position GPS (fiche 26).",
        "<b>3.</b> <b>Quoi</b> : nature de la détresse (blessé, perdu, incendie, panne), aide demandée, nombre de personnes.",
        "<b>4.</b> Informations utiles (météo, état, couleur ou signe pour te repérer), puis « À VOUS ».",
        "<b>5.</b> Répète à intervalles réguliers en changeant de moyen : un appel qui ne répond pas doit passer au niveau suivant du plan (fiche R02). Le silence radio « SEELONCE MAYDAY » est imposé par la station qui dirige les secours : respecte-le.",
    ])
    s += [H("Bonne pratique à l'émission")]
    s += Bul([
        "<b>Écoute avant d'émettre</b> : la fréquence est-elle libre ? En AM et BLU, patiente quelques secondes.",
        "<b>Court et clair</b> : qui j'appelle, qui je suis, ce que je veux. Épelle avec l'alphabet phonétique (fiche 48) ce qui est important (noms, indicatifs, coordonnées).",
        "<b>Mots-clés</b> : « ICI » (je suis), « À VOUS » (j'attends), « REÇU » (j'ai compris), « RÉPÈTE » (redis), « TERMINÉ » (fin d'échange).",
        "<b>Discrétion</b> : pas de noms privés ni de lieux sensibles sur une fréquence ouverte à tous ; la radio est publique.",
        "<b>Puissance minimale</b> : juste ce qu'il faut pour être entendu : tu économises la batterie (fiche DIY16) et tu gênes moins les autres.",
    ])
    s += [Sp(3)] + NotesBox(3, "Notes personnelles (indicatif, classe de licence, date d'examen)")

    # ------------------------------------------------------------------ plan de communication
    s += Fiche("r02", 8, "R02", "Plan de communication de crise : la méthode PACE", "Qui appelle qui, sur quoi, à quelle heure, et comment passer au moyen suivant", "méthode, à adapter")
    s += [Note("En bref.",
               "Un bon plan de communication tient sur une page et se prépare <b>avant</b> la crise. La méthode <b>PACE</b> (Principal, Alternatif, Contingence, Urgence) prévoit quatre moyens classés ; quand l'un ne répond plus, on passe au suivant. "
               "Le plan dit <b>qui</b>, <b>quoi</b> (le moyen), <b>quand</b> (l'heure de veille) et <b>où</b> (la fréquence ou le canal).")]
    s += [Sp(3), Img("pace_echelle.png", width=FW, max_h=60 * mm, caption="La méthode PACE : on ne dépend jamais d'un seul moyen. Les portées sont des ordres de grandeur.")]
    s += [H("Un exemple de plan à quatre niveaux"), Tab([
        ["Niveau", "Moyen", "Fréquence / canal", "Portée", "Fiches"],
        ["P : Principal", "Téléphone, SMS, messagerie", "Réseau mobile ou Wi-Fi", "Tant que le réseau marche", "25"],
        ["A : Alternatif", "PMR446 ou CB", "PMR canal 1 (à convenir), CB canal 19 ou autre canal convenu", "Quelques centaines de m à quelques km", "13, 10"],
        ["C : Contingence", "Radioamateur VHF/UHF ; Meshtastic / MeshCore", "145,500 MHz (appel FM) ou 433,500 MHz ; canal Meshtastic convenu", "5 à 50 km, davantage avec un relais ou un réseau maillé", "11, 23, 24, 35"],
        ["E : Urgence", "HF (NVIS, avec un émetteur-récepteur HF : l'UV-K1 ne fait que recevoir en HF) ; balise de détresse 406 MHz si vie en danger", "7110 kHz (LSB) en journée, 3760 kHz la nuit, 14 300 kHz (USB)", "Jusqu'à plusieurs centaines de km (NVIS) ou le monde (DX)", "1, 11, 27, 28"],
    ], [1.1, 1.8, 2.6, 1.8, 0.7]),
          P("Les fréquences de la ligne « Contingence » et « Urgence » viennent des réseaux de secours radioamateurs (fiche 27) : elles supposent un indicatif. Sans indicatif, reste sur les niveaux P et A, et sur les moyens libres du niveau C (Meshtastic).", st_cap), Sp(2)]
    s += [H("Préparer le plan")]
    s += Bul([
        "<b>Qui</b> : liste les personnes à joindre (famille, voisins, groupe), avec <b>un rôle</b> (« station relais », « veilleur ») et la radio de chacun.",
        "<b>Mêmes réglages pour tous</b> : même fréquence, même mode, même sous-ton (CTCSS) ; note-les sur une carte plastifiée rangée avec la radio et sur un papier gardé à côté de la radio (fiche 2).",
        "<b>Fenêtres de veille</b> : un exemple simple, une écoute de 10 minutes à heures fixes (par exemple 8 h, 12 h et 18 h). Hors fenêtre, on économise la batterie (fiche DIY16). Si personne ne répond, on retente à la fenêtre suivante, puis on passe au niveau d'après.",
        "<b>Point de rendez-vous</b> : un lieu de repli convenu si toutes les radios se taisent.",
        "<b>Mot de passe</b> : un mot ou une phrase de reconnaissance, pour être sûr de parler à la bonne personne.",
        "<b>Entraînement</b> : un essai de chaque niveau tous les mois ; un plan jamais testé échoue le jour où on en a besoin.",
    ])
    s += [H("Un message type en quatre lignes")]
    s += [Tab([
        ["Ligne", "Contenu", "Exemple"],
        ["1. Qui", "Mon nom ou mon indicatif, et à qui je parle", "« Ici Alpha Un pour Base »"],
        ["2. Où", "Mon lieu ou ma position", "« Au point de repli nord, sain et sauf »"],
        ["3. État et besoin", "Santé, besoin urgent", "« Deux personnes, une blessée légère, besoin d'eau »"],
        ["4. Suite", "Prochaine heure d'écoute et moyen de repli", "« Prochaine écoute à 18 h, PMR canal 1 puis 145,500 »"],
    ], [1.2, 3.4, 3.4]), Sp(2)]
    s += [H("Plan à remplir")]
    s += [Tab([
        ["Niveau", "Moyen", "Fréquence / canal", "Horaire de veille", "Qui"],
        ["P : Principal", "<br/><br/>", "", "", ""],
        ["A : Alternatif", "<br/><br/>", "", "", ""],
        ["C : Contingence", "<br/><br/>", "", "", ""],
        ["E : Urgence", "<br/><br/>", "", "", ""],
    ], [1.2, 2.0, 2.2, 1.6, 1.0])]
    s += [Note("Réseau et station de contrôle.", "Pour un groupe de plus de trois personnes, une <b>station de contrôle</b> (« base ») anime l'échange : elle appelle chaque station à tour de rôle, note ce qui est dit, relaie les messages importants et décide du passage au niveau suivant. "
                "Les autres ne parlent que quand on les appelle, sauf urgence.")]
    s += [Sp(3)] + NotesBox(3, "Notes personnelles (membres du groupe, essais, remarques)")
    return s
