# -*- coding: utf-8 -*-
"""Credits page (before the back cover): the people behind the projects and the guide's information."""
import unicodedata
from lib import *
from reportlab.platypus import PageBreak, Flowable

PROJETS = [
    ("Fusion, Labs, Multiboot firmwares", "Armel (F4HWN) and muzkr"),
    ("Sonic, GOGUFW, Apex firmwares", "Robby69400 ; Gogu-Qs ; NR7Y"),
    ("User apps (Labs)", "atakusi, SP6HAX, DO7OO, Maciekbac, WRCX212"),
    ("CHIRP", "Dan Smith (KK7DS)"),
    ("acarsdec", "Thierry Leconte (F4ICR)"),
    ("Radiosondes: auto_rx and SondeHub", "Mark Jessop (VK5QI)"),
    ("rtl_433", "Benjamin Larsson"),
    ("Meshtastic", "Kevin Hester"),
    ("FT8 and WSPR", "Joe Taylor (K1JT) and Steve Franke (K9AN)"),
    ("APRS", "Bob Bruninga (WB4APR)"),
    ("KISS TNC", "Mike Chepponis (K3MC) and Phil Karn (KA9Q)"),
    ("SSTV", "Copthorne Macdonald"),
    ("Antennas and circuits of the DIY chapter", "EA4CYQ (IOio) ; EA1HBX (SATCOM) ; I6IBE (turnstile)"),
    ("Paddles and keys (sheet DIY18)", "Iacopo Giangrandi ; Jim Nestor (WK8G/2) ; EA7HVO ; PY2OHH ; PP5VX"),
    ("Guide documentation (written with the help of an AI)", "Aymeric (ic3ric4)"),
]
# all the people, without role, in alphabetical order: the guide's author is listed like the others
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
        self.canv.addOutlineEntry("Credits", "credits", level=0)


def story():
    key = lambda n: unicodedata.normalize("NFD", n).encode("ascii", "ignore").decode().lower()
    s = [PageBreak(), CreditsMark(), H("Credits")]
    s += [P("This guide brings together the work of many people: those who write the firmwares, software and apps it describes, "
            "and those whose projects, documents or diagrams served as sources for the sheets. Thanks to all of them, listed here as far as their names are known."), Sp(3)]
    s += [H("Projects and software")]
    s += [Tab([["Project", "People"]] + [[a, b] for a, b in PROJETS], [3.4, 5.0], bold_first=False)]
    s += [H("All the people mentioned")]
    names = sorted(PERSONNES, key=key)
    cols = 3
    per = -(-len(names) // cols)
    rows = [[names[c * per + r] if c * per + r < len(names) else "" for c in range(cols)] for r in range(per)]
    t = Table([[Paragraph(x, st_cell) for x in r] for r in rows], colWidths=[FW / 3] * 3)
    t.setStyle(TableStyle([("TOPPADDING", (0, 0), (-1, -1), 1.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5), ("LEFTPADDING", (0, 0), (-1, -1), 0)]))
    s += [t, Sp(4)]
    s += [P("This guide is free and open, non-commercial, under the Creative Commons BY-NC-SA 4.0 licence. It may contain errors: corrections and additions are welcome. "
            "Trademarks and project names belong to their owners, and their authors keep the rights to their work.", st_cap)]
    return s
