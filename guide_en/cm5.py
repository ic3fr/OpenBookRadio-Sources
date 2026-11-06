# -*- coding: utf-8 -*-
"""Sheet DIY14: M5Stack, the general part (formerly part of sheet A22). The K1Viewer part stays in the UV-K annex (sheet K22)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("diy14", 10, "DIY14", "M5Stack: ready-to-use ESP32 modules",
               "Screen, battery and Grove connector: build a small radio device without soldering",
               "partly checked")
    s += [Note("In short.",
               "<b>M5Stack</b> makes small enclosed devices built around Espressif's <b>ESP32</b> chips (the same family as sheet DIY13): screen, buttons, battery and USB-C socket are already fitted. "
               "You add modules (GPS, sensors, screen, LoRa radio) with a 4-wire <b>Grove</b> cable, without soldering. "
               "It is a good way into programmable electronics: you flash a ready-made program, then learn to write your own. "
               "With a UV-K1 or a UV-K5 V3, two of these devices act as a remote screen: see sheet K22 of the UV-K1 / UV-K5 V3 Annex.")]
    s += [Sp(2), H("A few useful devices for radio")]
    s += [Tab([
        ["Device", "What it is", "Use in this guide"],
        ["Cardputer", "Credit-card-sized mini computer: color screen, small keyboard, battery, ESP32-S3, microSD card reader", "Remote screen and keypad for the radio (sheet K22); small field terminal"],
        ["Tab5", "5-inch touch tablet (ESP32-P4), USB-A port to connect a device, Grove ports", "Drawn touch radio (sheet K22); dashboard"],
        ["Mini GPS/BDS (U032)", "GPS and BeiDou module on Grove, NMEA serial output", "Position for APRS (sheets 23 and 29)"],
        ["Unit Glass (U158, U158-B)", "Small transparent OLED screen on Grove", "Mirrors a screen"],
    ], [1.7, 3.7, 2.6])]
    s += [H("The Grove connector")]
    s += Bul([
        "Keyed 4-wire socket: <b>ground</b>, <b>5 V</b>, and two signal wires (<b>I²C</b> bus SDA / SCL, or serial link, or simple inputs and outputs depending on the port).",
        "On M5Stack, <b>port A</b> (red) is usually I²C, <b>port B</b> (black) inputs and outputs, <b>port C</b> (blue) the serial link: always check the device's page, it changes from one model to another.",
        "The signals are <b>3.3 V</b>: a 5 V module on a signal wire can damage the ESP32 (sheet 45 for logic levels).",
    ])
    s += [CondPageBreak(55 * mm), H("Flashing a ready-made program")]
    s += Bul([
        "<b>From the browser</b>: <b>ESP Launchpad</b> (espressif.github.io/esp-launchpad), in Chrome or Edge (Web Serial API, like UV Studio, sheet 7). Choose the port, the address and the .bin file, then program.",
        "<b>With the manufacturer's tool</b>: <b>M5Burner</b> (Windows, macOS, Linux) offers a catalog of programs for each device.",
        "<b>From the command line</b>: esptool (Python, open source), useful offline: keep it in the kit (sheet 7 bis) with the .bin files.",
        "<b>Download mode</b>: each device has its own method (button held while plugging in, or long press on Reset); it is given in the instructions of the program to flash.",
        "<b>Programming yourself</b>: Arduino IDE or PlatformIO with the M5Stack libraries; or UIFlow, block programming, to get started.",
    ])
    s += [Note("Warning.",
               "Before flashing, check your device's <b>revision</b>: a program made for one revision may not work on another (this is the case of the Tab5 for K1Viewer, sheet K22). "
               "Keep a copy of the original program if the manufacturer provides it.")]
    s += [Sp(2), P("Sources: M5Stack documentation (docs.m5stack.com) and Espressif (ESP Launchpad, esptool), consulted on 4 November 2026. Text written for this guide; port details to be checked on each device's page.", st_cap)]
    s += [Sp(3)] + NotesBox(4)
    return s
