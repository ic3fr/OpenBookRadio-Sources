# -*- coding: utf-8 -*-
"""Fiche DIY18 (essai) : paddle CW à fabriquer, USB-C ou jack."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("diy18", 10, "DIY18", "Paddle CW à fabriquer",
               "Adaptateur USB-C vers jack pour l'app CW USB, paddles à construire et montage par la prise micro",
               "schémas redessinés, à valider")
    s += [Note("En bref.",
               "L'application <b>CW USB</b> (fiche K20) lit un manipulateur <b>passif</b> branché sur le port USB-C de la radio : deux contacts et une masse, rien d'autre. "
               "La documentation de l'application ne donne que le tableau de câblage, <b>pas de plans mécaniques</b> : les modèles A à D viennent de projets publiés par des radioamateurs (sources en fin de fiche), le modèle E est dessiné pour ce guide, et tous les schémas sont redessinés. "
               "Un paddle sert aussi sur tout autre matériel qui attend un jack 3,5 mm stéréo (pointe = point, bague = trait, manchon = commun). Pour une radio sans cette application, le modèle E (section 3) envoie une tonalité par la prise microphone.")]

    s += [Sp(3), H("1. Câblage de l'adaptateur USB-C vers jack 3,5 mm")]
    s += [Img("paddle_cablage.png", width=FW, max_h=66 * mm,
              caption="Schéma redessiné d'après le tableau de la documentation de l'application. Les contacts se ferment sur la masse : l'application fournit elle-même les résistances de rappel.")]
    s += [Tab([
        ["Ligne USB-C", "Jack 3,5 mm", "Fonction"],
        ["D+", "pointe", "point (dit) ; en mode STRAIGHT, le manipulateur droit"],
        ["D−", "bague", "trait (dah)"],
        ["GND", "manchon", "commun"],
        ["VBUS, CC, blindage", "non connectés", "à isoler"],
    ], [2.2, 1.6, 4.2])]
    s += [Sp(2)] + Bul([
        "<b>Fiche USB-C</b> : une fiche mâle sur petite carte à plots, ou un connecteur USB-C « USB 2.0 » dont D+, D− et GND sont accessibles. Le montage fonctionne dans les deux sens de branchement.",
        "<b>Fiche jack</b> : stéréo pour un paddle. Une fiche mono ne convient qu'en mode STRAIGHT : en mode PADDLE elle court-circuite la bague en permanence.",
        "<b>Danger</b> : adaptateur passif uniquement. Ne le branche jamais sur un chargeur, un ordinateur ou un accessoire USB alimenté : un hôte USB peut piloter D+ et D−, qui sont ici des entrées.",
        "Dans l'application : touche 7 pour choisir le port USB, touche 1 pour STRAIGHT ou PADDLE. Pendant que USB est choisi, l'horloge USB de la radio est coupée : plus de liaison avec l'ordinateur jusqu'à la sortie de l'application.",
        "L'armement demande de tenir le contact D+ fermé 5 secondes puis de relâcher tous les contacts. Après l'armement, l'application émet dès qu'un contact se ferme.",
    ])
    s += [Note("Prise microphone ou ports latéraux : ce que la documentation ne dit pas.",
               "La documentation décrit les touches latérales SIDE1 et SIDE2 comme un port possible (touche 7), mais ne décrit aucun câblage d'une prise jack ou de la prise microphone de la radio. Le seul chemin documenté pour un manipulateur externe est le <b>USB-C</b>. "
               "Pour passer par la prise microphone sans l'application, utilise le modèle E (section 3) : il produit lui-même la tonalité.")]

    s += [CondPageBreak(60 * mm), H("2. Quel modèle choisir ?")]
    s += [Tab([
        ["Modèle", "Difficulté", "Outils", "Convient pour", "Source"],
        ["A. Circuit imprimé", "moyenne", "scie à métaux, perceuse, fer à souder", "paddle (PADDLE)", "Giangrandi"],
        ["B. Laiton et chêne", "moyenne", "scie, perceuse, taraud 4-40, lime", "paddle (PADDLE)", "WK8G/2"],
        ["C. Imprimé 3D magnétique", "facile avec imprimante", "imprimante 3D, tournevis", "paddle (PADDLE)", "EA7HVO"],
        ["D. Lames de relais", "très facile", "fer à souder, colle", "manipulateur droit (STRAIGHT)", "PY2OHH"],
        ["E. Tonalité par la prise micro", "facile", "fer à souder", "toute radio à prise micro, sans application", "schéma de ce guide"],
    ], [2.2, 1.6, 2.7, 2.0, 1.3])]

    s += [H("Modèle A : paddle en circuit imprimé")]
    s += [Img("paddle_pcb.png", width=FW, max_h=64 * mm,
              caption="Schéma simplifié, d'après le projet de Iacopo Giangrandi. Les cotes de la plaque et des palettes ne sont données que sur ses dessins : consulte la page d'origine avant de découper.")]
    s += [Tab([
        ["Pièce", "Qté", "Valeur / type", "Remarque"],
        ["Palettes", "2", "circuit imprimé simple face FR-4, 1,6 mm", "Le cuivre sert à souder l'écrou en laiton ; presque pas de gravure"],
        ["Écrou ou insert", "2", "laiton M3", "Soudé côté cuivre de chaque palette"],
        ["Vis de contact", "2", "inox M3 × 14 mm, pointe conique (DIN 914)", "Un écrou M3 de blocage du côté extérieur"],
        ["Entretoise de contact", "1", "laiton nickelé hexagonal M3 × 20 mm", "Fixée sur la base : c'est le commun"],
        ["Bloc d'écartement", "1", "POM (polyacétal) + 6 vis M3 × 6 mm + inserts M3", "Porte les deux palettes"],
        ["Liaison électrique", "2", "ruban de cuivre adhésif, plié en L", "Du papier d'aluminium convient aussi"],
        ["Base", "1", "circuit imprimé FR-4, gravé pour la prise jack stéréo", "Plaque lestée en POM de 16 mm (aluminium ou bois dur possibles)"],
    ], [2.0, 0.6, 3.4, 3.0])]
    s += Bul([
        "Dimensions de l'ensemble : 50 × 125 × 40 mm, 188 g. Jeu entre contacts : 0,5 à 0,7 mm, réglable avec les vis coniques.",
        "Découpe à la scie à métaux, perçage en acier rapide, finition à la lime. Il n'y a ni ressort, ni roulement, ni axe : c'est l'élasticité du circuit imprimé qui fait le travail.",
        "Câblage : palette de gauche à la pointe, palette de droite à la bague ; entretoise au manchon. Un gaucher inverse les deux bandes de cuivre.",
    ])

    s += [CondPageBreak(95 * mm), H("Modèle B : laiton et chêne, pour environ 5 dollars")]
    s += [Img("paddle_laiton.png", width=FW, max_h=60 * mm,
              caption="Schéma simplifié, d'après le paddle de Jim Nestor, WK8G/2 (NJQRP). L'auteur précise que ses dimensions sont approximatives et que son article n'est pas un guide complet.")]
    s += [Tab([
        ["Pièce", "Qté", "Valeur / type", "Remarque"],
        ["Bras", "2", "barre de laiton carrée 3/16\" (≈ 4,8 mm), environ 50 mm", "Longueur choisie en comparant à un paddle du commerce"],
        ["Montants de pivot", "2", "tige de laiton ronde 3/16\", écrou 4-40 en haut", "Taraudés 4-40 (≈ M3), collés à l'époxy"],
        ["Boulons de pivot", "2", "laiton 4-40", "Un point de frein-filet après réglage"],
        ["Vis de contact", "2", "vis 4-40 limées en pointe", "Même filetage que les montants"],
        ["Touches", "2", "plastique, vis fraisées 4-40", "Découpées pour un style « Bencher »"],
        ["Ressort", "1", "ressort d'un stylo à bille", "Non réglable, la sensation est « à peu près bonne »"],
        ["Base", "1", "chêne de 12,7 mm d'épaisseur, environ 38 mm de côté", "Bande magnétique adhésive dessous pour ne pas glisser"],
        ["Boîtier de transport", "1", "boîte de 100 × 50 × 38 mm", "Pour le paddle, le câble et un tournevis"],
    ], [2.0, 0.6, 3.4, 3.0])]
    s += Bul([
        "L'auteur annonce environ 5 dollars de matériel et une technique de manipulation légère à deux doigts, à cause de la taille et de la base magnétique.",
        "Son article ne décrit pas le câblage vers la prise : utilise le câblage commun de la section 1 (un bras à la pointe, l'autre à la bague, le commun au manchon).",
    ])

    s += [CondPageBreak(120 * mm), H("Modèle C : paddle imprimé en 3D, retour magnétique")]
    s += [Img("paddle_3d.png", width=FW, max_h=58 * mm,
              caption="Schéma simplifié, d'après le modèle « Twin paddle CW key » de EA7HVO. Les fichiers à imprimer sont sur la page Printables citée en sources ; la licence n'y est pas précisée : vérifie-la avant de les diffuser.")]
    s += [Tab([
        ["Pièce", "Qté", "Valeur / type"],
        ["Roulements", "4", "MR117ZZ (7 × 11 × 3 mm)"],
        ["Aimants cylindriques", "4", "5 × 2 mm, tous de même polarité"],
        ["Écrous moletés M3 et vis moletées M3", "4 + 4", "réglage de la course et de la dureté"],
        ["Écrous M3", "6", "standard"],
        ["Vis M4 × 24 mm et écrous M4", "2 + 2", "axes"],
        ["Vis M3 × 10 mm (ou pointeaux)", "2", "contacts"],
        ["Prise jack stéréo", "1", "pour circuit imprimé"],
        ["Lestage", "au choix", "chape ou matériau lourd dans la base"],
    ], [3.8, 0.9, 3.3])]
    s += Bul([
        "Imprime toutes les pièces, y compris les quatre supports d'aimants en porte-à-faux. Les hauteurs des capots varient selon l'imprimante : essaie-les avant de coller. La base de 19,5 mm de haut loge des pièces de 1 centime d'euro (20,5 mm pour des cents américains) comme lest.",
        "Câblage : dénuder 15 à 20 mm de chaque fil de palette, les serrer sous une vis M3 ; souder un fil à la pointe, l'autre à la bague selon le côté du trait, et relier les deux masses en Y au manchon.",
        "La course se règle avec les vis du haut, la dureté avec celles du milieu. Aligne les deux palettes parallèlement avant de serrer définitivement.",
    ])

    s += [CondPageBreak(75 * mm), H("Modèle D : manipulateur droit à lames de relais")]
    s += [Img("paddle_relais.png", width=FW, max_h=48 * mm,
              caption="Schéma simplifié, d'après le mini manipulateur de PY2OHH. Il n'a qu'un contact : il sert en mode STRAIGHT.")]
    s += [Tab([
        ["Pièce", "Qté", "Remarque"],
        ["Lames de contact de relais téléphonique", "2", "souples, avec contacts presque neufs"],
        ["Bandes de circuit imprimé simple face", "2", "le cuivre sert au montage"],
        ["Plaque d'aluminium", "1", "base"],
        ["Bouton de vêtement", "1", "touche sous le doigt"],
        ["Prise jack femelle miniature", "1", "sortie ; colle cyanoacrylate"],
    ], [3.8, 0.9, 3.3])]
    s += Bul([
        "Longueur un peu supérieure à 3 cm. L'auteur ne donne pas le schéma de câblage : une lame à la pointe, l'autre au manchon.",
        "Il glisse facilement : prévois une base antidérapante en caoutchouc, ou un tissu à crochets collé dessous pour le porter au genou.",
    ])

    s += [CondPageBreak(110 * mm), H("3. Sans l'application : modèle E, tonalité par la prise microphone")]
    s += [Note("Principe.",
               "Ce montage ne dépend ni de l'UV-K1 ni d'une application. Une clé droite (les modèles B ou D conviennent, câblés en simple contact) alimente un petit oscillateur d'environ 700 Hz : la tonalité entre dans l'entrée micro de la radio et le même contact commande le PTT. "
               "L'émission est une <b>tonalité modulée en FM</b> (MCW), pas un vrai télégraphe : la porteuse reste émise entre les signes tant que le PTT est maintenu, et le récepteur d'en face entend un son, pas un battement. Il se reçoit avec n'importe quel récepteur FM, et se lit à l'oreille.")]
    s += [Img("paddle_audio.png", width=FW, max_h=70 * mm,
              caption="Schéma de principe dessiné pour ce guide, avec des valeurs calculées mais non essayées sur banc : à valider sur une charge fictive. Les blocs montrent le sens du signal ; la masse est commune à tout le montage.")]
    s += [Tab([
        ["Repère", "Qté", "Valeur / type", "Rôle"],
        ["IC1", "1", "TLC555 (ou NE555 avec 4,5 V)", "Oscillateur astable, signal carré"],
        ["R1, R2", "1 + 1", "1 kΩ ; 4,7 kΩ en série avec un ajustable de 10 kΩ", "Fréquence : environ 470 à 1400 Hz, 700 Hz au milieu"],
        ["C1, C5", "1 + 1", "100 nF ; 10 nF (broche 5)", "Fréquence et stabilité"],
        ["C2, R3, P2", "1 + 1 + 1", "100 nF ; 10 kΩ ; ajustable 220 Ω", "Coupe le continu, puis réglage du niveau (0 à 100 mV environ)"],
        ["C3", "1", "1 µF", "Isole la tonalité de la tension de polarisation du micro"],
        ["Q1, R5", "1 + 1", "2N3904 ou BC547 ; 4,7 kΩ", "Ferme le PTT à la masse quand la clé est appuyée"],
        ["C4, R6", "1 + 1", "22 µF ; 47 kΩ", "Maintient le PTT environ une demi-seconde entre deux signes"],
        ["Alimentation", "1", "3 piles AAA (4,5 V), clé en série", "Aucune consommation clé relevée"],
        ["Fiche", "1", "double fiche K1 (3,5 + 2,5 mm, type Kenwood)", "3,5 mm : bague micro · manchon PTT ; 2,5 mm : manchon masse"],
    ], [1.6, 0.9, 3.2, 3.3])]
    s += [Sp(2)] + Bul([
        "<b>Brochage de la fiche</b> : sur la prise type Kenwood (Baofeng, Quansheng…), le jack <b>3,5 mm</b> porte le micro (bague) et le PTT (manchon) ; le jack <b>2,5 mm</b> porte le haut-parleur (pointe), les données de programmation (bague) et la masse (manchon). La radio émet quand le manchon du 3,5 mm est relié au manchon du 2,5 mm : Q1 fait ce contact. Relie donc C3 à la bague du 3,5 mm, le collecteur de Q1 au manchon du 3,5 mm, et la masse du montage au manchon du 2,5 mm ; la pointe du 3,5 mm (tension de la radio) et le jack 2,5 mm sauf son manchon restent libres. Les radios ne sont pas toutes câblées pareil : <b>mesure au multimètre</b> sur ta radio avant de souder (continuité de la masse, PTT qui s'active quand on relie les deux manchons). Même brochage que le câble de programmation (fiche DIY20).",
        "<b>Réglage</b> : mets P2 au minimum, règle le potentiomètre de R2 sur la note voulue à l'oreille avec un récepteur, puis monte P2 jusqu'à une tonalité propre. Trop de niveau sature le micro et élargit le signal : reste le plus bas possible.",
        "<b>Pour un paddle</b> : un manipulateur automatique à ATtiny85, comme le TinyKeyer de PP5VX (iambic B, 12 à 40 mots par minute, tonalité de 500 Hz, 5 V, licence CC BY-SA-NC 3.0, non commerciale), peut fournir la tonalité à la place de l'oscillateur : sa sortie de tonalité va vers C2 et R3. Sa page ne décrit pas de sortie PTT : pilote Q1 par la sortie de tonalité à travers une diode 1N4148, ou utilise la fonction VOX de la radio (adaptation proposée, non essayée).",
        "<b>Émission</b> : ce montage fait émettre la radio dès que la clé est appuyée. Réserve-le à une charge fictive pour les essais, puis à une fréquence et une puissance permises par ton indicatif.",
    ])

    s += [H("Réglage et essai")]
    s += Bul([
        "<b>Avant de brancher</b> : au multimètre en continuité, vérifie que pointe et manchon se touchent seulement quand tu presses le côté « point », que bague et manchon se touchent seulement du côté « trait », et que pointe et bague ne se touchent jamais.",
        "Règle le jeu des contacts au plus petit qui reste franc (0,5 à 0,7 mm pour le modèle A).",
        "<b>Premier essai</b> sur charge fictive ou à puissance minimale, avec un récepteur SDR pour contrôler le signal : l'application prévient qu'elle émet dès qu'un contact se ferme après l'armement.",
        "L'émission en Morse demande un indicatif radioamateur : vérifie la fréquence, la puissance, l'antenne et la réglementation de ton pays avant d'armer.",
    ])
    s += [H("Sources")]
    s += Bul([
        "Câblage USB-C : documentation de l'application CW USB et de CW Keyer, wiki de armel/uv-k1-k5v3-firmware-custom sur GitHub (pages App-CW-USB et App-CW-Keyer).",
        "Modèle A : Iacopo Giangrandi, « A CW iambic paddle made with PCB boards », giangrandi.org (2013).",
        "Modèle B : Jim Nestor, WK8G/2, projet de paddle, njqrp.org (page « mbrproj/paddles »).",
        "Modèle C : « Twin paddle CW key by EA7HVO », Printables (modèle 1228467, réupload).",
        "Modèle D : PY2OHH, « A mini CW key », qsl.net/py2ohh.",
        "Modèle E : schéma original pour ce guide ; paddle automatique : TinyKeyer de PP5VX (github.com/pp5vx/TinyKeyer).",
        "Pour approfondir : charge fictive (fiche 47), NE555 et transistors (fiche 45), soudure (fiche 48) ; calculs et charge fictive sur qrpedia.com.",
        "Autre projet utile : « wrc-morse-key-adapter » (GPL-3.0), adaptateur USB à Arduino pour manipulateur droit ou paddle.",
    ])
    s += [Sp(3)] + NotesBox(2, "Notes personnelles (modèle choisi, réglages, essais)")
    return s
