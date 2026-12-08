# -*- coding: utf-8 -*-
from lib import *
from reportlab.platypus import CondPageBreak


def fm(x):
    s = f"{x:.2f} m" if x >= 1 else f"{x * 100:.1f} cm"
    return s.replace(".", ",")


def size_row(name, f):
    fs = (f"{f:.4f}".rstrip("0").rstrip(".")).replace(".", ",")
    return [name, fs, fm(300 / f), fm(142.5 / f), fm(71.25 / f)]


def story():
    s = []
    # ------------------------------------------------------------------ FICHE 1
    s += Fiche("1", 0, "1", "Ondes, propagation et antennes", "Principes, formules de calcul et tailles à utiliser", "valeurs de mémoire")
    s += [H("Du son à la lumière : la place des ondes radio"),
          Img("spectre_frise.png", caption="Frise des ondes, en échelle logarithmique (chaque graduation multiplie la fréquence par 10). Le son est une vibration de la matière : l'oreille entend de 20 Hz à 20 kHz. Les ondes radio, la lumière et les rayons X sont toutes des ondes électromagnétiques : seule une petite fenêtre est visible. Plus la fréquence monte, plus l'onde est courte (λ = 300 / f, en mètres et MHz).")]
    s += [H("Stations de référence dans le monde"),
          Img("antennes_monde_v2.png", caption="Principales stations qu'on peut écouter, avec leurs fréquences : signaux horaires (cercle : portée d'environ 1500 km pour les stations en ondes longues), VOLMET, radiofax, satellites météo géostationnaires, sites de lancement de radiosondes et les 18 balises du projet IBP, l'International Beacon Project de la NCDXF et de l'IARU (fiche 31 ; positions approximatives). "
              "Positions et fréquences de mémoire : à vérifier avant usage (CHU, BPC, RWM, VOLMET et radiofax non confirmés en ligne). Les stations de radiodiffusion ne sont pas représentées : leurs fréquences changent selon la saison.", max_h=96 * mm)]
    s += [CondPageBreak(130 * mm), H("Bandes radioamateur HF : les fréquences reconnues"),
          Img("frise_hf.png", max_h=118 * mm, caption="Seules les fréquences reconnues : centres d'activité du plan de bandes HF de l'IARU région 1 (2020) pour la CW QRP, la BLU QRP, la SSTV et l'urgence (14 300 et 21 360 kHz : centres mondiaux) ; fréquences par défaut de WSJT-X, les mêmes dans le monde entier, pour FT8, FT4 et WSPR ; balises du projet IBP (ncdxf.org). Fréquences du dial en USB : des centres d'activité, pas des canaux réservés (fiches 11, 30 et 31)."),
          H("Radiodiffusion et radioamateur : début et fin des bandes"),
          Img("frise_oc.png", max_h=70 * mm, caption="De 100 kHz à 30 MHz, en échelle logarithmique : bandes de radiodiffusion selon le Règlement des radiocommunications de l'UIT, bandes radioamateur selon l'IARU région 1 (fiches 11 et 12). Elles changent selon la région : vérifie le plan de ton pays.")]
    s += [PageBreak()]
    s += [H("Les ondes radio en bref")]
    s += Bul([
        "Une onde radio est une onde électromagnétique : un champ électrique et un champ magnétique qui se propagent ensemble, à la vitesse de la lumière, <b>c = 300 000 km/s</b> (299 792 km/s dans le vide).",
        "Fréquence <b>f</b> (en Hz : oscillations par seconde) et longueur d'onde <b>λ</b> (distance parcourue pendant une oscillation) sont liées par <b>λ = c / f</b>. Plus la fréquence monte, plus la longueur d'onde diminue, donc plus les antennes sont petites.",
        "<b>Polarisation</b> : direction du champ électrique, verticale ou horizontale selon l'antenne. Deux antennes de polarisations croisées perdent environ 20 dB. En VHF/UHF FM, la polarisation est verticale ; en SSB/CW de faible signal, horizontale.",
        "Une antenne émet et reçoit de la même manière (<b>réciprocité</b>) : une bonne antenne d'émission est aussi une bonne antenne d'écoute.",
    ])
    s += [H("Comment les ondes se propagent"), Img("p03_prop.png", caption="Schéma de principe : onde de sol, onde de ciel réfléchie par l'ionosphère, vue directe.")]
    s += Bul([
        "<b>Onde de sol</b> (sous ~3 MHz) : suit la courbure de la Terre, mieux au-dessus de la mer. De jour, la couche D absorbe les MF : seule l'onde de sol porte (quelques centaines de km). La nuit, la couche D disparaît et l'onde de ciel apporte des stations lointaines en PO.",
        "<b>Onde de ciel</b> (HF, 3 - 30 MHz) : l'ionosphère (couches E et F, ionisées par le Soleil) réfléchit l'onde. Un saut atteint 2000 à 4000 km, plusieurs sauts font le tour du monde. Entre la fin de l'onde de sol et le point de retour, on trouve la <b>zone de silence</b>.",
        "<b>MUF</b> (fréquence maximale utilisable) : au-dessus, l'onde traverse l'ionosphère. Elle monte avec l'activité solaire (cycle d'environ 11 ans) et de jour. Les bandes hautes (15, 12, 10 m) ne s'ouvrent que si elle est élevée ; les basses (80, 160 m) fonctionnent surtout la nuit.",
        "<b>Vue directe</b> (VHF, UHF et au-dessus) : l'onde ne suit pas la Terre. La portée est limitée à l'<b>horizon radio</b>, un peu au-delà de l'horizon optique à cause de la réfraction.",
        "<b>Propagations spéciales</b> : E sporadique (50 - 144 MHz, surtout l'été, 1000 à 2000 km), conduits troposphériques (inversion de température : quelques centaines de km en VHF/UHF), diffusion par météores (50 - 144 MHz), réflexion sur la Lune (EME), satellites. Au-dessus de 10 GHz, la pluie atténue fortement le signal.",
    ])
    s += [H("Lire la météo solaire et la ligne grise"), Tab([
        ["Repère", "Ce que c'est", "Comment l'utiliser"],
        ["SFI (flux solaire)", "Mesure à 10,7 cm de l'activité du Soleil, publiée chaque jour (NOAA SWPC)", "Autour de 70 : bandes hautes fermées. De 100 à 150 : 15 m et 12 m ouvrent. Au-dessus de 150 : 10 m souvent ouverte. Ordre de grandeur de mémoire"],
        ["Indice K (et A)", "Agitation du champ magnétique terrestre, de 0 à 9 (A est la moyenne du jour)", "K de 0 à 2 : calme, HF stable. K de 3 à 4 : agité. K de 5 ou plus : orage géomagnétique, HF dégradée, coupures aux hautes latitudes, aurores"],
        ["Éruptions (rayons X)", "Classes C, M, X (satellites GOES) ; échelle R de la NOAA : R1 = M1, R3 = X1", "R1 ou plus : HF basses coupées de jour, quelques minutes à une heure ; dès R3, toutes les bandes de jour. Bande muette d'un coup en journée : souvent une éruption, pas une panne"],
        ["Ligne grise", "Zone de transition jour-nuit autour de la Terre (le terminateur)", "Au lever et au coucher du Soleil, l'absorption de la couche D est faible alors que la F réfléchit encore : les liaisons longue distance sur 160 à 40 m sont à leur meilleur le long de cette ligne. Cartes en ligne de la ligne grise sur de nombreux sites radioamateur"],
    ], [1.3, 2.7, 4.0]), Sp(2),
        P("Sources courantes : bulletin du SWPC de la NOAA (SFI, K, rayons X et échelle R), sites de propagation radioamateur (affichage du SFI, de K et de la ligne grise). Les valeurs sont celles de la journée et changent en quelques heures.", st_cap)]
    s += [H("Ce que la propagation fait entendre"), Tab([
        ["Phénomène", "Ce qu'on entend et voit", "Quand et où", "Comment faire"],
        ["QRN : parasites d'orage", "Des claquements secs et des crépitements ; sur le waterfall, des traits horizontaux fins sur toute la largeur", "Surtout l'été, le soir et la nuit, sur les basses fréquences (PO, 160 à 40 m) ; un orage s'entend à plus de 1000 km",
         "Antenne de réception basse et directive (boucle), filtre étroit ; les cartes de foudre en ligne (Blitzortung) montrent d'où il vient"],
        ["QSB : fading", "Le signal monte et descend lentement (secondes à minutes)", "HF, au lever et au coucher du Soleil, et sur les longues distances", "Patience ; le Morse et les modes numériques avec correction d'erreurs résistent mieux que la voix"],
        ["Fading sélectif", "Des « trous » qui traversent la bande passante ; en AM, la porteuse disparaît et la voix devient métallique, déformée", "Ondes courtes et PO la nuit, quand deux chemins (deux sauts) se mélangent",
         "En AM, écouter en BLU sur une seule bande latérale (ECSS) ou avec la détection synchrone ; le DRM et l'OFDM le corrigent tout seuls (fiche 30)"],
        ["Échos de météores", "Des « pings » de quelques dixièmes de seconde, parfois des traînées de plusieurs secondes, sur une fréquence qu'on n'entend pas autrement", "Toute l'année, surtout tôt le matin et aux maximums des essaims (à un jour près, calendrier IMO) : Quadrantides 3-4/1, Lyrides 22/4, Êta Aquarides 6/5, Perséides 12-13/8, Orionides 21/10, Léonides 17/11, Géminides 14/12",
         "Écouter le radar français <b>GRAVES</b> sur 143,050 MHz, en USB sur 143,049 MHz : chaque météore donne un bip vers 1 kHz ; ou les liaisons MSK144 des radioamateurs (fiche 30)"],
        ["Propagation aurorale", "Les signaux VHF deviennent rauques, soufflés, comme chuchotés ; le Morse « bourdonne » (on le note « Au »)", "Lors des orages magnétiques (indice K de 5 ou plus), surtout dans le nord de l'Europe, sur 50 et 144 MHz",
         "Tourner l'antenne vers le nord ; la voix est à peine compréhensible, le Morse passe"],
        ["Écho de la Lune (EME)", "Un signal très faible qui revient environ 2,5 s après l'émission, déformé par le Doppler et la libration", "Quand la Lune est levée, surtout en 144, 432 et 1296 MHz",
         "Réservé aux grandes antennes et aux modes numériques très sensibles (JT65, Q65) ; on peut écouter les grosses stations avec une Yagi et un SDR"],
    ], [1.4, 2.4, 2.1, 2.1])]
    s += [H("Bandes et propagation dominante"), Tab([
        ["Bande (UIT)", "Fréquences", "Longueur d'onde", "Propagation dominante", "Portée typique"],
        ["LF", "30 - 300 kHz", "10 km - 1 km", "Onde de sol", "Plusieurs centaines à milliers de km"],
        ["MF", "300 kHz - 3 MHz", "1 km - 100 m", "Sol de jour, ciel la nuit", "~300 km de jour, très loin la nuit"],
        ["HF", "3 - 30 MHz", "100 m - 10 m", "Ciel (ionosphère)", "Régional à mondial, selon l'heure et le Soleil"],
        ["VHF", "30 - 300 MHz", "10 m - 1 m", "Vue directe ; Es, tropo", "Horizon radio ; exceptionnellement 1000 km et plus"],
        ["UHF", "300 MHz - 3 GHz", "1 m - 10 cm", "Vue directe ; tropo", "Horizon radio"],
        ["SHF", "3 - 30 GHz", "10 cm - 1 cm", "Vue directe stricte", "Liaisons point à point, satellites"],
    ], [1, 1.4, 1.4, 2, 2.6])]

    s += [H("Comment fonctionne une antenne"), Img("p04_antenne.png", caption="Dipôle demi-onde, verticale quart d'onde, Yagi.")]
    s += Bul([
        "Un courant alternatif dans un conducteur rayonne une onde. L'antenne est efficace quand elle est <b>résonante</b> : sa longueur électrique vaut un multiple impair de λ/4 (vu du point d'alimentation), le courant est alors maximal au point d'alimentation et l'impédance est purement résistive, donc peu d'énergie est renvoyée vers l'émetteur.",
        "<b>Dipôle demi-onde</b> : deux brins de λ/4, alimentés au centre. Impédance d'environ 73 Ω en espace libre (proche de 50 Ω en « V inversé »).",
        "<b>Verticale quart d'onde</b> : un brin de λ/4 au-dessus d'un plan de sol (ou de radiaux de λ/4). Le sol « reflète » l'autre moitié. Impédance d'environ 36 Ω avec des radiaux horizontaux, proche de 50 Ω avec des radiaux inclinés à 45°. Rayonne dans toutes les directions horizontales, avec un angle bas, utile pour le DX.",
        "<b>Gain</b> : une antenne n'ajoute pas de puissance, elle concentre le rayonnement. On l'exprime en dBi (par rapport à une source isotrope) ou en dBd (par rapport à un dipôle). +3 dB = puissance × 2 ; +6 dB = portée × 2 en espace libre.",
        "<b>Hauteur</b> : une antenne horizontale à plus de λ/2 du sol a un angle de départ bas (DX). Plus basse (λ/8 à λ/4), elle envoie l'énergie vers le haut : propagation NVIS régionale en 80 et 40 m (0 - 500 km).",
        "<b>Symétrique et asymétrique</b> : un dipôle est symétrique, un coaxial est asymétrique. Un <b>balun</b> (1:1 ou 4:1) évite que le courant remonte sur le câble (rayonnement parasite, bruit). Les antennes demi-onde alimentées par l'extrémité (EFHW) utilisent un <b>unun 49:1</b>.",
    ])
    s += [H("Formules de calcul"), Tab([
        ["Calcul", "Formule", "Exemple"],
        ["Longueur d'onde", "λ (m) = 300 / f (MHz)", "145 MHz : 300 / 145 = 2,07 m"],
        ["Dipôle demi-onde", "L (m) = 142,5 / f (MHz)", "7,1 MHz : 142,5 / 7,1 = 20,1 m (2 × 10,0 m)"],
        ["Verticale quart d'onde", "L (m) = 71,25 / f (MHz)", "145 MHz : 71,25 / 145 = 49 cm"],
        ["Verticale 5/8 d'onde", "L (m) = 178 / f (MHz) (avec 0,95)", "145 MHz : 178 / 145 = 1,23 m"],
        ["Boucle onde entière", "L (m) = 306 / f (MHz)", "14,2 MHz : 306 / 14,2 = 21,5 m de périmètre"],
        ["Câble demi-onde", "L (m) = 150 × VF / f (MHz)", "145 MHz, VF 0,66 : 150 × 0,66 / 145 = 68 cm"],
        ["Yagi (ordres de grandeur)", "Radiateur 0,47 λ ; réflecteur 0,49 λ ; directeurs 0,43 à 0,45 λ", "Espacement 0,15 à 0,25 λ"],
        ["Discône", "Génératrice du cône (m) = 71,25 / fmin (MHz)", "fmin 100 MHz : 71 cm"],
        ["Gain en dB", "G (dB) = 10 log (P2 / P1) ; dBi = dBd + 2,15", "× 10 en puissance : +10 dB"],
        ["Coefficient de réflexion", "Γ = (ZL - Z0) / (ZL + Z0)", "100 Ω sur 50 Ω : Γ = 1/3"],
        ["ROS (SWR)", "ROS = (1 + |Γ|) / (1 - |Γ|)", "Γ = 1/3 : ROS = 2,0"],
        ["Puissance réfléchie", "Préfléchie / P = Γ<super>2</super>", "ROS 2 : 11 % ; ROS 3 : 25 %"],
        ["PIRE / PAR", "PIRE (dBm) = P (dBm) - pertes câble (dB) + G (dBi) ; PAR = PIRE - 2,15 dB", "5 W, 1 dB de pertes, 2,15 dBi : 5 W × 0,79 × 1,64 = 6,5 W PIRE"],
        ["Horizon radio", "d (km) = 4,12 × (√h1 + √h2), h en mètres", "Avion à 10 000 m, sol à 10 m : 4,12 × (100 + 3,2) = 425 km"],
        ["Affaiblissement en espace libre", "A (dB) = 32,44 + 20 log f (MHz) + 20 log d (km)", "145 MHz, 100 km : 32,4 + 43,2 + 40 = 115,7 dB"],
        ["Bilan de liaison", "Preçue = Pémise + Ge + Gr - A - pertes", "Chaque dB de pertes coûte 1 dB de signal"],
        ["Gain d'une parabole", "G = 10 log (η (π D / λ)<super>2</super>), η ≈ 0,55", "D 0,6 m à 12 GHz : environ 35 dBi"],
    ], [1.5, 3, 3])]
    s += [Sp(3), P("<b>Facteur de vélocité (VF)</b> : coaxial plein 0,66 ; coaxial à diélectrique mousse 0,80 ; ligne bifilaire 0,90 à 0,95. Pour un brin de fil dans l'air, le coefficient 0,95 de « raccourcissement » est déjà inclus dans les longueurs 142,5 et 71,25 ci-dessus.")]

    s += [H("Tailles à utiliser (valeurs théoriques)")]
    items = [("160 m", 1.85), ("80 m", 3.65), ("40 m", 7.1), ("30 m", 10.12), ("20 m", 14.2), ("15 m", 21.2), ("10 m", 28.5),
             ("CB (canal 19)", 27.185), ("6 m", 50.15), ("ILS : localizer", 110), ("Détresse aviation", 121.5), ("Aviation (centre de bande)", 125),
             ("ACARS", 131.725), ("Satellites météo 137 MHz", 137.5), ("2 m / APRS", 145), ("VHF marine", 156.8), ("AIS", 162),
             ("ILS : glide (UHF)", 332), ("Radiosondes", 403), ("70 cm", 433), ("PMR446", 446), ("Capteurs 868 MHz", 868.3),
             ("ADS-B", 1090), ("23 cm", 1296)]
    rows = [["Bande / usage", "Fréquence (MHz)", "λ", "Dipôle λ/2", "Verticale λ/4"]] + [size_row(n, f) for n, f in sorted(items, key=lambda x: x[1])]
    s += [Tab(rows, [2.6, 1.6, 1.4, 1.4, 1.4]), Sp(3),
          P("<b>Tableau de référence unique.</b> Toutes les fiches de réception renvoient ici pour la taille de l'antenne : ne pas recalculer ailleurs. Longueurs en brins de fil dans l'air (coefficient 0,95 inclus) ; pour l'ILS, le dipôle est horizontal, avec deux brins égaux à la moitié de la longueur donnée. "
            "Pour les satellites météo à 137 MHz (Meteor LRPT), utilise un dipôle en V : deux brins d'environ 52 cm formant un angle de 120°, à l'horizontale. Mesure toujours : le mur, le mât et la hauteur décalent la résonance. Coupe 3 à 5 % long, puis raccourcis à l'analyseur.")]

    s += [H("Quelle antenne pour quoi ?"), Tab([
        ["Antenne", "Principe et taille", "Gain / impédance", "Usage"],
        ["Dipôle demi-onde", "2 brins de λ/4, alimentation au centre, horizontal ou en V inversé", "2,15 dBi, 50 à 73 Ω", "Base de toute antenne HF, bonne écoute en 40 et 80 m"],
        ["Verticale λ/4", "Brin vertical + 4 radiaux de λ/4 au minimum", "~0 dBi, 36 Ω", "DX, VHF/UHF FM, CB, antenne de voiture"],
        ["Fil long / aléatoire", "10 à 20 m de fil, avec un unun 9:1 ou un tuner", "Variable", "Écoute HF et OC multi-bandes, discrète"],
        ["EFHW (alimentée par le bout)", "Fil de λ/2 sur la bande basse, unun 49:1, multi-bande (harmoniques)", "~2 dBi, ~2500 Ω au point d'alimentation", "Portable, 80/40/20/15/10 m"],
        ["Boucle onde entière", "Périmètre de 306 / f (MHz)", "~3 dBi, 100 à 120 Ω", "Moins sensible au bruit, bonne en réception"],
        ["Yagi", "Radiateur + réflecteur + directeurs, boom de 0,5 à 3 λ", "3 él. : 7 dBi ; 5 él. : 10 dBi ; 10 él. : 13 dBi", "Directive : DX, satellites, VHF/UHF"],
        ["Discône / large bande", "Disque + cône, couvre ~25 à 1300 MHz", "0 à 2 dBi, vertical", "Scanner, écoute aviation, marine, PMR"],
        ["Collinéaire / 5/8 λ", "Plusieurs sections superposées ; 5/8 λ = 178 / f", "3 à 6 dBi", "Relais VHF/UHF, ADS-B, stations de base"],
        ["Boucle magnétique / active", "Petite boucle accordée, ou capteur court + amplificateur", "Rendement faible, bande étroite", "HF et LF dans un espace restreint, écoute"],
        ["Parabole", "Réflecteur + source au foyer", "30 à 40 dBi", "Satellites, micro-ondes"],
    ], [1.6, 3.2, 2.2, 2.6])]
    s += [H("Conseils pratiques")]
    s += Bul([
        "<b>Hauteur et dégagement</b> comptent plus que le gain : en VHF/UHF, chaque mètre de plus augmente l'horizon radio. Éloigne l'antenne des murs métalliques et des câbles.",
        "<b>Câble</b> : pertes en hausse avec la fréquence et la longueur (ordre de grandeur : RG58 ~15 dB / 100 m à 145 MHz, ~30 dB / 100 m à 435 MHz ; RG213 environ 2 fois moins). Garde le câble court en UHF.",
        "<b>ROS</b> : moins de 1,5 est très bon, 2 est acceptable. En réception, un ROS élevé révèle surtout un défaut (contact, longueur, câble).",
        "<b>Sécurité</b> : pas d'antenne près de lignes électriques ; mise à la terre et parafoudre en extérieur.",
        "<b>UV-K1</b> : le fouet d'origine est un compromis. Un quart d'onde accordé sur la bande écoutée (tableau ci-dessus) en SMA, ou une antenne extérieure, améliore nettement la réception.",
    ])

    # ------------------------------------------------------------------ FICHE 2
    s += [Sp(2), Note("Mesurer son antenne : le NanoVNA.", "Le <b>NanoVNA</b>, petit analyseur de réseau portable et peu cher, trace en quelques secondes la courbe d'adaptation d'une antenne : "
               "fréquence de résonance, ROS et impédance. On coupe, on mesure, on corrige. Calibrage, réglage d'une antenne, mesure d'un câble, d'un filtre ou d'un choke, "
               "abaque de Smith et précautions : <b>fiche 64</b>.")]
    s += [Sp(3), H("Encadré · Prévoir la propagation sans Internet"),
          P("Sans site de prévisions, quelques règles suffisent à choisir la bande. La couche F2 de l'ionosphère monte en fréquence avec le soleil : le jour, en été pour les distances moyennes, et en période de cycle solaire fort, les bandes hautes s'ouvrent ; la nuit et en hiver, seules les bandes basses passent. Le cycle 25 a culminé vers 2024 - 2025 : les bandes 10 et 12 m vont s'ouvrir de moins en moins souvent dans les années qui viennent.")]
    s += [Tab([
        ["Moment", "Moins de 500 km", "500 - 3000 km", "Plus de 3000 km"],
        ["Jour", "5 - 7 MHz (60 et 40 m)", "10 - 14 MHz (30 et 20 m)", "14 - 28 MHz (20 à 10 m), selon le cycle"],
        ["Nuit", "3 - 5 MHz (80 et 60 m)", "7 MHz (40 m)", "7 - 10 MHz (40 et 30 m)"],
        ["Lever et coucher du soleil", "comme la nuit", "7 - 10 MHz", "1,8 - 7 MHz le long de la ligne grise"],
    ], [1.7, 2.1, 2.1, 2.6]), Sp(2)]
    s += Bul([
        "<b>Écoute des témoins</b> : si tu entends des stations de radiodiffusion lointaines sur 15 ou 17 MHz, la bande des 20 m est probablement ouverte vers la même région ; si 6 et 7 MHz sont pleins de stations à 2000 km, c'est l'heure des bandes basses.",
        "<b>Balises</b> : les balises du projet IBP (fiche 31) passent sur 14,100 · 18,110 · 21,150 · 24,930 · 28,200 MHz, chacune 10 secondes toutes les 3 minutes : celles que tu entends disent où la bande va.",
        "<b>Indices par radio</b> : WWV (2,5 · 5 · 10 · 15 · 20 MHz) annonce chaque heure, à la 18e minute, le flux solaire et l'indice K (fiche 40). Un indice K de 5 ou plus annonce des bandes perturbées.",
        "<b>Courte distance (NVIS)</b> : une antenne basse et horizontale, à 0,1 - 0,25 longueur d'onde du sol, renvoie le signal presque à la verticale : 5 - 7 MHz le jour, 3 - 4 MHz la nuit, pour couvrir 0 - 400 km sans zone de silence.",
        "<b>Note tes écoutes</b> (heure, bande, région entendue) dans les notes de la fiche : au bout de quelques semaines, tu as ta propre prévision.",
    ])
    s += [P("Pour approfondir : la résonance d'un circuit et d'une antenne (fiche 53), les décibels et la puissance (fiche 52).", st_cap)]
    s += Fiche("2", 0, "2", "Réglages d'écoute", "Modes, bande passante, squelch, gain et branchement audio", "valeurs de mémoire")
    s += [H("Les réglages qui font la différence"), Tab([
        ["Réglage", "Repères habituels"],
        ["Modulation", "<b>FM</b> : marine, radioamateur VHF/UHF, PMR, radiosondes (FM étroite). <b>AM</b> : aviation civile et militaire, radiodiffusion, CB. <b>LSB / USB</b> : HF radioamateur et utilitaires (LSB sous 10 MHz, USB au-dessus), tous les modes numériques en USB. <b>CW</b> : Morse."],
        ["Bande passante", "SSB : 2,4 à 3 kHz. AM aviation : 8 à 10 kHz. FM étroite : 12,5 kHz ; FM large (radio FM) : environ 180 à 200 kHz. CW : 300 à 500 Hz. Plus étroite = moins de bruit, mais le signal peut être coupé."],
        ["Pas de fréquence", "12,5 ou 25 kHz en VHF/UHF ; 8,33 kHz sur certains canaux aviation (régler au pas le plus proche, 6,25 kHz) ; 9 kHz (Europe) ou 10 kHz pour les PO ; 5 kHz en ondes courtes."],
        ["S-mètre", "Mesure le niveau reçu en points S. Norme IARU : S9 = -73 dBm (50 µV sur 50 Ω) en HF, -93 dBm en VHF/UHF ; un point S = 6 dB ; au-dessus de S9, on compte en dB (S9 + 20 dB). Le S-mètre d'un portatif est souvent approximatif."],
        ["Squelch", "Coupe le bruit quand il n'y a pas de signal. Ouvert pour écouter un signal faible ou une salve numérique ; fermé pour une veille. Si un sous-ton CTCSS / DCS est programmé en réception, la radio reste muette pour les autres stations : désactive-le pour tout entendre (fiche 10)."],
        ["Gain et atténuation", "Trop de gain sature (fausses raies, signaux fantômes) ; trop peu cache les signaux faibles. Atténuer près d'un émetteur fort. Un filtre passe-bande ou coupe-bande aide dans les zones chargées (FM, DAB)."],
        ["Correction de dérive (ppm)", "Pour un SDR sans TCXO, à régler sur un signal connu. Indispensable pour les modes étroits (radiosondes, FT8)."],
    ], [1.3, 5.7])]
    s += [H("Quel mode pour quoi ?"), Tab([
        ["Je veux écouter...", "Mode et réglage", "Fiche"],
        ["Aviation (tours, approches)", "AM, 118 - 137 MHz, pas de 25 kHz (8,33 kHz sur les canaux récents), squelch bas", "14"],
        ["Marine VHF", "FM, 156 - 162 MHz, canal 16 en veille", "28"],
        ["Radioamateur HF", "USB / LSB, bande passante 2,4 kHz", "11"],
        ["Modes DATA (FT8, RTTY, SSTV...)", "USB, audio envoyé vers un décodeur sur PC ou smartphone", "30"],
        ["Avions en direct, bateaux, sondes, capteurs", "SDR avec le décodeur correspondant", "15, 19, 22, 23"],
    ], [3, 4.4, 1.4])]
    s += [H("Du récepteur au décodeur")]
    s += Bul([
        "<b>Câble audio</b> : sortie casque ou haut-parleur vers l'entrée ligne ou micro de l'ordinateur, avec un volume moyen. Un signal trop fort distord et fait échouer le décodage.",
        "<b>Par le micro</b> : en l'absence de câble, le micro du smartphone placé près du haut-parleur suffit pour les modes lents, dans une pièce calme.",
        "<b>Bruit local</b> : alimentations à découpage, chargeurs, écrans et LED rayonnent du bruit. Éloigner l'antenne et le récepteur, ajouter des ferrites sur les câbles.",
        "<b>Antenne</b> : la plus grande amélioration vient presque toujours de l'antenne, dehors et dégagée (fiche 1).",
        "<b>Matériel</b> : choix du récepteur et clé SDR : fiche 3 ; l'UV-K1, ses firmwares et ses puces : fiches K01 à K14.",
    ])
    s += [H("Dépannage rapide"), Tab([
        ["Symptôme", "Pistes"],
        ["Aucun son", "Squelch trop haut, mauvaise modulation, fréquence fausse d'un pas, antenne débranchée"],
        ["Son distordu ou saturé", "Gain ou volume trop haut, signal trop fort : atténuer, éloigner l'antenne de l'émetteur"],
        ["Voix étouffée ou déformée en SSB", "Mauvaise bande latérale (USB / LSB) ou réglage de fréquence décalé : accorder finement"],
        ["Bruit permanent", "Alimentation à découpage, chargeur, écran proche : éloigner, ajouter des ferrites, essayer sur batterie"],
        ["Rien ne se décode", "Niveau audio, bande latérale, fréquence de dial, horloge (pour FT8), correction de dérive du SDR. Ces causes sont plus fréquentes qu'un défaut du décodeur."],
        ["Signaux fantômes", "Surcharge du récepteur : réduire le gain, ajouter un filtre, changer d'emplacement"],
    ], [2, 5.4])]
    s += [CondPageBreak(55 * mm), H("Écouter avec le récepteur d'un autre : KiwiSDR et WebSDR")]
    s += Bul([
        "<b>Le principe</b> : des radioamateurs laissent un récepteur SDR branché sur Internet. Depuis un navigateur, tu choisis la fréquence, le mode (AM, BLU, CW, FM) et la largeur de filtre, et tu vois le waterfall : c'est leur antenne, pas la tienne.",
        "<b>KiwiSDR</b> : de 0 à 30 MHz, environ 845 récepteurs publics dont 413 en Europe (relevé de juillet 2026). Carte de tous les récepteurs : <b>rx.linkfanel.net</b> (liste officielle : kiwisdr.com/public). Chaque récepteur n'a que quelques places : la carte montre s'il est libre, occupé ou plein, et la séance peut être limitée dans le temps.",
        "<b>WebSDR</b> : même idée, souvent sur plusieurs bandes à la fois ; le plus connu est celui de l'université de Twente, aux Pays-Bas (websdr.org pour la liste).",
        "<b>À quoi ça sert</b> : savoir si une bande est ouverte (avec le SFI et l'indice K de la fiche 1) ; comparer avec ta réception : si un récepteur proche entend la station et pas toi, c'est ton antenne ou le bruit chez toi (« Bruit permanent » plus haut) ; écouter loin ; envoyer l'audio vers un décodeur sur l'ordinateur (fiche 50).",
        "<b>Choisir le récepteur</b> : loin de toi pour une station lointaine, près de toi pour une station proche bien propre.",
        "<b>Limite</b> : il faut Internet, et le réseau d'un autre. En cas de panne générale, il ne reste que ta propre installation : c'est elle qu'il faut préparer.",
    ])

    # ------------------------------------------------------------------ FICHE 3
    s += Fiche("3", 0, "3", "Matériel", "Choisir son récepteur : UV-K1 ou UV-K5 V3, module Si4732, ATS Mini, clé SDR", "valeurs usuelles")
    s += [Note("En bref.",
               "Le guide repose sur deux outils. L'<b>UV-K1</b> et l'<b>UV-K5 V3</b> (microcontrôleur PY32F071, puce radio BK4829) écoutent le VHF/UHF, et la HF avec le Si4732 quand le matériel et le firmware la gèrent. "
               "<b>Les modèles UV-K5 V1 et V2 ne sont pas compatibles</b> avec les firmwares de ce guide. "
               "Un firmware libre lui ajoute des applications, un analyseur de spectre et des outils de réglage. La <b>clé SDR</b> prend le relais pour tout ce qui se décode : ADS-B, ACARS, AIS, radiosondes, capteurs. "
               "Les fiches suivantes ne répètent pas ces bases : elles renvoient ici.")]
    s += [H("Choisir son récepteur"), Tab([
        ["Récepteur", "Ce qu'il écoute", "Limites"],
        ["UV-K1 (VHF/UHF)", "FM et AM sur la plage permise par le firmware : aviation, marine, radioamateur, PMR, balises", "Pas de décodage numérique intégré (hors applications overlay de Fusion) ; sensible aux signaux forts"],
        ["UV-K1 modifié avec module Si4732 (HF)", "0,15 à 30 MHz en AM, et en LSB/USB avec le correctif SSB : radiodiffusion, utilitaires, radioamateurs", "Sensibilité et filtres modestes ; sortie audio à envoyer vers un décodeur externe"],
        ["ATS Mini V4 (Si4732 + ESP32-S3)<br/>fiche DIY15", "Récepteur de poche prêt à l'emploi : FM 64 à 108 MHz, ondes longues, moyennes et courtes jusqu'à 30 MHz, en AM, LSB et USB, avec RDS ; écran couleur de 1,9 pouce et batterie de 800 mAh", "Pas de VHF/UHF aviation ni marine ; pas d'émission ; firmware libre à choisir (fiche DIY15)"],
        ["Clé RTL-SDR", "Environ 24 à 1700 MHz : ADS-B (1090 MHz), AIS, radiosondes, capteurs 433 / 868 MHz, ACARS, APRS, fax et satellites météo. La HF demande le mode « direct sampling » ou un convertisseur", "Bande instantanée d'environ 2 MHz ; la correction de dérive (ppm) compte, surtout vers 400 MHz"],
        ["SDR large bande (Airspy, SDRplay, HackRF...)", "Couverture plus large et bande instantanée plus grande : toute la bande radiosonde ou plusieurs canaux à la fois", "Plus cher, plus gourmand en ordinateur"],
    ], [1.6, 3.6, 2.6])]
    s += [Sp(3), H("La clé SDR : un récepteur piloté par un ordinateur"),
          P("Une <b>clé SDR</b> (radio logicielle) est un petit récepteur USB sans écran ni haut-parleur : elle numérise le spectre, et un logiciel sur ordinateur, smartphone ou Raspberry Pi fait le reste (affichage, démodulation, décodage). "
            "La clé la plus courante est la <b>RTL-SDR</b> (puce RTL2832U avec un tuner de type R820T2), vendue quelques dizaines d'euros. Chiffres de mémoire, à vérifier selon le modèle : couverture d'environ 24 à 1700 MHz, bande instantanée utile d'environ 2 MHz (le logiciel affiche donc une tranche du spectre à la fois), numérisation sur 8 bits."),
          Img("sdr_schema.png", width=FW * 0.92, max_h=48 * mm, caption="Chaîne de réception avec une clé SDR : l'antenne compte autant que la clé ; le même logiciel peut tourner sur un ordinateur ou sur un Raspberry Pi.")]
    s += Bul([
        "<b>Ordinateur</b> : SDR++ ou SDRangel pour écouter et voir le spectre, SatDump pour les satellites météo, plus les décodeurs des fiches 15 (ADS-B), 14 (ACARS), 16 (AIS), 18 (radiosondes), 19 (rtl_433).",
        "<b>Raspberry Pi</b> : une station qui tourne seule, par exemple un récepteur ADS-B ou rtl_433 relié au réseau ; compte quelques watts de consommation (fiche DIY16).",
        "<b>Antenne</b> : une clé livrée avec une petite antenne télescopique reçoit mal ; une antenne adaptée à la bande (fiches 1 et DIY01) change beaucoup plus le résultat que la clé.",
        "<b>HF</b> : la clé ne descend pas naturellement sous 24 MHz ; il faut le mode « direct sampling » (selon le modèle) ou un convertisseur, sensibilité réduite.",
        "<b>Précautions</b> : une rallonge USB éloigne la clé du bruit de l'ordinateur ; un filtre FM broadcast évite la saturation près d'un émetteur ; la clé chauffe, laisse-la respirer.",
    ])
    s += [H("Reconnaître et brancher le bon matériel"), Tab([
        ["Sujet", "Comment faire", "Pourquoi"],
        ["UV-K5 V3 ou ancienne version ?", "Regarde l'étiquette et la boîte : « V3 » doit y figurer. Au doute, UV Studio ou CHIRP-next (fiche 7) affichent le modèle détecté à la connexion. Ouvert, le microcontrôleur de la V3 est un PY32F071 (la V1 et la V2 ont un autre)", "Un firmware de ce guide sur une V1 ou une V2 peut rendre la radio inutilisable"],
        ["Clé RTL-SDR Blog V4", "Boîtier en aluminium, étiquette « V4 », tuner R828D, connecteur SMA femelle. Elle reçoit la HF directement (convertisseur intégré, environ 0,5 à 28,8 MHz) sans mode « direct sampling », et filtre la FM broadcast, la DAB et la bande AM", "La V3 a un tuner R820T2 et passe par le mode « direct sampling » pour la HF, avec de moins bons résultats. Utilise les pilotes du fabricant pour la V4 : les anciens logiciels peuvent mal la gérer"],
        ["SMA mâle ou femelle ?", "<b>Mâle</b> : une broche au centre, écrou à filetage intérieur. <b>Femelle</b> : un trou au centre, filetage extérieur. La clé RTL-SDR et la plupart des antennes de réception sont en SMA femelle", "Les portatifs Quansheng ont souvent le connecteur de la radio avec une broche centrale : l'antenne livrée est donc en femelle. Contrôle les deux côtés avant d'acheter un adaptateur"],
        ["RP-SMA", "Connecteur « inversé » (Wi-Fi) : en apparence identique mais le centre est à l'envers", "Ne se visse pas sur un SMA standard sans adaptateur"],
        ["Émettre dans une clé SDR", "Ne branche jamais une radio qui émet sur l'entrée de la clé SDR", "Quelques milliwatts suffisent à griller le tuner"],
    ], [1.6, 3.8, 2.6]), Sp(2)]
    s += [Sp(3), H("Encadré · Comment marche un récepteur, et d'où viennent les signaux fantômes"),
          P("Presque tous les récepteurs sont des <b>superhétérodynes</b> : un oscillateur local mélange le signal reçu pour le ramener sur une <b>fréquence intermédiaire</b> (FI) fixe, où il est filtré et amplifié avant la démodulation. Les clés SDR et les puces comme le BK4829 de l'UV-K1 ou le Si4732 utilisent une FI très basse, voire nulle, et font le reste en calcul. Ce mélange a des effets secondaires qui créent des signaux qui n'existent pas.")]
    s += [Tab([
        ["Fantôme", "D'où il vient", "Comment le reconnaître"],
        ["Fréquence image", "Une autre fréquence, à deux fois la FI de la vraie, tombe aussi sur la FI. Exemple : un poste FM à FI de 10,7 MHz réglé sur 100 MHz entend aussi ce qui se passe sur 121,4 MHz.", "Le signal bouge à l'envers quand tu changes l'accord, ou réapparaît à une distance fixe d'une station forte."],
        ["Intermodulation", "Deux signaux forts f1 et f2 se mélangent dans le récepteur saturé et créent 2 × f1 − f2 et 2 × f2 − f1. Classique près d'un émetteur FM ou d'un relais.", "Ajoute 10 dB d'atténuation : un vrai signal baisse de 10 dB, un produit d'intermodulation baisse d'environ 30 dB ou disparaît."],
        ["Raie interne (« birdie »)", "Les horloges du récepteur et de l'ordinateur et leurs harmoniques (par exemple les multiples de 28,8 MHz dans une clé RTL-SDR).", "Débranche l'antenne : le signal reste."],
        ["Surcharge", "Un signal très fort aveugle tout l'étage d'entrée : bruit et signaux partout.", "Baisse le gain ou mets l'atténuateur : tout redevient propre."],
    ], [1.6, 3.6, 2.8]), Sp(2)]
    s += Bul([
        "<b>Remèdes</b> : baisser le gain (LNA) avant tout, puis un atténuateur, un filtre coupe-bande FM 88 - 108 MHz devant la clé SDR, un filtre passe-bande pour la bande écoutée, et éloigner l'antenne des émetteurs puissants.",
        "<b>Réflexe</b> : un signal inattendu se vérifie toujours par ces trois tests (atténuation, accord, antenne débranchée) avant de le noter.",
    ])
    import importlib, cfw
    importlib.reload(cfw)
    s += cfw.story()
    s += Fiche("5", 0, "5", "Reconnaître un signal à l'oreille", "Du son entendu au service et à la fiche à consulter", "indices, pas certitudes")
    s += [H("Une méthode en quatre questions")]
    s += Bul([
        "<b>Sur quelle fréquence ?</b> La bande donne déjà le service : 118 - 137 MHz aviation, 156 - 162 MHz marine, 144 MHz radioamateur...",
        "<b>Dans quelle modulation le signal devient-il clair ?</b> Voix claire en AM ou FM : parole. Sifflements ou grésillements : données.",
        "<b>Combien de tons, et quel rythme ?</b> Un ton haché (CW), deux tons qui alternent (RTTY, NAVTEX, DSC), plusieurs tons à la suite (Selcall, FT8).",
        "<b>Quand et à quelle cadence ?</b> Salve unique après une voix, répétition toutes les secondes, cycle de 15 s, boucle continue...",
    ])
    s += [H("Ce que j'entends en VHF, UHF et au-delà"), Tab([
        ["Ce que j'entends", "De quoi s'agit-il ?", "Où ?", "Fiche"],
        ["Voix en boucle : « Information Alpha, vent... »", "ATIS aéronautique", "VHF 118 - 137 MHz, AM", "14"],
        ["Courte salve de « bzzz » toutes les quelques minutes", "ACARS, messages texte avions-sol", "VHF 131,5 à 131,9 MHz environ, AM", "16"],
        ["Quelques lettres en Morse, ton fixe, en boucle", "Identification d'un ILS ou d'une balise de navigation", "VHF 108 - 112 MHz (ILS), AM", "18"],
        ["Rien d'audible mais des impulsions au SDR", "ADS-B, positions des avions", "1090 MHz, SDR", "15"],
        ["Chuintement de données, deux canaux", "AIS, positions des navires", "161,975 et 162,025 MHz, FM", "19"],
        ["Courte rafale numérique à la fin d'une phrase", "ATIS des voies navigables", "Canal de travail marine, FM", "19"],
        ["Voix marine puis « bip-bip » aigu et rapide", "DSC, appel sélectif numérique", "156,525 MHz (canal 70), 2187,5 kHz", "20"],
        ["Deux tons rapides en continu", "NAVTEX, avis aux navigateurs", "518, 490, 4209,5 kHz", "20"],
        ["Données continues, signal étroit, sans silence", "Radiosonde", "400 - 406 MHz, FM étroite", "22"],
        ["Salve brève, sans voix, une à deux fois par minute", "Capteur sans fil (météo, sonde)", "433,92 et 868 MHz, SDR", "23"],
        ["Tonalité qui descend en balayage, répétée", "Radioralliement d'une balise de détresse", "121,5 et 243 MHz, AM", "29"],
        ["Sifflement en paquets de 1 à 2 secondes", "APRS, positions radioamateur", "144,800 MHz, FM", "36"],
    ], [3.2, 2.6, 2.6, 0.6])]
    s += [H("Sur la HF et en USB"), Tab([
        ["Ce que j'entends", "De quoi s'agit-il ?", "Où ?", "Fiche"],
        ["Ton fixe haché en points et traits", "CW, Morse", "Bandes radioamateurs, bas de bande", "51"],
        ["Deux tons qui alternent sans pause, gazouillis régulier", "RTTY", "HF, bandes amateurs et utilitaires", "33"],
        ["Séquence de tons par cycles de 15 s", "FT8", "Fréquences repères : fiche 11", "30"],
        ["Rafale de 4 à 6 petites notes en une demi-seconde", "Selcall CCIR", "VHF / HF, canaux de réseau", "34"],
        ["Grincement qui change de hauteur, plus d'une minute", "SSTV, images lentes", "14,230 MHz, 28,680 MHz...", "38"],
        ["Bruit de machine rythmé par ligne, tons bas et hauts", "Fax météo", "HF, stations météo", "39"],
    ], [3.2, 2.6, 2.6, 0.6])]
    s += [Sp(4), Note("Les fréquences repères et les fréquences d'urgence",
                      "sont regroupées une seule fois : détresse et urgences dans la fiche 28, bandes radioamateur dans la fiche 11. Pour classer automatiquement un signal à tons, l'application SigID (fiche 43) ; "
                      "pour relever la direction d'un émetteur, Sig Finder (fiche 45). Pour un signal inconnu, enregistre quelques secondes d'audio et regarde-les dans un spectrogramme : la forme dessinée aide à trancher (fiche 6)."),
          Sp(3), P("Ce tableau donne des indices, pas des certitudes : plusieurs services utilisent des sons voisins, et les fréquences varient selon les pays.", st_cap)]
    import cmodul, c25, cuvs, c27
    for _m in (cmodul, c25, cuvs, c27):
        importlib.reload(_m)
        s += _m.story()
    return s
