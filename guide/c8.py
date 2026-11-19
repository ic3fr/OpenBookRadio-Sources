# -*- coding: utf-8 -*-
from lib import *

V = "vérifié en partie"


def story():
    s = []
    # ------------------------------------------------------------- FICHE 43
    s += Fiche("43", 6, "43", "SigID", "Identifier un signal radio par ses tons (UV-K1, UV-K5 V3)", V)
    s += [Note("En bref.",
               "SigID est une petite application pour l'UV-K1 qui identifie le type de signal reçu (CW, RTTY, NAVTEX, FT8) et l'affiche. Elle ne décode pas le contenu : une fois le mode connu, le décodage se fait sur smartphone ou PC. "
               "Elle part de la base de l'application SelCall CCIR (overlay F4HWN, écrite pour Labs v6.0.0), qui mesure l'énergie de quelques tons avec l'algorithme de Goertzel sur l'audio échantillonné à 8 kHz. Contrainte principale : 4 Ko maximum une fois compilée."),
          Sp(4), Kpi([("4 Ko", "taille maximale"), ("8 kHz", "échantillonnage audio"), ("4 modes", "CW, RTTY, NAVTEX, FT8"), ("Goertzel", "analyse de quelques tons")])]
    s += [H("Quatre signatures à reconnaître"), Img("p54_0.png", width=FW * 0.95),
          P("Schéma illustratif : chaque mode laisse une empreinte différente dans le plan temps / fréquence audio.", st_cap)]
    s += [Tab([
        ["Mode", "Tons", "Débit et écart", "Repère temporel", "Où l'écouter"],
        ["CW", "1", "Ton allumé / éteint, vitesse variable", "Un trait dure environ trois points", "Bandes radioamateur"],
        ["RTTY", "2", "45,45 bd, écart 170 Hz (radioamateur) ; 50 bd, 425 ou 450 Hz (commercial, météo)", "Continu, Baudot 5 bits", "Bandes radioamateur, HF utilitaire (fiche 33)"],
        ["NAVTEX", "2", "100 bd, écart 170 Hz, CCIR 476 (SITOR-B)", "Créneau de 10 min par station, lettre A à 00:00 UTC, toutes les 4 h ; phasage d'au moins 10 s puis ZCZC", "518 kHz, 490 kHz, 4209,5 kHz (fiche 20)"],
        ["FT8", "8", "~6,25 bd, tons espacés de ~6,25 Hz", "Salve de 12,64 s toutes les 15 s (00, 15, 30, 45)", "7,074 ; 14,074 ; 21,074 ; 28,074 MHz (fiche 30)"],
    ], [0.8, 0.5, 2.5, 2.3, 1.9])]
    s += [H("La chaîne dans la radio"), Img("p55_0.png", width=FW * 0.95)]
    s += [H("Goertzel : mesurer un ton à peu de frais"),
          P("Une FFT complète demande trop de mémoire pour 4 Ko. L'algorithme de Goertzel calcule l'énergie d'une seule fréquence avec deux variables d'état et une multiplication par échantillon ; on en lance quelques-uns en parallèle, un par ton surveillé."),
          Tab([
              ["Notion", "À retenir"],
              ["Largeur d'un canal", "fs / N. À 8 kHz avec N = 160 : 50 Hz par canal, une mesure toutes les 20 ms"],
              ["Compromis", "Plus N est grand, plus c'est précis mais lent. NAVTEX (bit de 10 ms) impose un N court, FT8 (tons de 6,25 Hz) un N long"],
              ["Coût", "Un coefficient 2cos(2πk/N) par ton, puis s = x + c·s1 - s2 à chaque échantillon : possible en entiers"],
              ["Décision", "Comparer l'énergie des tons entre eux et au bruit, avec un seuil adaptatif"],
          ], [1.6, 6.4])]
    s += [H("Arbre de décision"), Img("p55_1.png", width=FW * 0.9),
          P("Le nombre de tons trie d'abord, puis le rythme sépare RTTY et NAVTEX, et la synchronisation sur 15 s confirme le FT8.", st_cap)]
    s += [H("Limites et difficultés"), Tab([
        ["Difficulté", "Piste"],
        ["RTTY et NAVTEX proches", "Même écart de 170 Hz : seul le rythme (45,45 ou 50 bd contre 100 bd) les distingue ; mesure sur plusieurs secondes"],
        ["FT8 très étroit", "Tons espacés de ~6,25 Hz : N long, analyse lente ; s'appuyer sur la structure de 15 s"],
        ["Signal faible", "Exiger plusieurs mesures concordantes, afficher « inconnu » en cas de doute"],
        ["Décalage d'accord", "Mesurer l'écart entre tons plutôt que leur valeur absolue"],
        ["Récepteur", "NAVTEX à 518 kHz et FT8 en HF supposent un récepteur ondes moyennes et courtes dans un mode adapté (Si4732)"],
        ["Taille", "Peu de tons surveillés, pas de gros tableaux, calculs en entiers"],
    ], [2, 6]), Sp(3), Tab([
        ["Mode identifié", "Décodage sur smartphone ou PC"],
        ["CW", "Décodeur Morse à partir du son"],
        ["RTTY", "Décodeur RTTY (écart et débit selon l'identification) : fiche 33"],
        ["NAVTEX", "Décodeur NAVTEX FEC 100 bd, texte entre ZCZC et NNNN : fiche 20"],
        ["FT8", "Application FT8 avec horloge bien synchronisée : fiche 30"],
    ], [2, 6]), Sp(3),
        Note("Pour aller plus loin.", "Ajouter d'autres modes (SelCall fiche 34, DTMF, SSTV, AIS, ATIS), afficher le niveau, la durée et le débit mesuré, tester sur des références connues (NAVTEX 518 kHz, balises). Cette fiche donne le principe, pas le code : les valeurs de N, les seuils et les touches sont à adapter à ta version.")]

    # ------------------------------------------------------------- FICHE 45
    import cdata2
    s += cdata2.radars()
    s += Fiche("45", 6, "45", "Sig Finder", "Radiogoniométrie sur UV-K1 / UV-K5 V3 (application de Fusion)", V)
    s += [Note("En bref.",
               "Sig Finder est une application overlay de Fusion (F4HWN v7, fiche K11) qui aide à trouver la direction d'une porteuse : balise d'une chasse au renard, brouilleur, ou radioralliement à 121,5 / 243 MHz d'une balise de détresse. Son indication principale n'est pas le niveau absolu mais le nombre de dB sous le niveau le plus fort récent. "
               "Elle reconnaît aussi la tonalité balayée vers le bas d'un radioralliement et affiche ELT. Réception seule."),
          Sp(4), Kpi([("dB sous le pic", "indication principale"), ("2 modes", "FOLLOW et SWEEP"), ("121,5 / 243", "MHz, radioralliement"), ("F + 7", "lancement")])]
    s += [H("Principe : se rapprocher par comparaison"), Img("p57_0.png", width=FW * 0.95),
          P("En FOLLOW, le pic mémorisé redescend à vitesse choisie : si l'écart en dB s'agrandit, on s'éloigne. En SWEEP, le pic reste figé jusqu'à ce qu'on appuie sur M.", st_cap)]
    s += [H("Préparer et lancer"), Tab([
        ["Étape", "Détail"],
        ["Installer", "Avec UV Studio, la version de l'application correspondant au firmware (fiche K03)"],
        ["Régler le VFO", "AM pour 121,5 / 243 MHz, sinon la modulation adaptée"],
        ["Lancer", "F + 7"],
        ["Navigation", "Selon SetNav : UP / DOWN sur UV-K5 V3, LEFT / RIGHT sur UV-K1 (UP/LEFT et DOWN/RIGHT désignent les touches équivalentes)"],
    ], [1.6, 6.4])]
    s += [H("FOLLOW et SWEEP"), Tab([
        ["Mode", "Comportement", "Usage"],
        ["FOLLOW", "Le pic décroît à une vitesse réglable : 0,5 ; 1 ; 2 ou 4 dB/s", "On se déplace vers la source"],
        ["SWEEP", "Le pic est conservé ; M le remet à zéro pour un nouveau relèvement", "Relèvement depuis un point fixe"],
    ], [1.2, 4.2, 2.6]), Sp(3),
        P("<b>Atténuateur automatique.</b> Près de la source, le signal peut saturer le récepteur. L'atténuateur ajoute de l'atténuation avant la saturation et la retire quand le signal faiblit ; on peut aussi la régler à la main (touche 3 ou UP/LEFT et DOWN/RIGHT)."),
        P("<b>Reconnaître un radioralliement : ELT.</b> Sig Finder détecte la tonalité qui descend en balayage et affiche ELT. Les modes audio coupé et écoute le détectent ; le mode bips de proximité non, car il coupe le son entre les bips.")]
    s += [Img("p58_1.png", width=FW * 0.8)]
    s += [H("Les touches"), Tab([
        ["Touche", "Action"],
        ["1", "Bascule FOLLOW / SWEEP et remet le pic à zéro"],
        ["2 ou F puis 2", "Mode audio suivant ou précédent : coupé, bips de proximité, écoute normale, écoute USB"],
        ["3, UP/LEFT, DOWN/RIGHT", "Change le pas d'atténuation et passe en manuel ; F puis 3 : pas précédent"],
        ["4", "Active ou coupe l'atténuation automatique"],
        ["5 ou F puis 5", "Vitesse de décroissance du pic en FOLLOW (0,5 ; 1 ; 2 ; 4 dB/s)"],
        ["6", "Rétroéclairage maintenu, ou temporisation normale"],
        ["M", "Remet le pic à zéro ; en SWEEP, démarre un nouveau balayage"],
        ["Maintenir F", "Verrouille ou déverrouille le clavier de l'application"],
        ["EXIT", "Quitte l'application (clavier déverrouillé)"],
    ], [2.2, 5.8]), Sp(2),
        P("Sont enregistrés : mode, audio, atténuation, atténuation auto, vitesse de décroissance, rétroéclairage.", st_cap)]
    s += [H("Conseils de terrain"), Img("p58_0.png", width=FW * 0.7)]
    s += Bul([
        "SWEEP pour relever une direction, puis FOLLOW pour avancer vers la source.",
        "Réduis l'atténuation à la main si le signal est faible ; laisse-la en automatique près de la source.",
        "Plusieurs relèvements depuis des points différents : le croisement donne la position.",
        "Verrouille le clavier (maintenir F) pour éviter les appuis involontaires en marchant.",
    ])
    s += [Note("Attention.", "N'émets jamais de radioralliement d'essai sur 121,5, 243 ou 406 MHz : ce sont des fréquences de détresse surveillées. Sig Finder est un outil de réception.")]
    return s
