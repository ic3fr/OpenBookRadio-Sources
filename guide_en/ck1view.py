# -*- coding: utf-8 -*-
"""Sheet K22: M5Stack and K1Viewer, remote screen for the UV-K1 / UV-K5 V3 (Fusion v7)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("k22", 9, "K22", "M5Stack and K1Viewer: a remote screen",
               "Show and control the radio on a Cardputer or a Tab5 tablet, and give it a GPS position",
               "v7 branch, to be confirmed")
    s += [Note("In short.",
               "<b>M5Stack</b> makes small ready-to-use devices built around ESP32 chips (general overview, Grove connector and flashing: sheet DIY14 of the Book). "
               "With F4HWN's <b>K1Viewer</b> program, two of them become the remote screen and keypad of a UV-K1 or a UV-K5 V3, connected by a simple USB cable. "
               "The radio must run <b>Fusion v7</b>: as of 3 November 2026, K1Viewer and this version are in the repository's work branch, not yet released.")]

    s += [Sp(3), H("The two devices")]
    s += [Tab([
        ["", "Cardputer", "Tab5"],
        ["What it is", "Credit-card-sized mini computer, with a screen and a real keyboard (ESP32-S3). Original Cardputer or V1.1", "5-inch touch tablet (ESP32-P4). <b>Only the first batches, chip revision 1.x</b>: do not flash on revision 3.x"],
        ["What it shows", "The radio's screen across the full width, with a status line", "A complete drawn UV-K1: screen, RX / TX LED, flashlight, touch keypad; in landscape, large screen with or without keypad (automatic rotation)"],
        ["Link to the radio", "USB-C to USB-C cable (data)", "USB-A to USB-C cable: the Tab5's USB-A port, not its USB-C programming port"],
        ["Options", "Unit Glass (U158) or Glass2 (U158-B) OLED screen on Grove, which mirrors the radio's screen", "Mini GPS/BDS module (U032) on Grove port A: position sent to the radio"],
        ["Licence", "GPL-3.0 or later (Armel F4HWN)", "GPL (Armel F4HWN)"],
    ], [1.5, 3.2, 3.3])]
    s += [Img("k1viewer_tab5.png", width=FW * 0.32, max_h=78 * mm,
              caption="The UV-K1 drawn by K1Viewer on the Tab5: the screen is the radio's live screen, the keys are touch keys (project image, F4HWN).")]

    s += [CondPageBreak(60 * mm), H("Installing K1Viewer")]
    s += Bul([
        "1. Get the ready-to-flash image from the repository's v7 branch (tools/m5stack folder), or build it with the supplied build-local.sh script.",
        "2. Put the device in download mode. <b>Cardputer</b>: switch to OFF, hold <b>G0</b>, plug the USB-C cable into the computer, release G0. "
        "<b>Tab5</b>: plug in the cable, hold <b>Reset</b> for about 2 seconds, release when the internal green LED blinks fast.",
        "3. Open <b>ESP Launchpad</b> (espressif.github.io/esp-launchpad) in Chrome or Edge, <b>DIY</b> tab, then <b>Connect</b> and choose the port.",
        "4. In <b>Flash Address</b>, replace the default value with <b>0x0</b> (not 0x1000), choose the .bin file, then <b>Program</b>.",
        "5. Restart the device and connect the radio: “K1 CONNECTED” appears on the Cardputer, the Tab5 shows the radio.",
    ])
    s += [P("The Cardputer has only one USB-C port: it cannot stay connected to the computer while it controls the radio.", st_cap)]

    s += [H("Cardputer keyboard")]
    s += [Tab([
        ["Cardputer key", "Radio key"],
        ["M or Enter", "MENU, confirm"],
        ["Backspace or `", "EXIT"],
        ["0 to 9", "digits"],
        ["F, - or Fn alone", "F (#)"],
        ["=", "* (scan)"],
        [", or ;  ·  / or .", "up  ·  down"],
        ["Fn + 1 · Fn + 2", "side key 1 · side key 2"],
        ["Key held 500 ms (or Shift)", "long press"],
        ["G, O, B, W, X · P · I · K", "screen color · pixel effect · invert · persistence"],
    ], [3.0, 5.0])]

    s += [CondPageBreak(50 * mm), H("GPS position to the radio")]
    s += Bul([
        "Plug the <b>Mini GPS/BDS (U032)</b> module into Grove port A of the Tab5: no setting needed. Each valid position is sent to the radio as long as the cable is connected.",
        "The radio keeps the position for 15 seconds in RAM (<b>gps_position</b> service of API 4, sheet K11): <b>APRS TX</b> uses it at each transmission, <b>GeoNav</b> uses it as the “home” position (sheets 29 and 18).",
        "Without GPS reception, both apps fall back to the position saved in <b>APRS Edit</b>, which is never overwritten.",
        "The module's first fix may need a clear view of the sky.",
    ])
    s += [H("Good to know")]
    s += Bul([
        "While linked, the Tab5 lowers its backlight to 10 % when the radio goes into deep sleep, and raises it again when it wakes up.",
        "The drawn flashlight follows the radio's real flashlight, including blinking and SOS.",
        "Compatibility of the Cardputer Adv is not announced by the author until it has been checked on a real device.",
        "K1Viewer transmits nothing by itself: it is the radio that transmits, with its settings and within your licence.",
    ])
    s += [Sp(2), P("Sources: README of tools/m5stack/cardputer-k1viewer and tools/m5stack/tab5-k1viewer, feature_update_v7 branch of the github.com/armel/uv-k1-k5v3-firmware-custom repository (3 November 2026). "
                   "What depends on V7 is to be checked when it is released.", st_cap)]
    s += [Sp(3)] + NotesBox(4)
    import csifw as _csifw
    s += _csifw.bt()
    return s
