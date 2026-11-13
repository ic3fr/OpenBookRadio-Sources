# -*- coding: utf-8 -*-
"""Communications sous l'eau (13/11/2026, demande de l'auteur) :
- fiche 21 « Sous l'océan » (chapitre Mer, résumé) : resume() ;
- fiche 48 « Communiquer sous l'eau » (chapitre Modes DATA, détail) : detail().
Vignettes : gen/gen_modvsisa.py (signaux de la rubrique « sons sous-marins » de VSISA)."""
from lib import *
from reportlab.platypus import CondPageBreak


def _penetration():
    rows = [["Fréquence", "Exemple", "Épaisseur de peau δ dans l'eau de mer", "En pratique"]]
    for f, ex, prat in ((10e6, "ondes courtes", "rien sous la surface : il faut une antenne hors de l'eau"),
                        (20e3, "VLF (stations des marines)", "reçu à une dizaine de mètres de profondeur"),
                        (82, "ELF (ZEVS)", "reçu à une centaine de mètres"),
                        (1e9, "UHF, Wi-Fi, GPS", "arrêté au premier centimètre")):
        d = 503 * (1 / (4 * f)) ** 0.5  # δ = 503 √(ρ / f), eau de mer ρ ≈ 0,25 Ω·m (σ ≈ 4 S/m)
        txt = f"{d * 100:.1f} cm".replace(".", ",") if d < 1 else f"{d:.1f} m".replace(".", ",")
        fs = f"{f / 1e6:g} MHz".replace(".", ",") if f >= 1e6 else (f"{f / 1e3:g} kHz" if f >= 1e3 else f"{f:g} Hz")
        rows.append([fs, ex, txt, prat])
    return rows


def resume():
    s = Fiche("21", 3, "21", "Sous l'océan", "Pourquoi la radio s'arrête à la surface, et comment on communique quand même sous l'eau : le résumé", "principes")
    s += [Note("En bref.",
               "L'eau de mer conduit l'électricité : elle avale les ondes radio en quelques centimètres. Sous l'eau, il ne reste que deux chemins : "
               "les <b>ondes radio très basses</b> (VLF et ELF), qui descendent de quelques mètres à une centaine de mètres, et le <b>son</b>, qui porte "
               "à des kilomètres, parfois à des milliers de kilomètres. Le détail, les fréquences et la façon d'écouter sont dans la fiche 48.")]
    s += [H("Jusqu'où descend une onde radio"), Tab(_penetration(), [1.3, 2.0, 2.0, 2.7]), Sp(2),
          P("L'épaisseur de peau δ est la profondeur où le signal ne garde plus qu'environ un tiers de sa force (δ = 503 √(ρ / f), ρ ≈ 0,25 Ω·m pour l'eau de mer). "
            "Avec un émetteur géant, on capte encore quelque chose à quelques δ. L'eau douce, cent fois moins conductrice, laisse passer bien plus loin.", st_cap)]
    s += [H("Les moyens de communiquer"), Tab([
        ["Moyen", "Sens", "Ce que c'est", "Ce qu'on peut écouter"],
        ["Radio VLF (15 à 30 kHz)", "terre → sous-marin", "Grandes stations des marines, antennes de plusieurs centaines de mètres, messages chiffrés et lents", "Oui : un fil long et une carte son, ou une clé SDR (fiche 48)"],
        ["Radio ELF (76 à 82 Hz)", "terre → sous-marin", "Quelques caractères par minute, jusqu'aux sous-marins en plongée profonde", "À peine : une grande boucle, loin du secteur"],
        ["Son (sonar, téléphone, modems)", "dans les deux sens", "Le son va à 1500 m/s sous l'eau : téléphone sous-marin vers 8 à 11 kHz, modems acoustiques, sonars", "Avec un hydrophone, dans l'eau (fiche 48)"],
        ["Antenne en surface", "dans les deux sens", "Le sous-marin remonte à l'immersion périscopique, ou laisse traîner une bouée ou un câble-antenne", "Comme la radio ordinaire (HF, satellites)"],
    ], [1.7, 1.3, 2.9, 2.1]), Sp(2)]
    s += Bul([
        "<b>Les animaux aussi</b> communiquent par le son : chants de baleines, clics de cachalots, sifflements de dauphins. Ils remplissent les enregistrements des hydrophones (fiche 48).",
        "<b>Pour entendre ces sons sans matériel</b> : la page VSISA du kit (fiche 9) en simule treize, du ping de sonar au chant de la baleine à bosse.",
    ])
    s += [Sp(3)] + NotesBox(3, "Notes personnelles")
    return s


def detail():
    s = Fiche("48", 6, "48", "Communiquer sous l'eau",
              "Stations VLF des marines, téléphone sous-marin, sonars, sons des animaux, hydrophone", "valeurs usuelles, à vérifier")
    s += [Note("En bref.",
               "Le résumé est dans la fiche 21. Ici : ce qu'on peut vraiment capter depuis la terre (les émetteurs VLF des marines, en continu, jour et nuit), "
               "les signaux acoustiques qu'un hydrophone entend dans un port ou au bord de mer, et comment les reconnaître sur le waterfall.")]
    s += [H("La radio vers les sous-marins : VLF et ELF")]
    s += [Img("mod_zevs.jpg", width=FW, max_h=30 * mm, caption="ZEVS à 82 Hz (simulation, fiche 6) : un trait fin à côté du 50 Hz du secteur et de ses harmoniques.")]
    s += [Tab([
        ["Indicatif", "Fréquence", "Lieu", "Remarque"],
        ["HWU", "18,3 et 21,75 kHz", "Rosnay (Indre, France)", "Marine nationale ; une des plus fortes en Europe"],
        ["FTA", "20,9 kHz", "Sainte-Assise (France)", "À vérifier : souvent coupée"],
        ["DHO38", "23,4 kHz", "Rhauderfehn (Allemagne)", "Très régulière : sert aussi aux moniteurs SID (fiche 49)"],
        ["GQD", "19,6 kHz", "Anthorn (Royaume-Uni)", "Même site que MSF (signal horaire, fiche 40)"],
        ["ICV", "20,27 kHz", "Tavolara (Sardaigne, Italie)", ""],
        ["JXN", "16,4 kHz", "Noviken (Norvège)", ""],
        ["NAA · NWC", "24,0 kHz · 19,8 kHz", "Cutler (États-Unis) · Exmouth (Australie)", "Reçues en Europe la nuit"],
        ["Alpha (RSDN-20)", "11,9 · 12,65 · 14,88 kHz", "Russie", "Radionavigation : des bips en séquence, sans message"],
        ["ZEVS", "82 Hz", "Péninsule de Kola (Russie)", "ELF ; l'équivalent américain (76 Hz) a fermé en 2004"],
    ], [1.3, 1.6, 2.4, 2.7]), Sp(2)]
    s += Bul([
        "<b>Le signal</b> : MSK de 50 à 200 bauds, chiffré. Sur le waterfall, une bande étroite (100 à 300 Hz) qui ne s'arrête jamais ; à l'oreille, un sifflement continu.",
        "<b>Écouter</b> : une carte son à 48 ou 96 kHz (elle va jusqu'à 24 ou 48 kHz) avec un fil de 10 à 30 m ou une boucle de 1 m, ou une clé SDR en échantillonnage direct (fiche 3), "
        "et un logiciel de spectre (SDR++, Spectrum Lab). Loin des alimentations à découpage : elles brouillent toute la bande (fiche 44).",
        "<b>À quoi ça sert</b> : vérifier la propagation VLF, suivre les éruptions solaires (la force de la station saute pendant une éruption, fiche 49), ou simplement voir les stations du monde entier sur un écran de 0 à 30 kHz.",
    ])
    s += [CondPageBreak(70 * mm), H("Le son : ce qu'un hydrophone entend")]
    s += [P("Sous l'eau, le son va à environ <b>1500 m/s</b> (quatre fois plus vite que dans l'air) et s'atténue peu. Vers 600 à 1200 m de profondeur, un « chenal » "
            "(le chenal SOFAR) le guide sur des milliers de kilomètres : les réseaux d'écoute des marines et des scientifiques y placent leurs hydrophones.")]
    s += [Img("mod_uqc.jpg", width=FW, max_h=30 * mm, caption="Téléphone sous-marin UQC (simulation, fiche 6) : une voix en bande latérale au-dessus de 8 kHz.")]
    s += [Tab([
        ["Signal", "Fréquences", "Ce qu'on voit et entend", "À savoir"],
        ["Téléphone sous-marin (UQC, « Gertrude »)", "Porteuse 8,0875 kHz, voix de 8,3 à 11,1 kHz (BLU)", "Une voix lointaine qui ondule et résonne (échos sur la surface et le fond)", "Portée de quelques kilomètres, entre navires et sous-marins"],
        ["Modems acoustiques (JANUS)", "9,44 à 13,6 kHz", "Des points qui sautent d'une fréquence à l'autre, en salves", "Norme de l'OTAN (2017) pour que les appareils de tous les pays se parlent : 80 bit/s en sauts de fréquence"],
        ["Balise d'enregistreur de vol (« boîte noire »)", "37,5 kHz", "Un « ping » par seconde, pendant 30 à 90 jours", "Pour retrouver un avion tombé en mer ; hors de la carte son ordinaire (il faut 96 kHz)"],
        ["Sonar actif", "1 à 100 kHz selon l'usage (vers 3,5 kHz pour les sonars de frégates)", "Un ping fort, une traînée (réverbération), puis l'écho faible", "Distance = 1500 × temps aller-retour / 2 ; le décalage Doppler donne la vitesse"],
        ["Hélice d'un navire", "Large bande, surtout sous 3 kHz", "Un souffle battu au rythme des pales, des raies fixes du moteur", "L'analyse du rythme (DEMON) compte les pales et les tours : elle reconnaît le navire"],
        ["Largueurs et transpondeurs", "8 à 16 kHz en général", "Des tonalités codées brèves", "Commandent la remontée d'un instrument scientifique posé au fond"],
    ], [1.9, 1.6, 2.2, 2.3]), Sp(2)]
    s += [Img("mod_sonar.jpg", width=FW, max_h=30 * mm, caption="Ping de sonar actif (simulation, fiche 6) : l'impulsion, sa réverbération, l'écho, puis un ping en balayage de fréquence.")]
    s += [CondPageBreak(70 * mm), H("Ce qui n'est pas une communication humaine")]
    s += [Img("mod_humpback.jpg", width=FW, max_h=30 * mm, caption="Chant de la baleine à bosse (simulation, fiche 6) : des notes avec leurs harmoniques, un thème qui revient.")]
    s += [Tab([
        ["Source", "Fréquences", "Ce qu'on voit et entend"],
        ["Baleine à bosse", "100 Hz à quelques kHz", "Un chant fait de gémissements et de cris, répété pendant des heures (les mâles, en hiver)"],
        ["Rorqual bleu · rorqual commun", "10 à 40 Hz · 18 à 25 Hz", "Des appels très graves, inaudibles sans accélérer l'enregistrement ; les « signaux à 20 Hz » du rorqual commun ont longtemps intrigué les marines"],
        ["Cachalot", "Clics larges", "Des clics réguliers, un par seconde, qui s'accélèrent en grincement près d'une proie ; des « codas » rythmées entre individus"],
        ["Dauphin · orque", "5 à 20 kHz · 0,5 à 2 kHz", "Sifflements qui montent et descendent (chaque dauphin a le sien) ; cris pulsés de l'orque, avec un saut de hauteur"],
        ["Phoque barbu", "Quelques kHz à quelques centaines de Hz", "Un long trille qui descend en spirale, sous la banquise au printemps"],
        ["Crevettes-pistolets", "Large bande", "Une friture continue : des milliers de claquements de bulles ; elle gêne les sonars près des récifs"],
        ["Le « Bloop » (1997)", "Quelques Hz à 50 Hz", "Un son très grave qui monte, entendu à des milliers de km : un iceberg qui se fissure"],
    ], [1.8, 1.9, 4.3]), Sp(2),
        P("Les sons des animaux et des navires sont simulés en fiche 6 et dans la page VSISA du kit (fiche 9) : treize sons sous-marins à écouter, avec leur waterfall.", st_cap)]
    s += [H("Écouter soi-même : un hydrophone simple (montage complet : fiche DIY21)")]
    s += Bul([
        "<b>Le capteur</b> : un disque piézo de buzzer (27 à 35 mm), soudé à un câble blindé, noyé dans un petit tube en plastique rempli de résine époxy ou de silicone, "
        "sans bulle d'air : la bulle renvoie le son au lieu de le laisser passer.",
        "<b>Le préampli</b> : le piézo veut une entrée à très haute impédance (1 à 10 MΩ) : un transistor à effet de champ (2N3819, J201) ou un amplificateur opérationnel monté en suiveur (fiche 59), sur pile 9 V.",
        "<b>L'enregistreur</b> : un enregistreur numérique, ou l'entrée micro d'un ordinateur à 48 kHz ; puis un logiciel de spectrogramme (Audacity, Spectrum Lab).",
        "<b>Où</b> : un ponton, une jetée, un lac (l'eau douce porte aussi le son) ; plonge le capteur à 1 ou 2 m, câble immobile pour éviter les frottements.",
        "<b>Sans matériel</b> : des hydrophones en direct ou en archives sont en ligne (NOAA, MBARI, Ocean Networks Canada).",
    ])
    s += [Note("Écouter seulement.", "Écouter sous l'eau est libre. N'émets pas de son puissant dans l'eau (haut-parleur immergé, faux sonar) : il dérange et peut blesser les animaux marins, "
                                      "et la loi protège les mammifères marins. Les messages des marines sont chiffrés : on les voit, on ne les lit pas.")]
    s += [Sp(2), P("Sources : NATO CMRE (norme JANUS), NOAA (hydrophones, Bloop), DOSITS (Discovery of Sound in the Sea, université de Rhode Island). Fréquences des stations VLF : listes d'écouteurs, à vérifier avant un essai.", st_cap)]
    s += [Sp(3)] + NotesBox(3, "Notes personnelles (stations VLF reçues, enregistrements)")
    return s
