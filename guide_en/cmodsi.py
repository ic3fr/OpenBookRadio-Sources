# -*- coding: utf-8 -*-
"""Sheet K06: Si4732 receiver, the IOTCU modification board step by step.
Sources: IOTCU tutorial “V1.2B: installing the Bluetooth and shortwave board” (supplied by the author, translated),
k1.iotcu.cn site, Si4732 datasheet (Silicon Labs)."""
from lib import *
from reportlab.platypus import CondPageBreak


def k06():
    s = []
    s += Fiche("k06", 9, "K06", "Si4732 receiver: the modification", "The IOTCU board step by step: desolder the BK1080, solder the board, test, fit the shortwave antenna", "IOTCU tutorial, translated")
    s += [Note("What it changes.",
               "The Si4732-A10 (Silicon Labs) <b>is not in the original UV-K1</b>. A modification board, such as the IOTCU one (K1WEB site), fits it <b>in place of the BK1080 FM chip</b> (sheet K05): "
               "the radio then receives longwave, mediumwave and shortwave from 0.15 to 30 MHz in AM and SSB, and FM from 65 to 108 MHz, with a <b>separate antenna</b> for shortwave. "
               "The board adds a preamplifier (claimed sensitivity better than 0.16 µV, i.e. −123 dBm), an audio amplifier, three filters, a temperature-compensated crystal, protections and, depending on the version, a Bluetooth module (sheet K23). "
               "You need IOTCU's F4HWN Si4732 firmware (sheet K16). The upcoming <b>UV-K10 Pro</b> is expected to have a Si4732 without any modification.")]
    s += [Note("Before you start.",
               "This is a <b>fine soldering</b> job: you need a soldering iron, ideally a hot-air station, fine tweezers, a drill and patience. A mistake can damage the radio for good. "
               "Remove the battery, work on a clean, well-lit table, and <b>flash the Si4732 firmware first</b> (without it, you cannot test). "
               "Photos of each step are in the IOTCU tutorial (k1.iotcu.cn): keep it open next to this sheet.")]

    s += [Sp(3), H("Which version?")]
    s += [Tab([
        ["Radio board (marking)", "IOTCU board", "Points to solder"],
        ["B, old: K1-V8.0 and earlier", "all", "10: the 8 of the BK1080, key detection (on the round pad above), squelch detection (on the bottom of the resistor above), plus an audio bridge"],
        ["A, new: K1-V9.0 and later", "V1.2B", "12: the 8 of the BK1080, a key detection wire, the audio input (on the right-hand pads of the two removed resistors), squelch detection"],
        ["A, new: K1-V9.0 and later", "V2.0B (Bluetooth SPP)", "15: the 8 of the BK1080, a PTT detection wire, a data output wire, the audio input, squelch detection, a ground"],
    ], [2.3, 1.6, 4.1])]
    s += [P("The radio board's version number can be read after taking it apart; the IOTCU board's is printed on it.", st_cap)]

    s += [CondPageBreak(70 * mm), H("The steps")]
    s += Bul([
        "<b>1. Take it apart.</b> Remove the volume knob (a small flat screwdriver helps), the screws on the back, then open the case from the rear with a pry tool. "
        "Take the chassis out gently: <b>the keypad ribbon cable is fragile</b>, first lift the latch of its connector, then pull it out without forcing. Keep the plastic cover of the headphone jack.",
        "<b>2. Move the screen aside.</b> Unclip it by the tab at the bottom left with a flat screwdriver, without pulling on its ribbon cable.",
        "<b>3. Desolder the BK1080.</b> With hot air (about 350 °C), heat the pins in a circular motion then lift the chip with tweezers; or with the iron, flooding both rows of pins with solder and moving the tip quickly. Do not heat too long: the pads come off.",
        "<b>4. Prepare (board A).</b> Remove the two indicated audio resistors with the iron, <b>without touching the vertical capacitor just below</b> (or there will be no more sound).",
        "<b>5. Insulate the Bluetooth antenna.</b> Slide an insulating spacer of at least 1 mm (adhesive foam, electrical tape) under the Bluetooth antenna area of the board: too close to the radio board, the Bluetooth signal collapses. "
        "On V1.2B, also stick the Bluetooth chip down with double-sided tape; on V2.0B, hold it against the board with tape, <b>no double-sided tape</b>.",
        "<b>6. Solder the board.</b> Line it up with the BK1080 pads and solder all the points in the table; keep wires as short as possible (RF noise gets in through them). "
        "On board B, check that the rightmost pad of the volume knob does not touch the ground above: otherwise there is no more sound, neither on the speaker nor over Bluetooth.",
    ])
    s += [CondPageBreak(60 * mm), H("Test before closing")]
    s += Bul([
        "Check every joint with a magnifier: no dry joint, no bridge, no short circuit.",
        "Put the battery and the ribbon cable back, case open, and power on. <b>F + 0</b> opens the Si4732 radio.",
        "<b>FM</b>: tune a local station (5, the frequency, M), then touch the center pin of the VHF/UHF antenna socket with metal tweezers: the crackle should change.",
        "<b>AM</b> (key 0): touch the center pin of the board's small IPEX socket (shortwave antenna) with the tweezers: a crackle should appear.",
        "If either test stays silent, <b>stop</b>: take sharp photos of the joints and find the mistake before going further. If the radio says the Si4732 could not load, switch off and on again; if it stays silent, check the radio model chosen in the hidden menu (sheet K16).",
    ])
    s += [H("Fitting the shortwave antenna")]
    s += Bul([
        "Drill a <b>6.5 mm</b> hole in the top of the case, behind the flashlight, for an SMA socket (the toothed washer helps to center it).",
        "Do a trial fit: on the UV-K1, you often need to file down the metal base of the SMA socket; on the UV-K18, sometimes the toothed washer.",
        "Run the socket's cable through the large square opening at the top of the chassis, bring it out under the K headphone jack (tweezers help), bring it in front of the board and clip it onto the IPEX socket. Tape it down flat, without getting in the way of the screen or touching components.",
        "Put the screen back (all tabs clipped in) and redo the AM test, this time touching the pin of the SMA socket.",
    ])
    s += [H("Reassembling")]
    s += Bul([
        "Place the chassis sideways against the case, fit the SMA socket with its washer, its tab and its nut.",
        "Put the headphone jack cover back, engage the top of the chassis, then, with the case half open, <b>reconnect the keypad ribbon cable and close its latch</b>: this is the most common thing people forget.",
        "Close, screw back, and redo both tests (FM through the VHF/UHF socket, AM through the SMA socket): if they pass, the modification is a success.",
    ])
    s += [Note("Before transmitting.", "<b>Remove the shortwave antenna or fold it</b> away from the VHF/UHF antenna: standing next to it, it upsets the SWR, and the reflected power can burn out the transmit stage.")]
    s += [CondPageBreak(40 * mm), H("Going further")]
    s += Bul([
        "<b>Better sound</b>: the tutorial suggests soldering a 1 nF capacitor (0603 package, marked 102) in parallel with the resistor it shows.",
        "<b>Regular ticking on shortwave</b>: this is internal noise (microcontroller traffic, screen). Key 4: display frozen; long #: screen off, only the board is working. "
        "Optionally, a shield (copper or aluminum foil) above the board's preamplifier, <b>connected to ground</b>.",
        "<b>Bluetooth</b>: switch it off when you are not using it, it adds a whistle and noise on the Si4732 (sheet K23).",
        "<b>Antenna</b>: a telescopic antenna on SMA is enough for broadcast stations; for ham SSB, a long wire outdoors does much better (chapter 10 of the book, sheets DIY01 to DIY10).",
    ])
    s += [Sp(3),
          H("The Si4732: chip diagram"),
          Img("si4732_diagram.png", width=FW * 0.5, max_h=46 * mm, caption="Block diagram of the Si4732-A10 (Silicon Labs): from the antenna to the digital or analog audio signal."),
          Tab([
        ["Block", "What it does"],
        ["FM / SW and AM / LW inputs", "Two antenna inputs: one for FM and shortwave, one for mediumwave and longwave."],
        ["LNA and AGC", "Low-noise amplifier and automatic gain control: it prevents overload on strong signals."],
        ["Mixers, multiplexer, ADC", "The signal is shifted to a low intermediate frequency, then digitized."],
        ["DSP", "Filtering, demodulation (FM, AM, SSB with the patch), RDS, bandwidth setting: everything is done by computation."],
        ["DAC, ROUT / LOUT outputs", "Analog stereo audio output to the radio's amplifier. A digital output (DOUT, DFS) also exists."],
        ["AFC, RCLK clock", "Automatic frequency correction and reference clock supplied to the chip."],
        ["SEN, SCLK, SDIO, RST control", "Microcontroller control bus and reset. The firmware sends frequency, mode and volume here."],
        ["LDO, VDD supply 2.7 to 3.6 V", "Internal regulator: the chip is happy with a 3 V supply."],
    ], [2.6, 5.4]),
          P("Usual ranges of the Si473x family (datasheet, from memory, to be confirmed): FM 64 to 108 MHz, longwave 153 to 279 kHz, mediumwave 520 to 1710 kHz, shortwave 2.3 to 26.1 MHz. Firmwares and modifications can extend the listening range.", st_cap), Sp(3)]
    return s
