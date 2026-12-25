# -*- coding: utf-8 -*-
from lib import *


def story():
    s = []
    s += Fiche("32", 7, "32", "Applications overlay : touches", "Pense-bête des touches de chaque application, d'après le wiki F4HWN", "vérifié en ligne")
    s += [Note("Lecture.",
               "Lancer une application : <b>F + 7</b>, après avoir réglé le VFO de réception (modulation et fréquence). <b>NAV</b> = UP / DOWN sur UV-K5 V3, LEFT / RIGHT sur UV-K1. <b>F puis X</b> = appuyer sur F puis sur la touche : en général l'action inverse. "
               "<b>EXIT</b> quitte toutes les applications. Elles demandent Fusion v8 et la version d'application publiée avec elle, installée avec UV Studio. Seules les touches documentées sont listées : les autres n'ont pas d'action connue."),
          Sp(3)]

    def T(title, rows):
        return [H(title), Tab([["Application", "Touches"]] + rows, [1.5, 6.5])]

    s += T("Chercher une source, une balise", [
        ["Sig Finder", "1 : FOLLOW / SWEEP · 2 (F puis 2) : mode audio · 3 (F puis 3) ou NAV : atténuation · 4 : atténuation auto · 5 : vitesse de décroissance · 6 : rétroéclairage · M : remise à zéro · F maintenu : verrouille"],
        ["FoxHunt", "1 : barre ou historique · 2 : audio (silence, bips, son) · 3 : atténuation 0 / 6 / 15 / 27 dB · F puis 2 ou 3 : en arrière · M : remet PK, MN et tendance à zéro · touche latérale : Beacon"],
        ["Beacon (émission)", "1 : durée d'émission 5 à 60 s · 2 : silence 5 à 240 s · 3 : identifiant MOE / MOI / MOS / MOH / MO5 / MO / CALL · M : arrête, nouveau silence · touche latérale : FoxHunt"],
        ["Beam (émission)", "NAV : émission ou réception · M : envoie le canal ou attend un paquet · EXIT : arrête ou quitte. Un seul canal reçu par lancement"],
        ["EPIRB 406", "NAV : message précédent ou suivant · 4 / 6 : -5 / +5 kHz (±50 kHz) · 5 : retour au VFO · 1 : haut-parleur · * : vue compacte · M : efface · 7 puis M : QR Map"],
        ["QR Map", "1 Google · 2 Apple · 3 geo: · 4 OpenStreetMap · 5 texte · NAV : format suivant · EXIT : retour à l'application · EXIT maintenu : écran normal"],
        ["PMR446 (émission)", "NAV : canal · 1 à 9 (puis 0 à 6) : numéro de canal · * : balayage · M : canal, code RX, code TX, puissance · # : reprend le code reçu · SIDE1 : moniteur · SIDE2 : canal d'urgence 7, code 7, à pleine puissance dès le PTT"],
        ["AirCopy (émission)", "1 : recevoir ou envoyer (RX / TX) · 2 : radio ou câble (AIR / LINK) · NAV : quoi copier · M : démarre, d'abord sur la radio qui reçoit · EXIT : annule, puis quitte. Même version sur les deux radios"],
    ])
    s += T("Avions, bateaux, messages", [
        ["ACARS RX", "NAV : défile, puis message plus récent ou plus ancien · * : vue compacte · 1 : audio · F : message décodé ou brut · 2 : efface (AM, fréquence ACARS locale)"],
        ["AIS RX", "NAV : défile, puis navire suivant (8 gardés) · * : vue compacte · 1 : audio brut · M : fige la liste · 2 : efface (FM, 161,975 ou 162,025 MHz)"],
        ["ATIS RX", "NAV : station plus récente ou plus ancienne (8 gardées) · 1 : haut-parleur · 2 : efface"],
        ["DSC RX", "NAV : appel plus récent ou plus ancien (6 gardés) · 1 : audio · 2 : efface. Détresse et urgence : écran inversé, LED verte, bip (canal 70, 156,525 MHz)"],
        ["POCSAG RX", "NAV : défile, puis page suivante · * : vue compacte · 1 : audio brut · 2 : efface · 3 : détails ou statistiques · 4 : conserve les pages à tonalité seule (FM large, 10 pages)"],
    ])
    s += T("Radiosondes", [
        ["Sonde", "0 (F puis 0) ou NAV : M10, M20, MRZ, RS41, Auto · 1 : haut-parleur · 2 (F puis 2) : +5 / -5 kHz, ±50 kHz · 3 (F puis 3) : atténuation · 4 : retour à la fréquence du VFO · 5 : bip de décodage · 7 : QR Map · M : GeoNav · EXIT : quitte. VFO en FM large ; M10 : trames standard seulement ; RS41 : signal propre nécessaire"],
        ["GeoNav", "M dans Sonde ou dans APRS RX ouvre GeoNav ; EXIT y revient. Ta position : GPS d'un K1Viewer, sinon celle saisie dans l'écran EDIT d'APRS. La réception est en pause pendant GeoNav"],
    ])
    s += T("APRS et KISS", [
        ["APRS (émission)", "SIDE1 : RX, TX, puis MSG · SIDE2 court : EDIT (indicatif, SSID, position, chemin, symbole, commentaire) · SIDE2 long : DIGI · RX : UP / DOWN défile, puis trame suivante ; 1 haut-parleur ; 2 efface le journal ; M : GeoNav ; * : vue compacte · TX : M envoie la balise ; 1 / 2 (F puis : baisse) niveau et twist ; 3 : intervalle OFF, 1 à 60 min (F puis 3 : arrêt) · MSG : To, Text, Send ; M ouvre ou envoie (3 essais, 30 s d'écart) · DIGI : EXIT arrête · PTT : sans effet"],
        ["KISS TNC", "1 : audio · 2 : trame d'essai vers l'hôte, sans radio · 3 : mode réception seule · EXIT : arrête (fiche 37)"],
    ])
    s += T("Tons, Morse, images", [
        ["ToneCall (émission)", "Liste : NAV choisit le préréglage (1 à 4), M ou PTT envoie, F modifie. Éditeur : 0 à 9 chiffres (8 max.), F efface, * norme (ZVEI-1 / 2, CCIR-1 / 2), M garde"],
        ["CW Decode", "NAV : défile · 0 : audio · * : police · 1 / F puis 1 : marge de seuil · 2 / F puis 2 : vitesse · 3 : AGC · 4 : recalibre · 5 : efface · 6 / F puis 6 : correction du quartz · M : aide"],
        ["CW Keyer (émission)", "PTT : porteuse · 1 : STRAIGHT / PADDLE · 8 : AUTO, IAMB A, IAMB B · 2 / 3 / 4 (F puis : en arrière) : vitesse, tonalité, délai · 5 : inverse points et traits · 0 : écoute · 6 : quartz · NAV : accord ±50 kHz · M : aide"],
        ["CW USB (émission)", "PTT : porteuse · SIDE1 / SIDE2 ou USB-C : manipulateur · 1 : STRAIGHT / PADDLE · 2 / 3 / 4 / 6 : vitesse, tonalité, délai, quartz (F puis : baisse) · 5 : inverse · 7 : port SIDE / USB · NAV : accord 100 Hz · 0 : écoute. Adaptateur passif seulement, jamais sur chargeur ni ordinateur"],
        ["SSTV (émission)", "M : envoie le logo · PTT : ignoré · 1 (F puis 1) : mode d'émission · 2 : 1 bit / tramé · 3 : haut-parleur · 4 : image / informations · EXIT : interrompt. VFO en FM"],
    ])
    s += T("Mesure et inspection", [
        ["Spectrum", "F + 5 : l'ouvre directement · touches et réglages : fiche K07"],
        ["RF Log", "NAV : défile (F puis NAV : première ou dernière ligne) · * : durée, niveau ou puissance, batterie · M : tout, RX ou TX · M long deux fois : efface le journal"],
        ["AF Scope", "M : SCOPE, TUNE, AF Spectro · NAV : base de temps · * maintenu : fige · 1 : STD / RAW · 2 : haut-parleur · 3 : gain · 4 : front · 5 : persistance · 0 : efface"],
        ["AF Spectro", "M : SPECTRO, SONO, AF Scope · NAV : plage 80 / 60 / 40 dB · * maintenu : fige · 1 : STD / RAW · 2 : haut-parleur · 3 : échantillonnage 9,6 / 19,2 / 38,4 kHz · 0 : efface"],
        ["Spectrum3D", "NAV : centre · 1 / 3 (F puis : sens inverse) : ±6,25 kHz, plage · 4 / 6 : rotation · 2 / 8 : inclinaison · 5 : remet · 0 : écoute du pic · * : vitesse · M : fige"],
        ["SystemInfo", "NAV : défile (sept sections : firmware, système, batterie, mémoire, identité, code, wiki)"],
        ["Flash Map", "1 à 0 : régions (config, calibration, logo, journal, firmware, apps, Sonic 4K...) · NAV : région (F : première ou dernière) · M : dump en lecture seule · * : HEX / TEXT"],
        ["Resistor", "NAV : bande · * (F puis *) : couleur suivante / précédente · 0 à 9 : couleur · M : 3, 4, 5, 6 bandes"],
        ["Cube3D, Plasma", "Cube3D : NAV vitesse · 1 à 9 forme · * suivante · F puis * : filaire / plein · M pause. Plasma : NAV vitesse · 1 à 9 scène · * rendu · 0 inverse · F : cycle auto · M pause"],
    ])
    s += [Sp(2), P("Source : wiki F4HWN (pages App-...), état au moment de la lecture. Les jeux ne sont pas repris.", st_cap)]
    return s
