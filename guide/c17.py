# -*- coding: utf-8 -*-
"""Fiches 24 (Meshtastic) et 17 (MeshCore)."""
from lib import *


def story():
    s = []
    # ==== Meshtastic
    s += Fiche("24", 4, "24", "Meshtastic", "Réseau maillé LoRa : principe, rôles, réglages UE 868 MHz, mise en route", "vérifié en ligne")
    s += [Note("En bref.",
               "Meshtastic est un firmware libre qui transforme une petite carte LoRa (Heltec, LilyGO T-Beam ou T-Deck, RAK, Seeed XIAO) en messagerie sans Internet ni antenne-relais, pilotée depuis un téléphone. "
               "Chaque carte est un nœud : il envoie ses messages, et relaie ceux des autres. Il ne parle pas à MeshCore (fiche 25), même si les deux utilisent la même modulation LoRa. "
               "En Europe, il vit dans la sous-bande SRD 869,4 - 869,65 MHz, à côté des capteurs 868 MHz de la fiche 23."),
          Sp(3), Kpi([("869,5 MHz", "centre de la sous-bande UE (869,4 - 869,65)"), ("10 %", "durée d'émission max."), ("27 dBm", "puissance max. (500 mW)"), ("3 / 7", "sauts par défaut / maximum")]), Sp(3)]
    s += [Img("mesh_principe.png", width=FW * 0.8)]
    s += [H("Comment un message voyage"), Img("mt_flood.png", width=FW * 0.8)]
    s += Bul([
        "<b>Inondation gérée (managed flooding)</b> : un nœud qui entend un paquet nouveau le réémet une fois, sauf s'il a déjà entendu un autre nœud le faire. Plus un nœud est loin de l'émetteur (signal faible), plus il réémet tôt, pour que le paquet avance vite.",
        "<b>Limite de sauts (hop limit)</b> : 3 par défaut, 7 au maximum. Chaque relais retire un saut ; à zéro, le paquet est reçu mais n'est plus réémis. Monter la limite charge le réseau : garde 3 sauf besoin réel.",
        "<b>Messages directs</b> : depuis la 2.6, le premier message à un contact est inondé pour apprendre la route ; les suivants suivent le voisin appris, ce qui réduit l'encombrement.",
        "<b>Chiffrement</b> : chaque canal est chiffré en AES par une clé (PSK) partagée par tous ses membres ; le canal par défaut a une clé publique connue de tous. Les messages directs utilisent un chiffrement à clé publique (à vérifier selon ta version).",
    ])
    s += [H("Rôles d'un nœud (réglage Device Role)"), Tab([
        ["Rôle", "Comportement", "À utiliser pour"],
        ["CLIENT", "Relaie un paquet seulement si personne ne l'a fait", "Usage normal avec le téléphone (par défaut)"],
        ["CLIENT_MUTE", "Participe mais ne relaie pas", "Nœuds qui ne doivent pas charger le réseau"],
        ["CLIENT_BASE", "Relaie le trafic des nœuds favoris", "Nœud bien placé (toit, grenier) pour tes autres nœuds"],
        ["ROUTER", "Relais d'infrastructure : réémet chaque paquet une fois, visible dans la liste", "Point haut stratégique, avec parcimonie"],
        ["ROUTER_LATE", "Réémet après tous les autres", "Couvrir une zone d'ombre locale"],
        ["REPEATER", "Comme ROUTER mais masqué ; déprécié depuis la 2.7.11", "Déconseillé pour de nouvelles installations"],
        ["TRACKER / SENSOR", "Priorité à la position / à la télémétrie", "Suivre une personne ou un objet ; mesures à faible énergie"],
        ["TAK, TAK_TRACKER, LOST_AND_FOUND, CLIENT_HIDDEN", "Cas spéciaux : ATAK, retrouver un appareil, discrétion", "Usages particuliers"],
    ], [1.5, 3.9, 2.6]), Sp(2),
        P("Trop de routeurs dégradent un réseau : un seul bon point haut vaut mieux que dix routeurs au sol.", st_cap)]
    s += [H("Réglages en Europe"), Tab([
        ["Région", "Fréquences", "Durée d'émission", "Puissance max."],
        ["EU_868", "869,4 - 869,65 MHz", "10 %", "27 dBm"],
        ["EU_N_868", "869,4 - 869,65 MHz (canal étroit)", "10 %", "27 dBm"],
        ["EU_866", "865,6 - 867,6 MHz", "2,5 % (10 % pour ROUTER et ROUTER_LATE)", "27 dBm"],
        ["EU_433", "433,0 - 434,0 MHz", "10 %", "10 dBm"],
    ], [1.2, 3.0, 2.2, 1.6]), Sp(2),
        Tab([
        ["Réglage", "Valeur et remarque"],
        ["Préréglage (modem preset)", "LONG_FAST par défaut (250 kHz, SF 11, CR 4/5). Échelle de SHORT_TURBO (rapide, courte portée) à LONG_MODERATE / LONG_SLOW (lent, longue portée). Les « TURBO » (500 kHz) sont limités selon la région"],
        ["Préréglages étroits", "NARROW_FAST / SLOW (62,5 kHz) pour EU_N_868 ; LITE_FAST / SLOW (125 kHz) pour EU_866 ; TINY (15,6 kHz) réservé aux régions radioamateur 2 m et aux cartes à TCXO"],
        ["Créneau de fréquence (slot)", "Si 0, déduit du nom du canal principal. Tous les nœuds doivent avoir le même créneau"],
        ["Hop limit / puissance", "3 sauts ; puissance 0 = maximum légal par défaut de la région"],
    ], [2.0, 6.0]), Sp(2),
        P("Les nœuds doivent partager la même région, le même préréglage, le même créneau et la même clé de canal pour se parler. La puissance affichée par le firmware est un plafond du logiciel, pas la limite légale de ton pays.", st_cap)]
    s += [Img("duty10.png", width=FW * 0.72)]
    s += [H("Mise en route"), Img("mt_setup.png", width=FW * 0.8)]
    s += Bul([
        "Flasher la carte avec l'outil web de meshtastic.org, définir la <b>région</b> (tant qu'elle n'est pas fixée, le nœud n'émet pas), puis appairer l'application Android ou iOS par Bluetooth.",
        "Ne mets jamais une carte sous tension sans son antenne : l'étage d'émission peut être endommagé. Antenne quart d'onde vers 869 MHz : voir la fiche 1.",
        "Les cartes à processeur nRF52 (RAK4631) consomment le moins ; les cartes ESP32 (Heltec V3) sont moins chères mais s'épuisent plus vite.",
        "Vie privée : les diffusions de position et de télémétrie consomment du temps d'antenne. Garde des intervalles longs ; en public, évite d'afficher ta position précise.",
    ])
    s += [H("Ce qui change avec la 2.8 (version préliminaire vue en ligne)")]
    s += Bul([
        "Nouveaux nœuds aux États-Unis : préréglage par défaut LONG_TURBO au lieu de LONG_FAST. Les deux ne se reçoivent pas : pour rejoindre un réseau LONG_FAST, rechoisis ce préréglage.",
        "Identifiant de nœud tiré de la clé publique (plus de l'adresse MAC), signature des paquets, télémétrie et position désactivées par défaut, gestion du trafic (anti-doublons, limitation) et nouvelles régions radioamateur (70 cm, 1,25 m, 2 m).",
        "La page consultée donnait la 2.8.0 en alpha et la 2.8.1 comme dernière publication, sans date : vérifie la version stable avant de flasher.",
    ])
    s += [H("Écouter avec l'UV-K1 / UV-K5 V3 et la clé SDR")]
    s += Bul([
        "<b>UV-K1</b> : inutile. La modulation LoRa (chirps) ne se démodule pas en FM ou AM ; la radio ne montre qu'une activité. GOGUFW Messenger (fiche K13) est l'équivalent pour les radios, en FSK.",
        "<b>Clé RTL-SDR</b> : un waterfall centré sur 869,5 MHz (SDR++ ou GQRX) montre les paquets sous forme de petits traits inclinés. Ils ne se décodent pas avec rtl_433 (fiche 23) ; on les lit avec un nœud Meshtastic.",
    ])
    s += [Note("Légalité.", "Ce sont des émissions : la sous-bande 869,4 - 869,65 MHz impose 10 % de cycle d'émission et 500 mW e.r.p. (27 dBm) ; gain d'antenne et pertes de câble comptent. Un indicatif radioamateur ne donne aucun droit supplémentaire sur cette bande ; les messages chiffrés ne sont pas admis sur les bandes radioamateur. Vérifie les règles de ton régulateur.")]
    s += [Sp(3)] + NotesBox(5, "Notes personnelles (matériel, canal, réglages de ton réseau local)")
    s += [P("Sources : documentation Meshtastic (LoRa Configuration, Device Config), notes de version du firmware, guides communautaires.", st_cap)]

    # ==== MeshCore
    s += Fiche("25", 4, "25", "MeshCore", "Réseau maillé LoRa à répéteurs : rôles, routage par chemin, réglages, mise en route", "vérifié en ligne")
    s += [Note("En bref.",
               "MeshCore est un autre firmware libre de messagerie LoRa, conçu pour de plus grands réseaux. Au lieu de faire relayer chaque message par tous les nœuds, il sépare les rôles : les <b>appareils personnels (companions)</b> envoient et reçoivent, des <b>répéteurs</b> dédiés relaient, un <b>serveur de salon</b> garde les messages pour les absents. "
               "Le premier message à un contact est inondé pour découvrir le chemin ; les suivants le suivent. MeshCore ne parle pas à Meshtastic (fiche 24) : les deux systèmes ne se mélangent pas sur un même réseau."),
          Sp(3), Kpi([("64", "sauts max. (chemin direct)"), ("3", "rôles : companion, répéteur, salon"), ("868 MHz", "version Europe de la carte"), ("1 octet", "identifiant d'un répéteur dans le chemin")]), Sp(3)]
    s += [H("Les trois rôles"), Img("mc_roles.png", width=FW * 0.74)]
    s += [Tab([
        ["Rôle", "À quoi il sert", "À savoir"],
        ["Companion", "Ton appareil personnel, appairé au téléphone en Bluetooth", "Ne relaie pas le trafic des autres. Deux companions à portée se parlent directement"],
        ["Repeater (répéteur)", "Infrastructure : relaie les paquets", "Ne reçoit ni n'envoie de messages personnels ; à poser en hauteur (toit, fenêtre), avec alimentation et antenne"],
        ["Room Server (salon)", "Conserve l'historique et le remet à ceux qui étaient hors ligne", "Connexion anonyme limitée en fréquence"],
    ], [1.5, 3.0, 3.5]), Sp(2),
        P("Le rôle est fixé par le firmware : pour en changer, il faut reflasher la carte. Commence par un companion ; ajoute l'infrastructure ensuite.", st_cap)]
    s += [H("Comment un message trouve son chemin"), Img("mc_routing.png", width=FW * 0.86)]
    s += Bul([
        "<b>1. Découverte</b> : sans chemin connu, le message est inondé. Chaque répéteur qui le retransmet y ajoute son identifiant d'un octet.",
        "<b>2. Retour du chemin</b> : le destinataire renvoie ce chemin inversé à l'envoyeur, qui le garde pour ce contact.",
        "<b>3. Chemin direct</b> : les messages suivants portent le chemin. Chaque répéteur vérifie si l'octet de tête est le sien : si oui, il le retire et transmet ; sinon il reste silencieux.",
        "<b>Auto-réparation</b> : si aucun accusé de réception n'arrive après plusieurs essais, le chemin est effacé et le message repart en inondation.",
        "<b>Filtres</b> : un répéteur ignore un paquet qu'il a déjà vu ou dont le chemin atteint sa limite <i>flood_max</i> (réglable de 0 à 64). Un délai aléatoire, lié au temps d'émission, décale les retransmissions (ordre exact à vérifier dans la documentation MeshCore) ; entendre un doublon annule sa propre retransmission.",
    ])
    s += [H("Adverts : se faire connaître"), Tab([
        ["Type", "Portée", "Usage"],
        ["Advert Zero Hop", "Voisins directs seulement ; les répéteurs ne la retransmettent pas", "Annoncer sa présence localement"],
        ["Advert Flood", "Tout le réseau, retransmis par les répéteurs", "Se faire découvrir au loin, à utiliser avec parcimonie"],
    ], [1.6, 3.2, 3.2]), Sp(2),
        P("La découverte passive prend 2 à 5 minutes ; le bouton « radio » de l'appli force une annonce. Depuis la 1.16.0, l'intervalle d'annonce inondée par défaut est de 47 h (12 h avant), et flood.max.advert limite ces annonces à 8 sauts par défaut.", st_cap)]
    s += [H("Réglages radio en Europe"), Tab([
        ["", "Valeur", "Remarque"],
        ["Bande", "Carte 868 MHz (Europe) ; 433 MHz possible", "Choisis la bonne variante de carte à l'achat"],
        ["Exemple (Essex Ham)", "869,618 MHz, 62,5 kHz, SF 8, CR 8", "Les réglages varient d'un réseau à l'autre : un groupe tchèque publie 869,525 MHz, SF 7, CR 5. Demande ceux de ton réseau local"],
        ["Largeur de bande", "62,5 kHz par défaut", "Plus étroit que Meshtastic LONG_FAST (250 kHz)"],
        ["Cycle d'émission", "Réglable de 1 à 100 %, 50 % par défaut", "En Europe, la limite est de 10 % : abaisse-le (voir le schéma de la fiche 24)"],
        ["Répétition client (EU)", "869,495 MHz depuis la 1.16.0", "Remplace 869,0 MHz"],
    ], [1.6, 2.8, 3.6]), Sp(2),
        P("Tous les nœuds du réseau doivent avoir exactement la même fréquence, la même largeur de bande, le même SF et le même CR.", st_cap)]
    s += [H("Mise en route"), Img("mc_setup.png", width=FW * 0.8)]
    s += Bul([
        "<b>Flasher</b> depuis flasher.meshcore.io avec Chrome ou Edge (WebSerial ; Firefox et Safari ne le gèrent pas). Branche l'antenne <b>avant</b> d'alimenter la carte, utilise un câble de données, et maintiens le bouton boot au branchement si la carte n'est pas détectée. Choisis le modèle, la variante « Companion », puis Flash (1 à 2 minutes).",
        "<b>Appli mobile</b> : MeshCore sur Android et iOS (l'appli Meshtastic ne marche pas). Appairage Bluetooth avec le code affiché sur l'écran. Il existe aussi des clients web communautaires ; la carte des nœuds actifs est sur map.meshcore.io.",
        "<b>Canaux</b> : un canal public existe au départ ; pour un canal privé, partage un code ou un QR code (Channels, puis Add Channel), ou rejoins un canal « hashtag » comme #tonreseaulocal. Nomme clairement tes canaux.",
        "<b>Matériel courant</b> : Heltec LoRa 32 V3, RAK4631, Seeed Wio Tracker L1, SenseCAP T1000-E, Seeed XIAO ESP32-S3 avec SX1262, LilyGO T-Deck. Les cartes nRF52 durent plusieurs semaines sur batterie, les ESP32 quelques jours.",
        "<b>Répéteur</b> : à poser le plus haut possible, avec une bonne antenne. Un répéteur mal placé n'aide pas ; deux bien placés suffisent souvent.",
    ])
    s += [H("Meshtastic ou MeshCore ?"), Tab([
        ["", "Meshtastic (fiche 24)", "MeshCore"],
        ["Routage", "Inondation gérée ; messages directs : route apprise depuis la 2.6", "Inondation une fois, puis chemin mémorisé ; retour à l'inondation si l'ACK manque"],
        ["Sauts", "3 par défaut, 7 maximum", "Jusqu'à 64"],
        ["Rôles", "Tous les nœuds relaient (réglable)", "Companion ne relaie pas ; répéteurs dédiés"],
        ["Bruit de fond", "Position, télémétrie et infos de nœud périodiques", "Annonces à longs intervalles, peu de diffusions automatiques"],
        ["Applications", "Android, iOS, web, CLI Python, ATAK, MQTT, Home Assistant", "Android, iOS, clients web communautaires, T-Deck, Home Assistant"],
        ["Plutôt pour", "Débuter, petit groupe, beaucoup de documentation, GPS et télémétrie", "Réseau plus grand et planifié, livraison confirmée, répéteurs en hauteur"],
    ], [1.1, 3.4, 3.5]), Sp(2),
        P("Les deux utilisent les mêmes cartes : passer de l'un à l'autre se fait en reflashant. Points faibles de MeshCore signalés par des utilisateurs : documentation courte, appairage Bluetooth parfois capricieux, partage de canaux peu clair, et un companion placé entre deux autres ne relaie rien, ce qui ressemble à une panne.", st_cap)]
    s += [H("Versions")]
    s += Bul([
        "Publication 1.16.0 (6 juin 2026) : variables flood.max.unscoped et flood.max.advert, préambule plus long aux faibles SF, ACK étendus sur 6 octets (mets à jour les <b>répéteurs d'abord</b>), économies d'énergie, nouvelles cartes (T-Echo Card, T-Impulse Plus, Station G3, Heltec Mesh Node T1, nouvelles variantes XIAO S3), annonce inondée toutes les 47 h.",
    ])
    s += [Note("Légalité.", "Les règles de la fiche 24 s'appliquent aussi : 10 % de cycle d'émission, 500 mW e.r.p., pas de message chiffré sur les bandes radioamateur. L'écoute du trafic d'autres personnes ne se divulgue pas.")]
    s += [Sp(3)] + NotesBox(4, "Notes personnelles (répéteurs du coin, canaux, réglages locaux)")
    s += [P("Sources : notes de version MeshCore 1.16.0, wiki EastMesh (routage), guides communautaires, comparatifs publiés en 2026.", st_cap)]
    return s
