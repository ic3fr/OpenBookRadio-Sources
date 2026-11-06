# -*- coding: utf-8 -*-
"""Sheet (trial): the F + 5 spectrum analyzer of the base firmware (Fusion F4HWN), inherited from fagci's spectrum."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("k08", 9, "K08", "Spectrum analyzer (F + 5)",
               "The base firmware's spectrum: how it works, reading the screen, keys, settings and good practice",
               "F4HWN manual, checked online")
    s += [Note("In short.",
               "<b>F + 5</b> opens the spectrum analyzer: the radio sweeps a window of frequencies around the VFO frequency and draws one bar per frequency. "
               "A bar that rises above the threshold is an active transmitter: the radio stops on it and lets you hear it. "
               "This feature has existed since the first open firmwares for the UV-K5: it was written by <b>fagci</b> (Mikhail), taken over by egzumer, then heavily reworked by F4HWN in Fusion. "
               "So it is present in Fusion and in the firmwares derived from it (Labs, GOGUFW, Apex). Sonic and Falcon have their own spectrums (sheets K12 and K13).")]

    s += [Sp(3), H("1. How it works")]
    s += [P("The radio has <b>only one receiver</b>. To draw the spectrum, it works like a lab “swept” spectrum analyzer: "
            "it tunes to a first frequency, measures the strength of the received signal (the <b>RSSI</b>), moves to the next frequency, and so on to the end of the window, then starts again. "
            "Each measurement becomes a bar. The sweep direction reverses on each pass so as not to favor one side.")]
    s += [Img("spectre_f5_principe.png", width=FW, max_h=44 * mm,
              caption="One sweep: each bar is measured in turn. A continuous signal is always seen; a very short signal is only seen if the radio passes its frequency at the right moment.")]
    s += [Tab([
        ["What it can do", "What it cannot do"],
        ["Show at a glance which frequencies are active around you (repeaters, PMR, aviation, beacons, LPD…)", "Show a whole band at the same time: one receiver, so one frequency at a time"],
        ["Find an unknown frequency, then listen to it (PTT)", "Reliably catch a very short transmission (remote control, sensor, data burst)"],
        ["Compare levels, look for interference, tune an antenna by ear and by eye", "Measure an exact power: the dBm values are only indicative"],
        ["Work on a chosen range (ScnRng, section 4)", "Replace an SDR dongle, which sees a whole band continuously (sheet 3)"],
    ], [4.0, 4.0])]
    s += [P("An SDR dongle computes the spectrum of a whole block of frequencies at once (with a Fourier transform, FFT): it does not miss short signals, but needs a computer or a phone. "
            "The radio's spectrum is self-contained, in your pocket. The wider the window and the more bars, the longer a sweep takes, and the more likely a short signal is to be missed.", st_cap)]

    s += [CondPageBreak(80 * mm), H("2. Reading the screen")]
    s += [P("Press <b>F</b> then <b>5 NOAA</b>. The frequency of the current VFO or memory becomes the <b>center frequency</b> of the sweep.")]
    s += [Img("spectre_f5_ecran.png", width=FW, max_h=82 * mm,
              caption="Diagram of the spectrum screen (drawn for this guide: the exact layout changes with the firmware version).")]
    s += [H("3. The threshold: AUTO or MANUAL")]
    s += [P("The radio stops on a frequency when its bar goes above the <b>trigger threshold</b> (the dotted line). A short press on <b>M</b> switches from one mode to the other; the indicator at the top left shows the active mode.")]
    s += [Tab([
        ["Indicator", "Mode", "How the threshold is set"],
        ["A:WEAK", "AUTO, low sensitivity", "12 dB above the measured noise floor: fewer false openings"],
        ["A:NORM", "AUTO, normal (default)", "8 dB above the noise floor"],
        ["A:STRG", "AUTO, high sensitivity", "5 dB above the noise floor"],
        ["M rssi/seuil", "MANUAL", "You set the threshold yourself with * / F (1 dB steps) and the vertical scale (dbMax) with 3 / 9"],
    ], [1.6, 2.2, 4.2])]
    s += Bul([
        "An arrow follows the AUTO indicator: <b>&gt;</b> sweep from left to right, <b>&lt;</b> from right to left (example: A:NORM&gt;).",
        "In AUTO, keys 3 / 9 change the profile (WEAK, NORM, STRG). The threshold follows the noise floor and is recalculated at each opening.",
        "If the noise floor is high or unstable (city, antenna near a computer…) and AUTO cannot settle, switch to <b>MANUAL</b> and set the threshold yourself: that is what it is for.",
        "In MANUAL, the curve is drawn without smoothing: narrow peaks match the real RSSI used for triggering more closely.",
    ])

    s += [CondPageBreak(70 * mm), H("4. The keys")]
    s += [Tab([
        ["Key", "Action"],
        ["1 / 7", "Increases / decreases the frequency step between bars"],
        ["2 / 8", "Increases / decreases the step used to move the window with UP / DOWN"],
        ["3 / 9", "MANUAL: vertical scale (dbMax). AUTO: profile WEAK, NORM, STRG"],
        ["4", "Changes the number of bars (channels) in the graph"],
        ["5", "Enter the lower frequency of the sweep, in MHz (* = decimal point)"],
        ["6", "Changes the receiver bandwidth used to listen to a signal"],
        ["0", "Changes the modulation: FM, AM, USB"],
        ["* / F", "Raises / lowers the threshold in 1 dB steps (active in MANUAL; in AUTO, automatic tracking replaces it at the next sweep)"],
        ["M short · M long", "AUTO / MANUAL mode · resets the spectrum to default settings"],
        ["UP / DOWN", "Moves the window in frequency. During reception: stops listening and resumes the sweep in that direction. On the UV-K1, these are LEFT / RIGHT depending on SetNav"],
        ["Side key 1", "Excludes the current frequency from the sweep"],
        ["Side key 2", "Turns the backlight on or off"],
        ["PTT", "Switches to detailed monitoring of the last received frequency (does not transmit)"],
        ["EXIT", "Saves the spectrum settings and returns to the previous screen"],
    ], [2.0, 6.0])]
    s += [H("Detailed monitoring (after PTT)")]
    s += Bul([
        "It shows the received frequency in large digits, with the receiver gain values at the bottom: <b>LNAs</b> and <b>LNA</b> (low-noise amplifiers), <b>PGA</b> (programmable gain amplifier).",
        "<b>M</b> moves from one value to the next, <b>UP / DOWN</b> changes it. These are live diagnostic values, driven by the automatic gain control: they are not saved.",
        "<b>Side key 1</b>: monitor mode, the squelch stays open so you hear the frequency continuously.",
        "<b>EXIT</b> goes back to the spectrum; a second EXIT saves and quits.",
    ])

    s += [CondPageBreak(60 * mm), H("5. Sweeping a precise range (ScnRng)")]
    s += [P("To look at a precise band (for example 446.000 to 446.200 MHz for PMR446), the spectrum can use the VFO scan range:")]
    s += Bul([
        "1. In frequency mode, set the upper VFO and the lower VFO to the two limits of the range.",
        "2. Long press on <b>5 NOAA</b>: the <b>ScnRng</b> label appears.",
        "3. <b>F + 5</b>: the spectrum opens directly on this range (otherwise, a long press on * SCAN starts a normal scan of the range).",
        "4. A long press on 5 NOAA, EXIT or a VFO change leaves ScnRng mode.",
    ])
    s += [P("With ScnRng, the list of frequencies excluded from the spectrum is limited to 15. Opening the spectrum from ScnRng no longer changes the saved step and number of bars: the range sets the window.", st_cap)]

    s += [H("6. Settings kept on exit")]
    s += [Tab([
        ["Kept when you leave with EXIT", "Not kept"],
        ["Step between bars (1 / 7), number of bars (4), listening bandwidth (6), AUTO or MANUAL mode, AUTO profile, threshold in MANUAL",
         "Vertical scale dbMax, window position, UP / DOWN move step, modulation, backlight, list of excluded frequencies, LNAs / LNA / PGA values"],
    ], [4.0, 4.0])]

    s += [CondPageBreak(50 * mm), H("7. Good practice")]
    s += Bul([
        "<b>Finding an active frequency</b>: center the VFO on the band (for example 145.500 MHz), keep AUTO NORM, wait a few sweeps: the peaks that keep coming back are transmitters.",
        "<b>Listening to short data bursts</b> (433 MHz sensors, remote controls): narrow the window and the number of bars, or better, use an SDR dongle and rtl_433 (sheet 19).",
        "<b>Ruling out false signals</b>: a frequency that always “rings” (noise from a computer, harmonic of the radio) can be excluded with side key 1.",
        "<b>Aviation and 8.33 kHz steps</b>: recent versions round frequencies to the aviation step better.",
        "<b>Comparing two radios</b>: the levels, noise floor and LNA / PGA values of a UV-K5 V3 or a UV-K1 (BK4829 chip) cannot be compared with those of older radios (BK4819 chip): each chip has its own input stage and RSSI scale.",
        "<b>Listening only</b>: the spectrum never transmits. PTT opens detailed monitoring, without transmitting.",
    ])
    s += [Sp(2), P("Sources: F4HWN manual in French, “Analyseur de spectre” and “Scan” pages (armel.github.io); egzumer's README (fagci's spectrum, F + 5); "
                   "Wikipedia, “Spectrum analyzer” (swept analyzer and FFT analyzer). See also sheets K09 (Fusion), 3 (SDR dongle) and 19 (rtl_433).", st_cap)]
    s += [Sp(3)] + NotesBox(5)
    return s
