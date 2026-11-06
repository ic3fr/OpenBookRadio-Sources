# -*- coding: utf-8 -*-
"""Sheet 7 bis: the offline kit (chapter 1, right after UV Studio).
What to keep on a USB stick to flash, program and decode without the Internet."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("7bis", 0, "7 bis", "The offline kit",
               "Keep everything on a USB stick to flash, program and decode when the Internet stops working",
               "checked on 4 November 2026")
    s += [Note("In short.",
               "The day the Internet goes down, you can no longer download a firmware, an app or a program. "
               "The offline kit is prepared <b>beforehand</b>: a USB stick (and its copy), a laptop and the right cables. "
               "Good news: <b>UV Studio works without the Internet</b>. It is a static web app: you keep its folder and open the <b>index.html</b> file in the browser, with no server and no installation (sheet 7).")]
    s += [Sp(2), H("1. UV Studio offline")]
    s += Bul([
        "<b>Get it</b>: the <b>uvstudio</b> folder of the github.com/armel/armel.github.io repository (Code button, then Download ZIP, and keep only that folder). Apache 2.0 licence: you can copy it and give it away.",
        "<b>Open it</b>: double-click <b>index.html</b>, in Chrome, Edge, Brave, Opera, Chromium or Firefox 151 and later (the Web Serial API is needed). On Linux, add your user to the <b>dialout</b> group to access the serial port.",
        "<b>What works without a network</b>: live screen, virtual keypad, RF log, flashing a <b>.bin</b> file, multiboot slots (.bin files), installing apps from an <b>.app</b> file, backup and restore of the calibration (<b>.dat</b>), boot logo.",
        "<b>What needs the Internet</b>: the catalogs (official firmwares, Labs apps and Community tab) and the flash counter. Offline, UV Studio simply offers to load a local file: hence the value of having kept them.",
    ])
    s += [CondPageBreak(70 * mm), H("2. What to put on the stick")]
    s += [Tab([
        ["Folder", "Contents", "Where to get it (before the outage)"],
        ["1-Radio", "UV Studio (full folder); .bin firmwares: Fusion, Labs, multiboot, and the ones you use (sheets K03, K09 to K16); .app apps (sheets K17 to K21b)", "<b>archive</b> folder of the github.com/armel/uv-k1-k5v3-firmware-custom repository: all .bin firmwares and, in archive/apps, the .app apps for each version (about 6 MB); apps folder of github.com/armel/fusion-community; other authors' pages"],
        ["2-Backups", "Calibration of each radio (.dat, named with the serial number); CHIRP channel file (.img and .csv export); your logos", "UV Studio (sheet 7) and CHIRP (sheet 6)"],
        ["3-Software", "Offline installers for your system: CHIRP, compatible browser, SDR++, SDR dongle driver (Zadig on Windows), WSJT-X, JS8Call, fldigi, multimon-ng, rtl_433, DSD-FME", "Official project sites; take the full installer, not a “web” installer"],
        ["4-Phone", "APK files of the guide's Android apps (APRSdroid, FT8CN…) and offline maps (OsmAnd or Organic Maps, region to download)", "F-Droid, GitHub or the authors' sites"],
        ["5-Documents", "This book (normal and Lite versions), its UV-K1 / UV-K5 V3 and Manuals annexes, the UVK1-K5V3 booklets, the firmware manuals, your local frequency lists, the component datasheets", "The book's site and the project pages"],
    ], [1.4, 3.9, 2.7])]
    s += [H("3. The hardware that goes with it")]
    s += Bul([
        "A <b>USB-C data cable</b> (not a charge-only cable) and a spare; the Kenwood-type dual-jack cable if your radio needs it (sheets 6 and 7).",
        "A <b>USB OTG</b> adapter to connect an SDR dongle or the radio to an Android phone.",
        "A battery and a cable for the computer and the phone (sheets DIY16 and DIY17); the USB stick and its copy in two different places.",
    ])
    s += [H("4. Test the kit twice a year")]
    s += Bul([
        "<b>Turn off Wi-Fi and mobile data</b>, then open UV Studio from the stick, connect the radio and make a calibration backup: if it works, the kit is good.",
        "Check that each installer opens and that the files are not damaged: note their <b>SHA-256</b> hash in a text file next to them (sha256sum on Linux, certutil -hashfile on Windows).",
        "Update the kit with each new Fusion version, but <b>keep the old version</b> that works, in a dated folder.",
        "Write down on paper, in the box below, the version of each firmware installed on each radio.",
    ])
    s += [Note("The law does not change offline.",
               "A complete kit gives you no new rights: without a licence, you listen; you only transmit on licence-free bands with a compliant radio, or in distress (sheets R01 and 24).")]
    s += [Sp(2), P("Source: UV Studio README and code (github.com/armel/armel.github.io repository, uvstudio folder, consulted on 4 November 2026): “Open index.html directly in a compatible browser. A local web server is not required.”", st_cap)]
    s += [Sp(3)] + NotesBox(4, "Personal notes (installed versions, stick contents, date of last test)")
    return s
