# -*- coding: utf-8 -*-
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    # ------------------------------------------------------------------ SHEET 8
    s += Fiche("8", 0, "8", "CTCSS, DCS and DTMF: sub-tones and selective calling",
               "Open the squelch on a tone, call a specific radio with digits", "menus checked on F4HWN 6.3.0")
    s += [Note("In short.", "<b>CTCSS</b> and <b>DCS</b> are continuous, inaudible sub-tones that sort stations: the receiver only opens its squelch if the right tone comes with the voice. "
               "<b>DTMF</b> sends digits as audible tones, to call a specific radio or control a repeater. "
               "None of the three encrypts or protects the conversation: anyone can hear or decode them."), Sp(3)]

    s += [H("CTCSS: a continuous tone under the voice"),
          P("The transmitter adds a very low tone to the voice, between 67 and 254 Hz, at a low level. The receiver listens for this tone: if it recognizes its own, it opens the squelch and lets the sound through; "
            "otherwise it stays silent, even if a signal is really there. All the radios in a group are set to the same tone, on the same frequency.")]
    s += Bul([
        "<b>What it does</b>: it sorts, it does not protect. A radio without CTCSS (or with another tone) tuned to the frequency hears everything, unless its own squelch is set to a tone.",
        "<b>Repeaters</b>: many repeaters need a tone on transmit to open (for example 71.9, 88.5 or 123.0 Hz depending on the repeater). Without the right tone, they do not answer.",
        "<b>For listening</b>: CTCSS is hidden by the squelch; if you hear nothing while the S-meter moves, turn off the receive tone or use the monitor key (sheet 2).",
    ])
    tones = ["67.0", "71.9", "74.4", "77.0", "79.7", "82.5", "85.4", "88.5", "91.5", "94.8", "97.4", "100.0", "103.5",
             "107.2", "110.9", "114.8", "118.8", "123.0", "127.3", "131.8", "136.5", "141.3", "146.2", "151.4", "156.7",
             "162.2", "167.9", "173.8", "179.9", "186.2", "192.8", "203.5", "210.7", "218.1", "225.7", "233.6", "241.8", "250.3"]
    rows = []
    for i in range(0, len(tones), 8):
        r = tones[i:i + 8]
        rows.append(r + [""] * (8 - len(r)))
    s += [Sp(2), P("<b>The 38 standard CTCSS tones (Hz)</b>"),
          Tab([["Tones"] + [""] * 7] + rows, [1] * 8, bold_first=False, zebra=False, spans=(0,)),
          Cap("Some radios add tones from the extended series (for example 69.3; 159.8; 165.5; 171.3; 177.3; 183.5; 189.9; 196.6; 199.5; 206.5; 229.1; 254.1 Hz), which not all models recognize.")]

    s += [H("DCS: the same idea in digital")]
    s += [P("DCS (or CDCSS) replaces the tone with a short binary code sent continuously, at 134.4 bit/s, under the voice. It is set with a 3-digit code followed by <b>N</b> (normal) or <b>I</b> (inverted), for example <b>023N</b>. Both radios must have the same code and the same polarity.")]
    s += [Tab([
        ["", "CTCSS", "DCS"],
        ["Signal", "A continuous analog tone, from 67 to 254 Hz", "A continuous binary code at 134.4 bit/s"],
        ["Setting", "The tone frequency, for example 88.5 Hz", "A 3-digit code plus N or I, for example 023N"],
        ["Compatibility", "Almost universal (civil radios, repeaters, PMR446)", "Less common: check that both radios support it"],
        ["Remember", "If it does not work, check the tone frequency", "If it does not work, try inverted polarity (I)"],
    ], [1.1, 2.6, 2.6]), Sp(3)]

    s += [H("DTMF: calling with digits")]
    s += [P("DTMF (dual-tone multi-frequency) is what old push-button phones use. Each key sends <b>two tones at the same time</b>: a row tone and a column tone. "
            "A receiver that can decode them recognizes the key, and so a sequence of digits: an ID, a code, a command.")]
    s += [Tab([
        ["", "1209 Hz", "1336 Hz", "1477 Hz", "1633 Hz"],
        ["697 Hz", "1", "2", "3", "A"],
        ["770 Hz", "4", "5", "6", "B"],
        ["852 Hz", "7", "8", "9", "C"],
        ["941 Hz", "*", "0", "#", "D"],
    ], [1, 1, 1, 1, 1]),
        Cap("Keys A to D do not exist on all radios (12-key keypad); some assign them to other keys, to be checked."), Sp(2)]
    s += Bul([
        "<b>Selective calling</b>: you dial a radio's ID; only the one with that ID reacts (ring, answer). The others hear it, but do nothing.",
        "<b>Transmit ID (PTT ID)</b>: the radio automatically sends its ID at the start or end of each transmission.",
        "<b>Remote control</b>: some repeaters or beacons respond to DTMF codes (to switch on a function, for example). A captured code can be replayed by anyone: never use it for a sensitive command.",
        "<b>1750 Hz tone</b>: a short tone (about 0.5 to 1 s) at the start of a transmission still opens some European repeaters; on the UV-K1, PTT + SK2 (sheet K09).",
        "<b>Not to be confused with CCIR Selcall</b> (sheet 28): Selcall sends tones one at a time, DTMF two at a time.",
    ])

    s += [CondPageBreak(125 * mm), H("Example: three radios"),
          Img("dtmf_trois_radios.png", max_h=112 * mm,
              caption="Two ways to sort calls with three radios on the same frequency: by sub-tone (CTCSS) and by ID (DTMF)."),
          Sp(2), Tab([
        ["Radio", "TX CTCSS", "RX CTCSS", "DTMF ID", "Saved contacts"],
        ["A", "88.5 Hz", "88.5 Hz", "101", "B = 202, C = 303"],
        ["B", "88.5 Hz", "88.5 Hz", "202", "A = 101, C = 303"],
        ["C", "88.5 Hz", "123.0 Hz (diagram 1); 88.5 Hz (diagram 2)", "303", "A = 101, B = 202"],
    ], [0.6, 1.8, 1.6, 1.4, 2]), Sp(2),
        P("In diagram 1, C is set to 123.0 Hz: it never opens on A. In diagram 2, A dials 2 0 2 #: only B recognizes itself and answers; C, with ID 303, does not react.")]
    s += [Note("Transmitting requires a licence.", "Practicing transmitting requires three radios allowed on the same frequency. Without a licence, you can listen and program the tones; to transmit, see sheet R01.")]

    s += [H("Setting up the UV-K1 / UV-K5 V3 (F4HWN firmwares)")]
    s += Bul([
        "<b>CTCSS and DCS</b>: menus <b>RxCTCS</b> and <b>TxCTCS</b> for CTCSS, <b>RxDCS</b> and <b>TxDCS</b> for DCS (R_CTCS, T_CTCS... in the original firmware). Receive and transmit are set separately: for a two-way exchange, put the same tone on both.",
        "<b>Finding a station's tone</b>: in the RxCTCS or RxDCS menu, press * SCAN while the station is transmitting; the firmware searches for the received tone or code.",
        "<b>Sending DTMF</b>: PTT + a key sends the digit while transmitting; menus <b>UPCode</b> and <b>DWCode</b> (codes sent at the start and end of transmitting), <b>PTT ID</b> (when to send them), <b>D ST</b> (hear them yourself), <b>D Prel</b> (delay before the tones).",
        "<b>Receiving DTMF</b>: the <b>D Live</b> menu shows received DTMF digits live.",
        "<b>Full selective calling</b> (ANI ID, auto-reply, contact list, as in diagram 2): <b>it is disabled in Fusion and its editions</b> (DTMF calling option not compiled). It exists in the radio's original firmware and in firmwares compiled with this option.",
        "<b>Listening despite the tone</b>: the monitor key opens the squelch for all signals, even without the right tone.",
    ])

    s += [H("If it does not work"), Tab([
        ["Symptom", "Likely cause", "What to do"],
        ["Silence, but the S-meter moves", "Tone or code different from the transmitter's", "Remove the receive tone, or scan the tones (* SCAN in RxCTCS / RxDCS)"],
        ["Crackling or choppy sound with DCS", "Inverted polarity", "Try N instead of I, or the other way round"],
        ["The repeater does not answer", "It needs an access tone on transmit", "Set the transmit tone to the repeater's"],
        ["DTMF is never recognized", "Wrong ID, tones too short or level too low", "Check the ID, lengthen the tone duration, bring the radios closer"],
        ["You hear the other station's beeps", "Normal: DTMF is audible", "Turn off the local tone if the firmware allows it"],
    ], [2.2, 2.4, 3.2]), Sp(3)]
    s += [Note("No privacy.", "CTCSS, DCS and DTMF encrypt nothing. Private exchanges you hear by picking them up must not be disclosed, and a captured DTMF code must never be replayed.")]
    return s
