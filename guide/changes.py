# -*- coding: utf-8 -*-
"""Page « Liste des modifications » (avant la 4e de couverture).
Règle : chaque modification du livre ajoute UNE ligne EN HAUT de CHANGES : date, version, utilisateur, modification.
Le nom de fichier ne change pas de convention, quelle que soit la personne qui modifie."""
from lib import *
from reportlab.platypus import Flowable, PageBreak

FILE_PATTERN = "(Lg)OpenBookRadio-(Version)-MMAA.PDF"

# (date AAAA-MM-JJ, version, utilisateur, modification) : la plus récente en premier
CHANGES = [
    ("2026-11-02", "V3.9", "ic3ric4", "Créateurs originaux mentionnés en pied de page, à droite, en gris clair (F4HWN, muzkr, Robby69400, Gogu-Qs, NR7Y et auteurs des outils cités) ; « (F4HWN) » ajouté aux titres de Labs (A09) et de Multiboot (A02) et au sommaire."),
    ("2026-11-02", "V3.8", "ic3ric4", "Applications overlay : fiche A14 en liste alphabétique (icône, nom, fonction), fiches A15 à A18 en pavés par ordre alphabétique (écran réel, touches, description, liseré vert pour la réception seule et rouge pour les applications qui peuvent émettre) ; Cube3D et Plasma retirés ; renvois et index mis à jour (une entrée par application)."),
    ("2026-11-02", "V3.7", "ic3ric4", "Nouveaux contenus : VOR (fiche 15, devenue « ILS et VOR »), modulation des radiosondes et sites de lancement (fiche 18), JS8Call, WSPR, Winlink et VARA (fiche 26), LoRa APRS et APRS 9600 bauds (fiche 29), reconnaître son matériel (fiche 3), récupération en mode DFU (A03), Yagi portative, QFH et discône (A19), ADRASEC et CRR (A00a), ANTARES vers RRF (fiche 24), balises SGB (fiche 25), BeiDou et EGNOS (fiche 23), SFI, indice K et ligne grise (fiche 1), index remis dans l'ordre alphabétique."),
    ("2026-11-02", "V3.6", "ic3ric4", "Suppression de la ligne de version sur la page 3 ; numéro de version (0,1 de plus à chaque modification) affiché dans le pied de page de chaque page et dans le nom du fichier."),
    ("2026-11-01", "V3.5", "ic3ric4", "Relecture complète : corrections techniques et de renvois (DSC, ADS-B, satellites météo, CB, relais 70 cm, batterie 18650, ESP32...), versions vérifiées (F4HWN 6.3.0, GOGUFW 3.3.5, Sonic V73, Apex 1.4, ATS Mini 2.45, UV Studio 2.3.0), menus DTMF de F4HWN dans la fiche 8, frise du spectre dans la fiche 1, logos des applications overlay (A14 à A18) et applications manquantes du catalogue."),
    ("2026-11-01", "V3.4", "ic3ric4", "Liseré de couleur de 3 mm sur le bord droit de chaque fiche et triangle avec le numéro de fiche en bas à droite ; nouveau chapitre 9 « Allez plus loin » avec la fiche 8 (CTCSS, DCS et DTMF, schéma de trois radios) ; 71 fiches."),
    ("2026-11-01", "V3.3", "ic3ric4", "Ajout de la carte des régions IARU (avant la fiche 9) et des bandes radioamateur et broadcast des régions 2 et 3 (après la fiche 10)."),
    ("2026-11-01", "V3.2", "ic3ric4", "Première édition anglaise (EN) : textes, schémas, images et couvertures traduits."),
    ("2026-11-01", "V3.1", "ic3ric4", "Ajout de cette liste des modifications avant la page de fin. Nouvelle règle de nom de fichier : langue, version, mois et année (exemple : FROpenBookRadio-V3.6-1126.PDF)."),
    ("2026-10-31", "V3.0", "ic3ric4", "Point de départ de la liste : version V3 bêta, 70 fiches (chapitres 1 à 8, annexes A00, A1 et A2, de A00a à A34)."),
]


class ChangesMark(Flowable):
    """Page sans chapitre : en-tête neutre, signet, page de départ pour le sommaire."""
    def __init__(self):
        Flowable.__init__(self)
        self.width = self.height = 0

    def wrap(self, aw, ah):
        return 0, 0

    def draw(self):
        STATE.update(ch=None, num="", title="", sub="", badge="")
        STATE["pages"]["modifs"] = self.canv.getPageNumber()
        self.canv.bookmarkPage("modifs")
        self.canv.addOutlineEntry("Liste des modifications", "modifs", level=0)


def filename(lang="FR", version=None, mmaa=None):
    v = version or CHANGES[0][1]
    d = CHANGES[0][0]
    m = mmaa or (d[5:7] + d[2:4])
    return f"{lang}OpenBookRadio-{v}-{m}.PDF"


def story():
    s = [PageBreak(), ChangesMark(), H("Liste des modifications")]
    s += [P("Cette page recense les modifications du livre, de la plus récente à la plus ancienne : la <b>date</b>, la <b>version</b>, "
            "l'<b>utilisateur</b> (pseudo) de la personne qui a fait la modification, et ce qui a changé. "
            "Toute personne qui modifie le livre ajoute une ligne en haut de la liste avec son pseudo."), Sp(3)]
    rows = [["Date", "Version", "Utilisateur", "Modification"]]
    for d, v, u, t in CHANGES:
        rows.append([f"{d[8:10]}/{d[5:7]}/{d[0:4]}", v, u, t])
    s += [Tab(rows, [1.1, 0.8, 1.2, 5.0], bold_first=False), Sp(4)]
    s += [H("Nom du fichier")]
    s += [P("Le fichier du livre se nomme toujours <b>(Lg)OpenBookRadio-(Version)-MMAA.PDF</b>, quelle que soit la personne qui le modifie :")]
    s += Bul([
        "<b>(Lg)</b> : les deux lettres de la langue du livre (FR pour le français, EN, ES, DE...).",
        "<b>(Version)</b> : le numéro de version, augmenté de 0,1 à chaque modification (V3.9, V3.10...).",
        "<b>MMAA</b> : le mois et l'année à deux chiffres de la modification (novembre 2026 : 1126).",
        f"Exemple pour cette version : <b>{filename()}</b>.",
    ])
    return s
