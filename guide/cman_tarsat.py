# -*- coding: utf-8 -*-
"""M05 : notice de construction de l'antenne TarSat STE 260/300 (Robin Couton, dit Bolo), traduite du russe en entier,
avec ses photos et rendus 3D (sauf le logo du clan et la photo d'un produit du commerce).
Le grand schéma coté de la page 2 (texte russe) est remplacé par les schémas redessinés de la fiche DIY10 ; son tableau est recopié."""
from lib import *
from reportlab.platypus import Table, TableStyle, KeepTogether

CH = 13
TRAD = ("Traduction française intégrale réalisée pour ce guide, fidèle au texte russe d'origine. En cas de doute, "
        "le texte d'origine fait foi.")


def I(n):
    return "man_tarsat_%02d.jpg" % n


def row(items, h=42 * mm):
    """Plusieurs images côte à côte, chacune avec sa légende : items = [(n, légende), ...]."""
    w = FW / len(items) - 2 * mm
    cells = [[[Img(I(n), width=w, max_h=h), Cap(c)] for n, c in items]]
    t = Table(cells, colWidths=[FW / len(items)] * len(items))
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "BOTTOM"), ("LEFTPADDING", (0, 0), (-1, -1), 1), ("RIGHTPADDING", (0, 0), (-1, -1), 1)]))
    return [t, Sp(2)]


def one(n, cap, w=0.7, h=70 * mm):
    return [Img(I(n), width=FW * w, max_h=h, caption=cap), Sp(2)]


def m05():
    s = Fiche("m05", CH, "M05", "Notice TarSat STE (Robin Couton)",
              "Notice complète de construction de l'antenne satcom pliable TarSat STE 260/300, traduite du russe",
              "notice traduite")
    s += [H("Cette notice"), Tab([["Point", "Détail"],
        ["Antenne", "TarSat STE 260/300 : antenne satellite de campagne, pliable, pour la bande UHF 240 à 315 MHz. Fiche du guide : DIY10 (résumé, cotes recalculées, schémas redessinés)."],
        ["Notice", "« Инструкция по изготовлению походной спутниковой антенны » (Instructions de fabrication d'une antenne satellite de campagne), 15 pages."],
        ["Auteurs", "Conception et construction : Robin Couton [Bolo, Berkout]. Modélisation 3D : sir Don Falcone, Leonid Kvatchev, Ilia Sobolev. Mise en page : Robin Couton. « Antenne développée pour les besoins de communication de terrain du clan Na'vi. »"],
        ["Images", "Photos et rendus 3D de la notice d'origine. Le schéma coté de la page 2 est redessiné en français ; le logo du clan n'est pas repris."],
        ["Traduction", TRAD]], [1.9, 6.1]), Sp(3),
        Note("Note du guide.", "L'auteur a conçu l'antenne pour émettre et recevoir sur les satellites. Ces satellites sont militaires : "
             "émettre dessus est interdit. Dans ce guide, l'antenne sert uniquement à <b>écouter</b> (fiches 34 et DIY10).")]
    s += one(0, "TarSat STE 260/300.", w=0.55, h=60 * mm)

    # ---------------------------------------------------------------- Introduction
    s += [H("Introduction")]
    s += one(3, "Deux TarSat en service sur le terrain.", w=0.6, h=55 * mm)
    s += [P("L'antenne de communication par satellite de la famille TarSat (Taronio Satellite, « le cavalier des satellites », "
            "traduit du na'vi et de l'anglais) est destinée au réseau de relais par satellite de la bande 240 à 315 MHz. "
            "Elle se distingue par son faible poids (250 à 300 g au plus), son faible encombrement une fois pliée, sa mise en "
            "service rapide, et elle assure un canal de communication garanti à toute distance tant que l'on voit, depuis la "
            "surface de la Terre, un satellite géostationnaire placé à 37 800 km d'altitude : c'est-à-dire, en pratique, d'un "
            "côté à l'autre de la planète. Sans trous ni zones mortes, à l'exception des régions polaires (aux environs "
            "immédiats des pôles, d'où l'on ne voit pas les satellites).")]
    s += [H("Schéma et dimensions des éléments de l'antenne")]
    s += [Img("sat_tarsat.png", width=FW, max_h=92 * mm), Sp(2), Img("sat_tarsat_alim.png", width=FW, max_h=58 * mm), Sp(2),
          P("Schémas redessinés pour ce guide d'après le schéma coté de la notice (page 2). Le tableau ci-dessous est celui de la notice.", st_cap), Sp(2)]
    s += [Tab([["Fréquence (MHz)", "L1*", "L2*", "L3*", "DV", "DR", "H", "d"],
               ["250", "240", "200", "400", "600", "631", "201", "470"],
               ["255", "235", "196", "392", "588", "619", "197", "461"],
               ["260", "231", "192", "384", "577", "607", "193", "452"],
               ["290", "207", "172", "345", "517", "544", "173", "405"],
               ["295", "203", "169", "339", "508", "535", "170", "399"],
               ["300", "200", "167", "333", "500", "526", "167", "392"],
               ["305", "197", "164", "328", "491", "517", "165", "385"],
               ["308", "195", "162", "324", "487", "512", "163", "382"]],
              [1.6, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9]), Sp(2),
          P("Toutes les cotes en mm. L1, L2, L3 : transformateur (L1 : deux câbles de 75 Ω, « transformateur de déphasage et "
            "d'adaptation » ; L2 et L3 : câbles de 50 Ω, L3 enroulé en boucle ; la flèche du schéma d'origine indique le sens de "
            "rotation de la phase). DV : longueur totale d'un dipôle ; DR : longueur totale du réflecteur ; H : distance du "
            "réflecteur aux dipôles ; d : cote des directeurs de l'option « Iolka » (directeurs de 385 mm environ, espacés de "
            "116, 120, 117, 130 et 117 mm, sur 600 mm de boom). "
            "<b>* Ces dimensions doivent être multipliées par Ky (coefficient de raccourcissement), propre à chaque type de "
            "câble : en moyenne de 0,8 à 0,6.</b>", st_cap),
          Note("Note du guide.", "Les valeurs du tableau correspondent déjà à λ/4 × 0,80 pour L1, λ/4 × 0,66 pour L2 et "
               "λ/2 × 0,66 pour L3 : ce sont des longueurs réelles pour un câble 75 Ω à mousse et du RG58. Avec d'autres câbles, "
               "recalcule-les (tableau de la fiche DIY10)."),
          P("Cotes des pièces, d'après les dessins de la notice : <b>pale</b> (vibrateur) de 41,5 mm de large et de longueur "
            "DV/2 − 17 mm, patte de fixation en T de 30 mm de large (partie centrale 15 mm, épaisseurs 4,0 et 7,0 mm), trou "
            "taraudé M2,5 ; <b>rayon du réflecteur</b> de longueur DR − 40 mm, Ø 2 à 3 mm, filetage M2/M3 sur 20 mm à un bout, "
            "gorge à 1,5 mm de l'autre bout.")]
    s += [P("Le schéma de l'antenne est celui d'une Yagi croisée classique, avec déphasage à droite et des vibrateurs larges bande. "
            "Le schéma électrique et les valeurs des éléments d'adaptation sont bien connus des amateurs de communication par "
            "relais de constellations de satellites géostationnaires."),
          P("Cette antenne est une solution mécanique pour la fabrication artisanale d'un problème assez complexe, qui demande au "
            "constructeur (puisqu'il s'agit d'une fabrication amateur et non industrielle) beaucoup d'attention, de patience, "
            "de soin et de temps. Bien sûr, si quelque chose de ce genre était fabriqué industriellement, le résultat serait plus "
            "simple, moins cher et sans doute plus fiable."),
          P("La TarSat STE est d'abord destinée aux conditions de campagne, y compris extrêmes, quand le poids et l'encombrement de "
            "l'équipement comptent vraiment, et que les autres moyens de communication disponibles ne peuvent pas émettre ni "
            "recevoir un signal « depuis le continent », ou que les conditions ne le permettent pas (par exemple, la liaison en "
            "ondes courtes dépend de la météo et de l'heure, et demande beaucoup de place pour les antennes des liaisons lointaines).")]
    s += one(4, "La TarSat STE sous le ciel étoilé.", w=0.55, h=55 * mm)
    s += [P("Cette antenne n'est ni un bricolage ni une tentative de copier le modèle militaire au rôle semblable, la Trivec Avant "
            "des armées de l'OTAN, même si la ressemblance extérieure existe. Techniquement, cette ressemblance n'est pas plus grande "
            "que celle d'une « Batmobile » faite maison avec un véhicule blindé de série : quatre roues aussi, un volant aussi, et "
            "elle roule aussi à l'essence, mais d'un côté on a un assemblage pour ainsi dire industriel fondé sur des techniques "
            "éprouvées et des pièces embouties, de l'autre le long et minutieux travail d'artisans avec les matériaux du bord. "
            "Elle ne peut donc pas atteindre la même réponse en fréquence ni la même répartition du ROS que la Trivec Avant, et lui "
            "est en général inférieure en efficacité. Mais elle gagne en poids et en rapidité de mise en service, et la pratique "
            "a montré qu'elle peut tout à fait assurer la liaison, même avec des émetteurs de faible puissance (4 W).")]
    s += [H("Caractéristiques de la TarSat STE 260/300"), Tab([["Caractéristique", "Valeur"],
        ["Fréquences de travail", "240 à 265 MHz (RX), 290 à 315 MHz (TX)"],
        ["Ouverture du rayonnement (largeur du lobe principal)", "70°, en pratique 30°"],
        ["Gain", "dépend de l'habileté du constructeur :) mais pas moins que celui d'une Yagi classique à 2 éléments"],
        ["Poids (sans câble)", "environ 300 g"],
        ["Encombrement pliée (transport)", "90 × 80 × 420 mm"],
        ["Encombrement dépliée (en service)", "600 × 595 × 420 mm (sans le trépied)"],
        ["Temps de mise en service (dépliage et branchement)", "à partir de 20 s"],
        ["Temps de repli", "à partir de 40 s"],
        ["Puissance maximale d'émission", "60 W"]], [3.6, 4.4]), Sp(3)]

    # ---------------------------------------------------------------- Matériel
    s += [H("Matériaux et outils pour la fabrication")]
    s += [P("<b>Outils.</b> Pour fabriquer l'ensemble de pliage du réflecteur, le mieux est une fraiseuse ; on peut s'en passer, "
            "mais il faudra alors d'autres matériaux.")]
    s += Bul(["Mini-perceuse (Dremel) avec un jeu de fraises ;", "limes aiguilles de profil triangulaire et rectangulaire ;",
              "pince coupante, cisaille ;", "couteau, ciseaux ;", "décapeur thermique pour la gaine thermorétractable ;",
              "fer à souder de 25 W ;", "taraud M2,5 ;", "filière M4 avec son porte-filière ;",
              "imprimante 3D (on peut aussi commander les pièces d'après les plans, fichiers *.stl)."])
    s += [P("<b>Consommables.</b>")]
    s += Bul(["Étain et flux à souder ;", "acide orthophosphorique (flux pour souder l'acier et les alliages) ;",
              "gaine thermorétractable Ø 3, Ø 5-6, Ø 8, Ø 12-15 ;",
              "tube polypropylène armé Ø 25 × 450 mm (boom) ;",
              "profilés de seuil en aluminium pour le bâtiment, 41 mm de large, 4 pièces de 280 mm (vibrateurs) ;",
              "tube aluminium Ø 8 mm (trépied intégré) ;", "tube aluminium Ø 6 mm (trépied intégré) ;",
              "tige d'acier Ø 4 × 80 mm ;", "nylon, polyamide et plastique en fil pour l'imprimante 3D ;",
              "rosace de protection de serrure (si l'on ne peut pas fraiser l'ensemble de pliage du réflecteur) ;",
              "fil multibrin souple isolé de 0,4 à 0,75 mm², 2 m (réflecteur) ;",
              "tôle d'aluminium de 4 mm, 100 × 200 mm (ensemble de pliage) ;",
              "barre d'aluminium Ø 10 mm ou carré de 5 × 5 mm (ensemble de pliage) ;",
              "câble HF de 50 Ω (par exemple RG-58, pour le déphaseur) ;",
              "câble HF de 75 Ω (pas plus de 5 mm d'épaisseur, pour le transformateur d'adaptation) ;",
              "connecteur HF, par exemple SO239 (mâle) ;",
              "lame de mètre ruban, ou ressort plat de 0,3 à 0,4 mm d'épaisseur (liaison avec les vibrateurs)."])
    s += [P("Achetés sur AliExpress (liens dans la notice d'origine) : insert fileté de trépied ; rayons du réflecteur, rayons M3 ; "
            "ressorts 1,2 × 6 × 25 mm (durs) ; ressorts 0,8 × 6 × 25 mm (souples) ; vis M4 × 35 ; vis M4 × 40 ; écrous M4 ; "
            "écrous M3 ; vis M2,5."),
          P("Et aussi : de la patience, de l'attention, et une montagne de temps :)")]

    # ---------------------------------------------------------------- Pièces mécaniques
    s += [H("Schéma des pièces mécaniques de l'antenne")]
    s += one(5, "Schéma d'implantation des ensembles et des pièces de l'antenne satellite TarSat STE (repères ci-dessous).", w=0.95, h=110 * mm)
    s += [Tab([["Repère", "Pièce", "Repère", "Pièce"],
        ["ГлВ", "<b>Tête</b>", "УЭ", "<b>Ensemble d'élévation</b>"],
        ["01", "Base de la tête", "13", "Collier"],
        ["02", "Couvercle de la tête", "14", "Corps de l'ensemble d'élévation"],
        ["03", "Boutons de verrouillage des vibrateurs", "15", "Molette de blocage (papillon) de l'élévation"],
        ["04", "Paliers lisses des vibrateurs", "16", "Pied principal du trépied"],
        ["05", "Vibrateurs (pales)", "17", "Pieds rabattables du trépied"],
        ["06", "Tube-boom", "УСШ", "<b>Ensemble de pliage du trépied</b>"],
        ["07", "Connecteur d'alimentation", "18", "Pince à pinces (collet)"],
        ["УСР", "<b>Ensemble de pliage du réflecteur</b>", "19", "Tige de pression"],
        ["08", "Rayons du réflecteur", "20", "Embout de pression"],
        ["09", "Bague-corps du réflecteur", "21", "Rotule de pression"],
        ["10", "Écrou du réflecteur", "22", "Corps de l'ensemble de pliage"],
        ["11", "Butée du réflecteur", "23", "Bouchons des pieds du trépied"],
        ["12", "Supports des rayons", "24", "Manchon de pression"]], [0.8, 3.2, 0.8, 3.2]), Sp(2)]
    s += [P("Ce schéma n'indique pas les ressorts (de pression des boutons et des pieds du trépied), les écrous, les vis, ni le "
            "manchon limiteur à l'intérieur des tubes de 8 mm des pieds, dans le corps de l'ensemble de pliage. Il figure sur le "
            "dessin ci-dessous, où cet ensemble est représenté transparent.")]
    s += one(32, "Ensemble de pliage du trépied intégré : corps transparent, pieds et pince à pinces.", w=0.6, h=60 * mm)

    # ---------------------------------------------------------------- Étape 1
    s += [H("Fabrication. Étape 1 : « Préparation »")]
    s += [P("La pièce de l'antenne la plus « difficile » à préparer et à réaliser est, aussi étrange que cela paraisse, le réflecteur "
            "avec son ensemble de pliage. Les opérations qui le concernent doivent donc être décrites en détail, en deux variantes "
            "(avec et sans fraisage), ainsi que l'opération assez laborieuse qui consiste à retirer les nervures de fixation des "
            "profilés de seuil, les futurs vibrateurs. Pendant ce temps, on peut commander sur Internet les consommables nécessaires "
            "(liens plus haut) et imprimer en 3D les pièces nécessaires (liste et lien vers le paquet de fichiers STL ci-dessous)."),
          Tab([["Archive", "Pièces"],
               ["Pièces de la « tête » : Head TarSat_STL.rar", "Base (1) ; couvercle variante 1 (1) ; couvercle variante 2 (2 pièces, 1 de chaque) ; bouton, nylon (4) ; paliers lisses des vibrateurs, nylon, polyamide (8)"],
               ["Pièces du « réflecteur », pour l'impression 3D : Reflector part.rar", "Butée et écrou (1 de chaque)"]], [3.4, 4.6]), Sp(2),
          P("Allons-y. Commençons par le réflecteur."),
          P("<b>Le réflecteur et son ensemble de pliage.</b> Il faut obtenir au final une bague métallique (ou du moins reliant "
            "électriquement les rayons) de 32 mm de diamètre intérieur, de 5 à 10 mm d'épaisseur et de 60 mm de diamètre "
            "extérieur, dans laquelle 8 rayons pivotent à charnière sur un angle de 90° par rapport à l'axe de la bague. La "
            "longueur totale des rayons, dépliés, doit être d'au moins 600 mm. On peut y arriver de deux façons. La première : "
            "la faire soi-même à partir d'une rosace de serrure, en y découpant des fentes et des trous pour les « rayons », "
            "puis en faisant à un bout de chaque rayon un petit anneau, plié à travers le trou. Et ainsi les 8, après quoi on "
            "coupe l'autre bout à la taille du réflecteur (photos) :")]
    s += row([(7, "Rosace de serrure, inox, 1,5 mm d'épaisseur."), (8, "On découpe un trou de Ø 32 mm à la mini-perceuse."), (9, "Résultat.")], h=40 * mm)
    s += one(10, "Déplié.", w=0.55, h=55 * mm)
    s += [P("La seconde façon : la fabriquer par fraisage. Cela dit, avec de la force et du temps, on peut aussi la découper à la "
            "main et à la mini-perceuse dans des tôles d'aluminium. Plans : Host reflector metall.rar."),
          P("Après la fabrication, il faudra évidemment un ajustage à la lime aiguille pour que les supports de rayons bougent "
            "librement. Puis on y visse les rayons par leur filetage, et on les coupe à la bonne longueur (on ne jette pas les "
            "chutes). On obtient au final cette pièce, ou une semblable :")]
    s += one(11, "Le réflecteur fraisé et son octogone.", w=0.55, h=55 * mm)
    s += row([(12, "Bagues fraisées et leurs rayons."), (13, "Il y en a 4 sur la photo, au cas où…")], h=40 * mm)
    s += [P("<i>Petite astuce. On peut se passer de l'impression 3D de « l'écrou » et de « la butée ». On les remplace par des "
            "raccords de tubes polypropylène de 25 mm, l'écrou et sa contre-pièce, mais il faudra aléser leurs trous intérieurs : "
            "pour la « butée », jusqu'à ce qu'elle entre en force sur le tube, et pour « l'écrou », pour qu'il coulisse librement. "
            "Au final, ils serreront par exemple l'ensemble fait d'une rosace de serrure sans autre amélioration, mais la "
            "construction sera plus lourde.</i>")]
    s += row([(14, "Écrou et butée sur le tube."), (15, "Rosace serrée par les raccords.")], h=34 * mm)
    s += [P("Ensuite, on « achève » le réflecteur. Il faut maintenant monter le tout sur le futur boom, pour l'instant le tube "
            "polypropylène de 25 mm. Mais pour cela il faut faire les pièces qui fixent le « parapluie » obtenu avec les rayons du "
            "réflecteur. Si l'ensemble est fait d'une rosace de serrure et que les pièces sont imprimées en 3D, il faudra ajouter "
            "à la pièce butée du réflecteur une petite bague d'étanchéité, de préférence en métal, qui plaquera les anneaux de la "
            "rosace contre elle si fort, une fois « l'écrou » vissé, que les rayons restent perpendiculaires au tube et ne bougent "
            "plus du tout. Si l'ensemble est fraisé, il n'y a rien de spécial à faire : on enfile simplement « l'écrou » et « la "
            "butée » sur le tube et on serre l'ensemble. On obtient le « parapluie » ouvert du réflecteur. On peut ajouter une "
            "protection en enfilant et en rétractant de la gaine thermo (3 mm) sur les rayons, de la couleur voulue (chez l'auteur, "
            "noire).")]
    s += row([(18, "Rayons gainés de noir."), (17, "Rayon du réflecteur : 270 mm, filetage M2/M3 sur 20 mm, gorge à 1,5 mm.")], h=36 * mm)
    s += [P("Il faudra ensuite y souder le contour extérieur en fil multibrin souple (chez l'auteur, à isolant noir) d'une section "
            "totale de 0,4 à 0,75 mm²."),
          P("Pour cela, il faut d'abord, au bout de chaque rayon, creuser à la mini-perceuse une petite gorge à 1 ou 2 mm de "
            "l'extrémité. Elle sert à ce que, plus tard, la soudure et le fil aient moins de chances de glisser du rayon. Une fois "
            "les gorges faites, il faut les étamer : c'est là qu'il faut l'acide orthophosphorique."),
          P("On soude ensuite le fil d'écran du réflecteur. À un bout du fil, on dénude et on étame un petit anneau, qu'on enfile "
            "sur l'un des rayons, le « premier », et on le soude dessus en direction du suivant. Ensuite, on peut faire de "
            "plusieurs façons. La plus simple, mais la plus fastidieuse, consiste à calculer (en se souvenant de la géométrie de "
            "l'école et des formules des triangles isocèles) la base d'un triangle de côtés 300 mm et d'angle au sommet "
            "360/8 = 45°, couper le fil avec une marge pour la soudure, y étamer de petits anneaux et les souder ensuite sur les "
            "rayons. Mais l'auteur n'a pas fait ainsi."),
          P("L'autre façon : sur le fil soudé à l'un des rayons, mesurer en tendant d'un bout de rayon à l'autre les endroits de "
            "soudure, où l'on dénude l'isolant, puis enrouler la partie nue sur le bout du rayon déjà étamé, et ainsi jusqu'au "
            "rayon de départ. Il faut s'arranger pour que tous les segments soient égaux et, déplié, un peu tendus. Cela donne au "
            "réflecteur une solidité suffisante."),
          P("Dans la façon la plus « avancée », on fait tout de même, mais au lieu d'enrouler le fil aux points de jonction avec les "
            "rayons, on y écarte les brins pour faire un passage, qu'on enfile sur le rayon."),
          P("Ensuite on soude le tout avec un flux ordinaire, et en cas de problème, encore à l'acide."),
          P("<b>Remarque importante !</b> Après la soudure, il faut absolument faire deux choses. La première : rincer "
            "soigneusement le flux des soudures, sinon, avec le temps, il réagit avec les métaux du conducteur et le ronge. Avec "
            "l'humidité des sorties sur le terrain, c'est encore plus vrai. La seconde : couvrir ces endroits de vernis ou de mastic, "
            "pour que l'humidité ne passe pas sous l'isolant du fil soudé."),
          P("On vérifie comment se replie le réflecteur ; on doit obtenir ceci :")]
    s += one(16, "Réflecteur replié. Si tout va bien, on peut en rester là pour le réflecteur et son ensemble.", w=0.45, h=48 * mm)

    s += [P("<b>Vibrateurs en profilés de seuil.</b>")]
    s += one(20, "Profilé de seuil.", w=0.4, h=36 * mm)
    s += [P("Les profilés conviennent en deux modèles. Ils sont vendus en 900 mm, il faut les couper en 4 morceaux de 240 mm "
            "(238 mm au final). Plus « avancé », pour une bande plus large (et plus solide), le « Kant laminé 40 mm 0,9 m chêne "
            "Bomont LP 06.900.4052 » (pour la version TarSat STE-300) : mais il a à l'intérieur des nervures profilées spéciales pour "
            "la fixation. Ce sont elles qu'il faut couper, presque à ras, en laissant environ 0,5 mm vers la future fixation "
            "dans la « tête ». Plus simple (pour la version TarSat STE-260) : sans nervures intérieures, mais plus plat et plus "
            "étroit."),
          P("Il faut ensuite y faire les découpes pour la fixation dans la « tête », pour obtenir la forme en T du dessin :")]
    s += row([(22, "Vibrateur TarSat STE-300 : 238 mm, 41,5 mm de large, patte en T de 30 mm (15 mm au centre), trou M2,5."), (19, "Les quatre vibrateurs en croix.")], h=30 * mm)
    s += [P("Il faut aussi faire le trou taraudé M2,5 selon le dessin, et, entre les épaulements de la fixation en T, en face du "
            "trou, réaliser à la lime aiguille une descente arrondie soignée, en supprimant l'angle de 90° laissé par la coupe. "
            "C'est nécessaire pour que, plus tard, quand on replie les vibrateurs, la lamelle de liaison en acier de mètre ruban ou "
            "de ressort ne se plie pas sur cet angle."),
          P("On peut tout de suite « finir » complètement les 4 pièces « vibrateur » : y visser un morceau (25 × 6 mm, rétréci vers le "
            "bout, sans trou) de cet acier à ressort ou de lame de mètre ruban, après l'avoir décapé et percé d'un trou pour la vis "
            "M2,5. Le bout fin s'étame pour la soudure, et sur le vibrateur on gratte la peinture ou le revêtement pour le contact "
            "sous la lamelle. La petite vis M2,5 se coupe à ras en dessous, après l'avoir bien serrée avec la lamelle. Sinon elle "
            "gênera le mécanisme de pliage et de verrouillage des vibrateurs (le bouton). Si l'on n'attend pas l'ajustage sous le "
            "bouton de verrouillage, on peut tout de suite les peindre de la couleur préférée, en protégeant de la peinture les "
            "endroits de contact et de soudure.")]
    s += [P("<b>Transformateur et déphaseur (le cœur de l'antenne).</b> Le dessin donné plus haut indique les longueurs des "
            "morceaux de câble et le câblage de la partie HF de l'antenne. Une remarque : les dimensions sont données sans le "
            "coefficient de raccourcissement des câbles, qui diffère pour chacun ; par exemple, pour le RG-58, il vaut 0,66. "
            "Mais en pratique, il faut ajouter encore quelques particularités.")]
    s += Bul(["Il faut protéger et renforcer soigneusement la soudure du transformateur d'adaptation sur le connecteur. C'est très "
              "important, car à l'assemblage final il y aura là des efforts mécaniques capables d'arracher la soudure et de rendre "
              "l'appareil inutilisable. Le renfort se fait non seulement par une bonne soudure, mais aussi en protégeant les "
              "soudures et tout ce « nœud » avec de la gaine thermo. Comme pour la soudure du réflecteur, il faut rincer les "
              "restes de flux.",
              "La jonction avec le déphaseur doit aussi être bien isolée et renforcée mécaniquement par de la gaine thermo, de "
              "préférence avec une couche de colle à l'intérieur.",
              "La boucle du déphaseur doit être plaquée contre les autres morceaux (sinon elle n'entrera pas dans le tube-boom), "
              "ce qui se fait aussi à la gaine thermo, mais de plus grand diamètre.",
              "Les sorties vers les vibrateurs : environ 2 à 4 cm, mais il faut tout de suite marquer les âmes, pour ne pas "
              "confondre celles qui sont déphasées (celle qui vient du morceau de câble en boucle) et celle qui ne l'est pas. "
              "L'auteur rétracte simplement un petit bout de gaine rouge en plus sur celle qui est déphasée. C'est nécessaire, car "
              "une fois le tout dans le tube, il sera impossible de savoir quelle sortie porte la « phase » et laquelle non, et "
              "c'est important."])
    s += one(21, "Vue d'ensemble du « cœur de l'antenne » terminé.", w=0.55, h=50 * mm)
    s += [P("L'étape préparatoire s'achève ici ; on passe à l'assemblage et à l'ajustage.")]

    # ---------------------------------------------------------------- Étape 2
    s += [H("Étape 2 : ajustage et assemblage")]
    s += [P("À cette étape, il faut que les pièces imprimées en 3D soient déjà disponibles. On a déjà traité la « butée » et "
            "« l'écrou » du réflecteur à l'étape de préparation. Le travail porte maintenant sur la « tête », la fixation du boom "
            "et le mécanisme d'appui, ou trépied."),
          P("<b>La « tête ».</b> On prend le tube polypropylène de 25 mm et on y emmanche la pièce imprimée de la tête (la pièce "
            "« base »). Il faudra peut-être ajuster l'un à l'autre, mais au final elle doit entrer en force. Le trou où entre le "
            "tube-boom a en haut un petit rebord d'arrêt : il faut enfoncer le tube jusqu'à lui. Si c'est réussi, on peut la "
            "retirer, l'enduire de colle pour plastique et la remettre, cette fois pour de bon.")]
    s += one(24, "Base de la tête.", w=0.45, h=45 * mm)
    s += [P("On assemble ensuite la mécanique intérieure. On commence par les boutons de verrouillage : on y met les ressorts "
            "(Ø 6 mm × 25 mm, fil de 0,7 à 0,8 mm), et on les place dans leurs logements, nervure d'arrêt vers le bas. L'autre bout "
            "du ressort doit s'appuyer directement sur le tube, par un trou prévu dans le corps de la « base ». On vérifie qu'ils "
            "s'enfoncent : en position la plus enfoncée, le bouton doit rentrer assez profondément dans la « base » pour qu'un "
            "vibrateur tourné le long du boom reste parallèle à celui-ci."),
          P("Sur les épaulements en T du vibrateur, on enfile de petits paliers lisses en forme de tonnelet (sur le dessin ci-dessous, "
            "ils sont blancs, les boutons orange), et on les place dans la « base ».")]
    s += row([(23, "Position des boutons et des paliers lisses des vibrateurs. Ressorts et vibrateurs non représentés."),
              (25, "« Base » de la tête assemblée, sans ressorts ni lamelles avec leurs vis.")], h=48 * mm)
    s += [P("On peut tout de suite fermer la « tête » avec son couvercle, vissé par 4 vis M4 × 35. Des logements pour les écrous M4 "
            "sont prévus dans la base : il faut les y placer avant. Une fois assemblée, on vérifie comment les vibrateurs se "
            "replient, en enfonçant d'abord les boutons. Si quelque chose ne va pas, si quelque part ça coince ou « ça ne passe pas », "
            "on démonte et on ajuste. Parfois les ressorts empêchent le bouton de s'enfoncer normalement : on peut alors retirer un "
            "peu de « matière » au tube, dans le trou du ressort. On ajuste aussi les surépaisseurs laissées par les nervures des "
            "vibrateurs-profilés, pour que, dépliés, les vibrateurs soient perpendiculaires au boom, sans jeu inutile."),
          P("Quand la mécanique fonctionne bien, on passe à l'opération la plus émouvante : on ajuste la longueur du boom, on fixe le "
            "connecteur, et on soude le « cœur » (les câbles avec le transformateur et le déphaseur) aux lamelles des vibrateurs."),
          P("La longueur du tube-boom se décide en introduisant le connecteur avec le « cœur » dans le boom, et en regardant de combien "
            "il faut raccourcir le tube pour pouvoir souder les sorties aux lamelles, mais en position « pliée ». On fait ainsi parce "
            "que, dans cette position, les sorties sont le plus tendues. Il faut choisir pour obtenir au final ceci :")]
    s += one(27, "Photo prise sur l'antenne terminée, qui a fait plus d'une sortie.", w=0.5, h=55 * mm)
    s += [P("Il faut aussi remarquer que les soudures des lamelles avec les sorties sont couvertes de gaine thermo. C'est fait pour "
            "assurer la solidité mécanique de la liaison et protéger la soudure elle-même d'une oxydation excessive."),
          P("Une fois les sorties soudées aux vibrateurs, considère que le « cœur » de l'antenne s'est mis à battre, et qu'elle a "
            "commencé à « vivre » :) Mais on est encore loin de la fin."),
          P("Comment fixer le connecteur dans le tube : solidement ! Il y a une difficulté : si quelque chose ne va pas avec la "
            "soudure des câbles du « cœur », ou si l'on n'a pas visé juste dans les dimensions et que l'antenne ne s'accorde pas "
            "comme il faut sur la bande, il faudra tout dessouder et démonter pour la reprendre. Il faut donc, tout en fixant "
            "solidement le connecteur, prévoir la possibilité de le démonter. La meilleure solution est de le visser dans un "
            "manchon-insert dans le tube, qu'on peut faire soit avec l'écrou du connecteur lui-même, soit avec le corps de la partie "
            "complémentaire (mâle), en le noyant dans le tube. Avec l'écrou, il faudra un renfort supplémentaire à la résine époxy. "
            "On peut aussi obtenir une bonne fixation démontable en perçant 2 trous perpendiculaires à l'axe du tube, de façon à "
            "« accrocher » le connecteur sans l'abîmer, de Ø 2,2 à 2,4 mm, dans lesquels on enfonce ensuite et on lime à ras des "
            "chutes de rayons du réflecteur. Pour démonter, il faudra les chasser et tirer le connecteur avec le « cœur »."),
          P("Le couvercle de la tête existe en 2 variantes. Dans la variante 1, il est plat, et il n'y a rien de plus à faire. Dans la "
            "variante 2, il est pyramidal, et on imprime avec lui une pièce supplémentaire qui ressemble à un bouchon creux en T. "
            "Cette modification permet plus tard de rallonger le boom avec des directeurs supplémentaires, pour réduire l'ouverture "
            "du lobe principal (augmenter le gain) et travailler sûrement à faible puissance. Si l'on a choisi la variante 2, il faut "
            "insérer dans ce bouchon en T un morceau de tube aluminium de 8 mm, le couper au ras de la pièce, puis percer vers le "
            "milieu un trou perpendiculaire, au centre et dans l'axe, de 2,3 à 2,5 mm. Ensuite, on y insère un ressort de 6 mm de "
            "diamètre, de préférence ferme (dur), et en le comprimant on enfonce dans le trou une goupille transversale (encore une "
            "chute des rayons du réflecteur). On coupe à ras les parties de la goupille qui dépassent, et on colle la pièce obtenue "
            "à l'intérieur du couvercle."),
          P("Si tout s'est bien passé, que les vibrateurs se replient et se déplient normalement, que rien ne coince, que les lamelles "
            "ne cassent pas et que tout sonne au testeur comme sur le schéma, on peut considérer que l'étape de la tête est terminée.")]

    s += [P("<b>Ensemble de fixation et d'élévation.</b> Il existe une variante « va-nu-pieds » de fixation du tube-boom : des clips "
            "de câble pour le bâtiment, de 25 mm. Mais elle n'est pas fiable sur le terrain, et comme le bras de levier de l'antenne "
            "est assez grand, le clip finit par la laisser échapper. On fait donc une fixation plus fiable, en 3 variantes. Le choix "
            "dépend des possibilités et des préférences de chacun, mais dans tous les cas il faudra une bague d'adaptation pour la "
            "fixation sur un trépied photo (bague 3/8\" vers 1/4\", modèle LS010, 8 mm, acier, 1,6 g)."),
          P("Commençons par la variante la plus simple : un simple collier, avec une inclinaison d'élévation préréglée de 20°, qui ne "
            "demande qu'une vis M5 et son écrou. Lien vers le fichier STL : yadi.sk/d/EfJ1TYJD7IIb6Q. Cette variante suppose une "
            "fixation sur un trépied photo, et rien d'autre. Son avantage est sa simplicité : à part y visser à la colle la bague "
            "d'adaptation, elle ne demande rien de plus pour être prête.")]
    s += one(28, "Deux versions de la 1re variante d'ensemble de fixation et d'élévation.", w=0.5, h=40 * mm)
    s += [P("La 2e variante permet de poser l'antenne non seulement sur un trépied photo, mais aussi sur son propre trépied, "
            "démontable. En effet, emporter un trépied photo en plus, c'est du poids, même faible, et de l'encombrement. En général, "
            "le trépied photo est aussi une affaire à part au moment de déployer l'antenne, car il se trouve ailleurs dans le "
            "paquetage, et il se déplie un peu plus longtemps qu'un trépied simple et intégré, comme celui de cette variante. "
            "La photo ci-dessous montre cette variante assemblée et dépliée en service."),
          P("Fichiers pour l'impression 3D (STL) : Tripod V2 complect.rar. Comme on le voit sur la photo, cette variante demande en "
            "plus des tubes aluminium de 8 mm ; la longueur des morceaux (il en faut 6 dans cette variante) se choisit selon la "
            "commodité de rangement dans l'étui avec l'antenne, en général 40 à 45 cm. Comment s'assemble l'ensemble n'est pas "
            "difficile à comprendre en regardant la photo, ou la vidéo de l'antenne elle-même (la vidéo montre justement cette "
            "variante d'ensemble de fixation et d'élévation) : youtu.be/zJf6NAx0lh0")]
    s += row([(30, "La 2e variante sur le terrain."), (29, "Le trépied de la 2e variante.")], h=48 * mm)
    s += [P("Mais cette variante a aussi un défaut. Il arrive souvent que l'angle préréglé ne suffise pas (c'est le cas sur la "
            "vidéo), et ce trépied ne se règle correctement qu'en l'écartant « en grand écart », un des pieds restant alors replié : "
            "on porte donc un tube pour rien. De plus, les pieds sont en quelque sorte séparés de l'antenne, ce qui est un peu "
            "gênant au montage et au rangement, même si c'est moins pénible qu'un trépied photo séparé. En outre, la légèreté du "
            "trépied et de l'antenne laisse le vent la renverser, et pour l'éviter il a fallu ajouter une fixation pour un filet de "
            "lest."),
          P("La 3e variante a été conçue pour supprimer ces défauts. C'est la plus avancée et la plus complexe. Elle comprend tout un "
            "ensemble de pièces variées à imprimer en 3D, demande son propre assemblage et son réglage, ainsi que deux ressorts de "
            "compression de Ø 6 × 60 × 0,3 à 0,5 mm. Elle se compose de l'ensemble d'élévation proprement dit, où l'on peut régler "
            "n'importe quel angle, jusqu'à la verticale vers le ciel, ou le visser sur un trépied photo, mais il faudra alors "
            "d'abord détacher le trépied intégré.")]
    s += row([(35, "Ensemble d'élévation de la 3e variante."), (33, "Trépied intégré de la 3e variante, détaché (déplié en position de service)."),
              (34, "3e variante en service, avec trépied intégré."), (31, "3e variante repliée pour le transport.")], h=40 * mm)
    s += [P("Archive des fichiers STL pour l'impression 3D : Tripod V3 TarSat_STL.rar. Au bout des tubes-pieds, on met des bouchons "
            "en matière caoutchouteuse (il en existe pour les imprimantes 3D). À l'intérieur des pieds rabattables se monte le "
            "mécanisme de pression : un manchon fixé à l'extrémité supérieure du tube de 8 mm, une tige métallique de 4 mm filetée "
            "M4 aux deux bouts, qui passe à travers lui, le ressort entre le manchon et l'embout, à l'intérieur du tube, l'embout "
            "lui-même, et la rotule dans laquelle on insère un écrou M4, mais déjà dans le corps de l'ensemble de pliage du trépied.")]
    s += one(32, "Ensemble de pliage du trépied intégré de la 3e variante, sous différents angles et avec le corps transparent : pied principal, "
             "corps de l'ensemble de pliage (22), rotule de pression (21), manchon de pression (24), tige de pression (19), embout (20), "
             "pied rabattable (17), ressort (25), pince à pinces (18).", w=0.6, h=60 * mm)
    s += [P("En haut du corps de l'ensemble de pliage du trépied se trouve une molette (en vert sur le dessin), qui serre la pince "
            "à pinces sur le pied « principal » de Ø 10 mm et fixe la hauteur de l'ensemble."),
          P("L'ensemble d'élévation, lui, s'assemble assez simplement : il faut 1 vis à tête hexagonale M6 × 45, un écrou M6 qui se place "
            "dans le collier qui entoure et tient le tube-boom de l'antenne, et 2 vis à tête Torx, qui serrent ce collier sur le "
            "tube-boom. Leurs écrous se placent dans des logements prévus dans le collier, comme pour les vis M4. Il faut aussi "
            "y insérer de l'intérieur le boulon M6. On le passe par la pièce verte (le corps), dans le trou central, et la molette "
            "papillon a un logement pour l'écrou M6. Comment tout s'assemble et fonctionne n'est pas difficile à deviner. Le corps "
            "(vert) a aussi une place pour visser la bague d'adaptation pour trépied photo."),
          P("Replié, sans l'antenne, les écrous et les vis, l'ensemble se présente ainsi :")]
    s += one(37, "Trépied de la 3e variante replié.", w=0.5, h=40 * mm)
    s += [P("La question de la tenue au vent est réglée par la position des pieds du trépied en position normale de service :")]
    s += row([(39, "Les pieds sont à faible angle du sol : on peut y poser n'importe quoi, des pierres à une partie du paquetage, sans masquer la zone utile de l'antenne."),
              (40, "Dans cette position, l'antenne regarde le zénith, et le trépied se fixe presque comme un trépied ordinaire à 3 points.")], h=55 * mm)

    # ---------------------------------------------------------------- Étape 3
    s += [H("Étape 3 : réglage")]
    s += [P("Quand l'antenne est assemblée et qu'on peut la poser normalement sur son trépied, dans un endroit dégagé, sans aucun "
            "obstacle à moins de 2 à 3 m, on passe au réglage."),
          P("On y branche un ROS-mètre (ou mieux, un analyseur d'antenne) et on regarde les fréquences de résonance. Selon ces données, "
            "soit on ne fait rien aux vibrateurs (on ne peut que les raccourcir, d'ailleurs, si la résonance est plus basse en "
            "fréquence qu'il ne faut), et au transformateur (là, il faut tout démonter et raccourcir en conséquence, ou souder des "
            "morceaux de câble 75 Ω plus longs). Mais en général, des réglages aussi lourds ne sont pas nécessaires. Il faut "
            "surtout trouver la position optimale du réflecteur. La pièce butée tient encore serrée sur le tube, mais n'est pas "
            "fixée. En la faisant glisser sur le tube, on cherche, par la résonance ou par le ROS minimal, la position optimale. "
            "Elle est en général d'environ 18 à 19 cm des vibrateurs. Une fois trouvée, on fixe cette butée à demeure, à la colle. "
            "Mais à ce moment, il faut veiller à ce que les encoches des rayons du réflecteur, en position repliée, tombent en face "
            "sur la butée du réflecteur et sur la tête. Ainsi, au repli, les rayons s'y logeront et s'y tiendront nettement."),
          P("Si tout a réussi, l'antenne est prête. On peut l'embarquer, partir dans la pampa avec la radio, et vérifier son "
            "fonctionnement sur les canaux satellites.")]
    s += row([(38, "Vibrateurs repliés vers le bas, réflecteur fermé."), (41, "L'antenne repliée et en service, sous plusieurs angles.")], h=50 * mm)

    # ---------------------------------------------------------------- Éléments supplémentaires
    s += [H("Les éléments supplémentaires")]
    s += [P("Dans la tête de l'antenne modèle TarSat STE-300, il y a un port pour monter des éléments directeurs supplémentaires, la "
            "« Iolka » (« le sapin »), qui permettent d'obtenir un diagramme de rayonnement plus directif. Cela permet de travailler "
            "avec des satellites avec une puissance plus faible (1 W), en économisant les batteries, mais demande de viser plus "
            "précisément le satellite, en azimut comme en élévation."),
          P("La « Iolka » se compose de deux parties qui s'assemblent, avec respectivement 2 et 3 niveaux de directeurs.")]
    s += one(42, "Les deux parties de la « Iolka ».", w=0.75, h=55 * mm)
    s += [P("Les dimensions des directeurs et la longueur totale du boom depuis les vibrateurs sont indiquées sur le schéma du début "
            "du document. Les parties s'assemblent entre elles et avec la tête de la TarSat STE-300 par un connecteur rapide :")]
    s += row([(43, "Connecteur rapide."), (44, "Fixation des directeurs.")], h=48 * mm)
    s += [P("Pour le transport, les directeurs de la « Iolka » se replient le long du boom, et la longueur totale des pièces repliées "
            "est un peu inférieure à celle de l'antenne repliée, ce qui permet de les porter dans le même étui, en augmentant à "
            "peine l'encombrement total (épaisseur et largeur) de l'ensemble."),
          P("Le détail, les plans, les fichiers STL et les instructions de fabrication et d'assemblage de la « Iolka » font l'objet "
            "d'un document séparé.")]
    s += one(45, "TarSat STE-300 avec la « Iolka ».", w=0.6, h=55 * mm)
    return s
