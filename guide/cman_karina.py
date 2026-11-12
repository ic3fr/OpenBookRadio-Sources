# -*- coding: utf-8 -*-
"""M07 : manuel du firmware Karina (autumn rain) pour UV-K5 (V3), UV-K1 et UV-K1(8), version du 21.08.2026,
traduit du russe en entier. Écrans du manuel repris ; photos de radios (logo Quansheng) et image à texte russe non reprises."""
from lib import *

CH = 13
TRAD = ("Traduction française intégrale réalisée pour ce guide, fidèle au texte russe d'origine. Les noms de touches, de menus et "
        "les messages de l'écran restent en anglais, comme sur la radio. En cas de doute, le texte d'origine fait foi.")

# les 104 codes DCS, dans l'ordre : la balise F+2 émet le code qui correspond au niveau reçu (−120 dBm pour le premier, puis +1 dBm par code)
DCS = ("023 025 026 031 032 036 043 047 051 053 054 065 071 072 073 074 114 115 116 122 125 131 132 134 143 145 152 155 156 162 165 172 174 "
       "205 212 223 225 226 243 244 245 246 251 252 255 261 263 265 266 271 274 306 311 315 325 331 332 343 346 351 356 364 365 371 411 412 "
       "413 423 431 432 445 446 452 454 455 462 464 465 466 503 506 516 523 526 532 546 565 606 612 624 627 631 632 654 662 664 703 712 723 "
       "731 732 734 743 754").split()


def I(n):
    return "man_karina_%02d.jpg" % n


def T2(rows, fr=(1.6, 6.4), h=("Touche", "Action")):
    return Tab([list(h)] + rows, list(fr))


def _dcs():
    assert len(DCS) == 104
    n = 26
    rows = [["DCS", "dBm"] * 4]
    for i in range(n):
        r = []
        for c in range(4):
            k = c * n + i
            r += [DCS[k], "%d" % (-120 + k)]
        rows.append(r)
    return Tab(rows, [0.9, 1.1] * 4, bold_first=False)


def m07():
    s = Fiche("m07", CH, "M07", "Manuel Karina (autumn rain)",
              "Manuel du firmware Karina pour UV-K5 (V3), UV-K1 et UV-K1(8), traduit du russe",
              "manuel 21.08.2026, traduit")
    s += [H("Ce manuel"), Tab([["Point", "Détail"],
        ["Firmware", "Karina (autumn rain) v3 pour Quansheng UV-K5 (V3), UV-K1 et UV-K1(8), basé sur le firmware de fagci. Version du firmware au moment de la traduction : 2026.11.02. Livret AltFw du guide (« Karina en détail »)."],
        ["Manuel", "« Описание прошивки KARINA (autumn rain) », version du 21.08.2026 (le numéro de version est le jour et le mois de sortie), 32 pages, en russe. Une version anglaise est aussi dans le dépôt."],
        ["Dépôt", "github.com/autumn1rain/karina-v3-k1 (manuel, guide d'installation, CHIRP)"],
        ["Licence", "Apache 2.0 (dépôt du projet)."],
        ["Images", "Écrans du manuel d'origine. Les photos des radios (avec la marque du fabricant) ne sont pas reprises."],
        ["Traduction", TRAD]], [1.9, 6.1]), Sp(3)]
    s += [Note("En tête du manuel.", "« Alors, tu l'as cassée ? C'est le moment d'ouvrir le manuel. » Les ajouts, précisions et nouveautés sont "
               "surlignés en couleur dans l'original. <b>!!! SAUVEGARDE LES CALIBRATIONS D'USINE !!!</b> Après le flashage, il faut "
               "recharger les calibrations, puis faire une remise à zéro : menu → reset → vfo."),
          Note("Note du guide.", "Karina ouvre l'émission sur toutes les bandes et propose un brouilleur de voix, des balises automatiques et un "
               "« randomiseur » d'émission. Ce guide sert à écouter : n'émets que là où ta licence le permet (fiche R01), et le brouillage "
               "de la voix est interdit dans beaucoup de pays.")]

    # ------------------------------------------------------------------ 1
    s += [H("1. L'écran principal")]
    s += [Img(I(3), width=FW * 0.95, max_h=40 * mm), Sp(1), Img(I(4), width=FW * 0.95, max_h=40 * mm), Sp(2)]
    s += [T2([
        ["1", "<b>Ligne d'état</b>. Symboles possibles : <b>S</b> économie d'énergie active (section 2, point 14) ; <b>L</b> clavier verrouillé "
              "(Lock, section 3, F long) ; <b>F</b> passage en mode fonction (section 3, F court) ; <b>DW</b> double écoute (section 2, point 17) ; "
              "<b>A</b> réglage automatique du sous-ton de la dernière réception (section 3, F + 0 très long) ; <b>D</b> volume dynamique "
              "(section 3, 9 long) ; <b>r</b> randomiseur de fréquence et de puissance (section 3, F + 8 très long) ; <b>RXTX</b> balise "
              "automatique (section 3, points 1, 2, 3) ; <b>x</b> capture de fréquence en arrière-plan (section 3, 1 long). Pendant la réception "
              "d'un signal avec sous-ton, la ligne d'état affiche le ton analogique CTCSS (en nombre) ou le code numérique DCS (du type D125)."],
        ["2", "Choix du récepteur, activité, mode VFO/MR."],
        ["3", "Indicateur de la dernière réception, écart de fréquence de la dernière réception (× 10 Hz)."],
        ["4", "<b>Paramètres du canal</b>. Symboles possibles : <b>ATT 1, ATT 2</b> atténuateur (marche, changement, arrêt rapides : *) ; "
              "<b>DCS, CT</b> type de sous-ton réglé (section 2, point 4) ; <b>HIGH, MID, LOW</b> puissance actuelle (changement rapide : 6 long) ; "
              "<b>R</b> mode inverse (8 long) ; <b>12,5k, 25k</b> largeur de bande du canal (changement rapide : F + 7) ; <b>SCR</b> brouilleur "
              "analogique (2.3, menu principal, point 11)."],
        ["5", "Échelle du S-mètre."],
        ["6", "Choix du récepteur, activité, mode VFO/MR."],
        ["7", "Réception RX, émission TX."],
        ["8", "Indicateur de charge de la batterie."],
        ["9", "Nom de la mémoire, ou fréquence."],
        ["10", "Liste de scan attribuée (premier ou second symbole) ; un symbole pour « le canal est dans les deux listes », un autre pour « dans aucune »."],
        ["11", "Niveau du signal au S-mètre."],
        ["12", "Modulation AM / FM / SSB (changement : 7 long)."],
    ], h=("Repère", "Signification"))]

    # ------------------------------------------------------------------ 2
    s += [H("2. Menu"), P("<b>2.1. Navigation dans le menu.</b> Elle se fait avec les flèches ▲ / ▼, ou en tapant directement le numéro du point au "
                          "clavier (01, ou 22…). <b>Attention !!!</b> Les points 2, 3, 4, 5, 6, 7, 8, 9, 10, 26 et 39 se règlent séparément pour les "
                          "voies A et B et pour chaque plage de fréquences (bande)."),
          P("<b>2.2. Plages de fréquences de travail (bandes)</b> : 1,00000 – 108,99990 MHz ; 109,00000 – 139,99990 MHz ; 140,00000 – 199,99990 MHz ; "
            "200,00000 – 279,99990 MHz ; 280,00000 – 399,99990 MHz ; 400,00000 – 669,99990 MHz ; 700,00000 – 3200,99990 MHz. La précision de la "
            "fréquence dépend du pas réglé au point 2 (Step)."),
          P("<b>2.3. Menu principal.</b>")]
    s += [T2([
        ["1. Sql", "Sensibilité du silencieux, à la fois pour la voie du haut (A) et du bas (B) (voir aussi le point 35)."],
        ["2. Step", "Pas de fréquence (PO = 5/10 ; Satcom, aviation = 5/25 ; le reste = 6,25/12,5)."],
        ["3. Power", "Puissance de l'émetteur : High / Middle / Low."],
        ["4. R_DCS", "Sous-ton numérique codé en réception (Digital-Coded Squelch) : s'il est activé, le silencieux ne s'ouvre qu'à la réception de ce sous-ton (en FM seulement)."],
        ["5. R_CTCS", "Sous-ton analogique en réception (Continuous Tone-Coded Squelch System) : s'il est activé, le silencieux ne s'ouvre qu'à la réception de ce sous-ton (en FM seulement)."],
        ["6. T_DCS", "Sous-ton numérique codé en émission : s'il est activé, la radio émet ce ton (en FM seulement)."],
        ["7. T_CTCS", "Sous-ton analogique en émission : s'il est activé, la radio émet ce ton (en FM seulement)."],
        ["8. Shift", "Sens du décalage de la fréquence d'émission (écart réception / émission) : + / – / upc (upconverter, avec un convertisseur abaisseur)."],
        ["9. Offs", "Valeur du décalage de la fréquence d'émission."],
        ["10. W/N", "Bande passante utilisée : 25 kHz Wide (large) ; 12,5 kHz Narrow (étroite)."],
        ["11. Scrambl", "Brouilleur analogique : transforme le signal de voix en modifiant ses paramètres d'amplitude, de fréquence et de temps dans diverses combinaisons (1 à 10 : masque la voix ; 11 à 20 : change la hauteur de la voix)."],
        ["12. BusyCL", "Blocage de l'émission sur un canal occupé : tant que la radio reçoit un signal, l'appui sur PTT n'émet pas."],
        ["13. Mem_ch", "Enregistrement de la fréquence et des réglages dans une mémoire. Tout changement de réglage du canal actif (en mode canaux) n'est gardé que s'il est confirmé par ce point du menu ; sinon, après un changement de canal ou un arrêt / redémarrage de la radio, les réglages reviennent aux valeurs enregistrées."],
        ["14. Save", "Économie de batterie (rapport entre temps actif et sommeil). MAX : économie maximale × 10. L'économie est maximale avec Save = Max et DW = OFF. Optimal : 1:3. En marche, le symbole S apparaît de temps en temps dans la ligne d'état (voir aussi le point 25 Roger, Roger = 5)."],
        ["15. VOX", "Émission déclenchée par la voix (1 à 10 : sensibilité du micro). En entrant dans le menu « M », le VOX est bloqué pour ne pas se déclencher à l'appui des touches."],
        ["16. Light", "Rétroéclairage de l'écran, réglé en 2 étapes, durée puis luminosité. <b>Durée</b> : OFF occultation totale (même les diodes RX/TX restent éteintes) ; KEY comme OFF, mais les touches avant allument 5 s ; 2, 5, 10, 20 s, 2 min : durée d'éclairage, qui ne s'éteint qu'à la fin de la réception ; ON éclairage permanent. <b>Luminosité</b> : bri 0 à 7. Pour régler, choisis la durée, puis reviens dans Light pour la luminosité."],
        ["17. DW", "Double écoute des voies A et B. Chan_A / Chan_B : DW en marche. SCAN : la voie active A / B reste en service, l'autre scanne les canaux de la liste de scan active. OFF : arrêt. <b>Attention</b> : la capture en arrière-plan (touche 1 longue) active automatiquement DW = ON (la fréquence capturée s'affiche dans VFO-B)."],
        ["18. Beep", "Signaux sonores à la mise en marche, à batterie faible et à la détection d'une fréquence en capture d'arrière-plan (l'appui des touches n'est pas sonorisé)."],
        ["19. TxTime", "Limite de durée d'émission continue et de fonctionnement de la balise."],
        ["20. Scan", "Mode d'arrêt et de reprise du scan (s'applique aussi à l'analyseur de spectre). CO : reprise après disparition de la porteuse (optimal). TO : reprise après une pause de 5 s (dans le spectre, un signal fort peut disparaître ou bloquer de temps en temps, « effet de gel »). SE : arrêt complet après détection d'un signal ; ▲/▼ reprennent le scan (avec SE, dans le spectre, les fréquences déjà « au butin » ne sont pas recherchées à nouveau)."],
        ["21. Name", "Style d'affichage des canaux : NAME nom, CHAN canal, FREQ fréquence, NAME+F nom + fréquence."],
        ["22. STE", "Supprime le souffle ou le « pschitt » en fin d'émission (au relâchement du PTT, un court ton de 55 Hz est émis, qui signale aux autres radios la fin d'émission et la coupure du son)."],
        ["23. Mic", "Sensibilité du micro. 0 : micro sensible sans seuil (optimal avec tx_filt = 1-2) ; 1 : minimale (tx_filt = 0-1) ; 2 : moyenne (tx_filt = 1) ; 3 : renforcée (mieux pour le lointain, écho de près ; tx_filt = 1) ; 4 : renforcée conseillée (pour un endroit calme, tx_filt = 1) ; 5 : MAX (le bruit ambiant s'entend ; tx_filt = 1)."],
        ["24. SList", "Choix de la liste de scan 1 / 2 / 3 (3 : scan de tous les canaux en mémoire). L'ajout ou le retrait du canal actif dans une liste (seulement les listes 1 et 2) se fait par F + 1 depuis l'écran principal (le symbole du repère 10 apparaît ou disparaît). Avec SList 3 actif, aucun ajout ni retrait. De plus, F + 9 permet de choisir 2 canaux prioritaires de scan (voir « Fonctions des touches », 9 CALL)."],
        ["25. Roger", "Bip de fin d'émission (2 variantes au choix). Roger 3 à 55 : fonctions d'essai, à ne pas parcourir sans besoin. Roger 3 : capture automatique de plus longue portée (voir « Fonctions des touches ») ; Roger 4 : atténuateur automatique coupé (OFF) ; Roger 5 : économie d'énergie améliorée et accélération (bascule DW, mesure des sous-tons, contrôle du silencieux en powersave), autre algorithme ; Roger 6 : correction inverse de la fréquence TX par l'AFC (correction Doppler) ; Roger 7 : correction directe de la fréquence TX par l'AFC (après une réception, la radio retient l'écart de fréquence et corrige l'émission ; EXIT annule la correction) ; Roger 8 : CAG logicielle de l'AM fix en FM."],
        ["26. Modulat", "Modulation FM / AM / SSB (FM par défaut ; AM et SSB en réception seulement)."],
        ["27. AM_fix", "CAG AM pour mieux recevoir l'AM (quand elle est active, en mode « capture de fréquence » du spectre, les registres ne se règlent pas si la modulation est l'AM)."],
        ["28. AMf_lvl", "Niveau de la CAG AM (réduit le bruit dans certains cas)."],
        ["29. LNA_hi", "Amplificateur à faible bruit (mieux vaut le couper en cas de fortes perturbations). Coupé, le spectre est « plat » ; en marche, il « s'anime ». Voir aussi la valeur MAN dans les registres de l'analyseur de spectre."],
        ["30. rx_filt", "Tonalité du signal reçu (1 : renforce les graves ; 2 et 3 : réduisent les graves et renforcent les aigus ; 3 optimal)."],
        ["31. tx_filt", "Modulation en émission (préréglage du registre Tx3k). 0 : origine ; 1 : réduite (optimal) ; 2, 3 : augmentée, avec risque de sifflement et de claquement du silencieux chez le correspondant. En cas de problème, mets les points 30 et 31 à 1, redémarre la radio, puis remets à 0."],
        ["32. Del_ch", "Effacement d'une mémoire."],
        ["33. Reset", "Remise à zéro. VFO : réglages de la radio et des plages VFO. ALL : tous les réglages, y compris l'effacement des canaux (les calibrations ne sont pas touchées)."],
        ["34. Re-name", "Renommer un canal (* : caractère suivant). Un canal enregistré sans nom s'affiche « ,,,,,,,,, » pendant le scan ; pour donner un nom, fais défiler les caractères vides avec *."],
        ["35. Preset", "Préréglage de travail chargé par défaut (0, 1, 2). Chaque préréglage a ses propres calibrations et sa propre configuration ! Au premier chargement de chaque préréglage, fais un effacement complet (mise en marche en tenant PTT + EXIT), puis charge les calibrations et la configuration (si besoin) et règle tous les points nécessaires. Pour changer vite de préréglage : allume la radio en tenant la touche 0 / 1 / 2."],
        ["36. Sql 2", "Sensibilité du silencieux de la voie B. Le réglage Sql (point 1) s'applique aux voies A et B ; Sql 2 règle la voie B à part (il est remis à zéro quand on change Sql au point 1)."],
        ["37. Loot", "« Menu butin » : collecte automatiquement les fréquences où il y a eu réception, pendant le scan du spectre et du VFO (128 fréquences ; au-delà, les premières sont effacées ; tri du dernier trouvé, filtre des doublons, affichage des sous-tons détectés). Si la fréquence est en mémoire, le nom du canal s'affiche (si elle y est deux fois, le nom du premier canal de la liste). Le temps écoulé depuis la dernière réception s'affiche aussi. M envoie la fréquence choisie vers la voie VFO active ; pour la mettre en mémoire depuis le VFO : point 13 Mem_ch. Le menu butin s'efface au redémarrage de la radio."],
    ], fr=(1.5, 6.5), h=("Point", "Rôle"))]
    s += [P("<b>2.4. Menu caché.</b>"),
          Note("Attention.", "Sans expérience ni appareils de mesure, il est déconseillé de changer les points 41 à 53 du menu caché : ils agissent sur les "
               "calibrations de la radio. Tout réglage de ces points se fait à tes risques et périls !!! Il est vivement conseillé de faire une "
               "<b>SAUVEGARDE</b> des réglages et des calibrations avant de les changer !"),
          P("Le menu caché apparaît quand on allume la radio en tenant ensemble PTT et la touche latérale de fonction FN1, puis en relâchant toutes "
            "les touches (relâche PTT + FN1 après l'extinction de l'écran d'accueil).")]
    s += [T2([
        ["38. F Lock", "Plan de fréquences autorisées en émission (la saisie de fréquence en réception reste ouverte sur toute la plage 15,0 – 1349,9999 MHz) : "
                       "FCC (144-148, 420-450) ; CE (144-146, 430-440) ; GB (144-148, 430-440) ; LPD PMR (433-435, 446-447), avec blocage de toutes les "
                       "touches avant sauf ▲/▼ (après redémarrage) : en mode VFO, on change la fréquence en faisant défiler ▲ / ▼ (dans une même plage "
                       "VFO), en mode MR, on ne choisit que des canaux déjà programmés avec ▲ / ▼ ; OFF (136-240, 280-500) : plage d'origine."],
        ["39. Tx All", "Blocage de l'émission. DEFAULT : émission dans les plages choisies au point précédent ; DISABLE : émission interdite partout ; ENABLE : émission permise partout."],
        ["40. Sat", "Réaccord des filtres de réception de la plage Satcom. OFF : si les bobines ont été modifiées pour le Satcom ; ON : sans modification."],
        ["41. F_Corr", "Correction de fréquence de l'oscillateur de référence."],
        ["42. r.Open", "Réglage manuel du seuil d'OUVERTURE du silencieux par le RSSI."],
        ["43. r.Close", "Réglage manuel du seuil de FERMETURE du silencieux par le RSSI."],
        ["44. n.Open", "Réglage manuel du seuil d'OUVERTURE du silencieux par le bruit."],
        ["45. n.Close", "Réglage manuel du seuil de FERMETURE du silencieux par le bruit."],
        ["46. g.Open", "Réglage manuel du seuil d'OUVERTURE du silencieux par les « glitchs »."],
        ["47. g.Close", "Réglage manuel du seuil de FERMETURE du silencieux par les « glitchs »."],
        ["48 à 52. a, b, c, d, e", "Réglages de service des fonctions d'essai du firmware."],
        ["53. PWR", "Puissance d'émission, enregistrée dans les calibrations (à l'entrée, 0 s'affiche ; fais défiler ▲/▼ ou EXIT pour voir la valeur). Pour l'enregistrer : choisis la fréquence ou la bande et le niveau de puissance à ajuster (HIGH / MID / LOW), entre dans PWR, change la valeur et appuie sur M. La valeur PWR diffère au début, au milieu et à la fin de chaque bande, et pour chaque niveau de puissance !!!"],
    ], fr=(1.7, 6.3), h=("Point", "Rôle"))]

    # ------------------------------------------------------------------ 3
    s += [H("3. Fonctions des touches"),
          P("<b>Appui court</b> : appuyer et relâcher (normal). <b>Appui long</b> : au moins 1 seconde (pour la plupart des touches, équivaut à « F + "
            "appui court »). <b>F + appui très long</b> : 5 secondes (jusqu'au clignotement de la diode rouge)."),
          P("<b>3.1. Combinaisons de service.</b> Mise en marche en tenant les touches :")]
    s += Bul(["<b>PTT + FN1</b> : menu caché des réglages (section 2.4).",
              "<b>PTT + EXIT</b> : effacement complet de la mémoire (calibrations, configuration, tous les réglages) ; à faire câble DÉBRANCHÉ ; après la "
              "mise en marche, garde les touches au moins 2 s.",
              "<b>0</b>, <b>1</b>, <b>2</b> : choix rapide du préréglage 0, 1 ou 2 à la mise en marche (menu, point 35)."])
    s += [T2([
        ["M", "Appui court : entrée dans le menu ; appui court : sortie du point de menu avec confirmation ; appui long : mode modem (FONCTION D'ESSAI)."],
    ])]
    s += [P("<b>3.2. Touches avant.</b>"), T2([
        ["▲/▼", "Appui court : canal ou fréquence suivants, au pas réglé. F + appui court : pas de 1 MHz."],
        ["1 BAND", "<b>Long</b> : capture de fréquence en arrière-plan (x s'affiche) ; DW s'active automatiquement. À la détection d'une activité, la fréquence "
                   "capturée est copiée (temporairement) dans la mémoire vive du VFO2 ; toute manipulation du VFO2 la fait disparaître ; on la retrouve dans "
                   "le menu Loot. Avec Roger = 3 (conseillé aussi : SQL = 3, SAVE = 1:3), la fonction marche en « capture lointaine », qui consomme plus de "
                   "batterie et peut ralentir la radio. <b>F + court</b> : ajout ou retrait du canal actif dans les listes de scan (seulement 1 et 2) ; après "
                   "F + 1, la radio passe d'elle-même au canal suivant vers le haut où la même opération est possible (au suivant à retirer si l'on retire, "
                   "au suivant à ajouter si l'on ajoute) ; le symbole du repère 10 apparaît ou disparaît. Avec la liste 3 active, aucun ajout ni retrait ! "
                   "<b>F + très long</b> : balise automatique FM (RXTX s'affiche ; la radio répond à un appel par un « bip ») ; pendant l'émission, n'importe "
                   "quelle touche arrête la balise ; W/N = 12,5 conseillé. <b>F + très long une seconde fois</b> : balise avec écoute du fond. La durée dépend "
                   "du point 19 TxTime : 1 min = 10 s de balise, 2 min = 20 s… 9 min = 90 s, 10 min = 100 s. Optimal : txfilt = 1, mic = 4, ste = on. Sortie "
                   "de la balise par EXIT."],
        ["2 A/B", "<b>Long</b> : bascule entre la fréquence du haut (A) et du bas (B). <b>F + très long</b> : balise automatique FM (RXTX ; la radio répond "
                  "à un appel par le « crépitement du Predator ») ; n'importe quelle touche l'arrête pendant l'émission. <b>F + très long une seconde fois</b> : "
                  "balise qui règle son sous-ton DCS selon le niveau du signal reçu (tableau ci-dessous). Pratique pour essayer et comparer des antennes : "
                  "elle montre non seulement que le signal arrive à la balise, mais aussi sa force. Sortie par EXIT."],
    ], fr=(1.3, 6.7))]
    s += [P("<b>Tableau des sous-tons DCS de la balise F + 2 selon le niveau du signal</b>", st_cap), _dcs(), Sp(2),
          P("La Quansheng UV-K5 et ses variantes ne sont pas des appareils de mesure de laboratoire. Le niveau du signal vient de l'échelle du S-mètre "
            "et peut différer des valeurs mesurées par d'autres appareils !!! Une partie de l'échelle est une zone instable (action de la CAG). Pour un "
            "essai stable, il est conseillé de régler une faible puissance et de garder de la distance entre les radios.", st_cap)]
    s += [T2([
        ["3 VFO/MR", "<b>Long</b> : bascule entre le mode fréquence (VFO) et le mode canaux (MR). <b>F + court</b> : (en MR) passage en VFO avec copie de la "
                     "fréquence actuelle de MR vers VFO ; en VFO, F + court 3 → passage en MR. <b>F + très long</b> : balise automatique AM (RXTX ; la radio "
                     "répond à un appel par un signal en modulation d'amplitude) ; n'importe quelle touche l'arrête pendant l'émission. Sortie par EXIT."],
        ["4 FC", "<b>Long</b> : liste des fréquences Loot. Dans le menu Loot : 4 ajoute ou retire la fréquence de la liste noire (Lock) jusqu'à l'arrêt ; 0 "
                 "(long) efface la liste noire du Loot et la liste ATT ; M envoie la fréquence vers la voie VFO active (en MR, s'il existe un canal de cette "
                 "fréquence, on passe sur ce canal) ; mise en mémoire depuis le VFO : point 13 Mem_ch. La liste Loot s'efface à l'arrêt de la radio. "
                 "<b>F + long</b> : capture de fréquence, enregistrement par M. Par défaut, les filtres UHF/VHF sont coupés, comme dans les firmwares "
                 "d'origine, et seuls les signaux locaux forts, ou les radios toutes proches, sont détectés. Pour augmenter la portée et la stabilité de la "
                 "capture, choisis le filtre voulu avec 1 (VHF) ou 2 (UHF). En capture, la fréquence et le sous-ton « sautent » à l'écran (balayage) jusqu'à "
                 "la capture ; une fois la fréquence trouvée, la valeur s'arrête. <b>F + très long</b> : mode PTT-Holder (garde l'émission jusqu'au prochain "
                 "appui sur PTT) ; mise en émission directe par PTT + FN1 ensemble ; sortie du mode par un nouvel appui sur PTT."],
        ["5 NOAA", "<b>Long</b> : analyseur de spectre avec silencieux hybride. <b>F + court</b> : analyseur de spectre qui suit la fréquence du VFO / MR actif."],
        ["6 H/M/L", "<b>Long</b> : puissance d'émission HIGH / MID / LOW."],
        ["7 VOX", "<b>Long</b> : modulation FM / AM / USB. <b>F + court</b> : largeur de canal 12,5 / 25 kHz. <b>F + très long</b> : générateur de ton AM. "
                  "Touches : 1, 2, 3 rapport cyclique ; 4, 5, 6 délai ; 7, 8, 9 largeur de bande (~25 à 1000 k) ; 0 mélange d'un ton FM ; ▲/▼ ajustement du délai."],
        ["8 R", "<b>Long</b> : mode inverse, les fréquences de réception et d'émission sont échangées (R s'affiche à côté de la largeur de bande). <b>F + très "
                "long</b> : randomiseur de fréquence et de puissance (r s'affiche) ; PTT avec F actif et randomiseur en marche : émission micro coupé."],
        ["9 Call", "<b>Long</b> : volume dynamique (D s'affiche ; aide parfois à adoucir le souffle ou le « pschitt » de fin d'émission). <b>F + court</b> : "
                   "ajout du canal à la liste prioritaire du scan (2 canaux dans ScList1 et 2 dans ScList2, scannés tous les 3 pas de la liste) ; un "
                   "troisième F + 9 coupe les canaux prioritaires. Rien ne s'affiche à l'écran. Ajouter deux fois le même canal peut le faire « coller » "
                   "pendant le scan."],
        ["0 FM", "<b>Long</b> : radio FM en marche / arrêt (sortie possible par EXIT). La réception FM s'arrête quand un signal arrive, et reprend 5 s après "
                 "sa disparition ; PTT l'interrompt aussi. Commandes en radio FM : ▲/▼ canal ou fréquence ; F + 1 VFO / MR ; F + 3 recherche des "
                 "stations (pause sur une émission, sans enregistrement ; ▲/▼ reprennent la recherche) ; M efface le canal (en MR), enregistre le canal "
                 "(en VFO) ; F + 6 CAG (commande automatique de gain) en marche / arrêt. <b>F + très long</b> : réglage automatique du sous-ton de la "
                 "dernière réception (A s'affiche)."],
        ["* SCAN", "<b>Court</b> : atténuateur sur la fréquence ou le canal actuel (ATT1, puis ATT2, ATT3, et arrêt au quatrième appui). <b>Long</b> : en "
                   "mode fréquence, scan des fréquences ; en mode canaux, scan des canaux (selon la liste choisie au point 24 SList ; si la liste est vide, "
                   "la radio peut se figer) ; arrêt par EXIT. Pour sauter un canal ou une fréquence pendant le scan, mets-y ATT1, ATT2 ou ATT3. <b>F + "
                   "court</b> : scan des sous-tons CTCSS de la fréquence actuelle ; à la fin, M règle le sous-ton trouvé en émission pour la voie VFO active."],
        ["F #", "<b>Court</b> : mode fonction (F s'affiche). <b>Long</b> : verrouillage des touches avant en marche / arrêt (L s'affiche). Avec F allumé et le "
                "randomiseur en marche (section 3, point 8 R), PTT émet micro coupé."],
    ], fr=(1.3, 6.7))]
    s += [P("<b>3.3. Touches latérales.</b>"),
          Note("IMPORTANT !!!", "Si l'on règle FN1 et / ou FN2 sur NONE (non défini) dans CHIRP ou PSCPS, la radio peut se bloquer et demander un code "
               "à la mise en marche."),
          Img(I(5), width=FW * 0.3, max_h=55 * mm, caption="Touches latérales PTT, FN1 et FN2."), Sp(2)]
    s += [T2([
        ["PTT", "Touche « appuie et parle » : l'appui met en émission ; avec une touche avant, émet le code DTMF."],
        ["FN1", "Touche latérale de fonction (valeurs par défaut) : appui court, ouverture / fermeture du silencieux ; appui long, lampe en marche / arrêt."],
        ["FN2", "Touche latérale de fonction (valeurs par défaut) : appui court, puissance HIGH / MID / LOW ; appui long, balise d'émission sur la fréquence "
                "choisie (avec le point 17 DW coupé ; arrêt par EXIT) ; appui avec PTT tenu, ton 1750 Hz."],
    ], fr=(1.2, 6.8))]
    s += [P("Si le firmware est installé par-dessus le firmware d'origine, ou avec ton propre fichier de configuration, les valeurs par défaut de [FN1] et "
            "[FN2] peuvent différer, car ces attributions sont gardées dans le fichier de configuration."),
          P("<b>Fonctions personnalisées de [FN1] et [FN2].</b> Elles ne se changent que par logiciel (par exemple CHIRP), pas depuis le menu de la radio. "
            "Au choix : NONE non défini ; POWER puissance ; SCAN scan ; FM RADIO radio FM ; FLASH LIGHT lampe ; MONITOR silencieux coupé ; VOX "
            "émission par la voix ; 1750 Hz émission du ton 1750 Hz.")]
    s += [P("<b>3.4. Saisie de fréquence sur l'écran principal.</b> Pour taper une fréquence, passe en mode fréquence (bascule fréquence / canaux : 3 "
            "VFO/MR long). VFO s'affiche à gauche de la fréquence. Tape alors la fréquence ; pour le point de séparation, utilise la touche *. Exemples : "
            "140 → 140.00000 ou 433*875 → 433.87500. La saisie s'annule avec EXIT."),
          P("<b>3.5. Scan en modes VFO et MR.</b> <b>Scan entre deux bornes en VFO</b> :")]
    s += Bul(["mets VFO1 et VFO2 en mode fréquence ;", "règle la borne de début (VFO1) et de fin (VFO2) ;", "choisis le VFO1 du haut comme actif ;",
              "lance le scan par un appui long sur * Scan ;", "il tourne en boucle entre les bornes (de VFO1 à VFO2) ;",
              "▲/▼ changent le sens du scan ;", "EXIT arrête le scan (la fréquence revient à sa valeur de départ, VFO1)."])
    s += [P("Remarque 1 : si l'on lance le scan avec VFO2 actif, il se fait hors des bornes, et à l'arrêt la fréquence ne revient pas à sa valeur de départ. "
            "Remarque 2 : le pas de scan est celui de la voie A (point 2 du menu)."),
          P("<b>Scan en mode canaux (MR)</b> :")]
    s += Bul(["mets le mode canaux ;", "si besoin, choisis au point 24 du menu SList1, SList2 ou SList3 ;", "lance le scan par un appui long sur * Scan ;",
              "il tourne en boucle selon la SList choisie ;", "▲/▼ changent le sens du scan ;",
              "si le scan « colle » sur un canal (parasite), mets l'atténuateur (ATT1 ou ATT2) sur ce canal avec * ;", "EXIT arrête le scan."])
    s += [P("<b>Fonction CANAL = PRÉRÉGLAGE</b> : mets la fréquence de fin dans offset, règle shift sur scn (sens du scan) et ajoute le canal à la liste de "
            "scan voulue. Pendant le scan en mode canaux, en arrivant sur ce canal, la radio fait un scan supplémentaire dans les limites de ce réglage.")]

    # ------------------------------------------------------------------ 4
    s += [H("4. Analyseur de spectre"),
          P("<b>4.1. Mode principal du spectre (silencieux hybride).</b> Entrée : 5 long, analyseur avec silencieux hybride ; F + 5 court, spectre qui "
            "suit la fréquence du VFO."),
          Note("IMPORTANT !", "Si l'analyseur est lancé depuis un canal ou un VFO avec écart réception / émission (points 8 et 9 du menu), cet écart "
               "s'applique à l'émission depuis le mode capture de fréquence active."),
          P("L'analyseur de spectre utilise un silencieux hybride : quand on baisse le seuil, il ne s'ouvre que sur des signaux qui ressemblent plus à des "
            "canaux, de largeur et de fréquence normales."),
          Img(I(6), width=FW * 0.95, max_h=48 * mm), Sp(1), Img(I(7), width=FW * 0.95, max_h=48 * mm), Sp(2)]
    s += [T2([
        ["1", "Préréglage (plan de fréquences) : 3 / 9."],
        ["2", "Nombre de pas de scan : 2 / 8."],
        ["3", "Taille du pas de scan : 1 / 7."],
        ["4", "Fréquence de réception actuelle, ou dernière trouvée (où un signal a été détecté) : elle change quand un signal dépasse le seuil du silencieux (10)."],
        ["5", "Nom du canal (si la fréquence est déjà en mémoire ; si elle y est deux fois, le nom du premier canal ; canal enregistré sans nom : « ,,,,,,,,, » ; pour le nommer, voir le point 34 Rename)."],
        ["6", "Sous-ton du signal reçu (s'il y en a un)."],
        ["7", "Bande passante du récepteur : 6."],
        ["8", "Modulation AM/FM/USB : 0."],
        ["9", "Indicateur de charge de la batterie."],
        ["10", "Seuil du silencieux : * / F."],
        ["11", "Fréquence de début du scan : on peut décaler toute la plage avec ▲/▼, ou taper la fréquence de début : appuie sur 5 ; en « saisie libre », "
               "dès que ----- apparaît, tape la nouvelle fréquence de début ; en mode préréglages, choisis f start avec F et tape les MHz, le séparateur *, "
               "les kHz et les Hz, puis M pour appliquer."],
        ["12", "Pas de déplacement du spectre : 4 (pour décaler toute la plage scannée avec ▲/▼ de ce pas)."],
        ["13", "Fréquence de fin du scan : on peut décaler toute la plage avec ▲/▼, ou taper la fin : appuie sur 5, choisis f end avec F et tape les MHz, *, "
               "les kHz et les Hz, puis M (en « saisie libre », la fin est corrigée selon le nombre et la taille des pas, par multiples de 16/32/64/128 ; en "
               "édition des préréglages, la fréquence exacte est gardée)."],
    ], fr=(0.9, 7.1), h=("Repère", "Signification"))]
    s += [P("<b>4 long</b> : menu Loot. Dans le Loot : 4 ajoute la fréquence à la liste noire (Lock) jusqu'à l'arrêt ; 0 efface la liste noire du Loot du "
            "spectre. La liste Loot s'efface à l'arrêt de la radio."),
          P("<b>4.2. Touches de fonction en plus dans l'analyseur de spectre.</b>")]
    s += Bul(["<b>FN1</b> : ajoute la fréquence actuelle à la liste noire du scan (128 fréquences ; au-delà, les premières sont effacées), en tenant jusqu'au "
              "premier clignotement de la diode rouge (au second clignotement, la liste noire est effacée). La liste noire est remise à zéro à l'arrêt / "
              "redémarrage. Pour garder des fréquences de parasites permanents, mets-les dans la liste noire enregistrée : entre dans le menu des "
              "préréglages (par M, puis fais défiler avec M jusqu'à SAVE et ▲) ; les 16 dernières fréquences de la liste noire sont enregistrées. Pour "
              "effacer la liste noire enregistrée : FN1 long jusqu'au second clignotement de la diode rouge (dans le spectre), puis enregistre dans le menu "
              "des préréglages. <b>!!!</b> Pour que la liste noire enregistrée marche bien, au premier lancement du scanner après l'installation du "
              "firmware, il est conseillé de l'effacer par FN1 long, avec enregistrement.",
              "<b>FN2</b> : saute la fréquence, si on appuie pendant la réception (seulement pour ce tour de scan : au tour suivant, la fréquence est à "
              "nouveau scannée) ; éteint / rallume l'écran en mode spectre (appui sans réception)."])
    s += [P("<b>4.3. Réglages de l'analyseur de spectre.</b> On peut travailler en « saisie libre » (d'une plage) ou avec les préréglages. Les réglages de "
            "saisie libre ne sont pas gardés et s'effacent à l'arrêt / redémarrage. Les changements des préréglages peuvent être enregistrés si besoin. "
            "Préréglages installés par défaut :")]
    PRE = [('(sans nom)', '28.89000 – 24.97000', '5 kHz', 'SSB', '6,25 kHz'),
           ('CB', '26.97500 – 27.99900', '5 kHz', 'FM', '25 kHz'),
           ('10m', '28.00000 – 29.20000', '5 kHz', 'SSB', '6,25 kHz'),
           ('7m', '40.00000 – 43.00000', '25 kHz', 'FM', '25 kHz'),
           ('6m', '50.00000 – 52.00000', '12,5 kHz', 'FM', '25 kHz'),
           ('Air', '115.00000 – 140.00000', '50 kHz', 'AM', '25 kHz'),
           ('2m', '144.00000 – 146.00000', '25 kHz', 'FM', '25 kHz'),
           ('Rail', '151.75000 – 154.95000', '25 kHz', 'FM', '25 kHz'),
           ('Sea', '156.02500 – 159.22500', '25 kHz', 'FM', '25 kHz'),
           ('Sat', '240.00000 – 243.80000', '5 kHz', 'FM', '25 kHz'),
           ('Riv1', '300.01250 – 300.51250', '12,5 kHz', 'FM', '25 kHz'),
           ('Riv2', '336.01250 – 336.81250', '12,5 kHz', 'FM', '25 kHz'),
           ('402', '402.00000 – 403.60000', '12,5 kHz', 'FM', '25 kHz'),
           ('430', '430.00000 – 433.00000', '25 kHz', 'FM', '25 kHz'),
           ('LPD', '433.07500 – 434.99900', '25 kHz', 'FM', '25 kHz'),
           ('435', '435.00000 – 445.99900', '25 kHz', 'FM', '25 kHz'),
           ('PMR', '446.00000 – 446.99900', '6,25 kHz', 'FM', '25 kHz'),
           ('450', '450.00000 – 461.99900', '25 kHz', 'FM', '25 kHz'),
           ('462', '462.00000 – 471.00000', '12,5 kHz', 'FM', '25 kHz'),
           ('LoRa', '864.02500 – 869.00000', '50 kHz', 'FM', '25 kHz'),
           ('GSMu', '890.02500 – 915.00000', '100 kHz', 'FM', '25 kHz'),
           ('GSMd', '935.02500 – 960.00000', '100 kHz', 'FM', '25 kHz'),
           ('23cm', '1240.00000 – 1300.0000', '100 kHz', 'FM', '25 kHz')]
    s += [Tab([["Nom", "Plage (MHz)", "Pas", "Modulation", "Largeur"]] + [list(r) for r in PRE], [1.0, 2.6, 1.3, 1.3, 1.3]), Sp(2),
          P("La première plage est donnée sans nom et telle quelle (28.89000 – 24.97000) dans le manuel d'origine.", st_cap),
          P("<b>IMPORTANT</b> : les préréglages peuvent être modifiés « à sa main », mais le nom des préréglages ne se modifie pas, et les changements de bande "
            "passante et de modulation ne sont pas enregistrés.")]
    s += [P("<b>4.3.1. Travail en « saisie libre ».</b> La saisie libre n'est liée à aucune bande et ses réglages ne sont pas gardés. Pour régler la fréquence "
            "de début du scan, appuie sur 5 : la fenêtre de saisie de la fréquence de début s'ouvre (---------). Tape les MHz, le point avec *, les kHz et "
            "les Hz, puis M pour valider. En saisie libre, la fréquence de fin se règle d'elle-même par le pas (1 / 7) et le nombre de pas (2 / 8) ; si "
            "l'on essaie de changer la fin par f end, elle s'ajuste au nombre de pas, par multiples de 16/32/64/128. Quand on change la fréquence de début, "
            "toute la plage, avec ses réglages de nombre de pas, de pas, de modulation, etc., se déplace vers le nouveau début (par exemple : tu scannais "
            "400 à 401,6 MHz, soit 1,6 MHz, en 128 × 1 pas de 12,5 kHz ; avec 5 → ------- → 510 → M, toute la plage passe de 400-401,6 à 510-511,6, avec "
            "tous les autres réglages gardés). Pour changer la modulation, le pas, la bande passante, etc., voir la section 4.1. Pour des bornes exactes, "
            "utilise le mode préréglages."),
          P("<b>4.3.2. Édition des préréglages.</b> Pour changer la plage d'un préréglage, appuie sur 5 : la fenêtre de saisie de la fréquence de début "
            "s'ouvre (---------). Avec F, choisis le paramètre à changer : début (f start) et / ou fin (f end) du préréglage. Tape les MHz, le point avec *, "
            "les Hz, puis M (les changements sont perdus au redémarrage s'ils ne sont pas enregistrés par le menu supplémentaire). En plus de la fréquence, "
            "on peut changer le nombre et la taille des pas de scan. S'il faut changer le pas en plus de la fréquence, change D'ABORD le début, puis le pas, "
            "puis la fin ; ensuite, tu peux faire SAVE."),
          Note("ATTENTION", "En éditant les préréglages, il est important de garder leur ordre d'origine (évite de transformer la plage 144-148 MHz en 27-50 "
               "MHz) et d'éviter que les plages se chevauchent (avec des préréglages 144-149 / 146-200 / 188-205, il y aura conflit)."),
          P("<b>4.3.3. Paramètres supplémentaires de l'analyseur de spectre.</b> Appuie sur M : le premier paramètre du menu supplémentaire apparaît en "
            "haut (Mult: OFF) ; chaque nouvel appui sur M fait défiler les paramètres en boucle. Arrêté sur le paramètre voulu, choisis sa valeur ou son "
            "état avec ▲ (accepter ou marche) / ▼ (annuler ou arrêt).")]
    s += [T2([
        ["Mult", "Multi-préréglage : scan tour à tour de tous les préréglages choisis (3/9 : choix du préréglage ; 4 : ajout ou retrait du préréglage du scan, "
                 "les ajoutés sont marqués fc ; 4 long : retrait de tous les préréglages du multiscan ; ▲ : lancement ; pour couper le multi-préréglage : M + "
                 "▼, ou EXIT)."],
        ["ATT", "Atténuateur."],
        ["Turbo", "Scan accéléré (marche ▲ / arrêt ▼) : moins de précision et de sensibilité, mais plus de vitesse ; les signaux faibles peuvent être manqués. Peut être enregistré par save:on."],
        ["SQ", "Niveau de filtrage des parasites pour la partie hybride du spectre."],
        ["Delay", "Temps d'exposition du signal (plus la valeur monte, plus la sensibilité monte, mais le scan ralentit, et inversement)."],
        ["Lna", "Amplificateur à faible bruit (à la différence de LNA_hi du point 29 du menu principal, son gain est plus élevé, de 10 %)."],
        ["EXP", "Mode « exposition du spectre » (on déplace un curseur avec * et F, à la place de la barre de seuil du silencieux, pour lire la fréquence des pics)."],
        ["SAVE", "Enregistrement des réglages, préréglages compris, en mémoire permanente (▲ : écriture ; ▼ : retour)."],
        ["ECO", "Économie d'énergie par ralentissement du scan."],
    ], fr=(1.2, 6.8), h=("Paramètre", "Rôle"))]
    s += [P("<b>4.4. Mode capture de la fréquence active, « vue détaillée ».</b> VFO-PRO (entrée depuis le mode principal du spectre par PTT). En mode "
            "capture, un appui sur PTT pour émettre applique l'écart et le sous-ton si cette fréquence a été enregistrée en mémoire avec ces réglages."),
          Img(I(8), width=FW * 0.95, max_h=48 * mm), Sp(2), T2([
        ["1", "Échelle du S-mètre."],
        ["2", "Canaux trouvés du « menu butin » : défilement 1 / 7 ; ajout à la liste noire : 4."],
        ["3", "Seuil du silencieux : * / F."],
        ["4", "Fréquence de réception actuelle (déplacement : ▲/▼)."],
        ["5", "Sous-ton trouvé pour la fréquence actuelle (s'il y en a un)."],
        ["6", "Mode de réglage des registres : M / EXIT."],
    ], fr=(0.9, 7.1), h=("Repère", "Signification"))]
    s += [P("<b>4.5. Registres du mode capture de la fréquence active.</b> Avec AM FIX coupé, les réglages manuels de LNA et PGA ne sont pas remis à zéro avant "
            "le redémarrage. Les paramètres DEV et Tx3k sont enregistrés dans les calibrations à la sortie du spectre."),
          Img(I(9), width=FW * 0.6, max_h=30 * mm), Sp(2), T2([
        ["xtal", "Ajustement de la largeur de réception (pour les signaux non standard) (origine = 2)."],
        ["LNAs", "Réglage grossier de l'amplificateur à faible bruit LNA (origine = 3)."],
        ["LNA", "Réglage fin de l'amplificateur LNA. Si l'on change LNA et LNAs dans les registres puis qu'on enregistre, le point 29 LNA_hi passe en réglage "
                "manuel (MAN). Pour revenir au réglage automatique : dans le menu, sur le point 29 LNA_hi, appuie deux fois sur M (LNA_hi passe à ON), puis "
                "enregistre dans le menu des préréglages en choisissant SAVE: ON – ▲."],
        ["DEV", "Largeur du canal d'émission (origine = 1280) (conseillé entre 1200 et 1450, par défaut = 1400)."],
        ["SCR", "Réglage manuel de la fréquence d'inversion du brouilleur, quand il est en marche (par défaut = 5150)."],
        ["Tx3k", "Réglage de la modulation en émission (par défaut = 65531) (gardé en mémoire jusqu'à l'emploi du point de menu tx_filt). Valeurs vérifiées : "
                 "62731 origine ; 44831 optimale ; 37431 saturée (pour le Satcom et le PMR)."],
        ["03t", "Ajustement de la largeur du filtre audio (300 Hz), pour l'émission (par défaut = 36873 ; optimal = 36600)."],
        ["AFC", "Mise en marche de la correction automatique de la fréquence de réception."],
        ["AFCR", "AFC range : largeur de la correction automatique (stable 1 à 5 / optimal = 6)."],
        ["c0db", "Ajustement du micro."],
        ["P", "Peak (RSSI) : autre indicateur de champ pour les signaux forts (marche le mieux au-dessus de 1 GHz)."],
    ], fr=(1.0, 7.0), h=("Registre", "Rôle"))]
    s += [P("<b>4.6. Rôle des touches dans les modes de l'analyseur de spectre.</b>"), Tab([["Touche", "Mode", "Rôle"],
        ["M", "Mode principal", "Choix du paramètre supplémentaire à régler"],
        ["M", "Capture de fréquence", "Choix du registre à modifier"],
        ["▲ ▼", "Mode principal", "Déplacement de la fréquence du spectre"],
        ["▲ ▼", "Réglage des paramètres supplémentaires", "Changement de la valeur du paramètre"],
        ["▲ ▼", "Capture de fréquence", "Déplacement de la fréquence"],
        ["▲ ▼", "Édition des registres", "Changement de la valeur du registre"],
        ["EXIT", "Tous les modes", "Annuler / retour"],
        ["PTT", "Mode principal", "Entrée en mode capture de fréquence"],
        ["PTT", "Capture de fréquence", "Mise en émission « TX »"],
        ["FN1", "Mode principal", "Ajout de la fréquence actuelle à la liste noire (la diode RX/TX clignote en rouge pour confirmer : il n'y a pas d'émission, c'est une indication !!!)"],
        ["FN1", "Capture de fréquence", "Couper / remettre le silencieux"],
        ["FN2", "Mode principal", "Saut de la fréquence pour ce tour de scan (pendant la réception) ; couper / rallumer l'écran (sans réception)"],
        ["FN2", "Capture de fréquence", "Couper / rallumer l'écran"]], [1.1, 2.6, 4.3]), Sp(2)]

    # ------------------------------------------------------------------ 5
    s += [H("5. Questions fréquentes, problèmes possibles, solutions")]
    Q = [
        ("De la « neige » à l'écran à la mise en marche.", "Fais un effacement de la radio (section 3.1, combinaisons de service), puis charge les calibrations (d'abord tes calibrations d'usine, puis celles fournies avec le firmware)."),
        ("En VFO, la fréquence ne se règle pas quand j'essaie de la changer.", "1. Vérifie que le pas du point 2 Step convient à la fréquence voulue. 2. L'effacement après l'installation du firmware s'est sans doute mal passé (le câble de service n'était pas débranché pendant l'effacement) : refais l'effacement, recharge les calibrations, refais les réglages."),
        ("Sur quelles fréquences peut-on émettre ?", "Il existe des fréquences civiles libres d'usage. En général : CB (25,165 – 29,445 MHz) avec 4,0 à 12,0 W ; LPD (433,075 – 434,775 MHz) avec 0,01 W ; PMR (446,00625 – 446,19375) avec 0,5 W. Certains pays utilisent aussi les bandes FRS et GMRS."),
        ("Sur quelles fréquences ne peut-on pas émettre ?", "Sans autorisation spéciale, émettre hors des bandes civiles est interdit par la loi. Les autres plages servent à d'autres services, des radioamateurs aux services de l'État : satellites, téléphonie mobile, contrôleurs aériens et avions, stations météo, liaisons fluviales et maritimes, militaires, etc. Si tu brouilles l'un de ces services, tu peux en répondre selon la loi de ton pays."),
        ("Sur quelles fréquences la Quansheng UV-K5 reçoit-elle et émet-elle ?", "Dans le firmware Karina, la réception et l'émission sont ouvertes sur toutes les bandes (point 2.2). Sur une radio sans modification matérielle, on ne peut émettre sans risque de la griller que dans les plages annoncées par le fabricant : 136-174 MHz / 400-470 MHz."),
        ("Que se passe-t-il si j'émets sans antenne ?", "Émettre sans antenne, ou avec une antenne accordée sur une autre bande, grille l'étage de sortie de la radio."),
        ("La radio émet-elle sur la bande CB ? Peut-on parler avec les routiers ?", "Dans Karina, la bande 27 MHz est ouverte en réception et en émission par défaut. Pour recevoir, il faut une antenne accordée sur cette bande. Mais émettre sur cette bande avec une radio sans modification ne donne pas de liaison correcte (puissance trop faible) ; de plus, à cause des caractéristiques physiques de la radio, l'émission y crée des parasites sur la bande aviation et grille l'étage de sortie."),
        ("Pourquoi on ne m'entend pas en CB ?", "D'origine, la puissance de la radio sur la bande CB ne dépasse pas 0,01 W. Sans modification physique, émettre sur cette bande est donc non seulement inutile, mais dangereux pour la radio."),
        ("Pourquoi la liaison est-elle mauvaise en voiture ?", "La carrosserie fait écran aux signaux radio. Pour une liaison stable, installe une antenne extérieure, hors de la carrosserie."),
        ("Pourquoi flasher la radio ?", "D'origine, « sortie de la boîte », la radio marche bien et fait ce qu'on attend d'elle. Les firmwares modifiés ajoutent des fonctions : réglages plus fins (professionnels), scan plus rapide, scan avec affichage graphique (analyseur de spectre), etc."),
        ("Quel est le meilleur firmware ?", "Celui qui répond le mieux à tes besoins."),
        ("Comment sauvegarder le firmware d'usine ?", "Sauvegarder le firmware d'usine n'a pas de sens : on le trouve librement sur Internet et sur le site du fabricant. Il est bien plus important de sauvegarder les calibrations d'origine (qui peuvent être propres à chaque radio) et le fichier de configuration. Cela se fait avec le programme k5prog."),
        ("L'ordinateur ne voit pas la radio branchée par le port Type-C intégré.", "Le port Type-C de la radio sert seulement à charger la batterie. Le flashage se fait avec un câble programmateur spécial à prise de type KENWOOD (celui des radios analogiques Baofeng, etc. convient)."),
        ("Un câble Baofeng convient-il pour flasher et configurer ?", "Oui (celui des radios analogiques)."),
        ("Par où commencer le flashage ?", "Tout flashage commence par vérifier la charge de la batterie : sous 50 % (~7,2 V), le flashage peut mal se passer ou rester incomplet. Achète ou fabrique un câble de flashage à prise Kenwood et installe son pilote sur l'ordinateur. Prépare le programme de flashage et le firmware. Branche la radio allumée à l'ordinateur avec le câble et, avec le programme, sauvegarde tes calibrations et ton fichier de configuration. Mets la radio en mode flashage et, avec le programme, lance le fichier du firmware."),
        ("Où trouver un mode d'emploi détaillé du flashage ?", "Voir la partie « Instructions courtes de flashage de la Quansheng UV-K5 et de ses variantes »."),
        ("L'ordinateur ne voit pas la radio.", "Le câble n'est pas enfoncé à fond dans la radio (la première fois, il entre très dur, souvent jusqu'à un déclic) ; ou les pilotes du câble ne sont pas installés, ou pas les bons."),
        ("Avec quel programme flasher ?", "Les firmwares modifiés se flashent : UV-K5, K5(8), K5+ avec k5prog-win (version 1.26 conseillée) ; UV-K5+ (avec port Type-C) avec k5tools."),
        ("J'ai flashé, mais à la mise en marche la radio demande un mot de passe.", "Essaie 000000, 111111 ou 123400, ou, radio éteinte, tiens MENU + EXIT et allume sans relâcher. De même, si l'on règle FN1 et / ou FN2 sur NONE dans CHIRP ou PSCPS, la radio peut se bloquer et demander un code à la mise en marche. Si rien n'y fait, efface la mémoire de la radio avec le firmware REBORN (section 6 du manuel)."),
        ("Avec quel programme programmer (régler) la radio ?", "CHIRP ou PSCPS. Pour CHIRP, il faut charger le module."),
        ("Qu'est-ce que CHIRP et que sait-il faire ?", "Un programme de programmation des radios : il modifie les canaux, active et désactive diverses fonctions, y compris celles qu'on n'atteint pas par le menu de la radio."),
        ("J'ai chargé mes fréquences sauvegardées (d'un autre firmware) ou le fichier de fréquences de quelqu'un d'autre, et la radio marche mal.", "Les fichiers de configuration de firmwares différents peuvent faire mal marcher la radio : il est donc déconseillé de les charger, comme ceux des autres. Pour reprendre les fréquences d'un autre fichier (ou du tien, d'un autre firmware), utilise CHIRP : ouvre l'autre fichier, lis ta radio (un second onglet apparaît), copie les fréquences voulues depuis l'onglet de l'autre fichier et colle-les dans l'onglet de ta radio. Avant de lire les fichiers, n'oublie pas de charger le module qui convient."),
        ("La radio a-t-elle du chiffrement ?", "Il n'y a pas de chiffrement du signal, mais il y a un brouilleur (masqueur de voix). Attention : dans beaucoup de pays, la loi interdit le chiffrement, le brouillage et les autres moyens de masquer le signal dans les radiocommunications civiles."),
        ("Pourquoi, en réception, la diode verte s'allume mais le haut-parleur reste muet ?", "Vérifie qu'aucun sous-ton de réception n'est réglé (R-DCS et R-CTCS) ; vérifie que les deux radios ont la même modulation (en particulier FM)."),
        ("Qu'est-ce qu'un sous-ton ?", "Un signal supplémentaire, inaudible, émis en même temps que la voix : une sorte de signe de reconnaissance « ami / étranger » (filtrage du signal reçu). Avec un sous-ton réglé, ta radio écarte tous les signaux de la fréquence et ne s'ouvre qu'en trouvant un signal portant le même sous-ton. Une radio sans sous-ton, elle, entend toutes les autres, avec ou sans sous-ton."),
        ("Quel est ce sous-ton non standard de 55 Hz que détecte le scanner ?", "Voir le point 22 du manuel de Karina."),
        ("Pourquoi j'entends un correspondant et pas l'autre ?", "Le signal du premier suffit pour que tu l'entendes, celui du second est trop faible : ton antenne n'est peut-être pas très efficace, l'un des deux est plus près de toi, ou le signal du second est trop faible. L'inverse est possible aussi : le signal d'un correspondant est si fort qu'il sature ton récepteur, qui « s'étouffe » et se tait."),
        ("Pourquoi j'ai lancé un scan de fréquences et je n'entends personne ?", "Pour entendre quelqu'un, il faut d'abord choisir où scanner : scanner « tout à la fois » ne mène à rien. Par exemple, pour scanner 100 à 200 MHz au pas de 25 kHz (environ 15 fréquences par seconde en mode fréquence) : 100 / (0,025 × 15) = 266 secondes, près de 5 minutes, pour un tour. Il est bien plus efficace de « resserrer » la recherche, ou de scanner avec l'analyseur de spectre et ses préréglages."),
        ("Peut-on appeler à l'aide avec la radio ?", "Dans des cas exceptionnels, seulement en cas de danger immédiat pour la vie et la santé, et faute d'autre moyen de communication, on peut lancer un signal de détresse SOS ou MAYDAY."),
        ("Sur quelles fréquences appeler à l'aide pour être entendu ?", "Il n'existe pas de fréquences de détresse universelles. Il y a des fréquences maritimes, fluviales, de secours en montagne, etc., qui changent selon la région et le pays. Avant de partir dans une région, renseigne-toi au moins sur ses fréquences de secours. Il existe aussi des fréquences d'appel courantes où l'on a plus de chances d'être entendu : 433,500, fréquence d'appel de la bande 70 cm ; 446,09375, fréquence d'appel PMR ; 145,500, fréquence d'appel des radioamateurs (pour les radioamateurs licenciés). Elles peuvent aussi varier selon la région. Ne les occupe pas pour de longues conversations : on peut toujours s'y contacter, puis passer d'un commun accord sur une autre fréquence."),
        ("Quel est ce symbole S qui s'allume de temps en temps en haut à gauche ?", "Voir le point 14 du manuel de Karina."),
        ("Je change la puissance (ou la bande, la modulation, le sous-ton, le décalage) et, après un changement de canal et retour, ou un arrêt / redémarrage, les changements ne sont pas gardés.", "Voir le point 13 du manuel de Karina."),
        ("À l'appui sur PTT, la radio affiche DISABLE : que faire ?", "Voir les points 36 et 37 du manuel de Karina [note du guide : dans cette version, ce sont les points 38 F Lock et 39 Tx All du menu caché]."),
        ("J'ai branché un câble Type-C, mais la radio ne charge pas.", "La charge par Type-C est une option en plus : elle commence à une tension de batterie plus basse et ne charge pas la batterie jusqu'au nominal. Si tu peux, charge sur le socle."),
        ("La tension de la batterie s'affiche mal : que faire ?", "Si l'écran affiche une tension absurde, trop basse (~0,25 V) ou trop haute (600 V), c'est le premier signe que les calibrations sont faussées : recharge celles d'origine, et seulement ensuite celles de Karina. Si cela ne suffit pas, fais un effacement selon le manuel du firmware, puis réinstalle le firmware et les calibrations."),
        ("Pourquoi la tension affiche 6,0 V alors que la radio s'éteint déjà ?", "Si la tension s'affiche à peu près juste, avec 0,2 à 0,5 V d'écart avec un multimètre, c'est normal avec les calibrations d'usine. On peut la régler avec un éditeur HEX en changeant la valeur de la cellule 140/6 du fichier de calibration (chez l'auteur, B0, mais elle peut être différente chez toi). Plage de tension de la batterie : ~6,0 à 8,4 V ; ~8,4 V = 100 % ; ~7,2 V = 50 % ; ~6,0 V = 0 %. Décharger la batterie sous 4 V l'abîme."),
    ]
    s += [Tab([["N°", "Problème ou question", "Solution, réponse"]] + [[str(i + 1), q, a] for i, (q, a) in enumerate(Q)], [0.5, 2.6, 4.9]), Sp(2),
          P("Les réponses 16 et 19 renvoient à des parties (instructions courtes de flashage, firmware REBORN en section 6) qui ne figurent pas dans cette "
            "version du manuel. Les renvois de pages des réponses 26 et 31 à 33 sont ceux de l'original.", st_cap)]
    return s
