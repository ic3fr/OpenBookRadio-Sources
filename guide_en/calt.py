# -*- coding: utf-8 -*-
"""Separate booklet: the firmwares for UV-K1 / UV-K5 V3, with their compatibility (multiboot, Fusion apps).
Sources: Dim0s firmware pack (github.com/Dim0s/quansheng-UV-K5v3-K1-firmware-pack, surveyed on 4 November 2026),
repositories and docs of the projects listed. IJV is left out on purpose (neither open nor free)."""
from lib import *
from reportlab.platypus import CondPageBreak

CH = 14
OUI, NON, NSP = "yes", "no", "?"


def l01():
    s = Fiche("l01", CH, "L01", "Which firmware for what? Compatibility",
              "All known firmwares for UV-K1 and UV-K5 V3, what they do, and whether they work with the multiboot and the Fusion apps",
              "surveyed on 4 November 2026")
    s += [Note("Why this booklet.",
               "The main book only covers the <b>F4HWN</b> family of firmwares and those that install into its <b>multiboot</b>. There are many others. "
               "This booklet lists them to <b>help you avoid mistakes</b>: flashing a firmware that wipes your multiboot, losing your apps, or putting a firmware made for another board version on your radio. "
               "The information comes mostly from the Dim0s firmware pack and the authors' repositories: a “?” means “not checked”. Before flashing, always reread the project page.")]
    s += [Sp(2), H("The two questions to ask")]
    s += Bul([
        "<b>Multiboot</b>: can the firmware be installed in a slot of the F4HWN multiboot (MENU held at power-on, sheet K02 of the book), next to Fusion? If “no”, it <b>replaces</b> the radio's whole firmware, multiboot included.",
        "<b>Fusion apps</b>: can it start the overlay apps installed with UV Studio (sheet K11 of the book)? If “no”, they stay in memory but cannot be used while this firmware is running.",
    ])
    s += [CondPageBreak(60 * mm), H("In the main book")]
    s += [Tab([
        ["Firmware", "What it does", "Multiboot", "Fusion apps"],
        ["Fusion, FieldOps, Transfer (F4HWN)", "the reference: spectrum, Full Watch, APRS… (sheet K09)", "yes (it is the one that provides it)", "Labs: yes; Fusion: depends on the edition"],
        ["Labs (F4HWN)", "overlay apps edition (sheet K11)", "yes", "yes"],
        ["GOGUFW (Gogu-Qs)", "Messenger, HEARD, Range Check (sheet K14)", "yes", "yes (official API 3 + GOGU extension)"],
        ["Apex (NR7Y)", "full CW, iambic keyer, paddle (sheet K15)", NSP, NSP],
        ["F4HWN Si4732 (IOTCU)", "Si4732 receiver of the IOTCU board (sheet K16)", "yes (MB version)", NSP],
        ["Sonic (Robby69400)", "spectrum, Ultra Watch, 4000 channels (sheet K13)", "yes", "no (no overlay apps)"],
        ["Falcon 4K", "Sentinel, Full Watch, log (sheet K12)", "yes", "yes (up to 64 apps)"],
    ], [2.3, 2.9, 1.3, 1.5])]
    s += [CondPageBreak(70 * mm), H("The alternative firmwares")]
    s += [Tab([
        ["Firmware", "Base", "What it does", "Multiboot", "Fusion apps"],
        ["N7SIX", "F4HWN", "spectrum with waterfall, Morse decoding on the radio, Morse encoding of typed text", "yes", NSP],
        ["F4HWN 8K (busybin)", "F4HWN 6.3.0", "8 KB app window instead of 4 KB, for bigger apps; its own flashing tool", "yes", "partly: those at API level 3 or below; its 8K apps do not work elsewhere"],
        ["BD1AHN", "F4HWN", "three VFOs", NSP, NSP],
        ["Delta", "F4HWN", "password at power-on, encrypted saved channels, Morse decoding of what you send", NSP, NSP],
        ["E25WOP", "F4HWN", "Morse decoding on the radio, iambic keyer over USB-C", NSP, NSP],
        ["Karina v3 (autumn1rain)", "fagci mod v1.2.1", "the fastest spectrum (ranges or several bands); its own CHIRP module; UV-K5 V3, UV-K1 and UV-K1(8); version 2026.11.02; manual and installation guide in English and Russian; Apache 2.0", "no", "no"],
        ["KA50 · KA52", "?", "fast spectrum over ranges, channels and several bands", "no", "no"],
        ["KA52M", "?", "like KA52, plus Morse (decoding by an external app, sending a text or with the PTT); 2 × 3 VFO version; its 12 “OURO” apps (games, calculator, timer) are no longer in the pack since 6 November 2026", "no", "no"],
        ["PrepperRadio", "?", "FSK messaging (600, 1200, 2400 baud, FFSK) with acknowledgment, contact book, sending from a computer keyboard; encryption claimed", "no", "no"],
        ["Calypso · HAWK · Matoz", "?", "no description in the pack", "no", "no"],
    ], [1.6, 1.0, 3.2, 1.0, 1.2])]
    s += [P("“no” for the multiboot means that the pack does not list them among the compatible firmwares; check each project's page. IJV is not listed: it is neither open nor free.", st_cap)]
    s += [CondPageBreak(60 * mm), H("Karina in detail")]
    s += [P("Based on the project's English manual (version 2026.11.02). Karina replaces the whole firmware: no multiboot, no Fusion apps.")]
    s += Bul([
        "<b>Spectrum</b>: very fast, over a range, channels or several bands, with a “detailed view” that locks onto the active frequency and a <b>Loot</b> list of the frequencies found (long 4), with a blacklist until power-off.",
        "<b>Background capture</b> (long 1, symbol x): the radio spots an active frequency while you listen to something else.",
        "<b>Dual watch</b> (DW menu): the other band can also scan the scan list.",
        "<b>Scanning</b>: three lists (the third takes the whole memory), two priority channels per list (F + 9).",
        "<b>Receive</b> FM, AM and SSB (Modulat menu), AM AGC (AM_fix menu), dynamic volume (long 9).",
        "<b>Subtones</b>: the received CTCSS or DCS is shown, and F + very long 0 takes the one from the last reception.",
        "<b>Transmit</b>: AFC frequency correction for Doppler shift (satellites), 1750 Hz tone, VOX, maximum duration (TxTime), busy-channel lockout (BusyCL).",
        "<b>Functions not to use</b>: analog scrambler, automatic beacons and frequency “randomiser”: see L02, point 4.",
    ])
    s += [CondPageBreak(40 * mm), H("Survey history")]
    s += [Tab([
        ["Date", "Change"],
        ["5 November 2026", "Karina v3 (version 2026.11.02) added; Falcon has its GitHub repository (P-E-lab, Apache 2.0, version 3.1.1)"],
        ["6 November 2026", "KA52M: the 12 OURO apps are removed from the Dim0s pack; Temp 433 moves to 0.4 in the pack"],
    ], [2.0, 6.0])]
    return s


def l02():
    s = Fiche("l02", CH, "L02", "Before flashing: rules so you break nothing",
              "Calibration, board version, tools, and what the law says about these firmwares' features",
              "advice")
    s += [H("1. Back up the calibration")]
    s += [P("The calibration is unique to each radio: if it is lost, the power, the S-meter and the battery reading are wrong, and it cannot be recovered. Back it up before the first flash, with UV Studio (sheet 7 of the book) or the project's tool, and file it under the radio's serial number. "
            "Some firmwares (Karina) ask you to write their own calibration after flashing: keep yours anyway.")]
    s += [H("2. Check the radio version")]
    s += Bul([
        "These firmwares target radios with <b>bootloader 7</b>: UV-K1, UV-K1(8) “Mini Kong” and UV-K5 V3 (PY32F071 microcontroller).",
        "A firmware made for one board version can <b>brick</b> another version. Older UV-K5s (V1) have their own firmwares, not to be confused (the book does not cover them).",
        "The first digit of the bootloader, shown in flashing mode by some tools, tells you the radio version.",
    ])
    s += [H("3. Choose the right path")]
    s += [Tab([
        ["If the firmware is…", "Then"],
        ["multiboot compatible", "install it in a free slot from the Firmware Slots page of UV Studio: Fusion and your apps stay in place; MENU held at power-on to choose"],
        ["not compatible", "it replaces everything: flash in DFU mode (PTT held at power-on). To go back to Fusion, you will have to reflash F4HWN, then reinstall the multiboot and the apps"],
        ["a “.packed.bin” file", "this is the format of Quansheng's official tool; plain “.bin” files go with UV Studio, k5prog or the web tools"],
    ], [2.4, 5.6])]
    s += [H("4. The law")]
    s += Bul([
        "<b>Encryption</b>: encrypting messages is <b>forbidden on the ham bands</b>, in France as almost everywhere. Encrypted messaging (PrepperRadio, some apps) must therefore not be used to transmit on these bands. "
        "Encrypting the channels <i>saved</i> in the radio (Delta) does not raise this problem: nothing is transmitted.",
        "<b>Transmitting</b>: an “unlocked” firmware gives you no rights. Only transmit on the frequencies, powers and modes of your licence, or on PMR446 with a compliant radio.",
        "<b>Karina</b>: leave three functions switched off. The <b>analog scrambler</b> (Scrambl menu, symbol SCR) makes speech unintelligible: it is a form of coding, forbidden on the amateur bands. The <b>automatic beacons</b> (F + very long 1, 2 or 3, symbol RXTX) transmit by themselves when a call comes in: a station that transmits with no operator needs a special authorization. The <b>randomiser</b> (F + very long 8, symbol r) transmits on random frequencies and powers, with the microphone off: that is jamming, forbidden everywhere.",
        "<b>Listening</b>: the rules of the main book (“Respecting the law”) also apply here.",
    ])
    s += [H("5. Where to find these firmwares")]
    s += [Tab([
        ["Source", "Address"],
        ["Dim0s firmware pack (most of the alternatives)", "github.com/Dim0s/quansheng-UV-K5v3-K1-firmware-pack"],
        ["Karina v3", "github.com/autumn1rain/karina-v3-k1 (website autumn1rain.github.io/karina-v3-k1; the UV-K5 V1 build is a separate repository, karina-v1: never flash it on a V3)"],
        ["F4HWN 8K", "github.com/busybin/uv-k1-k5v3-firmware-f4hwn-8k and its tool busybin.github.io/uvstudio-8k-flasher"],
        ["Original discussion (in Russian)", "4PDA forum, topic 1071343"],
    ], [3.2, 4.8])]
    s += [Sp(2), P("Surveyed on 6 November 2026. These projects move fast: a firmware can change name, author or compatibility. Not all licences are stated: check before redistributing.", st_cap)]
    s += [Sp(3)] + NotesBox(5)
    return s


def story():
    return l01() + l02()
