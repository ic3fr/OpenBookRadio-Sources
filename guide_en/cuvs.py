# -*- coding: utf-8 -*-
"""Sheet 7: UV Studio (based on the F4HWN manual and UV Studio 2.6.0)."""
from lib import *


def story():
    s = []
    s += Fiche("7", 0, "7", "UV Studio", "The radio's workshop in the browser: flash, back up, see the screen, install apps", "checked online")
    s += [Note("In short.",
               "<b>UV Studio</b> is F4HWN's web app for the UV-K1 and UV-K5 V3: <b>armel.github.io/uvstudio</b>. It talks directly to the radio over the USB cable "
               "(the browser's Web Serial feature): nothing to install, no account, the data stays on your computer. It complements CHIRP (sheet 6): "
               "CHIRP handles the channels, UV Studio handles the radio's program, its calibration and its apps. Version described: <b>2.6.0</b>.")]
    s += [Sp(2), H("What you need")]
    s += Bul([
        "A <b>UV-K1 or UV-K5 V3</b> radio (PY32F071 microcontroller).",
        "A <b>USB-C data cable</b> (not just a charging cable), or a Baofeng / Kenwood type USB-serial cable.",
        "A <b>computer browser</b> that supports Web Serial: Chrome, Edge, Brave, Opera, or Firefox 151 and later. Not Safari, nor a phone.",
    ])
    s += [H("The tools")]
    s += [Tab([
        ["Tool", "Radio state", "What it does"],
        ["Live Viewer", "Switched on normally", "Shows the radio's screen (128 × 64) on the computer, with a virtual UV-K1 or UV-K5 V3 keypad; screenshot. It cannot make the radio transmit."],
        ["RF log", "Switched on normally", "Live receive and transmit sessions (frequency, duration, level, battery); export of the last 512 activities as CSV."],
        ["Flash Firmware", "DFU mode", "Installs a firmware from the catalog (stable F4HWN editions; no development version or original firmware since 2.6.0) or a .bin file; offers the CHIRP driver for the version."],
        ["Firmware Slots", "Switched on normally", "Manages multiboot slots 1 to 4: write a firmware, name it (15 characters), erase the firmware or its configuration (sheet K02)."],
        ["Calibration", "Switched on normally", "Backup and restore of the calibration. Only use it with the same radio."],
        ["Boot logo", "Switched on normally", "Read, convert and write the image shown at power-on."],
        ["Apps", "Labs, switched on", "Installs and removes overlay apps: official catalog of the version, Community tab (sheet K21b) or .app file; link to each app's manual."],
        ["External Flash", "Labs 6.1.0 or later", "Full backup of the external flash memory (2 MiB) and restore; the radio's calibration is always preserved."],
        ["Factory reset", "Labs, then DFU", "Guided return to the original Quansheng firmware for the UV-K1 or UV-K5 V3."],
    ], [1.4, 1.5, 5.1])]
    s += [H("Entering DFU mode (to flash)")]
    s += [P("With the radio off, <b>hold PTT</b> and switch it on without letting go; release PTT, then plug in (or re-plug) the cable. The screen stays black: this is normal. "
            "Open Flash Firmware, choose the firmware, click Flash and select the serial port. Do not unplug anything before the end and the restart (recovery after a failure: sheet K03).")]
    s += [H("Which backup for what?")]
    s += [Tab([
        ["Backup", "Contents", "When"],
        ["Calibration (UV Studio)", "Your radio's factory settings", "Right away, before the first flash; keep it safe"],
        ["CHIRP image", "Channels and settings", "Before each update; does not replace the calibration"],
        ["External Flash (UV Studio)", "The whole external flash: configurations, slots, apps, logs, logo", "Before trying multiboot or apps"],
    ], [2.0, 3.4, 2.6])]
    s += [H("What is new in versions 2.4.0 to 2.6.0")]
    s += Bul([
        "<b>2.6.0</b>: the Flash Firmware catalog now offers only the stable F4HWN editions. The development version and the original Quansheng firmware are removed: to go back to the factory firmware, use <b>Factory reset</b> (Labs).",
        "<b>2.5.0</b>: after a flash, UV Studio waits for the radio to restart and finds it by itself. If the browser asks you to “Select the radio”, choose its USB port (not in the list: unplug and replug the cable). If it does not answer, switch it off, then on again normally, without PTT.",
        "A <b>v7</b> firmware can only be installed in a multiboot slot if the main firmware is already 7.0 or later: UV Studio blocks it and says so.",
        "App tiles show a link to the app's manual.",
        "Flash Map (app) also shows the flash security registers.",
        "UV Studio is already ready for V7: it handles <b>64 app slots</b> with firmware 7.0 or later (48 before), installs the firmware data area (fonts, menu texts) with the image, "
        "and checks the <b>API level</b> of each app (level 4 for V7: sheet K11). An app too recent for the firmware is refused with a message.",
    ])
    s += [H("If it does not work")]
    s += [Tab([
        ["Symptom", "What to do"],
        ["No port offered", "Data cable, another USB port, compatible browser; on Linux, serial port permissions (dialout group)"],
        ["Flashing does not start", "The radio must be in DFU mode (black screen), not switched on normally"],
        ["The other tools do not respond", "They need the radio switched on normally, not in DFU"],
        ["After a flash, “Select the radio”", "Click and choose the radio's USB port; if it does not answer, switch it off and on again normally (without PTT)"],
        ["An app refuses to install", "Choose the catalog for the installed firmware version; reinstall apps after an update"],
    ], [2.4, 5.6])]
    s += [P("Source: F4HWN manual (armel.github.io/manual, UV Studio page) and UV Studio 2.6.0, checked on 6 November 2026. The tools change with each version: the app's Help panel gives the current shortcuts.", st_cap)]
    import ckit as _ckit
    s += _ckit.story()
    return s
