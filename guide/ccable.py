# -*- coding: utf-8 -*-
"""Fiche DIY20 : câble de programmation pour UV-K1 / UV-K5 V3 (USB-C de données, ou double jack type Kenwood avec module USB-série 3,3 V).
Texte et schéma originaux (gen/gen_cable_prog.py). Brochage d'après les guides de câbles de miklor.com et de CHIRP (câbles type Baofeng / Kenwood, même prise sur les Quansheng)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("diy20", 10, "DIY20", "Câble de programmation pour UV-K1 et UV-K5 V3",
               "Le câble USB-C qui marche, et un câble double jack à fabriquer avec un module USB-série",
               "brochage vérifié en partie, à mesurer")
    s += [Note("En bref.",
               "L'UV-K1 et l'UV-K5 V3 se programment d'abord par leur <b>prise USB-C</b> : il suffit d'un câble USB-C qui transporte les <b>données</b>. "
               "Le câble <b>double jack</b> (type Kenwood, sur la prise micro / haut-parleur) est le plan B : prise USB-C abîmée, logiciel qui ne parle qu'au port série, ou câble USB-C introuvable. "
               "Il se fabrique avec un petit module USB-série réglé en <b>3,3 V</b>, deux fiches jack et trois fils.")]
    s += [H("Plan A : le bon câble USB-C")]
    s += Bul([
        "Beaucoup de câbles USB-C fournis avec des appareils ne font que <b>charger</b> : ils n'ont pas les fils de données. Avec eux, l'ordinateur ne voit rien.",
        "<b>Le test</b> : branche la radio allumée normalement. Sous Windows, un nouveau port COM apparaît dans le Gestionnaire de périphériques ; sous Linux, un /dev/ttyACM0 (commande <i>ls /dev/ttyACM*</i>). UV Studio (fiche 8) propose alors le port. Rien ne s'affiche : change de câble.",
        "Garde un câble court et de bonne qualité, et un de rechange dans le kit hors ligne (fiche 9). Marque-le (adhésif de couleur) pour ne pas le confondre avec un câble de charge.",
        "Le flashage du firmware avec UV Studio passe par l'USB-C, en mode DFU (fiche 8). Le câble double jack sert surtout à la programmation des canaux avec CHIRP.",
    ])
    s += [CondPageBreak(95 * mm), H("Plan B : le câble double jack à fabriquer")]
    s += [Img("cable_prog.png", width=FW, max_h=85 * mm,
              caption="Schéma dessiné pour ce guide. Seuls trois contacts servent : le manchon du jack 3,5 mm, la bague et le manchon du jack 2,5 mm.")]
    s += [Tab([
        ["Module USB-série", "Jack", "Contact", "Rôle"],
        ["TXD (sortie du module)", "3,5 mm", "manchon", "données envoyées à la radio"],
        ["RXD (entrée du module)", "2,5 mm", "bague", "données envoyées par la radio"],
        ["GND", "2,5 mm", "manchon", "masse"],
        ["VCC, 3V3, DTR, RTS…", "–", "–", "rien : laisse-les libres"],
        ["–", "3,5 mm", "pointe et bague", "rien : ne les relie à aucun fil"],
        ["–", "2,5 mm", "pointe", "rien"],
    ], [2.4, 1.2, 1.6, 2.8])]
    s += [H("Le matériel")]
    s += [Tab([
        ["Pièce", "Choix", "Remarque"],
        ["Module USB-série", "CP2102, CH340 ou FT232RL, avec une sortie <b>3,3 V</b>", "Sur les modules à cavalier 3,3 V / 5 V, mets le cavalier sur 3,3 V. Évite les PL2303 contrefaits (pilotes qui refusent de marcher)"],
        ["Jacks", "Un jack mâle 3,5 mm et un jack mâle 2,5 mm, stéréo (3 contacts), à souder", "Ou récupère le double jack d'un micro-haut-parleur hors d'usage, à condition qu'il ait 3 contacts sur chaque fiche"],
        ["Câble", "3 conducteurs souples, 1 m au plus", "Un vieux câble USB fait l'affaire"],
        ["Finition", "Gaine thermorétractable, colle chaude, entretoise", "Les deux fiches doivent garder l'écart des prises de la radio : mesure-le sur ta radio"],
    ], [1.8, 3.0, 3.2])]
    s += [CondPageBreak(70 * mm), H("Pas à pas")]
    s += Bul([
        "<b>1. Mesure d'abord.</b> Radio <b>éteinte</b>, glisse les fiches dans les prises et repère au multimètre (continuité) que le manchon du jack 2,5 mm est bien relié à la masse de la radio (le négatif des contacts de batterie). Les radios ne sont pas toutes câblées pareil : si ta mesure ne colle pas, ne soude rien et cherche le brochage de ton modèle.",
        "<b>2. Soude</b> trois fils : TXD vers le manchon 3,5 mm, RXD vers la bague 2,5 mm, GND vers le manchon 2,5 mm. Rien d'autre. Gaine chaque soudure.",
        "<b>3. Contrôle</b> au multimètre : aucun court-circuit entre les contacts d'une même fiche, ni entre les deux fiches (sauf par le module).",
        "<b>4. Installe le pilote</b> du module si l'ordinateur le demande (CP210x, CH34x ou FTDI, sur le site du fabricant de la puce). Sous Linux, il est déjà dans le système ; ajoute ton utilisateur au groupe « dialout ».",
        "<b>5. Essaie</b> avec CHIRP (fiche 7) : Radio → Télécharger depuis la radio, en choisissant le port du module et le pilote qui va avec le firmware de ta radio. Radio allumée, volume bas, fiches enfoncées à fond.",
        "<b>6. Ça ne répond pas ?</b> Échange les fils TXD et RXD : beaucoup de modules ont ces deux noms inversés. Vérifie ensuite que les fiches sont bien enfoncées, puis le cavalier 3,3 V.",
    ])
    s += [Note("Attention.",
               "<b>3,3 V, pas 5 V</b> : le microcontrôleur de la radio travaille en 3,3 V ; un module réglé en 5 V peut abîmer son entrée série. "
               "<b>Ne relie jamais VCC ni 3V3</b> à la radio : elle a sa batterie. "
               "Le manchon du jack 3,5 mm sert aussi au <b>PTT</b> sur ces prises : si la radio passe en émission quand tu branches le câble, débranche tout et vérifie le câblage (fil TXD relié à la masse par erreur, ou module non alimenté). "
               "Fais tes essais avec une charge fictive (fiche 61) ou l'antenne d'origine et une fréquence permise.")]
    s += [P("Le même câble double jack, avec un module CH340, CP210x, PL2303, FT232 ou CDC-ACM, relie aussi la radio à une tablette M5Stack Tab5 qui l'affiche et la pilote avec K1Viewer, à 38 400 bauds (fiche K18, branche v7 de Fusion).", st_cap)]
    s += [H("Sans module : une carte Arduino Uno")]
    s += [P("Une Arduino Uno peut servir de pont USB-série : relie sa broche RESET à GND (le microcontrôleur s'arrête, seule la puce USB travaille). "
            "Les noms des broches sont alors <b>inversés</b> : la broche 0 (RX) envoie vers la radio, la broche 1 (TX) reçoit de la radio. "
            "La Uno travaille en <b>5 V</b> : mets un pont diviseur sur la broche 0 (1 kΩ en série vers la radio, 2,2 kΩ vers la masse) pour descendre à 3,3 V environ. Adaptation proposée, non essayée.")]
    s += [Sp(2), P("Brochage des câbles de programmation type Baofeng / Kenwood : guides de câbles de miklor.com (Technical Section, Programming Cable) et de CHIRP (CableGuide) ; les câbles vendus pour l'UV-K5 utilisent la même prise. Texte et schéma faits pour ce guide.", st_cap)]
    s += [Sp(3)] + NotesBox(4, "Notes personnelles (module utilisé, port, pilote CHIRP)")
    import chydro
    s += chydro.story()  # fiche DIY21
    return s
