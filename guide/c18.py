# -*- coding: utf-8 -*-
"""Fiche DIY02 : baluns et ununs."""
from lib import *


def story():
    s = []
    s += Fiche("diy02", 10, "DIY02", "Baluns et ununs", "Adapter une antenne au coaxial : symétrique, asymétrique, rapport d'impédance", "valeurs usuelles, à contrôler")
    s += [Note("En bref.",
               "Un <b>balun</b> (balanced-unbalanced) relie une antenne <b>symétrique</b> (un dipôle : deux brins identiques) à un câble <b>asymétrique</b> (le coaxial : une âme et une tresse). Un <b>unun</b> (unbalanced-unbalanced) change seulement l'impédance, comme le transformateur 49:1 de l'antenne EFHW (fiche DIY06). "
               "Sans eux, la tresse du coaxial se met à rayonner : le diagramme se déforme, le bruit entre dans la radio, et le ROS dépend de la longueur de câble.")]
    s += [Sp(3), Img("balun_why.png", width=FW * 0.86)]
    s += [H("Quel dispositif pour quelle antenne"), Tab([
        ["Antenne", "Impédance au point d'alimentation", "Dispositif", "Fiche"],
        ["Dipôle droit ou en V", "≈ 50 à 75 Ω (symétrique)", "Balun 1:1 ou choke de coaxial", "DIY03"],
        ["Dipôle replié", "≈ 288 à 300 Ω", "Balun 4:1", "-"],
        ["Fil demi-onde alimenté par le bout (EFHW)", "≈ 2500 Ω", "Unun 49:1 (ou 64:1)", "DIY06"],
        ["Fil quelconque (long fil, « random wire »)", "≈ 450 Ω, variable", "Unun 9:1 et contrepoids", "-"],
        ["Verticale quart d'onde (ground plane), J-pole", "≈ 36 Ω avec radiaux horizontaux, ≈ 50 Ω avec radiaux inclinés à 45° ; J-pole ≈ 50 Ω au point de prise ; asymétrique", "Aucun balun ; un choke est parfois utile", "DIY04, DIY05"],
    ], [2.9, 2.2, 2.3, 0.6]), Sp(2),
        P("Valeurs d'impédance usuelles, qui varient avec la hauteur, le sol et les conducteurs voisins : mesure avec un analyseur (type nanoVNA) avant de t'y fier.", st_cap)]
    s += [H("Les trois montages à connaître")]
    s += Bul([
        "<b>Balun 1:1 (choke, ou balun de courant)</b> : ne change pas l'impédance, il bloque seulement le courant parasite sur la tresse. C'est le plus utile pour un dipôle.",
        "<b>Balun 4:1</b> : divise l'impédance par 4. Il sert à passer de 200 à 300 Ω (dipôle replié, antenne symétrique) vers 50 à 75 Ω.",
        "<b>Unun 49:1</b> : divise l'impédance par 49 (≈ 2500 vers 50 Ω) pour un fil alimenté par le bout. Le rapport d'impédance est le carré du rapport de spires : 14 spires contre 2, ou 21 contre 3, donnent 7, soit 7² = 49.",
    ])
    s += [H("Balun 1:1 : le choke de coaxial"), Img("balun_choke.png", width=FW * 0.86)]
    s += Bul([
        "La boucle de coaxial est la plus simple : 5 à 10 spires de Ø 15 cm à la sortie du point d'alimentation (comme sur le dipôle en V de la fiche DIY03). Elle convient surtout au haut de la HF et à la VHF ; en UHF, préfère des ferrites (mélange 61) ou un balun à manchon.",
        "En HF, il faut davantage d'impédance : des perles ou un tore de ferrite (mélange 31 pour les basses fréquences HF, 43 pour le haut de la HF et le bas de la VHF, 61 pour la VHF). Quelques spires de coaxial sur un tore FT240 ou FT140 donnent un bon choke.",
    ])
    s += [H("Balun 4:1 (Guanella)"), Img("balun_41.png", width=FW * 0.86)]
    s += Bul([
        "Le montage de Guanella met deux lignes 1:1 en parallèle à l'entrée et en série à la sortie. La tension double, le courant diminue de moitié : l'impédance est multipliée par 4.",
        "À fabriquer sur un tore FT140-43 avec deux conducteurs bobinés ensemble. Le nombre de spires dépend de la bande : plus la bande est basse, plus il faut de spires.",
    ])
    s += [H("Unun 49:1 pour fil demi-onde (EFHW)"), Img("balun_491.png", width=FW * 0.86)]
    s += Bul([
        "Un fil de λ/2 alimenté par le bout présente une impédance très élevée, environ 2500 Ω. Le tore la ramène vers 50 Ω avec un rapport de spires de 1 à 7 : 3 spires et 21 spires conviennent du 80 m au 10 m (2 et 14 spires seulement à partir du 40 m : calcul dans la fiche 44).",
        "Le contrepoids (2 à 3 m de fil) ou la tresse du coaxial sert de retour. Quelques ferrites sur le coaxial côté radio limitent le courant parasite.",
        "Un petit condensateur (100 à 200 pF) en parallèle sur l'entrée (les 2 spires, côté coaxial) est souvent ajouté pour améliorer le ROS ; sa valeur se règle à l'analyseur. Protège le montage dans un boîtier étanche.",
    ])
    s += [H("Composants nécessaires"), Tab([
        ["Montage", "Composants", "Remarque"],
        ["Choke de coaxial", "Coaxial RG58 ou RG316 (3 à 5 m de plus que nécessaire) ; ruban adhésif ou colliers", "Boucle de Ø 15 cm, 5 à 10 spires"],
        ["Choke à ferrite", "Perles ou tore (FT240-31, FT140-43 ou équivalent) ; coaxial", "Tore pour la HF, perles pour la VHF"],
        ["Balun 4:1", "Tore FT140-43 ; fil émaillé ou câble torsadé ; boîtier ; deux bornes ou SO-239", "Spires à contrôler selon un schéma de fabricant"],
        ["Unun 49:1", "Tore FT240-43 ou FT140-43 ; fil émaillé (≈ 1 mm) ; boîtier étanche ; SO-239 ; borne de sortie ; condensateur 100 à 200 pF (option)", "3 spires et 21 spires (2 et 14 à partir du 40 m)"],
        ["Contrepoids", "Fil isolé de 2 à 3 m ; cosse ; isolateur", "Peut remplacer la masse"],
    ], [1.6, 4.6, 1.8]), Sp(2),
        P("Liste établie d'après les montages classiques de radioamateurs : vérifie les références et les nombres de spires avant de souder, et contrôle le résultat à l'analyseur.", st_cap), Sp(2)]
    s += [Note("Sécurité.", "Les tores ferrite chauffent si le montage est mal adapté : fais un essai à faible puissance et touche le tore. Ces montages servent d'abord à <b>écouter</b> ; en émission, la puissance et la bande dépendent de ta licence.")]
    s += [Sp(3)] + NotesBox(5, "Notes personnelles (tore utilisé, nombre de spires, mesures de ROS)")
    s += [P("Pour approfondir : calcul des spires et choix des tores (fiche 44), mesure de l'AL d'un tore inconnu (fiche 47). Calculateurs en ligne : qrpedia.com.", st_cap)]
    return s
