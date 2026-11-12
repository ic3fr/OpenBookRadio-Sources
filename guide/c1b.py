# -*- coding: utf-8 -*-
from lib import *


def body():
    s = []
    s += Fiche("k11", 9, "K11", "Antennes à fabriquer", "Huit plans : dipôle en V, verticale, J-pole, fil demi-onde, puis quatre antennes pour satellites", "plans calculés, à régler")
    s += [Note("Avant de commencer.",
               "Les longueurs viennent de la formule de la fiche 1 (λ = 299,79 / f en m, avec f en MHz) et du coefficient 0,95 pour un conducteur dans l'air. Elles sont <b>théoriques</b> : coupe 3 à 5 % trop long, puis raccourcis par petites étapes en regardant le ROS à l'analyseur (type nanoVNA) ou, sans appareil, en écoutant une balise ou un signal connu. Ces antennes servent à <b>écouter</b> ; pour émettre, il faut être radioamateur sur sa bande et avoir l'autorisation correspondante.")]
    s += [H("Quelle antenne choisir"), Tab([
        ["Plan", "Fréquence", "Pour écouter", "Difficulté"],
        ["1. Dipôle en V", "137 MHz", "Satellites météo 137 MHz (Meteor LRPT), VHF en général", "Facile"],
        ["2. Verticale λ/4", "VHF à UHF", "FM, aviation, ADS-B, PMR, sondes", "Facile"],
        ["3. J-pole", "137 à 162 MHz", "VHF marine, AIS, 2 m", "Moyenne"],
        ["4. Fil demi-onde (EFHW)", "HF 3 à 30 MHz", "80 / 40 / 20 / 15 / 10 m, radiodiffusion, radioamateurs", "Moyenne"],
        ["5. CJU (boucle + tige)", "~435 MHz", "Satellites UHF, à la main", "Moyenne"],
        ["6. IOio (EA4CYQ)", "145 et 435 MHz", "Satellites radioamateur FM, à la main", "Difficile"],
        ["7. SATCOM EA1HBX", "240 à 290 MHz", "Satellites UHF militaires (écoute seulement)", "Moyenne"],
        ["8. Turnstiles I6IBE et TarSat", "240 à 270 MHz", "Satellites UHF militaires, polarisation circulaire ; TarSat pliable pour le sac", "Difficile"],
    ], [2.6, 2.0, 4.6, 1.5])]
    s += [H("A. Antennes simples")]
    s += [H("1. Dipôle en V"), Img("ant_vdipole.png", width=FW * 1.0)]
    s += Bul([
        "Deux brins de λ/4 × 0,95, écartés de 120°, à l'horizontale, vue dégagée vers le ciel. Le point d'alimentation est au centre, sur un support isolant.",
        "Le coaxial arrive par le dessous. Fais 5 spires de Ø 15 cm à la sortie, pour couper les courants qui remontent sur le câble (choke).",
        "Pour une autre fréquence, prends la longueur des brins dans le tableau plus bas.",
    ])
    s += [H("2. Verticale quart d'onde (ground plane)"), Img("ant_gp.png", width=FW * 1.0)]
    s += Bul([
        "Un brin de λ/4 × 0,95 relié à l'âme d'une embase, quatre radiaux de même longueur que le brin (≈ λ/4) reliés à sa masse, inclinés à 45° vers le bas. L'antenne est <b>omnidirectionnelle</b>, de polarisation verticale, comme les fouets des radios portatives et des relais.",
        "Pour l'UV-K1, le brin seul se visse en SMA (le boîtier de la radio sert de plan de masse) ; avec les radiaux, place l'embase sur un mât ou un toit et relie-la à la radio par un coaxial court.",
        "Variante pour l'ADS-B (1090 MHz) : brin de 6,5 cm, radiaux de 7 cm, sur un morceau de circuit imprimé ou une plaque de métal.",
    ])
    s += [H("3. J-pole"), Img("ant_jpole.png", width=FW * 1.0)]
    s += Bul([
        "Un tube de 3λ/4 plié en J : le petit côté (stub λ/4) adapte l'impédance, le grand côté (λ/2) rayonne. Aucun radial, aucun balun : l'antenne se fixe en haut d'un mât, loin des masses métalliques.",
        "Le point de prise du câble se règle en le faisant glisser (3 à 6 cm du bas en VHF), à l'analyseur. Soude une fois le ROS minimal, puis protège la soudure (gaine thermo, silicone) et bouche le haut du tube.",
        "Gain de 2 à 3 dBi, polarisation verticale : adaptée à la marine, à l'AIS et aux relais.",
    ])
    s += [H("4. Fil demi-onde alimenté par le bout (EFHW)"), Img("ant_efhw.png", width=FW * 1.0)]
    s += Bul([
        "Un fil de λ/2 × 0,95 relié à un transformateur d'impédance 49:1 (unun) : le bout d'un fil demi-onde présente environ 2500 Ω, que l'unun ramène vers 50 Ω. Coupée pour le 40 m, elle fonctionne aussi sur 20 m, 15 m et 10 m (harmoniques). Coupée pour le 80 m vers 3,65 MHz, ses harmoniques tombent au-dessus des bandes 20 et 15 m : coupe-la vers 3,55 MHz, ou accepte un compromis.",
        "Un contrepoids de 2 à 3 m part de l'unun ; sinon, le coaxial sert de contrepoids, avec quelques ferrites près de l'unun. Tends le fil à 5 m de haut ou plus, en pente vers un arbre ou un mât.",
        "C'est la plus rapide à poser en HF : un fil, deux cordes. L'enroulement de l'unun est de 3 spires et 21 spires sur un tore FT240-43 pour descendre au 80 m (2 et 14 spires ne suffisent qu'à partir du 40 m) : calcul dans la fiche 44.",
    ])
    s += [H("B. Antennes pour satellites (UHF)"),
          P("Les satellites passent vite et changent de direction : une antenne directive demande de la suivre à la main. Les antennes de ce chapitre sont donc <b>légères</b>, à tenir en main ou à poser sur un trépied, et plusieurs ont une <b>polarisation circulaire</b> (turnstile), qui évite les évanouissements dus à la rotation du satellite. Les cotes viennent de plans d'amateurs redessinés pour ce guide, non construits ni essayés. Pour les fréquences et le contenu des liaisons, voir la fiche 34. <b>L'écoute est libre ; n'émets jamais</b> sur les satellites militaires.")]
    s += [H("5. Antenne « CJU » : boucle et tige"), Img("sat_cju.png", width=FW * 1.0)]
    s += Bul([
        "Une boucle rectangulaire de 232 × 107 mm et une tige de 336 mm, 50 mm en dessous, sur deux supports parallèles : très compacte, elle tient dans un sac.",
        "Plan italien d'auteur non précisé. La fréquence n'est pas donnée : les cotes correspondent à environ 435 MHz (boucle de périmètre ≈ λ, tige ≈ λ/2).",
        "Le plan d'origine ne précise pas de réglage : mesure le ROS avant d'utiliser l'antenne. Fil de Ø 2 mm, soudures étanches.",
    ])
    s += [H("6. Antenne « IOio » (EA4CYQ) : satellites FM en VHF et UHF"), Img("sat_ioio.png", width=FW * 1.0)]
    s += Bul([
        "Deux boucles rectangulaires, chacune avec sa tige réflectrice, sur un tube PVC de Ø 25 mm tenu à la main : une pour le 145 MHz, une pour le 435 MHz. Un duplexeur V/U réunit les deux sur un seul câble.",
        "Boucle VHF 705 × 324 mm (périmètre ≈ λ à 145 MHz), boucle UHF 238 × 108 mm (≈ λ à 435 MHz) : la fréquence est déduite des cotes. Plan daté du 31-10-2000.",
        "C'est la plus complexe du chapitre : colliers de cuivre, câble RG223 et duplexeur. Prévoir une demi-journée.",
    ])
    s += [H("7. Antenne SATCOM d'EA1HBX : deux dipôles croisés"), Img("sat_ea1hbx.png", width=FW * 1.0)]
    s += Bul([
        "Quatre plaques de cuivre ou d'aluminium de 25,4 × 3,81 cm forment deux dipôles croisés. Ils sont alimentés par deux tronçons de RG59 (75 Ω, vf 0,66) de 34,3 et 8,89 cm, dont les âmes et les tresses sont réunies sur le connecteur N.",
        "Bande indiquée : 240 à 290 MHz (satellites militaires UHF). Cotes reprises du plan ; elles ne sont pas recalculées, donc contrôle la différence de phase avant de t'y fier.",
    ])
    s += [H("8. Turnstile 255,55 MHz d'I6IBE"), Img("sat_i6ibe.png", width=FW * 1.0)]
    s += Bul([
        "Deux dipôles croisés de 58,5 cm (laiton Ø 2 mm sur un moyeu de circuit imprimé), avec deux réflecteurs de 62 cm en croix à 19,7 cm derrière, sur un boom en bois. Polarisation circulaire droite.",
        "Alimentation : deux câbles RG58 de 19,3 et 38,9 cm. La différence de 19,6 cm fait un quart d'onde dans le câble et décale les dipôles de 90°. Les quatre âmes sont soudées, puis deux câbles TV 75 Ω de 23,44 cm en parallèle ramènent vers le connecteur SO-239.",
        "Plan de I6IBE (Ivo Brugnera, 2009), prévu pour la réception et l'émission des satellites militaires UHF. Pour ce guide, il sert à écouter seulement.",
    ])
    s += [H("Longueurs à couper (coefficient 0,95)"), Tab([
        ["Bande / usage", "f (MHz)", "Dipôle V : chaque brin", "Verticale : brin ; radiaux", "J-pole : stub / radiateur / total", "Espacement J"],
        ["Satellites météo 137 MHz", "137,5", "51,8 cm", "51,8 cm ; 52 cm", "51,8 / 103,6 / 155 cm", "4,0 cm"],
        ["2 m / APRS", "145", "49,1 cm", "49,1 cm ; 49 cm", "49,1 / 98,2 / 147 cm", "3,8 cm"],
        ["VHF marine", "156,8", "45,4 cm", "45,4 cm ; 45 cm", "45,4 / 90,8 / 136 cm", "3,5 cm"],
        ["AIS", "162", "44,0 cm", "44,0 cm ; 44 cm", "44,0 / 87,9 / 132 cm", "3,4 cm"],
        ["70 cm / LPD433", "433", "16,4 cm", "16,4 cm ; 16 cm", "16,4 / 32,9 / 49 cm", "1,3 cm"],
        ["PMR446", "446,1", "16,0 cm", "16,0 cm ; 16 cm", "16,0 / 32,0 / 48 cm", "1,2 cm"],
        ["ADS-B", "1090", "6,5 cm", "6,5 cm ; 7 cm", "non conseillé", "-"],
    ], [2.0, 1.0, 1.8, 2.0, 2.5, 1.2]), Sp(2),
        Tab([
        ["EFHW (fil de λ/2)", "f (MHz)", "Longueur du fil", "Contrepoids", "Bandes utilisables"],
        ["80 m", "3,55", "40,1 m", "3 à 5 m", "80 m, 40 m (2e harmonique), 20 m, 15 m"],
        ["40 m", "7,1", "20,1 m", "2 à 3 m", "40 m, 20 m, 10 m"],
        ["20 m", "14,2", "10,0 m", "1,5 à 2 m", "20 m, 10 m"],
    ], [2.0, 1.0, 1.8, 1.6, 4.0]), Sp(2),
        P("Valeurs calculées pour des brins dans l'air, à vérifier à l'analyseur : un tube épais ou un fil isolé raccourcit la longueur de quelques pourcents. Ces plans sont des classiques de radioamateur calculés de mémoire : contrôle l'unun et le point de prise du J-pole sur un schéma fiable avant tout usage en émission.", st_cap)]
    s += [H("Autres antennes utiles : Yagi portative, QFH, discône"), Tab([
        ["Antenne", "Pour quoi faire", "Principe et taille", "À savoir"],
        ["Yagi portative 2 m / 70 cm", "Satellites radioamateur FM (écoute et émission avec indicatif), chasse à l'émetteur", "Une antenne directive de 3 éléments en 2 m et 7 en 70 cm sur un seul boom d'environ 1 m, tenue à la main (type « Arrow »). Gain d'environ 7 à 10 dBi", "Se pointe vers le satellite en suivant sa course (application de suivi). Le Doppler demande de corriger la fréquence pendant le passage : ±3 kHz en 2 m, ±10 kHz en 70 cm environ"],
        ["QFH (hélice quadrifilaire)", "Satellites météo 137 MHz (Meteor LRPT ; l'APT des NOAA est arrêté), qui émettent en polarisation circulaire", "Deux boucles hélicoïdales croisées de tailles différentes, de l'ordre de 50 à 60 cm de haut en 137 MHz. Diagramme en dôme vers le haut", "Aucune poursuite nécessaire : on la fixe verticalement, dégagée. Plus sensible que le dipôle en V vers le zénith. Plan à suivre à la lettre (tube PVC et fil de cuivre)"],
        ["Discône", "Écoute large bande 25 à 1300 MHz : aviation, marine, PMR, urgences", "Un disque au-dessus d'un cône. Pour une fréquence basse f en MHz : génératrice du cône ≈ 71 / f en mètres, diamètre du disque ≈ 0,7 fois cette longueur", "Polarisation verticale, gain faible, mais un seul fil pour tout écouter. Pour 108 MHz, cône de 66 cm et disque de 46 cm. Raccord SO-239 ou N, 50 Ω"],
    ], [1.3, 1.8, 2.7, 2.2]), Sp(2),
        P("Dimensions indicatives : une Yagi ou une QFH se règle au millimètre. Fie-toi à un plan publié et vérifie le résultat à l'analyseur.", st_cap)]
    s += [H("Matériel et sécurité")]
    s += Bul([
        "<b>Fournitures</b> : coaxial 50 Ω (RG58 ou mieux RG213 au-delà de 10 m), embase SMA / BNC / SO-239, fil de cuivre de 2 mm, gaine thermo, colliers inox, ferrites, tube PVC pour le mât.",
        "<b>Soudure</b> : brin sur l'âme, radiaux sur la masse de l'embase ; protège ensuite contre l'eau (vernis, silicone, gaine thermo).",
        "<b>Sécurité</b> : pose-les loin de toute ligne électrique, par temps calme et à deux. Un mât ou un fil qui touche une ligne peut être mortel. Une antenne extérieure demande une mise à la terre et un parafoudre.",
    ])
    return s
