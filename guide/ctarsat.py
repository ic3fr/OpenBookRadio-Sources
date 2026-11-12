# -*- coding: utf-8 -*-
"""Fiche DIY10, seconde partie : l'antenne satcom pliable TarSat STE.
Résumé en français, avec nos propres mots, de la notice russe « TarSat STE 260/300 » de Robin Couton (Bolo) ;
les schémas sont redessinés (gen/gen_tarsat.py) et les cotes recalculées en fonction de λ.
Aucune photo ni image 3D de la notice n'est reprise (pas de licence libre indiquée)."""
from lib import *


def _cotes():
    rows = [["f (MHz)", "DV", "DR", "H", "L1 (VF 0,80)", "L2 (VF 0,66)", "L3 (VF 0,66)", "côté de l'octogone"]]
    for f in (245, 250, 255, 260, 265, 270):
        l = 299792.458 / f
        rows.append([str(f)] + [f"{round(v)} mm" for v in (l / 2, 0.526 * l, 0.167 * l, l / 4 * 0.80, l / 4 * 0.66, l / 2 * 0.66, 0.526 * l * 0.3827)])
    return rows


def story():
    s = []
    s += [H("Variante de terrain : TarSat STE, la turnstile pliable"),
          P("Même principe que la turnstile d'I6IBE (deux dipôles croisés alimentés à 90°, un réflecteur derrière), mais "
            "pensée pour le sac : quatre <b>pales repliables</b> sur une tête imprimée en 3D, un <b>réflecteur parapluie</b> "
            "à huit rayons, un boom court et un petit trépied intégré. Pliée, elle tient dans un étui de 9 × 8 × 42 cm ; "
            "dépliée, elle mesure environ 60 × 60 × 42 cm, pour près de 300 g sans câble. Il faut 20 s pour la déplier et "
            "40 s pour la replier."),
          Img("sat_tarsat.png", width=FW * 1.0, max_h=96 * mm),
          Note("Écoute seulement.",
               "La notice d'origine prévoit aussi l'émission (290 à 315 MHz, jusqu'à 60 W). Ces satellites sont militaires : "
               "émettre dessus est interdit et repérable. Dans ce guide, on ne s'en sert que pour <b>écouter</b> la voie "
               "descendante, entre 240 et 270 MHz (fiche 41). Coupe-la donc pour le milieu de ce qui t'intéresse, vers 255 MHz.")]
    s += [H("Ce qu'elle fait"),
          Tab([["Caractéristique", "Valeur (d'après la notice)"],
               ["Bandes prévues", "240 à 265 MHz (réception) ; 290 à 315 MHz (émission, non utilisée ici)"],
               ["Lobe principal", "≈ 70° d'ouverture, dont ≈ 30° vraiment utiles : on vise à peu près, sans suivre"],
               ["Gain", "au moins celui d'une Yagi deux éléments, selon le soin du montage"],
               ["Polarisation", "circulaire droite, celle des satellites UHF militaires"],
               ["Poids, encombrement", "≈ 300 g ; 9 × 8 × 42 cm pliée, 60 × 60 × 42 cm dépliée"]],
              [2.6, 5.4]), Sp(2)]
    s += [H("Les cotes, calculées pour ta fréquence"),
          P("Toutes les cotes suivent λ = 299,79 / f. <b>DV</b> : longueur d'un dipôle d'une pointe à l'autre (λ/2, les pales "
            "larges compensent le coefficient 0,95). <b>DR</b> : largeur du réflecteur d'un sommet à l'autre (≈ 0,526 λ). "
            "<b>H</b> : distance du réflecteur aux dipôles (≈ 0,167 λ, point de départ du réglage). <b>L1 à L3</b> : "
            "longueurs <b>réelles</b> des câbles, déjà multipliées par le coefficient de vélocité indiqué ; avec un autre câble, "
            "refais le calcul avec le sien (fiche 1)."),
          Tab(_cotes(), [1.1, 1.0, 1.0, 1.0, 1.3, 1.3, 1.3, 1.5]), Sp(2),
          P("Les valeurs de la notice tombent à 1 % près sur ce tableau. Chaque pale mesure environ DV/2 − 27 mm "
            "(la tête fait le reste) : coupe un peu long et ajuste au ROS.", st_cap), Sp(2),
          Img("sat_tarsat_alim.png", width=FW * 1.0, max_h=60 * mm)]
    s += [H("Matériel"),
          Tab([["Pièce", "Cote ou référence", "Rôle"],
               ["Profilé alu de nez de marche (seuil)", "41 mm de large, 4 × ≈ 240 à 290 mm", "les 4 pales ; côté fixation, découpe en T (30 × 7 mm, trou taraudé M2,5)"],
               ["Lame de mètre ruban ou ressort plat", "4 × 25 × 6 mm, 0,3 à 0,4 mm", "lien souple soudé entre câble et pale, qui plie sans casser"],
               ["Tube PPR armé (eau chaude)", "Ø 25 mm, ≈ 450 mm", "boom ; le cœur passe dedans"],
               ["Rayons M3 (vélo) et bague", "8 rayons ; bague Ø int. 32, ext. 60 mm", "réflecteur parapluie ; bague en alu fraisé ou rosace de serrure inox percée"],
               ["Fil souple isolé", "0,4 à 0,75 mm², ≈ 2 m", "octogone soudé au bout des rayons, légèrement tendu"],
               ["Coaxial 75 Ω fin", "2 × L1, Ø 5 mm au plus", "transformateur d'adaptation"],
               ["Coaxial 50 Ω (RG58)", "L2 + L3", "déphaseur 90°"],
               ["Embase SO-239", "1", "sortie vers la radio, vissée ou goupillée dans le boom"],
               ["Pièces imprimées 3D", "tête, boutons, paliers, butée, écrou", "fichiers STL de l'auteur ; raccords PPR de 25 mm pour la butée et l'écrou"],
               ["Visserie, ressorts", "M4 × 35, M2,5, M3 ; ressorts Ø 6 × 25 mm", "fermeture de la tête, verrous des pales"],
               ["Gaine thermo Ø 3 à 15 mm, étain, flux", "selon besoin", "acide phosphorique pour souder l'acier des rayons"]],
              [2.6, 2.4, 3.0]), Sp(2)]
    s += [H("Fabrication en trois étapes")]
    s += [P("<b>1. Préparer.</b>")] + Bul([
        "<b>Réflecteur</b> : perce ou fraise la bague (8 fentes pour les rayons, qui pivotent de 90° pour se replier le long du boom). "
        "Lime une petite gorge à 1 ou 2 mm du bout de chaque rayon, étame-la à l'acide phosphorique, puis soude le fil en "
        "octogone, côtés égaux et un peu tendus (côté = 0,383 × DR). <b>Rince le flux</b> et vernis les soudures : sinon "
        "la corrosion ronge le fil en quelques sorties.",
        "<b>Pales</b> : coupe les quatre profilés, retire les nervures de fixation sauf 0,5 mm vers la tête, découpe la patte "
        "en T et taraude M2,5. Visse une lame de ressort sur chaque pale, après avoir gratté la peinture pour le contact.",
        "<b>Cœur</b> : coupe L1, L2 et L3, soude-les comme sur le schéma, puis renforce chaque soudure à la gaine thermo "
        "(collante si possible) : c'est là que l'antenne souffre le plus. Plaque la boucle de L3 contre les autres câbles, "
        "sinon tout n'entre pas dans le boom. Laisse 2 à 4 cm de sortie vers les pales et marque d'une gaine rouge l'âme "
        "qui vient de L3 : une fois dans le tube, on ne les distingue plus.",
    ])
    s += [P("<b>2. Assembler.</b>")] + Bul([
        "Emmanche la tête sur le boom jusqu'à la butée, puis colle-la. Pose les boutons de verrouillage et leurs ressorts, "
        "les paliers des pales, et ferme la tête (4 vis M4 × 35). Vérifie que chaque pale se replie bien parallèle au boom "
        "et se bloque bien perpendiculaire une fois ouverte.",
        "Glisse le cœur dans le boom, coupe le tube à la bonne longueur pales <b>repliées</b> (c'est là que les sorties sont "
        "le plus tendues), soude les sorties aux lames et couvre de gaine thermo. Fixe l'embase de façon <b>démontable</b> "
        "(manchon fileté ou deux goupilles de 2,4 mm) : si l'accord est mauvais, il faudra tout ressortir.",
        "Fixation : simple collier incliné de 20° sur un pied photo (avec une bague 3/8\"-1/4\"), ou trépied intégré "
        "en tubes alu de 6 et 8 mm, plus léger mais moins stable au vent : leste ses pieds avec une pierre.",
    ])
    s += [P("<b>3. Régler.</b>")] + Bul([
        "Pose l'antenne dégagée (rien à moins de 2 à 3 m) et branche un analyseur ou un ROS-mètre. Si la résonance est trop "
        "basse, raccourcis un peu les pales ; si l'adaptation est mauvaise, retouche L1.",
        "Fais glisser la butée du réflecteur sur le boom jusqu'au ROS le plus bas : en général <b>18 à 20 cm</b> des pales. "
        "Colle alors la butée, en alignant ses encoches sur celles de la tête pour que les rayons s'y rangent une fois pliés.",
        "Sans analyseur : vise un satellite connu de la fiche 41 et règle H pour le meilleur signal au S-mètre.",
    ])
    s += [Note("Pour aller plus loin.",
               "La version 300 MHz accepte une rallonge de 5 directeurs repliables (« Iolka ») qui resserre le lobe : plus de "
               "gain, mais il faut viser plus précisément. Pour l'écoute, la version de base suffit."),
          P("D'après la notice « TarSat STE 260/300 » de Robin Couton (Bolo), modélisation 3D de sir Don Falcone, L. Kvatchev "
            "et I. Sobolev. Texte résumé ici ; la notice complète, traduite avec ses photos, est la fiche M05. Les fichiers STL "
            "restent ceux de l'auteur. Plan non construit ni essayé pour ce guide.", st_cap), Sp(2)]
    return s
