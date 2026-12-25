# -*- coding: utf-8 -*-
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    # ---------------------------------------------------------------- FICHE 22
    s += Fiche("22", 4, "22", "Radiosondes", "Ballons météo : réception et suivi à 400 - 406 MHz", "vérifié en partie")
    s += [Note("En bref.",
               "Une radiosonde est un petit instrument à pile, emporté par un ballon météo, qui mesure l'atmosphère et envoie ses mesures par radio. Environ 800 à 900 sites dans le monde lancent des ballons, surtout pour les observations de 00 et 12 UTC (lancement environ une heure avant). "
               "La sonde mesure température, humidité et, selon le modèle, pression ; son GPS donne la position et, par ses déplacements, le vent. Elle émet en UHF vers 400 à 406 MHz (certains modèles à 1680 MHz). "
               "Le logiciel libre radiosonde_auto_rx scanne la bande, identifie les sondes, décode la télémétrie et publie les positions sur SondeHub."),
          Sp(4), Kpi([("400 - 406 MHz", "bande UHF des sondes"), ("~800 à 900", "sites de lancement"), ("00 et 12 UTC", "heures d'observation"), ("~100 à 150 g", "masse typique")])]
    s += [H("Le vol d'une radiosonde"), Img("p35_0.png", width=FW * 0.95),
          P("Valeurs typiques : ascension d'environ 1 h 30 à 5 m/s, éclatement entre 25 et 35 km d'altitude, puis descente d'une quarantaine de minutes sous parachute. Le vent fait dériver la sonde de plusieurs dizaines à plus de 100 km.", st_cap)]
    s += [H("Ce que mesure la sonde"), Tab([
        ["Grandeur", "Origine"],
        ["Température, humidité relative", "Capteurs embarqués"],
        ["Pression", "Capteur embarqué, mais certains modèles ne l'envoient pas"],
        ["Position", "GPS : latitude, longitude, altitude"],
        ["Vent", "Déduit des déplacements GPS"],
    ], [2.6, 5.4])]
    s += [H("De la sonde à tes données"), Img("p36_0.png", width=FW * 0.95)]
    s += [Tab([
        ["Élément", "Détail"],
        ["Ordinateur", "Raspberry Pi 3 ou plus récent, ou tout PC Linux"],
        ["Récepteur", "Clé RTL-SDR à oscillateur TCXO, correction de dérive (ppm) bien réglée (fiche 3)"],
        ["Plusieurs sondes à la fois", "Une clé n'en décode qu'une ; un Airspy (via KA9Q-Radio), un HydraSDR ou un SDRPlay couvre toute la bande"],
        ["Antenne", "Quart d'onde 400 - 406 MHz (tailles : fiche 1) ; une antenne 70 cm radioamateur convient probablement"],
        ["Plus de portée", "Préamplificateur et filtre passe-bande recommandés, de bons résultats sont possibles sans"],
    ], [2, 6]), Sp(3), Tab([
        ["Installation de radiosonde_auto_rx", "Détail"],
        ["Docker", "Probablement la plus simple"],
        ["Image Raspberry Pi", "Images préconfigurées, listées dans le wiki du projet"],
        ["Native", "Raspberry Pi OS (Bullseye) ou plus récent, Python 3.6 ou plus"],
        ["Configuration", "Fichier station.cfg : position de la station, plage de fréquences, envoi vers SondeHub (activé par défaut)"],
    ], [2.6, 5.4]), Sp(2),
        P("Les données envoyées à SondeHub sont sous licence CC BY-SA 2.0. L'interface web locale affiche l'état de la station, les vols passés et des diagrammes Skew-T.", st_cap)]
    s += [H("Le spectre : un pic par sonde"), Img("p37_0.png", width=FW * 0.9),
          P("Une sonde reste sur la même fréquence pendant tout le vol, avec une légère dérive : c'est ce qui permet à auto_rx de la suivre. Plusieurs sondes sont souvent actives ensemble.", st_cap)]
    s += [H("Quelles sondes ?"), Tab([
        ["Constructeur", "Modèles pris en charge"],
        ["Vaisala", "RS41-SG, RS41-SGP, RS41-SGM ; RS92-SGP, RS92-NGP"],
        ["Graw", "DFM-06, DFM-09, DFM-17"],
        ["Meteomodem", "M10, M20"],
        ["Intermet Systems", "iMet-4, iMet-54"],
        ["Lockheed Martin", "LMS6-400, LMS6-1680"],
        ["Meisei", "iMS-100, RS11G"],
        ["Autres", "MRZ-N1 et MP3-H1 (400 MHz, application Sonde MRZ), Meteosis MTS01, Changfeng CF-06, Changwang GTH-6, Meteolabor SRS-C50"],
    ], [2, 6]), Sp(2),
        P("Le niveau de prise en charge varie selon le modèle et la mesure (certains n'envoient pas la pression).", st_cap)]
    s += [H("Modulation et débit selon le type"), Tab([
        ["Sonde", "Modulation", "Débit", "Remarque"],
        ["Vaisala RS41", "GFSK", "4800 bauds", "La plus répandue en Europe, trame avec correction d'erreurs (Reed-Solomon)"],
        ["Vaisala RS92", "GFSK", "4800 bauds", "Ancien modèle, de moins en moins lancé"],
        ["Graw DFM-06, DFM-09, DFM-17", "GFSK", "2500 bauds", "Lancées surtout en Allemagne"],
        ["Meteomodem M10, M20", "GFSK", "9600 bauds", "Lancées en France par certains sites"],
        ["Autres modèles", "GFSK ou FSK", "voir le wiki", "Le wiki de radiosonde_auto_rx donne le détail de chaque modèle"],
    ], [2.4, 1.2, 1.4, 3.0]), Sp(2),
        P("Valeurs usuelles de mémoire : auto_rx détecte et identifie seul le type de sonde, tu n'as rien à régler. Elles servent à comprendre pourquoi une sonde est plus facile à décoder qu'une autre.", st_cap)]
    s += [H("Où sont lancées les sondes en France")]
    s += Bul([
        "<b>Sites de lancement de Météo-France</b> : Trappes (Yvelines), Brest-Guipavas, Bordeaux-Mérignac, Nîmes-Courbessac et Ajaccio (carte de la fiche 1). D'autres sites (Nancy, Lyon, Nice) apparaissent sur certaines listes : vérifie sur SondeHub s'ils lancent encore. Les observations sont faites à 00 et 12 UTC : les ballons partent environ une heure avant.",
        "<b>Pays voisins</b> : en Allemagne (Idar-Oberstein et d'autres sites), en Suisse (Payerne), au Royaume-Uni (Herstmonceux), en Espagne et en Italie : une sonde de ces sites peut passer au-dessus de la France.",
        "<b>Vérifier</b> : le tracker SondeHub (plus bas dans cette fiche) affiche les sites actifs et la <b>trajectoire prévue</b> des sondes déjà lancées ; la liste des sites change d'une année à l'autre.",
    ])
    s += [H("Stations de lancement autour de la France"), Tab([
        ["Station", "Pays", "Lancements (heure UTC)"],
        ["Trappes (Paris)", "France", "00 et 12"],
        ["Camborne", "Royaume-Uni", "00 et 12"],
        ["Castor Bay (Belfast)", "Royaume-Uni", "00"],
        ["Valentia", "Irlande", "00 et 12"],
        ["De Bilt", "Pays-Bas", "00"],
        ["Essen", "Allemagne", "00 et 12"],
        ["Munich", "Allemagne", "00 et 12"],
        ["Lindenberg", "Allemagne", "00, 06, 12 et 18"],
        ["Prague (Libuš)", "Tchéquie", "00, 06 et 12"],
        ["Udine", "Italie", "00 et 12"],
        ["A Coruña", "Espagne", "00 et 12"],
        ["Madrid", "Espagne", "00 et 12"],
        ["Casablanca", "Maroc", "00"],
    ], [2.6, 2.0, 3.4]), Sp(1),
        P("D'après l'annuaire des stations de SondeHub repris par liveearthviewer.com/balloons (lu le 14 juillet 2026) : c'est une sélection, pas la liste complète (les autres sites de Météo-France et Payerne n'y sont pas). "
          "Les heures sont celles de l'observation : le ballon part environ une heure avant.", st_cap)]
    s += [H("Avec l'UV-K1 / UV-K5 V3")]
    s += Bul([
        "Fusion (F4HWN v8) propose l'application <b>Sonde</b>, qui décode les M10, M20, MRZ et RS41 et trouve le type toute seule (fiche K16) ; le firmware GOGUFW ajoute <b>Sonde Find</b> et <b>Sonde MTS01</b> (fiche K13) ; et les applications communautaires <b>Sonde DFM17</b> pour les sondes Graw DFM17 et DFM09 et <b>Horus RX</b> pour les ballons amateurs Horus Binary (fiche K16) : elles décodent la trame directement dans la radio (identifiant, position, altitude, température).",
        "Sans application, la radio sert à entendre la sonde : FM étroite, fréquence relevée sur SondeHub, signal de type « sifflement » à bande étroite. Le décodage complet se fait avec la clé SDR et auto_rx.",
    ])
    s += [H("La télémétrie"), Img("p37_1.png", width=FW * 0.9), Sp(3),
          Code('{ "type":"RS41", "serial":"S1234567", "frame":3120, "datetime":"2026-10-15T11:02:14Z",\n  "freq":403.5, "lat":48.1234, "lon":2.3456, "alt":15234, "vel_v":5.1, "temp":-55.2, "humidity":4.3 }'),
          P("Exemple illustratif, valeurs inventées : altitude en mètres, vitesse verticale en m/s, température en °C.", st_cap)]
    s += [H("Suivre et récupérer"), Tab([
        ["Outil", "Usage"],
        ["SondeHub Tracker", "Carte en direct de toutes les sondes reçues : tracker.sondehub.org"],
        ["LiveEarthViewer (Balloons)", "Carte des sondes en vol d'après SondeHub (montée, descente ou plafond, par la vitesse verticale) et annuaire de 61 stations de lancement avec leurs heures ; la page d'une station donne la sonde la plus proche, sa distance et sa direction : liveearthviewer.com/balloons"],
        ["APRS-IS", "Positions consultables sur radiosondy.info et wettersonde.net"],
        ["ChaseMapper", "Suivi sur le terrain, en voiture, pour aller chercher la sonde"],
        ["Interface web auto_rx", "État de la station, vols passés, Skew-T"],
    ], [2, 6])]
    s += [H("Dépannage"), Tab([
        ["Symptôme", "Pistes"],
        ["Aucun signal", "Attendre un lancement proche (00 et 12 UTC), antenne dehors, vérifier TCXO et correction ppm"],
        ["Décodage intermittent", "Préamplificateur et filtre, antenne dégagée, clé éloignée de l'ordinateur"],
        ["Plusieurs sondes", "Ajouter des clés ou prendre un SDR large bande"],
        ["Pression absente", "Normal pour certains modèles"],
    ], [2, 6]), Sp(3),
        Note("À savoir.", "Recevoir est libre, mais sur le terrain n'entre pas dans une propriété privée et évite lignes électriques, grands arbres, plans d'eau et routes. Les sondes appartiennent aux services météo et portent souvent une étiquette indiquant que faire en cas de découverte. N'émets jamais sur ces fréquences.")]

    # ---------------------------------------------------------------- FICHE 23
    s += Fiche("23", 4, "23", "Capteurs sans fil : rtl_433", "Décodeur générique de capteurs 433 et 868 MHz, focus 868 MHz", "vérifié en partie")
    s += [Note("En bref.",
               "rtl_433 est un décodeur libre des capteurs sans fil des bandes ISM : surtout 433,92 MHz, mais aussi 868 MHz (SRD en Europe), 315, 345 et 915 MHz. Il fonctionne avec une clé RTL-SDR (ou tout SDR pris en charge par SoapySDR). "
               "Stations météo, thermostats, détecteurs et compteurs émettent en clair, sans appairage, de courts messages à intervalles réguliers ; rtl_433 les identifie parmi ses décodeurs (numérotés jusqu'à 386)."),
          Sp(4), Kpi([("868,3 MHz", "canal très courant"), ("250 kHz", "échantillonnage par défaut"), ("433,92 MHz", "fréquence par défaut"), ("386", "numéro de décodeur le plus élevé")])]
    s += [H("Comment ça circule"), Img("p39_0.png", width=FW * 0.95),
          P("La clé numérise la bande et envoie le signal brut (IQ) à rtl_433, qui détecte les impulsions, démodule, découpe les trames et les confronte à chaque décodeur. La plupart vérifient une somme de contrôle avant de publier. Antenne quart d'onde : tailles dans la fiche 1.")]
    s += [H("Installer et lancer"), Tab([
        ["Système", "Commande ou méthode"],
        ["Debian, Ubuntu", "sudo apt install rtl-433"],
        ["macOS", "brew install rtl_433"],
        ["FreeBSD", "pkg install rtl-433"],
        ["Docker", "Images communautaires (projet rtl_433_docker de hertzg)"],
        ["Sources", "docs/BUILDING.md dans le dépôt GitHub merbanan/rtl_433"],
        ["Premier essai", "rtl_433 -f 868.3M : laisser tourner quelques minutes, les capteurs n'émettent pas en continu"],
    ], [1.8, 6.2])]
    s += [H("La bande 868 MHz"), Img("p40_0.png", width=FW * 0.95),
          P("Chaque sous-bande impose un rapport cyclique maximal : à 1 %, un émetteur n'occupe pas le canal plus de 36 s par heure. Les capteurs envoient donc des messages très courts, souvent toutes les 30 à 60 s ou plus : de la patience.")]
    s += [H("Ce que l'on y trouve"), Tab([
        ["Famille", "Exemples (décodeur n°)", "Remarque"],
        ["Stations météo", "Bresser 5-en-1, 6-en-1, 7-en-1 (119, 172, 173) ; Fine Offset WS80 et WS90 (213, 244) ; Ecowitt, LaCrosse, TFA", "Version 868 MHz souvent vendue en Europe : vérifier le modèle"],
        ["Thermostats", "Eberle Instat 868r1 (358), Watts Vision (366)", "Watts Vision : 868,3 MHz"],
        ["Détecteurs", "Cavius, porte et fenêtre (368)", "868,7 MHz"],
        ["Compteurs", "Wireless M-Bus modes S, T, C, R, F (104 à 107, 238)", "Débit élevé : échantillonnage 1000 à 1200 kHz ; données parfois chiffrées"],
        ["Domotique", "Somfy io-homecontrol (189)", "Bidirectionnel, 868 MHz"],
    ], [1.3, 3.8, 2.9])]
    s += [H("Régler la réception"), Tab([
        ["Option", "Rôle"],
        ["-f 868.3M", "Fréquence d'écoute (défaut 433,92 MHz)"],
        ["-s 250k", "Échantillonnage (défaut 250 kHz) ; 1000k ou 1200k pour le wM-Bus"],
        ["-g 0", "Gain automatique ; si saturation ou silence, essayer des valeurs fixes"],
        ["-p 20", "Correction de dérive de la clé, en ppm (valeur d'exemple)"],
        ["-f 433.92M -f 868.3M -H 30", "Écoute alternée, changement toutes les 30 s (défaut 600 s)"],
    ], [2.6, 5.4]), Sp(2),
        P("Avec le saut de fréquence, les trames de l'autre bande passent inaperçues : une clé par bande est plus fiable.", st_cap)]
    s += [H("Comment les capteurs codent leurs bits"), Img("p41_0.png", width=FW * 0.8)]
    s += Bul([
        "La <b>modulation</b> (OOK, FSK) dit ce qui varie sur la porteuse ; le <b>codage</b> (NRZ, Manchester, PWM, PPM) dit comment les bits sont représentés.",
        "À 868 MHz, la FSK est souvent préférée à l'OOK, plus répandu à 433 MHz : meilleure tenue au bruit et à la distance.",
        "Une trame contient en général préambule, identifiant, mesures et somme de contrôle ou CRC, que rtl_433 vérifie et indique dans le champ mic.",
    ])
    s += [Tab([
        ["N°", "Décodeur 868 MHz", "Réglage indiqué"],
        ["104", "Wireless M-Bus, modes C et T, 100 kbit/s", "-f 868.95M -s 1200k"],
        ["105", "Wireless M-Bus, mode S", "-f 868.3M -s 1000k"],
        ["106, 107", "Wireless M-Bus, modes R et F", "Désactivés par défaut"],
        ["238", "Wireless M-Bus, mode T", "-f 868.3M -s 1000k"],
        ["358", "Eberle Instat 868r1", "-"],
        ["366", "Watts Vision (thermostat)", "-f 868.3M"],
        ["368", "Cavius (détecteur porte et fenêtre)", "-f 868.7M"],
    ], [1, 4, 3]), Sp(3),
        Code('{ "time":"2026-10-14 07:12:03", "model":"Bresser-6in1", "id":12345678, "channel":0,\n  "battery_ok":1, "temperature_C":14.2, "humidity":71, "mic":"CRC" }'),
        P("Exemple illustratif, valeurs inventées. Les champs varient selon le capteur ; -M level ajoute le niveau de signal.", st_cap)]
    s += [CondPageBreak(55 * mm), H("Les capteurs de pression des pneus (TPMS)")]
    s += [P("Depuis 2014, toute voiture neuve vendue dans l'Union européenne surveille ses pneus. Dans la plupart, un petit capteur à pile est vissé sur la valve de chaque roue "
            "et envoie par radio la pression et la température au calculateur. On les reçoit très bien au bord d'une route ou sur un parking.")]
    s += [Tab([
        ["Point", "Détail"],
        ["Fréquence", "433,92 MHz en Europe (315 MHz en Amérique du Nord et en Asie)"],
        ["Signal", "Salve très courte (quelques millisecondes) en FSK ou en OOK, codage Manchester, environ 10 à 20 kbit/s ; identifiant du capteur sur 28 à 32 bits, pression, température, état de la pile, CRC"],
        ["Rythme", "Rien à l'arrêt ; une salve environ toutes les minutes quand la voiture roule, et tout de suite si la pression change vite"],
        ["Sur le waterfall", "Des points brefs, souvent en double ou en triple, un peu partout autour de 433,92 MHz ; une voiture qui passe en laisse quatre groupes (une par roue)"],
        ["Décoder", "rtl_433 (clé SDR, réglage par défaut sur 433,92 MHz) reconnaît une vingtaine de familles (Schrader, Toyota, Ford, Renault, Citroën…) ; sur l'UV-K1, l'application TPMS EU (fiche K16)"],
    ], [1.4, 6.6]), Sp(2),
        Note("Vie privée.", "L'identifiant d'un capteur ne change jamais : il permettrait de suivre une voiture. Écouter pour comprendre est sans risque ; ne garde ni ne publie les identifiants des voitures des autres.")]
    s += [H("Commandes utiles"), Tab([
        ["Commande", "Effet"],
        ["rtl_433 -f 868.3M", "Écoute 868,3 MHz et affiche les messages décodés"],
        ["rtl_433 -f 868.3M -F json -M level -M protocol", "Sortie JSON avec niveau et numéro de protocole"],
        ["rtl_433 -f 868.3M -s 1000k -R 105", "Uniquement le décodeur 105 (wM-Bus mode S)"],
        ["rtl_433 -f 868.3M -F mqtt://localhost:1883", "Publie sur MQTT (Home Assistant, Node-RED)"],
        ["rtl_433 -f 868.3M -A", "Analyseur d'impulsions pour un signal inconnu"],
        ["rtl_433 -f 868.3M -S unknown", "Enregistre les signaux non décodés"],
        ["rtl_433 -r capture.cu8", "Relit une capture sans matériel"],
        ["rtl_433 -f 868.3M -T 300", "S'arrête après 300 s"],
    ], [3.6, 4.4]), Sp(2),
        P("Autres sorties : csv, influx, kv, syslog, http. Le décodeur générique -X permet de décrire soi-même un protocole simple.", st_cap)]
    s += [H("Dépannage"), Tab([
        ["Symptôme", "Pistes"],
        ["Aucun message", "Attendre plusieurs minutes, rapprocher l'antenne, vérifier la fréquence réelle du capteur"],
        ["Bruit sans décodage", "Gain trop fort ou trop faible : -g 0 puis valeurs fixes"],
        ["Fréquence décalée", "Corriger avec -p ou prendre une clé TCXO"],
        ["Parasites", "Éloigner la clé de l'ordinateur (rallonge USB), soigner l'alimentation"],
        ["Signal inconnu", "-A et -S unknown, puis demande sur le dépôt GitHub avec la capture"],
    ], [2, 6]), Sp(3),
        Note("À savoir.", "Recevoir est en général permis, mais les données des capteurs de tes voisins (compteurs, alarmes, thermostats) restent privées : ne les publie pas et ne les exploite pas. N'émets jamais pour rejouer une commande (volet, porte, alarme) : c'est une intrusion. Pour aller plus loin : dépôt merbanan/rtl_433, Home Assistant, Node-RED, InfluxDB et Grafana.")]

    return s
