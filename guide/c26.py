# -*- coding: utf-8 -*-
"""Fiche DIY17 : batterie 12 V à base de cellules 18650."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("diy17", 10, "DIY17", "Batterie 12 V avec des cellules 18650", "Un pack 3S4P avec protection, bornes de moto, sorties USB-A et USB-C, régulateur de charge et afficheur", "montage à contrôler")
    s += [Note("En bref.",
               "Douze cellules 18650 montées en <b>3 groupes en série de 4 cellules en parallèle (3S4P)</b> donnent une batterie de <b>12 V</b> (11,1 V nominal, 12,6 V pleine) d'environ <b>130 Wh</b> avec des cellules de 3 Ah (12 Ah × 11,1 V). "
               "Un <b>BMS</b> la protège, des <b>bornes de moto</b> la rendent facile à brancher, un module convertit en <b>USB-A et USB-C</b>, un <b>régulateur de charge</b> la recharge depuis le secteur ou le soleil, et un <b>afficheur</b> montre la tension et la température. "
               "Ce montage met en jeu des cellules lithium : lis la partie « Sécurité » avant de commencer (principes : fiche DIY16).")]
    s += [Sp(3), H("Schéma de l'ensemble"),
          Img("pack_18650.png", width=FW, max_h=96 * mm, caption="Schéma de principe : tout passe par le BMS ; le régulateur de charge et les sorties se branchent sur le même bus (+ et −) que les bornes.")]
    s += [H("Combien de cellules : le choix du pack"), Tab([
        ["Pack", "Cellules", "Capacité (cellules de 3 Ah)", "Énergie (≈ 11,1 V)", "Autonomie avec 1 W", "Courant continu conseillé"],
        ["3S2P", "6", "6 Ah", "≈ 67 Wh", "≈ 67 h", "jusqu'à 4 A"],
        ["3S4P", "12", "12 Ah", "≈ 133 Wh", "≈ 133 h", "jusqu'à 8 A"],
        ["3S6P", "18", "18 Ah", "≈ 200 Wh", "≈ 200 h", "jusqu'à 12 A"],
    ], [0.9, 0.9, 1.7, 1.4, 1.5, 1.6]),
          P("Calcul : énergie (Wh) = tension × capacité (Ah) ; autonomie (h) = énergie ÷ puissance consommée (fiche DIY16). Courant conseillé : environ 2 A par cellule pour des cellules de récupération, à adapter à la fiche technique si tu la connais. Les durées réelles sont plus courtes (pertes des convertisseurs, âge des cellules).", st_cap), Sp(2)]
    s += [Note("Une batterie « 12 V » en 3S.", "Une 3S Li-ion varie de 9 V (vide) à 12,6 V (pleine) : la plupart des appareils 12 V l'acceptent, mais pas tous. Pour une vraie plage 12 V stable, on utilise 4 cellules LiFePO4 en série (4S, 12,8 V nominal, 14,6 V pleine) avec un BMS et un chargeur LiFePO4 ; le montage reste le même, seuls la tension de charge et le BMS changent.")]

    s += [PageBreak(), H("Matériel")]
    s += [Tab([
        ["Élément", "Choix conseillé", "Remarque"],
        ["Cellules 18650", "12 cellules de même modèle, même capacité, même âge", "Teste chaque cellule avec un chargeur-testeur ; écarte les gonflées, bosselées ou de capacité trop faible (moins de 60 % de la valeur annoncée)"],
        ["Supports ou bande de nickel", "Supports à ressorts (sans soudure) ou bande de nickel pure soudée par points", "Ne soude jamais directement le fer sur une cellule : la chaleur l'abîme. Le soudage par points se fait avec une soudeuse dédiée"],
        ["BMS 3S", "BMS 3S Li-ion avec équilibrage, 20 à 30 A", "Choisis un modèle avec protection de surcharge, de décharge profonde, de surintensité et de court-circuit"],
        ["Régulateur de charge", "Bloc secteur 12,6 V à limitation de courant (CC/CV), ou régulateur solaire MPPT réglé pour une batterie lithium 3S", "Jamais de chargeur pour batterie au plomb : 14,4 V font 4,8 V par cellule, surcharge et risque d'incendie"],
        ["Fusible", "Porte-fusible lame ou verre, 15 A (à adapter)", "Sur le fil positif, au plus près du BMS"],
        ["Interrupteur", "Interrupteur à bascule 20 A, ou coupe-circuit", "Coupe la batterie pendant le transport"],
        ["Bornes de moto", "Deux bornes à vis M6 (rouge et noire), ou plaques à œillets", "Placées sur le dessus du boîtier, avec capuchons"],
        ["Convertisseur USB", "Module 12 V vers USB-A et USB-C (PD), 3 A ou plus", "Les modules « allume-cigare » prêts à l'emploi sont les plus sûrs ; vérifie la plage d'entrée (9 à 30 V)"],
        ["Afficheur tension + température", "Voltmètre LCD à sonde NTC (modèle à deux fils, 4 à 30 V) ou petit microcontrôleur avec écran", "Sonde collée au centre du pack, au contact des cellules (voir plus bas)"],
        ["Câbles", "Section de 1,5 à 2,5 mm² selon le courant, cosses serties", "Plus le courant est fort, plus la section doit être grande"],
        ["Boîtier", "Boîtier plastique ou bois, avec papier isolant entre les cellules", "Aération et passages de câbles protégés"],
    ], [1.5, 3.0, 3.5]), Sp(2)]
    s += [H("Montage pas à pas")]
    s += Bul([
        "<b>1. Trier et tester</b> : charge toutes les cellules, mesure leur tension au repos (elles doivent être à moins de 0,05 V les unes des autres avant de les mettre en parallèle) et leur capacité si ton chargeur le permet.",
        "<b>2. Former les 3 groupes</b> : 4 cellules <b>dans le même sens</b> en parallèle (tous les + ensemble, tous les − ensemble) pour chaque groupe. Un groupe fait 3,7 V.",
        "<b>3. Les mettre en série</b> : le − d'un groupe au + du suivant, avec une bande de nickel ou un fil de gros diamètre. Le pack donne alors 11,1 V.",
        "<b>4. Câbler le BMS</b> : fils d'équilibrage sur le − du pack (B−), entre les groupes (B1, B2) et sur le + (B+), <b>dans l'ordre de la notice</b> ; la sortie du BMS (P− et le + du pack) forme le bus. Suis le schéma de ton modèle.",
        "<b>5. Fusible puis interrupteur</b> sur le fil positif, puis les <b>bornes de moto</b>.",
        "<b>6. Raccorder le régulateur de charge</b> sur le bus (+ et −) ou sur un connecteur dédié : même fil que la sortie, la charge passe par le BMS.",
        "<b>7. Ajouter les sorties</b> : le convertisseur USB et l'afficheur sur le bus, après l'interrupteur, avec un petit fusible si possible.",
        "<b>8. Sonde de température</b> : la coller au centre du pack, au contact des cellules, avec un ruban adhésif résistant à la chaleur.",
        "<b>9. Premiers essais</b> : mesure la tension à vide (autour de 11 à 12,6 V selon la charge), puis branche une petite charge (un voyant, un appareil faible) avant la radio.",
    ])
    s += [H("Afficheur de tension et de température")]
    s += Bul([
        "<b>Tension</b> : un voltmètre LCD à deux fils (4 à 30 V) se branche directement sur les bornes ; il montre l'état de charge approximatif. Repères d'un pack 3S Li-ion : 12,6 V pleine, 11,1 V environ à mi-charge, 9,6 V à 10 V presque vide (le BMS coupe plus bas).",
        "<b>Température</b> : une sonde NTC 10 kΩ collée sur les cellules, lue par un petit afficheur ou un microcontrôleur (comme l'ESP32 de la fiche DIY13). Elle sert à repérer un échauffement anormal. Repères : en charge, au-delà de 45 °C, stoppe ; en décharge, au-delà de 60 °C, stoppe ; pas de charge en dessous de 0 °C (valeurs usuelles, à vérifier sur la fiche des cellules).",
        "<b>Une option plus complète</b> : un ESP32 avec écran OLED lit la tension par un pont diviseur (deux résistances) et la sonde NTC, et affiche les deux ; il peut aussi couper les sorties en cas d'excès de température. À réserver à qui sait programmer.",
    ])
    s += [H("Régulateur de charge")]
    s += Bul([
        "<b>Secteur</b> : un bloc 12,6 V (CC/CV) avec limitation de courant ; ne charge pas à plus de 0,5 C (environ 6 A pour un pack de 12 Ah), 2 à 4 A sont plus doux pour les cellules.",
        "<b>Solaire</b> : un régulateur solaire MPPT réglé pour une batterie lithium 3S (fin de charge à 12,6 V, floating et égalisation désactivés) ; choisis un modèle qui permet de régler les tensions à la main, beaucoup de régulateurs bon marché n'ont que des profils plomb ; un panneau de 20 à 50 W convient pour recharger lentement (fiche DIY16).",
        "<b>Le BMS ne remplace pas le régulateur</b> : il coupe en cas de surcharge, mais c'est le régulateur qui doit arrêter la charge au bon niveau.",
    ])
    s += [H("Sécurité")]
    s += [Note("Les cellules lithium peuvent prendre feu.", "Un court-circuit, une surcharge ou une cellule abîmée peuvent provoquer une surchauffe et un incendie. Travaille sur une surface non inflammable, sans bijou métallique, et garde un seau de sable ou un extincteur adapté à portée.")]
    s += Bul([
        "<b>Cellules appariées</b> : même modèle, même capacité, même état de charge. N'en mélange pas de neuves et d'anciennes.",
        "<b>Pas de cellule abîmée</b> : enveloppe déchirée, bosse, fuite ou chauffe anormale : on l'écarte et on l'isole.",
        "<b>Isolation</b> : papier isolant entre les cellules et le boîtier, cosses couvertes, aucun fil nu près des bornes.",
        "<b>Fusible et BMS</b> : toujours, au plus près du pack. Ne contourne jamais le BMS.",
        "<b>Charge surveillée</b> : première charge et premiers cycles sous surveillance, jamais dans un sac ni sur un tissu.",
        "<b>Courant</b> : ne tire pas plus que le courant conseillé du pack. Une radio ou une clé SDR consomme très peu ; un chauffage ou un convertisseur 230 V non.",
        "<b>Stockage</b> : autour de 3,7 V par cellule (50 % de charge) au frais, et contrôle la tension de temps en temps.",
    ])
    s += [Sp(3)] + NotesBox(4, "Notes personnelles (cellules testées, capacité mesurée, BMS utilisé, mesures de consommation)")
    s += [P("Pour approfondir : formules de base (fiche 49), diviseur de tension et thermistance (fiches 49 et 53), soudure (fiche 59), cellules de récupération (fiche 60).", st_cap)]
    return s
