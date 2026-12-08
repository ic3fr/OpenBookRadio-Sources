# -*- coding: utf-8 -*-
"""Chapitre 9 : fiches matériel de l'UV-K1 (commandes, multiboot, firmwares, puces)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("k01", 9, "K01", "Commandes extérieures de l'UV-K1", 'Face avant, côtés et dessus : le rôle de chaque repère', 'schéma du fabricant')
    s += [Sp(1),
          Img("uvk1_exterieur.png", width=FW * 0.8, max_h=92 * mm, caption="Face avant, côtés et dessus de l'UV-K1 (schéma du fabricant, légendes en anglais)."),
          Tab([
        ["Repère (anglais)", "Rôle"],
        ["Indicator", "Voyant : rouge en émission, vert en réception, bleu pendant la charge et éteint quand la batterie est pleine."],
        ["Power / Volume Switch", "Bouton du dessus : tourné vers la droite il allume la radio et monte le volume ; vers la gauche il baisse le volume puis éteint."],
        ["Jacklight", "Lampe de poche intégrée, au-dessus de l'écran."],
        ["MENU / Confirm, flèches, EXIT", "Navigation dans les menus. Les flèches gauche et droite servent de NAV dans les applications overlay. EXIT quitte."],
        ["Keypad", "Clavier numérique : les fonctions secondaires dépendent du firmware (fiche K08)."],
        ["PTT, Side Key 1, Side Key 2", "Émission, et deux touches latérales programmables."],
        ["MIC / SP jack", "Prise casque et micro (accessoires et adaptateurs de décodage)."],
        ["USB-C", "Charge et liaison avec l'ordinateur ou le smartphone."],
    ], [2.4, 5.6]), Sp(3)]
    s += Fiche("k02", 9, "K02", 'Multiboot : plusieurs firmwares dans la même radio', 'Depuis F4HWN v6 : emplacements, mémoire flash, changement de firmware', 'doc. en ligne')
    s += [Sp(1),
          Note("Depuis la version 6 de F4HWN.", "La mémoire flash externe garde une sauvegarde « Main » (le premier firmware installé) et <b>quatre emplacements</b> pour d'autres firmwares ou éditions, chacun avec sa banque de configuration. Chaque image est vérifiée avant d'être restaurée. "
               "On change de firmware sans ordinateur : radio éteinte, <b>MENU</b> maintenu pendant l'allumage, relâche quand l'écran multiboot apparaît, <b>UP / DOWN</b> pour choisir, <b>MENU</b> pour restaurer, <b>EXIT</b> pour sortir sans rien changer. "
               "<b>Ne coupe jamais l'alimentation pendant une restauration</b> : la flash interne resterait à moitié écrite. Répartition courante : Main = une Fusion sûre, un emplacement Fusion pour tous les jours, un emplacement Service pour copier des radios et sauvegarder la flash (fiche K08), les autres pour essayer un firmware de la communauté (Sonic, Falcon…). <b>Depuis la v7</b>, chaque emplacement a aussi sa zone de ressources de 16 Ko (polices, textes des menus, QR codes), écrite par UV Studio avec le firmware ; un firmware v7 ne s'installe dans un emplacement que si le firmware principal est déjà en v7 (fiche 8)."), Sp(2),
          Img("multiboot_map.png", width=FW * 0.85, max_h=58 * mm, caption="Organisation de la mémoire en v7 : la flash externe garde Main et 4 emplacements, chacun avec sa zone de ressources de 16 Ko et sa banque de configuration ; calibration, logo, journal et applications sont partagés. Le choix recopie une image dans la flash interne."), Sp(2)]
    s += [H("Les firmwares qui vont dans le multiboot"), Tab([
        ["Firmware", "Multiboot", "Applications overlay", "Fiche"],
        ["Fusion et Service (F4HWN v7)", "oui : c'est lui qui le fournit", "Fusion : oui (F + 7) ; Service : non", "K08, K10"],
        ["GOGUFW 5.0.2", "oui : un seul .bin (exécutable et ressources), pour le flashage direct et pour un emplacement", "oui (F + 7)", "K13"],
        ["Brass v2.0 (ex-NR7Y CW)", "oui depuis v2.0 ; changer de banque (SetCfg) redémarre la radio", "oui (F + 7)", "K14, M03"],
        ["F4HWN Si4732 (IOTCU)", "oui avec les fichiers « MB »", "non vérifié", "K15"],
        ["Sonic V76 (et SPOC V83)", "oui (Sonic 10K : en conflit)", "non", "K12"],
        ["Falcon 4.0.0", "oui : tous les Falcon d'une même radio passent en V4 ensemble ; à mettre dans un emplacement libre avec UV Studio, puis l'installation se termine seule au démarrage", "ses applications Falcon (F + 5)", "K11, M04"],
        ["N7SIX ApeXLabs 7.6.13", "oui", "oui (F + 7)", "livret AltFw"],
        ["F4HWN 8K (busybin)", "oui", "en partie (API 3 ou moins)", "livret AltFw"],
        ["CECHWN 7.1.8, Look4Sat L4S 2.0.2, TechnikWeber (bêta)", "oui (vérifié dans leurs sources)", "oui ; CECHWN : API 5 (CW Decode)", "K15, livret AltFw"],
    ], [2.2, 3.0, 1.6, 1.2]), Sp(1),
        P("<b>Ne vont pas dans le multiboot</b> : Karina, KA50, KA52, KA52M, PrepperRadio, Calypso, HAWK, Matoz, deltafw et Dondji. Ils <b>remplacent tout le firmware</b>, multiboot compris : "
          "les emplacements restent dans la mémoire, mais on ne peut plus les choisir tant qu'on n'a pas reflashé un firmware à multiboot. <b>Non vérifié</b> : BD1AHN, E25WOP. "
          "Détails, versions et liens : livret des firmwares alternatifs (FrBookUVK1-K5V3-AltFw)."),
        Note("Attention.", "Ni UV Studio ni la radio ne vérifient qu'un firmware mis dans un emplacement sait gérer le multiboot. Si tu bascules sur un firmware sans multiboot, "
             "MENU à l'allumage ne fait plus rien : reflashe un firmware à multiboot (Fusion, par exemple) avec un outil de flashage ; il se recopie dans Main et les emplacements 1 à 4 réapparaissent, intacts."), Sp(3)]
    s += Fiche("k03", 9, "K03", 'Les firmwares du guide : choisir, flasher, sauvegarder', 'Fusion, Service, GOGUFW, Brass, Sonic, Falcon, N7SIX ApeXLabs, et comment les installer', 'vérifié en ligne')
    s += [H("Les firmwares du guide"), Tab([
        ["Firmware", "Ce que c'est", "À retenir", "Vérifié"],
        ["Fusion (F4HWN)<br/>fiches K08 et K10", "Édition de tous les jours du projet d'Armel (F4HWN) et muzkr pour UV-K1 et UV-K5 V3. Version 7.0.0 (18 novembre 2026) : elle contient maintenant les applications overlay (64 emplacements, API 4).",
         "Se flashe uniquement avec UV Studio à jour (firmware puis ressources), pilote CHIRP livré avec chaque version, spectre, APRS, RescueOps. Applications lancées par F + 7 : liste complète en K16 (ATIS RX, Sig Finder, APRS, SSTV, sondes...). Menu caché 76/77 SetNav : régler UP/DOWN ou LEFT/RIGHT selon le modèle.", "En ligne"],
        ["Service (F4HWN)<br/>fiche K08", "Deuxième édition de la v7 : maintenance et copie (remplace Transfer).",
         "AirCopy (copie des canaux et réglages d'une radio à l'autre, par radio ou par câble ; PTT + touche latérale 2 à l'allumage), Beam (envoi d'un canal), sauvegarde et restauration de la flash externe, retour au firmware d'usine avec UV Studio. Pas d'applications. Utile pour un club.", "En ligne"],
        ["GOGUFW<br/>fiche K13", "Fork de F4HWN 7.0.0 Fusion depuis la 5.0.0, version stable 5.0.2. UV-K1 et UV-K5 V3 seulement.",
         "Messenger : messages texte en FSK entre radios GOGUFW. Aussi HEARD, Range Check, CALLTX et spectre jusqu'à 1024 échantillons, ACARS RX et APRS en applications. 48 emplacements d'applications, API 4. Module CHIRP dédié, image « multiboot ».", "En ligne"],
        ["Brass (ex-NR7Y CW)<br/>fiche K14", "Firmware CW (Morse) de NR7Y, nommé Brass depuis la v2.0, basé sur le code v6.x de F4HWN : multiboot et applications overlay. UV-K1 et UV-K5 V3, version 2.0.",
         "Manipulateur iambic automatique (modes A, B, Ultimatic, Bug), paddle sur PTT / Side1 ou externe, macros enregistrées, mode Code Practice, RIT / XIT, décodage CW affiché. Long 0 : FM, AM, USB, CW ; long 5 : oscillateur d'entraînement ; long 7 : break-in.", "Doc. en ligne"],
        ["Sonic (Robby69400)<br/>fiche K12", "Fork de F4HWN avec du code de NTOIVOLA, egzumer et Dual Tachyon. Versions Sonic 1K, 4K et 10K. UV-K1 (USB-C) et versions RS232. Version V76 (15 novembre 2026), et SPOC V83 : récepteur POCSAG autonome qui balaie jusqu'à 30 canaux (29 novembre 2026). Dépôt : github.com/Robby69400/Sonic.",
         "Spectre à ~300 canaux/s avec 50 listes de scan et 50 bandes personnalisées (CHIRP), ULTRA WATCH ~600 canaux/s, historique de 200 détections, close call, pas de menu caché. Pas d'applications ; logo et calibration à gérer avec F4HWN.", "Manuel"],
        ["Falcon<br/>fiche K11", "Falcon 4K v4.0.0 (19 novembre 2026, dérivé de Sonic, compatible F4HWN v7 et UV Studio). UV-K5 V3 et UV-K1. Dépôt github.com/P-E-lab/Falcon-firmware-UV-K1-K5v3, Apache 2.0.",
         "Spectre et Sentinel (LIST, BAND, RANGE), cascade, zoom et SKIP MEM, historique de 200 détections, pages MESSAGES et POCSAG, veille Full Watch (4 canaux prioritaires) ou multiliste, mode Falcon discret, VOX, radio FM. Installation automatique en un fichier.", "Guide FR 4.0.0"],
        ["N7SIX ApeXLabs<br/>livret AltFw", "Fork de F4HWN par N7SIX, édition ApeXLabs v7.6.13 (14 novembre 2026) = applications overlay de F4HWN (celles de la v6) + waterfall ApeX. UV-K1 et UV-K5 V3. Dépôt github.com/N7SIX/UV-K1Series_ApeX-Edition_v7.6.0, Apache 2.0 avec NOTICE.",
         "Waterfall en temps réel dans le spectre ; applications overlay de F4HWN (F + 7, 48 emplacements ; KISS TNC pas encore utilisable) ; décodage Morse et texte tapé envoyé en Morse ; Roger MDC-1200 (trois vraies salves FFSK, émission seulement) ; multiboot ; module CHIRP dédié. À ne pas confondre avec Brass.", "Notes de version"],
    ], [1.3, 2.4, 4, 0.8])]
    s += [H("Flasher et sauvegarder")]
    s += Bul([
        "<b>UV Studio</b> (armel.github.io/uvstudio, version 3.0.0, à jour pour la v7, fiche 8), dans Chrome, Edge, Brave, Opera ou Firefox 151 et plus, sur ordinateur : flash en mode DFU, sauvegarde de la calibration, Live Viewer (écran de la radio sur l'ordinateur), page Apps pour les applications.",
        "<b>Sauvegarde de la calibration tout de suite après le premier flash.</b> Elle est propre à ta radio et se restaure avant de revenir au firmware d'origine.",
        "<b>CHIRP</b> (fiche 7) : utilise le pilote livré avec la version flashée (pilote GOGUFW pour GOGUFW). Un pilote d'une autre version lit mal les réglages.",
        "<b>quansheng_toolkit</b> (libre, Apache 2.0) : lecture et écriture des canaux, calibration et flash DFU avec liste de firmwares compatibles.",
        "Le mauvais firmware peut rendre la radio inutilisable. Chaque firmware vise des modèles précis : lis sa fiche avant de flasher.",
    ])
    s += [H("Après un flashage raté : revenir en mode DFU"),
          P("Si la radio ne démarre plus (écran noir, logo figé) après un flash interrompu ou un mauvais fichier, elle est en général récupérable : le programme de démarrage (bootloader) reste intact.")]
    s += Bul([
        "<b>1.</b> Recharge la batterie (plus de la moitié), utilise un câble USB qui transmet les données et branche-le directement sur l'ordinateur, sans hub.",
        "<b>2.</b> Éteins la radio. Maintiens la touche <b>PTT</b> enfoncée, puis allume la radio sans la relâcher : l'écran reste noir et la lampe s'allume ou clignote (procédure de l'UV-K5 V3 et de l'UV-K1 d'après UV Studio : vérifie son écran d'aide pour ton modèle).",
        "<b>3.</b> Ouvre UV Studio dans Chrome ou Edge, choisis le flash en mode DFU, connecte la radio et sélectionne un firmware <b>fait pour ton modèle</b> (de préférence Fusion, la référence).",
        "<b>4.</b> Attends la fin sans toucher à rien ni débrancher le câble. La radio redémarre seule.",
        "<b>5.</b> Si le flash échoue encore : change de câble, de port USB, de navigateur ou d'ordinateur. Restaure ensuite la calibration sauvegardée (si elle a été perdue) et le fichier de canaux CHIRP.",
        "<b>6.</b> Si la radio n'entre pas du tout en mode DFU, le bootloader est peut-être endommagé : c'est rare et il faut alors un programmateur SWD (demande de l'aide à un club ou sur les forums des projets).",
    ])
    s += Fiche("k04", 9, "K04", "L'électronique de l'UV-K", "Ce qu'il y a dans la radio : le microcontrôleur, la puce VHF/UHF BK4829 et la puce FM BK1080", 'valeurs publiées')
    s += [H("Ce qu'il y a dedans"), Tab([
        ["Élément", "Rôle"],
        ["Microcontrôleur PY32F071 (Puya, cœur ARM Cortex-M0+)", "Exécute le firmware : écran, clavier, mémoires, dialogue avec les puces radio, applications. C'est lui que l'on reflashe (UV Studio, CHIRP pour les réglages)."],
        ["Puce radio BK4829 (Beken)", "Cœur VHF/UHF : synthétiseur de fréquence, démodulation FM et AM, tons CTCSS / DCS, DTMF, RSSI. Le microcontrôleur la pilote par un bus série ; la plage reçue dépend du firmware."],
        ["Puce FM BK1080 (Beken)", "Récepteur FM de diffusion (65 à 108 MHz, stéréo) commandé par le microcontrôleur : la radio FM du firmware. Remplacée par le Si4732 si on installe le module (fiche K05)."],
        ["Récepteur Si4732-A10 (Silicon Labs), en option", "Module à ajouter en modifiant la radio (monté d'origine sur le futur UV-K10 Pro). Récepteur FM, AM, ondes courtes et longues avec traitement numérique du signal intégré (DSP) et RDS. C'est lui qui donne la HF, avec le correctif SSB des firmwares compatibles."],
        ["Écran 1,44 pouce", "Affichage monochrome ou couleur selon la version ; le firmware y dessine spectre, waterfall et applications."],
        ["Mémoire flash externe", "Configuration, calibration, logo, journaux et applications overlay (voir l'application Flash Map, fiche K16)."],
        ["Alimentation", "Batterie lithium de 1400 mAh fournie, un pack de 2500 mAh existe en option. Port USB-C : charge, programmation, KISS et CW selon le firmware."],
        ["Mesures publiées", "Test du DARC (OV 38) : environ 4,0 à 4,8 W en puissance haute sur 145 et 435 MHz, sensibilité annoncée d'environ 0,07 µV pour 12 dB SINAD (valeur inhabituelle pour un portatif, souvent 0,15 à 0,2 µV : à vérifier), bande étroite 12,5 kHz."],
    ], [2.6, 5.4]), Sp(3)]
    s += [CondPageBreak(60 * mm), H("Le microcontrôleur PY32F071 : le cerveau de la radio")]
    s += [P("Tout ce que fait la radio passe par lui : il lit le clavier, dessine l'écran, garde les mémoires et règle les puces radio. Le firmware, c'est le programme qu'il exécute.")]
    s += [Tab([
        ["Point", "Détail"],
        ["Ce que c'est", "Puya PY32F071, un petit processeur à cœur ARM Cortex-M0+ (32 bits), avec sa mémoire et ses périphériques dans une seule puce"],
        ["Mémoire flash interne", "128 Ko : c'est là qu'est écrit le firmware (F4HWN v7 en occupe environ 90 % des 118 Ko qui lui sont réservés). Flasher, c'est réécrire cette mémoire"],
        ["Mémoire vive (RAM)", "16 Ko seulement, pour tout ce que la radio calcule en marche. Les applications overlay y ont une fenêtre de 4 Ko : d'où leur taille limite (fiche K10)"],
        ["Programme de démarrage", "Gravé à part, il n'est pas effacé par un flash : c'est lui qui répond en mode DFU (PTT maintenu à l'allumage, fiche 8). En dernier recours, un programmateur SWD réécrit la puce (fiche K03)"],
        ["Mémoire flash externe", "Une puce de 2 Mo à côté (25Q16) : réglages, calibration, logo, journaux, applications overlay, emplacements du multiboot et, en v7, ressources des firmwares (fiche K02)"],
        ["Ce qu'il pilote", "La BK4829 (VHF/UHF) et la BK1080 ou le Si4732 (FM, AM, ondes courtes) par des bus série, l'écran, le clavier, les LED, le haut-parleur, et le port USB-C (programmation, KISS, CW selon le firmware)"],
    ], [2.2, 5.8]), Sp(1),
        P("Valeurs de la famille PY32F07x de Puya et des notes de version de F4HWN v7.0.0. La fréquence d'horloge n'est pas reprise : les sources publiées ne s'accordent pas.", st_cap), Sp(2)]
    s += [CondPageBreak(60 * mm), H("La puce radio BK4829 : schéma fonctionnel"),
          Img("bk4829_officiel.png", width=FW, max_h=66 * mm, caption="Schéma fonctionnel de la puce BK4829 (Beken) : émetteur en haut, récepteur en bas, interface SPI vers le microcontrôleur (légendes en anglais)."),
          Tab([
        ["Bloc (anglais)", "Ce qu'il fait"],
        ["Récepteur : mélangeurs, 2 ADC, Filter / Demod / RSSI", "Le signal amplifié est transposé en deux voies (I et Q), numérisé, filtré et démodulé (FM, AM) ; le niveau reçu (RSSI) sert au squelch et à l'analyseur de spectre."],
        ["De-Emphasis, De-Scrambling, Expander, DAC", "Traitement audio : désaccentuation, désembrouillage (inversion de spectre), expansion de dynamique, puis conversion en son analogique vers l'ampli."],
        ["CTCSS, CDCSS, SELCALL, DTMF, FSK Demod.", "Détection des sous-tons, de la signalisation à touches (DTMF), de l'appel sélectif et des données FSK : c'est la base de l'écoute sélective et de plusieurs applications."],
        ["Squelch", "Coupe le son tant qu'aucun signal utile n'est reçu."],
        ["Émetteur : AGC, ADC, Compress, Emphasis, Scrambling", "Le micro est amplifié, numérisé, compressé, accentué et éventuellement embrouillé avant la modulation. Un détecteur de voix (VOX) peut déclencher l'émission."],
        ["MUX, PLL Modulator, ampli", "Mélange la voix et les tons (CTCSS, CDCSS, SELCALL, DTMF, FSK) puis module la porteuse produite par la PLL ; l'étage de puissance suit."],
        ["PLL, quartz 26 MHz", "Synthétiseur de fréquence : fabrique la fréquence de réception et d'émission que le firmware règle."],
        ["SPI, MCU", "Le microcontrôleur lit et écrit les registres de la puce par une liaison série."],
    ], [2.6, 5.4]), Sp(3)]
    s += [CondPageBreak(90 * mm), H("La puce FM BK1080 : schéma fonctionnel"),
          Note("Pour la radio FM de diffusion.", "La radio FM de diffusion (88 à 108 MHz) du firmware est reçue par une <b>puce FM dédiée</b>, séparée de la BK4829. Le schéma ci-dessous la montre : récepteur FM de 65 à 108 MHz en stéréo, architecture Low-IF, commandé par bus série. "
               "L'UV-K5 d'origine utilise le BK1080 pour cette fonction ; vérifie la référence sur ton exemplaire d'UV-K1. Quand on installe le module Si4732 (fiche K05), c'est ce composant qu'on dessoude."),
          Sp(2),
          Img("bk1080_schema.png", width=FW * 0.9, max_h=96 * mm, caption="Schéma fonctionnel du Beken BK1080 (récepteur FM 65 à 108 MHz), tel que fourni."),
          Tab([
        ["Bloc", "Ce qu'il fait"],
        ["LNA, AGC, PGA", "Amplificateur à faible bruit, contrôle de gain et amplificateur programmable : adaptent le niveau du signal capté par l'antenne FM (entrées FMIN et FMIP)."],
        ["Récepteur FI (Low-IF), PLL / DPLL", "Transpose le signal vers une fréquence intermédiaire basse ; la PLL numérique fabrique la fréquence d'accord à partir d'un quartz de 32,768 kHz."],
        ["Démodulateur FM numérique, décodeur stéréo", "Restitue le son et sépare les voies gauche et droite."],
        ["DAC gauche / droit, LOUT et ROUT", "Sorties audio analogiques vers l'amplificateur de la radio."],
        ["Microcontrôleur interne, interface série, GPIO", "Gère les réglages ; commandée par I²C ou par liaison à 3 fils (SCLK, SDIO, SEN) ; trois broches GPIO. Alimentation de 1,8 à 3,6 V."],
    ], [2.6, 5.4]), Sp(3)]
    import cmodsi as _cmodsi
    s += _cmodsi.k05()
    s += Fiche("k06", 9, "K06", 'Quel outil pour quelle fiche', "Choisir entre l'UV-K1 / UV-K5 V3 et la clé SDR, et répartition des rôles", 'guide')
    s += [H("Quel outil pour quelle fiche"), Tab([
        ["Je veux...", "UV-K1 (firmware)", "Clé SDR (logiciel)", "Fiche"],
        ["Écouter avions, marine, radioamateur, PMR", "Direct : AM/FM selon la bande, squelch bas, mémoires", "Facultatif : spectre large avec SDR++ ou GQRX", "2, 11, 13, 14"],
        ["Voir les avions et leurs messages", "Voix ; messages ACARS avec l'application ACARS RX (fiche K16)", "readsb ou dump1090 (ADS-B), acarsdec (ACARS), dumpvdl2", "15, 16"],
        ["Suivre les bateaux", "ATIS RX (application Fusion, fiche K16) pour les voies navigables", "AIS-catcher ou rtl_ais, OpenCPN", "19"],
        ["Suivre les ballons météo", "Applications Sonde M10, M20, RS41 (fiche K16) et GeoNav (fiche K16)", "radiosonde_auto_rx, SondeHub", "22"],
        ["Lire les capteurs sans fil", "Détection d'une salve seulement", "rtl_433", "23"],
        ["Chercher une balise ou une source", "Sig Finder ou Scan 406 (applications Fusion), AM sur 121,5 ou 243 MHz", "Décodage de la trame 406 MHz avec dec406", "29, 45"],
        ["Identifier un signal à tons", "SigID (fiche 43), puis décodage sur smartphone", "SDR + waterfall pour voir la forme", "5, 43"],
        ["Décoder FT8, RTTY, SSTV, fax, APRS", "Si4732 en USB, audio vers PC ou smartphone", "Décodeur sur l'ordinateur (fldigi, WSJT-X, Direwolf)", "30 à 39"],
        ["Écrire à une autre radio sans Internet", "GOGUFW Messenger, entre radios GOGUFW", "Sans objet", "K13"],
    ], [2.2, 2.6, 2.6, 0.8])]
    s += [H("Répartition des rôles")]
    s += Bul([
        "La radio capte, filtre et donne le signal ou l'audio. Avec les applications overlay de Fusion (fiche K16), elle décode aussi l'AIS, l'ACARS, l'APRS, le POCSAG, le SSTV et plusieurs radiosondes ; elle ne décode pas le FT8 ni l'ADS-B (1090 MHz, hors de sa plage).",
        "La clé SDR numérise une large bande et décode, mais n'a ni squelch pratique ni autonomie : elle reste à la maison ou dans le sac avec un ordinateur.",
        "Le Live Viewer d'UV Studio reflète l'écran de la radio sur l'ordinateur : pratique pour capturer un relevé de Sig Finder.",
    ])
    s += [Sp(4), Note("À savoir.", "Les messages de GOGUFW Messenger sont des émissions : ils exigent un indicatif ou un usage autorisé sur la fréquence choisie. "
                      "Informations sur Fusion et GOGUFW relues en ligne ; Sonic d'après son manuel ; Falcon d'après son guide utilisateur ; applications de Fusion d'après les notes de version 7.0.0. Brass d'après la documentation NR7Y CW en ligne.")]

    # ------------------------------------------------------------------ FICHE 5
    return s
