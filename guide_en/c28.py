# -*- coding: utf-8 -*-
"""Annex A2: UV-K10 Pro (sheet P01), first version to be completed when the radio is released."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("p01", 12, "P01", "UV-K10 Pro", "First annex: what the reseller says, and the sections to complete when the radio is released", "to be validated at release")
    s += [Note("In short.",
               "The <b>Quansheng UV-K10 Pro</b> is an analog VHF/UHF handheld radio announced at up to 10 W, with GPS, APRS and Si4732 reception as options depending on the version. "
               "This sheet is a <b>start</b>: it only repeats what a reseller publishes (SHJ Communications, which sells the radio, not the manufacturer) and leaves empty the sections that await the radio's release. "
               "Nothing here is confirmed by the manufacturer or by an open-source firmware.")]
    s += [Sp(3), H("What the reseller says")]
    s += [Tab([
        ["Section", "Announced value", "Status"],
        ["Type", "analog VHF/UHF radio (neither DMR nor a mobile-network radio)", "reseller"],
        ["Power", "up to 10 W, three levels: high, medium, low", "reseller"],
        ["Memories", "999 channels, 12.5 or 25 kHz bandwidth, names and scan lists", "reseller"],
        ["Battery", "lithium polymer 2500 mAh, 7.4 V; USB-C charging", "reseller"],
        ["Screen", "1.44 inch, adjustable RGB background, custom boot image", "reseller"],
        ["Dimensions, weight", "107.9 × 54.9 × 36.7 mm without knobs; 271 g without antenna and clip", "reseller"],
        ["Programming", "Bluetooth with an app, or PC software; cable not specified", "reseller"],
        ["Bluetooth", "used for programming; a wireless headset is not confirmed", "reseller"],
        ["APRS", "supported", "reseller"],
        ["GPS", "optional, depending on the hardware version", "to be checked"],
        ["Si4732 (mediumwave and shortwave)", "optional, depending on the hardware version; SSB and CW not announced", "to be checked"],
        ["Reception", "FM and AM, spectrum analyzer, frequency counter, 10 NOAA weather channels, VOX", "reseller"],
    ], [2.4, 4.6, 1.0])]
    s += [Sp(2), P("Some review videos mention an SSB receiver: the reseller's page does not claim it, so this guide does not state it. "
                   "Frequency ranges, IP protection rating, and support by the F4HWN (Fusion) firmwares or other open-source projects: <b>not found so far</b>.", st_cap)]
    s += [CondPageBreak(60 * mm), H("Sections to complete at release")]
    s += [Tab([
        ["Section", "To fill in"],
        ["Front panel and controls", "keys, knobs, connectors: role of each marking (like sheet K01 for the UV-K1)"],
        ["Menus and settings", "list of menus useful for listening, compared with the UV-K1 and the UV-K5 V3"],
        ["Firmwares", "original firmware, compatible open-source projects, GitHub addresses, flashing and backup procedure"],
        ["Programming", "CHIRP or official app, cable or Bluetooth, channel backup"],
        ["Listening", "recommended settings for the airband, weather, GPS and APRS; antenna"],
        ["Hardware options", "recognizing a version with GPS or Si4732; what they bring to listening"],
        ["Accessories", "battery, charger, antenna, cables, speaker-mic"],
    ], [2.4, 5.6])]
    s += [Sp(3)] + NotesBox(5, "Personal notes (radio version, firmware, settings)")
    s += [P("Sources: product page and programming and charging guide from SHJ Communications (tiengu.com); Quansheng announcement on X (not readable at the time of research).", st_cap)]
    return s
