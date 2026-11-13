# -*- coding: utf-8 -*-
"""Fiche 47 « Radioastronomie et radio naturelle VLF » (13/11/2026) : les signaux de l'espace et de la magnétosphère
qu'on peut écouter ou enregistrer, avec un matériel d'amateur. Ajoutée pour couvrir les signaux « sons de l'espace » de VSISA."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = Fiche("47", 6, "47", "Radioastronomie et radio naturelle VLF",
              "Le Soleil, Jupiter, la Voie lactée, l'hydrogène, les pulsars, et les sifflements de la magnétosphère : ce qu'un amateur peut capter", "valeurs usuelles")
    s += [Note("En bref.",
               "Le ciel et la Terre émettent eux-mêmes des ondes radio. Ce ne sont pas des messages : ce sont des <b>bruits naturels</b>, mais chacun a une forme reconnaissable "
               "sur le waterfall. Une partie s'entend avec un simple récepteur ondes courtes et un dipôle (le Soleil, Jupiter), une partie demande une parabole et un SDR "
               "(l'hydrogène, les pulsars), et la radio naturelle VLF se capte avec un fil, une carte son et beaucoup de calme électrique.")]
    s += [Img("mod_sun.jpg", width=FW, max_h=30 * mm, caption="Sursauts solaires de type III (simulation, fiche 6) : des traits qui tombent très vite des fréquences hautes vers les basses.")]
    s += [H("Le ciel en ondes courtes et en VHF")]
    s += [Tab([
        ["Source", "Où écouter", "Sur le waterfall et à l'oreille", "Matériel"],
        ["Soleil : sursauts de type III", "18 à 30 MHz (et au-dessus), de jour, surtout près du maximum du cycle solaire", "Un trait qui balaie très vite (quelques secondes) des hautes vers les basses fréquences ; un « chhhh » qui monte puis s'éteint",
         "Récepteur HF en AM ou BLU, dipôle ; réseau e-Callisto pour comparer"],
        ["Soleil : sursauts de type II", "Mêmes bandes", "Une bande qui descend lentement, en quelques minutes, souvent en double (fondamental et harmonique) : l'onde de choc d'une éjection de masse coronale",
         "Idem ; annonce souvent un orage géomagnétique un ou deux jours après (fiche 1)"],
        ["Jupiter (sursauts décamétriques)", "18 à 30 MHz, surtout vers 20,1 MHz, la nuit, quand Jupiter est haut et que la lune Io est bien placée", "Sursauts L : vagues de souffle de quelques secondes, comme le ressac ; sursauts S : crépitement de « pop-corn », des millisecondes",
         "Récepteur HF en AM, deux dipôles (projet Radio JOVE de la NASA) ; prévisions de l'heure avec le logiciel Radio-Jupiter Pro"],
        ["Bruit galactique", "Au-dessus de 20 MHz, partout, dans un lieu calme", "Un souffle de fond qui monte et descend sur 24 heures, maximum quand le centre de la Voie lactée (Sagittaire) passe au sud",
         "Antenne et récepteur stables, enregistrement de la force du bruit pendant des jours"],
    ], [1.5, 2.0, 2.6, 1.9]), Sp(2)]
    s += [H("Le ciel en UHF et en micro-ondes : il faut une parabole")]
    s += [Tab([
        ["Source", "Fréquence", "Ce qu'on obtient", "Matériel"],
        ["Raie de l'hydrogène", "1420,405752 MHz (21 cm)", "Après une moyenne de quelques minutes, une petite bosse au-dessus du bruit, décalée par le Doppler : on mesure la rotation de la Voie lactée",
         "Parabole de 1 à 3 m ou cornet, préampli faible bruit (LNA) avec filtre 1420 MHz, clé SDR, logiciel de moyenne (projets PICTOR, « H-line »)"],
        ["Pulsar (PSR B0329+54)", "Vers 400 MHz et 1420 MHz", "Une impulsion toutes les 0,714 s, cachée sous le bruit : on ne la voit qu'en additionnant des milliers de périodes ; les fréquences basses arrivent un peu plus tard (dispersion)",
         "Parabole de 3 m ou plus, longue intégration ; un défi pour clubs"],
        ["Signal « Wow! » (1977)", "1420 MHz", "Un signal étroit et fort, reçu pendant 72 s par le radiotélescope Big Ear (Ohio) et jamais revu", "Historique : on l'étudie dans les archives"],
        ["Sursaut radio rapide (FRB)", "400 MHz à 1,4 GHz", "Un flash de quelques millisecondes venu d'une autre galaxie, qui glisse des hautes vers les basses fréquences (dispersion)",
         "Grands radiotélescopes (CHIME, Parkes) : hors de portée de l'amateur, simulé en fiche 6 pour la forme"],
    ], [1.5, 1.4, 3.0, 2.1]), Sp(2)]
    s += [CondPageBreak(70 * mm), H("La radio naturelle VLF (0,3 à 30 kHz)")]
    s += [Img("mod_whistler.jpg", width=FW, max_h=30 * mm, caption="Sifflements (whistlers) (simulation, fiche 6) : des notes qui descendent, une à deux secondes chacune.")]
    s += [P("Un éclair émet surtout des ondes très basses, de l'ordre du kHz : c'est du son, mais sous forme d'onde radio. Une partie remonte le long des lignes du champ magnétique "
            "terrestre jusqu'à l'autre hémisphère ; d'autres sons naissent dans la magnétosphère elle-même. Il suffit de transformer l'onde en son : l'antenne va directement à l'entrée d'une carte son.")]
    s += [Tab([
        ["Son", "Ce qu'on entend", "Quand"],
        ["Sferics", "Des claquements secs : chaque éclair, jusqu'à des milliers de kilomètres", "Tout le temps, surtout l'été et l'après-midi"],
        ["Tweeks", "Des « ping » brefs qui finissent en petite note vers 1,8 kHz", "La nuit : le guide d'ondes entre le sol et l'ionosphère trie les fréquences"],
        ["Sifflements (whistlers)", "Une note qui descend en une à quelques secondes, parfois en écho", "Plus fréquents en fin de nuit et lors des orages magnétiques"],
        ["Souffle (hiss)", "Un souffle large, entre 1 et 5 kHz", "Activité magnétique, hautes latitudes"],
        ["Chœur de l'aube (dawn chorus)", "Des gazouillis qui montent, comme des oiseaux au petit matin", "Au lever du jour, pendant un orage magnétique (indice K de 5 ou plus)"],
    ], [1.7, 3.6, 2.7]), Sp(2)]
    s += Bul([
        "<b>Matériel</b> : un fil vertical ou une boucle de quelques mètres, un petit préampli à haute impédance (par exemple le kit INSPIRE de la NASA, ou un montage à transistor à effet de champ), "
        "un enregistreur ou un ordinateur avec une carte son à 48 kHz, et un logiciel de spectrogramme (Spectrum Lab, Audacity).",
        "<b>Le vrai problème : le 50 Hz.</b> Le secteur et ses harmoniques couvrent tout près des maisons. Il faut aller à plus de 1 km des lignes électriques, en pleine nature, avec tout sur piles.",
        "<b>Éruption solaire vue en VLF (SID)</b> : une éruption ionise d'un coup la couche D, de jour. Le signal d'un émetteur VLF lointain (par exemple DHO38 sur 23,4 kHz en Allemagne, "
        "ou GQD sur 19,6 kHz au Royaume-Uni) monte ou baisse brusquement pendant quelques dizaines de minutes. Un enregistrement de sa force sur la journée suffit à repérer les éruptions "
        "(moniteurs SID de l'université Stanford et de l'AAVSO).",
    ])
    s += [Note("Écouter seulement.", "Toute cette fiche est de l'écoute : aucune émission n'est nécessaire ni permise sur ces fréquences. La bande de 1400 à 1427 MHz est même protégée pour la radioastronomie : personne n'a le droit d'y émettre.")]
    s += [Sp(2), P("Sources : NASA Radio JOVE et INSPIRE ; réseau e-Callisto (ETH Zurich) ; AAVSO, programme SID ; Union radio-scientifique internationale (URSI). Fréquences usuelles, de mémoire, à vérifier avant un projet.", st_cap)]
    s += [Sp(3)] + NotesBox(3, "Notes personnelles (sursauts, sifflements, observations)")
    return s
