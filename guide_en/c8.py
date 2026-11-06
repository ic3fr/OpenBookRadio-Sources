# -*- coding: utf-8 -*-
from lib import *

V = "partly checked"


def story():
    s = []
    # ------------------------------------------------------------- SHEET 35
    s += Fiche("35", 6, "35", "SigID", "Identify a radio signal by its tones (UV-K1, UV-K5 V3)", V)
    s += [Note("In short.",
               "SigID is a small app for the UV-K1 that identifies the type of signal received (CW, RTTY, NAVTEX, FT8) and displays it. It does not decode the content: once the mode is known, decoding is done on a smartphone or PC. "
               "It starts from the base of the SelCall CCIR app (Labs F4HWN v6.0.0 overlay), which measures the energy of a few tones with the Goertzel algorithm on audio sampled at 8 kHz. Main constraint: 4 KB maximum once compiled."),
          Sp(4), Kpi([("4 KB", "maximum size"), ("8 kHz", "audio sampling"), ("4 modes", "CW, RTTY, NAVTEX, FT8"), ("Goertzel", "analysis of a few tones")])]
    s += [H("Four signatures to recognize"), Img("p54_0.png", width=FW * 0.95),
          P("Illustrative diagram: each mode leaves a different fingerprint in the time / audio frequency plane.", st_cap)]
    s += [Tab([
        ["Mode", "Tones", "Rate and shift", "Timing clue", "Where to hear it"],
        ["CW", "1", "Tone on / off, variable speed", "A dash lasts about three dots", "Ham bands"],
        ["RTTY", "2", "45.45 Bd, 170 Hz shift (ham); 50 Bd, 425 or 450 Hz (commercial, weather)", "Continuous, 5-bit Baudot", "Ham bands, utility HF (sheet 27)"],
        ["NAVTEX", "2", "100 Bd, 170 Hz shift, CCIR 476 (SITOR-B)", "10 min slot per station, letter A at 00:00 UTC, every 4 h; phasing of at least 10 s then ZCZC", "518 kHz, 490 kHz, 4209.5 kHz (sheet 17)"],
        ["FT8", "8", "~6.25 Bd, tones ~6.25 Hz apart", "12.64 s burst every 15 s (00, 15, 30, 45)", "7.074; 14.074; 21.074; 28.074 MHz (sheet 26)"],
    ], [0.8, 0.5, 2.5, 2.3, 1.9])]
    s += [H("The chain inside the radio"), Img("p55_0.png", width=FW * 0.95)]
    s += [H("Goertzel: measuring a tone cheaply"),
          P("A full FFT needs too much memory for 4 KB. The Goertzel algorithm computes the energy of a single frequency with two state variables and one multiplication per sample; you run a few of them in parallel, one per tone you watch."),
          Tab([
              ["Concept", "Remember"],
              ["Width of a bin", "fs / N. At 8 kHz with N = 160: 50 Hz per bin, one measurement every 20 ms"],
              ["Trade-off", "The larger N, the more precise but the slower. NAVTEX (10 ms bit) needs a short N, FT8 (6.25 Hz tones) a long N"],
              ["Cost", "One coefficient 2cos(2πk/N) per tone, then s = x + c·s1 - s2 for each sample: doable with integers"],
              ["Decision", "Compare the energy of the tones with each other and with the noise, using an adaptive threshold"],
          ], [1.6, 6.4])]
    s += [H("Decision tree"), Img("p55_1.png", width=FW * 0.9),
          P("The number of tones sorts first, then the rhythm separates RTTY and NAVTEX, and synchronization on 15 s confirms FT8.", st_cap)]
    s += [H("Limits and difficulties"), Tab([
        ["Difficulty", "Lead"],
        ["RTTY and NAVTEX are close", "Same 170 Hz shift: only the rhythm (45.45 or 50 Bd versus 100 Bd) tells them apart; measure over several seconds"],
        ["FT8 is very narrow", "Tones ~6.25 Hz apart: long N, slow analysis; rely on the 15 s structure"],
        ["Weak signal", "Require several matching measurements, show “unknown” when in doubt"],
        ["Tuning offset", "Measure the spacing between tones rather than their absolute value"],
        ["Receiver", "NAVTEX at 518 kHz and FT8 on HF need a mediumwave and shortwave receiver in a suitable mode (Si4732)"],
        ["Size", "Few tones watched, no big arrays, integer maths"],
    ], [2, 6]), Sp(3), Tab([
        ["Mode identified", "Decoding on smartphone or PC"],
        ["CW", "Morse decoder working from the sound"],
        ["RTTY", "RTTY decoder (shift and rate according to the identification): sheet 27"],
        ["NAVTEX", "NAVTEX FEC 100 Bd decoder, text between ZCZC and NNNN: sheet 17"],
        ["FT8", "FT8 app with a well-synchronized clock: sheet 26"],
    ], [2, 6]), Sp(3),
        Note("Going further.", "Add other modes (SelCall sheet 28, DTMF, SSTV, AIS, ATIS), show the level, duration and measured rate, test on known references (NAVTEX 518 kHz, beacons). This sheet gives the principle, not the code: the values of N, the thresholds and the keys must be adapted to your version.")]

    # ------------------------------------------------------------- SHEET 36
    s += Fiche("36", 6, "36", "Sig Finder", "Direction finding on UV-K1 / UV-K5 V3 (Labs edition)", V)
    s += [Note("In short.",
               "Sig Finder is a Labs edition app that helps find the direction of a carrier: a fox-hunt beacon, a jammer, or the 121.5 / 243 MHz homing signal of a distress beacon. Its main reading is not the absolute level but the number of dB below the strongest recent level. "
               "It also recognizes the downward-sweeping tone of a homing signal and shows ELT. Receive only."),
          Sp(4), Kpi([("dB below peak", "main reading"), ("2 modes", "FOLLOW and SWEEP"), ("121.5 / 243", "MHz, homing signal"), ("F + 7", "start")])]
    s += [H("Principle: getting closer by comparison"), Img("p57_0.png", width=FW * 0.95),
          P("In FOLLOW, the stored peak decays at a chosen speed: if the gap in dB grows, you are moving away. In SWEEP, the peak stays frozen until you press M.", st_cap)]
    s += [H("Preparing and starting"), Tab([
        ["Step", "Detail"],
        ["Install", "With UV Studio, the version of the app that matches the firmware (sheet K03)"],
        ["Set the VFO", "AM for 121.5 / 243 MHz, otherwise the suitable modulation"],
        ["Start", "F + 7"],
        ["Navigation", "Depending on SetNav: UP / DOWN on UV-K5 V3, LEFT / RIGHT on UV-K1 (UP/LEFT and DOWN/RIGHT mean the equivalent keys)"],
    ], [1.6, 6.4])]
    s += [H("FOLLOW and SWEEP"), Tab([
        ["Mode", "Behavior", "Use"],
        ["FOLLOW", "The peak decays at an adjustable speed: 0.5; 1; 2 or 4 dB/s", "You move toward the source"],
        ["SWEEP", "The peak is held; M resets it for a new bearing", "Bearing from a fixed point"],
    ], [1.2, 4.2, 2.6]), Sp(3),
        P("<b>Automatic attenuator.</b> Close to the source, the signal can overload the receiver. The attenuator adds attenuation before overload and removes it when the signal weakens; you can also set it by hand (key 3 or UP/LEFT and DOWN/RIGHT)."),
        P("<b>Recognizing a homing signal: ELT.</b> Sig Finder detects the tone sweeping downward and shows ELT. The muted and listening audio modes detect it; the proximity beeps mode does not, because it cuts the sound between beeps.")]
    s += [Img("p58_1.png", width=FW * 0.8)]
    s += [H("The keys"), Tab([
        ["Key", "Action"],
        ["1", "Toggles FOLLOW / SWEEP and resets the peak"],
        ["2 or F then 2", "Next or previous audio mode: muted, proximity beeps, normal listening, USB listening"],
        ["3, UP/LEFT, DOWN/RIGHT", "Changes the attenuation step and switches to manual; F then 3: previous step"],
        ["4", "Turns automatic attenuation on or off"],
        ["5 or F then 5", "Peak decay speed in FOLLOW (0.5; 1; 2; 4 dB/s)"],
        ["6", "Backlight kept on, or normal timeout"],
        ["M", "Resets the peak; in SWEEP, starts a new sweep"],
        ["Hold F", "Locks or unlocks the app's keypad"],
        ["EXIT", "Leaves the app (keypad unlocked)"],
    ], [2.2, 5.8]), Sp(2),
        P("Saved: mode, audio, attenuation, auto attenuation, decay speed, backlight.", st_cap)]
    s += [H("Field tips"), Img("p58_0.png", width=FW * 0.7)]
    s += Bul([
        "SWEEP to take a bearing, then FOLLOW to walk toward the source.",
        "Reduce the attenuation by hand if the signal is weak; leave it on automatic near the source.",
        "Several bearings from different points: where they cross gives the position.",
        "Lock the keypad (hold F) to avoid accidental presses while walking.",
    ])
    s += [Note("Warning.", "Never transmit a test homing signal on 121.5, 243 or 406 MHz: these are monitored distress frequencies. Sig Finder is a receive-only tool.")]
    return s
