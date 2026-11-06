# -*- coding: utf-8 -*-
"""Sheet DIY18 (trial): CW paddle to build, USB-C or jack."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("diy18", 10, "DIY18", "Build a CW paddle",
               "USB-C to jack adapter for the CW USB app, paddles to build and a mic-socket build",
               "redrawn diagrams, to be validated")
    s += [Note("In short.",
               "The <b>CW USB</b> app (sheet K20) reads a <b>passive</b> key plugged into the radio's USB-C port: two contacts and a ground, nothing else. "
               "The app's docs only give the wiring table, <b>no mechanical drawings</b>: models A to D come from projects published by radio amateurs (sources at the end of the sheet), model E is designed for this guide, and all diagrams are redrawn. "
               "A paddle also works with any other gear that expects a 3.5 mm stereo jack (tip = dot, ring = dash, sleeve = common). For a radio without this app, model E (section 3) sends a tone through the microphone socket.")]

    s += [Sp(3), H("1. Wiring the USB-C to 3.5 mm jack adapter")]
    s += [Img("paddle_cablage.png", width=FW, max_h=66 * mm,
              caption="Diagram redrawn from the table in the app's docs. The contacts close to ground: the app provides the pull-up resistors itself.")]
    s += [Tab([
        ["USB-C line", "3.5 mm jack", "Function"],
        ["D+", "tip", "dot (dit); in STRAIGHT mode, the straight key"],
        ["D−", "ring", "dash (dah)"],
        ["GND", "sleeve", "common"],
        ["VBUS, CC, shield", "not connected", "insulate"],
    ], [2.2, 1.6, 4.2])]
    s += [Sp(2)] + Bul([
        "<b>USB-C plug</b>: a male plug on a small breakout board, or a “USB 2.0” USB-C connector with D+, D− and GND accessible. The adapter works either way round.",
        "<b>Jack plug</b>: stereo for a paddle. A mono plug only suits STRAIGHT mode: in PADDLE mode it shorts the ring all the time.",
        "<b>Danger</b>: passive adapter only. Never plug it into a charger, a computer or a powered USB accessory: a USB host can drive D+ and D−, which are inputs here.",
        "In the app: key 7 to choose the USB port, key 1 for STRAIGHT or PADDLE. While USB is selected, the radio's USB clock is off: no link with the computer until you leave the app.",
        "Arming requires holding the D+ contact closed for 5 seconds, then releasing all contacts. Once armed, the app transmits as soon as a contact closes.",
    ])
    s += [Note("Microphone socket or side ports: what the docs do not say.",
               "The docs describe the side keys SIDE1 and SIDE2 as a possible port (key 7), but describe no wiring for a jack or for the radio's microphone socket. The only documented path for an external key is <b>USB-C</b>. "
               "To go through the microphone socket without the app, use model E (section 3): it makes the tone itself.")]

    s += [CondPageBreak(60 * mm), H("2. Which model to choose?")]
    s += [Tab([
        ["Model", "Difficulty", "Tools", "Suits", "Source"],
        ["A. Circuit board", "medium", "hacksaw, drill, soldering iron", "paddle (PADDLE)", "Giangrandi"],
        ["B. Brass and oak", "medium", "saw, drill, 4-40 tap, file", "paddle (PADDLE)", "WK8G/2"],
        ["C. 3D-printed magnetic", "easy with a printer", "3D printer, screwdriver", "paddle (PADDLE)", "EA7HVO"],
        ["D. Relay contact blades", "very easy", "soldering iron, glue", "straight key (STRAIGHT)", "PY2OHH"],
        ["E. Tone through the mic socket", "easy", "soldering iron", "any radio with a mic socket, no app", "diagram from this guide"],
    ], [2.2, 1.6, 2.7, 2.0, 1.3])]

    s += [H("Model A: circuit-board paddle")]
    s += [Img("paddle_pcb.png", width=FW, max_h=64 * mm,
              caption="Simplified diagram, after the project by Iacopo Giangrandi. The plate and paddle dimensions are only given on his drawings: check the original page before cutting.")]
    s += [Tab([
        ["Part", "Qty", "Value / type", "Remark"],
        ["Paddles", "2", "single-sided FR-4 circuit board, 1.6 mm", "The copper is used to solder the brass nut; almost no etching"],
        ["Nut or insert", "2", "M3 brass", "Soldered on the copper side of each paddle"],
        ["Contact screws", "2", "M3 × 14 mm stainless, cone point (DIN 914)", "An M3 lock nut on the outer side"],
        ["Contact standoff", "1", "M3 × 20 mm hexagonal nickel-plated brass", "Fixed on the base: this is the common"],
        ["Spacer block", "1", "POM (polyacetal) + 6 M3 × 6 mm screws + M3 inserts", "Holds both paddles"],
        ["Electrical link", "2", "adhesive copper tape, folded into an L", "Aluminum foil also works"],
        ["Base", "1", "FR-4 circuit board, etched for the stereo jack socket", "Weighted 16 mm POM plate (aluminum or hardwood possible)"],
    ], [2.0, 0.6, 3.4, 3.0])]
    s += Bul([
        "Overall size: 50 × 125 × 40 mm, 188 g. Contact gap: 0.5 to 0.7 mm, adjustable with the cone-point screws.",
        "Cut with a hacksaw, drill with high-speed steel, finish with a file. There is no spring, no bearing, no axle: the flex of the circuit board does the work.",
        "Wiring: left paddle to the tip, right paddle to the ring; standoff to the sleeve. A left-hander swaps the two copper strips.",
    ])

    s += [CondPageBreak(95 * mm), H("Model B: brass and oak, for about 5 dollars")]
    s += [Img("paddle_laiton.png", width=FW, max_h=60 * mm,
              caption="Simplified diagram, after the paddle by Jim Nestor, WK8G/2 (NJQRP). The author states that his dimensions are approximate and that his article is not a complete guide.")]
    s += [Tab([
        ["Part", "Qty", "Value / type", "Remark"],
        ["Arms", "2", "3/16\" (≈ 4.8 mm) square brass bar, about 50 mm", "Length chosen by comparing with a commercial paddle"],
        ["Pivot posts", "2", "3/16\" round brass rod, 4-40 nut on top", "Tapped 4-40 (≈ M3), glued with epoxy"],
        ["Pivot bolts", "2", "4-40 brass", "A drop of threadlocker after adjusting"],
        ["Contact screws", "2", "4-40 screws filed to a point", "Same thread as the posts"],
        ["Finger pieces", "2", "plastic, 4-40 countersunk screws", "Cut in a “Bencher” style"],
        ["Spring", "1", "spring from a ballpoint pen", "Not adjustable, the feel is “about right”"],
        ["Base", "1", "12.7 mm thick oak, about 38 mm square", "Adhesive magnetic strip underneath so it does not slide"],
        ["Carry box", "1", "100 × 50 × 38 mm box", "For the paddle, the cable and a screwdriver"],
    ], [2.0, 0.6, 3.4, 3.0])]
    s += Bul([
        "The author reports about 5 dollars of materials and a light two-finger keying technique, because of the size and the magnetic base.",
        "His article does not describe the wiring to the plug: use the common wiring from section 1 (one arm to the tip, the other to the ring, the common to the sleeve).",
    ])

    s += [CondPageBreak(120 * mm), H("Model C: 3D-printed paddle, magnetic return")]
    s += [Img("paddle_3d.png", width=FW, max_h=58 * mm,
              caption="Simplified diagram, after the “Twin paddle CW key” model by EA7HVO. The files to print are on the Printables page listed in the sources; the licence is not stated there: check it before sharing them.")]
    s += [Tab([
        ["Part", "Qty", "Value / type"],
        ["Bearings", "4", "MR117ZZ (7 × 11 × 3 mm)"],
        ["Cylindrical magnets", "4", "5 × 2 mm, all with the same polarity"],
        ["M3 knurled nuts and M3 knurled screws", "4 + 4", "travel and tension adjustment"],
        ["M3 nuts", "6", "standard"],
        ["M4 × 24 mm screws and M4 nuts", "2 + 2", "axles"],
        ["M3 × 10 mm screws (or pointed screws)", "2", "contacts"],
        ["Stereo jack socket", "1", "PCB mount"],
        ["Weight", "as you like", "screed or heavy material in the base"],
    ], [3.8, 0.9, 3.3])]
    s += Bul([
        "Print all the parts, including the four overhanging magnet holders. Cover heights vary from printer to printer: test-fit them before gluing. The 19.5 mm high base holds 1-euro-cent coins (20.5 mm for US cents) as weight.",
        "Wiring: strip 15 to 20 mm of each paddle wire and clamp it under an M3 screw; solder one wire to the tip, the other to the ring depending on the dash side, and join the two Y-ground wires to the sleeve.",
        "Travel is set with the top screws, tension with the middle ones. Align both paddles parallel before final tightening.",
    ])

    s += [CondPageBreak(75 * mm), H("Model D: straight key from relay blades")]
    s += [Img("paddle_relais.png", width=FW, max_h=48 * mm,
              caption="Simplified diagram, after the mini key by PY2OHH. It has only one contact: it is used in STRAIGHT mode.")]
    s += [Tab([
        ["Part", "Qty", "Remark"],
        ["Telephone relay contact blades", "2", "springy, with nearly new contacts"],
        ["Single-sided circuit board strips", "2", "the copper is used for mounting"],
        ["Aluminum plate", "1", "base"],
        ["Clothing button", "1", "finger knob"],
        ["Miniature female jack socket", "1", "output; cyanoacrylate glue"],
    ], [3.8, 0.9, 3.3])]
    s += Bul([
        "Length a little over 3 cm. The author gives no wiring diagram: one blade to the tip, the other to the sleeve.",
        "It slides easily: add a non-slip rubber base, or hook-and-loop fabric glued underneath to wear it on your knee.",
    ])

    s += [CondPageBreak(110 * mm), H("3. Without the app: model E, tone through the microphone socket")]
    s += [Note("How it works.",
               "This build depends neither on the UV-K1 nor on an app. A straight key (models B or D work, wired as a single contact) powers a small oscillator of about 700 Hz: the tone goes into the radio's mic input and the same contact keys the PTT. "
               "What you transmit is an <b>FM-modulated tone</b> (MCW), not true telegraphy: the carrier stays on between characters as long as PTT is held, and the station at the other end hears a tone, not a beat note. It can be received with any FM receiver and read by ear.")]
    s += [Img("paddle_audio.png", width=FW, max_h=70 * mm,
              caption="Schematic drawn for this guide, with values calculated but not bench-tested: to be validated on a dummy load. The blocks show the signal direction; the ground is common to the whole circuit.")]
    s += [Tab([
        ["Ref.", "Qty", "Value / type", "Role"],
        ["IC1", "1", "TLC555 (or NE555 with 4.5 V)", "Astable oscillator, square wave"],
        ["R1, R2", "1 + 1", "1 kΩ; 4.7 kΩ in series with a 10 kΩ trimmer", "Frequency: about 470 to 1400 Hz, 700 Hz at mid-travel"],
        ["C1, C5", "1 + 1", "100 nF; 10 nF (pin 5)", "Frequency and stability"],
        ["C2, R3, P2", "1 + 1 + 1", "100 nF; 10 kΩ; 220 Ω trimmer", "Blocks DC, then level setting (about 0 to 100 mV)"],
        ["C3", "1", "1 µF", "Isolates the tone from the mic bias voltage"],
        ["Q1, R5", "1 + 1", "2N3904 or BC547; 4.7 kΩ", "Pulls PTT to ground when the key is pressed"],
        ["C4, R6", "1 + 1", "22 µF; 47 kΩ", "Holds PTT about half a second between two characters"],
        ["Power", "1", "3 AAA cells (4.5 V), key in series", "No current drawn with the key up"],
        ["Plug", "1", "K1 dual plug (3.5 + 2.5 mm, Kenwood type)", "3.5 mm: ring mic · sleeve PTT; 2.5 mm: sleeve ground"],
    ], [1.6, 0.9, 3.2, 3.3])]
    s += [Sp(2)] + Bul([
        "<b>Plug pinout</b>: on the Kenwood-type socket (Baofeng, Quansheng…), the <b>3.5 mm</b> plug carries the mic (ring) and PTT (sleeve); the <b>2.5 mm</b> plug carries the speaker (tip), the programming data (ring) and ground (sleeve). The radio transmits when the 3.5 mm sleeve is tied to the 2.5 mm sleeve: Q1 makes that contact. So connect C3 to the 3.5 mm ring, Q1's collector to the 3.5 mm sleeve, and the circuit ground to the 2.5 mm sleeve; the 3.5 mm tip (radio voltage) and the 2.5 mm plug, except its sleeve, stay free. Not all radios are wired the same way: <b>check with a multimeter</b> on your radio before soldering (ground continuity, PTT that activates when you join the two sleeves). Same pinout as the programming cable (sheet DIY20).",
        "<b>Adjustment</b>: set P2 to minimum, set the R2 trimmer to the note you want by ear with a receiver, then raise P2 until the tone is clean. Too much level overdrives the mic and widens the signal: stay as low as possible.",
        "<b>For a paddle</b>: an ATtiny85 automatic keyer, such as the TinyKeyer by PP5VX (iambic B, 12 to 40 words per minute, 500 Hz tone, 5 V, CC BY-SA-NC 3.0 licence, non-commercial), can supply the tone instead of the oscillator: its tone output goes to C2 and R3. Its page describes no PTT output: drive Q1 from the tone output through a 1N4148 diode, or use the radio's VOX function (suggested adaptation, not tested).",
        "<b>Transmitting</b>: this circuit makes the radio transmit as soon as the key is pressed. Keep it on a dummy load for tests, then on a frequency and power allowed by your callsign.",
    ])

    s += [H("Adjustment and testing")]
    s += Bul([
        "<b>Before plugging in</b>: with a multimeter on continuity, check that tip and sleeve touch only when you press the “dot” side, that ring and sleeve touch only on the “dash” side, and that tip and ring never touch.",
        "Set the contact gap to the smallest that still gives a clean contact (0.5 to 0.7 mm for model A).",
        "<b>First test</b> on a dummy load or at minimum power, with an SDR receiver to check the signal: the app warns that it transmits as soon as a contact closes after arming.",
        "Transmitting Morse requires an amateur radio callsign: check the frequency, power, antenna and your country's rules before arming.",
    ])
    s += [H("Sources")]
    s += Bul([
        "USB-C wiring: docs for the CW USB and CW Keyer apps, armel/uv-k1-k5v3-firmware-custom wiki on GitHub (App-CW-USB and App-CW-Keyer pages).",
        "Model A: Iacopo Giangrandi, “A CW iambic paddle made with PCB boards”, giangrandi.org (2013).",
        "Model B: Jim Nestor, WK8G/2, paddle project, njqrp.org (page “mbrproj/paddles”).",
        "Model C: “Twin paddle CW key by EA7HVO”, Printables (model 1228467, re-upload).",
        "Model D: PY2OHH, “A mini CW key”, qsl.net/py2ohh.",
        "Model E: original diagram for this guide; automatic paddle: TinyKeyer by PP5VX (github.com/pp5vx/TinyKeyer).",
        "To go further: dummy load (sheet 47), NE555 and transistors (sheet 45), soldering (sheet 48); calculations and dummy load on qrpedia.com.",
        "Another useful project: “wrc-morse-key-adapter” (GPL-3.0), Arduino USB adapter for a straight key or paddle.",
    ])
    s += [Sp(3)] + NotesBox(2, "Personal notes (model chosen, settings, tests)")
    return s
