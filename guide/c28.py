# -*- coding: utf-8 -*-
"""Annexe A2 : UV-K10 Pro (fiche P01), première version à compléter à la sortie de la radio."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("p01", 12, "P01", "UV-K10 Pro", "Première annexe : ce que dit le revendeur, et les rubriques à compléter à la sortie de la radio", "à valider à la sortie")
    s += [Note("En bref.",
               "Le <b>Quansheng UV-K10 Pro</b> est une radio portable analogique VHF/UHF annoncée jusqu'à 10 W, avec GPS, APRS et réception Si4732 en options selon la version. "
               "Cette fiche est un <b>début</b> : elle ne reprend que ce que publie un revendeur (SHJ Communications, qui vend la radio, pas le fabricant) et laisse vides les rubriques qui attendent la sortie de la radio. "
               "Rien ici n'est confirmé par le fabricant ni par un firmware libre.")]
    s += [Sp(3), H("Ce que dit le revendeur")]
    s += [Tab([
        ["Rubrique", "Valeur annoncée", "État"],
        ["Type", "radio analogique VHF/UHF (ni DMR, ni radio par réseau mobile)", "revendeur"],
        ["Puissance", "jusqu'à 10 W, trois niveaux : haut, moyen, bas", "revendeur"],
        ["Mémoires", "999 canaux, 12,5 ou 25 kHz de largeur, noms et listes de scan", "revendeur"],
        ["Batterie", "lithium polymère 2500 mAh, 7,4 V ; recharge par USB-C", "revendeur"],
        ["Écran", "1,44 pouce, fond RGB réglable, image de démarrage personnalisée", "revendeur"],
        ["Dimensions, masse", "107,9 × 54,9 × 36,7 mm hors boutons ; 271 g hors antenne et clip", "revendeur"],
        ["Programmation", "Bluetooth avec une application, ou logiciel sur PC ; câble non précisé", "revendeur"],
        ["Bluetooth", "sert à programmer ; un casque sans fil n'est pas confirmé", "revendeur"],
        ["APRS", "pris en charge", "revendeur"],
        ["GPS", "optionnel, selon la version matérielle", "à vérifier"],
        ["Si4732 (ondes moyennes et courtes)", "optionnel, selon la version matérielle ; SSB et CW non annoncés", "à vérifier"],
        ["Réception", "FM et AM, analyseur de spectre, fréquencemètre, 10 canaux météo NOAA, VOX", "revendeur"],
    ], [2.4, 4.6, 1.0])]
    s += [Sp(2), P("Des vidéos de présentation parlent d'un récepteur SSB : la fiche du revendeur ne le revendique pas, donc ce guide ne l'affirme pas. "
                   "Gammes de fréquences, indice de protection IP, et prise en charge par les firmwares F4HWN (Fusion) ou d'autres projets libres : <b>non trouvés à ce jour</b>.", st_cap)]
    s += [CondPageBreak(60 * mm), H("Rubriques à compléter à la sortie")]
    s += [Tab([
        ["Rubrique", "À renseigner"],
        ["Face avant et commandes", "touches, molettes, connecteurs : rôle de chaque repère (comme la fiche K01 pour l'UV-K1)"],
        ["Menus et réglages", "liste des menus utiles à l'écoute, comparée à l'UV-K1 et à l'UV-K5 V3"],
        ["Firmwares", "firmware d'origine, projets libres compatibles, adresses GitHub, procédure de flash et de sauvegarde"],
        ["Programmation", "CHIRP ou application officielle, câble ou Bluetooth, sauvegarde des canaux"],
        ["Écoute", "réglages recommandés pour la bande aviation, la météo, le GPS et l'APRS ; antenne"],
        ["Options matérielles", "reconnaître une version avec GPS ou Si4732 ; ce qu'elles apportent à l'écoute"],
        ["Accessoires", "batterie, chargeur, antenne, câbles, micro déporté"],
    ], [2.4, 5.6])]
    s += [Sp(3)] + NotesBox(5, "Notes personnelles (version de la radio, firmware, réglages)")
    s += [P("Sources : fiche produit et guide de programmation et de recharge de SHJ Communications (tiengu.com) ; annonce de Quansheng sur X (non lisible lors de la recherche).", st_cap)]
    return s
