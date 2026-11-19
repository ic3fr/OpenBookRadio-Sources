# -*- coding: utf-8 -*-
"""Page de crédits (avant la 4e de couverture) : les personnes derrière les projets et les informations du guide."""
import unicodedata
from lib import *
from reportlab.platypus import PageBreak, Flowable

PROJETS = [
    ("Firmwares Fusion, Service, Multiboot, K1Viewer", "Armel (F4HWN) et muzkr"),
    ("Firmwares Sonic, GOGUFW, Brass", "Robby69400 ; Gogu-Qs ; NR7Y"),
    ("Applications des utilisateurs (fusion-community)", "atakusi, SP6HAX, DO7OO, Maciekbac, WRCX212, Bob Strijk, Alex, BernieMad, Claudiu Panga, MBHG, Nosen92, M3COL, Kosta, anthony m7taw"),
    ("CHIRP", "Dan Smith (KK7DS)"),
    ("acarsdec", "Thierry Leconte (F4ICR)"),
    ("Radiosondes : auto_rx et SondeHub", "Mark Jessop (VK5QI)"),
    ("rtl_433", "Benjamin Larsson"),
    ("Meshtastic", "Kevin Hester"),
    ("FT8 et WSPR", "Joe Taylor (K1JT) et Steve Franke (K9AN)"),
    ("APRS", "Bob Bruninga (WB4APR)"),
    ("KISS TNC", "Mike Chepponis (K3MC) et Phil Karn (KA9Q)"),
    ("SSTV", "Copthorne Macdonald"),
    ("Antennes et montages du chapitre DIY", "EA4CYQ (IOio) ; EA1HBX (SATCOM) ; I6IBE (turnstile) ; Robin Couton, dit Bolo (TarSat STE)"),
    ("Paddles et manipulateurs (fiche DIY18)", "Iacopo Giangrandi ; Jim Nestor (WK8G/2) ; EA7HVO ; PY2OHH ; PP5VX"),
    ("Documentation du guide (rédigée à l'aide d'une IA)", "Aymeric (ic3ric4)"),
]
# toutes les personnes, sans rôle, par ordre alphabétique : l'auteur du guide y figure comme les autres
PERSONNES = [
    "Armel (F4HWN)", "atakusi", "Aymeric (ic3ric4)", "Benjamin Larsson", "Bob Bruninga (WB4APR)", "Copthorne Macdonald",
    "Dan Smith (KK7DS)", "DO7OO", "EA1HBX", "EA4CYQ", "EA7HVO", "Gogu-Qs", "I6IBE", "Iacopo Giangrandi", "Jim Nestor (WK8G/2)",
    "Joe Taylor (K1JT)", "Kevin Hester", "Maciekbac", "Mark Jessop (VK5QI)", "Mike Chepponis (K3MC)", "muzkr", "NR7Y",
    "Phil Karn (KA9Q)", "PP5VX", "PY2OHH", "Robby69400", "SP6HAX", "Steve Franke (K9AN)", "Thierry Leconte (F4ICR)", "WRCX212",
]


class CreditsMark(Flowable):
    def __init__(self):
        Flowable.__init__(self)
        self.width = self.height = 0

    def wrap(self, aw, ah):
        return 0, 0

    def draw(self):
        STATE.update(ch=None, num="", title="", sub="", badge="")
        STATE["pages"]["credits"] = self.canv.getPageNumber()
        self.canv.bookmarkPage("credits")
        self.canv.addOutlineEntry("Crédits", "credits", level=0)


def story():
    key = lambda n: unicodedata.normalize("NFD", n).encode("ascii", "ignore").decode().lower()
    s = [PageBreak(), CreditsMark(), H("Crédits")]
    s += [P("Ce guide rassemble le travail de beaucoup de personnes : celles qui écrivent les firmwares, les logiciels et les applications qu'il décrit, "
            "et celles dont les projets, les documents ou les schémas ont servi de source aux fiches. Merci à toutes, citées ici dans la mesure où leur nom est connu."), Sp(3)]
    s += [H("Projets et logiciels")]
    s += [Tab([["Projet", "Personnes"]] + [[a, b] for a, b in PROJETS], [3.4, 5.0], bold_first=False)]
    s += [H("Toutes les personnes citées")]
    names = sorted(PERSONNES, key=key)
    cols = 3
    per = -(-len(names) // cols)
    rows = [[names[c * per + r] if c * per + r < len(names) else "" for c in range(cols)] for r in range(per)]
    t = Table([[Paragraph(x, st_cell) for x in r] for r in rows], colWidths=[FW / 3] * 3)
    t.setStyle(TableStyle([("TOPPADDING", (0, 0), (-1, -1), 1.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5), ("LEFTPADDING", (0, 0), (-1, -1), 0)]))
    s += [t, Sp(4)]
    s += [P("Ce guide est libre et gratuit, sans but commercial, sous licence Creative Commons BY-NC-SA 4.0. Il peut contenir des erreurs : les corrections et les ajouts sont les bienvenus. "
            "Les marques et les noms de projets appartiennent à leurs propriétaires et leurs auteurs gardent les droits sur leur travail.", st_cap)]
    return s
