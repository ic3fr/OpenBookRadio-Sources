# -*- coding: utf-8 -*-
"""Fiche DIY21 : hydrophone à fabriquer (13/11/2026, demande de l'auteur), complément des fiches 21 et 48.
Schémas originaux : gen/gen_hydrophone.py (préampli TL072 sur pile 9 V, coupe du capteur)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = Fiche("diy21", 10, "DIY21", "Hydrophone à fabriquer",
              "Un disque piézo de buzzer, un tube, de la résine et un petit préampli : écouter sous l'eau pour quelques euros", "montage proposé, non essayé")
    s += [Note("En bref.",
               "Un <b>hydrophone</b> est un micro pour l'eau. Le disque piézo d'un buzzer fait très bien l'affaire : il transforme la pression du son en tension. "
               "On le rend étanche dans de la résine, on ajoute un préampli à entrée très haute impédance, et on enregistre. Ce qu'on entend, et comment le reconnaître : fiches 21 et 48.")]
    s += [H("Le capteur"), Img("diy_hydro_coupe.png", width=FW * 0.92, max_h=78 * mm)]
    s += [Tab([
        ["Pièce", "Valeur", "Remarque"],
        ["Disque piézo", "buzzer passif, 27 à 35 mm, avec ses deux fils", "Le laiton (grand disque) et la céramique (petit disque blanc). Pas un buzzer « actif » avec électronique"],
        ["Câble", "câble micro blindé, 1 conducteur + blindage, 3 à 10 m", "Âme sur la céramique, blindage sur le laiton"],
        ["Tube", "PVC Ø 20 à 32 mm, 4 à 6 cm, ou boîte de pellicule", "Il sert de moule"],
        ["Résine", "époxy deux composants ou polyuréthane de coulée", "Coule lentement pour ne pas piéger de bulles"],
        ["Enrobage", "caoutchouc liquide (outils) ou vernis épais", "Protège la face du disque"],
        ["Lest", "quelques écrous ou un plomb de pêche, attaché au câble", "Le capteur doit pendre sans tourner"],
    ], [1.3, 3.2, 3.5]), Sp(2)]
    s += [P("<b>Montage.</b>")] + Bul([
        "Soude l'âme du câble au centre (céramique) et le blindage au bord (laiton), vite et pas trop chaud : la céramique craint la chaleur (fiche 62). Vérifie au multimètre qu'il n'y a pas de court-circuit (fiche 61).",
        "Fais un nœud ou pose un serre-câble à l'intérieur du tube : c'est lui qui tiendra le poids, pas les soudures.",
        "Pose le disque au fond du tube, face laiton vers l'extérieur ; remplis de résine en plusieurs fois, sans bulles (une bulle d'air renvoie le son). Laisse durcir 24 h.",
        "Trempe la face du disque et le bas du tube dans le caoutchouc liquide (deux ou trois couches).",
    ])
    s += [CondPageBreak(90 * mm), H("Le préampli"), Img("diy_hydro_schema.png", width=FW, max_h=118 * mm)]
    s += [Tab([
        ["Repère", "Valeur", "Rôle"],
        ["U1", "TL072 (double ampli op. à entrée JFET)", "Entrée à très haute impédance : le piézo ne fournit presque pas de courant"],
        ["R3", "10 MΩ", "Polarise l'entrée sur Vréf sans charger le piézo (en dessous, les sons graves disparaissent)"],
        ["C3", "1 µF film (non polarisé)", "Bloque le continu entre le piézo et l'entrée"],
        ["R4, R5, C4", "100 kΩ, 2,2 kΩ, 10 µF", "Gain d'environ 46 (33 dB) pour le son ; gain 1 pour le continu, la sortie reste à 4,5 V"],
        ["C6", "100 pF", "Coupe au-dessus d'environ 16 kHz : moins de souffle et de parasites radio"],
        ["C5, R6, R7", "10 µF, 1 kΩ, 100 kΩ", "Sortie sans continu vers l'entrée micro ou ligne de l'enregistreur"],
        ["R1, R2, C2", "2 × 100 kΩ, 10 µF", "Tension de référence Vréf = 4,5 V (le milieu de la pile)"],
        ["B1, S1, C1", "pile 9 V, interrupteur, 100 µF", "Environ 3 mA : une pile tient plus de 100 heures"],
    ], [1.3, 2.7, 4.0]), Sp(2)]
    s += Bul([
        "<b>Câblage</b> : sur une plaque à bandes ou un petit circuit imprimé, dans un boîtier métallique relié à la masse (il protège des parasites). Le câble du capteur arrive sur une prise ou directement au bornier.",
        "<b>Premier essai</b> : pile branchée, mesure 4,5 V environ sur la broche 1 (fiche 61). Branche un casque ou l'enregistreur, tapote le capteur : chaque tapotement doit claquer fort.",
        "<b>Variante plus simple</b> : un seul transistor à effet de champ (J201 ou 2N3819) en source suiveuse, 10 MΩ de grille à la masse et 2,2 kΩ de source : gain de 1 seulement, à réserver aux sons forts (fiche 59).",
        "<b>Enregistreur</b> : un enregistreur numérique, un téléphone avec un adaptateur jack, ou l'entrée micro d'un ordinateur à 48 kHz. Coupe le contrôle automatique de gain s'il existe.",
    ])
    s += [H("À l'eau")]
    s += Bul([
        "<b>Essai dans un seau</b> : frotte deux cailloux sous l'eau, fais tinter une cuillère sur le bord : tu vois les clics sur le spectrogramme (Audacity, Spectrum Lab).",
        "<b>Dehors</b> : un ponton, une jetée, un port, un lac. Descends le capteur à 1 ou 2 m, loin des coques et des pompes, et ne bouge plus le câble : chaque frottement fait un bruit énorme.",
        "<b>Ce qu'on entend</b> : moteurs et hélices des bateaux, crevettes et poissons, pluie, et parfois un sonar ou un échosondeur (fiche 48). La page VSISA du kit (fiche 9) permet de comparer.",
        "<b>Sécurité</b> : rien d'autre que la pile de 9 V, et l'électronique reste au sec. Attention aux bords de quai, aux bateaux et aux hélices ; rince le capteur à l'eau douce après la mer.",
    ])
    s += [Note("Écouter seulement.", "N'utilise pas ce montage à l'envers pour émettre du son sous l'eau : un haut-parleur immergé dérange les animaux marins, protégés par la loi.")]
    s += [Sp(2), P("Montage et schémas faits pour ce guide, à partir du principe classique des hydrophones d'amateur (disque piézo et préampli à entrée JFET). Valeurs à adapter ; non essayé.", st_cap)]
    s += [Sp(3)] + NotesBox(3, "Notes personnelles (essais, enregistrements, lieux)")
    return s
