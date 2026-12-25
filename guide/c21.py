# -*- coding: utf-8 -*-
"""Fiche GPS et GNSS (placée après Bluetooth et Wi-Fi, chapitre 5)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("27", 4, "27", "GPS et GNSS : se repérer par satellite", "GPS, GLONASS, Galileo et BeiDou : principe, signaux et usages dans ce guide", "de mémoire, à vérifier")
    s += [Note("En bref.",
               "Le <b>GNSS</b> (système mondial de navigation par satellite) donne la position et l'heure exacte partout sur Terre. Ce guide en présente quatre : le <b>GPS</b> américain, le <b>GLONASS</b> russe, le <b>Galileo</b> européen et le <b>BeiDou</b> chinois. "
               "Un récepteur ne fait que <b>recevoir</b> : il n'émet rien. L'UV-K1 n'a pas de GPS ; la position se rentre à la main (fiche 36 pour l'APRS) ou vient d'un module externe, d'un smartphone ou d'une balise.")]
    s += [Sp(3), H("Comment ça marche")]
    s += [Img("gps_trilat.png", width=FW * 0.55, max_h=76 * mm, caption="Chaque satellite envoie l'heure de son horloge atomique et sa position. Le retard du signal donne la distance, et trois distances donnent un point.")]
    s += Bul([
        "<b>Distance</b> : le signal voyage à la vitesse de la lumière ; en multipliant son retard Δt par c, le récepteur obtient la distance à chaque satellite (environ 70 à 90 ms de trajet).",
        "<b>Position</b> : trois distances définissent un point dans l'espace ; un <b>quatrième satellite</b> est nécessaire parce que l'horloge du récepteur, bien moins précise qu'une horloge atomique, ajoute une erreur inconnue que le calcul retire.",
        "<b>Signal très faible</b> : à la réception, le signal est plus faible que le bruit (de l'ordre de −130 dBm). Il est étalé en fréquence par un code (CDMA pour le GPS et Galileo) puis retrouvé par corrélation, ce qui explique les antennes actives.",
        "<b>Précision</b> : de quelques mètres avec un récepteur simple, mieux avec plusieurs constellations et deux fréquences. L'heure est précise à quelques dizaines de nanosecondes : c'est elle qui synchronise les réseaux, les radiosondes et les horloges.",
    ])
    s += [H("Les quatre systèmes"), Tab([
        ["", "GPS (États-Unis)", "GLONASS (Russie)", "Galileo (Europe)", "BeiDou (Chine)"],
        ["Satellites en service", "Environ 31", "Environ 24", "Environ 28 à 30", "Environ 45 à 50"],
        ["Altitude", "≈ 20 200 km", "≈ 19 100 km", "≈ 23 222 km", "≈ 21 500 km (plus des satellites géostationnaires)"],
        ["Inclinaison, plans", "55°, 6 plans", "64,8°, 3 plans", "56°, 3 plans", "55°, 3 plans (plus des orbites inclinées)"],
        ["Fréquences civiles", "L1 1575,42 MHz ; L2 1227,60 MHz ; L5 1176,45 MHz", "L1 ≈ 1598 à 1606 MHz ; L2 ≈ 1246 MHz", "E1 1575,42 ; E5a 1176,45 ; E5b 1207,14 ; E6 1278,75 MHz", "B1I 1561,098 ; B1C 1575,42 ; B2a 1176,45 ; B2b 1207,14 ; B3 1268,52 MHz"],
        ["Principe de partage", "CDMA : même fréquence, codes différents", "FDMA historique : une fréquence par satellite (CDMA ajouté sur les récents)", "CDMA", "CDMA"],
        ["Particularité", "Le plus ancien et le plus répandu", "Utile aux hautes latitudes ; souvent combiné au GPS", "Civil ; service de recherche et sauvetage lié aux balises 406 MHz (fiche 29)", "Couverture mondiale ; messagerie courte intégrée, propre au BeiDou"],
    ], [1.0, 1.6, 1.6, 1.8, 2.0]),
          P("Ordres de grandeur arrondis, qui changent avec les lancements et les mises hors service : vérifie les chiffres du moment (états officiels de chaque système).", st_cap), Sp(2)]
    s += [H("Améliorer la précision : EGNOS et les systèmes SBAS"),
          P("Un système SBAS ajoute aux satellites de navigation quelques satellites <b>géostationnaires</b> qui diffusent des corrections et un indice de confiance sur la fréquence du GPS L1 (1575,42 MHz). En Europe, c'est <b>EGNOS</b> : la précision passe à environ 1 à 2 m, et l'intégrité du signal est contrôlée, ce qui permet aux avions les approches LPV (fiche 18). Le même principe existe ailleurs : WAAS (États-Unis), MSAS (Japon), GAGAN (Inde). Un récepteur grand public actuel les utilise tout seul, sans réglage.")]
    s += [Img("gps_orbits.png", width=FW * 0.5, max_h=80 * mm, caption="Altitudes à l'échelle : les quatre systèmes tournent entre 19 000 et 23 000 km, environ deux fois moins haut que l'orbite géostationnaire (fiche 42)."), Sp(2)]
    s += [H("Où sont les signaux"), Img("gps_freq.png", width=FW, max_h=58 * mm, caption="Bande L : au-dessus de la plage de la radio, mais dans celle d'une clé RTL-SDR (jusqu'à environ 1,7 GHz) avec une antenne active adaptée.")]
    s += [H("Un récepteur GNSS dans la pratique")]
    s += Bul([
        "<b>Modules</b> : de petits modules à puce u-blox (série NEO-6M à M10) ou équivalente donnent la position par une liaison série à 9600 bauds en phrases <b>NMEA</b>. Un module récent suit plusieurs constellations à la fois (GPS, GLONASS, Galileo, BeiDou), ce qui accélère la prise de position.",
        "<b>Antenne</b> : une petite antenne patch active (alimentée en 3 à 5 V par le module) posée à plat, avec une vue dégagée du ciel. Dans un bâtiment ou sous un arbre dense, la position se perd.",
        "<b>Démarrage</b> : « à froid » (aucune donnée en mémoire) la première position prend de 30 secondes à quelques minutes ; « à chaud » quelques secondes.",
        "<b>Heure</b> : le module sort aussi un top à la seconde (PPS), utilisé pour caler une horloge ou un ordinateur.",
    ])
    s += [Code("$GNGGA,092750.000,4807.038,N,01131.000,E,1,10,0.9,545.4,M,46.9,M,,*4A\n"
               "$GNRMC,092750.000,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6E\n"
               "(heure UTC 09:27:50 ; latitude 48°07,038 N ; longitude 11°31,000 E ; 10 satellites ; altitude 545,4 m)"),
          P("Exemple de phrases NMEA : GGA donne la position, l'altitude et le nombre de satellites ; RMC la position, la vitesse et la date. Le préfixe GN signale plusieurs constellations ; GP, GL et GA désignent le GPS, le GLONASS et Galileo seuls.", st_cap), Sp(2)]
    s += [H("Ce que le GNSS apporte aux autres fiches")]
    s += [Tab([
        ["Usage", "Rôle du GNSS", "Fiche"],
        ["Radiosondes", "La sonde se repère par GPS et envoie sa position : c'est ce qui permet de la suivre et de la retrouver.", "22"],
        ["Meshtastic, MeshCore", "Les nœuds partagent leur position sur la carte du réseau si un module GNSS est présent.", "24, 25"],
        ["APRS", "Une balise envoie sa position issue d'un GPS ; dans l'écran EDIT de l'application APRS de l'UV-K1, on saisit la position à la main.", "36"],
        ["Balises de détresse", "Les balises 406 MHz modernes joignent leur position GNSS au message ; Galileo en renvoie l'accusé.", "29"],
        ["Chasse à l'émetteur", "Position du récepteur et du point de mesure pour recouper une direction.", "45"],
        ["Radiosonde et GeoNav", "L'application GeoNav calcule azimut et distance à partir de ta position « maison ».", "K16"],
    ], [1.6, 5.2, 0.8])]
    s += [Note("Brouillage et leurre.", "Les signaux GNSS sont minuscules : un petit brouilleur suffit à les noyer, et un faux signal peut tromper un récepteur (leurre). Zones de conflit, ports et abords de sites sensibles en subissent régulièrement. "
                "En tant que récepteur, ne fais jamais confiance à une seule source pour la sécurité : compare avec une carte, une montre, une boussole. Il est illégal d'émettre sur ces fréquences.")]
    s += [Sp(3)] + NotesBox(3, "Notes personnelles (module utilisé, antenne, essais de position)")
    return s
