# -*- coding: utf-8 -*-
"""Chapter 11: DIY prepper radios (sheets DIY11 to DIY15)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    BADGE = "redrawn diagrams, to be validated"
    # ------------------------------------------------------------------ 53
    s += Fiche("diy11", 10, "DIY11", "Survival AM radio: diode and transistor", "A radio to build from a few salvageable parts, a battery and an earpiece", BADGE)
    s += [Note("In short.",
               "This radio receives stations in <b>amplitude modulation</b> (mediumwave, 530 to 1600 kHz) with a coil, a variable capacitor, a diode and a single transistor. "
               "It connects to nothing but a wire antenna, a ground connection and two batteries. It is a classic school circuit: reliable, repairable, and useful to understand how any radio works. "
               "There are few AM transmitters left in Europe today: check what still broadcasts near you (shortwave: sheet 10).")]
    s += [Sp(3), H("Circuit diagram"), Img("am_schema.png", width=FW, max_h=74 * mm, caption="Diagram redrawn for this guide. The L1 + C1 circuit selects the station, D1 detects, Q1 amplifies.")]
    s += [Note("A correction to the original diagram.",
               "The original diagram described a radio “without external power” with a transistor: a transistor needs a battery to amplify. "
               "Without a battery, the circuit stops at the <b>crystal radio</b> (antenna, L1, C1, D1 and a piezo or high-impedance earpiece): weaker, but it works on the received signal alone. "
               "Headphones of 8 to 32 Ω are not suitable for this circuit: you need a high-impedance earpiece, or a small matching transformer.")]
    s += [H("Parts list"), Tab([
        ["Ref.", "Qty", "Value / type", "Remark"],
        ["Q1", "1", "BC547 (NPN) or 2N2222 / 2N3904", "Common, very cheap transistor"],
        ["D1", "1", "1N34A or OA91 (germanium); Schottky BAT43 possible", "A silicon 1N4148 works less well: it conducts poorly on weak signals"],
        ["R1", "1", "1 MΩ", "Biases the base of Q1"],
        ["R2", "1", "10 kΩ, potentiometer", "Volume control"],
        ["C1", "1", "10 to 365 pF, variable", "Salvage it from an old AM set or an old tuner"],
        ["C2", "1", "10 nF", "Filters the carrier after the diode"],
        ["C3", "1", "1 µF", "Coupling between the potentiometer and the base"],
        ["L1", "1", "100-turn coil (≈ 230 µH), tap at 10 turns", "0.3 to 0.5 mm enameled wire on a Ø 4 cm tube"],
        ["Earpiece", "1", "Piezo or high impedance (≈ 2 kΩ)", "An old crystal-set earpiece is fine. A piezo does not pass direct current: add a 47 to 100 kΩ resistor across it (4.7 to 10 kΩ when it is the transistor's load)"],
        ["Power", "1", "2 AA batteries (3 V) + switch", "A single 1.5 V cell is sometimes enough, with less volume"],
        ["Antenna, ground", "1 + 1", "10 to 20 m of wire; ground stake", "The longer and clearer the antenna, the stronger the reception"],
    ], [1.0, 0.6, 2.9, 3.5])]
    s += [CondPageBreak(58 * mm), H("The L1 coil"), Img("am_coil.png", width=FW * 0.4, max_h=46 * mm, caption="100 close-wound turns, tap at 10 turns from the ground end (the drawing shows fewer turns to stay readable)."),
          P("Rough figures: a 100-turn coil on a Ø 4 cm tube, 5 cm long, gives about 230 µH. With C1 from 10 to 365 pF, plus about 30 pF of stray capacitance, the circuit covers roughly 530 to 1650 kHz: f = 1 / (2π√(L·C)). "
            "If the low end is missing, add a few turns; if the high end is missing, remove some.", st_cap), Sp(3)]
    s += [H("How it works, with the curves"), Img("am_signals.png", width=FW, max_h=72 * mm,
                                                          caption="Illustrative curves (carrier drawn at a very low frequency to stay readable). On the right, turning C1 moves the peak of the tuning curve, and so the station received.")]
    s += Bul([
        "<b>The antenna</b> picks up all stations at once: tiny signals, in the microvolt range.",
        "<b>L1 and C1</b> form a tuned circuit: it lets the frequency f = 1 / (2π√(L·C)) through and weakens the others. The tap at 10 turns matches the antenna to the circuit without damping it too much.",
        "<b>Diode D1</b> only lets the positive half-cycles through (curve 2), <b>C2</b> smooths out the carrier: what remains is the envelope, which is the sound (curve 3).",
        "<b>Q1</b> amplifies this sound (curve 4) for the earpiece. R1 gives it a bias current; C3 blocks direct current.",
    ])
    s += [H("Building and adjusting")]
    s += Bul([
        "First build the crystal part: antenna, ground connection, L1, C1, D1, C2 and the earpiece straight after D1. You should hear a strong station, faintly.",
        "Then add R2, C3, Q1, R1 and the battery: the volume rises clearly. If nothing comes out, check the direction of D1 and of Q1 (collector towards the earpiece).",
        "Turn C1 slowly: each station appears at one precise point. Provide several taps on the coil (5, 10, 15 and 20 turns) and try them to find the best compromise between volume and selectivity.",
    ])
    s += [Note("Safety.", "No antenna near power lines. During a thunderstorm, disconnect the antenna and the ground. Take ground from a stake or a metal water pipe, never from the mains or a gas pipe.")]
    s += [Sp(3)] + NotesBox(2, "Personal notes (stations received, settings, variants)")

    # ------------------------------------------------------------------ 54
    s += [P("To go deeper: resonance (sheet 41), capacitors (sheet 43), coils (sheet 44), diodes and transistors (sheet 45).", st_cap)]
    s += Fiche("diy12", 10, "DIY12", "Multiband radio: AM, shortwave, SSB and CW", "A radio without integrated circuits: principle, oscillator and step-by-step adjustment", BADGE)
    s += [Note("In short.",
               "This sheet describes a radio built from <b>discrete components</b> (transistors, diodes, coils) that receives AM, <b>shortwave</b> and <b>SSB</b> (USB / LSB) or <b>CW</b>. "
               "SSB and CW are received by <b>direct conversion</b>: a local oscillator (VFO) sits almost on the signal frequency, and mixing gives the sound directly. "
               "<b>FM</b> is not covered with discrete parts (detection and IF filters are too tricky for a build without test gear): use the radio in sheet DIY13. "
               "The values are examples, to be adjusted with a check receiver and, if possible, a NanoVNA or a frequency counter (sheet 1).")]
    s += [Sp(3), H("Overall architecture"), Img("multi_blocs.png", width=FW * 0.8, max_h=70 * mm, caption="One antenna, three paths: AM, shortwave by direct conversion, FM with a separate module.")]
    s += [H("Path ①: AM"), P("This is the radio from sheet DIY11, with a coil and a variable capacitor suited to mediumwave. It serves as the first test stage: if AM works, the audio amplifier is good.")]
    s += [H("Path ②: shortwave, SSB and CW"), Img("vfo_schema.png", width=FW * 0.6, max_h=66 * mm, caption="JFET Colpitts oscillator: L1 and C5 set the frequency; C1 and C2 provide the feedback.")]
    s += Bul([
        "<b>VFO frequency</b>: f = 1 / (2π√(L·C)), with C = C5 + (C1 · C2) / (C1 + C2). With L1 of 8 µH, C1 = C2 = 100 pF (50 pF in series) and C5 from 10 to 60 pF, you get about 5.4 to 7.3 MHz. Stray capacitance lowers this range a little: compare with a check receiver.",
        "<b>Mixer</b>: a ring of four diodes (1N5711 or BAT43) on two ferrite toroid transformers, or a transistor / JFET as a mixer. The VFO goes into one port, the antenna into another, the sound comes out of the third. To be checked against a reference diagram.",
        "<b>Low-pass filter</b> around 3 kHz after the mixer: it removes the sum frequency and everything that is not sound.",
        "<b>Audio amplifier</b>: two transistor stages (2N3904 then 2N2222); an LM386 simplifies the build if you accept an integrated circuit.",
        "<b>In SSB</b>, set the VFO next to the station (USB: VFO slightly below, LSB: slightly above) until the voice sounds natural; <b>in CW</b>, the offset gives the pitch of the tone.",
    ])
    s += [H("How it works, with the curves"), Img("multi_signals.png", width=FW, max_h=62 * mm, caption="Illustrative curves: on the left, the SSB signal (in blue) next to the VFO; in the center, the same signal after the mixer; on the right, the tone in CW.")]
    s += [H("Main parts list"), Tab([
        ["Ref.", "Value / type", "Qty", "Role"],
        ["Q1", "MPF102 (JFET; no longer made: J310, 2N5484 or BF245)", "1", "VFO oscillator"],
        ["Q2, Q3", "2N3904, 2N2222 (NPN)", "2", "Audio amplifier"],
        ["D1 to D4", "1N5711 or BAT43 (Schottky)", "4", "Mixer ring"],
        ["L1", "≈ 8 µH (coil or toroid)", "1", "VFO"],
        ["C5", "10 to 60 pF, variable (air-spaced preferred)", "1", "VFO tuning (stability depends on it)"],
        ["C1, C2", "100 pF", "2", "Colpitts feedback"],
        ["R1", "470 Ω", "1", "JFET bias"],
        ["Toroids", "FT37-43 or equivalent", "2", "Mixer transformers"],
        ["RV1", "10 kΩ", "1", "Volume"],
        ["Power", "9 V battery or 6 × AA, switch", "1", "Self-contained power"],
        ["Antenna, ground", "5 to 30 m of wire, ground stake", "1 + 1", "See sheet 1"],
    ], [1.0, 3.0, 0.6, 3.3])]
    s += [H("Adjustment steps")]
    s += Bul([
        "<b>1.</b> Build and test the audio amplifier on its own (a finger on the input should give a hum).",
        "<b>2.</b> Build the VFO and listen to it on a check receiver (or measure it with a frequency counter): set the range with C5 and the number of turns on L1.",
        "<b>3.</b> Build the mixer, then the low-pass filter: with the VFO near an SSB or CW station, you should hear a sound that changes as you turn C5.",
        "<b>4.</b> Put everything in a metal box connected to ground and keep the RF and audio stages well apart.",
        "<b>5.</b> Keep spare parts: transistors and diodes are sensitive to soldering-iron heat.",
    ])
    s += [Note("Limits.", "This radio has modest sensitivity and selectivity, and the VFO drifts with temperature: a radio built around an integrated circuit does better, as sheet DIY13 shows. It is mainly for understanding, practicing and repairs.")]
    s += [H("Improving the shortwave path")]
    s += Bul([
        "<b>Band filter at the input</b>: two LC circuits tuned to the band (for example 7.0 to 7.2 MHz for 40 m, sheet 41), between the antenna and the mixer. It stops strong out-of-band stations, which overload a diode mixer in the evening.",
        "<b>Common-gate JFET preamp</b> (J310): the signal goes in at the source, the gate is grounded. Its input is close to 50 Ω without adjustment, it is very stable and does not run away. It gives about 10 dB: useful with a small antenna, useless (even harmful) with a long wire.",
        "<b>Ready-made mixer</b>: a packaged diode mixer (SBL-1 or TUF-1 type) replaces the diode ring and its two toroids; it is better balanced, so less hum and fewer stray AM stations.",
        "<b>Build order</b>: band filter → preamp (optional) → mixer → audio low-pass filter → audio amplifier. Put an attenuator or an RF gain potentiometer before the mixer if strong stations distort the sound.",
        "<b>Frequencies to practice on</b>: CW around 7030 kHz, SSB (LSB) around 7090 kHz, FT8 on 7074 kHz (sheet 9).",
    ])
    s += [P("Variants described here in our own words, based on the classic principles of the direct-conversion receiver. To go further: qrpedia.com (Receivers and RX front ends sections) and <i>Experimental Methods in RF Design</i> (ARRL).", st_cap)]
    s += [Sp(3)] + NotesBox(3, "Personal notes (windings, measured values, tests)")

    # ------------------------------------------------------------------ 55
    s += [P("To go deeper: resonance and VFO (sheet 41), 8 µH coil on a toroid (sheet 44), JFET and mixer diodes (sheet 45), building on a ground plane (sheet 48).", st_cap)]
    s += Fiche("diy13", 10, "DIY13", "FM / AM / SW radio with Si4732 and ESP32", "A compact receiver with a screen: wiring, library, antennas and settings", BADGE)
    s += [Note("In short.",
               "The <b>Si4732</b> is an almost complete radio receiver on one chip: FM, longwave, mediumwave and shortwave, with RDS. An <b>ESP32</b> (or an Arduino) controls it over the I2C bus and drives a screen and an encoder. "
               "It is the simplest route to a reliable FM / AM / SW radio, and it is the same chip as the module added to the UV-K1 (sheet K06). It does not receive VHF aviation signals or digital modes: for those, see sheets 3 and 12.")]
    s += [Sp(3), H("Wiring"), Img("esp_cablage.png", width=FW * 0.92, max_h=96 * mm, caption="Wiring diagram redrawn for this guide. The pin numbers are examples: they can be changed in the program.")]
    s += [Note("Two corrections to the original diagram.",
               "The audio does <b>not</b> go through the ESP32's converter: the Si4732 itself produces analog sound on its LOUT and ROUT outputs, which go to the amplifier through two 1 µF capacitors. "
               "You must also connect the module's <b>RST</b> pin to an ESP32 GPIO: without it, the chip does not start reliably.")]
    s += [H("Connections"), Tab([
        ["Si4732", "ESP32", "Remark"],
        ["VCC", "3V3", "3.3 V supply only (the chip accepts 2.7 to 3.6 V)"],
        ["GND", "GND", "Common ground with the screen, the encoder and the amp"],
        ["SDA", "GPIO 21", "I2C bus, shared with the OLED screen"],
        ["SCL", "GPIO 22", "I2C bus, shared with the OLED screen"],
        ["RST", "GPIO 25", "Reset, to be declared in the program (avoid GPIO 12: ESP32 boot pin)"],
        ["LOUT, ROUT", "Amp (PAM8403) or headphone jack", "Through two 1 µF capacitors"],
        ["ANT", "75 cm wire or ferrite", "FM: wire; AM / shortwave: long wire or ferrite rod"],
    ], [1.6, 2.2, 4.2])]
    s += [H("Parts list"), Tab([
        ["Component", "Quantity", "Remark"],
        ["Si4732 module (with 32.768 kHz crystal)", "1", "Most modules already have it; check that the FM and AM antenna connections are there"],
        ["ESP32 DevKit (or Arduino Nano / Uno)", "1", "With a 5 V Arduino, use a level shifter for the I2C"],
        ["0.96 inch I2C OLED screen (SSD1306)", "1", "Optional, but useful for frequency and mode"],
        ["Rotary encoder with button", "1", "Frequency tuning, mode selection"],
        ["PAM8403 amp + 8 Ω speaker", "1", "Or simple headphones on the module output"],
        ["Capacitors 1 µF, 100 µF, 10 nF", "2 + 1 + 1", "Audio coupling, decoupling, antenna (optional)"],
        ["3.7 V LiPo battery + TP4056 charger, or USB 5 V", "1", "The regulator on a common ESP32 board (AMS1117) drops about 1 V: with a LiPo, use a low-dropout regulator (HT7333, MCP1700) or a 5 V boost converter, and a protected TP4056 module (DW01)"],
    ], [3.4, 0.9, 3.7])]
    s += [H("Program")] + Bul([
        "In the Arduino IDE, install the ESP32 board, then the <b>SI4735</b> library by Ricardo Caratti (PU2CLR), which handles the whole Si473x family, including the Si4732.",
        "Start from its examples with OLED screen and encoder: adapt the pin numbers (RST, encoder) to your wiring.",
        "The Si4732's I2C address is 0x11 or 0x63 depending on the state of the module's SEN pin; the library can find it.",
        "SSB reception needs a <b>patch</b> loaded into the chip at each start-up: the library examples do this.",
    ])
    s += [H("Useful settings and curves"), Img("si_scan.png", width=FW, max_h=68 * mm, caption="Illustrative curves of a scan: the program looks for peaks above a received-level threshold.")]
    s += Bul([
        "<b>FM</b>: automatic station search, RDS name display, 100 kHz steps in Europe (50 kHz possible depending on the program).",
        "<b>AM, longwave and mediumwave</b>: 9 kHz steps in Europe; shortwave: 5 kHz steps.",
        "<b>Filter width</b>: narrow (about 1 to 3 kHz) for crowded stations, wider to hear music better.",
        "<b>Antenna</b>: on FM, the 75 cm wire (quarter-wave at 100 MHz) is enough; on AM and shortwave, a ferrite rod or 5 to 10 m of clear wire makes a big difference.",
    ])
    s += [Note("Listen only.", "This build only receives. Do not disclose private exchanges you hear.")]
    s += [Sp(3)] + NotesBox(4, "Personal notes (actual wiring, program used, stations received)")
    # ------------------------------------------------------------------ 56
    def gh(path):
        return f'<a href="https://{path}" color="#1A5FB4"><u>{path}</u></a>'
    import cm5 as _cm5
    s += _cm5.story()
    s += Fiche("diy15", 10, "DIY15", "ATS Mini (V4): Si4732 pocket receiver and its firmwares", "A ready-made ESP32-S3 receiver: what is inside, open firmwares and GitHub addresses", "partly checked")
    s += [H("What is inside"), Tab([
        ["Item", "Detail"],
        ["Microcontroller", "ESP32-S3-WROOM-1 module: Wi-Fi, Bluetooth, USB, PSRAM memory (OSPI or QSPI depending on the batch)"],
        ["Receiver", "Si4732-A10: FM, LW, MW, SW, with RDS; SSB uses a software patch"],
        ["Screen", "Color LCD driven by an ST7789 or a GC9307 depending on the batch"],
        ["Power", "Lithium battery, charged by a TP4056 chip, ME6217 regulator, battery measured on pin IO4"],
        ["Audio", "NS4160 or AD4150B amplifier, speaker and headphone jack"],
        ["Controls", "Rotary encoder with button, BOOT and RESET buttons (to be checked: some batches do not have them soldered)"],
    ], [1.5, 6.5])]
    s += [H("The firmwares and their GitHub addresses"), Tab([
        ["Firmware", "Address", "What it brings"],
        ["ATS Mini (esp32-si4732)", gh("github.com/esp32-si4732/ats-mini"), "Main community firmware (latest version: v2.45, checked on 1 November 2026), with documentation, Wi-Fi updates and web interface: esp32-si4732.github.io/ats-mini"],
        ["ATS_MINI by G8PTN", gh("github.com/G8PTN/ATS_MINI"), "The original alternative firmware, from which the previous one is derived"],
        ["ats-mini-pro (sirruf)", gh("github.com/sirruf/ats-mini-pro"), "LVGL interface, spectrum and waterfall, control over HTTP and Bluetooth, web interface on the radio"],
        ["ats-mini PU2QTF (fernandofatech)", gh("github.com/fernandofatech/ats-mini-pu2qtf"), "CW introduction, live NCDXF beacons, EiBi tools, USB control tool"],
        ["tinyradio (lsongdev)", gh("github.com/lsongdev/tinyradio"), "AM / FM / SSB receiver in C for ESP32, RDS, aviation band; ATS Mini and GeekNest V5A"],
        ["Fork 13HN2709", gh("github.com/13HN2709/ats-mini"), "Variant of the main firmware"],
    ], [1.6, 2.6, 3.8])]
    s += [Note("Before choosing.", "On each page, check the mention of the V4 board revision, the date of the latest release and the licence: these projects move fast and V4 support is not confirmed for all of them. The main firmware publishes the files to flash in the “Releases” tab of its repository.")]
    s += [H("Flashing safely")]
    s += Bul([
        "<b>Pick the right variant</b>: an OSPI or QSPI version depending on the PSRAM memory of your ESP32-S3 (the Settings → About page shows a non-zero PSRAM if the variant is right). The “lilygo-t-embed” variant is only for the Lilygo T-Embed: on another device, it can damage it.",
        "<b>Over Wi-Fi</b>: set the date and time, then Settings → Update FW, or the Update page of the web interface. An -ota.bin file can also be sent by hand, without Internet.",
        "<b>Over USB</b>: from Chrome or a browser that supports Web Serial (not Firefox or Safari), with the esptool-js tool; or with the Flash Download Tool on Windows (ESP32-S3 chip); or with esptool on the command line.",
        "<b>Files</b>: either four files (bootloader at 0x0, partitions at 0x8000, boot_app0 at 0xe000, firmware at 0x10000), or the merged file at 0x0, which always resets the settings. Do not forget boot_app0.bin if you flash the files separately.",
        "<b>Backup</b>: before flashing, back up the original firmware so you can go back (“backup” and “recovery” pages of the documentation). A failed flash can brick the board: the BOOT and RESET buttons are used to recover it.",
    ])
    s += [H("Key points for this guide")]
    s += Bul([
        "The ATS Mini is a receiver, not a transmitter: it joins sheet DIY13 as a DIY build, with no soldering.",
        "For HF listening with the UV-K1, the same Si4732 exists as an add-on module (sheet K06).",
        "A long wire antenna (5 to 10 m) greatly improves shortwave; a telescopic FM antenna is enough for the FM band.",
    ])

    # ------------------------------------------------------------------ 56
    s += [CondPageBreak(90 * mm)]
    s += [H("ATS Mini V4 in short"), Tab([
        ["Feature", "Value"],
        ["Radio chip", "Si4732 (Silicon Labs): FM, AM, shortwave, longwave, with digital signal processing"],
        ["Microcontroller", "ESP32-S3 family: screen, controls, Wi-Fi, firmware updates"],
        ["Stated coverage", "Longwave and mediumwave 150 to 1710 kHz; shortwave 1711 kHz to 30 MHz; FM 64 to 108 MHz"],
        ["Modes", "FM (with RDS), AM, LSB and USB (the SSB patch is loaded into the chip)"],
        ["Screen", "1.9 inch color IPS, adjustable brightness"],
        ["Battery and charging", "800 mAh rechargeable lithium, USB-C charging"],
        ["Case", "V4: aluminum alloy with shielded compartments (the V3 is also aluminum)"],
        ["New in V4", "Redesigned board (filtered power, analog separated from digital), better headphone amp, headphone cable usable as an FM antenna; built-in CW and RTTY decoding depending on the firmware"],
        ["Versions V4, V4a, V4b", "The V4 and V4a had a “theremin” effect in SSB, fixed on the V4b, which also reduces noise from the headphone cable"],
    ], [1.8, 5.2]),
          P("Source: vu3dxr.in article on the evolution of the ATS Mini from V1 to V4; check the exact specifications with your seller.", st_cap), Sp(3)]
    s += [H("Other firmwares and related projects"), Tab([
        ["Firmware", "Author", "GitHub address", "Strengths"],
        ["ats-mini (community fork)", "Sunnygold (hardware); Max Arnold R9UCL (organization)", "github.com/esp32-si4732/ats-mini", "The most active: Wi-Fi, NTP time, improved RDS, many features taken from other projects. Releases page and documentation from this address"],
        ["Original hardware and source", "esp32-si4732", "github.com/esp32-si4732/esp32-si4732-oshwhub", "Original diagrams and sources of the open hardware"],
        ["ATS_MINI (G8PTN)", "Dave, G8PTN", "github.com/G8PTN/ATS_MINI", "More intuitive interface (click and double-click), more logical menus and tuning; files in the FIRMWARE folder"],
        ["ats20_ats_ex", "Nikita, Goshante", "github.com/goshante/ats20_ats_ex", "Precise SSB tuning, BFO built into the frequency, plain interface. Originally written for the ATS-20"],
        ["SI4735 (ESP32 OLED example)", "Ralph Xavier", "github.com/ralphxavier/SI4735", "Code base to drive a Si4732 with an ESP32: a starting point, not a complete firmware"],
        ["SI4735 library", "Ricardo Caratti, PU2CLR", "github.com/pu2clr/SI4735", "The library used by almost all firmwares and by sheet DIY13"],
        ["pocketSI4735DualCoreDecoder", "H.J. Berndt", "hjberndt.de/dvb/pocketSI4735DualCoreDecoder.html", "Not on GitHub: download page. Station list, signal plot, RDS; RTTY and CW decoders"],
    ], [1.5, 1.5, 2.2, 2.8]),
          P("Addresses checked online while writing; add the https:// prefix to open them.", st_cap), Sp(3)]
    s += [H("Updating the firmware")]
    s += Bul([
        "Get the file of the latest version from the Releases page of the chosen project, checking that it matches your board (V3 or V4).",
        "The update is done over USB-C from a computer, or over Wi-Fi with the firmwares that offer it (see above); the projects describe the procedure in their documentation. Keep the original configuration if the project offers it.",
        "Changing firmware is like tuning a radio: try it, and go back to the previous one if the interface does not suit you.",
    ])
    s += [Note("Why here, with the radios to build?",
               "It is the same chip as sheet DIY13, but already assembled, shielded and powered: a good starting point to listen to shortwave and SSB, and to understand what a Si4732 module can do before modifying a UV-K1 (sheet K06). For SSB and shortwave, a good antenna matters more than the firmware (sheet 1).")]
    return s
