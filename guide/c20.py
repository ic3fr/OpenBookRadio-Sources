# -*- coding: utf-8 -*-
"""Chapitre 11 : Radio DIY preppers (fiches DIY11 à DIY15)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    BADGE = "schémas redessinés, à valider"
    # ------------------------------------------------------------------ 53
    s += Fiche("diy11", 10, "DIY11", "Radio AM de survie : diode et transistor", "Une radio à fabriquer avec quelques composants récupérables, une pile et un écouteur", BADGE)
    s += [Note("En bref.",
               "Cette radio reçoit les stations en <b>modulation d'amplitude</b> (ondes moyennes, 530 à 1600 kHz) avec une bobine, un condensateur variable, une diode et un seul transistor. "
               "Elle ne se branche à rien d'autre qu'une antenne filaire, une prise de terre et deux piles. C'est un montage d'école : fiable, réparable, et utile pour comprendre le principe de toute radio. "
               "Les émetteurs AM sont aujourd'hui peu nombreux en Europe : vérifie ce qui émet encore près de chez toi (ondes courtes : fiche 10).")]
    s += [Sp(3), H("Schéma électrique"), Img("am_schema.png", width=FW, max_h=74 * mm, caption="Schéma redessiné pour ce guide. Le circuit L1 + C1 choisit la station, D1 détecte, Q1 amplifie.")]
    s += [Note("Une correction par rapport au schéma d'origine.",
               "Le schéma d'origine annonçait une radio « sans alimentation externe » avec un transistor : un transistor a besoin d'une pile pour amplifier. "
               "Sans pile, le montage s'arrête à la <b>radio à cristal</b> (antenne, L1, C1, D1 et un écouteur piézo ou à haute impédance) : plus faible, mais elle fonctionne avec le seul signal capté. "
               "Un casque de 8 à 32 Ω ne convient pas sur ce circuit : il faut un écouteur haute impédance, ou un petit transformateur d'adaptation.")]
    s += [H("Liste des composants"), Tab([
        ["Repère", "Qté", "Valeur / type", "Remarque"],
        ["Q1", "1", "BC547 (NPN) ou 2N2222 / 2N3904", "Transistor courant, très peu cher"],
        ["D1", "1", "1N34A ou OA91 (germanium) ; Schottky BAT43 possible", "Une 1N4148 au silicium marche moins bien : elle conduit mal sur les signaux faibles"],
        ["R1", "1", "1 MΩ", "Polarise la base de Q1"],
        ["R2", "1", "10 kΩ, potentiomètre", "Réglage du volume"],
        ["C1", "1", "10 à 365 pF, variable", "Récupère-le dans un vieux poste AM ou un vieux tuner"],
        ["C2", "1", "10 nF", "Filtre la porteuse après la diode"],
        ["C3", "1", "1 µF", "Liaison entre le potentiomètre et la base"],
        ["L1", "1", "Bobine 100 tours (≈ 230 µH), prise à 10 tours", "Fil émaillé 0,3 à 0,5 mm sur un tube de Ø 4 cm"],
        ["Écouteur", "1", "Piézo ou haute impédance (≈ 2 kΩ)", "Un vieil écouteur de poste à galène convient. Un piézo ne laisse pas passer le courant continu : ajoute une résistance de 47 à 100 kΩ à ses bornes (4,7 à 10 kΩ quand il sert de charge au transistor)"],
        ["Alimentation", "1", "2 piles AA (3 V) + interrupteur", "Une seule pile de 1,5 V suffit parfois, avec moins de volume"],
        ["Antenne, terre", "1 + 1", "10 à 20 m de fil ; piquet de terre", "Plus l'antenne est longue et dégagée, plus la réception est forte"],
    ], [1.0, 0.6, 2.9, 3.5])]
    s += [CondPageBreak(58 * mm), H("La bobine L1"), Img("am_coil.png", width=FW * 0.4, max_h=46 * mm, caption="100 tours serrés, prise à 10 tours du côté masse (le dessin montre moins de spires pour rester lisible)."),
          P("Ordre de grandeur : une bobine de 100 tours sur un tube de Ø 4 cm et 5 cm de long donne environ 230 µH. Avec C1 de 10 à 365 pF, plus environ 30 pF de capacité parasite, le circuit couvre à peu près 530 à 1650 kHz : f = 1 / (2π√(L·C)). "
            "Si la bande basse manque, ajoute quelques tours ; si la haute manque, enlève-en.", st_cap), Sp(3)]
    s += [H("Comment ça marche, avec les courbes"), Img("am_signals.png", width=FW, max_h=72 * mm,
                                                          caption="Courbes illustratives (porteuse dessinée à très basse fréquence pour être lisible). À droite, tourner C1 déplace le sommet de la courbe d'accord, donc la station reçue.")]
    s += Bul([
        "<b>L'antenne</b> capte toutes les stations à la fois : des signaux minuscules, de l'ordre du microvolt.",
        "<b>L1 et C1</b> forment un circuit accordé : il laisse passer la fréquence f = 1 / (2π√(L·C)) et affaiblit les autres. La prise à 10 tours adapte l'antenne au circuit sans trop l'amortir.",
        "<b>La diode D1</b> ne laisse passer que les alternances positives (courbe 2), <b>C2</b> lisse la porteuse : il reste l'enveloppe, donc le son (courbe 3).",
        "<b>Q1</b> amplifie ce son (courbe 4) pour l'écouteur. R1 lui donne un courant de repos ; C3 bloque le courant continu.",
    ])
    s += [H("Montage et mise au point")]
    s += Bul([
        "Monte d'abord la partie à cristal : antenne, prise de terre, L1, C1, D1, C2 et écouteur directement au bout de D1. Tu dois entendre une station forte, faiblement.",
        "Ajoute ensuite R2, C3, Q1, R1 et la pile : le volume augmente nettement. Si rien ne sort, vérifie le sens de D1 et celui de Q1 (collecteur vers l'écouteur).",
        "Tourne C1 lentement : chaque station apparaît sur un point précis. Prévois plusieurs prises sur la bobine (5, 10, 15 et 20 tours) et essaie-les pour trouver le meilleur compromis entre volume et sélectivité.",
    ])
    s += [Note("Sécurité.", "Pas d'antenne près de lignes électriques. Pendant un orage, déconnecte l'antenne et la terre. La terre se prend sur un piquet ou une conduite d'eau métallique, jamais sur le secteur ni sur une conduite de gaz.")]
    s += [Sp(3)] + NotesBox(2, "Notes personnelles (stations reçues, réglages, variantes)")

    # ------------------------------------------------------------------ 54
    s += [P("Pour approfondir : résonance (fiche 41), condensateurs (fiche 43), bobines (fiche 44), diodes et transistors (fiche 45).", st_cap)]
    s += Fiche("diy12", 10, "DIY12", "Radio multibande : AM, ondes courtes, BLU et CW", "Une radio sans circuit intégré : principe, oscillateur et mise au point par étapes", BADGE)
    s += [Note("En bref.",
               "Cette fiche décrit une radio à <b>composants discrets</b> (transistors, diodes, bobines) qui reçoit l'AM, les <b>ondes courtes</b> et la <b>BLU</b> (USB / LSB, SSB) ou le <b>CW</b>. "
               "La BLU et le CW se reçoivent par <b>conversion directe</b> : un oscillateur local (VFO) tombe presque sur la fréquence du signal, le mélange donne directement le son. "
               "La <b>FM</b> n'est pas traitée en discret (détection et filtres FI trop délicats pour un montage sans mesures) : utilise la radio de la fiche DIY13. "
               "Les valeurs sont des exemples à régler avec un récepteur de contrôle et, si possible, un NanoVNA ou un fréquencemètre (fiche 1).")]
    s += [Sp(3), H("Architecture générale"), Img("multi_blocs.png", width=FW * 0.8, max_h=70 * mm, caption="Une seule antenne, trois voies : AM, ondes courtes en conversion directe, FM par module séparé.")]
    s += [H("Voie ① : AM"), P("C'est la radio de la fiche DIY11, avec une bobine et un condensateur variable adaptés aux ondes moyennes. Elle sert de premier étage de contrôle : si l'AM marche, l'amplificateur audio est bon.")]
    s += [H("Voie ② : ondes courtes, BLU et CW"), Img("vfo_schema.png", width=FW * 0.6, max_h=66 * mm, caption="Oscillateur Colpitts à JFET : L1 et C5 fixent la fréquence ; C1 et C2 donnent la réaction.")]
    s += Bul([
        "<b>Fréquence du VFO</b> : f = 1 / (2π√(L·C)), avec C = C5 + (C1 · C2) / (C1 + C2). Avec L1 de 8 µH, C1 = C2 = 100 pF (soit 50 pF en série) et C5 de 10 à 60 pF, on obtient environ 5,4 à 7,3 MHz. Les capacités parasites abaissent un peu cette plage : compare avec un récepteur de contrôle.",
        "<b>Mélangeur</b> : un anneau de quatre diodes (1N5711 ou BAT43) sur deux transformateurs à tore de ferrite, ou un transistor / JFET en mélangeur. Le VFO entre sur un accès, l'antenne sur un autre, le son sort du troisième. À contrôler d'après un schéma de référence.",
        "<b>Filtre passe-bas</b> vers 3 kHz après le mélangeur : il coupe la somme des fréquences et tout ce qui n'est pas du son.",
        "<b>Amplificateur audio</b> : deux étages à transistors (2N3904 puis 2N2222) ; un LM386 simplifie le montage si tu acceptes un circuit intégré.",
        "<b>En BLU</b>, on règle le VFO à côté de la station (USB : VFO un peu en dessous, LSB : un peu au-dessus) jusqu'à ce que la voix soit naturelle ; <b>en CW</b>, l'écart donne la hauteur de la tonalité.",
    ])
    s += [H("Comment ça marche, avec les courbes"), Img("multi_signals.png", width=FW, max_h=62 * mm, caption="Courbes illustratives : à gauche, le signal BLU (en bleu) à côté du VFO ; au centre, le même signal après le mélangeur ; à droite, la tonalité en CW.")]
    s += [H("Liste des principaux composants"), Tab([
        ["Repère", "Valeur / type", "Qté", "Rôle"],
        ["Q1", "MPF102 (JFET ; n'est plus fabriqué : J310, 2N5484 ou BF245)", "1", "Oscillateur VFO"],
        ["Q2, Q3", "2N3904, 2N2222 (NPN)", "2", "Amplificateur audio"],
        ["D1 à D4", "1N5711 ou BAT43 (Schottky)", "4", "Anneau du mélangeur"],
        ["L1", "≈ 8 µH (bobine ou tore)", "1", "VFO"],
        ["C5", "10 à 60 pF, variable (à air de préférence)", "1", "Accord du VFO (la stabilité dépend de lui)"],
        ["C1, C2", "100 pF", "2", "Réaction du Colpitts"],
        ["R1", "470 Ω", "1", "Polarisation du JFET"],
        ["Tores", "FT37-43 ou équivalent", "2", "Transformateurs du mélangeur"],
        ["RV1", "10 kΩ", "1", "Volume"],
        ["Alimentation", "Pile 9 V ou 6 × AA, interrupteur", "1", "Alimentation autonome"],
        ["Antenne, terre", "Fil de 5 à 30 m, piquet de terre", "1 + 1", "Voir fiche 1"],
    ], [1.0, 3.0, 0.6, 3.3])]
    s += [H("Étapes de mise au point")]
    s += Bul([
        "<b>1.</b> Construis et teste l'amplificateur audio seul (un doigt sur l'entrée doit donner un ronflement).",
        "<b>2.</b> Construis le VFO et écoute-le sur un récepteur de contrôle (ou mesure-le au fréquencemètre) : règle la plage avec C5 et le nombre de tours de L1.",
        "<b>3.</b> Monte le mélangeur, puis le filtre passe-bas : en laissant le VFO près d'une station BLU ou CW, tu dois entendre un son qui varie quand tu tournes C5.",
        "<b>4.</b> Place le tout dans un boîtier métallique relié à la masse et sépare bien les étages HF et audio.",
        "<b>5.</b> Prévois des pièces de rechange : transistors et diodes sont fragiles à la chaleur du fer.",
    ])
    s += [Note("Limites.", "Cette radio a une sensibilité et une sélectivité modestes, et le VFO dérive avec la température : une radio à circuit intégré fait mieux, la fiche DIY13 en est l'exemple. Elle sert surtout à comprendre, à s'entraîner et à dépanner.")]
    s += [H("Améliorer la voie ondes courtes")]
    s += Bul([
        "<b>Filtre de bande à l'entrée</b> : deux circuits LC accordés sur la bande (par exemple 7,0 à 7,2 MHz pour le 40 m, fiche 41), entre l'antenne et le mélangeur. Il arrête les stations puissantes hors bande, qui saturent un mélangeur à diodes le soir.",
        "<b>Préampli à JFET en grille commune</b> (J310) : le signal entre par la source, la grille est à la masse. Son entrée est proche de 50 Ω sans réglage, il est très stable et ne s'emballe pas. Il apporte environ 10 dB : utile avec une petite antenne, inutile (et même gênant) avec un long fil.",
        "<b>Mélangeur tout fait</b> : un mélangeur à diodes en boîtier (types SBL-1 ou TUF-1) remplace l'anneau de diodes et ses deux tores ; il est plus équilibré, donc moins de ronflement et de stations AM parasites.",
        "<b>Ordre de montage</b> : filtre de bande → préampli (option) → mélangeur → filtre passe-bas audio → amplificateur audio. Mets un atténuateur ou un potentiomètre de gain HF avant le mélangeur si les stations fortes déforment le son.",
        "<b>Fréquences pour s'entraîner</b> : CW autour de 7030 kHz, BLU (LSB) autour de 7090 kHz, FT8 sur 7074 kHz (fiche 9).",
    ])
    s += [P("Variantes décrites ici avec nos propres mots, d'après les principes classiques du récepteur à conversion directe. Pour aller plus loin : qrpedia.com (rubriques Receivers et RX front ends) et <i>Experimental Methods in RF Design</i> (ARRL).", st_cap)]
    s += [Sp(3)] + NotesBox(3, "Notes personnelles (bobinages, valeurs mesurées, essais)")

    # ------------------------------------------------------------------ 55
    s += [P("Pour approfondir : résonance et VFO (fiche 41), bobine de 8 µH sur tore (fiche 44), JFET et diodes du mélangeur (fiche 45), montage sur plan de masse (fiche 48).", st_cap)]
    s += Fiche("diy13", 10, "DIY13", "Radio FM / AM / OC avec Si4732 et ESP32", "Un récepteur compact à écran : câblage, bibliothèque, antennes et réglages", BADGE)
    s += [Note("En bref.",
               "Le <b>Si4732</b> est un récepteur radio presque complet dans une puce : FM, ondes longues, moyennes et courtes, avec RDS. Un <b>ESP32</b> (ou un Arduino) le commande par le bus I2C et pilote un écran et un encodeur. "
               "C'est la voie la plus simple pour une radio FM / AM / OC fiable, et c'est la même puce que le module ajouté à l'UV-K1 (fiche K06). Elle ne reçoit pas les signaux VHF aviation ni le numérique : pour cela, voir les fiches 3 et 12.")]
    s += [Sp(3), H("Câblage"), Img("esp_cablage.png", width=FW, max_h=112 * mm, caption="Schéma dessiné pour ce guide : découplage au plus près du Si4732, rappels I2C, audio par deux condensateurs de 1 µF. Les numéros de broches sont ceux du programme du kit ; ils se changent en tête du programme.")]
    s += [Note("Deux corrections par rapport au schéma d'origine.",
               "L'audio ne passe <b>pas</b> par le convertisseur de l'ESP32 : le Si4732 produit lui-même du son analogique sur ses sorties LOUT et ROUT, qui vont à l'amplificateur par deux condensateurs de 1 µF. "
               "Il faut aussi relier la broche <b>RST</b> du module à un GPIO de l'ESP32 : sans elle, la puce ne démarre pas de façon fiable.")]
    s += [H("Branchements"), Tab([
        ["Si4732", "ESP32", "Remarque"],
        ["VCC", "3V3", "Alimentation 3,3 V seulement (la puce accepte 2,7 à 3,6 V)"],
        ["GND", "GND", "Masse commune avec l'écran, l'encodeur et l'ampli"],
        ["SDA", "GPIO 21", "Bus I2C, partagé avec l'écran OLED"],
        ["SCL", "GPIO 22", "Bus I2C, partagé avec l'écran OLED"],
        ["RST", "GPIO 25", "Remise à zéro, à déclarer dans le programme (évite GPIO 12 : broche de démarrage de l'ESP32)"],
        ["LOUT, ROUT", "Ampli (PAM8403) ou prise casque", "Par deux condensateurs de 1 µF"],
        ["FM ANT, AM ANT", "Fil de 75 cm ; ferrite ou long fil", "FM : fil ; AM / ondes courtes : long fil ou barre de ferrite"],
        ["Encodeur A, B, bouton", "GPIO 32, 33, 27", "Rappels internes activés par le programme ; l'autre patte du bouton et le commun de l'encodeur à la masse. Évite GPIO 0, 2, 5, 12 et 15 (broches de démarrage)"],
        ["Mesure batterie", "GPIO 34", "Par un diviseur 100 kΩ / 100 kΩ (schéma suivant) ; GPIO 34 à 39 sont des entrées seules"],
    ], [1.6, 2.2, 4.2])]
    s += [CondPageBreak(70 * mm), H("Alimentation sur batterie"), Img("esp_alim.png", width=FW, max_h=62 * mm, caption="Schéma dessiné pour ce guide. Le régulateur à faible chute tire encore 3,3 V d'une LiPo à moitié vide ; l'ampli prend la tension de la batterie directement.")]
    s += [H("Liste des composants"), Tab([
        ["Composant", "Quantité", "Remarque"],
        ["Module Si4732 (avec quartz de 32,768 kHz)", "1", "La plupart des modules l'ont déjà ; vérifie la présence des prises d'antenne FM et AM"],
        ["ESP32 DevKit (ou Arduino Nano / Uno)", "1", "Avec un Arduino 5 V, passe par un adaptateur de niveau pour l'I2C"],
        ["Écran OLED I2C 0,96 pouce (SSD1306)", "1", "Facultatif, mais utile pour la fréquence et le mode"],
        ["Encodeur rotatif avec bouton", "1", "Réglage de la fréquence, choix du mode"],
        ["Ampli PAM8403 + haut-parleur 8 Ω", "1", "Ou un simple casque sur la sortie du module"],
        ["Condensateurs 1 µF, 100 µF, 10 nF", "2 + 1 + 1", "Liaison audio, découplage, antenne (option)"],
        ["Pile LiPo 3,7 V + module de charge TP4056 protégé (DW01)", "1", "Ou USB 5 V seulement, par la prise de l'ESP32 : le schéma d'alimentation n'est alors pas utile"],
        ["Régulateur HT7333 ou MCP1700-3302 + 2 condensateurs de 10 µF", "1", "Le régulateur d'une carte ESP32 courante (AMS1117) chute d'environ 1 V : sur LiPo, alimente plutôt la broche 3V3 par ce régulateur à faible chute"],
        ["Résistances 100 kΩ (2), 4,7 kΩ (2), condensateurs 100 nF (2), 10 nF (2), interrupteur", "-", "Mesure de la batterie, rappels I2C si les modules n'en ont pas, découplage, anti-rebond de l'encodeur (option)"],
    ], [3.4, 0.9, 3.7])]
    s += [CondPageBreak(80 * mm), H("Le programme du kit")]
    s += [P("Le programme écrit pour ce guide (environ 380 lignes, trop long pour être imprimé ici) est dans le kit : dossier <b>Kit/Programmes/DIY13_Radio_Si4732</b> du ZIP du livre, fichier DIY13_Radio_Si4732.ino, sous la même licence que le livre. "
            "Il fait FM avec RDS, GO, PO, ondes courtes (bandes de radiodiffusion, bandes radioamateur et CB) en AM, LSB et USB, avec recherche automatique, filtres, pas, volume, niveau reçu et tension de la batterie ; il garde les réglages en mémoire.")]
    s += Bul([
        "<b>Installer</b> : dans l'Arduino IDE, ajoute les cartes ESP32 (gestionnaire de cartes, « esp32 » d'Espressif), puis les bibliothèques <b>PU2CLR SI4735</b> (Ricardo Caratti, licence MIT, avec le correctif BLU), <b>Adafruit SSD1306</b> et <b>Adafruit GFX</b>. Sans Internet : garde ces fichiers dans le kit hors ligne (fiche 7 bis).",
        "<b>Téléverser</b> : carte « ESP32 Dev Module », port USB de la carte, puis Téléverser. Interrupteur de la batterie coupé pendant ce temps.",
        "<b>Adapter</b> : les broches, l'adresse de l'écran et le sens du BFO se changent dans les premières lignes. L'adresse I2C du Si4732 (0x11 ou 0x63 selon la broche SEN du module) est trouvée seule.",
        "<b>Message « Si4732 absent ! »</b> : vérifie l'alimentation 3,3 V, SDA, SCL et RST, puis les rappels I2C.",
    ])
    s += [Tab([
        ["Geste", "Effet"],
        ["Tourner l'encodeur", "Règle ce qui est affiché après « > » : au départ la fréquence ; en BLU, accord fin par le BFO, au pas choisi (10 Hz à 5 kHz)"],
        ["Clic court", "Réglage suivant : fréquence, volume, bande, mode (AM, LSB, USB), pas, filtre. Retour seul à la fréquence après 6 s"],
        ["Appui long", "Recherche de la station suivante (FM et AM)"],
        ["Bouton enfoncé à la mise sous tension", "Efface les réglages enregistrés (enregistrement seul après 10 s sans geste)"],
    ], [2.2, 5.8])]
    s += [P("État du programme : écrit pour la bibliothèque PU2CLR SI4735 (version 2.1.8), pas encore essayé sur un montage réel ; si l'accord en BLU part à l'envers, change BFO_SIGNE en tête du programme. "
            "Pour aller plus loin, les exemples de la bibliothèque (dossier examples, ESP32 et OLED) et les firmwares de la fiche DIY15 font davantage.", st_cap)]
    s += [H("Réglages utiles et courbes"), Img("si_scan.png", width=FW, max_h=68 * mm, caption="Courbes illustratives d'un balayage : le programme cherche les pics qui dépassent un seuil de niveau reçu.")]
    s += Bul([
        "<b>FM</b> : recherche automatique de station, affichage du nom RDS, pas de 100 kHz en Europe (50 kHz possible selon le programme).",
        "<b>AM, ondes longues et moyennes</b> : pas de 9 kHz en Europe ; ondes courtes : pas de 5 kHz.",
        "<b>Largeur de filtre</b> : étroite (environ 1 à 3 kHz) pour les stations encombrées, plus large pour mieux entendre la musique.",
        "<b>Antenne</b> : en FM, le fil de 75 cm (quart d'onde à 100 MHz) suffit ; en AM et en ondes courtes, une barre de ferrite ou 5 à 10 m de fil dégagé font gagner beaucoup.",
    ])
    s += [Note("Écouter seulement.", "Ce montage ne fait que recevoir. Les échanges privés que tu entends ne se divulguent pas.")]
    s += [Sp(3)] + NotesBox(4, "Notes personnelles (câblage réel, programme utilisé, stations reçues)")
    # ------------------------------------------------------------------ 56
    def gh(path):
        return f'<a href="https://{path}" color="#1A5FB4"><u>{path}</u></a>'
    import cm5 as _cm5
    s += _cm5.story()
    s += Fiche("diy15", 10, "DIY15", "ATS Mini (V4) : récepteur de poche Si4732 et ses firmwares", "Un récepteur tout fait à base d'ESP32-S3 : ce qu'il y a dedans, firmwares libres et adresses GitHub", "vérifié en partie")
    s += [H("Ce qu'il y a dedans"), Tab([
        ["Élément", "Détail"],
        ["Microcontrôleur", "Module ESP32-S3-WROOM-1 : Wi-Fi, Bluetooth, USB, mémoire PSRAM (OSPI ou QSPI selon le lot)"],
        ["Récepteur", "Si4732-A10 : FM, LW, MW, SW, avec RDS ; la BLU passe par un correctif logiciel"],
        ["Écran", "LCD couleur piloté par un ST7789 ou un GC9307 selon les lots"],
        ["Alimentation", "Batterie lithium, charge par une puce TP4056, régulateur ME6217, mesure de la batterie sur la broche IO4"],
        ["Audio", "Amplificateur NS4160 ou AD4150B, haut-parleur et prise casque"],
        ["Commandes", "Encodeur rotatif avec bouton, boutons BOOT et RESET (à vérifier : certains lots ne les ont pas soudés)"],
    ], [1.5, 6.5])]
    s += [H("Les firmwares et leurs adresses GitHub"), Tab([
        ["Firmware", "Adresse", "Ce qu'il apporte"],
        ["ATS Mini (esp32-si4732)", gh("github.com/esp32-si4732/ats-mini"), "Firmware communautaire principal (dernière version : v2.45, vérifiée le 1er novembre 2026), avec documentation, mises à jour par Wi-Fi et interface web : esp32-si4732.github.io/ats-mini"],
        ["ATS_MINI de G8PTN", gh("github.com/G8PTN/ATS_MINI"), "Le firmware alternatif d'origine, dont le précédent est issu"],
        ["ats-mini-pro (sirruf)", gh("github.com/sirruf/ats-mini-pro"), "Interface LVGL, spectre et waterfall, commande par HTTP et Bluetooth, interface web sur la radio"],
        ["ats-mini PU2QTF (fernandofatech)", gh("github.com/fernandofatech/ats-mini-pu2qtf"), "Introduction en CW, balises NCDXF en direct, outils EiBi, outil de commande USB"],
        ["tinyradio (lsongdev)", gh("github.com/lsongdev/tinyradio"), "Récepteur AM / FM / BLU en C pour ESP32, RDS, bande aviation ; ATS Mini et GeekNest V5A"],
        ["Fork 13HN2709", gh("github.com/13HN2709/ats-mini"), "Variante du firmware principal"],
    ], [1.6, 2.6, 3.8])]
    s += [Note("Avant de choisir.", "Vérifie sur chaque page la mention de la révision V4 de la carte, la date de la dernière publication et la licence : ces projets évoluent vite et la prise en charge de la V4 n'est pas confirmée pour tous. Le firmware principal publie les fichiers à flasher dans l'onglet « Releases » de son dépôt.")]
    s += [H("Flasher en sécurité")]
    s += Bul([
        "<b>Choisis la bonne variante</b> : une version OSPI ou QSPI selon la mémoire PSRAM de ton ESP32-S3 (la page Settings → About indique une PSRAM non nulle si la variante est la bonne). La variante « lilygo-t-embed » ne convient qu'au Lilygo T-Embed : sur un autre appareil, elle peut l'abîmer.",
        "<b>Par Wi-Fi</b> : règle la date et l'heure, puis Settings → Update FW, ou la page Update de l'interface web. Un fichier -ota.bin peut aussi être envoyé à la main, sans Internet.",
        "<b>Par USB</b> : depuis Chrome ou un navigateur compatible Web Serial (pas Firefox ni Safari), avec l'outil esptool-js ; ou avec le Flash Download Tool sous Windows (puce ESP32-S3) ; ou avec esptool en ligne de commande.",
        "<b>Fichiers</b> : soit quatre fichiers (bootloader à 0x0, partitions à 0x8000, boot_app0 à 0xe000, firmware à 0x10000), soit le fichier fusionné à 0x0, qui réinitialise toujours les réglages. N'oublie pas boot_app0.bin si tu flashes les fichiers séparément.",
        "<b>Sauvegarde</b> : avant de flasher, sauvegarde le firmware d'origine pour pouvoir revenir en arrière (pages « backup » et « recovery » de la documentation). Un flash raté peut bloquer la carte : les boutons BOOT et RESET servent à la récupérer.",
    ])
    s += [H("À retenir pour ce guide")]
    s += Bul([
        "L'ATS Mini est un récepteur, pas un émetteur : il rejoint la fiche DIY13 comme montage DIY, sans soudure.",
        "Pour de l'écoute HF avec l'UV-K1, le même Si4732 existe en module à ajouter (fiche K06).",
        "Une longue antenne filaire (5 à 10 m) améliore beaucoup les ondes courtes ; une antenne FM télescopique suffit pour la bande FM.",
    ])

    # ------------------------------------------------------------------ 56
    s += [CondPageBreak(90 * mm)]
    s += [H("ATS Mini V4 en bref"), Tab([
        ["Caractéristique", "Valeur"],
        ["Puce radio", "Si4732 (Silicon Labs) : FM, AM, ondes courtes, ondes longues, avec traitement numérique du signal"],
        ["Microcontrôleur", "Famille ESP32-S3 : écran, commandes, Wi-Fi, mise à jour du firmware"],
        ["Couverture annoncée", "Ondes longues et moyennes 150 à 1710 kHz ; ondes courtes 1711 kHz à 30 MHz ; FM 64 à 108 MHz"],
        ["Modes", "FM (avec RDS), AM, LSB et USB (le correctif BLU se charge dans la puce)"],
        ["Écran", "IPS couleur de 1,9 pouce, luminosité réglable"],
        ["Batterie et charge", "Lithium rechargeable de 800 mAh, charge par USB-C"],
        ["Boîtier", "V4 : alliage d'aluminium avec compartiments blindés (la V3 est aussi en aluminium)"],
        ["Nouveautés V4", "Carte électronique refaite (alimentation filtrée, analogique séparé du numérique), meilleur ampli casque, câble du casque utilisable comme antenne FM ; décodage CW et RTTY intégré selon le firmware"],
        ["Versions V4, V4a, V4b", "La V4 et la V4a avaient un effet « thérémine » en BLU, corrigé sur la V4b, qui limite aussi les parasites du câble de casque"],
    ], [1.8, 5.2]),
          P("Source : article de vu3dxr.in sur l'évolution de l'ATS Mini V1 à V4 ; vérifie les caractéristiques exactes chez ton vendeur.", st_cap), Sp(3)]
    s += [H("Autres firmwares et projets liés"), Tab([
        ["Firmware", "Auteur", "Adresse GitHub", "Points forts"],
        ["ats-mini (fork communautaire)", "Sunnygold (matériel) ; Max Arnold R9UCL (organisation)", "github.com/esp32-si4732/ats-mini", "Le plus actif : Wi-Fi, heure par NTP, RDS amélioré, nombreuses fonctions reprises d'autres projets. Page des versions et documentation à partir de cette adresse"],
        ["Matériel et source d'origine", "esp32-si4732", "github.com/esp32-si4732/esp32-si4732-oshwhub", "Schémas et sources d'origine du matériel libre"],
        ["ATS_MINI (G8PTN)", "Dave, G8PTN", "github.com/G8PTN/ATS_MINI", "Interface plus intuitive (clic et double-clic), menus et accord plus logiques ; fichiers dans le dossier FIRMWARE"],
        ["ats20_ats_ex", "Nikita, Goshante", "github.com/goshante/ats20_ats_ex", "Accord BLU précis, BFO intégré à la fréquence, interface sobre. Écrit à l'origine pour l'ATS-20"],
        ["SI4735 (exemple ESP32 OLED)", "Ralph Xavier", "github.com/ralphxavier/SI4735", "Base de code pour piloter un Si4732 avec un ESP32 : un point de départ, pas un firmware complet"],
        ["Bibliothèque SI4735", "Ricardo Caratti, PU2CLR", "github.com/pu2clr/SI4735", "La bibliothèque utilisée par presque tous les firmwares et par la fiche DIY13"],
        ["pocketSI4735DualCoreDecoder", "H.J. Berndt", "hjberndt.de/dvb/pocketSI4735DualCoreDecoder.html", "Pas sur GitHub : page de téléchargement. Liste de stations, tracé du signal, RDS ; décodeurs RTTY et CW"],
    ], [1.5, 1.5, 2.2, 2.8]),
          P("Adresses relevées en ligne lors de la rédaction ; ajoute le préfixe https:// pour les ouvrir.", st_cap), Sp(3)]
    s += [H("Mettre à jour le firmware")]
    s += Bul([
        "Récupère le fichier de la dernière version sur la page des versions (Releases) du projet choisi, en vérifiant qu'il correspond à ta carte (V3 ou V4).",
        "La mise à jour se fait par USB-C depuis un ordinateur, ou par Wi-Fi avec les firmwares qui le proposent (voir plus haut) ; les projets décrivent la marche à suivre dans leur documentation. Garde la configuration d'origine si le projet le propose.",
        "Un firmware se change comme une radio se règle : essaie, et reviens au précédent si l'interface ne te convient pas.",
    ])
    s += [Note("Pourquoi ici, avec les radios à fabriquer ?",
               "C'est la même puce que la fiche DIY13, mais déjà montée, blindée et alimentée : un bon point de départ pour écouter les ondes courtes et la BLU, et pour comprendre ce qu'un module Si4732 sait faire avant de modifier une UV-K1 (fiche K06). Pour la BLU et les ondes courtes, une bonne antenne compte davantage que le firmware (fiche 1).")]
    return s
