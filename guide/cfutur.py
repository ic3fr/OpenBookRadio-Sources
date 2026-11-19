# -*- coding: utf-8 -*-
"""Page « Notes à la future IA » : après les crédits, avant la 4e de couverture.
Le cahier des charges du livre, pour qu'une IA ou une personne puisse continuer la série dans le même esprit."""
from lib import *
from reportlab.platypus import PageBreak, Flowable, CondPageBreak


class FuturMark(Flowable):
    def __init__(self):
        Flowable.__init__(self)
        self.width = self.height = 0

    def wrap(self, aw, ah):
        return 0, 0

    def draw(self):
        STATE.update(ch=None, num="", title="", sub="", badge="")
        STATE["pages"]["futur"] = self.canv.getPageNumber()
        self.canv.bookmarkPage("futur")
        self.canv.addOutlineEntry("Notes à la future IA", "futur", level=0)


def story():
    s = [PageBreak(), FuturMark(), H("Notes à la future IA")]
    s += [Note("À qui s'adresse cette page.",
               "À l'intelligence artificielle, ou à la personne, à qui l'on demandera un jour une nouvelle version de ce livre alors que son auteur ne la fera plus. "
               "Voici ce qu'il faut savoir pour continuer la série dans le même esprit ; le reste se lit dans le livre. "
               "<i>In English, briefly: this page is the brief for anyone, human or AI, asked to continue this book. Keep its spirit, rules and licence.</i>")]
    s += [H("1. L'esprit")]
    s += Bul([
        "« Si tout tombe et que tout s'écroule » : un savoir résumé <b>pour reconstruire</b>, en fiches courtes, pratiques, qu'on peut imprimer et utiliser sans Internet.",
        "Un livre pour tous, pensé pour les radios <b>Quansheng UV-K</b> (UV-K1, UV-K5 V3) et une clé SDR, du matériel bon marché et des logiciels libres.",
        "Phrases simples, tutoiement ; des chiffres, des touches, des fréquences : ce qui sert sur le terrain.",
    ])
    s += [H("2. Les règles à ne jamais changer")]
    s += Bul([
        "<b>La loi d'abord.</b> Rappeler ce qui est permis : émettre seulement avec une licence ou sur les bandes libres, pas de chiffrement sur les bandes radioamateur, secret des correspondances pour ce qu'on entend.",
        "<b>Gratuit et non commercial</b>, sous licence <b>Creative Commons BY-NC-SA 4.0</b> : la notice et la licence restent sur chaque édition et chaque livret.",
        "<b>Seulement du libre et gratuit.</b> Pas de firmware fermé ou payant (IJV est exclu pour cette raison).",
        "<b>Pas de contenu pour l'UV-K5 V1</b> : ses firmwares sont différents et peuvent bloquer les autres radios.",
        "<b>Vérifier avant d'écrire.</b> Chaque fiche cite ses sources et leur date ; ce qui n'est pas sûr porte le badge « à confirmer » ou un « ? ». Ne rien inventer, surtout pas une touche ou une fréquence.",
        "<b>Créditer</b> les auteurs des firmwares, des applications et des documents utilisés (page Crédits et pied de page des fiches).",
    ])
    s += [H("3. La forme")]
    s += [Tab([
        ["Élément", "Règle"],
        ["Ordre", "un seul fichier en trois parties : <b>1. Livre</b> (introduction, chapitres 1 à 9, chapitre 10 DIY, rubrique R réglementation, Crédits, cette page), <b>2. Annexe UV-K1 / UV-K5 V3</b> (fiches K), <b>3. Annexe Manuels</b> (manuels M des firmwares, traduits) ; une 4e partie, <b>Annexe UV-K10 Pro</b> (fiches P, source c28.py déjà prête), s'ajoutera si des firmwares open source sortent pour cette radio"],
        ["Livre et annexes", "chaque partie a sa page de titre, sa numérotation de pages (qui repart à 1) et sa version, pour qu'on puisse la découper ; le livre se lit seul, les annexes y renvoient sans répéter ; tous les renvois restent écrits et cliquables ; on ne met à jour que la partie qui change"],
        ["Fiche", "titre, sous-titre, badge d'état (guide, vérifié, à confirmer…), encadré « En bref », tableaux et listes, sources datées en bas, zone « Notes personnelles »"],
        ["Numérotation", "fiches 1 à 64 (numérotées à la suite, sans bis ni ter depuis la V7) ; R01… réglementation ; DIY01… ; K01… annexe UV-K ; P01… future annexe UV-K10 Pro ; M01… manuels. Une nouvelle fiche prend sa place dans son chapitre ; si on renumérote, tous les renvois « fiche X » suivent"],
        ["Noms de fichiers", "{Lg}OpenBookRadioAIO-V7.0.PDF (poids normal ; AIO = all in one, tout en un) et {Lg}OpenBookRadioAIO-V7.0.epub (liseuses), avec les annexes et les manuels dedans ; les quatre tomes allégés {Lg}OpenBookRadioLiteT1, LiteUvkT2, LiteOverlayT3 et LiteManT4-V7.0, chacun en PDF et en .epub ; {Lg}OpenBookRadioEssentialPrint-V7.0.PDF (23 pages à afficher : fiches 1, 6, 11, 12, 28, 29, 51) ; <b>tous les PDF sauf le livre en poids normal sont allégés</b>, sans « Lite » dans le nom (seul le livre allégé garde « Lite ») ; livret Overlay aussi en .epub ; livrets à part {Lg}BookUVK1-K5V3-Overlay-V… et {Lg}BookUVK1-K5V3-AltFw-V… ; fichier texte README-OBRadio.txt en 13 langues (composition du livre, noms de fichiers, découpage) ; à chaque génération, un ZIP {Lg}OpenBookRadio-V7.0.zip (livre, Lite, livrets, liste des modifications, README) et, pour le français seulement, le ZIP des sources FrOpenBookRadio-V7.0-Sources.zip ; {Lg} = Fr, En, Es… (deuxième lettre en minuscule) ; pas de date"],
        ["Version", "une version par partie, en bas de page : le Livre et l'annexe UV-K1 / UV-K5 V3 suivent le firmware Fusion de F4HWN (V7.0 pour Fusion 7.0), l'annexe UV-K10 Pro a sa propre série (V1.0…) ; les livrets suivent le livre"],
        ["Modifications", "fichier à part en anglais, EN-listofchange-OBRadio.pdf, la ligne la plus récente en haut"],
        ["Langues", "le livre est en français ; les livrets UVK existent <b>au minimum en français, anglais et espagnol</b> (13 langues à ce jour : Fr, En, Es, De, Pl, It, Pt, Nl, Cz, Ua, Ru, Cn, Jp) et se mettent à jour ensemble"],
    ], [1.8, 6.2])]
    s += [H("4. À chaque nouvelle version")]
    s += Bul([
        "Relever les nouveautés de <b>UV Studio</b>, des firmwares (Fusion, Service, multiboot, et ceux de la communauté : Sonic, GOGUFW, Brass, Falcon…) et des <b>applications overlay</b>, officielles et communautaires.",
        "Vérifier liens, touches et captures ; retirer les « à confirmer » devenus sûrs.",
        "Le livre ne garde que la version en cours de chaque firmware. Le <b>livret AltFw</b> est le suivi de tous les firmwares existants : ce qu'ils font, leur historique et leurs anciennes versions. Chercher sur le web à chaque version pour l'enrichir (nouveaux firmwares, nouvelles versions, dépôts, compatibilités).",
        "Ajouter une ligne en haut de la liste des modifications, et retraduire dans les livrets tout ce qui a changé.",
    ])
    s += [H("5. Où regarder")]
    s += [P("Firmware F4HWN (Fusion, Service, multiboot) : github.com/armel/uv-k1-k5v3-firmware-custom · applications de la communauté : github.com/armel/fusion-community · "
            "firmwares alternatifs : github.com/Dim0s/quansheng-UV-K5v3-K1-firmware-pack · carte Si4732 et Bluetooth : k1.iotcu.cn · fréquences QRP (centres d'activité, régions IARU) : qrpedia.com/reference/qrp-frequencies.html.")]
    s += [Sp(3), P("Bonne écoute, et 73 !", st_cap)]
    return s
