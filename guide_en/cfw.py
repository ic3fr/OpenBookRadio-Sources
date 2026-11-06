# -*- coding: utf-8 -*-
"""Sheet 4: Firmware (entry point, details are in K03 and K09 to K15)."""
from lib import *


def story():
    s = []
    s += Fiche("4", 0, "4", "Firmware", "The radio's program: stock or open-source firmware, which one to choose, and before flashing", "guide")
    s += [Note("In short.",
               "The <b>firmware</b> is the program that runs the radio: menus, screen, receiving, transmitting. Changing it is called <b>flashing</b>. "
               "The UV-K1 and UV-K5 V3 accept open-source firmwares, written by radio amateurs, which add a spectrum analyzer, listening modes, "
               "HF with the Si4732 module, and apps. This sheet helps you choose; the full procedure is on sheet K03 and each firmware has its own sheet (K09 to K15).")]
    s += [Sp(2), H("Three different things in the radio")]
    s += [Tab([
        ["Item", "What it is", "Tool", "Sheet"],
        ["Firmware", "The microcontroller's program", "UV Studio, in DFU mode", "7, K03"],
        ["Channels", "Stored frequencies, names, tones and settings", "CHIRP, with the driver for the installed firmware", "6"],
        ["Calibration", "Factory settings specific to each unit", "UV Studio (backup and restore)", "7"],
    ], [1.3, 2.8, 2.6, 0.8])]
    s += [H("Stock firmware or open-source firmware?")]
    s += [Tab([
        ["", "Stock firmware (Quansheng)", "Open-source firmware (F4HWN and derivatives)"],
        ["Listening", "FM and AM on the intended bands", "Extended ranges, spectrum analyzer, finer scan modes"],
        ["HF with the Si4732", "No", "Yes, with the added module (sheet K06) and a firmware that supports it"],
        ["Apps", "No", "Labs edition: overlay apps (sheets K11, K17 to K21b)"],
        ["Risk", "None", "A bad file can brick the radio; it can usually be recovered in DFU mode (sheet K03)"],
        ["Going back", "-", "Possible: UV Studio can restore the stock firmware (sheet 7)"],
    ], [1.4, 2.6, 4.0])]
    s += [H("The firmwares in this guide")]
    s += [Tab([
        ["Firmware", "For whom", "What it brings", "Sheet"],
        ["Fusion (F4HWN)", "Beginners, everyday use", "The reference: spectrum, APRS, multiboot, CHIRP driver supplied", "K09"],
        ["Labs (F4HWN)", "Trying new features", "Fusion plus overlay apps, started with F + 7", "K11"],
        ["FieldOps (F4HWN)", "Field use, fox hunting", "RescueOps, Fox Hunt, Beacon", "K03"],
        ["Transfer (F4HWN)", "Clubs, several radios", "AirCopy, Beam, channel cloning", "K03"],
        ["Sonic", "Fast scanner", "Spectrum at about 300 channels per second, ULTRA WATCH", "K13"],
        ["GOGUFW", "Text messages between radios", "FSK Messenger, HEARD, Range Check", "K14"],
        ["Apex (NR7Y CW)", "Morse", "Iambic keyer, training, RIT / XIT", "K15"],
        ["Falcon", "Monitoring and spectrum", "Sentinel, Full Watch, multi-list monitoring, log, stealth mode", "K12"],
    ], [1.5, 1.8, 3.9, 0.7])]
    s += [H("Before flashing")]
    s += Bul([
        "<b>The right model</b>: UV-K1 or UV-K5 V3 (sheet 3). A firmware from this guide on another version can make the radio unusable.",
        "<b>Back up the calibration</b> with UV Studio the first time you connect, then your channels with CHIRP: these are the two essential backups.",
        "<b>Choose the edition</b>: Fusion to start with. With multiboot (sheet K02), several editions live side by side in the radio and you pick one at power-on.",
        "<b>The version matters</b>: overlay apps and the CHIRP driver are made for a specific version. Check the installed version (boot screen, SystemInfo app) and get the driver and apps for that version.",
        "<b>Versions move fast</b>: this guide describes the latest version released when it was written (Fusion 6.3.0, v7 announced). UV Studio always offers the current versions.",
    ])
    s += [Sp(2)] + NotesBox(2, "Personal notes (installed firmware, version, multiboot slots)")
    return s
