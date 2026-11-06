# -*- coding: utf-8 -*-
"""Fiche alimentation autonome (chapitre DIY)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("diy16", 10, "DIY16", "Alimentation autonome : batteries et solaire", "Faire marcher la radio et ses accessoires quand le réseau électrique s'arrête", "ordres de grandeur, à mesurer")
    s += [Note("En bref.",
               "Une radio sans énergie est inutile. Il faut savoir <b>combien consomme</b> chaque appareil, <b>combien de Wh</b> on stocke, et <b>comment on recharge</b>. La règle de base : autonomie (h) = capacité (Wh) ÷ puissance (W). "
               "Pour la capacité en Wh, multiplie la tension de la batterie par sa capacité en Ah : une batterie de 3,7 V et 3 Ah fait 11 Wh.")]
    s += [Sp(3), H("Combien consomme chaque appareil"), Tab([
        ["Appareil", "Puissance d'ordre de grandeur", "Remarque"],
        ["UV-K1 en écoute", "Environ 0,3 à 1 W", "Plus avec l'écran allumé et le haut-parleur fort ; à mesurer sur ta radio"],
        ["UV-K1 en émission", "10 à 20 fois plus qu'en écoute", "L'émission est très gourmande : garde-la brève (fiche R01)"],
        ["Radio Si4732 + ESP32 + écran", "Environ 0,3 à 0,8 W", "Fiches DIY13 et DIY15"],
        ["Clé RTL-SDR", "Environ 1 à 1,5 W (USB 5 V)", "Sans compter l'ordinateur ou le smartphone (fiche 3)"],
        ["Ordinateur monocarte (type Raspberry Pi)", "Environ 3 à 6 W", "Selon le modèle et la charge"],
        ["Smartphone en charge", "5 à 15 W", "Il consomme beaucoup moins en veille"],
        ["Module GNSS (fiche 23)", "Environ 0,1 W", "Très faible"],
    ], [2.2, 2.2, 3.6]),
          P("Ces valeurs sont des ordres de grandeur : un wattmètre USB peu cher donne la consommation réelle de chaque appareil.", st_cap), Sp(2)]
    s += [Img("alim_autonomie.png", width=FW * 0.62, max_h=64 * mm, caption="Exemple : une batterie de 20 Wh alimente 1 W pendant 20 heures, et 5 W pendant 4 heures.")]
    s += [H("Quelle batterie choisir"), Tab([
        ["Type", "Tension", "Points forts", "Points faibles"],
        ["Lithium-ion (18650, pack de la radio)", "3,7 V par élément", "Légère, énergie élevée, très répandue ; module de charge TP4056 pour un élément (fiche DIY13)", "Craint les courts-circuits, la surcharge et le froid ; exige une protection"],
        ["LiFePO4", "3,2 V par élément", "Très durable (milliers de cycles), plus sûre", "Un peu plus lourde, tension plus basse"],
        ["NiMH (piles AA rechargeables)", "1,2 V par élément", "Facile à trouver, pas de protection électronique", "Se décharge toute seule : choisir « basse autodécharge »"],
        ["Plomb 12 V (batterie de voiture ou AGM)", "12 V", "Robuste, peu chère, grosse réserve", "Lourde ; supporte mal les décharges profondes (rester au-dessus de 50 % de charge)"],
    ], [2.0, 1.2, 3.0, 2.6])]
    s += [H("Recharger avec le soleil"), Img("alim_chaine.png", width=FW, max_h=48 * mm, caption="Chaîne d'alimentation solaire : le fusible protège la batterie et les fils d'un court-circuit.")]
    s += Bul([
        "<b>Panneau</b> : un panneau de 5 à 20 W suffit pour une station d'écoute. Place-le face au sud, incliné, sans ombre, même partielle (une ombre sur une cellule fait chuter la production).",
        "<b>Énergie par jour</b> ≈ puissance du panneau × heures équivalentes de plein soleil × 0,6 (pertes). En hiver sous nos latitudes, compte quelques heures équivalentes seulement, et moins par temps couvert.",
        "<b>Régulateur de charge</b> : indispensable. Le type <b>MPPT</b> récupère plus d'énergie que le type PWM, surtout avec un gros panneau ; pour 5 à 20 W, un PWM suffit. Utilise celui qui correspond à ta batterie (plomb, lithium).",
        "<b>Sortie 5 V</b> : un convertisseur USB (module abaisseur ou chargeur voiture 12 V vers USB) alimente la radio, le smartphone ou la clé SDR.",
        "<b>Dynamo à manivelle, groupe électrogène</b> : des solutions de dernier recours, bruyantes ou peu efficaces.",
    ])
    s += [H("Sécurité")]
    s += Bul([
        "<b>Fusible</b> sur le fil positif, près de la batterie : calibre un peu au-dessus du courant maximal du circuit.",
        "<b>Polarité</b> : repère rouge et noir, soude ou serre solidement ; un fil inversé peut détruire la radio.",
        "<b>Lithium</b> : jamais de court-circuit, jamais chargé sans surveillance ni dans un sac ; utilise des cellules protégées ou un module de protection, et range-les à l'abri de la chaleur. Une cellule gonflée ou chaude est à retirer et à isoler.",
        "<b>Écoute avant tout</b> : économise la batterie en réduisant le rétroéclairage et le volume, en coupant ce qui n'est pas utile, et en veillant seulement aux heures du plan (fiche R02).",
    ])
    s += [P("Pour fabriquer une batterie 12 V avec des cellules 18650 (bornes de moto, USB, afficheur), voir la fiche DIY17."), Sp(3)] + NotesBox(3, "Notes personnelles (batteries possédées, panneaux, consommation mesurée)")
    s += [P("Pour approfondir : formules de puissance et d'énergie (fiche 40), ponts de diodes et chargeur à dynamo (fiche 46), mesurer une batterie (fiche 47).", st_cap)]
    return s
