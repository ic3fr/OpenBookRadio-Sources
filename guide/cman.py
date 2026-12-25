# -*- coding: utf-8 -*-
"""Annexe Manuels (partie 3 du livre intégré depuis le 5/11/2026, avec sa page de titre et sa numérotation) : manuels d'origine des firmwares, traduits en français.
M01 Sonic (manuel V72), M02 GOGUFW (README 5.1.0), M03 Brass, ex-NR7Y CW (documentation v2.0), M04 Falcon (guide FR v4.1.0, cman_falcon.py),
M05 notice de l antenne TarSat STE (cman_tarsat.py), M06 tutoriel de la carte IOTCU Si4732 + Bluetooth (cman_iotcu.py), M07 manuel Karina (cman_karina.py).
Les firmwares de F4HWN (Fusion, Service) ne sont pas repris : fiches K08 et K10."""
from lib import *
from reportlab.platypus import CondPageBreak

CH = 13
TRAD = ("Traduction française réalisée pour ce guide, fidèle au texte d'origine. Les noms de touches, de menus et "
        "les messages de l'écran restent en anglais, comme sur la radio. En cas de doute, le texte d'origine fait foi.")


def head(rows):
    return [H("Ce manuel"), Tab([["Point", "Détail"]] + rows + [["Traduction", TRAD]], [1.9, 6.1]), Sp(3)]


def keys(rows, fr=(1.7, 6.3), h=("Touche", "Action")):
    return Tab([list(h)] + rows, list(fr))


# ============================================================================ M01 Sonic
def m01():
    s = Fiche("m01", CH, "M01", "Manuel Sonic (Robby69400)",
              "Manuel d'origine du firmware Sonic, traduit : touches, spectre, Ultra Watch, Close Call, menus, CHIRP",
              "manuel V72, traduit")
    s += head([
        ["Firmware", "Sonic, de Robby69400 : fork du firmware F4HWN, avec du code de NTOIVOLA, EGZUMER et DUAL TACHYON. Fiche du guide : K12."],
        ["Manuel", "« Sonic Firmware manual V72 » (fichier Sonic Manual V72.docx du dossier DOWNLOAD_HERE). Firmware disponible au moment de la traduction : V73."],
        ["Dépôt", "github.com/Robby69400/Sonic · Telegram t.me/SonicFw · YouTube @robby_69400"],
        ["Licence", "Apache 2.0 (dépôt du projet). Remerciements de l'auteur à la « Sonic Team » : Zylka, Kolyan, Toni, Yves, François et Adam."],
    ])

    s += [H("Symboles des touches")]
    s += [keys([["1", "appui simple"], ["L1", "appui long"], ["F1", "appui après la touche F"]])]
    s += [Sp(3), H("Écran principal MR (canaux) et VFO (fréquence)")]
    s += [Img("man_sonic_touches.png", width=FW * 0.8, max_h=62 * mm,
              caption="Écran principal et rôle des touches 1 à 5 (image du manuel d'origine).")]
    s += [keys([
        ["L0", "(MR) Copie la fréquence du canal dans le VFO."],
        ["L1", "Monte le niveau de squelch."],
        ["L2", "(MR et VFO) Change la largeur de bande."],
        ["L3", "Change la modulation AM / FM / USB."],
        ["L4", "(MR et VFO) Change la puissance (L / M / H)."],
        ["L5", "(MR et VFO) Change le pas."],
        ["L6", "Passe du mode MR au mode VFO et inversement."],
        ["L7", "(MR) Change le numéro de liste du canal."],
        ["L8", "(MR et VFO) Active ou coupe le clignotement de la lampe à la réception d'un signal."],
        ["L9", "(MR et VFO) Active ou coupe le rétroéclairage permanent."],
        ["F2", "(MR) Efface le canal. (VFO) Garde la fréquence."],
        ["F6", "Analyseur de spectre en mode plage (scanrange)."],
        ["F7", "Analyseur de spectre en mode listes de scan (scanlist)."],
        ["F8", "Analyseur de spectre par bandes."],
        ["F9", "Lance Close Call."],
        ["F0", "Radio FM (radiodiffusion)."],
        ["SK1, SK2", "Touches latérales, programmables."],
        ["Flèches", "Touches de navigation."],
        ["MA", "Menu."],
        ["EXIT", "Sortie."],
        ["#F", "Touche de fonction « F »."],
    ])]

    s += [CondPageBreak(60 * mm), H("Fonctionnement des modes spectre")]
    s += [P("Dans ce mode, la vitesse de balayage est d'environ 300 canaux par seconde. Le balayage est entrelacé : le pas minimal est de 25 kHz, "
            "et le spectre est parcouru avec des fréquences de départ différentes pour couvrir toutes les fréquences. Par exemple 125,100, 125,125… "
            "puis 125,10833, 125,13333… puis 125,11666, 125,13666… Cela améliore la détection.")]
    s += [P("Les différents types de spectre s'appellent par les touches rapides :")]
    s += Bul([
        "<b>F6 – Plage</b> : fréquences de début et de fin et pas réglés dans le menu [5]. Balaye entre deux fréquences choisies, avec le pas donné.",
        "<b>F7 – Listes de scan</b> : balaye les fréquences des listes de scan, définies en VFO ou dans CHIRP. 50 listes sont disponibles, chacune avec son nom.",
        "<b>F8 – Bandes</b> : balaye les plages définies dans les bandes, réglables dans CHIRP ou dans les canaux.",
    ])
    s += [Sp(2), keys([
        ["1", "Saute la fréquence pendant le balayage."],
        ["2", "Active ou coupe le rétroéclairage : actif, il suit BLTime du menu principal pour rester allumé et s'allume en réception et à l'appui des touches ; inactif, il reste éteint jusqu'à un nouvel appui sur 2 dans l'écran spectre."],
        ["3", "Balayage rapide ou lent ; la vitesse en canaux par seconde s'affiche sur la ligne du bas."],
        ["4", "Liste des listes ou bandes balayées. En mode plage : saisie des fréquences START et STOP."],
        ["5", "Menu des options. Navigation avec les flèches, valeurs modifiées avec les touches 1 et 3."],
        ["6", "Change le mode de l'analyseur : listes de scan, bandes, plage. En mode plage, saisie des fréquences START et STOP."],
        ["7", "Enregistre les réglages. Enregistre après avoir configuré et choisi les listes : les options s'appliqueront une fois activées."],
        ["8", "Change l'affichage : spectre RAW ou Smooth, et ULTRA WATCH."],
        ["9", "Change la modulation AM / FM / USB."],
        ["0", "Passe en mode historique : affiche les fréquences reçues, les canaux, le code et la durée en secondes."],
        ["* et #", "Réglage du niveau DYNSQL : seuil des pics de RSSI pour capter un pic instantané. Pour les signaux faibles et flous, augmente-le ou désactive-le."],
        ["L* et L#", "DYNSQL coupé : l'historique se remplit, mais le balayage ne s'arrête pas."],
        ["SK1", "Verrouillage de fréquence (FL), puis écoute (Monitor), puis retour au mode normal. FL verrouille la fréquence et ouvre l'écoute à la réception ; Monitor garde la fréquence verrouillée et l'écoute ouverte."],
        ["SK2", "Met une fréquence en liste noire ; elle apparaît dans l'historique avec un #."],
    ])]
    s += [Sp(2), Img("man_sonic_spectre.png", width=FW, max_h=52 * mm, caption="Spectre lissé (Smooth) à gauche et spectre brut (Raw) à droite.")]

    s += [CondPageBreak(50 * mm), H("Mode ULTRA WATCH")]
    s += [P("Dans ce mode, la vitesse de balayage est d'environ 600 canaux par seconde (environ 300 en spectre). Les touches sont les mêmes qu'en spectre.")]
    s += [Img("man_sonic_uw.png", width=FW, max_h=52 * mm, caption="Ultra Watch en mode listes de scan (à gauche) et en mode bandes (à droite).")]
    s += [Tab([
        ["Mode", "Ce que montre l'écran"],
        ["UW en listes de scan", "La fréquence en grand ; les codes DCS et CTCSS émis ou reçus en petit. RX indique le dernier canal reçu, RX> pendant une réception. "
         "En mode PTT Channel, TX montre le canal choisi, à changer avec les flèches dans les listes de scan sélectionnées. En mode PTT LastRx, TX montre le dernier canal reçu, prêt pour l'émission. "
         "TX+ ou TX− quand un décalage est utilisé ; TX> pendant l'émission avec le PTT."],
        ["UW en bandes", "La fréquence en grand ; les codes DCS et CTCSS en petit. Bx indique la bande en cours. En réception, RX> s'affiche avec un S-mètre en dessous. "
         "TX montre la dernière fréquence reçue, prête pour l'émission. En mode bandes, aucun réglage de canal n'est utilisé."],
    ], [2.0, 6.0])]

    s += [CondPageBreak(50 * mm), H("Mode expérimental CLOSE CALL")]
    s += [keys([
        ["F + 9", "Lance l'application Close Call."],
        ["MENU", "Ouvre le choix des bandes de fréquences."],
        ["UP", "Monte le seuil de squelch (ignore les signaux plus faibles)."],
        ["DOWN", "Baisse le seuil de squelch (accepte des signaux plus faibles)."],
        ["1", "Ouvre l'historique (le plus récent en premier)."],
        ["9", "Vide la liste de blocage temporaire."],
        ["SIDE2", "BLOCK : ne reprend plus jamais, pendant cette session, la fréquence affichée ou verrouillée, puis reprend le balayage."],
        ["F", "Fait tourner le rétroéclairage : plein, moitié, éteint, plein."],
        ["*", "Revient directement au balayage en direct et vide la vue de consultation."],
    ])]

    s += [CondPageBreak(50 * mm), H("Touches de l'historique")]
    s += [P("Ce mode liste les signaux reçus avec un compteur de temps. Jusqu'à 200 entrées sont conservées.")]
    s += [keys([
        ["Flèches", "Entrée précédente ou suivante ; la fréquence de l'entrée choisie est verrouillée automatiquement."],
        ["1", "Balaye les entrées de l'historique."],
        ["2", "Enregistre la fréquence dans un canal libre (le premier vide trouvé)."],
        ["3", "Efface l'entrée."],
        ["5", "Menu de l'historique : Clear history (efface l'historique), Clear blacklist (efface toutes les entrées en liste noire), Clear non blacklist (efface les entrées hors liste noire), "
              "Save history (enregistre l'historique), Save hist to ch (enregistre toutes les entrées dans des canaux libres ; astuce : évite les trous)."],
        ["8", "Enregistre l'historique en mémoire flash."],
        ["EXIT", "Retour à UW ou au SPECTRE."],
    ])]
    s += [Sp(3), H("Touches du choix des bandes")]
    s += [keys([
        ["Flèches", "Élément précédent ou suivant."],
        ["1, 3", "Choisit un préréglage."],
        ["4", "Active ou désactive une bande."],
        ["5", "Active une bande et désactive toutes les autres."],
        ["7", "Enregistre le préréglage en cours."],
        ["MENU", "Active l'élément choisi et lance le balayage."],
        ["EXIT", "Retour au SCAN ou au SPECTRE."],
    ])]
    s += [Sp(3), H("Touches du choix des listes de scan")]
    s += [keys([
        ["Flèches", "Élément précédent ou suivant."],
        ["4", "Active ou désactive une liste de scan."],
        ["5", "Active une liste de scan et désactive toutes les autres."],
        ["MENU", "Active l'élément choisi et lance le balayage."],
        ["EXIT", "Retour au SCAN ou au SPECTRE."],
    ])]
    s += [Sp(3), H("Comportement de la LED")]
    s += [Tab([
        ["Couleur", "Signification"],
        ["Rouge", "émission"],
        ["Verte", "réception"],
        ["Jaune, clignote toutes les 5 s", "balayage (UW ou spectre)"],
        ["Jaune, clignote chaque seconde", "Close Call"],
        ["Bleue (en plus)", "câble USB branché"],
    ], [3.0, 5.0])]

    s += [CondPageBreak(60 * mm), H("Paramètres de l'analyseur de spectre")]
    s += [Tab([
        ["Paramètre", "Rôle"],
        ["PTT", "Que faire à l'appui du PTT : LAST VFO, NINJA, LAST RECEIVED ou AUTO ROGER. NINJA choisit une fréquence au hasard dans la liste de scan en cours. "
                "AUTO ROGER : choisis ton Roger dans le menu VFO, choisis une fréquence ou un canal en VFO, puis dans le spectre choisis « ptt auto Roger » dans le menu : la radio envoie un bip Roger à l'intervalle choisi."],
        ["SPECTRUMDELAY", "Pause après la détection d'un signal (en ms) ; 0 = reprise immédiate du balayage."],
        ["MAXLISTENTIME", "Durée maximale d'écoute d'un signal (en secondes) ; ensuite le balayage continue."],
        ["STEP", "Pas de balayage (en kHz) : 0,01 ; 0,05 ; 0,1 ; 0,5 ; 1,0 ; 2,0 ; 5,0 ; 6,25 ; 10,0 ; 12,5 ; 20,0 ; 25,0 ; 50,0 ; 100,0."],
        ["LISTENBW", "Largeur de bande : Wide (25 kHz), Narrow (12,5 kHz), AIR (8,33 kHz)."],
        ["MODULATION", "Type de modulation : FM, AM, USB."],
        ["POWERSAVE", "Économie d'énergie : Off, 200 ms, 500 ms, 1 s, 2 s, 5 s."],
        ["KEY UNLOCKED", "Délai avant le verrouillage du clavier."],
        ["NOIS LVL OFF", "Niveau de bruit qui coupe la réception (au-dessus, le signal est compté)."],
        ["POPUPS", "Durée d'affichage des fenêtres (en ms) ; 0 = désactivé."],
        ["RECORD TRIG", "Seuil supplémentaire pour l'enregistrement dans l'historique : plus il est haut, plus le signal enregistré doit être fort."],
        ["SOUND BOOST", "Amplifie le son, renforce les basses."],
        ["AM AUDIO", "Choix entre STOCK, OPEN et SHARP."],
        ["MONITOR SL", "Ajoute la liste prioritaire « MON » à toutes les listes de scan."],
        ["SPECTRUM", "SMOOTH ou RAW."],
        ["RESET DEFAULT", "Remet tous les paramètres du spectre aux réglages d'usine."],
    ], [2.2, 5.8])]

    s += [CondPageBreak(60 * mm), H("Réglages fins en mode spectre (touche MENU)")]
    s += [P("Navigation dans le menu des registres bas niveau avec les touches 2 et 8 ; valeurs modifiées avec les flèches.")]
    s += [Tab([
        ["Réglage", "Rôle"],
        ["LNAS", "Amplificateur faible bruit (LNA) : étages d'amplification avant le mélangeur."],
        ["LNA", "Gain du premier étage LNA : plus haut = signal plus fort mais plus de brouillage."],
        ["PGA", "Amplificateur à gain programmable (après le LNA) : équilibre entre sensibilité et distorsion."],
        ["MIX", "Gain du mélangeur : plus haut = meilleure dynamique mais plus de bruit."],
        ["XTAL F MODE SELECT", "Mode du filtre à quartz : filtre (réduit le bruit, mais peut déformer)."],
        ["OFF AF RX DE-EMP", "Coupe la désaccentuation à la réception."],
        ["GAIN AFTER FM DEMOD", "Règle le volume de réception."],
        ["RF TX DEVIATION", "Excursion FM à l'émission : agit sur la largeur du signal émis (plus haut = plus fort)."],
        ["COMPRESS AF TX RATIO", "Taux de compression de l'audio à l'émission (réduit la dynamique)."],
        ["COMPRESS AF TX 0 DB", "Niveau 0 dB de compression à l'émission : point de départ de la compression."],
        ["COMPRESS AF TX NOISE", "Réduction du bruit dans les passages calmes."],
        ["MIC AGC DISABLE", "Coupe la commande automatique de gain du micro."],
        ["AFC RANGE SELECT", "Plage de l'accord automatique de fréquence (AFC)."],
        ["AFC DISABLE", "Coupe l'AFC."],
        ["AFC SPEED", "Vitesse de l'AFC."],
    ], [2.6, 5.4])]

    s += [CondPageBreak(40 * mm), H("Radio FM (radiodiffusion)")]
    s += [P("Le firmware a une radio FM simplifiée. Les flèches cherchent automatiquement la station disponible la plus proche ; la touche * passe de la recherche automatique à la recherche manuelle.")]
    s += Bul([
        "Touches 1 à 9 : choisit la mémoire correspondante.",
        "Appui long sur 1 à 9 : enregistre la fréquence dans cette mémoire.",
        "Touche 0 : active ou coupe l'écoute de la fréquence du VFO (RX MON affiché ou retiré).",
        "Touche Menu : affiche le nom ou la mémoire.",
        "Les fréquences de radio peuvent recevoir un nom avec CHIRP (voir plus bas).",
    ])

    s += [CondPageBreak(60 * mm), H("Menu principal")]
    s += [P("<b>Il n'y a pas de menu caché dans ce firmware.</b>")]
    s += [Tab([
        ["Menu", "Rôle"],
        ["Step", "Pas de fréquence (en kHz)."],
        ["SQL", "Niveau du squelch, de 0 (toujours ouvert) à 9 (très strict). Réglé pour les deux bandes (A et B)."],
        ["Mode", "Mode de démodulation : FM par défaut ; AM et USB ne servent qu'à l'écoute."],
        ["RxDCS", "Squelch numérique codé (DCS) : le squelch ne s'ouvre qu'à la réception de ce code. FM seulement."],
        ["RxCTCS", "Sous-ton analogique (CTCSS) en réception : le squelch ne s'ouvre qu'à la réception de ce sous-ton. FM seulement."],
        ["TxDCS", "Code DCS émis : la radio émet ce code. FM seulement."],
        ["TxCTCS", "Sous-ton CTCSS émis : la radio émet ce sous-ton. FM seulement."],
        ["TxOffs", "Valeur du décalage d'émission en MHz (émission et réception sur des fréquences différentes)."],
        ["TxODir", "Sens (+ ou −) du décalage d'émission."],
        ["W/N", "Largeur de bande : WIDE (25 kHz) ou NARROW (12,5 kHz)."],
        ["SetNFM", "Règle la FM étroite sur Narrow ou Narrower."],
        ["Scramb", "Type d'embrouillage."],
        ["Compnd", "Compandeur : filtre audio doux pour un son plus clair ; améliore le rapport signal sur bruit. Doit être activé sur les deux radios."],
        ["Roger", "Active ou coupe le bip de fin d'émission (roger beep)."],
        ["STE", "Suppression du bruit en fin d'émission : au relâchement du PTT, une courte tonalité de 55 Hz demande aux autres radios de couper le son."],
        ["RP STE", "Suppression du bruit de fin d'émission des relais."],
        ["ChList", "Liste de scan du canal en cours."],
        ["ChSave", "Enregistre la fréquence dans la mémoire choisie."],
        ["ChDele", "Efface une mémoire."],
        ["ChName", "Nom du canal mémoire."],
        ["F1Shrt / F1Long", "Fonction de la touche latérale F1, appui court / appui long."],
        ["F2Shrt / F2Long", "Fonction de la touche latérale F2, appui court / appui long."],
        ["M Long", "Fonction de l'appui long sur la touche M."],
        ["KeyLck", "Verrouillage automatique du clavier après un délai."],
        ["TxOut", "Durée maximale d'émission avec le PTT (en secondes) : protège d'un PTT bloqué."],
        ["BatSav", "Économie de batterie : OFF, 1:1, 1:2, 1:4, 1:8."],
        ["Mic", "Sensibilité du micro."],
        ["POnMsg", "Message à l'allumage, activé ou non."],
        ["BLTime", "Durée du rétroéclairage après l'appui d'une touche."],
        ["BLMin / BLMax", "Luminosité minimale / maximale du rétroéclairage (en %)."],
        ["BLTxRx", "Rétroéclairage en émission / réception : OFF, TX, RX, TX+RX."],
        ["SetInv", "Inversion des couleurs de l'écran."],
        ["BtnInv", "Inverse le sens des touches UP et DOWN."],
        ["SetLck", "Type de verrouillage du clavier, avec ou sans le PTT."],
        ["BatTxt", "Affichage de la batterie : %, V ou rien."],
        ["SetTmr", "Affichage des minuteries RX / TX à l'écran."],
        ["SetRXA", "Choix du filtrage AM ou FM."],
        ["F Lock", "Verrouillage des fréquences : bandes autorisées ou interdites."],
        ["BatCal", "Étalonnage de la batterie."],
        ["BatTyp", "Type de batterie (Li-ion, NiMH…) et capacité."],
        ["Reset", "Remise à zéro en gardant les canaux (NOCH) ou remise à zéro complète, canaux compris (ALL)."],
    ], [1.9, 6.1])]

    s += [CondPageBreak(50 * mm), H("Installation")]
    s += Bul([
        "La version <b>RS232</b> utilise le câble Kenwood ; la version <b>USB</b> utilise un câble USB-C.",
        "Utilise la même procédure que pour F4HWN (fiche K03).",
        "Si besoin, fais une remise à zéro complète : maintiens le PTT et la touche latérale 2 (Fn2) en allumant la radio. Un avertissement s'affiche : garde les touches 4 secondes avant la remise à zéro.",
        "En cas de problème d'installation, installe d'abord le firmware N7SIX pour remettre la mémoire à zéro.",
    ])
    s += [H("Pilote CHIRP")]
    s += [P("Le pilote Chirp_Sonic.py se trouve dans DOWNLOAD_HERE (une version pour 1024 canaux et une pour 4096). Il permet aussi de personnaliser les 50 bandes : fréquence de départ, "
            "décalage comme fréquence de fin, pas et modulation. Les listes de scan peuvent recevoir un nom dans la configuration CHIRP.")]
    s += Bul([
        "Les canaux 975 à 1024 contiennent les réglages de bandes personnalisées pour Sonic 1K ; les canaux 4047 à 4096 pour Sonic 4K.",
        "Pour chaque bande : nom de la bande, fréquences de début et de fin (par le décalage), modulation et pas.",
        "Liste de surveillance (Scanlist Monitor) : choisis jusqu'à 20 canaux à surveiller, n'importe où dans les canaux.",
        "Noms des stations FM : saisis les fréquences des canaux dans la première section, puis les fréquences et les noms dans la seconde.",
    ])
    s += [Sp(2), Img("man_sonic_chirp.png", width=FW, max_h=82 * mm, caption="CHIRP : noms des listes de scan (à gauche) et noms des stations FM (à droite).")]
    s += [CondPageBreak(40 * mm), H("Organisation de la mémoire flash")]
    s += Bul([
        "Sonic 1K utilise son emplacement, ou celui choisi avec l'option SetCfg, pour ses paramètres. Sonic 4K utilise une zone fixe pour ses canaux : plusieurs Sonic 4K installés partagent la même zone.",
        "À la première installation de Sonic, il est conseillé de faire un RESET ALL avec PTT + SK2 à l'allumage.",
        "Le LOGO et la CALIBRATION ne sont pas accessibles dans Sonic depuis UV Studio : utilise F4HWN pour les gérer.",
        "La fonction RESET n'est pas disponible dans UV Studio.",
        "Les applications overlay ne sont pas disponibles dans Sonic.",
    ])
    return s


# ============================================================================ M02 GOGUFW
def m02():
    s = Fiche("m02", CH, "M02", "Manuel GOGUFW (Gogu-Qs)",
              "Manuel d'origine du firmware GOGUFW, traduit : Messenger, HEARD, Range Check, RF Log Lite, CALLTX, FM, multiboot",
              "README 5.1.0, traduit")
    s += head([
        ["Firmware", "GOGUFW 5.1.0, de Gogu-Qs, pour Quansheng UV-K1 / UV-K5 V3, basé sur F4HWN 7.0.0 Fusion. Fiche du guide : K13."],
        ["Manuel", "README du dépôt (version 5.1.0 du 13 décembre 2026, consulté le 25 décembre 2026) et notes de version du CHANGELOG. Les compteurs du dépôt (vues, téléchargements, étoiles) ne sont pas repris."],
        ["Dépôt", "github.com/Gogu-Qs/GOGUFW-UV-K1-Messenger · historique complet : CHANGELOG.md"],
        ["Licence", "Apache 2.0 pour le firmware ; les composants tiers gardent leur licence (Arm CMSIS et CherryUSB : Apache 2.0 ; printf de mpaland : MIT)."],
    ])
    s += [P("GOGUFW est un firmware personnalisé pour les Quansheng UV-K1 / UV-K5 V3, basé sur <b>F4HWN 7.0.0 Fusion</b>. Il garde les fonctions radio de F4HWN et ajoute une messagerie intégrée de radio à radio (Messenger), "
            "une liste HEARD, un contrôle de portée entre plusieurs radios (Range Check), des mélodies CALLTX, RF Log Lite, des mémoires FM nommées et un environnement multiboot.")]
    s += [H("Le firmware en bref"), Tab([
        ["Point", "État du projet"],
        ["Version stable", "GOGUFW 5.1.0"],
        ["Base", "F4HWN 7.0.0 Fusion"],
        ["Radios", "Quansheng UV-K1 / UV-K5 V3"],
        ["Matériel", "microcontrôleur PY32F071 · puce radio BK4829"],
        ["Préréglage de compilation", "Fusion · Release · ARM GNU Embedded"],
        ["Image du firmware", "120 604 / 120 832 octets · 99,81 % · 228 octets libres, image de chargement multiboot de 920 octets comprise"],
        ["Pile", "réservation de 4 096 octets ; valeurs en cours et maximales affichées par SystemInfo.app"],
        ["Outils GOGUFW", "Messenger · HEARD · Auto Check · Range Check · CALLTX · RF Log Lite · Full Watch · noms et RSSI FM"],
        ["CHIRP", "module 5.1.0 correspondant : 1024 mémoires, réglages Messenger, noms FM et toutes les règles de canal"],
    ], [2.4, 5.6])]

    s += [CondPageBreak(60 * mm), H("Compatibilité et téléchargements")]
    s += [P("GOGUFW est prévu uniquement pour les Quansheng <b>UV-K1 / UV-K5 V3</b> construites autour du <b>microcontrôleur PY32F071 et de la puce radio BK4829</b>. "
            "Ne l'installe pas sur d'autres radios à puce BK4819. Les fichiers de GOGUFW 5.1.0 comprennent <b>GOGUFW-5.1.0.bin</b>, avec ses ressources (assets) assorties intégrées, et le module CHIRP <b>GOGUFW_5.1.0_chirp_module.py</b>.")]
    s += [P("La version 3.6.3 contient :")]
    s += Bul([
        "<b>GOGUFW-v3.6.3.bin</b> : image du firmware ;",
        "<b>Gogufw_3.6.3_chirp_module.py</b> : le module CHIRP personnalisé correspondant ;",
        "<b>Apps.zip</b> : le lot qui réunit Search, FM VFO et FM Memory ;",
        "<b>ACARS-APRS-Apps.zip</b> : ACARS RX, fixé sur 131,725 MHz en AM, et le jeu d'applications APRS Edit / RX / TX / Digi correspondant. APRS RX utilise la fréquence enregistrée dans APRS Edit ; APRS TX et APRS Digi utilisent sa fréquence et sa puissance d'émission enregistrées, sans changer le VFO de la radio ;",
        "les archives <b>Source code (zip)</b> et <b>Source code (tar.gz)</b> que GitHub génère depuis l'étiquette exacte v3.6.3.",
    ])
    s += [Note("Attention.",
               "GOGUFW 3.3.1 a remplacé les anciens niveaux d'API expérimentaux 4 à 9 de GOGUFW par la disposition officielle ABI 1 / API 3 de F4HWN. "
               "<b>Les anciennes applications GOGUFW compilées pour ces API expérimentales 4 à 9 ne fonctionnent pas et sont volontairement refusées.</b> "
               "GOGUFW 3.6.0 ajoute maintenant les services de l'API 4 officielle de F4HWN ; les applications API 3 compilées pour GOGUFW 3.3.1 et suivantes restent compatibles. Les services propres à GOGU utilisent une extension de capacités versionnée à part.")]
    s += [P("<b>La radio FM n'est pas un écran résident. Installe les FMVFO.app et FMMemory.app correspondantes après avoir flashé la 5.1.0 ; n'en installer qu'une laisse le changement de mode incomplet. "
            "Installe la Search.app de cette version pour F + 4 et F + *.</b>")]
    s += [P("FMVFO.app et FMMemory.app ont changé avec la 3.6.0 : réinstalle-les toutes les deux. Search.app est identique à celle de la 3.3.5 : si elle est déjà installée, inutile de la réinstaller.")]
    s += [H("Nouveautés de la 5.1.0 (13 décembre 2026, d'après le CHANGELOG)")]
    s += Bul([
        "<b>Full Watch et commandes radio</b> : <b>F + 2</b>, ou la touche affectée au changement de VFO, fait défiler A, B et les canaux prioritaires C / D configurés. Full Watch saute les mémoires prioritaires absentes ou en double. Une modification faite sur un VFO prioritaire en mode fréquence reste sur ce VFO virtuel.",
        "Les listes d'affectation de F1, F2 et MENU long sautent les actions que le firmware ou les applications installées ne peuvent pas fournir. Les numéros d'action existants restent compatibles avec les réglages enregistrés et le module CHIRP de la même version.",
        "Le PTT fonctionne de nouveau comme avant quand la modulation AM est choisie à 137 MHz ou au-dessus, sur les fréquences que le contrôle d'émission du firmware autorise.",
        "Module CHIRP 5.1.0 mis à jour pour l'organisation à 1024 canaux et ses réglages.",
        "<b>UV Studio et accord des applications</b> : la page Apps présente la radio comme « v7.0 GOGU 5.1.0 ». UV Studio choisit toujours le catalogue F4HWN 7.0.0 et la disposition à 64 emplacements. <b>Apply order</b> et <b>Renumber</b> fonctionnent ; un déplacement garde les réglages et les données de l'application.",
        "APRS Map et KISS TNC partent de la fréquence enregistrée dans <b>APRS Edit</b>. La radio retrouve son VFO à la sortie de l'application.",
        "<b>Radiosondes : Sonde Find 0.15-gogu</b> balaie par pas fixes de 5 kHz. Son spectre se met à jour pendant le balayage et garde l'ancienne trace devant le curseur. Les pics trouvés sont vérifiés puis classés par force ; les six places se remplissent à mesure que les signaux sont confirmés. Choisis un résultat avec les touches de navigation : <b>MENU</b> donne sa fréquence au VFO A ou B choisi, et la radio revient à l'écran principal avec un pas de 5 kHz.",
        "<b>Sonde MTS01 1.17-gogu</b> part du VFO ou de la mémoire en cours et affiche les données décodées de la MTS01. <b>F</b> ouvre la saisie de fréquence ; <b>MENU</b> lance ou arrête le balayage automatique, hors saisie.",
        "<b>Messagerie APRS, expérimentale : APRS MSG TX 0.6</b> garde les trois derniers destinataires, SSID compris, avec une ligne <b>NEW CALL</b>. Une émission terminée ouvre tout seul <b>APRS MSG RX 0.8</b>.",
        "<b>APRS MSG RX 0.8</b> montre la boîte de réception de la session, avec aperçu des messages et paquets ACK / REJ correspondants. Elle peut répondre toute seule aux messages numérotés ; bip court à chaque nouveau message. <b>1</b> active ou coupe la surveillance du VFO d'arrière-plan.",
        "Le ZIP expérimental contient ces deux applications et les APRS Edit, APRS TX et APRS RX assorties, qui partagent le profil réglé dans APRS Edit. Le modem et les accusés ont passé les essais logiciels ; <b>la réception complète par radio n'est pas vérifiée</b>, selon l'auteur.",
    ])
    s += [H("Nouveautés de la 5.0.0 et de la 5.0.2 (d'après le CHANGELOG)")]
    s += Bul([
        "<b>5.0.0 (6 décembre 2026), base F4HWN 7.0.0</b> : Messenger, HEARD et Range Check, CALLTX, RF Log Lite, spectre des mémoires, Scrambler et mémoires FM nommées passent sur l'arbre du firmware v7 et son préréglage de compilation GOGUFW. Menus par catégories de la v7, multiboot et banques de configuration, 64 emplacements d'applications ; chaque firmware principal ou emplacement multiboot a sa propre zone de ressources.",
        "<b>5.0.0, un seul .bin</b> : l'exécutable et son paquet de ressources assorti sont réunis dans un fichier. UV Studio écrit l'exécutable en mode DFU, puis installe les ressources en mode normal après le redémarrage. La version fournit aussi les ressources seules, pour une récupération à la main.",
        "<b>5.0.0, Messenger</b> : jusqu'à 32 messages reçus, 16 envoyés et 8 brouillons dans le coffre de messages de la flash externe, gardés à travers les mises à jour compatibles et les extinctions ; état lu, état de remise et sources des accusés conservés ; un message en attente lors d'une coupure d'alimentation est marqué en échec dans Envoyés au démarrage suivant.",
        "<b>5.0.0, applications</b> : table de l'API overlay en flash interne, avec la compatibilité des anciennes applications GOGUFW prises en charge ; mode de réception et veille restaurés à la sortie d'une application. Search 1.6 revient à la radio en un seul EXIT ; APRS Edit 1.3, APRS RX 1.2 et APRS TX 1.9 partagent le profil APRS TX de GOGUFW (fréquence et puissance).",
        "<b>5.0.0, CHIRP 5.0.0-r2</b> : réglages des touches programmables alignés sur les numéros d'action du firmware ; seuls les réglages et brouillons Messenger modifiés sont écrits.",
        "<b>5.0.2 (7 décembre 2026), verrouillage et spectre</b> : F long verrouille et déverrouille de nouveau Messenger, HEARD, Range Check et les deux applications FM ; les actions des touches latérales sont bloquées pendant le verrouillage ; <b>SetLck</b> choisit si le PTT est verrouillé aussi. Sur le graphe du spectre, MENU court bascule entre VFO et mémoires (MENU long : remise à zéro).",
        "<b>5.0.2, Messenger</b> : les messages chargés après un redémarrage sont marqués <b>OLD</b> dans la Boîte de réception et les Envoyés ; l'Action Picker est retiré de l'édition GOGUFW pour tenir en flash interne (les touches F1, F2 et MENU long restent programmables dans le menu).",
        "<b>5.0.2, applications</b> : APRS Map 2.5.1 et 2.5.6 peuvent mettre à jour la position du profil APRS TX partagé ; FM VFO et FM Memory de GOGUFW rétablies (F + 0 ouvre le dernier mode utilisé) ; ACARS RX GOGU et son accord temporaire sur 131,725 MHz AM rétablis. Les essais sur une vraie radio restent à faire, selon l'auteur.",
    ])
    s += [H("Nouveautés de la 3.6.2 et de la 3.6.3 (d'après le CHANGELOG)")]
    s += Bul([
        "<b>3.6.3, spectre</b> : le comportement d'Armel (une mesure par colonne) est gardé jusqu'à 128 échantillons ; 256, 512 et 1024 remplissent un tampon caché et n'affichent que des balayages complets de 128 colonnes, pour que des balayages partiels ou de vieux pics de bruit n'aplatissent pas le graphe. Choix VFO corrigés : <b>16 à 1024</b> échantillons ; un réglage 2048 enregistré est ramené à 1024. Même échelle et même tampon pour le spectre des mémoires.",
        "<b>3.6.3, canaux</b> : le Scrambler redevient un réglage du moment : il s'applique tout de suite au VFO actif sans réécrire la mémoire ; pas, puissance, largeur et Scrambler reprennent les valeurs enregistrées (CHIRP / EEPROM) au retour sur le canal, sauf <b>Save Channel</b>. Le pas changé au menu ou à la touche latérale s'affiche tout de suite.",
        "<b>3.6.3, applications</b> : extension de capacités GOGU niveau 5, avec une cible de réception AM non enregistrée : <b>ACARS RX 0.2</b> (nom installé « ACARS RX GOGU ») s'ouvre directement sur <b>131,725 MHz AM</b> sans toucher au canal choisi, puis rétablit la radio à la sortie. Sélection du profil APRS corrigée (fréquence et puissance lues dans le profil GOGU APRS TX seulement). FM VFO, FM Memory et Search sont inchangées.",
        "<b>3.6.2</b> : réglage Scrambler par canal rétabli dans l'édition Fusion de GOGUFW, appliqué à la réception FM et à l'émission vocale (DTMF, FSK, tonalités, Roger et MDC partent sans inversion), petit « S » dans la barre d'état ; retour d'une application : le compte à rebours d'économie d'énergie repart, la radio ne se met plus en veille dès le retour à l'écran normal.",
    ])
    s += [Note("Note du guide.", "Le Scrambler (inversion de voix) est un brouillage : ne l'utilise pas sur les bandes amateurs (fiche L02 du livret des firmwares, point 4).")]
    s += [H("Nouveautés de la 3.6.0 (d'après le CHANGELOG)")]
    s += Bul([
        "<b>Spectre</b> : 16 à 2048 échantillons en VFO, calcul de la fenêtre centrée et des bords de bande corrigé, hauteur du graphe inchangée, valeur « M--- » qui restait affichée corrigée, icône de batterie identique à celle de la radio.",
        "<b>API overlay</b> : passage à l'API 4 officielle de F4HWN, qui ne fait qu'ajouter des services ; sélection d'une mémoire appliquée sans risque à la fermeture de l'application ; position GPS « indisponible » tant qu'aucune position réelle n'est fournie, pour que les applications prennent leur position enregistrée.",
        "<b>Émission vocale depuis une application</b> : elle passe par le même chemin que le PTT de la radio (filtrage audio, PTT-ID) ; la sortie de l'application rétablit le squelch et la puissance du VFO choisi.",
        "<b>SetRxG</b> (nouveau réglage, venu de F4HWN 7.0) : porte audio de réception du BK4829. Le compandeur en réception l'impose ; sinon, la couper laisse passer les modulations plus faibles, avec plus de souffle entre les mots. Réglages du compandeur corrigés pour le BK4829.",
        "<b>FM</b> : FM VFO et FM Memory passent en 3.6.0-gogu (barre d'état continue, verrouillage du clavier) ; à réinstaller ensemble.",
        "<b>Messenger</b> : AUTO CHECK bloqué traité comme un SEND PING bloqué, alerte « dit, diit » à 650 Hz jouée tout de suite, nouvelles petites icônes (Zz pour l'économie d'énergie, enveloppe, maillon AUTO CHECK, No FSK, No Roger).",
        "<b>Mémoire</b> : 520 octets de RAM gagnés sans réduire la pile ni l'espace des applications ; RF Log Lite garde ses 20 entrées.",
    ])
    s += [P("Sauvegarde la radio avec CHIRP avant la mise à jour et garde à portée de main une image de récupération DFU qui fonctionne. La liste complète des changements depuis la 2.3.1 est dans CHANGELOG.md.")]

    s += [CondPageBreak(60 * mm), H("Messenger")]
    s += [P("Messenger envoie et reçoit de courts messages texte directement entre radios GOGUFW compatibles, en FSK. Il fonctionne à côté de l'usage analogique normal : "
            "recevoir des messages ne demande pas de laisser l'écran Messenger ouvert.")]
    s += [P("Les nouveaux messages utilisent une alerte monophonique de téléphone classique, mesurée sur la référence Nokia demandée : quatre notes égales de 932 Hz et 200 ms en deux paires rapprochées, "
            "avec une pause plus longue entre les paires. L'accusé de réception (ACK) utilise le même court bip de confirmation qu'un PONG manuel. Les deux suivent le réglage MsgBeep de Messenger.")]
    s += Bul([
        "messages de 36 caractères, saisie de type T9 ;",
        "boîte de réception de 16 messages, liste des envoyés de 8 messages et 8 brouillons de messages rapides modifiables ;",
        "accusés de réception, état des nouvelles tentatives et jusqu'à trois indicatifs ayant répondu ;",
        "commandes Répondre, Renvoyer et Supprimer ; protection contre les messages en double ;",
        "un indicatif de station commun, <b>CllSgn</b>, utilisé par Messenger et par les applications APRS TX / Beacon compatibles, avec des réglages de réception, d'ACK, de bip d'alerte et de LED ;",
        "une courte trame de réveil avant la première tentative d'envoi, pour mieux recevoir quand la radio de destination est au repos ;",
        "une protection <b>No FSK TX</b> par canal, pour les canaux où l'émission Messenger doit rester interdite ;",
        "des contrôles de fréquence d'émission, F Lock, modulation et règles de canal avant chaque message, nouvelle tentative, ACK, PING ou PONG ;",
        "une fenêtre claire « émission bloquée » qui indique la cause : No FSK, fréquence, modulation, configuration ou batterie.",
    ])
    s += [P("Ouvre Messenger avec <b>F + MENU</b>, ou affecte <b>MESSENGER</b> à une touche latérale. Cette action est une bascule : utilise-la de nouveau sur l'écran d'accueil de Messenger pour revenir à la radio.")]
    s += [Img("man_gogu_msg1.png", width=FW, max_h=44 * mm, caption="Accueil de Messenger, réglages de la messagerie et éditeur d'un nouveau message."),
          Img("man_gogu_msg2.png", width=FW, max_h=44 * mm, caption="Brouillons de messages rapides, message reçu ouvert et liste des messages envoyés.")]
    s += [H("Commandes de Messenger"), Tab([
        ["Écran", "Commandes"],
        ["Accueil", "UP / DOWN choisit Inbox, Compose, Sent ou Drafts ; MENU ouvre ; EXIT revient à la radio."],
        ["Inbox / Sent", "Quatre lignes visibles ; UP / DOWN choisit ; MENU lit ; F supprime ; EXIT revient. Les lignes de la boîte de réception montrent l'état non lu, l'expéditeur, un aperçu et l'âge ; "
                         "celles des envoyés montrent l'état de remise, un aperçu et l'âge."],
        ["Lecture", "UP / DOWN change de message ; MENU répond ou renvoie ; F supprime ; EXIT revient."],
        ["Rédaction / brouillon", "Les touches numériques saisissent le texte ; un appui long donne le chiffre ; * fait tourner B / b / 2 ; F efface ; MENU envoie ; EXIT revient."],
    ], [2.0, 6.0])]

    s += [CondPageBreak(60 * mm), H("HEARD et Range Check")]
    s += [P("HEARD enregistre les paquets Messenger reçus récemment : indicatif, tension de la batterie quand elle est disponible, barre et valeur de RSSI, type de paquet et âge. "
            "Range Check fonctionne maintenant directement dans la même liste, sans ouvrir de vue de résultat séparée.")]
    s += Bul([
        "Ouvre HEARD avec <b>F + 7</b>, ou affecte <b>HEARD</b> à une touche latérale.",
        "Appuie sur <b>MENU</b> dans HEARD pour ouvrir <b>SEND PING</b> et <b>AUTO CHECK</b>. SEND PING lance le Range Check normal de 12 secondes.",
        "AUTO CHECK propose <b>OFF, 30 secondes, 1, 5 et 10 minutes</b> et peut répéter le contrôle sur tous les écrans normaux. Un PONG reçu met HEARD à jour sans bruit ; un cycle sans réponse donne tout de suite "
        "une double tonalité descendante discrète (450 puis 320 Hz). Une émission ou une réception vocale en cours et le balayage reportent le contrôle jusqu'à ce que la voie radio soit libre.",
        "Choisir un AUTO CHECK périodique envoie le premier PING tout de suite. Son emplacement dans la barre d'état (celui du VOX) reste vide jusqu'au premier résultat. Une icône de maillon reste fixe après un PONG ; "
        "la même icône clignote chaque seconde si la fenêtre de réponse de 12 secondes se termine sans réponse. Les contrôles suivants gardent le dernier résultat affiché jusqu'au suivant. Si le VOX est actif, son icône passe avant et la marque AUTO CHECK est masquée.",
        "L'enveloppe de Messenger ne dépend pas d'AUTO CHECK : elle n'apparaît que s'il reste au moins un message non lu et disparaît dès que le dernier est lu ou supprimé.",
        "Les lignes MSG, ACK, PNG et PON restent visibles pendant le contrôle. Chaque station qui répond remonte en tête avec sa tension et son RSSI.",
        "Chaque ligne a quatre groupes séparés : identifiant de la station avec la tension, barre de RSSI avec la valeur, type de paquet et âge, dans une petite police alignée sur l'identifiant.",
        "<b>UP / DOWN</b> parcourt les entrées ; <b>EXIT</b> revient à la radio.",
        "Si un PING, manuel ou automatique, ne peut pas partir (règle du canal ou de la fréquence, modulation, batterie), le même avertissement « émission bloquée » s'affiche, avec une tonalité d'erreur courte-longue à 650 Hz (« dit, diit »). Un AUTO CHECK bloqué est alors annulé, au lieu de sembler toujours actif.",
        "<b>RngRsp</b> commande les réponses PONG automatiques. Des délais d'ACK et de PONG aléatoires réduisent les collisions quand plusieurs radios répondent ensemble.",
    ])
    s += [P("L'action HEARD affectée à une touche se comporte aussi comme une bascule.")]
    s += [Img("man_gogu_heard.png", width=FW, max_h=44 * mm, caption="Résultat AUTO CHECK dans la barre d'état, liste HEARD avec un PONG, menu d'actions de HEARD.")]

    s += [CondPageBreak(50 * mm), H("RF Log Lite")]
    s += [P("RF Log Lite est l'historique d'activité compact et économe en mémoire de GOGUFW. Il garde les 20 derniers événements analogiques RX / TX terminés et montre le nom du canal ou la fréquence du VFO, "
            "le sens, la durée MM:SS et l'âge. La liste est gardée seulement en mémoire vive et s'efface au redémarrage, ce qui évite d'écrire dans la mémoire flash externe.")]
    s += [P("Affecte <b>RF LOG</b> directement à une action de touche latérale. <b>UP / DOWN</b> parcourt les entrées une par une, <b>MENU / SELECT</b> charge le canal mémoire ou la fréquence choisis dans le VFO actif, "
            "et <b>EXIT</b> revient sans rien changer.")]
    s += [H("CALLTX")]
    s += [P("CALLTX émet l'une de cinq mélodies d'alerte au choix, par la voie d'émission normale de la radio.")]
    s += Bul([
        "<b>F + 9</b> émet la mélodie choisie.",
        "<b>CllTon</b> choisit la mélodie et permet de l'écouter ; <b>CllVol</b> choisit un niveau de générateur de tonalité faible ou fort.",
        "La mélodie termine sa phrase en cours sans couper la dernière note. CALLTX n'ajoute ni le bip Roger normal ni la fin MDC.",
        "Affecte <b>CALLTX</b> à une touche latérale pour un accès direct.",
    ])
    s += [Img("man_gogu_outils.png", width=FW, max_h=44 * mm, caption="RF Log Lite, choix de la mélodie CALLTX et station FM enregistrée avec son nom.")]

    s += [CondPageBreak(50 * mm), H("Radio FM (radiodiffusion)")]
    s += [P("GOGUFW 3.2.0 garde résidents le pilote BK1080 et le lien avec la mémoire, mais fait tourner l'interface à partir de deux applications overlay obligatoires. Installe <b>FMVFO.app</b> et <b>FMMemory.app</b> "
            "depuis la page <b>Apps</b> d'UV Studio. Ce découpage ne se voit pas à l'usage, libère de la place dans le firmware et ne change pas les données FM enregistrées.")]
    s += Bul([
        "<b>F + 0</b> ouvre le dernier mode FM utilisé depuis l'écran normal de la radio.",
        "Appui long sur <b>3</b> : passe de FM VFO à FM Memory et inversement.",
        "<b>EXIT</b> ou <b>F + 0</b> ferme la FM et revient à l'écran radio, dans l'état VFO / MR d'où elle a été ouverte.",
        "Si le canal radio choisi reçoit un signal, la FM laisse temporairement la place à l'écran et à l'audio de réception normaux. Cinq secondes après la fin de la réception, le même mode FM, la même bande et la même fréquence ou mémoire reviennent automatiquement.",
        "<b>MENU</b> ouvre le menu FM de GOGUFW. <b>*</b> lance le balayage manuel et <b>F + *</b> le balayage automatique avec confirmation. Pendant le balayage manuel, UP / DOWN continue dans un sens ou dans l'autre et EXIT revient au VFO normal.",
        "La radio garde 48 mémoires FM nommées, avec renommage et suppression, enregistrement de canal, quatre bandes réglables et <b>LIVE RSSI</b>. Les réglages, mémoires et noms existants sont repris sans conversion.",
        "Dans les applications FM 3.6.0, la barre d'état complète reste visible pendant le réglage et les menus. Un appui long sur <b>F</b> verrouille ou déverrouille le clavier comme d'habitude, et les indicateurs F / verrouillage restent justes.",
    ])
    s += [H("Recherche de fréquence et de ton")]
    s += [P("Ouvre <b>Search Frequency</b> avec <b>F + 4</b>, ou <b>Search Tone</b> avec <b>F + *</b>. Les deux écrans ont le même en-tête, le même état, les mêmes lignes de fréquence et de ton et les mêmes commandes en bas que les autres outils GOGUFW. "
            "Installe la Search.app de la version pour utiliser ces raccourcis. Search v1.5 utilise l'API overlay corrigée, suit le canal Full Watch A / B / C / D affiché après les rotations de veille, "
            "et centre les lignes d'état, de fréquence et de ton entre les séparateurs pointillés.")]
    s += [P("Une fois un résultat trouvé, appuie sur <b>MENU / SAVE</b>, choisis une mémoire de destination avec UP / DOWN ou les touches numériques, puis appuie sur <b>MENU</b> et confirme SAVE?. "
            "Les mémoires vides sont marquées CH-xxxx ; les occupées montrent le numéro et le nom du canal, raccourci avec « .. » si besoin. Un résultat enregistré s'ouvre directement en mode MR, sans ouvrir aussi le menu principal.")]
    s += [P("Les mémoires créées par la recherche gardent la puissance réglée avant la recherche, utilisent la bande <b>NARROW</b> et enregistrent les résultats de la bande aviation en <b>AM</b> plutôt qu'en FM.")]
    s += [Img("man_gogu_search.png", width=FW, max_h=44 * mm, caption="Recherche de fréquence, identification du ton et spectre des canaux mémoire.")]

    s += [CondPageBreak(50 * mm), H("Applications overlay")]
    s += [P("GOGUFW offre 48 emplacements d'applications en mémoire flash externe. Les emplacements vides sont masqués ; un appui long sur UP / DOWN parcourt vite la liste et * fait passer la colonne de droite de la taille à la version de l'application. "
            "Installe les fichiers .app depuis la page <b>Apps</b> d'UV Studio d'Armel, radio en fonctionnement normal.")]
    s += [P("GOGUFW 3.6.0 expose le contrat officiel de F4HWN ABI 1 / API 4, qui ne fait qu'ajouter des services à la suite : accès aux canaux mémoire et sélection d'une mémoire, puissance d'émission par application, emplacement du service de position GPS. Les services propres à GOGUFW utilisent APP_CAP_GOGU_EXT et une table d'extension versionnée à part. GOGUFW 3.6.3 fait passer cette extension au niveau 5, avec une cible de réception AM privée et non enregistrée, utilisée par ACARS RX 0.2. "
            "Cela remplace la disposition expérimentale API 4 à 9 : les anciennes applications GOGUFW compilées pour elle ne sont pas compatibles. Les applications compilées pour le préfixe officiel API 3 de GOGUFW 3.3.1 à 3.3.5 restent compatibles "
            "avec la 3.6.3 et n'ont pas besoin d'être réinstallées pour une mise à jour du firmware seul. Les applications officielles API 3 fonctionnent quand les capacités résidentes qu'elles déclarent sont disponibles ; Beam n'est toujours pas pris en charge.")]
    s += [H("Règles par canal et indicateurs de l'écran principal")]
    s += Bul([
        "<b>No FSK TX</b> bloque l'émission Messenger et Range Check sur un canal mémoire, tout en laissant disponibles l'émission vocale normale et la réception FSK.",
        "<b>No Roger</b> supprime le bip Roger choisi ou la fin MDC sur un canal mémoire.",
        "L'icône d'onde radio indique que l'émission FSK est permise sur ce canal mémoire.",
        "L'icône de note de musique indique que le choix global Roger / MDC est actif et permis sur ce canal mémoire.",
        "Ces réglages apparaissent comme des colonnes normales de la liste des mémoires et sous <b>Properties → Extra</b> dans le module CHIRP personnalisé.",
    ])
    s += [Img("man_gogu_signes.png", width=FW * 0.45, max_h=34 * mm, caption="Symboles FSK et Roger sur l'écran de la radio.")]

    s += [CondPageBreak(50 * mm), H("Spectre")]
    s += [P("Ouvre le spectre avec <b>F + 5</b>.")]
    s += Bul([
        "Depuis le mode MR, il balaye les mémoires valides enregistrées et affiche le nom et la fréquence du canal choisi. Depuis le mode VFO, il balaye une plage de fréquences continue.",
        "En mode VFO, on choisit 16, 32, 64, 128, 256, 512 ou 1024 échantillons. Jusqu'à 128, une mesure par colonne, comme chez Armel. Les modes plus larges remplissent le balayage en cours dans un tampon caché et n'affichent que des images complètes de 128 colonnes : un balayage partiel ou d'anciens pics de bruit ne peuvent plus aplatir ni trouer le graphe.",
        "Le spectre des mémoires utilise la même échelle et le même tampon de balayage complet quand plus de 128 canaux enregistrés sont balayés.",
        "Appuie sur <b>PTT</b> sur un pic pour arrêter et écouter. <b>MENU</b> pendant l'écoute permet de voir ou de régler les commandes LNA / PGA.",
        "Appuie de nouveau sur <b>PTT</b> pour ouvrir le canal MR enregistré ou transférer un pic VFO dans le VFO actif ; cela n'émet pas.",
        "<b>UP / DOWN</b> reprend le balayage, <b>EXIT</b> revient et <b>SIDE1</b> exclut temporairement le pic en cours.",
    ])
    s += [H("Multiboot")]
    s += [P("Maintiens <b>MENU en allumant la radio</b> pour ouvrir le choix de l'emplacement de firmware.")]
    s += Bul([
        "À la première utilisation, GOGUFW crée une sauvegarde unique du firmware principal dans l'emplacement 0. N'interromps pas Init Main.",
        "Les images des emplacements sont entièrement vérifiées (CRC) avant l'effacement de la mémoire flash interne.",
        "Chaque emplacement utilise par défaut sa propre banque de réglages, réglages et brouillons Messenger et noms des stations FM compris. SetCfg peut associer volontairement un emplacement à une banque de réglages compatible.",
        "La calibration et le logo de démarrage restent communs.",
        "GOGUFW peut tourner comme firmware principal ou depuis un emplacement, et utilise le format d'image multiboot officiel de F4HWN.",
    ])
    s += [CondPageBreak(50 * mm), H("Raccourcis rapides"), Tab([
        ["Fonction", "Raccourci"],
        ["Messenger", "F + MENU"],
        ["HEARD / Range Check", "F + 7"],
        ["CALLTX", "F + 9"],
        ["Radio FM", "F + 0 ; demande FMVFO.app et FMMemory.app"],
        ["Search Frequency", "F + 4 ; demande la Search.app de la version"],
        ["Search Tone", "F + * ; demande la Search.app de la version"],
        ["Spectre", "F + 5"],
        ["Cycle du rétroéclairage forcé", "F + 8 : toujours allumé, toujours éteint, réglage enregistré"],
        ["Verrouillage du clavier", "appui long sur F"],
        ["RF Log Lite", "affecter RF LOG à une touche latérale"],
        ["Multiboot", "MENU maintenu à l'allumage"],
    ], [2.8, 5.2])]
    s += [Sp(3), H("CHIRP")]
    s += [P("Utilise le module qui correspond à la version du firmware. Pour GOGUFW 5.1.0 :")]
    s += Bul([
        "1. Lance CHIRP et choisis <b>File → Load Module</b>.",
        "2. Choisis GOGUFW_5.1.0_chirp_module.py.",
        "3. Lis la radio avec <b>Quansheng → UV-K1 / UV-K5 V3 GOGUFW Messenger</b>.",
        "4. Modifie selon tes besoins les canaux, les actions des touches latérales, les réglages Messenger / Call, les noms FM, No FSK TX, No Roger, Scrambler et Compander.",
        "5. Envoie l'image terminée dans la radio.",
    ])
    s += [P("Le firmware et le module gèrent les 1024 canaux mémoire de la radio. N'utilise pas un ancien module GOGUFW avec cette version : il pourrait ne pas comprendre les nouveaux champs d'actions de touches ou de canal et les écraser.")]
    s += [H("Compiler depuis les sources")]
    s += [P("Le préréglage Fusion demande CMake, Ninja et la chaîne de compilation ARM GNU Embedded (arm-none-eabi-gcc) :")]
    s += [Code("cmake --preset Fusion --fresh\ncmake --build --preset Fusion")]
    s += [P("La compilation produit le gogufw.bin normal et le fichier multiboot au nom standard f4hwn.gogufw.v3.6.3.bin. Les applications FM associées se compilent avec build.sh dans App/apps/fm et App/apps/fmmemory : "
            "elles donnent FMVFO.app et FMMemory.app. Pour préparer l'environnement, voir BUILD_VSCODE_MAC.md ou BUILD_WITH_VSCODE.md.")]

    s += [CondPageBreak(60 * mm), H("Crédits et licence")]
    s += [P("GOGUFW n'est pas un firmware écrit de zéro. Il s'appuie sur plusieurs générations de travaux de la communauté Quansheng ; le tableau ci-dessous décrit les parties qui ont directement rejoint le projet ou servi de référence documentée.")]
    s += [Tab([
        ["Projet / contributeur", "Apport utilisé par GOGUFW"],
        ["Dual Tachyon", "Base du firmware ouvert d'origine de l'UV-K5, pilotes matériels et mécanique AirCopy / FSK que la couche radio de Messenger adapte sur la plateforme BK4829."],
        ["OneOfEleven", "Travaux de fond hérités par la lignée des firmwares, dont la correction AM et les bases radio bas niveau."],
        ["fagci", "Analyseur de spectre d'origine, repris et adapté par egzumer puis F4HWN."],
        ["egzumer", "La base de firmware personnalisé qui a réuni les modifications OneOfEleven, le spectre de fagci et l'ensemble des fonctions radio étendues."],
        ["Armel / F4HWN", "La base Fusion directe de GOGUFW : intégration UV-K1 / UV-K5 V3, améliorations radio et interface, Action Picker, multiboot officiel et RF Log d'origine, qui a inspiré RF Log Lite."],
        ["muzkr", "Portage commun UV-K1 / UV-K5 V3 sur PY32F071, support de la carte, pilotes et travail sur la flash SPI externe et les réglages."],
        ["mrkusypl et Tunas1337", "Optimisations, travaux FM, interface, spectre et matériel intégrés par la base F4HWN."],
        ["joaquimorg et Kamil / NUNU", "Travaux antérieurs de messagerie radio à radio sur UV-K5, qui ont établi la fonction et servi de comparaison ; le spectre manuel de NUNU a servi de référence. "
                                       "GOGUFW utilise son propre format de paquet, son stockage, son interface, sa logique de réveil / ACK et son Range Check multi-radios."],
        ["Gogu-Qs", "Messenger, HEARD, Range Check multi-radios, fiabilité réveil / ACK / PONG, CALLTX et ses mélodies, noms FM et Live RSSI, règles de canal, adaptations de l'interface et intégration CHIRP. "
                    "RF Log Lite, inspiré du RF Log d'Armel, a été réécrit de façon indépendante en version réduite de 20 entrées en mémoire vive."],
    ], [2.2, 5.8])]
    s += [P("Remerciements particuliers de l'auteur à lohtse, mkalin22, Konstantin Leibovitch et Robby69, ainsi qu'aux membres de la communauté qui ont fourni des rapports reproductibles sur radio réelle, "
            "des retours de configuration de compilation et des tests de non-régression pour Messenger, Range Check, le spectre, la FM et la sécurité radio.", st_cap)]
    s += [P("Ce firmware est fourni tel quel. Chacun est responsable du respect des règles de licence, de fréquences, de puissance et d'émission de son pays.", st_cap)]
    return s


# ============================================================================ M03 Brass (ex-NR7Y CW)
def m03():
    s = Fiche("m03", CH, "M03", "Manuel Brass (ex-NR7Y CW)",
              "Manuel d'origine du firmware CW Brass (ex-NR7Y), traduit : flasher, écran, menus CW, Code Practice, paddle, F4HWN",
              "documentation v2.0, traduite")
    s += head([
        ["Firmware", "Firmware CW de NR7Y, nommé <b>Brass</b> depuis la v2.0 (« Apex » dans les éditions précédentes de ce guide), basé sur le code v6.x de F4HWN (jusqu'à F4HWN v6.3.0 pour la v2.0, puis F4HWN v7.0.0 depuis la v3.0), pour UV-K5 V3 et UV-K1. Dernière version : v3.1 (22 décembre 2026). Fiche du guide : K14."],
        ["Manuel", "« CW Firmware Docs », manuel compagnon (dépôt mis à jour le 11 novembre 2026), pour le firmware Brass v2.0. Seules les parties UV-K5 V3 et UV-K1 sont reprises ; les pages « F4HWN Functions » et « Release notes » sont traduites en fin de fiche. Les menus du manuel donnent encore 10 à 45 mots par minute et 450 à 800 Hz ; les notes de la v2.0 annoncent 60 mots par minute et 400 à 900 Hz."],
        ["Sources", "Documentation : briand.github.io/cw-firmware-docs (dépôt github.com/briand/cw-firmware-docs). Firmware : github.com/briand/uv-k1-k5v3-firmware-custom"],
        ["Licence", "Documentation : CC BY-NC-SA 4.0, © 2026 NR7Y et contributeurs (même licence que ce livre). Firmware : Apache 2.0. Schéma de modification d'origine : MentalDetector."],
    ])
    s += [Note("Ce qui change avec la v3.0 et la v3.1 (d'après le README du dépôt).",
               "Le manuel ci-dessous décrit la v2.0. Depuis la v3.0 : <b>1. Flashe avec UV Studio seulement</b>, et laisse la radio branchée jusqu'à la fin des trois étapes (firmware, redémarrage, ressources). Sinon l'écran reste vide ; rien n'est abîmé, il suffit de recommencer. "
               "Il n'y a plus de fichier .uf2 ; si tu avais remplacé le bootloader par MOTO pour ces fichiers, remets celui d'origine avec ICHI. "
               "<b>2. Calibration</b> : sous toutes les versions NR7Y / Brass jusqu'à la v2.0, UV Studio et UV Tools la lisaient et l'écrivaient à la mauvaise adresse. Une sauvegarde faite sous ces versions n'est pas ta calibration : jette-la. Une restauration écrivait sur les canaux 481 à 512 : vérifie-les. La vraie calibration n'a jamais été touchée. Depuis la v3.0, tout marche ; les sauvegardes faites sous Fusion ont toujours été bonnes. "
               "<b>3. Applications</b> : prends celles de F4HWN v7.0.0. "
               "<b>4. Lecture en Morse</b> : avec <b>CWenun</b> sur ON, la radio lit en CW les catégories, réglages et valeurs du menu, les changements de mode, l'entrée dans Code Practice et la vitesse ; l'action <b>CW READ ITEM</b> lit la position dans le menu, ou le nom, le numéro ou la fréquence du canal. Allumer en tenant la touche latérale 2 seule active CWenun et met CW READ ITEM (court) et CW SPEED (long) sur cette touche ; la radio envoie RRR quand elle est prête."), Sp(2)]
    s += [H("Pourquoi le mode CW ?")]
    s += [P("Ce mod s'appuie sur les firmwares open source existants des radios. Ils sont excellents, mais ne permettent pas d'émettre en CW (onde entretenue, code Morse). "
            "Le mod CW permet une émission Morse précise et apporte un riche ensemble de fonctions pour l'opérateur CW :")]
    s += Bul([
        "manipulateur iambique automatique, modes A, B, Ultimatic et Bug ;",
        "paddle avec les touches PTT et Side1 ;",
        "paddle externe avec modification (branchement direct d'un paddle standard sans changer de câble) ou sans modification (avec un câble spécial) ;",
        "enregistrement de messages au manipulateur et relecture ;",
        "mode Code Practice avec envoi optionnel par la lampe LED, exercices d'envoi et de copie d'indicatifs avec espacement Farnsworth ;",
        "« proper roger », fenêtre de vitesse CW, délai limite d'émission si le manipulateur reste bloqué ;",
        "RIT / XIT et d'autres actions CW rapides pour les touches latérales.",
    ])
    s += [P("Le firmware Fusion d'Armel (F4HWN) pour l'UV-K5 V3 et l'UV-K1 est la base : très complet et activement développé. L'auteur essaie de suivre ses changements et nouvelles fonctions. "
            "Chaque projet d'origine a sa propre documentation ; ce manuel ne décrit que les ajouts CW. Corrections et ajouts sont les bienvenus sur le dépôt de la documentation.", st_cap)]

    s += [CondPageBreak(60 * mm), H("Identifier sa radio")]
    s += [P("Le firmware (sources et fichiers compilés) n'est pas le même selon le modèle de radio ; l'UV-K5 V3 et l'UV-K1 utilisent le même. Il faut charger le firmware de son modèle : "
            "le mauvais ne fonctionnera pas et demandera un nouveau flashage ; dans les pires cas signalés, il a fallu des méthodes lourdes pour remettre la radio en état. "
            "La modification pour le paddle est semblable d'un modèle à l'autre, mais la carte, les points de soudure et les illustrations diffèrent.")]
    s += Bul([
        "<b>UV-K5 V3</b> : le boîtier ressemble aux anciens modèles, noir avec un tour d'écran gris. On ne le reconnaît que si l'annonce indique « V3 », ou en regardant l'étiquette derrière la batterie : elle porte « V3 ». À l'intérieur, la carte est marquée V2.x (2.0 et 2.1 vus jusqu'ici).",
        "<b>Attention</b> : il existe une version dont l'étiquette porte V3 mais dont la carte est marquée V1.8, avec un autre microcontrôleur (parfois « V2 » écrit au feutre sur la carte). C'est une <b>version 2</b> : elle ne fonctionne avec aucun de ces firmwares. Elle serait rare (discussion n° 54 du dépôt d'Armel).",
        "<b>UV-K1</b> : c'est une K1. Les deux boîtiers, avec ou sans « menton », ont la même électronique.",
    ])
    s += [Img("man_apex_etiquettes.png", width=FW * 0.6, max_h=62 * mm, caption="Étiquettes derrière la batterie : UV-K5 V3 (à gauche) et UV-K1 (à droite). Photos du manuel d'origine.")]

    s += [CondPageBreak(60 * mm), H("Télécharger et flasher")]
    s += [Note("Danger.", "Assure-toi de connaître le modèle de ta radio et d'utiliser la bonne famille de firmware et le bon outil ou mode de flashage. "
                         "Il est très facile de flasher le mauvais firmware ou d'utiliser le mauvais mode, et très difficile de réparer ensuite.")]
    s += [P("Télécharge un fichier prêt à flasher sur la page Releases du dépôt : inutile de compiler quoi que ce soit (les sources permettent aussi de le faire). "
            "Pour UV-K5 V3 / UV-K1 : <b>brass.k1-k5v3.v2.0.bin</b> et le module CHIRP <b>brass.k1-k5v3.chirp.v2.0.py</b> (un fichier <b>.uf2</b> existait aussi ; il n'est plus publié depuis la v3.0). Ce qui change à chaque version : voir les notes de version, plus bas.")]
    s += [Note("Mise à jour depuis la v1.x.", "La v2.0 change l'organisation des réglages. Enregistre une image CHIRP avec ton module v1.x <b>avant</b> de flasher, "
               "sinon tes réglages CW, tes messages et tes affectations de touches reviennent à leurs valeurs par défaut. Suis les étapes « Avant de mettre à jour » des notes de version."),
          Note("Multiboot.", "Depuis la v2.0, le firmware UV-K5 V3 / UV-K1 peut garder plusieurs images de firmware dans la radio et passer de l'une à l'autre à l'allumage. "
               "Flasher avec l'un de ces outils met aussi à jour l'emplacement Main du multiboot. Lis la partie « Multiboot » (fonctions F4HWN, plus bas) avant de flasher par-dessus "
               "une installation multiboot ou de mettre un firmware dans un emplacement.")]
    s += [P("Utilise le module CHIRP de la même version que le firmware. Les modules récents vérifient la radio avant l'envoi et refusent d'écrire dans une radio qui tourne avec un firmware plus ancien, car cela brouillerait ses réglages de canaux CW et USB. "
            "Si CHIRP dit que le firmware de la radio est trop ancien, flashe d'abord le nouveau firmware, puis envoie. Une image enregistrée avec un ancien firmware s'ouvre encore et est convertie au chargement.")]
    s += Bul([
        "<b>Conseil</b> : si tu n'as jamais sauvegardé les données de calibration de ta radio, c'est le moment. Démarre en mode normal et utilise l'outil web ci-dessous pour copier la calibration. "
        "Range-la en lieu sûr, par exemple sous le numéro de série de la radio. Les outils et firmwares font tout pour ne pas l'abîmer, mais une sauvegarde est un bon filet de sécurité.",
        "<b>Mode de flashage</b> : allume la radio en maintenant le PTT. La lampe LED s'allume, l'écran reste noir et éteint. Quand l'outil lance la mise à jour, la LED clignote.",
        "<b>Outils pour UV-K5 V3 / UV-K1</b> : UVTools2 d'Armel (armel.github.io/uvtools2) ou le Multi-firmware tool de n7six (n7six.github.io/UVTools) en mode K1 / K5 version 2. Les deux savent copier et restaurer la calibration.",
        "Les outils web dialoguent avec la radio par WebSerial, qui ne fonctionne que dans certains navigateurs récents.",
    ])
    s += [H("Programmer la radio avec CHIRP")]
    s += [P("Le module CHIRP permet de modifier depuis l'ordinateur les canaux, les messages CW, les actions des touches latérales et d'autres réglages. CHIRP ne le fournit pas : il se charge à partir du fichier téléchargé, ce qui demande le mode développeur de CHIRP, désactivé par défaut.")]
    s += Bul([
        "1. Installe une version récente de CHIRP-next si tu n'en as pas.",
        "2. Active le mode développeur : <b>Help → Developer Mode</b>. CHIRP demande à redémarrer : accepte. Une seule fois suffit.",
        "3. Charge le module : <b>File → Load Module</b>, puis choisis le fichier .py téléchargé. CHIRP avertit que les modules peuvent exécuter du code sur l'ordinateur : accepte pour continuer.",
        "4. Lis la radio : <b>Radio → Download from radio</b>. Choisis le fabricant <b>Quansheng</b>, le modèle <b>UV-K1 & UV-K5 V3 (F4HWN Fusion)</b> avec la variante <b>Brass</b>, puis ton port série. Chaque version du firmware publie un module CHIRP du même numéro, à côté du fichier du firmware : prends celui de la version qui tourne dans ta radio.",
        "5. Fais tes changements, puis <b>Radio → Upload to radio</b>.",
    ])
    s += [Note("Attention.", "Un module chargé ne dure que jusqu'à la fermeture de CHIRP. À chaque lancement, refais File → Load Module avant de lire ou d'écrire la radio : sinon la variante Brass n'apparaît pas. "
                            "N'utilise pas à la place un modèle Quansheng intégré à CHIRP : il ne connaît pas les réglages CW. Si CHIRP n'arrive pas à dialoguer avec la radio, vérifie qu'elle n'est pas en mode CW avec une entrée paddle par le port.")]

    s += [CondPageBreak(60 * mm), H("Écran principal : décodage CW")]
    s += [P("En mode CW, le firmware décode ce qui est manipulé, ton propre envoi comme le Morse entendu en réception, et l'affiche sur la ligne du milieu de l'écran.")]
    s += Bul([
        "Jusqu'à environ 19 caractères à la fois ; quand la ligne est pleine, l'ancien texte défile vers la gauche.",
        "Un petit triangle de lecture apparaît à gauche de la ligne pendant la relecture d'un message enregistré.",
        "Les zéros sont pointillés pour ne pas les confondre avec la lettre O.",
        "Les prosignes SK, BK, KA, SN, UR (U et R liés) et SOS s'affichent en lettres soulignées. Ceux qui ont le même code qu'une ponctuation s'affichent en symbole : BT =, AR +, KN ( et AS &.",
        "Sur l'UV-K5 V3 / UV-K1, <b>CWdisp</b> règle combien de temps ton texte envoyé reste affiché après la fin de la manipulation : environ 1, 5 ou 10 secondes, ou jusqu'à ce qu'il soit effacé.",
    ])
    s += [H("Indicateur d'entrée du manipulateur (UV-K5 V3 / UV-K1)"),
          P("Quand le VFO d'émission est en CW, la barre d'état en haut de l'écran affiche l'entrée du manipulateur en cours (CWkin), en deux ou trois lettres. "
            "Elle est à la place où F4HWN affiche le mode PTT, qui ne sert pas en CW. La première lettre est l'entrée, la deuxième <b>H</b> pour manipulateur droit (handkey) "
            "ou <b>I</b> pour iambique, et une troisième lettre <b>R</b> indique un paddle inversé."),
          Tab([["Indicateur", "Entrée du manipulateur"], ["PH", "PTT HandKey"], ["TH", "TRS HandKey"], ["SI / SIR", "Side Btn Iambic / Reversed"],
               ["TI / TIR", "TRS Iambic / Reversed"], ["BI / BIR", "TRS+Btn Iambic / Reversed"], ["UI / UIR", "USB Port Iambic / Reversed"], ["UH", "USB Port HandKey"]], [2.0, 6.0]), Sp(2)]
    s += [H("Raccourcis de l'écran principal"), keys([
        ["0 / FM long", "Fait tourner la modulation : FM → AM → USB → CW → FM."],
        ["F puis 0 / FM long", "Active la radio FM (radiodiffusion)."],
        ["F puis 4 long", "Change la largeur du filtre."],
        ["F puis 5 long", "Lance le Code Practice Oscillator."],
        ["7 / VOX long", "Active ou coupe le break-in CW (CWbkin)."],
        ["8 / R long", "Active ou coupe le cross-mode SSB."],
        ["* (en CW)", "Ouvre le réglage RIT / XIT. Dans les autres modes, * fonctionne comme avant."],
    ], fr=(2.2, 5.8))]
    s += Bul([
        "<b>Modulation</b> : le firmware ouvre le squelch en permanence en passant en USB et en CW. Utilise la touche latérale 1 (ou une autre touche affectée à l'action monitor) pour le refermer. "
        "<b>Attention</b> : le mode USB permet de <i>recevoir</i> la BLU supérieure, il <b>n'émet pas</b> en BLU : en émission, la radio émet de la FM ordinaire. Un opérateur BLU comprendra sans doute ta voix, mais elle sonnera mal.",
        "<b>Filtre</b> : F puis 4 long passe le filtre de large à étroit en FM et en AM ; la ligne d'information du VFO affiche la largeur. La CW et l'USB n'ont qu'un filtre de 6,25 kHz : rien à changer, l'appui donne une erreur (un court point à 500 Hz en CW), "
        "la ligne n'affiche pas de largeur et le menu Filter ne propose que 6.25k. La puce BK4829 a des réglages plus étroits sur le papier, mais en CW ils mesurent comme 6,25 kHz : environ 6,5 à 7 kHz autour de la fréquence reçue, un signal à 3 kHz s'entend donc encore. "
        "L'action de touche latérale FILTER WIDTH fait la même chose.",
        "<b>Code Practice</b> : la radio doit déjà être en mode CW sur le VFO en cours, sinon un bip d'erreur retentit (voir plus bas).",
        "<b>Break-in</b> : même réglage que CWbkin dans le menu. Un indicateur BKIN apparaît en haut de l'écran quand le break-in est actif en CW.",
        "<b>Cross-mode SSB</b> : décale ta fréquence CW émise de la valeur de la tonalité (CWfreq), pour qu'elle tombe dans la bande passante d'un opérateur en BLU sur la même fréquence. "
        "Exemple : il écoute 144,200 en USB et ta tonalité est réglée à 600 Hz : en émettant sur 144,200 avec le cross-mode, ta radio émet en fait sur 144,2006 puis revient sur ,200 pour l'écouter ; il entend une note de 600 Hz. "
        "Sans cross-mode, ton signal CW est à 0 Hz de sa fréquence et le filtre audio BLU l'empêche de t'entendre. Pendant le cross-mode, l'indicateur de modulation affiche CWx. Par défaut : coupé, et il revient à coupé à chaque allumage.",
    ])

    s += [CondPageBreak(60 * mm), H("RIT / XIT")]
    s += [P("Le RIT décale ta fréquence de réception et le XIT ta fréquence d'émission de la même valeur, jusqu'à ±9,99 kHz par pas de 10 Hz, sans bouger le réglage de fréquence. On peut activer l'un, l'autre ou les deux. "
            "Le décalage et les interrupteurs ne sont gardés qu'en mémoire vive : la radio s'allume toujours avec les deux coupés et un décalage nul.")]
    s += [P("En mode CW, appuie sur * pour ouvrir l'écran de réglage. Si RIT et XIT sont coupés à l'ouverture, le RIT s'active. L'écran montre le signal reçu (en unités S ou S9+dB, et en dBm) pour caler le décalage sur une station, "
            "le décalage en kHz, RIT et XIT (en surbrillance quand ils sont actifs), la fréquence obtenue et une légende des touches.")]
    s += [keys([
        ["1 / 3", "−10 Hz / +10 Hz"],
        ["4 / 6", "−100 Hz / +100 Hz"],
        ["7 / 9", "−1 kHz / +1 kHz"],
        ["Flèches", "±10 Hz ; le choix des flèches suit le réglage SetNav."],
        ["2", "RIT actif / coupé"],
        ["8", "XIT actif / coupé"],
        ["5", "Remet le décalage à zéro."],
        ["0", "Déplace la fréquence du décalage et remet celui-ci à zéro (mode VFO, et seulement si la nouvelle fréquence est dans la bande)."],
        ["* ou EXIT", "Ferme l'écran."],
    ])]
    s += [P("L'écran se ferme aussi quand tu commences à manipuler, ou après 5 secondes sans appui. Pendant un décalage, la ligne d'information du VFO montre une étiquette comme R+0.12 (RIT), X-0.05 (XIT) ou RX+0.12 (les deux), en kHz, à la place de MONI / SQL. "
            "Le bip d'erreur ne peut pas sonner en CW : une touche sans effet joue un court point grave à 500 Hz dans la tonalité locale (pas au-delà de ±9,99 kHz, 0 qui ne peut pas déplacer la fréquence, M ou F).")]

    s += [CondPageBreak(60 * mm), H("Actions CW des touches latérales")]
    s += [P("Ces actions s'affectent aux touches latérales et à l'appui long sur M, dans les menus F1Shrt, F1Long, F2Shrt, F2Long et M Long, ou depuis CHIRP. Les actions de lecture et de répétition des messages CW sont dans la même liste.")]
    s += [Tab([
        ["Action", "Effet"],
        ["PROPER ROGER", "Envoie un « proper roger » : un R avec un trait long (di-daaaah-dit). CWrgr règle la longueur du trait, et sur l'UV-K5 V3 / UV-K1, CWrtyp peut le faire précéder de E E ou de E S. Sur l'UV-K5 V3 / UV-K1, la LED s'allume en orange pendant l'envoi. En mode CW seulement ; ailleurs, bip d'erreur."],
        ["CW SPEED", "Ouvre une fenêtre où les flèches changent tout de suite la vitesse (10 à 45 mots par minute). La vitesse est enregistrée à la fermeture."],
        ["CW KEYER MODE", "Le premier appui montre le mode de manipulateur en cours ; chaque appui suivant (ou les flèches) passe par Iambic A, Iambic B, Ultimatic et Bug. Appuie sur M pour appliquer."],
        ["CW KEY INPUT", "Comme CW KEYER MODE, pour l'entrée du manipulateur. Si la nouvelle entrée semble bloquée, la radio revient à PTT HandKey et affiche KEY STUCK."],
        ["CW BREAK-IN", "Active ou coupe le break-in, comme 7 long. L'icône BKIN montre le résultat."],
        ["CODE PRACTICE", "Ouvre le Code Practice Oscillator."],
    ], [2.2, 5.8])]
    s += Bul([
        "Les fenêtres de mode, de vitesse et d'entrée s'affichent au milieu de l'écran. Leurs flèches suivent SetNav. En CW, un pas au-delà de 10 ou 45 mots par minute joue un court point grave à 500 Hz.",
        "Mode de manipulateur et entrée fonctionnent comme un menu : rien ne change avant l'appui sur <b>M</b> (le titre porte M et une coche à gauche, au-dessus de la touche M). "
        "EXIT, la manipulation, l'émission ou 20 secondes sans appui ferment la fenêtre sans rien changer.",
        "La vitesse change dès l'appui sur une flèche et reste acquise quelle que soit la fermeture, même en commençant à manipuler. La fenêtre se ferme seule après 2 secondes sans appui.",
        "Toute autre touche ferme la fenêtre puis fait son travail normal : on peut taper une fréquence tout de suite. Un mode ou une entrée non appliqués sont abandonnés.",
        "Un nouvel appui sur la même touche latérale fait avancer le mode ou l'entrée, et ferme la fenêtre de vitesse. Une touche latérale avec une autre action ferme la fenêtre et lance cette action.",
        "<b>Lancer une action une fois</b> : F puis appui long sur une touche latérale ouvre la liste de toutes les actions ; les flèches la parcourent, M lance celle affichée, EXIT ou F ferme. "
        "La liste se ferme aussi après 5 secondes sans appui, au PTT ou à l'arrivée d'un signal. Chaque touche latérale garde son dernier choix jusqu'à l'extinction, sans changer son affectation.",
    ])
    s += [H("Affectation par défaut des touches"), Tab([
        ["Touche", "Action par défaut"],
        ["F1Shrt", "PROPER ROGER"], ["F1Long", "PLAY CW MSG 1"], ["F2Shrt", "CW SPEED"], ["F2Long", "CW KEY INPUT"], ["M Long", "MONITOR"],
    ], [2.2, 5.8])]
    s += [P("Ces valeurs s'appliquent sur une radio neuve ou après un Reset ALL, et seulement aux touches jamais réglées : une action affectée depuis le menu ou CHIRP est gardée, et une radio mise à jour depuis un ancien firmware garde ses actions.", st_cap)]
    s += [H("Délai limite d'émission")]
    s += [P("Si la manipulation dure 7 secondes sans un blanc d'au moins deux points, la radio arrête de manipuler et repasse en réception, avec TX TIMEOUT / RELEASE KEY à l'écran. "
            "Un envoi normal fait toujours une pause entre les caractères : cela détecte un manipulateur bloqué ou un paddle en court-circuit, même s'il envoie une suite infinie de points. "
            "Une longue porteuse de réglage déclenche aussi la sécurité. La manipulation reste bloquée jusqu'à ce que le manipulateur soit relâché 1 seconde ; un message en cours de lecture s'arrête aussi.")]

    s += [CondPageBreak(60 * mm), H("Menus et réglages CW")]
    s += [P("Le firmware ajoute au menu un bloc de réglages, tous préfixés CW. Appuie sur <b>M</b> pour ouvrir le menu : il s'ouvre sur une liste de catégories avec CW en tête ; appuie de nouveau sur <b>M</b> pour voir les réglages CW. "
            "<b>EXIT</b> revient à la liste des catégories, et le menu se rouvre sur la dernière catégorie utilisée. La catégorie All, tout en bas, contient tous les réglages dans l'ordre numéroté d'origine ; "
            "taper le numéro d'un réglage sur l'écran des catégories y mène directement.")]
    s += [Tab([
        ["Menu", "Rôle", "Valeurs (défaut)"],
        ["CWfreq", "Fréquence de la tonalité locale et de la tonalité CW émise.", "450 à 800 Hz par pas de 50 Hz (600 Hz) ; notes de la v2.0 : 400 à 900 Hz"],
        ["CWvol", "Volume de la tonalité locale entendue pendant l'envoi. Chaque niveau règle aussi le gain du convertisseur audio : les niveaux bas restent discrets même volume monté pour une station faible. "
                  "Une radio mise à jour depuis un firmware à 6 niveaux garde le même volume sous un autre numéro (anciens 1 à 6 → 6, 11, 12, 13, 14, 15). Sans effet sur le signal émis ; OFF sert surtout avec un manipulateur externe qui a sa propre tonalité.", "OFF puis 1 à 15 (7)"],
        ["CWkmod", "Mode du manipulateur iambique, quand une entrée paddle est choisie dans CWkin (détail ci-dessous).", "Mode A, Mode B, Ultimatic, Bug (Mode B)"],
        ["CWwpm", "Vitesse en mots par minute, pour le manipulateur iambique et la relecture des messages.", "10 à 45 (18) ; notes de la v2.0 : jusqu'à 60"],
        ["CWkin", "Matériel utilisé comme entrée du manipulateur, avec ou sans logique iambique (détail ci-dessous).", "(PTT HandKey)"],
        ["CWmsg1 à CWmsg4", "Quatre mémoires de messages CW courts (indicatif, appel CQ, report…) : jusqu'à 46 caractères chacune, espaces non comptés.", "Record new?, Play, Repeat"],
        ["CWmrpt", "Pause entre deux répétitions d'un message en mode Repeat.", "0 à 127 s (4 s)"],
        ["CWrgr", "Longueur du trait du PROPER ROGER, en points ; la radio l'affiche « Dah » et un nombre. 3 envoie un R simple.", "3 à 20 (9)"],
        ["CWrtyp", "(UV-K5 V3 / UV-K1) Ce que la touche PROPER ROGER envoie avant son R à trait long : Normal = R (di-daaaah-dit) ; Stutter = E E R (dit dit di-daaaah-dit) ; Skipping = E S R (dit dididit di-daaaah-dit). Chaque type laisse 3 points d'espace avant le trait long ; CWrgr règle sa longueur.", "Normal, Stutter, Skipping (Normal)"],
        ["CWdisp", "(UV-K5 V3 / UV-K1) Durée d'affichage du texte décodé de ton envoi après la fin de la manipulation ; la radio l'affiche « CW Decode » et une durée. Vaut pour le paddle ou le manipulateur, avec ou sans break-in, et la relecture des messages ; la nouvelle durée s'applique à la manipulation suivante. Infinite : le texte ne s'efface plus tout seul, mais il s'efface en passant à une entrée handkey, et d'autres écrans peuvent prendre la ligne.", "1000 ms, 5000 ms, 10000 ms, Infinite (1000 ms) ; durées approximatives"],
        ["CWbkin", "Break-in : la manipulation commande l'émetteur pendant l'envoi (comportement full break-in / QSK), sans appuyer sur le PTT.", "OFF / ON (ON)"],
        ["CWhang", "Délai après le dernier élément avant le retour en réception : avec break-in, durée pendant laquelle l'émetteur reste en émission ; sans break-in, durée pendant laquelle la tonalité locale garde l'audio.", "10 à 2000 ms par pas de 10 ms (300 ms)"],
    ], [1.5, 4.4, 2.1])]
    s += [H("Modes du manipulateur (CWkmod)")]
    s += Bul([
        "<b>Mode A</b> : iambique de type Curtis mode A, mémoire point / trait déclenchée sur front.",
        "<b>Mode B</b> : iambique de type Accu-keyer mode B, mémoire point / trait, ajoute l'élément opposé quand les deux palettes sont relâchées pendant un élément, déclenchement partiel sur front à la façon d'Elecraft.",
        "<b>Ultimatic</b> : les deux palettes serrées ensemble envoient celle appuyée en <b>dernier</b>, au lieu d'alterner point et trait. Pas de mémoire point / trait.",
        "<b>Bug</b> : manipulateur semi-automatique. La palette des traits agit comme un manipulateur droit (trait continu de la longueur voulue). La palette des points répète des points à la vitesse CWwpm tant qu'elle est tenue, "
        "sans élément ni blanc ajouté au relâchement. La radio laisse un espace d'élément après un trait ; un point donné pendant cet espace, ou pendant que le trait est encore appuyé, est mémorisé et envoyé dès la fin de l'espace : un point rapide juste après un trait n'est jamais perdu.",
    ])
    s += [H("Entrées du manipulateur (CWkin)")]
    s += [P("Quand une autre entrée que PTT ou Side Btn est choisie, le firmware teste les entrées iambiques. S'il détecte un court-circuit, l'écran affiche key err et refuse le changement. "
            "Le test a aussi lieu au démarrage : si un manipulateur bloqué est détecté, l'écran affiche CW KEY STUCK et revient temporairement à PTT HandKey. Pour corriger : éteins la radio, relâche les touches et rallume-la.")]
    s += [Tab([
        ["Réglage", "Description"],
        ["PTT HandKey", "Le PTT sert de manipulateur droit. Pas de manipulateur iambique."],
        ["Port HandKey *", "Le port externe sert de manipulateur droit. Pas de manipulateur iambique."],
        ["Side Btn Iambic", "PTT = trait, touche latérale 1 = point. Manipulateur iambique actif."],
        ["Side Btn Iambic Reversed", "Comme ci-dessus, point et trait inversés."],
        ["Port Iambic *", "Port externe à 2 contacts câblé en paddle. Manipulateur iambique actif."],
        ["Port Iambic Reversed *", "Comme ci-dessus, point et trait inversés."],
        ["Port+Btn Iambic *", "Paddle sur le port plus la touche latérale 1 : les deux envoient point et trait. Manipulateur iambique actif."],
        ["Port+Btn Iambic Reversed *", "Comme ci-dessus, point et trait inversés."],
        ["USB Port Iambic **", "Paddle câblé par le connecteur USB-C. Manipulateur iambique actif."],
        ["USB Port Iambic Reversed **", "Comme ci-dessus, point et trait inversés."],
        ["USB Port Handkey **", "Entrée USB-C traitée comme un manipulateur droit sur l'un ou l'autre contact du paddle, sans manipulateur iambique."],
    ], [2.6, 5.4])]
    s += [P("* Les entrées « Port » demandent la modification matérielle ; sur l'UV-K5 V3 / UV-K1, le menu les appelle « TRS » (TRS HandKey, TRS Iambic…), pour ne pas les confondre avec les entrées USB Port. "
            "** Les entrées « USB Port » demandent un câble USB-C vers TRS ; dans les trois modes USB Port, le PTT sert aussi de manipulateur droit, pour envoyer un roger à la main (ou autre chose) sans quitter le mode paddle, "
            "et un appui arrête un message en cours de relecture, comme le paddle. Par défaut : PTT HandKey.", st_cap)]
    s += [H("Messages CW (CWmsg1 à CWmsg4)")]
    s += Bul([
        "<b>Record new?</b> : lance l'enregistrement. Manipule le message avec ton entrée configurée, puis appuie sur M pour l'enregistrer ; EXIT quitte sans enregistrer. Il faut une entrée iambique : l'enregistrement au manipulateur droit ne fonctionne pas.",
        "<b>Play</b> : envoie le message une fois. <b>Repeat</b> : l'envoie en boucle, avec la pause CWmrpt entre deux envois.",
        "Un message peut contenir les prosignes SK, BK, KA, SN, UR et SOS : chacun compte pour un caractère et se relit d'un seul tenant. CHIRP les affiche entre chevrons (&lt;SK&gt;, &lt;BK&gt;…), et on peut les taper ainsi.",
        "L'enregistrement et la relecture demandent le mode CW (modulation d'émission CW). Le break-in (CWbkin) doit être actif pour qu'un message soit émis ; sinon, seule la tonalité locale sonne. Les messages se relisent à la vitesse CWwpm.",
        "Lecture et répétition peuvent être affectées à une touche (F1Shrt, F1Long, F2Shrt, F2Long, M Long).",
    ])

    s += [CondPageBreak(60 * mm), H("Code Practice Oscillator (CPO)")]
    s += [P("Le mode CPO transforme la radio en oscillateur d'entraînement : ni réception, ni émission, seulement la tonalité locale et le décodage à l'écran de ce que tu manipules en mode iambique. "
            "Il sert à s'entraîner à la lecture et à l'envoi sans émettre. Comme il n'émet pas, il ne demande pas de licence, sauf dans les pays où posséder un appareil radio en demande une.")]
    s += Bul([
        "<b>Entrer</b> : F puis appui long sur 5, ou l'action CODE PRACTICE d'une touche latérale. Cela marche depuis n'importe quelle modulation : la radio passe en CW pour la séance et remet le mode du VFO en sortant.",
        "Utilise ton entrée de manipulateur habituelle (CWkin). Pour changer de style ou d'entrée, quitte le CPO et passe par le menu depuis l'écran principal.",
        "<b>Sortir</b> : EXIT. Si la vitesse a changé dans le CPO, elle devient le réglage CWwpm ; les réglages d'espacement sont enregistrés de la même façon.",
    ])
    s += [keys([
        ["EXIT", "Quitte le CPO et revient à l'écran principal."],
        ["UP / DOWN", "Règle la vitesse (10 à 45 mots par minute) ; enregistrée comme CWwpm à la sortie si elle a changé."],
        ["*", "Allume ou éteint le rétroéclairage pendant le CPO."],
        ["4", "La lampe LED clignote au rythme de la manipulation, ou non."],
        ["5", "Efface le texte décodé. Dans un exercice, recommence l'indicatif (Send Callsigns) ou le rejoue (Copy Callsigns) sans compter d'erreur."],
        ["F", "Choisit un exercice : Off, Send Callsigns, Copy Callsigns, puis Off."],
        ["2 / 8", "Dans Copy Callsigns, réduit ou élargit l'espacement Farnsworth."],
        ["0", "Dans Copy Callsigns, active ou coupe l'espacement automatique."],
    ])]
    s += [H("Exercices")]
    s += Bul([
        "<b>Send Callsigns</b> : manipule l'indicatif affiché. <b>Copy Callsigns</b> : écoute un indicatif et manipule ce que tu as entendu. Les exercices marchent avec un paddle ou en mode Bug ; les entrées HandKey n'alimentent pas le décodeur.",
        "<b>Écran</b> : nom de l'exercice ; la cible en grand (l'indicatif à envoyer, ou « ? » en copie tant qu'il n'est pas trouvé) ; ce que tu as manipulé en grand, chaque caractère sous celui attendu ; OK après un indicatif juste ou MISS après une erreur "
        "(ou le nouveau réglage d'espacement pendant un instant) ; enfin la vitesse, le score réussites / erreurs (jusqu'à 999/999) et les indicateurs A (espacement auto), * (rétroéclairage) et ^ (lampe).",
        "Chaque caractère est vérifié dès qu'il est décodé ; le score repart à zéro au changement d'exercice. Une manipulation non décodée (code inconnu, plus de neuf éléments) s'affiche * et compte comme une erreur. "
        "Les exercices attendent une pause d'un espace de mot avant de jouer quoi que ce soit ou de réagir à une erreur ; le reste du mot après une erreur ne compte pas en plus.",
        "<b>Send Callsigns</b> : un indicatif au hasard s'affiche. Une erreur compte, affiche MISS et redonne le même indicatif. Un indicatif entièrement juste donne OK, puis un nouveau une seconde plus tard. "
        "Environ deux tiers sont au format américain (1x2, 1x3, 2x1, 2x2, 2x3 avec les préfixes K, N, W et AA à AL), le reste utilise 28 préfixes DX courants, jusqu'à six caractères.",
        "<b>Copy Callsigns</b> : l'indicatif est joué et reste caché. Juste : OK, il s'affiche, la radio envoie « dit dit » et passe au suivant. Faux : MISS et il est rejoué ; après la troisième erreur, il s'affiche 3 secondes et le suivant arrive. "
        "Manipule « ? » ou appuie sur 5 pour le réentendre sans pénalité. Comme sur l'air, tu peux manipuler le début dont tu es sûr suivi de « ? » (par exemple W1A?) : ce début reste noté jusqu'à l'indicatif suivant.",
        "<b>Espacement Farnsworth</b> : on apprend mieux à lire avec des caractères rapides et plus d'espace entre eux. En copie, les caractères sont joués à la vitesse du manipulateur (UP / DOWN) et les blancs s'allongent pour une vitesse effective plus lente : "
        "8 élargit d'un mot par minute effectif à la fois (jusqu'à 5), 2 réduit ; réduire jusqu'à la vitesse du manipulateur supprime l'espacement. La ligne du bas affiche par exemple 25(12) : caractères à 25 mots par minute, vitesse effective 12. "
        "Le firmware utilise la méthode Farnsworth de l'ARRL (KE3Z) : à 25 mots par minute, le blanc entre caractères passe de 144 ms à 238, 396, 554 et 712 ms pour 20, 15, 12 et 10 mots par minute effectifs. Seul l'indicatif de l'exercice est espacé.",
        "<b>Espacement automatique</b> : touche 0 en copie (A sur la ligne du bas). Cinq indicatifs de suite copiés du premier coup réduisent l'espacement d'un cran ; un indicatif manqué trois fois l'élargit d'un cran (et l'active s'il était coupé).",
    ])

    s += [CondPageBreak(60 * mm), H("Brancher un paddle : câble ou modification ?")]
    s += [Tab([
        ["Tu veux…", "Choix", "Contrepartie"],
        ["Ne pas ouvrir la radio", "Un câble spécial USB-C vers TRS", "Le paddle ne marche qu'avec ce câble, à fabriquer ou à se procurer"],
        ["Utiliser n'importe quel câble de paddle TRS du commerce", "La modification matérielle", "Il faut ouvrir le boîtier et souder"],
    ], [2.6, 2.6, 2.8])]
    s += [Note("Important.", "En mode CW avec une entrée par le port, le port série ne fonctionne pas correctement tant que le firmware principal tourne : la programmation CHIRP échoue. Quitte le mode CW ou l'entrée par le port avant d'utiliser un programmateur. "
                            "Le port fonctionne normalement quand la radio démarre en mode de flashage (bootloader).")]
    s += Bul([
        "<b>Micro après la modification</b> : le micro interne marche quand le paddle est débranché, mais le PTT d'un micro externe ne fonctionne plus, et les accessoires branchés sur la prise casque ne reçoivent plus le +5 V. "
        "Les modes vocaux (comme la FM) demandent que le paddle soit <b>débranché</b> de la prise, sinon le micro interne est déconnecté : débranche-le en phonie et rebranche-le pour la CW.",
        "<b>CHIRP après la modification</b> : la programmation série marche comme avant, à condition que la radio soit hors mode CW ou que l'entrée ne soit pas une entrée par le port. Le mode de flashage (allumage avec le PTT maintenu) n'est pas concerné.",
        "<b>CW KEY STUCK</b> : à chaque choix d'une entrée par le port, et à chaque allumage avec une telle entrée réglée, le firmware vérifie que les contacts ne sont pas fermés. S'ils le sont, il affiche CW KEY STUCK et désactive l'entrée jusqu'au prochain allumage. "
        "Éteins, règle le problème, rallume. Le message apparaît aussi si tu choisis une entrée par le port sans avoir fait la modification, ou si les résistances n'ont pas été bien retirées. "
        "Il survient souvent après une programmation en mode bootloader : la radio redémarre seule avec le câble encore branché. Débranche le câble, éteins et rallume : l'entrée reste réglée et le message disparaît.",
    ])

    s += [CondPageBreak(70 * mm), H("Câble USB-C vers TRS (sans modification)")]
    s += [P("L'UV-K5 V3 et l'UV-K1 ont un port USB-C relié au microcontrôleur. Le firmware CW peut lire un paddle directement sur les lignes de données DP / DM de ce port, comme de simples entrées logiques : "
            "il ne parle pas le protocole USB, il lit seulement l'état des lignes. Un câble qui relie une fiche de paddle TRS standard directement aux broches de données du connecteur USB-C permet d'utiliser n'importe quel paddle iambique du commerce sans ouvrir la radio. "
            "Le câblage est direct, sans résistance ni calibration.")]
    s += [Note("Important.", "Ce câble n'est <b>pas</b> un « adaptateur audio USB-C » ni aucun adaptateur USB-C vers jack 3,5 mm du commerce. C'est un câble passif, sans électronique, qui ne correspond à aucun câble standard : il faut le fabriquer.")]
    s += [Tab([
        ["Ligne USB-C", "Fiche TRS du paddle", "Remarque"],
        ["DP (USB D+)", "pointe (point)", "fil généralement vert dans les câbles USB"],
        ["DM (USB D−)", "bague (trait)", "fil généralement blanc"],
        ["masse USB", "corps (commun, masse)", ""],
    ], [2.2, 2.6, 3.2])]
    s += [P("Choisis une entrée USB Port dans CWkin. Si D+ et D− sont inversés à cause de couleurs non standard, choisis simplement le mode Reversed. "
            "Les fonctions USB intégrées (port série…) ne marchent pas tant que la radio est en CW avec une entrée USB Port ; elles reviennent en quittant ce mode. Le port série de la prise casque continue de fonctionner.")]
    s += [Img("man_apex_cable.png", width=FW * 0.55, max_h=56 * mm, caption="Câblage du câble USB-C vers TRS (schéma du manuel d'origine). Voir aussi la fiche DIY18.")]
    s += [H("Perturbations HF (RFI)")]
    s += [P("Les essais montrent que cette entrée fonctionne mais qu'elle est très sensible aux perturbations de la radio elle-même pendant l'émission, à cause de la conception électrique de la masse du port USB : "
            "émission qui ne s'arrête plus après une touche, ou envoi occasionnel de l'autre contact. En cas d'émission bloquée, <b>maintiens EXIT</b> pour arrêter. Pour éviter le problème :")]
    s += Bul([
        "garde le câble du manipulateur court et blindé ;",
        "n'utilise que la puissance nécessaire : Medium pose beaucoup moins de problèmes que High ;",
        "utilise une antenne symétrique, ou éloigne l'antenne de la radio avec un câble coaxial ; un opérateur a réussi en ajoutant un contrepoids (« queue de rat ») à son antenne ;",
        "solution radicale : relie par un fil la masse du paddle (ou la masse / le blindage du port USB) à la vraie masse de la radio, par exemple le blindage de l'antenne ou la borne négative au dos de la batterie. La masse USB n'est pas la masse de la radio, ce qui explique en partie le problème.",
    ])

    s += [CondPageBreak(70 * mm), H("La modification matérielle du paddle")]
    s += [P("Les radios UV-K n'ont pas été conçues pour recevoir directement un paddle dans la prise 3,5 mm, mais avec une petite modification et le firmware, elles peuvent lire directement les contacts du paddle. "
            "Il faut ouvrir la radio (très facile sur ces modèles) et souder un peu. La modification est réversible en théorie, mais elle demande de retirer deux toutes petites résistances CMS, qui disparaîtront dès qu'elles seront dessoudées. "
            "On retire deux résistances et on ajoute deux fils ; leur position diffère un peu selon le modèle.")]
    s += [Note("Attention.", "Ouvrir la radio et y souder annule la garantie. Le PTT d'un micro externe ne fonctionnera plus ; le micro interne marche quand le paddle est débranché, mais il est coupé quand le paddle est branché : débranche le paddle en phonie.")]
    s += Bul([
        "<b>Outils</b> : un fer à souder standard de type crayon suffit pour retirer les résistances sans abîmer les composants voisins ; panne conique, ciseau ou biseau conviennent. Une goutte de soudure au bout de la panne aide si elle est très fine.",
        "<b>Fils</b> : deux fils d'environ 50 mm et 80 mm, de petite section (environ 22 AWG ou moins). Les fils internes du câble USB fourni avec la radio conviennent. Monobrin ou multibrin ; avec du multibrin, attention aux brins qui dépassent et peuvent créer un court-circuit.",
    ])
    s += [Img("man_apex_schema.png", width=FW * 0.6, max_h=58 * mm, caption="Schéma de la modification (d'après MentalDetector, schéma du manuel d'origine). La broche 23 / PB11 est SWDIO ; son numéro diffère sur le microcontrôleur de l'UV-K5 V3 / UV-K1, mais son rôle et la pastille de soudure du fil sont les mêmes.")]
    s += [P("Ce que fait chaque changement :")]
    s += Bul([
        "1. Retirer <b>R72</b> déconnecte le corps (sleeve) de la prise TRS du PTT : il devient la masse du manipulateur, créée en mettant à l'état bas la sortie SERIAL_TX. Conséquence : le PTT d'un micro externe ne marche plus.",
        "2. Retirer <b>R70</b> déconnecte la pointe (tip) de la prise TRS du +3,3 V : sans cela, l'entrée point ne se lirait pas correctement. Conséquence : plus de +3,3 V pour un micro externe.",
        "3. Ajouter le fil entre la bague (ring) de la prise TRS et l'entrée <b>PB11</b> : il crée l'entrée de lecture du trait.",
        "4. Ajouter le fil entre la pointe de la prise TRS et l'entrée du PTT : il crée l'entrée de lecture du point.",
        "<b>« Mais c'est la ligne SWDIO de programmation SWD ? »</b> Oui : cette modification empêche le SWD de fonctionner (même en bootloader), à cause d'un rappel trop fort sur la ligne. Pour déboguer en SWD, retire le fil de la pastille SWDIO. Si tu ne sais pas ce qu'est le SWD, ne t'en préoccupe pas.",
    ])

    s += [CondPageBreak(80 * mm), H("Modification de l'UV-K5 V3")]
    s += [P("La carte est marquée V2.0. Les résistances à retirer et l'emplacement des fils sont pratiquement les mêmes que sur les anciens modèles. "
            "Si la radio a déjà l'ancienne modification « manipulateur droit », retire d'abord son fil : la résistance retirée alors fait partie de celles à retirer ici.")]
    s += [P("<b>Ouvrir la radio</b>")]
    s += Bul([
        "1. Retire la batterie, le bouton de volume et l'antenne. Inutile de dévisser les écrous du connecteur d'antenne et du bouton de volume.",
        "2. Au bord inférieur arrière, glisse un tournevis plat fin ou un outil de levier entre le châssis métallique et le boîtier plastique, et soulève. Fais-le face avant vers le bas, pour que le clavier en caoutchouc reste dans le boîtier sans accrocher l'écran. "
        "Le châssis pivote vers le haut jusqu'à pouvoir le tirer « vers le bas » et sortir entièrement la partie haute (volume et antenne) du boîtier.",
        "3. Ouvre le châssis en le faisant pivoter ; repère les fils du haut-parleur et ne tire pas dessus en posant la moitié haute.",
        "4. Avec les doigts ou un outil non métallique, pousse vers l'intérieur et vers le haut le coin inférieur gauche du cadre plastique de l'écran pour libérer l'ergot qui traverse la carte. Ce coin se soulève ; en remuant légèrement le cadre, l'ergot du coin supérieur droit se libère aussi, et l'écran se rabat doucement par-dessus le haut de la carte.",
    ])
    s += [P("<b>Modifier la radio</b>")]
    s += Bul([
        "1. Retire les deux résistances indiquées sur la photo. Chauffe chaque extrémité à tour de rôle jusqu'à ce qu'elle se décolle, ou utilise une panne large qui chauffe toute la résistance d'un coup. Une petite goutte de soudure sur la panne aide à transmettre la chaleur.",
        "2. Pose les nouveaux fils aux endroits des photos : le fil 1 relie la troisième goutte de soudure du bord gauche à la quatrième goutte du centre-droit, en partant de la prise casque ; "
        "le fil 2 relie la plus haute des quatre gouttes de soudure de la prise casque à la troisième pastille dorée du bord inférieur droit de la carte.",
        "3. Fais passer le fil 2 à droite des pastilles des touches, pour qu'il ne gêne pas l'appui sur les touches.",
    ])
    s += [Img("man_apex_k5v3.png", width=FW * 0.8, max_h=92 * mm, caption="UV-K5 V3 : résistances à retirer (à gauche) et fils à ajouter (à droite). Photos du manuel d'origine.")]

    s += [CondPageBreak(80 * mm), H("Modification de l'UV-K1")]
    s += [P("Même principe que sur l'UV-K5, mais la carte est un peu différente. Vérifie que tu travailles bien sur une UV-K1 et relis les remarques générales ci-dessus.")]
    s += Bul([
        "1. Retire la batterie, le bouton de volume et l'antenne.",
        "2. Retire seulement les deux vis derrière la batterie, au bord inférieur du boîtier. Les vis de la face avant et celles près du bouton de déverrouillage de la batterie ne comptent pas.",
        "3. Soulève au bord inférieur du boîtier, entre le châssis plastique et le dos métallique intérieur.",
        "4. Une fois assez soulevée, la partie métallique se libère du châssis plastique et glisse vers le bas. Fais-la glisser juste assez pour que la tige du bouton de volume dégage le haut du châssis, sans encore trop l'éloigner.",
        "5. Entre la carte (fixée au dos métallique) et l'avant du châssis plastique passe une fine nappe souple : ne la plie pas et ne la tords pas trop, elle peut se déchirer ou abîmer son connecteur sur la carte.",
        "6. Une fois le dos métallique et la carte libérés, pose-les à côté ou retourne-les doucement pour voir le connecteur de la nappe. À l'opposé de l'entrée de la nappe, une « porte » de verrouillage court sur toute la longueur du connecteur : "
        "soulève-la doucement par-dessous pour la faire pivoter. La nappe se libère et glisse hors du connecteur ; les deux moitiés sont alors séparées.",
        "7. Libère l'écran de la carte en poussant le coin inférieur gauche du cadre de l'écran, près de la carte, avec les doigts ou un outil non métallique. Ce coin se soulève ; en remuant légèrement le cadre, le coin supérieur droit se libère aussi, et l'écran se rabat doucement vers le bord supérieur, où une nappe le relie à la carte.",
        "8. L'écran écarté, retire les deux résistances et pose les deux fils comme indiqué.",
        "9. Remets l'écran en commençant par l'ergot du coin supérieur droit, puis le coin inférieur gauche dans son trou. Une légère pression vers l'intérieur aide l'ergot à se mettre en place sans appuyer sur l'écran.",
        "10. Regarde la surface de l'écran et nettoie-la si besoin : elle sera ensuite derrière la vitre et tu ne pourras plus enlever les traces de doigts ou la poussière.",
        "11. Rapproche le châssis plastique et la carte, porte du connecteur levée, glisse les contacts dorés de la nappe dans le connecteur et referme la porte.",
        "12. Remets le dos métallique et la carte dans le châssis plastique, en glissant d'abord la partie haute, puis en appuyant sur le bas.",
        "13. Remets les deux vis.",
    ])
    s += [Img("man_apex_k1.png", width=FW * 0.8, max_h=92 * mm, caption="UV-K1 : résistances à retirer (à gauche) et fils à ajouter (à droite). Photos du manuel d'origine.")]
    s += [P("<b>Après la modification</b> : choisis une entrée Port dans le menu CWkin et branche un paddle. L'entrée Handkey fonctionne aussi avec un manipulateur droit branché sur la prise.")]
    # ---- ajouts de la documentation v2.0 (Brass) : fonctions F4HWN et notes de version
    s += [CondPageBreak(70 * mm), H("Fonctions F4HWN (UV-K5 V3 / UV-K1)"),
          P("Le firmware UV-K5 V3 / UV-K1 est construit sur le code v6.x d'Armel F4HWN, et il en garde plusieurs fonctions en plus des ajouts CW. Cette partie donne un court aperçu "
            "de chacune, dit où elle interagit avec le travail en CW, et renvoie au wiki d'Armel pour le détail (github.com/armel/uv-k1-k5v3-firmware-custom/wiki)."),
          Note("Remarque.", "Ces fonctions sont dans le firmware UV-K5 V3 / UV-K1 depuis la v2.0 (nommé Brass depuis la v2.0). Le firmware de l'UV-K5 (V1) ne les a pas. "
               "Voir les notes de la v2.0 pour le reste des changements et pour reprendre tes réglages de la v1.x."),
          H("Multiboot"),
          P("Le multiboot garde plusieurs images de firmware dans la mémoire flash externe de la radio, et te laisse choisir celle qui tourne à l'allumage. Tu peux garder ce firmware et "
            "Fusion de F4HWN côte à côte, et passer de l'un à l'autre sans ordinateur. Détail : « Multiboot and Multiconfig » sur le wiki d'Armel."),
          P("<b>Emplacements.</b> La radio fait toujours tourner le firmware de sa mémoire flash interne, celle qu'écrivent les outils de flashage habituels. Le multiboot ajoute des "
            "emplacements de stockage sur la puce de flash externe :"),
          Tab([["Emplacement", "Contenu"], ["M (Main)", "Une copie du dernier firmware flashé avec un outil de flashage habituel. La radio la tient à jour elle-même."],
               ["1 à 4", "Les images de firmware que tu y mets avec la vue Firmware Slots d'UV Studio."]], [1.8, 6.2]), Sp(2),
          P("Passer à un emplacement copie son image dans la flash interne, et la radio redémarre dessus. Les emplacements eux-mêmes ne changent pas : tu peux revenir plus tard. "
            "Après un flashage avec un outil habituel, le premier démarrage affiche <b>Init Main</b> et <b>DO NOT POWER OFF</b> avec une barre de progression, pendant que la radio copie "
            "le nouveau firmware dans l'emplacement M. Cela n'arrive qu'une fois, et remplace ce que M contenait. Pour garder ce firmware-là, copie-le dans l'un des emplacements 1 à 4 "
            "avec UV Studio <b>avant</b> de flasher autre chose."),
          P("<b>Changer de firmware.</b>")]
    s += Bul(["1. Éteins la radio.", "2. Tiens <b>M</b> (la touche MENU) et allume la radio.", "3. Quand l'écran dit <b>Release keys</b>, relâche. La radio liste les emplacements.",
              "4. Choisis un emplacement avec <b>Up</b> / <b>Down</b> et appuie sur <b>M</b>. La radio demande <b>Restore slot N?</b> (ou <b>Restore Main?</b>). Appuie encore sur <b>M</b> pour confirmer.",
              "5. La radio affiche <b>DO NOT POWER OFF</b> pendant qu'elle écrit le firmware, puis redémarre dessus."])
    s += [P("<b>Exit</b>, dans la liste, continue le démarrage du firmware actuel. Si un emplacement est inutilisable (vide, incomplet ou abîmé), la radio affiche <b>SLOT NOT VALID</b> "
            "et une raison, et ne touche pas à la flash interne."),
          Note("Attention.", "N'éteins pas la radio pendant qu'elle affiche <b>DO NOT POWER OFF</b> lors d'un changement : elle réécrit la flash interne, et une écriture interrompue ne laisse "
               "aucun firmware qui marche. Si cela arrive, mets la radio en mode flashage (allumage en tenant PTT) et reflashe un firmware avec un outil habituel."),
          Note("Danger : chaque emplacement demande un firmware multiboot.", "Ne mets dans un emplacement qu'un firmware qui contient le multiboot : ce firmware depuis la v2.0, ou Fusion "
               "de F4HWN v6.x et ses éditions. Ni UV Studio ni la radio ne le vérifient. Si tu passes à un firmware sans multiboot, tenir <b>M</b> à l'allumage ne fait plus rien et UV Studio "
               "ne voit plus les emplacements. Ils sont toujours là : pour les retrouver, flashe un firmware multiboot avec un outil habituel. Il se copie dans l'emplacement M au premier "
               "démarrage, et les emplacements 1 à 4 restent comme ils étaient."),
          P("<b>Banques de réglages.</b> Chaque emplacement a sa propre banque de réglages : canaux, réglages du menu et affectations de touches, réglages CW et messages compris. "
            "L'emplacement M utilise la zone de réglages d'origine de la radio, et les emplacements 1 à 4 ont chacun la leur : un firmware ne lit jamais les réglages qu'un autre a écrits "
            "dans son propre format.")]
    s += Bul(["<b>SysInf</b>, dans le menu, montre l'emplacement et la banque en service, par des étiquettes comme <b>SLOT 2</b> et <b>CFG 2</b>.",
              "<b>SetCfg</b>, dans le menu, fait utiliser au firmware en service une autre banque (<b>CFG M</b>, <b>CFG 1</b> à <b>CFG 4</b>). Il demande confirmation, puis redémarre la radio sur la nouvelle banque."])
    s += [Note("Différences avec F4HWN.", "Le firmware d'Armel change de banque avec SetCfg sans redémarrer, et affiche la banque active dans la barre d'état. Ce firmware redémarre à la place, "
               "et n'a pas ce badge, pour garder de la place en flash pour les fonctions CW."),
          P("<b>Conseils.</b> Avant d'essayer un nouveau firmware, copie celui qui te convient dans l'un des emplacements 1 à 4 : tu pourras toujours y revenir. Sauvegarde les données de "
            "calibration de la radio avant de commencer (voir « Télécharger et flasher »)."),
          H("Applications overlay"),
          P("Les applications overlay sont de petits programmes rangés dans la flash externe de la radio et chargés en mémoire vive quand on les lance. Le catalogue d'Armel compte des "
            "décodeurs (APRS, POCSAG, radiosondes et d'autres), des outils, des jeux et des applications CW. Des fonctions autrefois intégrées au firmware, comme la radio FM et l'analyseur "
            "de spectre, sont maintenant des applications, ce qui laisse de la place dans le firmware pour les fonctions CW. Détail : « Overlay apps » et le catalogue « Overlay applications » "
            "sur le wiki d'Armel."),
          P("<b>Installer des applications</b> : depuis un ordinateur, avec la vue <b>Apps</b> d'UV Studio, à partir de son catalogue ou d'un fichier .app local (voir « Apps » sur la page UV Studio du wiki d'Armel)."),
          P("<b>Lancer une application</b> : appuie sur <b>F</b>, puis <b>7</b> ; le lanceur liste les applications installées. Choisis-en une avec <b>Up</b> / <b>Down</b> et appuie sur <b>M</b>. "
            "<b>Exit</b>, dans l'application, la quitte ; la plupart reviennent au lanceur, et un nouvel <b>Exit</b> ramène à l'écran principal. Dans le lanceur, <b>*</b> fait alterner la "
            "colonne de droite entre la taille et la version de chaque application. Certaines s'ouvrent aussi directement par une touche latérale programmable (FM RADIO, FOX HUNT, BEACON, "
            "BEAM, TONE CALL) ; l'action ne marche que si l'application correspondante est installée, sinon la radio fait le bip d'erreur.")]
    s += [Note("Interactions avec la CW.", "En mode CW, <b>F</b> puis <b>7</b> ouvre le lanceur, et un appui long sur <b>7</b> (sans F) active ou coupe le break-in. Ouvrir le lanceur, ou une "
               "application par une touche latérale, arrête tout message en cours de relecture et termine tout de suite une émission CW ; le paddle et les entrées du manipulateur ne font pas "
               "émettre la radio tant que le lanceur ou une application est ouvert. En sortant, le manipulateur est de nouveau prêt, et en CW et en USB la radio revient en écoute (silencieux "
               "ouvert, LED RX verte). Les applications CW du catalogue d'Armel, comme CW Keyer et CW Decode, sont distinctes du manipulateur intégré de ce firmware : elles gardent leurs "
               "propres réglages et n'utilisent pas ceux du menu CW (CW Keyer a par exemple son propre réglage de vitesse)."),
          H("UV Studio Live Viewer"),
          P("Le <b>Live Viewer</b> d'UV Studio (aussi appelé K5Viewer) reproduit l'écran et les LED de la radio dans le navigateur quand la radio est branchée en USB. On peut se servir de la "
            "radio avec le clavier virtuel ou celui de l'ordinateur, et faire des captures d'écran. Le viewer ne peut pas lancer une émission. Détail : « Live Viewer » sur la page UV Studio du wiki d'Armel."),
          Note("Interactions avec la CW : rythme de manipulation pendant la connexion.", "Pendant que le Live Viewer reproduit l'écran, chaque mise à jour de l'écran met en pause la boucle "
               "principale de la radio, en général 10 à 20 ms. Si une pause tombe au milieu d'un élément, ce point ou ce trait dure d'autant plus. Aux essais, 1 à 2 % des éléments étaient "
               "touchés. On le remarque à peine aux vitesses habituelles, mais à grande vitesse, 20 ms font un point entier (à 60 mots par minute). Pour la manipulation la plus propre, "
               "débranche UV Studio pendant le trafic.")]
    s += [CondPageBreak(70 * mm), H("Notes de version (UV-K5 V3 / UV-K1)"),
          P("Ce qui a changé à chaque version du firmware UV-K5 V3 / UV-K1, de la plus récente à la plus ancienne. Les fichiers de chaque version sont sur la page des Releases du dépôt "
            "du firmware. Ces notes ne couvrent que le firmware UV-K5 V3 / UV-K1 ; l'UV-K5 d'origine (V1) a sa propre page de versions."),
          P("<b>v2.0.</b> Le firmware CW mod de NR7Y s'appelle maintenant <b>Brass</b> ! La v2.0 passe le firmware sur le code v6.x d'Armel F4HWN, jusqu'à F4HWN v6.3.0 (la v1.4 était "
            "au niveau de Fusion v5.9.0). Depuis la v2.0, l'édition s'appelle Brass, et les fichiers s'appellent brass.k1-k5v3.v2.0.bin, brass.k1-k5v3.v2.0.uf2 et brass.k1-k5v3.chirp.v2.0.py."),
          P("<b>Avant de mettre à jour.</b> La v2.0 range les réglages autrement : les réglages CW et les messages changent de place, et les affectations de touches sont numérotées "
            "autrement. <b>Le firmware ne convertit pas tes anciens réglages ; le module CHIRP v2.0, si.</b> Sans ces étapes, tes canaux restent, mais les réglages CW, les messages et "
            "les affectations de touches reviennent aux valeurs par défaut.")]
    s += Bul(["1. <b>Avant de flasher la v2.0</b>, pendant que la radio tourne encore en v1.x, utilise CHIRP avec le module de ta version v1.x (par exemple nr7y.k1-k5v3.chirp.v1.4a.py). "
              "Lis la radio et <b>enregistre l'image</b> (.img). Garde ce fichier : c'est ta sauvegarde.",
              "2. Flashe la v2.0 (voir « Télécharger et flasher »).",
              "3. Sur la radio, démarre en « menu caché » en tenant PTT + latérale 1 à l'allumage, puis choisis <b>Reset → ALL</b> dans le menu et laisse-la redémarrer. Cela efface "
              "l'ancienne organisation ; la calibration n'est pas touchée.",
              "4. Dans CHIRP, charge le module v2.0 (brass.k1-k5v3.chirp.v2.0.py), puis <b>ouvre l'image enregistrée à l'étape 1</b>. Le module la convertit au format v2.0 au chargement : "
              "canaux, réglages, réglages CW, messages et affectations de touches. Les canaux CW et USB démarrent avec les filtres par défaut de la v2.0 (CW étroit, USB large).",
              "5. Envoie à la radio."])
    s += [P("Après la mise à jour, n'utilise que le module CHIRP v2.0 : il refuse d'écrire dans un firmware v1.x, et un module v1.x écrirait les réglages CW et les messages là où la v2.0 "
            "ne les lit plus. Si tu sautes l'étape CHIRP sur une radio qui avait des messages enregistrés, CHIRP peut montrer jusqu'à 12 entrées sans queue ni tête aux canaux 449 à 460, "
            "où la v1.x rangeait les messages : efface-les, ou fais les étapes ci-dessus."),
          P("<b>De F4HWN v6.0 à v6.3</b> : multiboot (jusqu'à quatre images de firmware dans la radio, choix à l'allumage en tenant M ; chaque emplacement a sa banque de réglages, que "
            "SetCfg peut changer, la radio redémarrant pour changer de banque) ; applications overlay (F puis 7 ouvre le lanceur ; installation avec UV Studio) ; Live Viewer d'UV Studio, "
            "qui reproduit l'écran de la radio dans le navigateur. Les notes de version d'Armel décrivent le reste des nouveautés des v6.0.0, v6.1.0, v6.2.0 et v6.3.0."),
          P("<b>Passé en application, ou retiré</b>, pour faire de la place aux fonctions CW : la radio FM et l'analyseur de spectre ne sont plus intégrés ; ce sont maintenant des "
            "applications overlay, à installer avec UV Studio si tu t'en sers. L'action de touche latérale FM RADIO et F puis appui long sur 0 FM ouvrent l'application FM, avec le bip "
            "d'erreur si elle n'est pas installée. Les DTMF et les plages de scan sont retirés de ce firmware. L'AM est en réception seulement, comme dans F4HWN : la v1.4 pouvait émettre "
            "en « AM », ce qui n'était pas vraiment de l'AM (et, attention, divulgâchage : la « SSB » n'émet pas de BLU non plus).")]
    s += [P("<b>CW</b> :")] + Bul([
        "CWwpm monte jusqu'à 60 mots par minute (au lieu de 45). C'est la limite de ce que ce firmware et ce processeur font de façon fiable, et le rythme n'est pas toujours parfait.",
        "CWfreq couvre 400 à 900 Hz par pas de 50 Hz (au lieu de 450 à 800 Hz).",
        "Nouveau menu CWdisp : durée d'affichage du texte décodé de ton envoi après la fin de la manipulation : 1000 ms (comme avant), 5000 ms, 10000 ms ou Infinite. Même réglage dans CHIRP (contribution de frye).",
        "Nouveau menu CWrtyp : ce qu'envoie PROPER ROGER : Normal (R), Stutter (E E R) ou Skipping (E S R). Même réglage dans CHIRP (contribution de dechristopher).",
        "Dans les entrées USB Port, le PTT sert aussi de manipulateur droit, pour envoyer un roger à la main à côté du paddle.",
        "La barre d'état affiche l'entrée du manipulateur en CW, par exemple UI pour USB Port Iambic (voir l'indicateur d'entrée).",
        "Les entrées Port s'appellent maintenant TRS (TRS HandKey, TRS Iambic…), pour ne pas les confondre avec les entrées USB Port.",
        "CW et USB ont de nouveau un filtre large et un filtre étroit. F puis appui long sur 4, l'action FILTER WIDTH et le menu Filter passent de l'un à l'autre, et la ligne d'état montre W ou N. "
        "Un canal passé en CW démarre en étroit ; l'USB et les autres modes démarrent en large.",
        "Après avoir quitté une application ou la saisie d'une fréquence VFO, la CW et l'USB reviennent en écoute (silencieux ouvert, LED RX verte).",
        "Ouvrir le lanceur d'applications, ou une application par une touche latérale, arrête un message en cours et termine une émission CW ; le paddle et les entrées du manipulateur "
        "ne font pas émettre tant qu'une application est ouverte.",
        "Dans les exercices d'indicatifs du Code Practice, l'indicatif et ta réponse sont décalés d'un caractère, loin du bord de l'écran."])
    s += [P("<b>Corrections</b> : en CW, un refus d'émission (par exemple sur un canal verrouillé en émission) ne laisse plus l'écran bloqué sur TX DISABLE. La connexion USB-C "
            "apparaît comme <b>Quansheng USB</b> dans le choix d'appareils du navigateur, avec un numéro de série propre à la radio ; le pilote USB rejette aussi les requêtes mal formées "
            "qui pouvaient déborder ses tampons."),
          P("<b>CHIRP</b> : une colonne <b>Filter</b> montre le filtre large ou étroit de chaque canal, dans tous les modes ; en FM et AM, l'étroit s'affiche aussi NFM et NAM. Corrigé : un code "
            "DTMF vide ou trop court dans la radio empêchait CHIRP d'enregistrer ses réglages ; CHIRP lit maintenant un tel code comme sa valeur par défaut, comme le fait le firmware."),
          P("<b>v1.4</b> (15 octobre 2026) : grand ensemble de fonctions de dechristopher (KF1BER), devenu co-mainteneur : actions CW des touches latérales « Proper Roger », RIT / XIT, délai "
            "limite d'émission en cas de manipulateur bloqué, décodage des prosignes, exercices d'indicatifs ; le verrouillage du clavier bloque aussi la manipulation CW quand le PTT est "
            "verrouillé ; F LOCK du menu caché verrouille bien l'émission en VHF ; logo de démarrage ; radio FM (F puis appui long sur 0 FM, ou une mémoire). Le firmware était au niveau "
            "de Fusion v5.9.0. Module CHIRP mis à jour le 15/10 en nr7y.k1-k5v3.chirp.v1.4a.py.", st_cap)]
    return s


def story():
    import lib
    if not lib.MAN:
        return []
    from reportlab.platypus import NextPageTemplate, PageBreak, Spacer
    head = []
    # depuis le 5/11/2026, les manuels forment la partie 3 (page de titre posée par build.py, « @man »)
    import cman_falcon, cman_tarsat, cman_iotcu, cman_karina
    return head + m01() + m02() + m03() + cman_falcon.m04() + cman_tarsat.m05() + cman_iotcu.m06() + cman_karina.m07()
