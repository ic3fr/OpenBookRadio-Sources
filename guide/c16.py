# -*- coding: utf-8 -*-
"""Chapitre 10 : fiche de présentation (DIY01), baluns (DIY02) puis une fiche par antenne (DIY03 à DIY10)."""
from lib import *
import cap

_items = cap.capture("c1b", "body")
_sec = cap.sections(_items)


def _sect(prefix):
    for k, v in _sec.items():
        if k.startswith(prefix):
            return k, v
    raise KeyError(prefix)


def _tabs(name_part):
    return [x[1] for x in _sec[""] if False]


# composants : (quantité / cote, remarque) par antenne
ANT = [
    ("DIY03", "1. ", "Antenne n° 1 : dipôle en V", "137 MHz · facile", [
        ["Brins rayonnants", "2 × 51,8 cm (λ/4 × 0,95)", "fil de cuivre Ø 2 mm ou tige d'aluminium, écartés de 120°"],
        ["Support central isolant", "1", "PVC, bois traité ou boîtier plastique ; point d'alimentation au centre"],
        ["Embase de connecteur", "1", "SO-239 ou BNC, âme sur un brin, masse sur l'autre"],
        ["Coaxial 50 Ω", "5 à 10 m", "RG58 ; 5 spires de Ø 15 cm à la sortie (choke)"],
        ["Mât ou tube", "1", "PVC, 1,5 à 2 m, vue dégagée vers le ciel"],
        ["Colliers, gaine thermo, silicone", "selon besoin", "protéger les soudures contre l'eau"],
    ]),
    ("DIY04", "2. ", "Antenne n° 2 : verticale quart d'onde", "VHF à UHF · facile", [
        ["Brin rayonnant", "1 × λ/4 × 0,95", "51,8 cm à 137 MHz ; 49,1 cm à 145 MHz ; 16,4 cm à 433 MHz"],
        ["Radiaux", "4 × λ/4", "fil de cuivre ou tige, inclinés à 45° vers le bas"],
        ["Embase de connecteur", "1", "SO-239, BNC ou SMA ; brin sur l'âme, radiaux sur la masse"],
        ["Coaxial 50 Ω", "court (1 à 5 m)", "RG58"],
        ["Mât, plaque ou toit métallique", "1", "supporte l'embase ; pour l'UV-K1 seul, le brin se visse en SMA"],
        ["Gaine thermo, silicone", "selon besoin", "protège les soudures"],
        ["ADS-B 1090 MHz (variante)", "brin 6,5 cm, radiaux 7 cm", "sur un morceau de circuit imprimé ou une plaque de métal"],
    ]),
    ("DIY05", "3. ", "Antenne n° 3 : J-pole", "137 à 162 MHz · moyenne", [
        ["Tube de cuivre (ou fil rigide)", "≈ 3λ/4 au total", "ex. à 145 MHz : stub 49,1 cm + radiateur 98,2 cm (total 147 cm)"],
        ["Raccords", "1 coude 180° (ou 2 × 90°) + 1 té", "cuivre à souder ; plie en J : petit côté λ/4, grand côté λ/2"],
        ["Bouchon", "1", "ferme le haut du tube"],
        ["Embase ou câble coaxial", "1", "SO-239, ou coaxial soudé directement ; point de prise à 3 à 6 cm du bas, à régler"],
        ["Mât en PVC et colliers", "1", "loin des masses métalliques"],
        ["Gaine thermo, silicone", "selon besoin", "protège la soudure du point de prise"],
        ["Analyseur d'antenne (nanoVNA)", "1, pour régler", "sans lui : écoute d'une balise ou d'un signal connu"],
    ]),
    ("DIY06", "4. ", "Antenne n° 4 : fil demi-onde (EFHW)", "HF 3 à 30 MHz · moyenne", [
        ["Fil rayonnant", "20,1 m pour le 40 m", "39,0 m pour le 80 m ; 10,0 m pour le 20 m ; fil de cuivre isolé"],
        ["Transformateur d'impédance (unun) 49:1", "1", "tore FT140-43 ou FT240-43 ; 3 spires / 21 spires pour le 80 m, 2 / 14 possibles à partir du 40 m (calcul : fiche 55)"],
        ["Boîtier étanche", "1", "abrite l'unun"],
        ["Embase de connecteur", "1", "SO-239 sur le boîtier"],
        ["Contrepoids", "2 à 3 m", "fil relié à la masse de l'unun ; ou ferrites sur le coaxial"],
        ["Isolateurs et corde", "2 + 2", "pour tendre le fil à 5 m de haut ou plus, en pente"],
        ["Coaxial 50 Ω", "selon la distance", "RG58 ; RG213 au-delà de 10 m"],
    ]),
    ("DIY07", "5. ", "Antenne n° 5 : « CJU » (boucle et tige)", "~435 MHz · moyenne", [
        ["Fil de cuivre Ø 2 mm", "boucle de 232 × 107 mm + tige de 336 mm", "périmètre de la boucle ≈ 678 mm"],
        ["Supports isolants parallèles", "2", "tige à 50 mm sous la boucle ; bois, PVC ou plastique rigide"],
        ["Connecteur", "1", "BNC, SMA ou SO-239 selon la radio"],
        ["Coaxial 50 Ω", "court", "RG58 ou plus fin et souple pour la main"],
        ["Poignée", "1", "tube PVC ou manche en bois"],
        ["Étain, gaine thermo", "selon besoin", "soudures étanches"],
    ]),
    ("DIY08", "6. ", "Antenne n° 6 : « IOio » (EA4CYQ)", "145 et 435 MHz · difficile", [
        ["Tube PVC Ø 25 mm", "1", "manche tenu à la main"],
        ["Boucle VHF + tige réflectrice", "boucle 705 × 324 mm", "fil ou tube de cuivre"],
        ["Boucle UHF + tige réflectrice", "boucle 238 × 108 mm", "fil ou tube de cuivre"],
        ["Colliers de cuivre", "selon plan", "fixation et contact des brins sur le tube"],
        ["Câble RG223", "selon plan", "double blindage ; une liaison par boucle"],
        ["Duplexeur V/U", "1", "réunit les deux bandes sur un seul câble"],
        ["Connecteurs", "2 à 3", "selon le duplexeur et le câble (N, BNC ou SMA)"],
    ]),
    ("DIY09", "7. ", "Antenne n° 7 : SATCOM d'EA1HBX", "240 à 290 MHz · moyenne", [
        ["Plaques de cuivre ou d'aluminium", "4 × 25,4 × 3,81 cm", "forment deux dipôles croisés"],
        ["Câble RG59 (75 Ω, vf 0,66)", "2 tronçons : 34,3 cm et 8,89 cm", "âmes et tresses réunies sur le connecteur"],
        ["Connecteur N", "1", "fixé sur le support"],
        ["Support isolant en croix", "1", "PVC ou bois, pour tenir les quatre plaques"],
        ["Visserie, étain, gaine thermo", "selon besoin", "cotes reprises du plan, non recalculées : contrôle la phase"],
    ]),
    ("DIY10", "8. ", "Antenne n° 8 : turnstiles I6IBE et TarSat", "240 à 270 MHz · difficile", [
        ["Brins en laiton Ø 2 mm", "2 dipôles de 58,5 cm", "croisés sur un moyeu de circuit imprimé"],
        ["Réflecteurs", "2 × 62 cm, en croix", "à 19,7 cm derrière les dipôles"],
        ["Boom en bois", "1", "porte les dipôles et les réflecteurs"],
        ["Câble RG58", "2 tronçons : 19,3 cm et 38,9 cm", "la différence de 19,6 cm = λ/4 dans le câble : déphasage de 90°"],
        ["Câble TV 75 Ω", "2 × 23,44 cm", "en parallèle, retour vers le connecteur"],
        ["Connecteur SO-239", "1", "sortie vers le coaxial 50 Ω"],
        ["Moyeu de circuit imprimé", "1", "supporte les soudures des quatre âmes"],
    ]),
]


def story():
    s = []
    # --- 42 : vue d'ensemble
    s += Fiche("diy01", 10, "DIY01", "Antennes à fabriquer : vue d'ensemble", "Choisir un plan, longueurs à couper, matériel et sécurité", "plans calculés, à régler")
    s += [x for x in _items_for_overview()]
    import c18, importlib
    importlib.reload(c18)
    s += c18.story()
    # --- 43 à 50
    for key, pref, title, sub, comps in ANT:
        k, v = _sect(pref)
        s += Fiche(key.lower(), 10, key, title, sub, "plan à régler")
        if key == "DIY07":
            s += _render(_sec["B. Antennes pour satellites (UHF)"])
        for it in v:
            if it[0] == "I":
                s += [Img(*it[1], **dict(it[2], max_h=88 * mm))]
            elif it[0] == "B":
                s += Bul(it[1])
        s += [H("Composants nécessaires" + (" (turnstile I6IBE)" if key == "DIY10" else "")),
              Tab([["Composant", "Quantité / cote", "Remarque"]] + comps, [2.7, 2.3, 3.0]), Sp(2),
              P("Liste établie d'après le plan : vérifie les références et les quantités avant d'acheter.", st_cap), Sp(2)]
        if key == "DIY10":
            import ctarsat
            s += ctarsat.story()
        s += NotesBox(5, "Notes personnelles (matériel utilisé, réglages, mesures de ROS)")
    return s


def _render(items):
    out = []
    for it in items:
        t = it[0]
        if t == "H":
            out.append(H(it[1]))
        elif t == "T":
            out.append(Tab(it[1], it[2]))
        elif t == "N":
            out.append(Note(it[1], it[2]))
        elif t == "P":
            out.append(P(it[1]) if it[2] is None else P(it[1], it[2]))
        elif t == "S":
            out.append(Sp(it[1]))
        elif t == "B":
            out += Bul(it[1])
        elif t == "C":
            out.append(Code(it[1]))
    return out


def _items_for_overview():
    out = []
    out += _render(_sec[""])
    out += _render([("H", "Quelle antenne choisir")] + _sec["Quelle antenne choisir"])
    for k in _sec:
        if k.startswith("Longueurs à couper") or k.startswith("Autres antennes") or k.startswith("Matériel et sécurité"):
            out += _render([("H", k)] + _sec[k])
    return out
