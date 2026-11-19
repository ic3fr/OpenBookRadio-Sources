# -*- coding: utf-8 -*-
"""Fiche DIY19 : pont de mesure du ROS, à résistances (dernière fiche de l'annexe DIY pour l'instant).
Texte et schéma originaux, faits pour ce guide à partir du principe du pont de Wheatstone ; aucune reproduction de schéma publié."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("diy19", 10, "DIY19", "Pont de mesure du ROS",
               "Savoir si une antenne fait 50 Ω, sans analyseur : trois résistances, une diode et un multimètre",
               "principe classique, valeurs à contrôler")
    s += [Note("En bref.",
               "Un <b>pont</b> compare l'antenne à une résistance de 50 Ω. Si l'antenne fait exactement 50 Ω, le pont est <b>équilibré</b> et le multimètre lit 0 V. "
               "Plus l'antenne s'éloigne de 50 Ω, plus la tension monte. On s'en sert pour <b>régler la longueur</b> d'une antenne (fiches DIY01 à DIY10) : on coupe, on mesure, on recommence. "
               "Le pont ne remplace pas un NanoVNA (fiche 64) : il ne dit pas si l'antenne est trop longue ou trop courte, seulement si elle est bien réglée.")]
    s += [Sp(2), Img("pont_ros.png", width=FW * 0.92, max_h=80 * mm,
                     caption="Schéma dessiné pour ce guide. R1 et R3 forment un diviseur par deux ; R2 et l'antenne aussi. Tant que l'antenne fait 50 Ω, B et C sont à la même tension.")]
    s += [H("Le matériel")]
    s += [Tab([
        ["Repère", "Composant", "Remarque"],
        ["R1, R2, R3", "3 résistances de 50 Ω non inductives (couche métal), ou 2 × 100 Ω en parallèle pour chacune", "Les trois doivent être <b>identiques</b> : mesure-les et appaire-les (51 Ω convient aussi). R3 est la référence"],
        ["D1", "Diode Schottky (1N5711, BAT43) ou germanium (1N34A)", "Le germanium détecte mieux les petits signaux"],
        ["C1", "10 nF céramique", "Lisse la tension redressée"],
        ["Lecture", "Multimètre en tension continue (calibre 2 V), ou galvanomètre de 100 µA avec une résistance série", "Un multimètre numérique a une entrée de 10 MΩ : il ne charge pas le pont"],
        ["Connecteurs", "2 BNC ou SO-239 (source et antenne), boîtier métallique", "Fils les plus courts possibles, masse commune"],
        ["Atténuateur", "Option : atténuateur de 6 dB en Π à l'entrée : 150 Ω vers la masse, 39 Ω en série, 150 Ω vers la masse", "Rend la source plus stable quand le pont change de charge"],
    ], [1.2, 3.6, 3.2])]
    s += [CondPageBreak(60 * mm), H("Mesurer, pas à pas")]
    s += Bul([
        "<b>1. La source.</b> Il faut un signal HF de faible niveau sur la fréquence de l'antenne : un générateur, un module Si5351, ou un émetteur radioamateur réglé au minimum (1 W au plus, et seulement avec une licence). La source doit être constante pendant toute la mesure.",
        "<b>2. La référence.</b> Laisse la prise antenne <b>ouverte</b> (rien de branché) : note la tension <b>V0</b>. C'est le maximum possible.",
        "<b>3. Le contrôle.</b> Branche une résistance de 50 Ω (ou une charge fictive, fiche 61) à la place de l'antenne : la tension doit tomber presque à 0. Sinon, les trois résistances ne sont pas assez identiques.",
        "<b>4. L'antenne.</b> Branche l'antenne : note la tension <b>V</b>. Calcule <b>Γ = V / V0</b>, puis lis le ROS dans le tableau.",
        "<b>5. Le réglage.</b> Change la fréquence de la source pour trouver où V est le plus bas : c'est la résonance. Si elle est trop basse en fréquence, raccourcis l'antenne ; trop haute, rallonge-la.",
    ])
    s += [H("De la tension au ROS")]
    s += [Tab([
        ["V / V0 (Γ)", "0,05", "0,10", "0,20", "0,33", "0,50", "0,70"],
        ["ROS", "1,1", "1,2", "1,5", "2,0", "3,0", "5,7"],
        ["Pertes de retour", "26 dB", "20 dB", "14 dB", "9,6 dB", "6 dB", "3,1 dB"],
        ["Verdict", "excellent", "très bon", "bon", "acceptable", "à régler", "mauvais"],
    ], [1.8, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0])]
    s += [P("ROS = (1 + Γ) / (1 - Γ) ; pertes de retour = -20 × log(Γ). La diode est peu précise sous 0,2 V environ : en dessous, prends le résultat comme « très bon », sans chiffre exact.", st_cap)]
    s += [H("Pourquoi ça marche")]
    s += [P("Côté gauche, R1 et R3 divisent toujours la tension de A par deux. Côté droit, R2 et l'antenne la divisent par deux <b>seulement si l'antenne fait 50 Ω</b>. "
            "La tension entre B et C vaut la moitié de la tension en A multipliée par Γ, le coefficient de réflexion : Γ = (Z - 50) / (Z + 50). "
            "Prise ouverte, Γ = 1, d'où la référence V0. Le pont ne voit pas le signe de Γ : 25 Ω et 100 Ω donnent la même lecture (ROS de 2).")]
    s += [Note("Attention.",
               "Le pont absorbe environ les trois quarts de la puissance : il chauffe vite avec un émetteur. Reste à 1 W au plus, quelques secondes, et retire le pont pour émettre. "
               "Avec des résistances à fils, il marche bien jusqu'à 30 MHz environ ; au-delà, il faut des composants CMS et un câblage très court. "
               "Le pont ne te dispense pas de la licence : avec un émetteur, tu émets aussi par l'antenne pendant la mesure.")]
    s += [Sp(2), P("Principe du pont de Wheatstone, appliqué à la HF (pont de mesure des pertes de retour, ou « return-loss bridge »). Texte et schéma faits pour ce guide. "
                   "Pour aller plus loin : la bibliothèque de montages de qrpedia.com (rubrique Test gear) et le livre <i>Experimental Methods in RF Design</i> (ARRL), qui décrivent des versions à transformateur, plus précises.", st_cap)]
    s += [Sp(3)] + NotesBox(4, "Notes personnelles (V0, valeurs mesurées, longueurs coupées)")
    return s
