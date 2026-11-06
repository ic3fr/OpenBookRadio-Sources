# -*- coding: utf-8 -*-
import sys, inspect
sys.path.insert(0, "guide")
import lib
lib.fix = lambda t: t
from lib import *
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, CondPageBreak, Spacer

src = inspect.getsource(lib.draw_page).replace("Guide d'écoute radio", "OpenBookRadio · Relecture de la V4.0 beta")
exec(src, lib.__dict__)
lib.VERSION = "Relecture de FROpenBookRadio-V4.0beta-1126.PDF · 2 novembre 2026"
lib.CREDITS = {}
BOX = "☐ oui   ☐ non"

VALID = [
 ("p18-19 · fiche 3", "Avertissement « Les UV-K5 V1 et V2 ne sont pas compatibles avec les firmwares de ce guide », et tableau pour reconnaître une V3. Ta règle dit : rien sur l'UV-K5 V1.",
  "Garder l'avertissement : il évite de bloquer une radio. Il ne documente pas la V1."),
 ("p28, 31, 32, 73, 78… · « Écoute avec l'UV-K1 »", "La V4 beta ajoute l'UV-K5 V3 dans les titres et les textes clés, mais une vingtaine de paragraphes disent encore « Écoute avec l'UV-K1 ».",
  "Écrire « UV-K1 / UV-K5 V3 » partout où le texte vaut pour les deux. Le module Si4732 vaut-il aussi pour l'UV-K5 V3 ? Sinon, garder « UV-K1 » dans les phrases sur la HF."),
 ("p20 · fiche 4", "« l'UV-K5 V3 utilise le câble à prise de programmation » (l'UV-K1 passe par l'USB-C).",
  "Confirmer : l'UV-K5 V3 a-t-il aussi un USB-C de données ?"),
 ("p19 · fiche 3", "« Les V3 plus anciennes [de la RTL-SDR Blog] ont un boîtier plastique ». De mémoire, la RTL-SDR Blog V3 est livrée en boîtier aluminium.",
  "Corriger en « La V3 a un tuner R820T2 et passe par le direct sampling pour la HF », sans parler du boîtier."),
 ("p13 · fiche 1", "Formule de la verticale 5/8 d'onde : 187,5 / f, sans le coefficient 0,95 que les formules λ/2 et λ/4 incluent.",
  "Passer à 178 / f (avec 0,95), ou dire que cette ligne est sans coefficient."),
 ("p33 · fiche 9", "Gander VOLMET listé (3485 · 6604 · 10051 · 13270 kHz) ; la source consultée pour la carte le disait hors service, et la carte ne le montre pas.",
  "Retirer Gander, ajouter Tokyo, Hong Kong et Auckland (8828 kHz) comme sur la carte, avec la mention « à vérifier »."),
 ("p55 · fiche 15", "Sites français de lancement « de mémoire » : Trappes, Brest, Bordeaux-Mérignac, Nîmes, Ajaccio, Lyon. La carte page 10 ne montre que Trappes et Brest.",
  "Confirmer la liste ; ajouter ensuite les sites confirmés sur la carte."),
 ("p55 et A14 · sonde MRZ", "Noms différents : « MRZ-H1 (400 MHz) » dans la fiche 15, « MRZ-N1 / MP3-H1 » dans la description de l'application Sonde MRZ.",
  "Prendre les noms de l'application (d'après UV Studio) dans les deux fiches."),
 ("p14, 83, 85, 123 · APT", "La fiche 31 dit que NOAA 15, 18 et 19 sont arrêtés (plus d'APT à 137 MHz), mais les fiches 1, 29, 31 et A19 parlent encore de l'APT au présent (« Réception APT 137 MHz », « Satellites météo (APT) »).",
  "Mettre l'APT au passé et parler des « satellites météo 137 MHz (Meteor LRPT) ». Les antennes (dipôle en V, QFH) restent valables."),
 ("p86 · fiche 32", "SigID « part de l'application SelCall CCIR (overlay Labs F4HWN v6.0.0) ».",
  "Garder la version d'origine, ou mettre la version sur laquelle tu compiles maintenant (6.3.0, bientôt v7)."),
 ("p103 A04, p106 A06 / p157 A36", "Contradiction : A04 et A06 disent que l'UV-K10 Pro aura le Si4732 « d'origine », A36 (d'après le revendeur) le dit optionnel selon la version.",
  "Aligner A04 et A06 sur A36 : « annoncé en option sur l'UV-K10 Pro »."),
 ("p102 · fiche A03", "Mode DFU par « PTT maintenu à l'allumage » donné d'après l'aide d'UV Studio.",
  "Confirmer sur ta radio, pour l'UV-K1 et l'UV-K5 V3."),
 ("p115 · fiche A13", "Ligne « Nouveautés 1.3 / 1.3.1 » alors que la version indiquée est la v1.4.",
  "Remplacer par les nouveautés de la 1.4, ou retirer la ligne."),
 ("p132 A25, p144 A32", "Deux phrases à la première personne : « plans d'amateurs que j'ai redessinés ; je ne les ai pas construits » et « je n'ai pas pu confirmer lesquels gèrent la V4 ».",
  "Reformuler sans « je » : « redessinés pour ce guide, non construits ni essayés » ; « la prise en charge de la V4 n'est pas confirmée »."),
 ("p155 · fiche A35, modèle E", "Le montage utilise une seule fiche jack 2,5 mm. La prise de la radio est une prise double type K1 (3,5 + 2,5 mm) : la masse peut être sur la partie 3,5 mm.",
  "Préciser « fiche double K1 (3,5 + 2,5 mm) » et garder la consigne de mesure au multimètre."),
 ("p22, 104, 109, 112, 124, 138, 143", "Pages presque vides (souvent une page entière de « Notes personnelles » en fin de fiche).",
  "Garder ces pages de notes (utiles à l'impression), ou réduire les notes pour gagner 5 à 7 pages ?"),
 ("Livre entier · licence", "Le livre dit « gratuit, non commercial, ne pas vendre », sans licence nommée.",
  "Ajouter une licence connue, par exemple CC BY-NC-SA 4.0, qui dit la même chose et que chacun comprend. À toi de choisir."),
]

CORR = [
 ("p3 · titre", "« 75 fiches » : le calcul compte la suite de la fiche 7 (Régions 2 et 3) comme une fiche.", "Afficher 74 fiches."),
 ("p6 · Mode d'emploi", "« le chapitre en cours est en grand » ne décrit plus les nouveaux onglets.", "« le chapitre en cours est l'onglet plus grand, avec son numéro »."),
 ("p7-9 · index", "Numéros non triés : LoRa 17, 18, 8 ; Émettre A00a, 6, 8 ; DTMF 35, 25 ; CTCSS 35, 2 ; UV Studio A03, 4.", "Trier les renvois de chaque entrée."),
 ("p7-9 · index", "« Applications overlay Labs (liste, pavés) » et « Logos UV Studio » renvoient à A14-A15 seulement ; « UV-K5 V3 » renvoie à A08, A09, A11.", "A14 à A18b ; pour l'UV-K5 V3 : fiches 3, A03, A08."),
 ("p14, 24-29, 47, 123, 131, 133", "Espaces manquantes : « 6m », « 2m », « 2W », « 5W », « 3à5m », « 2à3m », « 2+2 », « 2à3 ».", "6 m, 2 m, 2 W, 5 W, 3 à 5 m, 2 à 3 m, 2 + 2, 2 à 3."),
 ("p108, 111, 115 · A08, A10, A13", "Touche « 8R » (espace manquante).", "« 8 R »."),
 ("12 pages", "« SI4732 » et « Si4732 » mélangés (p18, 26, 28, 32, 35, 73, 75, 76, 77, 83, 87, 107).", "Partout « Si4732 »."),
 ("10 pages", "« UV-K5 » seul (p18, 50, 88, 89, 102, 110, 118 à 121) : NAV = UP / DOWN sur UV-K5, titre « ATIS RX sur UV-K5 / UV-K1 », sous-titre de la fiche 33…", "« UV-K5 V3 » partout, pour éviter la confusion avec la V1."),
 ("p32 · fiche 8", "CB « 4 W (AM/FM) », alors que la fiche A00a donne AM 1 W de porteuse (4 W crête), FM 4 W, BLU 12 W crête.", "Reprendre les valeurs de la fiche A00a."),
 ("p35 · fiche 9", "« (8,33 kHz sur les canaux récents, fiche 9) » : la fiche renvoie à elle-même.", "Retirer « fiche 9 »."),
 ("p46 · fiche 12", "« taille dans la fiche 1, ligne VOR/ILS » : la fiche 1 n'a qu'une ligne « ILS : localizer ».", "« ligne ILS : localizer » (ou ajouter une ligne VOR 113 MHz dans la fiche 1)."),
 ("p46 · fiche 12", "Le tableau « Les recevoir et les observer » parle de l'ILS mais suit la partie VOR.", "Le titrer « Recevoir l'ILS » ou le placer avant le VOR."),
 ("p52 · fiche 14", "« La zone France est la zone NAVAREA II » : vrai pour l'Atlantique et la Manche seulement.", "« NAVAREA II (Atlantique, Manche) ; NAVAREA III pour la Méditerranée »."),
 ("p55 · fiche 15", "« Les lancements ont lieu autour de 00 et 12 UTC, soit environ une heure plus tôt » : phrase contradictoire. Plus bas : « le tracker SondeHub (fiche plus bas) ».", "« Les observations sont à 00 et 12 UTC ; les ballons partent environ une heure avant » ; « plus bas dans cette fiche »."),
 ("p69-70 · fiche 20", "Sous-titre « GPS, GLONASS et Galileo » sans BeiDou ; « les trois systèmes tournent entre 19 000 et 23 000 km ».", "Ajouter BeiDou ; « les quatre systèmes »."),
 ("p92 · fiche 34, défi Morse", "La seconde partie « .. -.-. . .-. .. -.-. -.-. » se lit ICERICC : la dernière lettre doit être K (-.-).", "« .. -.-. . .-. .. -.-. -.- » (ICERICK). La première partie (IC3RIC4) est juste."),
 ("p101 · fiche A02", "« Labs pour les essais (fiche A08) ».", "« (fiche A09) »."),
 ("p102 A03, p107 A07, p110 A09, p116 A14", "Les renvois « fiches A14 à A18 » oublient A18b ; le tableau de A09 n'a pas de ligne A18b.", "« A14 à A18b » et une ligne A18b dans A09."),
 ("p104 · fiche A04", "Une seule ligne du tableau (« SPI, MCU ») passe sur une page presque vide.", "Resserrer pour garder la fiche sur une page et demie."),
 ("p116-117 · fiche A14", "Descriptions au présent (« Reçoit… ») et à l'infinitif (« Écouter… », « Envoyer… », « Modifier… », « Balayer… », « Décoder… ») mélangées.", "Tout au présent : « Écoute… », « Envoie… », « Modifie… »."),
 ("p123 A19 / p131 A24", "EFHW 80 m : A19 donne 3,65 MHz (39,0 m) « utilisable en 20 et 15 m », A24 dit que ces harmoniques tombent hors bande et conseille 3,55 MHz.", "A19 : 3,55 MHz, environ 40,1 m."),
 ("p151 · fiche A35", "« les quatre modèles de cette fiche viennent de projets publiés » : il y a maintenant cinq modèles, dont le modèle E dessiné pour ce guide.", "« Les modèles A à D viennent de projets publiés ; le modèle E est dessiné pour ce guide »."),
 ("p157 · fiche A36", "« ni DMR, ni téléphone de relais » : traduction maladroite.", "« ni DMR, ni radio par réseau mobile (PoC) »."),
]

MANQUE = [
 ("Firmware Fusion v7", "A03, A08, A09 et les pavés sont en v6.3.0. À la sortie de la v7 : version, touches, applications nouvelles ou modifiées, et la mention « pour Fusion v6.3.0 » des applications des utilisateurs (A18b)."),
 ("Falcon (A10)", "Adresse du dépôt GitHub et procédure d'installation toujours à compléter."),
 ("GOGUFW (A12)", "Tableau des touches vide."),
 ("Touches des applications", "CW Mem, CW QSO Auto, Scan 406, Sonde MRZ, et les applications des utilisateurs sauf WRCX212 CB-40."),
 ("Paddle et firmwares CW", "La fiche A13 (Apex : « paddle externe par câble USB ») et les pavés CW USB et CW Keyer ne renvoient pas encore à la fiche A35."),
 ("POCSAG", "L'application POCSAG RX existe, mais le POCSAG (messageurs : fréquences, 512 / 1200 bauds, légalité) n'est expliqué dans aucune fiche."),
 ("Voix numérique", "DMR, D-STAR, C4FM (Fusion), dPMR, NXDN : citées, jamais expliquées (comment les reconnaître, décodage SDR avec DSD+ ou SDRangel, légalité)."),
 ("Radiofax (fiche 29)", "Le tableau ne reprend pas JMH (Tokyo), NMG (La Nouvelle-Orléans) et NOJ (Kodiak), présents sur la carte page 10."),
 ("Carte page 10", "Fréquences de CHU, BPC, RWM, des VOLMET et des radiofax non confirmées en ligne ; sites de radiosondes de mémoire."),
 ("Crédits", "Personnes citées dans les fiches mais absentes de la page de crédits : Ricardo Caratti (PU2CLR), Dave (G8PTN), Max Arnold (R9UCL), Nikita (Goshante), Ralph Xavier, H.J. Berndt, Ivo Brugnera (I6IBE, nom complet), NTOIVOLA, egzumer, Dual Tachyon, n7six, briand (dépôt d'Apex), sirruf, fernandofatech (PU2QTF), lsongdev, 13HN2709, hertzg. À ajouter si tu es d'accord."),
 ("UV-K10 Pro (A36)", "Fiche de départ : à compléter à la sortie (commandes, menus, firmwares, programmation, accessoires)."),
 ("Éditions EN, ES, DE", "Restées en V3.x : à refaire à partir de la V4 relue (une langue d'abord, puis les autres)."),
]

OK = [
 "Aucun renvoi « fiche X » vers une fiche inexistante (contrôle automatique sur les 159 pages).",
 "Calculs de la fiche 1 (formules, horizon radio, affaiblissement, PIRE, parabole) et tableau des tailles d'antenne.",
 "Conversion des canaux 8,33 kHz (fiche 9) ; trames ADS-B décodées (fiche 10) ; message AIS décodé (fiche 13).",
 "Sommes de contrôle des phrases NMEA (fiche 20) ; table Baudot ITA2 (fiche 24) ; tons CCIR, ZVEI, EEA et EIA (fiche 25).",
 "Exemple de trame KISS octet par octet (fiche 27) ; codes VIS et durées SSTV (fiche 28) ; Morse et ponctuation (fiche 34).",
 "Fréquences HF de détresse et DSC (fiches 14 et 21) ; MID ; paires de fréquences ILS ; calcul du VFO de la radio A30.",
]


def tab(rows, head, fr):
    return Tab([head] + rows, fr, bold_first=False)


def story():
    s = [H("Relecture de la V4.0 beta : ce qu'il faut valider, corriger ou compléter")]
    s += [Note("Comment lire ce document.",
               "Relecture complète du texte du livre (159 pages, fiche par fiche) et contrôles automatiques (renvois, écritures, pages peu remplies). "
               "Le livre n'a pas été modifié : il reste en V4.0 beta. Les points sont classés en quatre parties : "
               "<b>1. à valider</b> (une décision t'appartient : coche oui ou non), <b>2. corrections simples</b> (fautes, incohérences : je les fais à la prochaine version sauf avis contraire), "
               "<b>3. manques et oublis</b>, <b>4. ce qui a été vérifié et qui est juste</b>. Les numéros de page sont ceux du PDF de la V4.0 beta.")]
    s += [Sp(2), Kpi([(str(len(VALID)), "points à valider"), (str(len(CORR)), "corrections simples"), (str(len(MANQUE)), "manques et oublis"), ("0", "renvoi cassé")])] if "Kpi" in globals() else []
    s += [Sp(3), H("1. À valider par toi"), Spacer(1, 0.5)]
    s += [tab([[str(i + 1), w, f, p, BOX] for i, (w, f, p) in enumerate(VALID)], ["N°", "Où", "Constat", "Proposition", "D'accord ?"], [0.35, 1.25, 3.0, 2.6, 1.0])]
    s += [CondPageBreak(40 * mm), H("2. Corrections simples"), Spacer(1, 0.5)]
    s += [P("Fautes de frappe, incohérences entre fiches et renvois à corriger. Sauf avis contraire de ta part, je les applique toutes à la prochaine version.")]
    s += [tab([[str(i + 1), w, f, p] for i, (w, f, p) in enumerate(CORR)], ["N°", "Où", "Constat", "Correction"], [0.35, 1.45, 3.4, 2.8])]
    s += [CondPageBreak(40 * mm), H("3. Manques et oublis"), Spacer(1, 0.5)]
    s += [tab([[str(i + 1), w, f, BOX] for i, (w, f) in enumerate(MANQUE)], ["N°", "Sujet", "Ce qui manque", "À faire ?"], [0.35, 1.5, 5.15, 1.0])]
    s += [CondPageBreak(30 * mm), H("4. Vérifié, sans problème")]
    s += Bul(OK)
    s += [Sp(3), Note("Limites de cette relecture.",
                      "La relecture porte sur le texte. Les schémas et les images n'ont été regardés que sur les pages modifiées en V4. "
                      "Les valeurs marquées « de mémoire » n'ont pas toutes été revérifiées en ligne : seules celles citées ci-dessus l'ont été par le calcul ou par une source.")]
    return s


STATE.update(ch=None, num="", title="", sub="", badge="", _outch=None, pages={}, total=0)
def build():
    doc = BaseDocTemplate("FR-relecture-V4.0beta-OBradio.pdf", pagesize=A4, title="OpenBookRadio - Relecture V4.0 beta", author="ic3ric4 (ic3fr)",
                          leftMargin=MX, rightMargin=MX, topMargin=34*mm, bottomMargin=17*mm)
    body = Frame(MX, 17*mm, FW, PH - 34*mm - 17*mm, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="body", frames=[body], onPageEnd=lib.draw_page)])
    doc.build(story()); return doc.page
n = build(); STATE["total"] = n; n = build(); print("pages", n)
