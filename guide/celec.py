# -*- coding: utf-8 -*-
"""Chapitre 9 « Aller plus loin » : électronique pratique (fiches 52 à 64)."""
from lib import *
from reportlab.platypus import CondPageBreak
import importlib

CH = 11


def f38():
    s = Fiche("52", CH, "52", "Formules de base", "Ohm, puissance, montages série et parallèle, diviseur, réactance, décibels : avec un exemple chiffré pour chaque formule", "formules classiques")
    s += [Note("En bref.", "Quelques formules suffisent pour comprendre et dépanner presque tous les montages du guide. Unités : volt (V), ampère (A), ohm (Ω), watt (W), farad (F), henry (H), hertz (Hz). "
               "Préfixes : m = millième, µ = millionième, n = milliardième, p = millième de milliardième ; k = mille, M = million.")]
    s += [Sp(2), H("Courant, tension, puissance")]
    s += [Tab([
        ["Formule", "Ce qu'elle dit", "Exemple"],
        ["U = R × I (loi d'Ohm)", "La tension aux bornes d'une résistance", "Résistance pour une LED rouge sur 12 V : (12 - 2) / 0,020 = 500 Ω, prends 560 Ω"],
        ["P = U × I = R × I² = U² / R", "La puissance dissipée", "560 Ω parcourus par 18 mA : 0,018² × 560 = 0,18 W ; une résistance de 1/4 W suffit juste, 1/2 W est plus sûre"],
        ["I = P / U", "Le courant tiré par un appareil", "Une radio qui émet 5 W sur une batterie de 7,4 V en tire environ 1,5 A (rendement d'environ 45 %)"],
        ["Énergie (Wh) = U × capacité (Ah)", "Ce que stocke une batterie (fiche DIY16)", "3,7 V × 3 Ah = 11 Wh : environ 11 h à 1 W"],
    ], [2.2, 2.3, 3.5])]
    s += [H("Montages série et parallèle")]
    s += [Tab([
        ["Montage", "Résistances", "Condensateurs", "Exemple"],
        ["Série", "R = R1 + R2 + ...", "1 / C = 1 / C1 + 1 / C2 + ...", "100 Ω + 100 Ω = 200 Ω"],
        ["Parallèle", "1 / R = 1 / R1 + 1 / R2 + ... (deux : R1 × R2 / (R1 + R2))", "C = C1 + C2 + ...", "20 résistances de 1 kΩ en parallèle = 50 Ω : une charge fictive (fiche 61)"],
        ["Diviseur de tension", "Vs = Ve × R2 / (R1 + R2)", "-", "Mesurer 12,6 V avec une entrée de 3,3 V : R1 = 33 kΩ, R2 = 10 kΩ donnent 2,93 V"],
    ], [1.3, 2.6, 2.0, 2.1])]
    s += [H("En alternatif : réactance et constante de temps")]
    s += [Tab([
        ["Formule", "Ce qu'elle dit", "Exemple"],
        ["XL = 2π × f × L", "Une bobine s'oppose d'autant plus que la fréquence monte", "1 µH à 7 MHz : 44 Ω"],
        ["XC = 1 / (2π × f × C)", "Un condensateur laisse d'autant mieux passer que la fréquence monte", "100 nF : 1600 Ω à 1 kHz, mais 0,16 Ω à 10 MHz (découplage)"],
        ["τ = R × C", "Temps de charge : 63 % après τ, presque plein après 5 τ", "10 kΩ et 100 µF : τ = 1 s"],
        ["f = 1 / (2π √(L × C))", "Fréquence de résonance (fiche 53)", "230 µH et 300 pF : 606 kHz"],
        ["λ (m) = 300 / f (MHz)", "Longueur d'onde (fiche 1)", "145 MHz : 2,07 m"],
    ], [2.2, 3.0, 2.8])]
    s += [H("Les décibels")]
    s += [Tab([
        ["Formule", "Repères", "Puissance en dBm (0 dBm = 1 mW)"],
        ["Puissance : dB = 10 log (P2 / P1)", "+3 dB = × 2 ; +10 dB = × 10 ; -3 dB = moitié", "10 dBm = 10 mW ; 27 dBm = 0,5 W ; 30 dBm = 1 W"],
        ["Tension : dB = 20 log (U2 / U1)", "+6 dB = tension × 2 (puissance × 4)", "37 dBm = 5 W ; 40 dBm = 10 W ; -73 dBm = S9 en HF (fiche 2)"],
    ], [2.6, 2.7, 2.7])]
    s += [P("Pour approfondir : résonance (fiche 53), résistances (fiche 56), condensateurs (fiche 57), bobines (fiche 58).", st_cap)]
    return s


def f39():
    s = Fiche("53", CH, "53", "Circuits RLC : la résonance", "Pourquoi une bobine et un condensateur choisissent une station, fabriquent une fréquence ou filtrent", "principe et calculs")
    s += [Note("L'image de la balançoire.", "Pousse une balançoire au hasard : elle bouge à peine. Pousse-la à son rythme naturel : elle monte de plus en plus haut. "
               "Une bobine (L) et un condensateur (C) ensemble ont aussi un rythme naturel, la <b>fréquence de résonance</b> : à cette fréquence le circuit réagit très fort, presque pas aux autres. "
               "La résistance (R) joue le rôle des frottements : plus il y en a, plus la réaction est faible et « molle ».")]
    s += [Sp(2), Img("rlc_courbes.png", width=FW, max_h=64 * mm, caption="À gauche : un circuit pointu (Q élevé) sépare deux stations voisines, un circuit mou les laisse passer toutes les deux. À droite : lire la fréquence pour une bobine et un condensateur donnés.")]
    s += [H("Les trois composants")]
    s += [Tab([
        ["Composant", "Ce qu'il fait", "En radio"],
        ["R, résistance", "Freine le courant de la même façon à toutes les fréquences ; transforme l'énergie en chaleur", "Les pertes : fil, contacts, charge (écouteur, antenne)"],
        ["L, bobine", "Stocke l'énergie dans un champ magnétique ; s'oppose davantage aux fréquences hautes", "Bobines d'accord, VFO, filtres, tores (fiche 58)"],
        ["C, condensateur", "Stocke l'énergie dans un champ électrique ; laisse mieux passer les fréquences hautes", "Condensateur variable d'accord, filtres, découplage (fiche 57)"],
    ], [1.5, 3.4, 3.1])]
    s += [H("Les calculs utiles")]
    s += [Tab([
        ["Calcul", "Formule", "Exemple du guide"],
        ["Fréquence de résonance", "f = 1 / (2π √(L × C))", "Radio AM (fiche DIY11) : 230 µH avec 30 à 395 pF couvre 528 à 1916 kHz"],
        ["Bobine pour une fréquence", "L = 1 / ((2π f)² × C)", "7 MHz avec 60 pF : L = 8,6 µH (proche du VFO de la fiche DIY12)"],
        ["Qualité (circuit série)", "Q = XL / R = (1 / R) × √(L / C)", "Q de 50 à 200 pour une bonne bobine à air ; plus Q est grand, plus le circuit est sélectif"],
        ["Bande passante", "B = f / Q", "Séparer des stations AM à 9 kHz vers 600 kHz : Q d'environ 67"],
    ], [1.9, 2.4, 3.7])]
    s += [H("Série ou parallèle ?")]
    s += Bul([
        "<b>LC en parallèle (« circuit bouchon »)</b> : à la résonance, son impédance devient très grande. Placé entre l'antenne et la masse, il laisse partir toutes les fréquences à la masse sauf la bonne, qui reste disponible : c'est l'accord de la radio AM (fiche DIY11) et de l'oscillateur (fiche DIY12).",
        "<b>LC en série</b> : à la résonance, son impédance devient très petite. Il laisse passer une seule fréquence, ou, placé vers la masse, la supprime : c'est un « piège » contre une station gênante.",
        "<b>Filtres</b> : plusieurs L et C enchaînés laissent passer le bas (passe-bas), le haut (passe-haut) ou une bande (passe-bande) : valeurs des passe-bas HF dans la fiche 58.",
        "<b>Antennes</b> : un dipôle accordé se comporte comme un circuit résonant ; on le raccourcit pour monter en fréquence, comme on diminue C (fiche 1).",
    ])
    s += [H("Petite expérience")]
    s += [P("Monte la partie « à cristal » de la radio AM de la fiche DIY11 : antenne, bobine, condensateur variable, diode et écouteur. Tourne lentement le condensateur : chaque station n'apparaît que sur une petite plage, "
            "c'est la courbe de résonance. Avec un NanoVNA (fiche 64), on voit aussi le creux ou le pic de résonance d'un circuit LC et sa largeur.")]
    return s


def f40():
    s = Fiche("56", CH, "56", "Résistances", "Lire une valeur, choisir la puissance, séries normalisées et composants montés en surface", "valeurs normalisées")
    s += [H("Le code des couleurs")]
    s += [Tab([
        ["Couleur", "Chiffre", "Multiplicateur", "Tolérance"],
        ["Noir", "0", "× 1", "-"], ["Marron", "1", "× 10", "1 %"], ["Rouge", "2", "× 100", "2 %"], ["Orange", "3", "× 1 k", "-"],
        ["Jaune", "4", "× 10 k", "-"], ["Vert", "5", "× 100 k", "0,5 %"], ["Bleu", "6", "× 1 M", "0,25 %"], ["Violet", "7", "× 10 M", "0,1 %"],
        ["Gris", "8", "-", "-"], ["Blanc", "9", "-", "-"], ["Or", "-", "× 0,1", "5 %"], ["Argent", "-", "× 0,01", "10 %"],
    ], [1.6, 1.0, 1.6, 1.2])]
    s += Bul([
        "<b>4 anneaux</b> : deux chiffres, le multiplicateur, la tolérance. Jaune, violet, rouge, or = 47 × 100 = <b>4,7 kΩ</b> à 5 %. Marron, noir, orange, or = <b>10 kΩ</b>.",
        "<b>5 anneaux</b> (résistances à 1 %) : trois chiffres puis le multiplicateur. Marron, noir, noir, rouge, marron = 100 × 100 = <b>10 kΩ</b> à 1 %.",
        "<b>Dans quel sens lire ?</b> L'anneau de tolérance (or, argent ou marron) est un peu à l'écart des autres. En cas de doute, mesure au multimètre (fiche 61).",
        "L'application <b>Resistor</b> de l'édition Labs fait la conversion sur la radio (fiche K17).",
    ])
    s += [H("Séries normalisées, puissance et marquage")]
    s += [Tab([
        ["Sujet", "À retenir"],
        ["Série E12 (5 à 10 %)", "10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82, puis × 10, × 100... Une valeur calculée se remplace par la plus proche, ou par deux résistances en série ou en parallèle"],
        ["Puissance", "Calcule P = R × I² (fiche 52) et prends au moins le double : 1/4 W pour les petits signaux, 1 à 5 W pour une charge fictive ou une alimentation"],
        ["Composants montés en surface", "3 chiffres : 103 = 10 × 10³ = 10 kΩ ; 472 = 4,7 kΩ. 4 chiffres : 1002 = 10 kΩ. « R » marque la virgule : 4R7 = 4,7 Ω"],
        ["Potentiomètres", "Linéaires (réglages) ou logarithmiques (volume audio) : le marquage A / B varie selon les fabricants, vérifie à la mesure"],
        ["Spéciales", "Thermistance NTC 10 kΩ (température, fiche DIY17), photorésistance (lumière), résistances non inductives à couche métallique pour la HF"],
    ], [2.0, 6.0])]
    return s


def f41():
    s = Fiche("57", CH, "57", "Condensateurs", "Lire un marquage, choisir le bon type, polarité et sécurité", "valeurs normalisées")
    s += [H("Lire un marquage")]
    s += [Tab([
        ["Marquage", "Valeur", "Remarque"],
        ["104", "10 × 10⁴ pF = 100 nF", "Le troisième chiffre est le nombre de zéros, en picofarads"],
        ["103 · 102 · 471", "10 nF · 1 nF · 470 pF", "Le plus courant sur les céramiques"],
        ["22 ou 22p", "22 pF", "Deux chiffres seuls : la valeur en pF"],
        ["4n7 · n47 · 1µ0", "4,7 nF · 470 pF · 1 µF", "La lettre marque la virgule"],
        ["Lettre après la valeur", "J = 5 % · K = 10 % · M = 20 %", "Exemple : 104K = 100 nF à 10 %"],
        ["Électrolytique", "Valeur et tension écrites en clair : 1000 µF 25 V", "Bande « - » du côté négatif ; la patte la plus longue est le +"],
    ], [1.8, 2.6, 3.6])]
    s += [H("Quel type pour quel usage")]
    s += [Tab([
        ["Type", "Valeurs", "Usage", "Attention"],
        ["Céramique C0G / NP0", "1 pF à 10 nF", "Accord, oscillateurs, filtres HF : très stable", "Le meilleur choix pour la HF"],
        ["Céramique X7R", "1 nF à 10 µF", "Découplage, liaison", "La valeur varie avec la température et la tension"],
        ["Film (polyester, polypropylène)", "1 nF à quelques µF", "Audio, filtres basse fréquence", "Encombrant"],
        ["Électrolytique aluminium", "1 µF à plusieurs dizaines de mF", "Lissage d'alimentation (fiche 60), réservoir", "Polarisé : inversé ou en surtension, il peut gonfler ou éclater"],
        ["Tantale", "0,1 à 100 µF", "Découplage compact", "Polarisé ; brûle en court-circuit s'il est inversé"],
        ["Variable (CV) et ajustable", "5 à 500 pF", "Accord des radios (fiches DIY11, DIY12)", "Récupérable dans les vieux postes"],
    ], [1.9, 1.5, 2.4, 2.2])]
    s += Bul([
        "<b>Tension</b> : choisis une tension au moins 1,5 fois plus grande que celle du circuit (25 V pour un montage 12 V).",
        "<b>Découplage</b> : un 100 nF au plus près de chaque circuit intégré, plus 10 à 100 µF sur l'alimentation, évite les ronflements et les oscillations.",
        "<b>Réactance</b> : XC = 1 / (2π f C) (fiche 52) : un condensateur laisse passer l'alternatif et bloque le continu.",
    ])
    s += [Note("Sécurité.", "Un gros condensateur reste chargé après l'arrêt : jusqu'à 400 V dans une alimentation à découpage, 300 V dans un flash photo. Décharge-le avec une résistance de 1 à 10 kΩ de quelques watts tenue par une pince isolée, jamais avec un tournevis. Ne touche jamais un condensateur de micro-ondes ou de télévision à tube.")]
    return s


def f43():
    s = Fiche("59", CH, "59", "Diodes et transistors", "Les semi-conducteurs du guide : choisir, calculer, brancher dans le bon sens", "valeurs usuelles, brochages à vérifier")
    s += [H("Les diodes")]
    s += [Tab([
        ["Type", "Exemples", "Chute de tension", "Usage"],
        ["Redressement", "1N4007 (1 A, 1000 V), 1N5408 (3 A)", "≈ 0,7 à 1 V", "Alimentations, ponts (fiche 60), protection"],
        ["Signal", "1N4148", "≈ 0,7 V", "Commutation, détection, petits signaux"],
        ["Schottky", "1N5819, BAT43, 1N5711", "≈ 0,2 à 0,45 V", "Faibles pertes ; mélangeurs (fiche DIY12), détection"],
        ["Germanium", "1N34A, OA91", "≈ 0,2 à 0,3 V", "Radio à cristal (fiche DIY11)"],
        ["Zener", "BZX55 5V1, 12 V...", "Tension fixe en inverse", "Référence de tension, petite régulation"],
        ["LED", "rouge ≈ 2 V, bleue / blanche ≈ 3 V", "selon la couleur", "Voyants ; toujours avec une résistance"],
    ], [1.4, 2.4, 1.6, 2.6])]
    s += Bul([
        "<b>Sens</b> : la bague marque la cathode. Au multimètre en mode diode : 0,2 à 0,7 V dans un sens, rien dans l'autre (fiche 61).",
        "<b>Résistance d'une LED</b> : R = (Ualim - ULED) / I. Sur 5 V, LED rouge à 10 mA : (5 - 2) / 0,010 = 300 Ω, prends 330 Ω.",
        "<b>Zener</b> : R = (Ue - UZ) / I. Une Zener 5V1 alimentée en 12 V avec 10 mA : R = 690 Ω, prends 680 Ω (P = 0,07 W).",
    ])
    s += [H("Le transistor en interrupteur")]
    s += [Tab([
        ["Étape", "Calcul", "Exemple : un relais de 50 mA commandé par une sortie de 3,3 V"],
        ["1. Courant de base", "IB = IC / β × 3 (marge)", "β ≈ 100 : IB = 50 / 100 × 3 = 1,5 mA"],
        ["2. Résistance de base", "RB = (Ucommande - 0,7) / IB", "(3,3 - 0,7) / 0,0015 = 1,7 kΩ : prends 1,5 kΩ"],
        ["3. Diode de roue libre", "Une 1N4148 aux bornes du relais, cathode côté +", "Protège le transistor de la surtension à la coupure"],
    ], [1.7, 2.6, 3.7])]
    s += [H("Composants courants")]
    s += [Tab([
        ["Composant", "Rôle", "Remarque"],
        ["2N3904, BC547, 2N2222 (NPN) ; 2N3906, BC557 (PNP)", "Petits signaux, interrupteurs, amplis audio", "Brochage différent selon le modèle (EBC ou CBE) : vérifie la fiche technique"],
        ["MPF102, J310, BF245 (JFET)", "Oscillateurs, préamplis HF (fiche DIY12)", "MPF102 n'est plus fabriqué"],
        ["BS170, IRLZ44N (MOSFET)", "Commuter du courant avec une sortie logique", "Sensibles à l'électricité statique"],
        ["7805, 7812", "Régulateur fixe 5 V, 12 V", "Entrée au moins 2 à 3 V au-dessus de la sortie ; chauffe : radiateur"],
        ["LM317", "Régulateur réglable : Us = 1,25 × (1 + R2 / R1)", "R1 = 240 Ω, R2 = 2 kΩ : 11,7 V (fiche 60)"],
        ["NE555 / TLC555", "Oscillateur, temporisation", "Tonalité du modèle E de la fiche DIY18"],
    ], [2.6, 2.6, 2.8])]
    return s


def f44():
    s = Fiche("60", CH, "60", "Ponts de diodes : du courant alternatif au continu", "Redresser, lisser, régler : quatre petits montages pour alimenter et protéger", "calculs, montages à valider")
    s += [Note("L'aiguillage.", "Le courant alternatif (secteur après transformateur, dynamo, éolienne) change de sens 50 fois par seconde ou plus. Les appareils radio veulent du continu. "
               "Le pont, ce sont 4 diodes en carré : quel que soit le sens d'arrivée, elles envoient toujours le courant vers la même sortie, + d'un côté, - de l'autre. "
               "Un condensateur lisse ensuite les bosses, un régulateur stabilise la tension.")]
    s += [Sp(2), Img("pont_diodes.png", width=FW, max_h=62 * mm, caption="Le pont (à gauche) et les tensions (à droite) : 12 V alternatifs, puis le pont (crête moins 1,4 V), puis le lissage par 4700 µF avec 1 A tiré : il reste environ 2 V d'ondulation.")]
    s += [H("Les calculs")]
    s += [Tab([
        ["Calcul", "Formule", "Exemple"],
        ["Tension lissée à vide", "U ≈ Ualternatif × 1,41 - 1,4 V (deux diodes)", "Transformateur 12 V : 12 × 1,41 - 1,4 = 15,6 V ; 15 V : 19,8 V"],
        ["Ondulation", "ΔU ≈ I / (100 × C) (secteur 50 Hz)", "1 A et 4700 µF : 1 / (100 × 0,0047) = 2,1 V"],
        ["Condensateur", "C ≈ I / (100 × ΔU)", "1 A et 1 V d'ondulation : 10 000 µF"],
        ["Pertes du pont", "2 diodes en série : 1,4 V (Schottky : environ 0,8 V)", "À 1 A, le pont dissipe 1,4 W"],
        ["Chaleur du régulateur", "P = (Uentrée - Usortie) × I", "19,8 V vers 12 V à 1 A : 8 W, il faut un gros radiateur"],
    ], [1.8, 3.0, 3.2])]
    s += [CondPageBreak(60 * mm), H("Montage 1 : alimentation 12 V réglable pour la station")]
    s += [Tab([
        ["Élément", "Choix", "Remarque"],
        ["Transformateur", "230 V vers 15 V alternatif, 30 VA", "Fusible temporisé de 250 mA côté 230 V"],
        ["Pont", "Pont tout fait 4 A, ou 4 × 1N5408", "Fusible de 2 A côté continu"],
        ["Lissage", "4700 µF 35 V + 100 nF", "Au plus près du régulateur"],
        ["Régulateur", "LM317 sur radiateur ; R1 = 240 Ω ; R2 = 2 kΩ + ajustable 500 Ω", "Réglage de 11,7 à 14,3 V ; 1,5 A au maximum"],
        ["Sortie", "10 µF + 100 nF, bornes rouge et noire", "Règle 12 V à vide au multimètre avant de brancher la radio"],
    ], [1.6, 3.4, 3.0])]
    s += [H("Le LM317 : choisir R2 et le câbler")]
    s += [Tab([
        ["Tension voulue", "3,3 V", "5 V", "9 V", "12 V", "13,8 V"],
        ["R2 calculée (R1 = 240 Ω)", "394 Ω", "720 Ω", "1488 Ω", "2064 Ω", "2410 Ω"],
        ["R2 normalisée", "390 Ω", "680 + 39 Ω", "1,5 kΩ", "2 kΩ + ajustable", "2,4 kΩ"],
        ["Entrée minimale", "6,5 V", "8 V", "12 V", "15 V", "17 V"],
    ], [2.2, 1.1, 1.2, 1.1, 1.3, 1.1])]
    s += Bul([
        "R2 = R1 × (Us / 1,25 - 1). Le LM317 a besoin d'environ 3 V de plus à l'entrée qu'à la sortie, et chauffe de P = (Ue - Us) × I (fiche 52).",
        "Câblage sûr : 100 nF sur l'entrée, 10 µF sur la sortie, 10 µF entre la broche ADJ et la masse (moins d'ondulation) ; une diode 1N4002 de la sortie vers l'entrée protège le régulateur quand on coupe l'alimentation.",
        "<b>Deux sorties</b> : deux LM317 sur le même pont et le même condensateur de lissage, chacun avec ses résistances (par exemple 13,8 V pour la radio et 5 V pour un module). Chacun a son propre radiateur.",
    ])
    s += [H("Montage 2 : chargeur USB à dynamo de vélo")]
    s += Bul([
        "Dynamo de moyeu (6 V, 3 W environ) → pont de 4 diodes Schottky 1N5819 → 1000 µF 50 V → module abaisseur (convertisseur « buck ») qui accepte de 6 à 30 V et donne 5 V en USB.",
        "À grande vitesse et à vide, la dynamo peut dépasser 20 V : ajoute une diode de protection TVS de 24 V en parallèle sur le condensateur.",
        "Le courant ne vient qu'en roulant : charge une batterie externe (qui accepte de charger et de fournir en même temps), puis la radio sur la batterie.",
    ])
    s += [H("Montage 3 : protection contre l'inversion de polarité")]
    s += Bul([
        "<b>Pont à l'entrée</b> : le montage marche dans les deux sens de branchement ; il perd 1,4 V. Pratique avec des fils de récupération sans couleur.",
        "<b>Une diode Schottky en série</b> : perd seulement 0,3 à 0,4 V ; si les fils sont inversés, rien ne passe et rien ne casse.",
        "<b>Un MOSFET canal P</b> : presque aucune perte, mais demande quelques composants de plus.",
    ])
    s += [H("Montage 4 : tester un pont de récupération")]
    s += [P("Multimètre en mode diode (fiche 61) : pointe noire sur le -, pointe rouge sur chaque borne ~ : environ 0,5 V. Pointe rouge sur chaque ~, noire sur le + : environ 0,5 V. "
            "Dans l'autre sens : rien (OL). Une valeur proche de 0 indique une diode en court-circuit : le pont est à jeter.")]
    s += [Note("Pont ou anneau ?", "Le mélangeur de la radio multibande (fiche DIY12) utilise aussi 4 diodes, mais montées en anneau, avec des transformateurs : il mélange deux signaux au lieu de redresser. Ce n'est pas un pont, même si le dessin y ressemble.")]
    s += [Note("Sécurité.", "Ne travaille que du côté basse tension du transformateur ; le 230 V reste dans un boîtier fermé, avec fusible et prise de terre. Décharge les gros condensateurs avant d'y toucher (fiche 57).")]
    return s


def f45():
    s = Fiche("61", CH, "61", "Mesurer", "Multimètre, charge fictive, puissance HF et autres mesures simples", "méthodes usuelles")
    s += [H("Le multimètre")]
    s += [Tab([
        ["Mesure", "Comment", "Attention"],
        ["Tension continue (V=)", "En parallèle sur le composant ou l'alimentation", "Commence par le calibre le plus haut si le multimètre n'est pas automatique"],
        ["Tension alternative (V~)", "En parallèle", "Le secteur est dangereux : multimètre de catégorie CAT II ou III, pointes en bon état"],
        ["Courant (A)", "En série : on coupe le circuit et le multimètre le referme", "Fiche rouge dans la borne « A » ; jamais en parallèle sur une batterie, c'est un court-circuit"],
        ["Résistance (Ω)", "Circuit hors tension, composant si possible dessoudé d'un côté", "Les autres composants faussent la mesure en place"],
        ["Continuité (bip)", "Fils, soudures, contacts du paddle (fiche DIY18)", "Hors tension"],
        ["Diode", "Affiche la chute de tension : 0,2 à 0,7 V dans le bon sens", "Teste les diodes, les ponts (fiche 60) et les jonctions des transistors"],
        ["Capacité (F)", "Sur les multimètres qui l'ont", "Décharge le condensateur avant"],
    ], [1.7, 3.2, 3.1])]
    s += [H("La charge fictive : émettre sans rayonner")]
    s += Bul([
        "Une charge fictive est une résistance de 50 Ω qui remplace l'antenne pendant les essais d'un émetteur (modèle E de la fiche DIY18, réglages d'APRS ou de CW).",
        "<b>À fabriquer</b> : 20 résistances de 1 kΩ à couche métallique (non bobinées) de 2 W en parallèle = 50 Ω, environ 40 W pendant quelques secondes. Pour une radio portative, 2 résistances de 100 Ω 3 W en parallèle (50 Ω, 6 W) suffisent.",
        "<b>Mesurer la puissance</b> : une diode Schottky et un condensateur de 10 nF sur la charge donnent la tension crête Uc ; P ≈ (Uc + 0,3)² / 100. Exemple : 22,1 V mesurés donnent environ 5 W.",
        "Contrôle à l'analyseur (fiche 1) : une bonne charge donne un ROS proche de 1 sur toute la bande utilisée.",
    ])
    s += [H("Autres mesures utiles")]
    s += [Tab([
        ["Mesure", "Outil", "Fiche"],
        ["Adaptation d'une antenne (ROS, impédance)", "NanoVNA", "64"],
        ["Fréquence d'un oscillateur", "Récepteur de contrôle, clé SDR, fréquencemètre", "3, DIY12"],
        ["Propreté d'une émission", "Clé SDR à distance ou derrière un fort atténuateur, jamais branchée directement", "3"],
        ["Forme d'un signal audio", "Oscilloscope, ou application AF Scope / AF Spectro de la radio", "K17"],
        ["Capacité d'une batterie", "Chargeur-testeur, wattmètre USB", "DIY16, DIY17"],
        ["Valeur AL d'un tore inconnu", "10 spires, mesure de L au NanoVNA : AL = L (nH) / 100", "58, 64"],
    ], [2.6, 4.4, 1.0])]
    return s


def f46():
    s = Fiche("62", CH, "62", "Souder et outils", "Réussir une soudure, dessouder, construire proprement en radio, et l'outillage minimal", "pratique")
    s += [H("Une bonne soudure en quatre gestes")]
    s += Bul([
        "<b>1. Préparer</b> : panne propre et étamée, pièces propres, composant tenu (troisième main, ruban).",
        "<b>2. Chauffer</b> la pastille et la patte ensemble, 1 à 2 secondes.",
        "<b>3. Apporter l'étain</b> sur la pièce chaude, pas sur la panne ; il doit couler tout seul autour de la patte.",
        "<b>4. Retirer</b> l'étain puis le fer, sans bouger pendant que ça refroidit. La soudure est lisse, en petit cône ; une boule grise et terne est une soudure « sèche » à refaire.",
    ])
    s += [Tab([
        ["Réglage", "Étain au plomb (60/40)", "Étain sans plomb (SAC, SnCu)"],
        ["Fusion", "≈ 183 à 190 °C", "≈ 217 à 227 °C"],
        ["Température de la panne", "320 à 350 °C", "350 à 380 °C"],
        ["Aspect", "Brillant", "Plus mat, c'est normal"],
    ], [2.4, 2.8, 2.8])]
    s += [H("Dessouder et réparer")]
    s += Bul([
        "<b>Tresse à dessouder</b> posée sur la soudure, fer par-dessus : l'étain monte dans la tresse. <b>Pompe à dessouder</b> pour les trous traversants.",
        "Ajouter un peu d'étain frais (ou de flux) aide à faire fondre une vieille soudure.",
        "Les cellules lithium ne se soudent pas au fer (fiche DIY17) ; les composants sensibles (MOSFET, circuits intégrés) se manipulent en touchant d'abord une masse.",
    ])
    s += [H("Construire en radio")]
    s += Bul([
        "<b>Fils courts</b> en HF : chaque centimètre ajoute une bobine et un condensateur parasites.",
        "<b>Plan de masse</b> : un morceau de circuit imprimé cuivré sert de masse partout. Les composants s'y soudent directement (« montage en l'air ») ou sur de petites pastilles collées (« montage Manhattan ») : idéal pour les radios des fiches DIY11 et DIY12.",
        "<b>Boîtier métallique</b> relié à la masse pour un oscillateur ou un récepteur : moins de dérive et de bruit.",
    ])
    s += [H("L'outillage minimal")]
    s += [Tab([
        ["Outil", "Choix"],
        ["Fer à souder", "Station régulée de 40 à 60 W, panne biseautée de 2 mm, support et éponge en laiton"],
        ["Fournitures", "Étain de 0,8 mm avec flux, flux en stylo, tresse et pompe à dessouder, gaine thermorétractable"],
        ["Outils à main", "Pince coupante, pince à dénuder, pince plate, tournevis de précision, cutter"],
        ["Contrôle", "Multimètre (fiche 61), loupe ou lampe-loupe, troisième main"],
        ["Pour aller plus loin", "Décapeur thermique, perceuse et forets de 1 mm, NanoVNA (fiche 64)"],
    ], [2.0, 6.0])]
    s += [Note("Sécurité.", "Lunettes de protection, fumées aspirées ou pièce aérée, fer toujours reposé sur son support. Avec l'étain au plomb, lave-toi les mains après et ne mange pas à l'établi.")]
    return s


def f47():
    s = Fiche("63", CH, "63", "Récupérer des composants", "Ce qu'on trouve dans les appareils jetés, comment le tester, et ce qu'il ne faut jamais ouvrir", "pratique")
    s += [Note("En bref.", "Quand on ne peut plus rien acheter, les appareils hors service deviennent un magasin. Débranche toujours l'appareil depuis longtemps, décharge les condensateurs (fiche 57), "
               "dessoude proprement (fiche 62) et teste chaque pièce avant de la réutiliser (fiche 61).")]
    s += [Sp(2), H("Où trouver quoi")]
    s += [Tab([
        ["Appareil", "Ce qu'on récupère", "Pour quelle fiche"],
        ["Vieux poste radio, autoradio", "Condensateur variable, bobines, barre de ferrite, haut-parleur, potentiomètres", "DIY11, DIY12, DIY13"],
        ["Alimentation de PC, chargeurs", "Diodes Schottky, MOSFET, gros condensateurs, tores, ventilateur, fils de couleur", "44, 42"],
        ["Ampoules basse consommation, ballasts", "Petits tores de ferrite, condensateurs film, diodes", "42, 41"],
        ["Box, routeur, télécommandes", "Câbles, connecteurs, LED, petits régulateurs, quartz", "43"],
        ["Batteries d'ordinateur et de vapoteuse", "Cellules 18650 (à tester une par une)", "DIY17"],
        ["Câble d'antenne TV", "Coaxial 75 Ω, connecteurs", "DIY02, DIY10"],
        ["Imprimante, scanner", "Moteurs, ressorts, tiges et vis, petites alimentations", "DIY18 (paddle)"],
        ["Vélo", "Dynamo, câbles, gaines", "44"],
    ], [2.4, 4.0, 1.6])]
    s += [H("Reconnaître et tester")]
    s += Bul([
        "<b>Tores</b> : ceux des alimentations de PC sont souvent jaunes et blancs (poudre de fer de mélange 26) : bons pour filtrer le continu et le secteur, médiocres en HF. Les tores gris ou noirs sans couleur sont en ferrite. Mesure l'AL avec 10 spires (fiches 58 et 61).",
        "<b>Condensateurs</b> : un électrolytique gonflé ou qui a fui est à jeter ; mesure la capacité si possible.",
        "<b>Diodes, ponts, transistors</b> : multimètre en mode diode (fiche 61) ; note la référence et cherche la fiche technique.",
        "<b>Cellules lithium</b> : tension au repos d'au moins 2,5 V, capacité mesurée au chargeur-testeur, aucune déformation (fiche DIY17).",
    ])
    s += [Note("Ne jamais ouvrir.", "<b>Four à micro-ondes</b> (condensateur haute tension mortel, même débranché), <b>télévision ou écran à tube</b> (très haute tension), <b>flash d'appareil photo</b> (300 V), "
               "<b>appareils avec de l'amiante</b> ou des liquides inconnus. Les produits électroniques jetés se déposent ensuite en déchetterie.")]
    s += [Sp(2)] + NotesBox(3, "Notes personnelles (stock de pièces récupérées, provenance, tests)")
    return s


def f48():
    s = Fiche("64", CH, "64", "Utiliser le NanoVNA", "Calibrer, régler une antenne, mesurer un câble, un filtre, un choke ou une bobine, et lire l'abaque de Smith", "pratique")
    s += [Note("En bref.", "Le <b>NanoVNA</b> est un petit analyseur de réseau vectoriel (VNA) portable, peu cher, avec écran tactile et batterie. Il envoie un signal très faible, "
               "balaie une plage de fréquences et mesure ce qui revient (<b>S11</b>, réflexion) et ce qui passe (<b>S21</b>, transmission). C'est l'outil des fiches d'antennes "
               "(DIY01 à DIY10), des baluns et chokes (DIY02), des tores (fiche 58) et des circuits accordés (fiche 53) : on coupe, on mesure, on corrige."),
          Sp(2),
          Img("nanovna_setup.png", width=FW, max_h=70 * mm, caption="Montage de mesure (à gauche) et abaque de Smith (à droite) : plus la courbe passe près du centre (50 Ω), mieux l'antenne est adaptée.")]
    s += [H("L'appareil")]
    s += [Tab([
        ["Élément", "Rôle"],
        ["Voie CH0 (PORT 1)", "Émet le signal de mesure et mesure la réflexion S11 : antenne, charge, bobine, câble ouvert ou en court-circuit"],
        ["Voie CH1 (PORT 2)", "Reçoit seulement : mesure la transmission S21 de CH0 vers CH1 (filtre, atténuateur, câble, choke)"],
        ["Plage", "Selon le modèle, de quelques dizaines de kHz à 0,9, 1,5, 3 GHz ou plus ; au-dessus de 300 MHz, les modèles d'origine mesurent sur des harmoniques et la précision baisse"],
        ["Accessoires livrés", "Étalons OPEN, SHORT et LOAD (50 Ω) en SMA, deux câbles courts, un raccord SMA femelle-femelle (THRU)"],
        ["Firmware", "Libres : celui d'origine et des variantes plus complètes (par exemple celui de DiSlord pour les modèles H et H4), mises à jour par USB"],
    ], [2.2, 5.8])]
    s += [H("1. Régler la plage, puis calibrer")]
    s += Bul([
        "<b>Plage d'abord</b> : STIMULUS, START et STOP (ou CENTER et SPAN). Le calibrage ne vaut que pour cette plage : change-la, recalibre (ou rappelle un calibrage enregistré).",
        "<b>Au bout du câble</b> : visse les étalons à l'endroit où se branchera l'antenne, pas sur l'appareil. Le câble fait alors partie du calibrage et disparaît de la mesure.",
        "<b>Pour S11</b> : CAL, RESET, CALIBRATE, puis OPEN (rien ou l'étalon ouvert), SHORT (court-circuit), LOAD (50 Ω), chacun suivi de son bouton.",
        "<b>Pour S21 en plus</b> : ISOLN (une charge 50 Ω sur chaque voie, ou CH1 seul en charge), puis THRU (les deux câbles reliés par le raccord), puis DONE.",
        "<b>Enregistre</b> : SAVE 0 à 4 (selon le firmware) ; note dans les notes personnelles quelle mémoire correspond à quelle bande.",
        "<b>Vérifie</b> : rebranche LOAD, l'abaque doit montrer un point au centre et le ROS 1,0 ; avec SHORT, un point à gauche ; avec OPEN, un point à droite.",
    ])
    s += [H("2. Choisir l'affichage")]
    s += [Tab([
        ["Format (DISPLAY, FORMAT)", "Ce qu'on lit", "Sert à"],
        ["LOGMAG sur S11", "Perte de retour en dB : plus le creux est profond, mieux c'est", "Trouver la résonance d'une antenne"],
        ["SWR", "Le ROS directement", "Régler une antenne, comparer à la radio"],
        ["SMITH", "Impédance complète R + jX, avec L ou C au marqueur", "Comprendre pourquoi une antenne est mal adaptée"],
        ["RESISTANCE, REACTANCE", "R et X séparés", "Repérer X = 0 (résonance), mesurer une bobine"],
        ["LOGMAG sur S21", "Gain ou perte en dB entre CH0 et CH1", "Filtres, câbles, chokes, atténuateurs"],
        ["PHASE, DELAY", "Phase et retard de groupe", "Longueur électrique d'un câble, filtres"],
    ], [2.2, 3.2, 2.6])]
    s += [P("Les <b>marqueurs</b> (MARKER) donnent la valeur exacte à une fréquence ; MARKER, SEARCH, MINIMUM place le marqueur au fond du creux.", st_cap)]
    s += [H("3. Lire le résultat")]
    s += [Tab([
        ["Perte de retour (S11)", "ROS", "Puissance réfléchie", "Appréciation"],
        ["−20 dB", "1,22", "1 %", "excellent"],
        ["−14 dB", "1,50", "4 %", "très bon"],
        ["−9,5 dB", "2,0", "11 %", "acceptable"],
        ["−6 dB", "3,0", "25 %", "à corriger : la radio peut réduire sa puissance ou chauffer"],
    ], [2.0, 1.2, 2.0, 2.8])]
    s += Bul([
        "<b>Abaque de Smith</b> : le centre vaut 50 Ω ; l'axe horizontal est la résistance pure (0 Ω à gauche, infini à droite) ; la moitié haute est inductive (X positif), la moitié basse capacitive (X négatif). La courbe coupe l'axe horizontal à la résonance.",
        "<b>Un bon ROS ne dit pas tout</b> : il ne dit rien du gain ni du rayonnement. Une charge fictive de 50 Ω donne un ROS parfait et ne rayonne rien.",
    ])
    s += [Img("nanovna_s11.png", width=FW, max_h=64 * mm)]
    s += [CondPageBreak(60 * mm), H("4. Régler une antenne")]
    s += Bul([
        "Balaie large (par exemple 100 à 200 MHz pour une antenne 2 m), repère le creux de S11, puis resserre la plage autour.",
        "<b>Résonance trop basse</b> : l'antenne est trop longue, raccourcis. <b>Trop haute</b> : trop courte, rallonge (ou prévois-la un peu longue au départ).",
        "<b>Règle de trois</b> : nouvelle longueur = longueur actuelle × fréquence mesurée / fréquence voulue. Exemple : brins de 51 cm qui résonnent à 140 MHz, pour 145 MHz : 51 × 140 / 145 = 49,2 cm.",
        "Coupe par petits pas et remesure : un millimètre compte en VHF et en UHF.",
        "<b>Résonance juste mais ROS élevé</b> : c'est l'impédance qui ne va pas (R loin de 50 Ω sur l'abaque). Change l'angle des radiaux ou des brins, ou ajoute une adaptation (balun, unun, fiche DIY02).",
        "<b>La courbe bouge quand tu touches le câble</b> : du courant circule sur la gaine. Ajoute un choke au point d'alimentation (fiche DIY02).",
        "Mesure l'antenne à sa place, dégagée, loin de ton corps et des objets métalliques : elle se décale dès qu'on l'approche.",
    ])
    s += [H("5. Mesurer un câble coaxial")]
    s += Bul([
        "<b>Facteur de vélocité</b> : laisse le bout du câble ouvert et cherche la plus basse fréquence où l'impédance tombe au minimum (point à gauche de l'abaque) : le câble fait alors λ/4. "
        "Facteur = 4 × longueur (m) × fréquence (MHz) / 300. Exemple : 2,00 m de RG58 donnent un minimum vers 24,7 MHz, soit 4 × 2 × 24,7 / 300 = 0,66.",
        "<b>Couper un quart d'onde ou une ligne d'adaptation</b> : longueur = 75 × facteur / fréquence (MHz). Coupe un peu long, mesure, raccourcis.",
        "<b>Pertes</b> : avec un calibrage THRU, branche le câble entre CH0 et CH1 et lis S21 en dB. Sans CH1 : bout ouvert, la perte du câble vaut la moitié de la perte de retour lue.",
        "<b>Défaut ou longueur inconnue</b> : la fonction TDR (dans certains firmwares et dans NanoVNA-Saver) indique à quelle distance se trouve une coupure ou un court-circuit.",
    ])
    s += [H("6. Filtres, chokes, bobines et condensateurs")]
    s += Bul([
        "<b>Filtre</b> : calibrage complet, filtre entre CH0 et CH1, S21 en LOGMAG. Lis la bande passante à −3 dB et l'atténuation hors bande (fiches 53 et 58).",
        "<b>Choke de gaine</b> : branche le choke en série entre CH0 et CH1 (l'âme d'un côté, la tresse de l'autre, ou une seule spire de fil) et lis l'atténuation A en dB. "
        "Impédance du choke ≈ 100 × (10<super>A/20</super> − 1) Ω : 20 dB donnent environ 900 Ω. Vise au moins 1000 Ω sur toute la bande.",
        "<b>Bobine ou condensateur</b> : composant sur CH0, à une fréquence basse devant sa résonance ; le marqueur en abaque de Smith affiche L ou C. Pour l'AL d'un tore : 10 spires, AL = L (nH) / 100 (fiche 58).",
        "<b>Circuit LC, quartz</b> : le creux ou le pic de résonance donne la fréquence, sa largeur donne le facteur de qualité (fiche 53).",
    ])
    s += [H("Sur ordinateur : NanoVNA-Saver")]
    s += [P("Logiciel libre (Windows, macOS, Linux), relié en USB : grands graphiques, plus de points de mesure, calibrage depuis l'ordinateur, superposition de plusieurs courbes "
            "(avant et après une coupe), export en fichiers Touchstone (.s1p, .s2p) que d'autres logiciels savent lire, et TDR.")]
    s += [Note("Précautions.", "<b>Ne branche jamais</b> le NanoVNA sur une antenne ou une ligne reliée à un émetteur, ni à la sortie d'une radio : quelques milliwatts suffisent à détruire ses entrées ; "
               "pour mesurer un émetteur, il faut un atténuateur de puissance adapté, et ce n'est pas le rôle de cet appareil. <b>Électricité statique</b> : une antenne extérieure "
               "ou un long fil se chargent ; décharge-les (court-circuit de l'âme à la tresse, ou à la terre) avant de les brancher. Pas de tension continue sur les voies. "
               "Serre les SMA à la main, sans forcer. Les copies de mauvaise qualité existent : vérifie ton appareil avec une charge 50 Ω connue.")]
    s += [Sp(2)] + NotesBox(3, "Notes personnelles (mémoires de calibrage, plages par bande, mesures de tes antennes)")
    return s


def story():
    import c_tores
    importlib.reload(c_tores)
    s = []
    import csymb
    importlib.reload(csymb)
    for f in (f38, f39):
        s += f()
    import clogique
    importlib.reload(clogique)
    s += csymb.story()  # fiche 54, symboles électroniques
    s += clogique.story()  # fiche 55, logique et numération
    for f in (f40, f41):
        s += f()
    s += c_tores.story()
    for f in (f43, f44, f45, f46, f47, f48):
        s += f()
    return s
