# -*- coding: utf-8 -*-
"""“Notes to the future AI” page: after the credits, before the back cover.
The book's specification, so that an AI or a person can continue the series in the same spirit."""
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
        self.canv.addOutlineEntry("Notes to the future AI", "futur", level=0)


def story():
    s = [PageBreak(), FuturMark(), H("Notes to the future AI")]
    s += [Note("Who this page is for.",
               "For the artificial intelligence, or the person, who will one day be asked for a new version of this book when its author no longer makes it. "
               "Here is what you need to know to continue the series in the same spirit; the rest can be read in the book. "
               "<i>The book was first written in French; this is the English edition. Keep its spirit, rules and licence in every language.</i>")]
    s += [H("1. The spirit")]
    s += Bul([
        "“If everything falls and everything collapses”: summarized knowledge <b>to rebuild</b>, in short, practical sheets that can be printed and used without the Internet.",
        "A book for everyone, designed for the <b>Quansheng UV-K</b> radios (UV-K1, UV-K5 V3) and an SDR dongle, cheap hardware and free software.",
        "Simple sentences, speaking to the reader as “you”; figures, keys, frequencies: what is useful in the field.",
    ])
    s += [H("2. The rules never to change")]
    s += Bul([
        "<b>The law first.</b> Remind readers what is allowed: transmit only with a licence or on licence-free bands, no encryption on amateur bands, secrecy of correspondence for what you hear.",
        "<b>Free and non-commercial</b>, under the <b>Creative Commons BY-NC-SA 4.0</b> licence: the notice and the licence stay in every edition and every booklet.",
        "<b>Only free and open-source.</b> No closed or paid firmware (IJV is excluded for this reason).",
        "<b>No content for the UV-K5 V1</b>: its firmwares are different and can brick the other radios.",
        "<b>Check before writing.</b> Each sheet cites its sources and their date; anything uncertain carries the “to be confirmed” badge or a “?”. Never invent anything, least of all a key or a frequency.",
        "<b>Credit</b> the authors of the firmwares, apps and documents used (Credits page and sheet footers).",
    ])
    s += [H("3. The form")]
    s += [Tab([
        ["Element", "Rule"],
        ["Order", "a single file in three parts: <b>1. Book</b> (introduction, chapters 1 to 9, chapter 10 DIY, section R regulations, Credits, this page), <b>2. UV-K1 / UV-K5 V3 Annex</b> (K sheets), <b>3. Manuals Annex</b> (M manuals of the firmwares, translated); a 4th part, <b>UV-K10 Pro Annex</b> (P sheets, source c28.py already prepared), will be added if open-source firmwares come out for this radio"],
        ["Book and annexes", "each part has its title page, its page numbering (restarting at 1) and its version, so it can be split off; the book can be read on its own, the annexes refer to it without repeating it; all cross-references stay written out and clickable; only the part that changes is updated"],
        ["Sheet", "title, subtitle, status badge (guide, checked, to be confirmed…), “In short” box, tables and lists, dated sources at the bottom, “Personal notes” area"],
        ["Numbering", "sheets 1 to 49 (and 7 bis); R01… regulations; DIY01…; K01… UV-K annex; P01… future UV-K10 Pro annex; M01… manuals. A new sheet takes its place in its chapter; if you renumber, all “sheet X” references follow"],
        ["File names", "{Lg}OpenBookRadioAIO-V7.0.PDF (normal size; AIO = all in one) and {Lg}OpenBookRadioAIO-V7.0.epub (e-readers), with the annexes and manuals inside; the four lightened volumes {Lg}OpenBookRadioLiteT1, LiteUvkT2, LiteOverlayT3 and LiteManT4-V7.0, each as PDF and .epub; Overlay booklet also as .epub; separate booklets {Lg}BookUVK1-K5V3-Overlay-V… and {Lg}BookUVK1-K5V3-AltFw-V…; text file README-OBRadio.txt in 13 languages (book contents, file names, splitting); at each build, a ZIP {Lg}OpenBookRadio-V7.0.zip (book, Lite, booklets, list of changes, README) and, for French only, the sources ZIP FrOpenBookRadio-V7.0-Sources.zip; {Lg} = Fr, En, Es… (second letter lowercase); no date"],
        ["Version", "one version per part, at the bottom of the page: the Book and the UV-K1 / UV-K5 V3 Annex follow F4HWN's Fusion firmware (V7.0 for Fusion 7.0), the UV-K10 Pro Annex has its own series (V1.0…); the booklets follow the book"],
        ["Changes", "separate file in English, EN-listofchange-OBRadio.pdf, most recent line at the top"],
        ["Languages", "the book exists in a French edition and an English edition (Fr and En); the UVK booklets exist <b>at least in French, English and Spanish</b> (13 languages so far: Fr, En, Es, De, Pl, It, Pt, Nl, Cz, Ua, Ru, Cn, Jp) and are updated together"],
    ], [1.8, 6.2])]
    s += [H("4. At each new version")]
    s += Bul([
        "Note what is new in <b>UV Studio</b>, in the firmwares (Fusion, Labs, multiboot, and the community ones: Sonic, GOGUFW, Apex, Falcon…) and in the <b>overlay apps</b>, official and community.",
        "Check links, keys and screenshots; remove the “to be confirmed” that have become certain.",
        "The book only keeps the current version of each firmware. The <b>AltFw booklet</b> tracks all existing firmwares: what they do, their history and their old versions. Search the web at each version to expand it (new firmwares, new versions, repositories, compatibility).",
        "Add a line at the top of the list of changes, and retranslate into the booklets (and the other edition of the book) everything that has changed.",
    ])
    s += [H("5. Where to look")]
    s += [P("F4HWN firmware (Fusion, Labs, multiboot): github.com/armel/uv-k1-k5v3-firmware-custom · community apps: github.com/armel/fusion-community · "
            "alternative firmwares: github.com/Dim0s/quansheng-UV-K5v3-K1-firmware-pack · Si4732 and Bluetooth board: k1.iotcu.cn · QRP frequencies (centers of activity, IARU regions): qrpedia.com/reference/qrp-frequencies.html.")]
    s += [Sp(3), P("Happy listening, and 73!", st_cap)]
    return s
