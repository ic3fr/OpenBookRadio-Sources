# -*- coding: utf-8 -*-
"""Fiche DIY18 (essai) : tores et bobines, lequel pour quel besoin."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("58", 11, "58", "Tores et bobines : lequel pour quel besoin",
               "Calculer le nombre de spires, choisir le mélange, et les bobinages des montages du guide", "calculs à partir des données AL, à mesurer")
    s += [Note("En bref.",
               "Un tore est un anneau de poudre de fer (cœurs « T », peints) ou de ferrite (cœurs « FT », gris). On y enroule du fil émaillé pour faire une bobine, "
               "un transformateur ou un choke. Chaque tore a une valeur <b>AL</b> donnée par le fabricant : elle suffit pour calculer le nombre de spires. "
               "Les valeurs de cette fiche sont calculées à partir des AL publiés et des règles usuelles ; elles se vérifient toujours au NanoVNA (fiche 64), "
               "car la tolérance d'un tore atteint ±20 % en ferrite.")]
    s += [Sp(2), Img("tores_codes.png", width=FW, max_h=60 * mm,
                     caption="Une spire compte à chaque passage du fil dans le trou. Couleurs des cœurs en poudre de fer et plage de fréquence usuelle de chaque mélange.")]
    s += [H("Les formules")]
    s += [Tab([
        ["Calcul", "Formule", "Exemple"],
        ["Inductance d'une bobine", "L (nH) = AL × N² (AL en nH par spire²)", "FT140-43 (AL 885), 3 spires : 885 × 9 = 7,96 µH"],
        ["Nombre de spires", "N = √(L (nH) / AL)", "8 µH sur T50-6 (AL 4,0) : √(8000 / 4,0) = 44,7, soit 45 spires"],
        ["Réactance", "X (Ω) = 2π × f (Hz) × L (H)", "7,96 µH à 3,5 MHz : 175 Ω"],
        ["Règle d'un transformateur", "Enroulement côté 50 Ω : X ≥ 4 × 50 = 200 Ω à la fréquence la plus basse", "Voir le tableau des ununs"],
        ["Rapport d'impédance", "Z2 / Z1 = (N2 / N1)²", "2 spires et 14 spires : 7² = 49 (unun 49:1)"],
        ["Fil nécessaire", "par spire ≈ (Ø ext. - Ø int.) + 2 × hauteur ; ajoute 5 cm de sorties", "T50 : 14,7 mm par spire ; 45 spires ≈ 66 cm + 5 cm"],
        ["Spires maximales en une couche", "≈ π × (Ø int. - d) / d, d = diamètre du fil", "T50 avec fil de 0,4 mm : environ 57 spires"],
    ], [1.7, 3.0, 3.3])]
    s += [P("Unités : un AL donné en « µH pour 100 spires » (anciens catalogues de poudre de fer) vaut le même nombre en nH par spire². "
            "Pour la ferrite, un AL en « mH pour 1000 spires » vaut aussi le même nombre en nH par spire².", st_cap)]

    s += [CondPageBreak(70 * mm), H("Les bobinages des montages du guide")]
    s += [Tab([
        ["Besoin", "Tore conseillé", "Bobinage calculé", "Contrôle", "Fiche"],
        ["Bobine du VFO, 8 µH (5,4 à 7,3 MHz)", "T50-6 (jaune) : le plus stable en température ; ou T50-2 (rouge)", "45 spires (T50-6) ou 40 spires (T50-2), fil 0,4 mm, environ 70 cm", "L au NanoVNA ; plage du VFO au récepteur", "DIY12"],
        ["Bobine AM, 230 µH (ondes moyennes)", "T68-15 (rouge et blanc) ; ou bobine à air du plan", "113 spires, fil 0,25 mm en une couche (115 au maximum)", "Couverture 530 à 1650 kHz avec C1", "DIY11"],
        ["Unun 49:1 pour EFHW, 40 m et au-dessus", "FT140-43 ou FT240-43", "3 spires et 21 spires (rapport 1:7). Primaire : 7,96 µH, X = 350 Ω à 7 MHz", "ROS à l'analyseur, condensateur de 100 à 200 pF à régler", "DIY06"],
        ["Unun 49:1 pour EFHW, 80 m", "FT240-43", "3 spires et 21 spires. Primaire : 9,7 µH, X = 213 Ω à 3,5 MHz", "Avec 2 spires : 95 Ω seulement, trop peu", "DIY06"],
        ["Unun 9:1 pour fil long (écoute)", "FT114-43 ou FT140-43", "9 spires trifilaires (trois fils ensemble). 41 à 72 µH, X ≥ 900 Ω à 3,5 MHz", "Réception de 3 à 30 MHz", "DIY02"],
        ["Balun 4:1 (Guanella)", "FT140-43", "2 × 8 spires bifilaires. 57 µH par enroulement, X = 1,2 kΩ à 3,5 MHz", "Charge de 200 Ω à l'analyseur", "DIY02"],
        ["Choke de coaxial (balun 1:1) HF", "FT240-43, câble RG58 ou RG316", "12 spires : 155 µH, X ≈ 3,4 kΩ à 3,5 MHz", "La courbe ne bouge plus quand on touche le câble", "DIY02, DIY03"],
    ], [2.1, 1.9, 2.6, 1.9, 0.6])]
    s += [P("Réactances calculées à partir de l'AL : au-dessus de 10 à 20 MHz, la ferrite 43 devient surtout résistive et l'impédance réelle d'un choke est plus faible que le calcul. "
            "Elle reste bonne pour bloquer le courant parasite, mais se mesure au NanoVNA. Les fiches DIY02 et DIY06 reprennent ces valeurs : 3 / 21 spires pour le 80 m, 2 / 14 à partir du 40 m.", st_cap)]

    s += [CondPageBreak(70 * mm), H("Filtres passe-bas HF : valeurs par bande")]
    s += [P("Filtre en π à 5 éléments (C - L - C - L - C), type Butterworth, pour 50 Ω, coupure à 1,15 fois le haut de la bande. Il retire environ 24 dB à l'harmonique 2 : "
            "suffisant pour protéger un récepteur ou une clé SDR des signaux forts plus hauts, <b>pas assez pour un émetteur</b>, qui demande un filtre à 7 éléments d'un kit éprouvé.")]
    s += [Tab([
        ["Bande", "Coupure", "C1 = C5", "C3", "L2 = L4", "Tore et spires"],
        ["80 m", "4,6 MHz", "428 pF", "1384 pF", "2,80 µH", "T50-2 : 24 spires"],
        ["40 m", "8,4 MHz", "234 pF", "758 pF", "1,53 µH", "T37-2 : 20 spires"],
        ["30 m", "11,7 MHz", "169 pF", "545 pF", "1,10 µH", "T37-2 : 17 spires"],
        ["20 m", "16,5 MHz", "119 pF", "386 pF", "0,78 µH", "T37-6 : 16 spires"],
        ["15 m", "24,7 MHz", "80 pF", "258 pF", "0,52 µH", "T37-6 : 13 spires"],
        ["10 m", "34,2 MHz", "58 pF", "186 pF", "0,38 µH", "T37-6 : 11 spires"],
    ], [0.8, 1.0, 1.0, 1.0, 1.0, 2.2])]
    s += [P("Condensateurs : céramique NP0 / C0G, valeur normalisée la plus proche (ou deux en parallèle). Fil de 0,5 mm ; écarter ou serrer les spires règle L de quelques pourcents.", st_cap)]

    s += [CondPageBreak(60 * mm), H("Les mélanges et les tores courants")]
    s += [Tab([
        ["Cœur", "Mélange", "AL (nH/spire²)", "Ø ext. / Ø int. / haut. (mm)", "Usage"],
        ["T37-2", "2 (rouge)", "4,0", "9,5 / 5,2 / 3,3", "Filtres et bobines 2 à 30 MHz"],
        ["T37-6", "6 (jaune)", "3,0", "9,5 / 5,2 / 3,3", "Filtres et bobines 10 à 50 MHz"],
        ["T50-2", "2 (rouge)", "4,9", "12,7 / 7,7 / 4,8", "VFO, filtres 2 à 30 MHz"],
        ["T50-6", "6 (jaune)", "4,0", "12,7 / 7,7 / 4,8", "VFO stable, filtres 10 à 50 MHz"],
        ["T68-2", "2 (rouge)", "5,7", "17,5 / 9,4 / 4,8", "Bobines de puissance HF"],
        ["T68-15", "15 (rouge et blanc)", "18", "17,5 / 9,4 / 4,8", "Ondes moyennes (0,1 à 2 MHz)"],
        ["FT114-43", "43", "510", "29 / 19 / 7,5", "Unun 9:1, chokes"],
        ["FT140-43", "43", "885", "35,6 / 23 / 12,7", "Ununs, baluns, chokes"],
        ["FT240-43", "43", "1075", "61 / 35,6 / 12,7", "Ununs et chokes de puissance"],
        ["FT140-61, FT240-61", "61", "140, 170", "comme ci-dessus", "VHF et haut de la HF"],
    ], [1.3, 1.2, 1.1, 1.9, 2.5])]
    s += Bul([
        "<b>Poudre de fer (T)</b> : faible perméabilité, très stable : bobines accordées, VFO, filtres. Le mélange 6 dérive le moins avec la température.",
        "<b>Ferrite (FT)</b> : forte perméabilité (800 pour le 43, 125 pour le 61) : transformateurs large bande et chokes, peu de spires. Le mélange 31 (pas dans la liste source) sert aux chokes du bas de la HF.",
        "<b>Puissance</b> : un FT140 chauffe plus vite qu'un FT240. Pour l'écoute, tout convient ; en émission, fais un essai à faible puissance et touche le tore (fiche DIY02).",
    ])
    s += [Note("Pour aller plus loin.", "qrpedia.com (en anglais) : calculateurs de spires pour poudre de fer et ferrite, données complètes des tores, filtres LC. "
               "Il faut Internet : les valeurs utiles sont recopiées dans cette fiche.")]
    s += [P("Sources : tableau des tores de qrpedia.com (valeurs AL, dimensions, couleurs et plages, tolérance de ±20 % pour le mélange 43 et ±25 % pour le 61) ; "
            "formules classiques du bobinage et du filtre de Butterworth ; calculs faits pour ce guide.", st_cap)]
    s += [Sp(2)] + NotesBox(2, "Notes personnelles (tores achetés, spires réelles, mesures)")
    return s
