# -*- coding: utf-8 -*-
"""Fiche 41 ter : logique et numération (tables de vérité des portes, binaire, hexadécimal, ASCII).
Aide-mémoire dans la forme de la fiche 39. Valeurs exactes : table ASCII d'après la norme ANSI X3.4 (ISO 646, version internationale)."""
from lib import *
from reportlab.platypus import CondPageBreak


def M(t):  # texte en chasse fixe
    return '<font name="DVM">' + t + '</font>'


def esc(ch):
    return {"<": "&lt;", ">": "&gt;", "&": "&amp;"}.get(ch, ch)


CTRL = ["NUL", "SOH", "STX", "ETX", "EOT", "ENQ", "ACK", "BEL", "BS", "HT", "LF", "VT", "FF", "CR", "SO", "SI",
        "DLE", "DC1", "DC2", "DC3", "DC4", "NAK", "SYN", "ETB", "CAN", "EM", "SUB", "ESC", "FS", "GS", "RS", "US"]


def story():
    s = []
    s += Fiche("41ter", 11, "41 ter", "Logique et numération : binaire, hexadécimal, ASCII",
               "Les 0 et 1 des portes logiques, compter en binaire et en hexadécimal, la table des caractères",
               "valeurs exactes, ASCII ANSI X3.4")
    s += [Note("En bref.",
               "Un circuit numérique ne connaît que deux états : <b>0</b> (tension basse, faux) et <b>1</b> (tension haute, vrai). "
               "Les portes logiques (symboles fiche 41 bis) combinent ces 0 et 1 ; les nombres s'écrivent en <b>binaire</b> (base 2), plus lisible en <b>hexadécimal</b> (base 16, un chiffre pour 4 bits) ; "
               "le texte se code en <b>ASCII</b>, un nombre par caractère. On les retrouve dans les firmwares, les réglages en mémoire (EEPROM) des radios, les décodeurs (fiche 38 bis) et les trames APRS et KISS (fiches 29 et 30).")]

    # ---------- portes logiques ----------
    s += [H("Tables de vérité des portes logiques")]
    s += [Tab([
        ["A", "B", "ET (AND)", "OU (OR)", "NON-ET (NAND)", "NON-OU (NOR)", "OU exclusif (XOR)", "XNOR"],
        ["0", "0", "0", "0", "1", "1", "0", "1"],
        ["0", "1", "0", "1", "1", "0", "1", "0"],
        ["1", "0", "0", "1", "1", "0", "1", "0"],
        ["1", "1", "1", "1", "0", "0", "0", "1"],
    ], [0.6, 0.6, 1.1, 1.1, 1.3, 1.3, 1.5, 0.9], bold_first=False), Sp(2)]
    s += [Tab([
        ["Porte", "Ce qu'elle fait", "Écriture", "À retenir"],
        ["NON (NOT)", "Inverse : 0 donne 1, 1 donne 0", M("S = /A, ¬A, !A, ~A"), "Une seule entrée ; le petit rond sur un symbole veut dire « inversé »"],
        ["ET (AND)", "1 seulement si A et B valent 1", M("S = A · B, A & B"), "Comme une multiplication : un seul 0 donne 0. Deux interrupteurs en série"],
        ["OU (OR)", "1 si A ou B (ou les deux) vaut 1", M("S = A + B, A | B"), "Un seul 1 suffit. Deux interrupteurs en parallèle"],
        ["OU exclusif (XOR)", "1 si A et B sont différents", M("S = A ⊕ B, A ^ B"), "Addition sans retenue ; sert aux contrôles de parité et aux codes correcteurs"],
        ["NON-ET, NON-OU", "ET ou OU suivi d'un NON", M("S = /(A · B), /(A + B)"), "Avec des NAND seuls (ou des NOR seuls), on peut construire toutes les autres portes"],
    ], [1.4, 2.2, 1.9, 3.3])]
    s += [P("Lois de De Morgan : /(A · B) = /A + /B et /(A + B) = /A · /B. Sur un octet, les opérations se font bit à bit : "
            "<b>ET</b> avec un masque garde des bits (" + M("1011 0110 ET 0000 1111 = 0000 0110") + "), <b>OU</b> en force à 1, <b>XOR</b> les inverse.", st_cap)]

    # ---------- binaire, hexadécimal ----------
    s += [CondPageBreak(60 * mm), H("Décimal, binaire, hexadécimal, octal")]
    rows = [["Déc.", "Binaire", "Hex", "Oct.", "Déc.", "Binaire", "Hex", "Oct."]]
    for i in range(8):
        j = i + 8
        rows.append([str(i), M(format(i, "04b")), M(format(i, "X")), str(oct(i))[2:], str(j), M(format(j, "04b")), M(format(j, "X")), str(oct(j))[2:]])
    s += [Tab(rows, [0.7, 1.2, 0.7, 0.7, 0.7, 1.2, 0.7, 0.7], bold_first=True), Sp(2)]
    s += [Tab([
        ["Poids du bit", "b7", "b6", "b5", "b4", "b3", "b2", "b1", "b0"],
        ["Valeur", "128", "64", "32", "16", "8", "4", "2", "1"],
        ["Exemple : 65 = 0x41 = « A »", "0", "1", "0", "0", "0", "0", "0", "1"],
    ], [2.6, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7], bold_first=True), Sp(2)]
    s += [Tab([
        ["Puissance", "Valeur", "Ce que c'est", "Puissance", "Valeur", "Ce que c'est"],
        ["2<super>4</super>", "16", "un chiffre hexadécimal (4 bits, un quartet)", "2<super>12</super>", "4 096", "4 Kio (taille de la mémoire d'une app UV-K)"],
        ["2<super>7</super>", "128", "caractères de l'ASCII", "2<super>16</super>", "65 536", "un mot de 16 bits (0 à FFFF)"],
        ["2<super>8</super>", "256", "un octet (0 à 255, 00 à FF)", "2<super>20</super>", "1 048 576", "1 Mio"],
        ["2<super>10</super>", "1 024", "1 Kio (kibioctet ; 1 ko = 1 000 octets)", "2<super>32</super>", "4 294 967 296", "un mot de 32 bits (0 à FFFF FFFF)"],
    ], [0.9, 0.9, 2.6, 0.9, 1.3, 2.4], bold_first=True)]
    s += [H("Convertir et écrire")]
    s += Bul([
        "<b>Décimal → binaire</b> : divise par 2, note les restes, lis-les de bas en haut. 13 : 13/2 = 6 reste 1, 6/2 = 3 reste 0, 3/2 = 1 reste 1, 1/2 = 0 reste 1 → " + M("1101") + ".",
        "<b>Binaire ↔ hexadécimal</b> : groupe les bits par 4 en partant de la droite, un chiffre par groupe. " + M("1011 0110") + " = " + M("B6") + " ; " + M("3F") + " = " + M("0011 1111") + ".",
        "<b>Hexadécimal → décimal</b> : chaque chiffre vaut 16 fois celui de droite. " + M("3F") + " = 3 × 16 + 15 = 63 ; " + M("1A2") + " = 1 × 256 + 10 × 16 + 2 = 418.",
        "<b>Notations</b> de l'hexadécimal : " + M("0x3F") + " (langage C, firmwares), " + M("3Fh") + ", " + M("$3F") + " ; du binaire : " + M("0b1010") + ", " + M("%1010") + ". Sans préfixe, 10 peut valoir dix, deux ou seize : précise toujours la base.",
        "<b>Nombres négatifs</b> (complément à deux) : sur 8 bits, de -128 à +127 ; " + M("FF") + " = -1, " + M("80") + " = -128. Pour changer le signe : inverse tous les bits et ajoute 1.",
        "<b>Contrôle</b> : la calculatrice de l'ordinateur ou du téléphone a un mode « programmeur » qui convertit entre les bases.",
    ])

    # ---------- ASCII ----------
    s += [CondPageBreak(120 * mm), H("Table ASCII (codes 0 à 127)")]
    hdr = ["Bas \\ Haut"] + [str(h) + "x" for h in range(8)]
    rows = [hdr]
    for lo in range(16):
        r = [M("x" + format(lo, "X"))]
        for hi in range(8):
            code = hi * 16 + lo
            if code < 32:
                ch = '<font size="6">' + CTRL[code] + '</font>'
            elif code == 32:
                ch = '<font size="6">espace</font>'
            elif code == 127:
                ch = '<font size="6">DEL</font>'
            else:
                ch = "<b>" + M(esc(chr(code))) + "</b>"
            r.append(ch + ' <font size="5.6" color="#6B6B7B">' + str(code) + '</font>')
        rows.append(r)
    s += [Tab(rows, [1.0] + [1.0] * 8, bold_first=True), Sp(1),
          P("Lecture : chiffre hexadécimal du haut en colonne, du bas en ligne, et code décimal en petit. « A » est en colonne 4x, ligne x1 : 0x41 = 65. "
            "Les minuscules valent les majuscules + 32 (0x20) : « a » = 0x61 = 97. Les chiffres 0 à 9 valent 0x30 à 0x39 (48 à 57). "
            "Au-delà de 127, les codes dépendent de la page de caractères ; aujourd'hui, l'UTF-8 garde les 128 codes ASCII et code les accents sur 2 octets (é = C3 A9).", st_cap)]
    s += [H("Caractères de commande utiles en radio")]
    s += [Tab([
        ["Code", "Hex", "Nom", "Sens", "Où on le croise"],
        ["7", "07", "BEL", "Sonnerie", "RTTY (signal de cloche), terminaux série"],
        ["8", "08", "BS", "Retour arrière", "Claviers, terminaux"],
        ["9", "09", "HT", "Tabulation", "Fichiers texte, journaux de trafic"],
        ["10", "0A", "LF", "Saut de ligne", "Fin de ligne sous Linux et macOS ; en RTTY, CR CR LF"],
        ["13", "0D", "CR", "Retour chariot", "Fin de ligne CR LF sous Windows, commandes AT et TNC"],
        ["17 / 19", "11 / 13", "DC1 / DC3", "XON / XOFF", "Contrôle de flux d'une liaison série (TNC, modem)"],
        ["27", "1B", "ESC", "Échappement", "Commandes d'imprimantes et de terminaux"],
        ["127", "7F", "DEL", "Effacement", "Sur bande perforée, toutes les cases percées : le caractère est effacé"],
    ], [0.8, 0.8, 1.1, 1.5, 4.6], bold_first=True), Sp(2)]
    s += [Note("Repères radio.",
               "Une trame KISS (TNC, fiche 30) commence et finit par l'octet " + M("C0") + " (FEND) ; un " + M("C0") + " dans les données devient " + M("DB DC") + ", un " + M("DB") + " devient " + M("DB DD") + ". "
               "Les adresses et réglages de la mémoire EEPROM des radios (CHIRP, UV Studio) s'affichent en hexadécimal. "
               "Le RTTY n'utilise pas l'ASCII mais le code Baudot (ITA2) à 5 bits, avec un caractère d'inversion lettres / chiffres (fiche 27).")]
    return s
