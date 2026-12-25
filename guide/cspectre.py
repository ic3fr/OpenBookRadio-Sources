# -*- coding: utf-8 -*-
"""Fiche (essai) : l'analyseur de spectre F + 5 du firmware de base (Fusion F4HWN), hérité du spectre de fagci."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("k07", 9, "K07", "Analyseur de spectre (F + 5)",
               "Le spectre du firmware de base : principe, lecture de l'écran, touches, réglages et bons usages",
               "manuel F4HWN, vérifié en ligne")
    s += [Note("En bref.",
               "<b>F + 5</b> ouvre l'analyseur de spectre : la radio balaye une fenêtre de fréquences autour de celle du VFO et dessine une barre par fréquence. "
               "Une barre qui monte au-dessus du seuil, c'est un émetteur actif : la radio s'arrête dessus et le fait entendre. "
               "Cette fonction existe depuis les premiers firmwares libres de l'UV-K5 : elle a été écrite par <b>fagci</b> (Mikhail), reprise par egzumer, puis largement retravaillée par F4HWN dans Fusion. "
               "Elle est donc présente dans Fusion et dans les firmwares qui en dérivent (GOGUFW, Brass). Sonic et Falcon ont leurs propres spectres (fiches K11 et K12).")]

    s += [Sp(2), Note("Depuis la v8 (22 décembre 2026) : une application à installer.",
               "Dans Fusion v8, l'analyseur n'est plus dans le firmware : c'est l'application <b>Spectrum</b>. Installe-la avec UV Studio (fiche 8), sinon <b>F + 5</b> n'ouvre rien. Les écrans et les touches décrits ici ne changent pas, et elle reprend tes anciens réglages au premier lancement. "
               "Dans Fusion v7, GOGUFW et les versions d'avant, il reste intégré ; dans Brass, c'est aussi une application.")]
    s += [Sp(3), H("1. Comment ça marche")]
    s += [P("La radio n'a <b>qu'un seul récepteur</b>. Pour dessiner le spectre, elle fait comme un analyseur de spectre « à balayage » de laboratoire : "
            "elle se règle sur une première fréquence, mesure la force du signal reçu (le <b>RSSI</b>), passe à la fréquence suivante, et ainsi de suite jusqu'au bout de la fenêtre, puis recommence. "
            "Chaque mesure devient une barre. Le sens du balayage s'inverse à chaque passage pour ne pas favoriser un côté.")]
    s += [Img("spectre_f5_principe.png", width=FW, max_h=44 * mm,
              caption="Un balayage : chaque barre est mesurée à son tour. Un signal permanent est toujours vu ; un signal très bref n'est vu que si la radio passe sur sa fréquence au bon moment.")]
    s += [Tab([
        ["Ce que ça permet", "Ce que ça ne permet pas"],
        ["Voir d'un coup d'œil quelles fréquences sont actives autour de toi (relais, PMR, aviation, balises, LPD…)", "Voir toute une bande en même temps : un seul récepteur, donc une fréquence à la fois"],
        ["Trouver une fréquence inconnue, puis l'écouter (PTT)", "Attraper à coup sûr une émission très brève (télécommande, capteur, rafale de données)"],
        ["Comparer des niveaux, chercher un brouillage, régler une antenne à l'oreille et à l'œil", "Mesurer une puissance exacte : les dBm sont indicatifs"],
        ["Travailler sur une plage choisie (ScnRng, section 4)", "Remplacer une clé SDR, qui voit toute une bande en continu (fiche 3)"],
    ], [4.0, 4.0])]
    s += [P("Une clé SDR calcule le spectre d'un bloc entier de fréquences à la fois (par transformée de Fourier, FFT) : elle ne rate pas les signaux brefs, mais demande un ordinateur ou un téléphone. "
            "Le spectre de la radio est autonome, dans la poche. Plus la fenêtre est large et le nombre de barres grand, plus un balayage est long, et plus un signal bref a de chances d'être manqué.", st_cap)]

    s += [CondPageBreak(80 * mm), H("2. Lire l'écran")]
    s += [P("Appuie sur <b>F</b> puis <b>5 NOAA</b>. La fréquence du VFO ou de la mémoire en cours devient la <b>fréquence centrale</b> du balayage.")]
    s += [Img("spectre_f5_ecran.png", width=FW, max_h=82 * mm,
              caption="Schéma de l'écran du spectre (dessiné pour ce guide : la disposition exacte change selon la version du firmware).")]
    s += [H("3. Le seuil : AUTO ou MANUEL")]
    s += [P("La radio s'arrête sur une fréquence quand sa barre dépasse le <b>seuil de déclenchement</b> (la ligne pointillée). Un appui court sur <b>M</b> passe d'un mode à l'autre ; l'indicateur en haut à gauche montre le mode actif.")]
    s += [Tab([
        ["Indicateur", "Mode", "Comment le seuil est fixé"],
        ["A:WEAK", "AUTO, peu sensible", "12 dB au-dessus du bruit de fond mesuré : moins de fausses ouvertures"],
        ["A:NORM", "AUTO, normal (par défaut)", "8 dB au-dessus du bruit de fond"],
        ["A:STRG", "AUTO, très sensible", "5 dB au-dessus du bruit de fond"],
        ["M rssi/seuil", "MANUEL", "Tu fixes le seuil toi-même avec * / F (pas de 1 dB) et l'échelle verticale (dbMax) avec 3 / 9"],
    ], [1.6, 2.2, 4.2])]
    s += Bul([
        "Une flèche suit l'indicateur AUTO : <b>&gt;</b> balayage de gauche à droite, <b>&lt;</b> de droite à gauche (exemple : A:NORM&gt;).",
        "En AUTO, les touches 3 / 9 changent de profil (WEAK, NORM, STRG). Le seuil suit le bruit de fond et se recalcule à chaque ouverture.",
        "Si le bruit de fond est élevé ou instable (ville, antenne proche d'un ordinateur…) et que AUTO n'arrive pas à se caler, passe en <b>MANUEL</b> et règle le seuil toi-même : c'est fait pour ça.",
        "En MANUEL, la courbe est dessinée sans lissage : les pics étroits correspondent mieux au RSSI réel utilisé pour le déclenchement.",
    ])

    s += [CondPageBreak(70 * mm), H("4. Les touches")]
    s += [Tab([
        ["Touche", "Action"],
        ["1 / 7", "Augmente / diminue le pas de fréquence entre les barres"],
        ["2 / 8", "Augmente / diminue le pas utilisé pour déplacer la fenêtre avec UP / DOWN"],
        ["3 / 9", "MANUEL : échelle verticale (dbMax). AUTO : profil WEAK, NORM, STRG"],
        ["4", "Change le nombre de barres (canaux) du graphique"],
        ["5", "Saisie de la fréquence basse du balayage, en MHz (* = virgule)"],
        ["6", "Change la largeur du récepteur utilisée pour écouter un signal"],
        ["0", "Change la modulation : FM, AM, USB"],
        ["* / F", "Monte / baisse le seuil par pas de 1 dB (actif en MANUEL ; en AUTO, le suivi automatique le remplace au balayage suivant)"],
        ["M court · M long", "Mode AUTO / MANUEL · remet le spectre aux réglages par défaut"],
        ["UP / DOWN", "Déplace la fenêtre en fréquence. Pendant une réception : arrête l'écoute et reprend le balayage dans ce sens. Sur l'UV-K1, ce sont LEFT / RIGHT selon SetNav"],
        ["Touche latérale 1", "Exclut la fréquence en cours du balayage"],
        ["Touche latérale 2", "Allume ou éteint le rétroéclairage"],
        ["PTT", "Passe en surveillance détaillée de la dernière fréquence reçue (n'émet pas)"],
        ["EXIT", "Enregistre les réglages du spectre et revient à l'écran précédent"],
    ], [2.0, 6.0])]
    s += [H("Surveillance détaillée (après PTT)")]
    s += Bul([
        "Elle affiche la fréquence reçue en grand, avec les valeurs de gain du récepteur en bas : <b>LNAs</b> et <b>LNA</b> (amplificateurs faible bruit), <b>PGA</b> (amplificateur à gain programmable).",
        "<b>M</b> passe d'une valeur à l'autre, <b>UP / DOWN</b> la modifie. Ce sont des valeurs de diagnostic en direct, pilotées par la commande automatique de gain : elles ne sont pas enregistrées.",
        "<b>Touche latérale 1</b> : mode moniteur, le squelch reste ouvert pour entendre la fréquence en continu.",
        "<b>EXIT</b> revient au spectre ; un second EXIT enregistre et quitte.",
    ])

    s += [CondPageBreak(60 * mm), H("5. Balayer une plage précise (ScnRng)")]
    s += [P("Pour regarder une bande précise (par exemple 446,000 à 446,200 MHz pour la PMR446), le spectre peut utiliser la plage de balayage du VFO :")]
    s += Bul([
        "1. En mode fréquence, règle le VFO du haut et celui du bas sur les deux limites de la plage.",
        "2. Appui long sur <b>5 NOAA</b> : l'étiquette <b>ScnRng</b> apparaît.",
        "3. <b>F + 5</b> : le spectre s'ouvre directement sur cette plage (sinon, appui long sur * SCAN lance un balayage classique de la plage).",
        "4. Appui long sur 5 NOAA, EXIT ou un changement de VFO quitte le mode ScnRng.",
    ])
    s += [P("Avec ScnRng, la liste des fréquences exclues du spectre est limitée à 15. Ouvrir le spectre depuis ScnRng ne change plus le pas et le nombre de barres enregistrés : c'est la plage qui fixe la fenêtre.", st_cap)]

    s += [H("6. Réglages gardés à la sortie")]
    s += [Tab([
        ["Gardé quand on quitte avec EXIT", "Non gardé"],
        ["Pas entre les barres (1 / 7), nombre de barres (4), largeur d'écoute (6), mode AUTO ou MANUEL, profil AUTO, seuil en MANUEL",
         "Échelle verticale dbMax, position de la fenêtre, pas de déplacement UP / DOWN, modulation, rétroéclairage, liste des fréquences exclues, valeurs LNAs / LNA / PGA"],
    ], [4.0, 4.0])]

    s += [CondPageBreak(50 * mm), H("7. Bons usages")]
    s += Bul([
        "<b>Chercher une fréquence active</b> : centre le VFO sur la bande (par exemple 145,500 MHz), garde AUTO NORM, attends quelques balayages : les pics qui reviennent sont des émetteurs.",
        "<b>Écouter les données brèves</b> (capteurs 433 MHz, télécommandes) : réduis la fenêtre et le nombre de barres, ou utilise plutôt une clé SDR et rtl_433 (fiche 23).",
        "<b>Écarter les faux signaux</b> : une fréquence qui « sonne » toujours (bruit d'un ordinateur, harmonique de la radio) s'exclut avec la touche latérale 1.",
        "<b>Aviation et pas de 8,33 kHz</b> : les versions récentes arrondissent mieux les fréquences au pas aviation.",
        "<b>Comparer deux radios</b> : les niveaux, le bruit de fond et les valeurs LNA / PGA d'une UV-K5 V3 ou d'une UV-K1 (puce BK4829) ne se comparent pas à ceux des anciennes radios (puce BK4819) : chaque puce a son étage d'entrée et son échelle de RSSI.",
        "<b>Écouter seulement</b> : le spectre n'émet jamais. PTT ouvre la surveillance détaillée, sans émission.",
    ])
    s += [Sp(2), P("Sources : manuel F4HWN en français, pages « Analyseur de spectre » et « Scan » (armel.github.io) ; README d'egzumer (spectre de fagci, F + 5) ; "
                   "Wikipédia, « Spectrum analyzer » (analyseur à balayage et analyseur FFT). Voir aussi les fiches K08 (Fusion), 3 (clé SDR) et 19 (rtl_433).", st_cap)]
    s += [Sp(3)] + NotesBox(5)
    return s
