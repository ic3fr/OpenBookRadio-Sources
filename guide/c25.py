# -*- coding: utf-8 -*-
"""Fiche CHIRP (chapitre 1) : canaux, firmware, flashage, mode développeur."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("7", 0, "7", "CHIRP : programmer les canaux de la radio", "Fichier de canaux, firmware, flashage : ne pas les confondre ; mode développeur et pilotes Python", "de mémoire, à vérifier")
    s += [Note("En bref.",
               "<b>CHIRP</b> est un logiciel libre et gratuit qui écrit dans la radio ses <b>canaux</b> (fréquences, noms, tons) et ses <b>réglages</b>. "
               "Il ne remplace <b>pas</b> le firmware : changer le programme de la radio, c'est un <b>flashage</b>, qui se fait avec un autre outil (UV Studio, fiche K03). "
               "Un fichier de canaux est une liste, un firmware est le programme qui la lit.")]
    s += [Sp(3), H("Trois choses à ne pas confondre"),
          Img("chirp_schema.png", width=FW * 0.92, max_h=84 * mm, caption="Deux voies séparées : les canaux passent par CHIRP, le programme de la radio par UV Studio. La calibration reste propre à chaque radio."),
          Tab([
        ["", "Fichier de canaux", "Firmware", "Calibration"],
        ["Ce que c'est", "La liste des stations programmées : fréquence, nom, mode, tons, puissance, réglages", "Le programme du microcontrôleur : menus, spectre, applications, fonctions", "Réglages d'usine de la partie radio, propres à chaque exemplaire"],
        ["Fichier", "<b>.img</b> (image de la radio) ou <b>.csv</b> (liste lisible)", "<b>.bin</b> (selon le projet)", "Sauvegarde faite avec UV Studio"],
        ["Outil", "CHIRP (cette fiche)", "UV Studio, mode DFU (fiche K03)", "UV Studio"],
        ["Risque", "Faible : on réécrit les canaux et on peut tout restaurer", "Réel : un mauvais fichier peut rendre la radio inutilisable", "Une calibration d'une autre radio dégrade réception et émission"],
        ["Quand", "Quand tu changes de stations ou de réglages", "Pour changer de firmware ou de version", "Avant tout flashage"],
    ], [1.0, 2.6, 2.4, 2.0]), Sp(2)]
    s += [Note("Règle simple.", "Après un flashage, les canaux d'un autre firmware peuvent être incompatibles : <b>écris-les avec le pilote CHIRP du firmware installé</b>, pas avec celui d'un autre. Une image .img n'a de sens qu'avec le pilote qui l'a produite.")]
    s += [H("Programmer les canaux pas à pas")]
    s += Bul([
        "<b>1. Lire d'abord la radio</b> : Radio → Télécharger depuis la radio (modèle et port), puis <b>enregistre l'image</b> (.img) avant toute modification. C'est ta sauvegarde.",
        "<b>2. Modifier</b> : une ligne par canal (numéro, nom, fréquence, décalage, tons, mode, puissance). On copie-colle depuis un tableur ou on importe un .csv.",
        "<b>3. Écrire</b> : Radio → Envoyer vers la radio. Garde la radio allumée et le câble en place jusqu'à la fin.",
        "<b>4. Vérifier</b> sur la radio ; si le comportement est étrange, restaure l'image sauvegardée.",
        "<b>Câble et port</b> : l'UV-K1 et l'UV-K5 V3 se branchent en USB-C avec un câble de données (pas un câble de charge seule), ou avec un câble de programmation double jack (type Kenwood) sur la prise micro / haut-parleur. Sous Windows, vérifie le port COM ; sous Linux, ton utilisateur doit appartenir au groupe « dialout » (selon la distribution).",
        "<b>Erreur « mauvais modèle » ou « clone »</b> : presque toujours un pilote qui ne correspond pas au firmware installé (voir la partie suivante).",
    ])
    s += [CondPageBreak(75 * mm), H("Fichier .csv : une liste à partager"), P("Un .csv de canaux se lit dans un tableur. Colonnes usuelles de CHIRP (de mémoire) :"), Tab([
        ["Colonne", "Sens", "Exemple"],
        ["Location", "Numéro du canal dans la radio", "1"],
        ["Name", "Nom affiché (longueur limitée)", "ISS"],
        ["Frequency", "Fréquence en MHz", "145.800000"],
        ["Duplex, Offset", "Sens et valeur du décalage (relais)", "-, 0.600000"],
        ["Tone, rToneFreq, cToneFreq, DtcsCode", "Mode de sous-ton et fréquence CTCSS ou code DCS", "Tone, 88.5"],
        ["Mode, Tstep, Skip, Power", "Modulation (FM, AM, NFM), pas, saut au balayage, puissance", "FM, 12.5, , Low"],
    ], [2.6, 3.2, 2.2]),
          P("Dans le fichier, les nombres s'écrivent avec un <b>point décimal</b> (145.800000) : la virgule sépare les colonnes.", st_cap),
          P("Un fichier .csv se partage et se lit sur n'importe quel ordinateur ; un .img ne s'ouvre qu'avec CHIRP et le bon pilote. Écouter est libre : n'écris jamais dans la radio une fréquence où tu n'as pas le droit d'émettre (fiche R01).", st_cap), Sp(2)]

    s += [CondPageBreak(60 * mm), H("Pilotes : pourquoi un firmware a le sien")]
    s += [P("CHIRP connaît la structure de la mémoire de chaque radio par un <b>pilote</b> (un fichier Python). Or un firmware modifié, comme Fusion ou GOGUFW, <b>ajoute ou déplace des réglages</b> dans la mémoire : le pilote standard ne les voit pas ou les lit mal. "
            "Les projets livrent donc <b>leur propre pilote</b> avec chaque version (fiches K03, K08, K13) : prends celui de l'archive du firmware que tu as flashé, pas un ancien.")]
    s += [H("Mode développeur et chargement d'un pilote Python")]
    s += [Note("À lire d'abord.", "Un pilote chargé est un <b>programme Python exécuté sur ton ordinateur</b>. Ne charge que des fichiers venant du dépôt officiel du firmware (fiche K03). Un fichier inconnu peut faire n'importe quoi sur ta machine.")]
    s += Bul([
        "<b>1. Version de CHIRP</b> : prends une version récente. Les pilotes de firmwares récents se chargent dans la version actuelle de CHIRP (« chirp-next », écrite en Python 3). Vérifie sur la page du firmware laquelle est attendue.",
        "<b>2. Récupérer le pilote</b> : un fichier .py dans l'archive de la version du firmware (par exemple celui de F4HWN, de GOGUFW, ou le dossier « chirp » de l'archive Falcon), à enregistrer sur ton ordinateur.",
        "<b>3. Activer le mode développeur</b> : menu Aide (Help), « Developer Mode » (de mémoire) ; un nouveau menu apparaît après avoir confirmé, et un redémarrage de CHIRP peut être demandé.",
        "<b>4. Charger le module</b> : Fichier → « Load Module » (charger un module), choisis le fichier .py et confirme l'avertissement de sécurité.",
        "<b>5. Choisir la radio</b> : dans la liste des modèles, un nouveau modèle correspondant au pilote apparaît ; sélectionne-le, puis télécharge la radio. Le chargement est à refaire à chaque démarrage (à vérifier selon la version).",
    ])
    s += [H("Ce que le mode développeur ajoute")]
    s += Bul([
        "<b>Charger un module</b> (le pilote .py) : c'est le plus utile pour nos radios.",
        "<b>Outils d'analyse</b> de la mémoire brute (affichage hexadécimal, comparaison de deux images) : pratique pour comprendre ce qu'un firmware change, inutile pour un usage courant.",
        "<b>Journal et messages de diagnostic</b> plus détaillés en cas d'erreur de lecture.",
    ])
    s += [H("Quand ça ne marche pas"), Tab([
        ["Symptôme", "Cause probable", "Que faire"],
        ["Radio non détectée", "Câble ou port incorrect, radio éteinte", "Autre câble, autre port, radio allumée ; vérifier le port COM ou le groupe dialout"],
        ["Erreur à la lecture ou « clone »", "Pilote qui ne correspond pas au firmware", "Charger le pilote livré avec la version flashée"],
        ["Noms ou réglages bizarres", "Image écrite avec un autre pilote", "Restaurer l'image sauvegardée avec le bon pilote"],
        ["Plus de modèle de ton firmware", "Module non chargé", "Mode développeur, puis Load Module, à refaire au démarrage"],
        ["Radio qui ne démarre plus après un flashage", "Flashage interrompu ou mauvais fichier", "Reflasher avec UV Studio en mode DFU (fiche K03)"],
    ], [2.2, 2.8, 3.0])]
    s += [Sp(3)] + NotesBox(4, "Notes personnelles (version de CHIRP, pilotes utilisés, sauvegardes d'images)")
    return s
