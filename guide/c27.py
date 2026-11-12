# -*- coding: utf-8 -*-
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    # ------------------------------------------------------------------ FICHE 10
    s += Fiche("10", 0, "10", "CTCSS, DCS et DTMF : sous-tons et appel sélectif",
               "Ouvrir le squelch sur un ton, appeler une radio précise avec des chiffres", "menus vérifiés sur F4HWN 6.3.0")
    s += [Note("En bref.", "Le <b>CTCSS</b> et le <b>DCS</b> sont des sous-tons continus, inaudibles, qui trient les stations : le récepteur n'ouvre son squelch que si le bon ton accompagne la voix. "
               "Le <b>DTMF</b> envoie des chiffres sous forme de tons audibles, pour appeler une radio précise ou commander un relais. "
               "Aucun des trois ne chiffre ni ne protège la conversation : tout le monde peut les entendre ou les décoder."), Sp(3)]

    s += [H("CTCSS : un ton continu sous la voix"),
          P("L'émetteur ajoute à la voix un ton très grave, entre 67 et 254 Hz, à faible niveau. Le récepteur écoute ce ton : s'il reconnaît le sien, il ouvre le squelch et laisse passer le son ; "
            "sinon il reste silencieux, même si un signal est bien présent. Toutes les radios d'un groupe sont réglées sur le même ton, sur la même fréquence.")]
    s += Bul([
        "<b>Ce que ça fait</b> : ça trie, ça ne protège pas. Une radio sans CTCSS (ou avec un autre ton) qui est réglée sur la fréquence entend tout, sauf si son propre squelch est réglé sur un ton.",
        "<b>Relais</b> : beaucoup de relais exigent un ton à l'émission pour s'ouvrir (par exemple 71,9, 88,5 ou 123,0 Hz selon le relais). Sans le bon ton, ils ne répondent pas.",
        "<b>Pour écouter</b> : le CTCSS est masqué par le squelch ; si tu n'entends rien alors que le S-mètre bouge, désactive le ton à la réception ou utilise la touche de moniteur (fiche 2).",
    ])
    tones = ["67,0", "71,9", "74,4", "77,0", "79,7", "82,5", "85,4", "88,5", "91,5", "94,8", "97,4", "100,0", "103,5",
             "107,2", "110,9", "114,8", "118,8", "123,0", "127,3", "131,8", "136,5", "141,3", "146,2", "151,4", "156,7",
             "162,2", "167,9", "173,8", "179,9", "186,2", "192,8", "203,5", "210,7", "218,1", "225,7", "233,6", "241,8", "250,3"]
    rows = []
    for i in range(0, len(tones), 8):
        r = tones[i:i + 8]
        rows.append(r + [""] * (8 - len(r)))
    s += [Sp(2), P("<b>Les 38 tons CTCSS standard (Hz)</b>"),
          Tab([["Tons"] + [""] * 7] + rows, [1] * 8, bold_first=False, zebra=False, spans=(0,)),
          Cap("Quelques radios ajoutent des tons de la série étendue (par exemple 69,3 ; 159,8 ; 165,5 ; 171,3 ; 177,3 ; 183,5 ; 189,9 ; 196,6 ; 199,5 ; 206,5 ; 229,1 ; 254,1 Hz), qui ne sont pas reconnus par tous les modèles.")]

    s += [H("DCS : le même principe en numérique")]
    s += [P("Le DCS (ou CDCSS) remplace le ton par un petit code binaire envoyé en continu, à 134,4 bit/s, sous la voix. Le réglage se fait avec un code à 3 chiffres suivi de <b>N</b> (normal) ou <b>I</b> (inversé), par exemple <b>023N</b>. Les deux radios doivent avoir le même code et la même polarité.")]
    s += [Tab([
        ["", "CTCSS", "DCS"],
        ["Signal", "Un ton analogique continu, de 67 à 254 Hz", "Un code binaire continu à 134,4 bit/s"],
        ["Réglage", "La fréquence du ton, par exemple 88,5 Hz", "Un code à 3 chiffres plus N ou I, par exemple 023N"],
        ["Compatibilité", "Quasi universelle (radios civiles, relais, PMR446)", "Moins répandu : vérifie que les deux radios le gèrent"],
        ["À retenir", "Si ça ne marche pas, vérifie la fréquence du ton", "Si ça ne marche pas, essaie la polarité inversée (I)"],
    ], [1.1, 2.6, 2.6]), Sp(3)]

    s += [H("DTMF : appeler avec des chiffres")]
    s += [P("Le DTMF (multifréquence à deux tons) est celui des anciens téléphones à touches. Chaque touche envoie <b>deux tons en même temps</b> : un ton de ligne et un ton de colonne. "
            "Un récepteur qui sait les décoder reconnaît la touche, donc une suite de chiffres : un identifiant, un code, une commande.")]
    s += [Tab([
        ["", "1209 Hz", "1336 Hz", "1477 Hz", "1633 Hz"],
        ["697 Hz", "1", "2", "3", "A"],
        ["770 Hz", "4", "5", "6", "B"],
        ["852 Hz", "7", "8", "9", "C"],
        ["941 Hz", "*", "0", "#", "D"],
    ], [1, 1, 1, 1, 1]),
        Cap("Les touches A à D n'existent pas sur toutes les radios (clavier de 12 touches) ; certaines les attribuent à d'autres touches, à vérifier."), Sp(2)]
    s += Bul([
        "<b>Appel sélectif</b> : tu composes l'identifiant d'une radio ; seule celle qui porte cet identifiant réagit (sonnerie, réponse). Les autres l'entendent, mais ne font rien.",
        "<b>Identifiant d'émission (PTT ID)</b> : la radio envoie automatiquement son identifiant au début ou à la fin de chaque émission.",
        "<b>Commande à distance</b> : certains relais ou balises répondent à des codes DTMF (allumer une fonction, par exemple). Un code capté peut être rejoué par n'importe qui : ne l'utilise jamais pour une commande sensible.",
        "<b>Tonalité 1750 Hz</b> : un ton bref (environ 0,5 à 1 s) au début de l'émission ouvre encore certains relais européens ; sur l'UV-K1, PTT + SK2 (fiche K09).",
        "<b>À ne pas confondre avec le Selcall CCIR</b> (fiche 33) : le Selcall envoie les tons un par un, le DTMF deux à la fois.",
    ])

    s += [CondPageBreak(125 * mm), H("Exemple : trois radios"),
          Img("dtmf_trois_radios.png", max_h=112 * mm,
              caption="Deux façons de trier les appels avec trois radios sur la même fréquence : par sous-ton (CTCSS) et par identifiant (DTMF)."),
          Sp(2), Tab([
        ["Radio", "CTCSS émission", "CTCSS réception", "Identifiant DTMF", "Contacts enregistrés"],
        ["A", "88,5 Hz", "88,5 Hz", "101", "B = 202, C = 303"],
        ["B", "88,5 Hz", "88,5 Hz", "202", "A = 101, C = 303"],
        ["C", "88,5 Hz", "123,0 Hz (schéma 1) ; 88,5 Hz (schéma 2)", "303", "A = 101, B = 202"],
    ], [0.6, 1.8, 1.6, 1.4, 2]), Sp(2),
        P("Dans le schéma 1, C est réglée sur 123,0 Hz : elle ne s'ouvre jamais sur A. Dans le schéma 2, A tape 2 0 2 # : seule B se reconnaît et répond ; C, qui porte l'identifiant 303, ne réagit pas.")]
    s += [Note("Émettre exige une licence.", "S'exercer à émettre suppose trois radios autorisées sur la même fréquence. Sans licence, tu peux écouter et programmer les tons ; pour émettre, voir la fiche R01.")]

    s += [H("Régler l'UV-K1 / UV-K5 V3 (firmwares F4HWN)")]
    s += Bul([
        "<b>CTCSS et DCS</b> : menus <b>RxCTCS</b> et <b>TxCTCS</b> pour le CTCSS, <b>RxDCS</b> et <b>TxDCS</b> pour le DCS (R_CTCS, T_CTCS... dans le firmware d'origine). Réception et émission se règlent séparément : pour un échange à deux sens, mets le même ton aux deux.",
        "<b>Retrouver le ton d'une station</b> : dans le menu RxCTCS ou RxDCS, appuie sur * SCAN pendant que la station émet ; le firmware cherche le ton ou le code reçu.",
        "<b>Envoyer du DTMF</b> : PTT + une touche envoie le chiffre en émission ; menus <b>UPCode</b> et <b>DWCode</b> (codes envoyés au début et à la fin de l'émission), <b>PTT ID</b> (quand les envoyer), <b>D ST</b> (les entendre soi-même), <b>D Prel</b> (délai avant les tons).",
        "<b>Recevoir du DTMF</b> : le menu <b>D Live</b> affiche en direct les chiffres DTMF reçus.",
        "<b>Appel sélectif complet</b> (identifiant ANI, réponse automatique, liste de contacts, comme dans le schéma 2) : <b>il est désactivé dans Fusion et ses éditions</b> (option DTMF calling non compilée). Il existe dans le firmware d'origine de la radio et dans les firmwares compilés avec cette option.",
        "<b>Écouter malgré le ton</b> : la touche de moniteur ouvre le squelch pour tous les signaux, même sans le bon ton.",
    ])

    s += [H("Si ça ne marche pas"), Tab([
        ["Symptôme", "Cause probable", "Que faire"],
        ["Silence, mais le S-mètre bouge", "Ton ou code différent de celui de l'émetteur", "Retire le ton à la réception, ou scanne les tons (* SCAN dans RxCTCS / RxDCS)"],
        ["Grésillements ou son haché avec un DCS", "Polarité inversée", "Essaie N à la place de I, ou l'inverse"],
        ["Le relais ne répond pas", "Il exige un ton d'accès à l'émission", "Règle le ton d'émission sur celui du relais"],
        ["Le DTMF n'est jamais reconnu", "Identifiant incorrect, tons trop courts ou niveau trop faible", "Vérifie l'identifiant, allonge la durée des tons, rapproche les radios"],
        ["On entend les bips de l'autre", "Normal : le DTMF est audible", "Désactive la tonalité locale si le firmware le permet"],
    ], [2.2, 2.4, 3.2]), Sp(3)]
    s += [Note("Pas de confidentialité.", "CTCSS, DCS et DTMF ne chiffrent rien. Les échanges privés que tu entends en les captant ne se divulguent pas, et un code DTMF capté ne se rejoue jamais.")]
    return s
