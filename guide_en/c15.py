# -*- coding: utf-8 -*-
"""Chapter 9: Labs overlay apps, 6 per sheet (39 to 43)."""
from lib import *
from reportlab.platypus import Image as RLImage
import c12

APPS = {}
for _g, _rows in c12.GROUPS:
    for r in _rows:
        APPS[r[0]] = r

SHEETS = [
    ("K17", "Finding a source", ["Sig Finder", "FoxHunt", "Beacon (TX)", "Beam (TX)", "EPIRB 406", "QR Map"]),
    ("K18", "Aircraft, ships and sondes", ["ACARS RX", "AIS RX", "ATIS RX", "ATIS DSC RX", "Sonde M10, M20, RS41", "GeoNav"]),
    ("K19", "POCSAG, APRS and KISS", ["POCSAG RX", "APRS RX", "APRS TX (TX)", "APRS Edit", "APRS DIGI (TX)", "KISS TNC"]),
    ("K20", "Tones, Morse and SSTV", ["ToneCall (TX)", "CW Decode", "CW Keyer (TX)", "CW USB (TX)", "SSTV (TX)", "AF Scope"]),
    ("K21", "Measurement, utilities and demos", ["AF Spectro", "Spectrum3D", "SystemInfo", "Flash Map", "Resistor", "Cube3D, Plasma"]),
]

# app logos, taken from the UV Studio catalog (SVG icons from app-catalog.js, F4HWN)
ICON = {
    "Sig Finder": ["sigfinder"], "FoxHunt": ["foxhunt"], "Beacon (TX)": ["beacon"], "Beam (TX)": ["beam"],
    "EPIRB 406": ["epirb406"], "QR Map": ["qrmap"], "ACARS RX": ["acarsrx"], "AIS RX": ["aisrx"], "ATIS RX": ["atisrx"],
    "ATIS DSC RX": ["atisdscrx"], "Sonde M10, M20, RS41": ["sonders41"], "GeoNav": ["geonav"], "POCSAG RX": ["pocsagrx"],
    "APRS RX": ["aprsrx"], "APRS TX (TX)": ["aprstx"], "APRS Edit": ["aprsedit"], "APRS DIGI (TX)": ["aprsdigi"],
    "KISS TNC": ["kisstnc"], "ToneCall (TX)": ["tonecall"], "CW Decode": ["cwdecode"], "CW Keyer (TX)": ["cwkeyer"],
    "CW USB (TX)": ["cwusb"], "SSTV (TX)": ["sstv"], "AF Scope": ["afscope"], "AF Spectro": ["afspectro"],
    "Spectrum3D": ["spectrum3d"], "SystemInfo": ["systeminfo"], "Flash Map": ["flashmap"], "Resistor": ["resistor"],
    "Cube3D, Plasma": ["cube3d", "plasma"],
}
# v6.3.0 catalog apps not detailed in sheets K17 to K21
EXTRA = [
    ("broadcastfm", "Broadcast FM", "Listens to FM broadcast stations"),
    ("cwmem", "CW Mem (TX)", "Sends stored Morse messages, from CW Keyer or CW USB (paddle: sheet DIY18)"),
    ("cwmemedit", "CW Mem Edit", "Edits the callsign and messages used by CW Mem"),
    ("cwqsoauto", "CW QSO Auto (TX)", "Automatically sends and repeats 16 customizable Morse messages for CW contacts"),
    ("cwtrainer", "CW Trainer", "Teaches and drills Morse: free keying with live decoding, copy exercises and listen-and-repeat"),
    ("scan406", "Scan 406", "Scans the eleven Cospas-Sarsat 406 MHz channels and hands first-generation beacon bursts to EPIRB 406 (sheet 25). Version 1.8 (v7 branch): a nearby beacon that spills over all channels is tied to its real channel; a continuous carrier is treated as interference; key 1 adds a watch for the siren of ELT or PLB beacons on 121.500 and 121.375 MHz (exercises), with a hand-off to Sig Finder. An FM band-stop filter (88-108 MHz) between the antenna and the radio helps a lot on 121 MHz"),
    ("sondemrz", "Sonde MRZ", "Decodes MRZ-N1 / MP3-H1 radiosondes: ID, position, altitude, temperature, humidity, speed and heading (sheet 18)"),
]


def head(n):
    ids = ICON.get(n, [])
    if not ids:
        return [H(n)]
    cells = [RLImage(IMG + f"app_{i}.png", width=7 * mm, height=7 * mm) for i in ids]
    st = ParagraphStyle("hi", fontName="DV-B", fontSize=11, leading=14, textColor=cc())
    t = Table([cells + [Paragraph(fix(n), st)]], colWidths=[8.6 * mm] * len(ids) + [FW - 8.6 * mm * len(ids)])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5)]))
    t.keepWithNext = 1
    return [Spacer(1, 2.2 * mm), t]


CAP = ("NAV = UP / DOWN (UV-K5 V3) or LEFT / RIGHT (UV-K1). F then X = F then the key, usually the reverse action. EXIT quits the app. "
       "“TX” apps require an amateur radio callsign or authorized use.")


GREEN = colors.HexColor("#1B9E3E")
RED = colors.HexColor("#D32F2F")
TX_EXTRA = {"KISS TNC"}          # receives and can transmit via a KISS TNC
NOKEYS = "Keys to be completed."

# (displayed name, name in APPS/EXTRA, screen file)
_DETAIL = {n: (r[1], r[2]) for n, r in APPS.items()}
for _i, _n, _d in EXTRA:
    _DETAIL.setdefault(_n, (_d, NOKEYS))
_DETAIL["CW Mem Edit"] = ("Edits the callsign and messages used by CW Mem", "UP / DN: choose a message · MENU: edit · EXIT: save and quit")
_DETAIL["CW Trainer"] = ("Teaches and drills Morse: free keying with live decoding, copy exercises and listen-and-repeat",
                         "0: mode · 1: key type (KEY) · 2: speed (WPM) · 3: tone (HZ) · 5: swap contacts (SWAP) · 6: clear")
_DETAIL["ChannelBook"] = ("Browses memory channels by scan list, by letter or by number, then sets the VFO to the chosen channel. Needs V7 (API 4)",
                          "NAV: scroll (held: repeat) · M: opens the group, picks the channel · F: next directory (lists, ALPHANUM, numbers) · 0 to 9: memory number · *: deletes a digit · EXIT: clear, go up or quit")
_ICON_ID = {n: ids[0] for n, ids in ICON.items() if ids}
for _i, _n, _d in EXTRA:
    _ICON_ID[_n] = _i
_ICON_ID["CW Mem Edit"] = "cwmemedit"; _ICON_ID["CW Trainer"] = "cwtrainer"; _ICON_ID["Broadcast FM"] = "broadcastfm"

# The apps, in alphabetical order (without Cube3D and Plasma, or the games)
ALL = sorted(set(list(_DETAIL.keys())) - {"Cube3D, Plasma"},
             key=lambda n: n.replace(" (TX)", "").casefold())
for _need in ("Broadcast FM",):
    if _need not in ALL:
        ALL.append(_need)
    _DETAIL[_need] = ("Listens to FM broadcast stations",
                      "0 to 9: enter the frequency or channel · NAV: tune · *: manual search · MENU: save or delete · F then 1: change band · F then 3: VFO or memories · F then *: auto search · EXIT: quit")
ALL = sorted(set(ALL), key=lambda n: n.replace(" (TX)", "").casefold())
CARDS_ORDER = [n for n in ALL]
SCREEN = {}
import re as _re
def _slug(n):
    return _re.sub(r"[^a-z0-9]+", "_", n.replace(" (TX)", "").lower()).strip("_")
def _title(n):
    return n.replace(" (TX)", "")
SHEET_KEYS = ["K18", "K19", "K20", "K21"]
# user apps (fusion-community repository, Community tab of UV Studio): (id, name, author, version, function, keys, transmits?)
COMMUNITY = [
    ("bandscan", "BandScan", "atakusi", "1.0", "“Wideband” UHF scanner with AM.", NOKEYS, False),
    ("flexrx", "FLEX RX", "Bob Strijk", "0.1", "Receives Dutch P2000 messages (emergency service pagers, FLEX protocol, close to POCSAG: sheet 37).", NOKEYS, False),
    ("horusrx", "Horus RX", "Alex", "0.3", "Receives Horus Binary (4FSK) telemetry from amateur high-altitude balloons: position, altitude, sync and CRC (sheet 18).", NOKEYS, False),
    ("cwtxrx", "CW Tx Rx (TX)", "BernieMad", "1.2", "Transmit and receive Morse in one app: typed text sent in CW, speed in words per minute.", "PTT: transmit · MENU: mode · F: receive · *: erase", True),
    ("cbskaner", "CBSkaner", "SP6HAX", "1.0", "CB scanner for the UV-K1.", NOKEYS, False),
    ("invaudio", "InvAudio", "DO7OO", "1.2.1", "Audio inverter, from 2 kHz to 5 kHz.", NOKEYS, None),
    ("messenger", "MESSENGER", "Claudiu Panga", "1.6", "Sends and receives short messages via an FSK modem. Listed for a “ReFleX v6.3.0” firmware (not identified).", "MENU: write / send · 0: space · *: ABC / abc / 123 · F: delete · EXIT: quit", True),
    ("noisefind", "NOISE FIND", "Claudiu Panga", "1.7", "Interference hunting: the beep speeds up and rises in pitch as you get closer to the source; watches 8 fixed frequencies, no tuning. Listed for “ReFleX v6.3.0”.", NOKEYS, False),
    ("rttyrx", "RTTY RX", "Alex", "0.1", "Decodes RTTY (ASCII or Baudot, 45 to 300 baud, automatic shift), with UKHAS balloon telemetry and the position handed to QR Map (sheet 18).", NOKEYS, False),
    ("temp433", "Temp 433", "Maciekbac", "0.4", "Reads wireless temperature and humidity sensors on 433 MHz (Nexus, inFactory, Rubicson, Bresser, Auriol and others).", NOKEYS, False),
    ("wrcx212cb40", "WRCX212 CB-40", "WRCX212", "0.3", "Experimental 40-channel CB receiver in AM, FM and SSB, with scanning and squelch; transmitting blocked.", "M: mode · 5: scan · *: monitor (MON)", False),
]


def _chunks():
    k = len(CARDS_ORDER)
    size = -(-k // 4)
    return [CARDS_ORDER[i:i + size] for i in range(0, k, size)]


def _S(n, sz, lead, col=colors.black, f="DV"):
    return ParagraphStyle(n, fontName=f, fontSize=sz, leading=lead, textColor=col)


def _card(n, CW, com=None):
    tx = "(TX)" in n or n in TX_EXTRA
    if com:
        tx = com[6] is not False
    col = RED if tx else GREEN
    fn, tk = (com[4], com[5]) if com else _DETAIL[n]
    ic = None if com else _ICON_ID.get(n)
    icon = RLImage(IMG + f"app_{ic}.png", width=6.5 * mm, height=6.5 * mm) if ic else ""
    head_t = Table([[icon, Paragraph(fix(_title(n)), _S("ct", 9, 11, f="DV-B"))]], colWidths=[8 * mm, CW - 12 * mm])
    head_t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                                ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    w = CW - 4 * mm
    iw = (w - 1.2 * mm) * 0.86
    img = RLImage(IMG + (f"screens/community_{com[0]}.png" if com else f"screens/{_slug(n)}.png"), width=iw, height=iw * 448 / 768)
    frame = Table([[img]], colWidths=[iw + 1.2 * mm], hAlign="LEFT")
    frame.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 2.2, col), ("LEFTPADDING", (0, 0), (-1, -1), 0.6 * mm), ("RIGHTPADDING", (0, 0), (-1, -1), 0.6 * mm),
                               ("TOPPADDING", (0, 0), (-1, -1), 0.6 * mm), ("BOTTOMPADDING", (0, 0), (-1, -1), 0.6 * mm)]))
    mode = Paragraph(("<b>MAY TRANSMIT: not checked</b>" if (com and com[6] is None) else "<b>TRANSMITS: licence required</b>") if tx else ("<b>Receive only (according to the author)</b>" if com else "<b>Receive only</b>"), _S("cm", 6.2, 8, col))
    keys = [Paragraph(fix(k.strip()), _S("ck", 5.9, 7.1)) for k in tk.split(" · ")]
    desc = Paragraph(fix(fn) + (f" <b>{com[2]}</b>, version {com[3]}." if com else ""), _S("cd", 5.4, 6.6, colors.HexColor("#555555"), "DV-I"))
    c = Table([[head_t], [frame], [mode], [keys], [desc]], colWidths=[CW])
    c.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 2 * mm), ("RIGHTPADDING", (0, 0), (-1, -1), 2 * mm),
                           ("TOPPADDING", (0, 0), (-1, -1), 0.7 * mm), ("BOTTOMPADDING", (0, 0), (-1, -1), 0.7 * mm), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    return c


def story():
    s = []
    chunks = _chunks()
    # K17: alphabetical list, without the keys
    s += Fiche("k17", 9, "K17", "Overlay apps: alphabetical list", "Labs, F + 7: all apps and their function", "guide")
    s += [Note("How to read.", "Labs apps are started with <b>F + 7</b>, after setting the receive VFO. This sheet lists them all, in alphabetical order. "
               "Sheets K18 to K21b then show each one as a card: screen, keys and role. “TX” apps require an amateur radio callsign or authorized use.")]
    rows = [["", "App", "Function"]] + [["", n, _DETAIL[n][0]] for n in ALL]
    t = Tab(rows, [0.7, 1.9, 5.9])
    for r, n in enumerate(ALL, 1):
        ic = _ICON_ID.get(n)
        if ic:
            t._cellvalues[r][0] = RLImage(IMG + f"app_{ic}.png", width=6 * mm, height=6 * mm)
    t.setStyle(TableStyle([("VALIGN", (0, 1), (-1, -1), "MIDDLE")]))
    s += [Sp(2), t, Sp(2), P("The catalog also has games (Breakout, Hell Maze, Minesweeper, Rapid Roll, Snake, Sokoban, Space Impact, Tetris) and graphics demos (Cube3D, Plasma), not described here. "
                             "Logos: UV Studio app catalog (F4HWN).", st_cap)]
    s += [H("User apps"),
          Note("Read before installing.", "These apps come from the “fusion-community” repository (Community tab of UV Studio). They are offered by their authors and <b>are not checked by F4HWN</b>: an overlay app runs native code with full access to the radio, transmitter included. "
               "Only install apps from an author you trust, and only transmit where your licence allows. The list changes fast (as of 4 November 2026); the cards are on sheet K21b."),
          Sp(2), Tab([["App", "Author", "Function"]] + [[c[1] + " " + c[3], c[2], c[4]] for c in COMMUNITY], [1.9, 1.3, 5.3])]
    # K18 to K21: cards
    CW = (FW - 2 * 3 * mm) / 3
    for key, names in zip(SHEET_KEYS, chunks):
        s += Fiche(key.lower(), 9, key, "Overlay, cards: " + _title(names[0]) + " to " + _title(names[-1]),
                   "Screen, keys and role of each app", "guide")
        s += [Paragraph(fix("<font color='#1B9E3E'><b>Green</b></font> border: the app only receives. <font color='#D32F2F'><b>Red</b></font> border: it can transmit (amateur radio callsign or authorized use required). "
                            "NAV = UP / DOWN (UV-K5 V3) or LEFT / RIGHT (UV-K1); F then X = F then the key; EXIT quits the app."), _S("lg", 7, 9.5)), Spacer(1, 2.5 * mm)]
        rows = []
        for i in range(0, len(names), 3):
            row = [_card(n, CW) for n in names[i:i + 3]]
            row += [""] * (3 - len(row))
            rows.append(row)
        tb = Table(rows, colWidths=[CW] * 3, hAlign="LEFT")
        tb.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 3 * mm),
                                ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5 * mm)]))
        s += [tb]
    # K21b: user apps
    s += Fiche("k21b", 9, "K21b", "Overlay, cards: user apps", "Screen, keys and role of the apps offered by the community (fusion-community repository)", "guide")
    s += [Paragraph(fix("Apps <b>not checked by F4HWN</b>, published by their authors for Fusion v6.3.0. <font color='#1B9E3E'><b>Green</b></font> border: the app only receives, according to its description; "
                        "<font color='#D32F2F'><b>red</b></font> border: it can transmit, or we do not know. Keys not shown are still to be completed."), _S("lg2", 7, 9.5)), Spacer(1, 2.5 * mm)]
    rows = []
    for i in range(0, len(COMMUNITY), 3):
        row = [_card(c[1], CW, c) for c in COMMUNITY[i:i + 3]]
        row += [""] * (3 - len(row))
        rows.append(row)
    tb = Table(rows, colWidths=[CW] * 3, hAlign="LEFT")
    tb.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 3 * mm),
                            ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5 * mm)]))
    s += [tb, Sp(3), P("Sources: github.com/armel/fusion-community repository and its apps.json list; authors keep the rights to their apps.", st_cap)]
    return s
