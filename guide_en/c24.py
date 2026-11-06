# -*- coding: utf-8 -*-
"""Chapter 9: UV-K1 hardware sheets (controls, multiboot, firmwares, chips)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("k01", 9, "K01", "UV-K1 external controls", 'Front, sides and top: what each label does', "manufacturer's diagram")
    s += [Sp(1),
          Img("uvk1_exterieur.png", width=FW * 0.8, max_h=92 * mm, caption="Front, sides and top of the UV-K1 (manufacturer's diagram, English labels)."),
          Tab([
        ["Label (English)", "Role"],
        ["Indicator", "LED: red when transmitting, green when receiving, blue while charging and off when the battery is full."],
        ["Power / Volume Switch", "Top knob: turned right it switches the radio on and raises the volume; turned left it lowers the volume, then switches off."],
        ["Jacklight", "Built-in flashlight, above the screen."],
        ["MENU / Confirm, arrows, EXIT", "Menu navigation. The left and right arrows act as NAV in overlay apps. EXIT quits."],
        ["Keypad", "Number keypad: secondary functions depend on the firmware (sheet K09)."],
        ["PTT, Side Key 1, Side Key 2", "Transmit, and two programmable side keys."],
        ["MIC / SP jack", "Headphone and mic socket (accessories and decoding adapters)."],
        ["USB-C", "Charging and link to the computer or smartphone."],
    ], [2.4, 5.6]), Sp(3)]
    s += Fiche("k02", 9, "K02", 'Multiboot (F4HWN): several firmwares in the same radio', 'Since F4HWN v6: slots, flash memory, switching firmware', 'online docs')
    s += [Sp(1),
          Note("Since F4HWN version 6.", "The external flash memory keeps a “Main” backup (the first firmware installed) and <b>four slots</b> for other firmwares or editions, each with its own configuration bank. Each image is checked before it is restored. "
               "You switch firmware without a computer: radio off, hold <b>MENU</b> while switching on, release when the multiboot screen appears, <b>UP / DOWN</b> to choose, <b>MENU</b> to restore, <b>EXIT</b> to leave without changing anything. "
               "<b>Never cut the power during a restore</b>: the internal flash would be left half-written. A common layout: Main = a safe Fusion, one Fusion slot for everyday use, Transfer for programming, FieldOps for fox hunts, Labs for testing (sheet K11)."), Sp(2),
          Img("multiboot_map.png", width=FW * 0.85, max_h=48 * mm, caption="Memory layout: the external flash keeps Main and 4 slots, each with its configuration bank; choosing one copies an image into the internal flash."), Sp(3)]
    s += Fiche("k03", 9, "K03", 'The firmwares in this guide: choose, flash, back up', 'Fusion, Labs, FieldOps, Transfer, GOGUFW, Apex, Sonic, Falcon, and how to install them', 'checked online')
    s += [H("The firmwares in this guide"), Tab([
        ["Firmware", "What it is", "Key points", "Checked"],
        ["Fusion (F4HWN)<br/>sheet K09", "Reference edition of the project by Armel (F4HWN) and muzkr for UV-K1 and UV-K5 V3. Version 6.3.0; V7 in preparation (64 app slots, API 4).",
         "UV Studio (flash, calibration, Live Viewer), CHIRP driver shipped with each version, spectrum, APRS. Hidden menu 76/77 SetNav: set UP/DOWN or LEFT/RIGHT depending on the model.", "Online"],
        ["Labs<br/>sheet K11", "Experimental edition of F4HWN with apps installed as “overlays”.",
         "Apps installed with UV Studio, launched with F + 7: full list of apps: sheets K17 to K21b (ATIS RX, Sig Finder, APRS, SSTV, radiosondes...). An app is compiled for one specific firmware version.", "Guide"],
                ["FieldOps<br/>sheet K09", "F4HWN edition based on Fusion, for field use.",
         "Adds RescueOps, Fox Hunt (receiver) and Beacon (Morse beacon): fox hunts, SOTA / POTA, emergency communications. Fits in a multiboot slot.", "Online"],
        ["Transfer<br/>sheet K09", "F4HWN edition based on Fusion, for cloning radios.",
         "Adds AirCopy (bank transfer over the air), Beam (single channel transfer), cable cloning and full flash copy. Useful for a club.", "Online"],
["GOGUFW<br/>sheet K14", "Fork of F4HWN 6.3.0 (with part of F4HWN 7.0), stable version 3.6.0. UV-K1 and UV-K5 V3 only.",
         "Messenger: FSK text messages between GOGUFW radios. Also HEARD, Range Check, CALLTX and spectrum up to 2048 samples. 48 app slots, API 4. Dedicated CHIRP module, “multiboot” image.", "Online"],
        ["Apex (NR7Y CW)<br/>sheet K15", "CW (Morse) firmware by NR7Y, based on Fusion (F4HWN). UV-K1 and UV-K5 V3, version 1.4. The project docs call it “NR7Y CW Firmware”.",
         "Automatic iambic keyer (modes A, B, Ultimatic, Bug), paddle on PTT / Side1 or external, stored macros, Code Practice mode, RIT / XIT, CW decoding on screen. Long 0: FM, AM, USB, CW; long 5: practice oscillator; long 7: break-in.", "Online docs"],
        ["Sonic (Robby69400)<br/>sheet K13", "Fork of F4HWN with code from NTOIVOLA, egzumer and Dual Tachyon. Sonic 1K and 4K versions. UV-K1 (USB-C) and RS232 versions. Version V75. Repository: github.com/Robby69400/Sonic.",
         "Spectrum at ~300 channels/s with 50 scan lists and 50 custom bands (CHIRP), ULTRA WATCH ~600 channels/s, history of 200 detections, close call, no hidden menu. No apps; logo and calibration to be handled with F4HWN.", "Manual"],
        ["Falcon<br/>sheet K12", "Falcon 4K v3.1.1 (derived from Sonic, compatible with F4HWN v7 and UV Studio). UV-K5 V3 and UV-K1. Repository github.com/P-E-lab/Falcon-firmware-UV-K1-K5v3, Apache 2.0.",
         "Spectrum and Sentinel (LIST, BAND, RANGE), history of 200 detections, RX / TX log of 512 entries, Full Watch monitoring (4 priority channels) or multi-list, discreet Falcon mode, VOX, FM radio. Automatic one-file install.", "Guide 3.0.0"],
    ], [1.3, 2.4, 4, 0.8])]
    s += [H("Flashing and backing up")]
    s += Bul([
        "<b>UV Studio</b> (armel.github.io/uvstudio, version 2.5.0, sheet 7), in Chrome, Edge, Brave, Opera or Firefox 151 and later, on a computer: DFU-mode flashing, calibration backup, Live Viewer (the radio's screen on the computer), Apps page for apps.",
        "<b>Back up the calibration right after the first flash.</b> It is unique to your radio and must be restored before going back to the original firmware.",
        "<b>CHIRP</b> (sheet 6): use the driver shipped with the flashed version (GOGUFW driver for GOGUFW). A driver from another version reads the settings wrongly.",
        "<b>quansheng_toolkit</b> (free, Apache 2.0): reads and writes channels, calibration and DFU flashing with a list of compatible firmwares.",
        "The wrong firmware can make the radio unusable. Each firmware targets specific models: read its sheet before flashing.",
    ])
    s += [H("After a failed flash: back to DFU mode"),
          P("If the radio no longer starts (black screen, frozen logo) after an interrupted flash or a wrong file, it can usually be recovered: the boot program (bootloader) stays intact.")]
    s += Bul([
        "<b>1.</b> Charge the battery (more than half), use a USB cable that carries data and plug it straight into the computer, without a hub.",
        "<b>2.</b> Switch the radio off. Hold the <b>PTT</b> key down, then switch the radio on without releasing it: the screen stays black and the light comes on or blinks (procedure for the UV-K5 V3 and UV-K1 according to UV Studio: check its help screen for your model).",
        "<b>3.</b> Open UV Studio in Chrome or Edge, choose DFU-mode flashing, connect the radio and select a firmware <b>made for your model</b> (preferably Fusion, the reference).",
        "<b>4.</b> Wait until it finishes without touching anything or unplugging the cable. The radio restarts by itself.",
        "<b>5.</b> If the flash fails again: change the cable, USB port, browser or computer. Then restore the saved calibration (if it was lost) and the CHIRP channel file.",
        "<b>6.</b> If the radio does not enter DFU mode at all, the bootloader may be damaged: this is rare and you then need an SWD programmer (ask a club or the project forums for help).",
    ])
    s += Fiche("k04", 9, "K04", "UV-K1 internals and the BK4829 radio chip", "What is inside the radio, then the block diagram of the VHF/UHF chip", 'published values')
    s += [H("What is inside"), Tab([
        ["Part", "Role"],
        ["PY32F071 microcontroller (Puya, ARM Cortex-M0+ core)", "Runs the firmware: screen, keypad, memories, talking to the radio chips, apps. This is what you reflash (UV Studio, CHIRP for settings)."],
        ["BK4829 radio chip (Beken)", "VHF/UHF core: frequency synthesizer, FM and AM demodulation, CTCSS / DCS tones, DTMF, RSSI. The microcontroller drives it over a serial bus; the receive range depends on the firmware."],
        ["BK1080 FM chip (Beken)", "FM broadcast receiver (65 to 108 MHz, stereo) controlled by the microcontroller: the firmware's FM radio. Replaced by the Si4732 if you fit the module (sheet K06)."],
        ["Si4732-A10 receiver (Silicon Labs), optional", "Module added by modifying the radio (factory-fitted on the future UV-K10 Pro). FM, AM, shortwave and longwave receiver with built-in digital signal processing (DSP) and RDS. It is what gives HF, with the SSB patch of compatible firmwares."],
        ["1.44 inch screen", "Monochrome or color display depending on the version; the firmware draws spectrum, waterfall and apps on it."],
        ["External flash memory", "Configuration, calibration, logo, logs and overlay apps (see the Flash Map app, sheet K20)."],
        ["Power", "1400 mAh lithium battery supplied, a 2500 mAh pack exists as an option. USB-C port: charging, programming, KISS and CW depending on the firmware."],
        ["Published measurements", "DARC test (OV 38): about 4.0 to 4.8 W at high power on 145 and 435 MHz, claimed sensitivity about 0.07 µV for 12 dB SINAD (unusual for a handheld, often 0.15 to 0.2 µV: to be checked), narrow band 12.5 kHz."],
    ], [2.6, 5.4]), Sp(3)]
    s += [H("The BK4829 radio chip: block diagram"),
          Img("bk4829_officiel.png", width=FW, max_h=66 * mm, caption="Block diagram of the BK4829 chip (Beken): transmitter at the top, receiver at the bottom, SPI interface to the microcontroller (English labels)."),
          Tab([
        ["Block (English)", "What it does"],
        ["Receiver: mixers, 2 ADC, Filter / Demod / RSSI", "The amplified signal is shifted into two paths (I and Q), digitized, filtered and demodulated (FM, AM); the received level (RSSI) feeds the squelch and the spectrum analyzer."],
        ["De-Emphasis, De-Scrambling, Expander, DAC", "Audio processing: de-emphasis, descrambling (spectrum inversion), dynamic expansion, then conversion to analog sound for the amplifier."],
        ["CTCSS, CDCSS, SELCALL, DTMF, FSK Demod.", "Detects sub-tones, keypad signalling (DTMF), selective calling and FSK data: this is the basis of selective listening and of several apps."],
        ["Squelch", "Mutes the sound while no useful signal is received."],
        ["Transmitter: AGC, ADC, Compress, Emphasis, Scrambling", "The mic is amplified, digitized, compressed, pre-emphasized and possibly scrambled before modulation. A voice detector (VOX) can trigger transmitting."],
        ["MUX, PLL Modulator, amplifier", "Mixes voice and tones (CTCSS, CDCSS, SELCALL, DTMF, FSK), then modulates the carrier produced by the PLL; the power stage follows."],
        ["PLL, 26 MHz crystal", "Frequency synthesizer: makes the receive and transmit frequency set by the firmware."],
        ["SPI, MCU", "The microcontroller reads and writes the chip's registers over a serial link."],
    ], [2.6, 5.4]), Sp(3)]
    s += Fiche("k05", 9, "K05", 'Beken BK1080 FM chip', 'The FM broadcast receiver: block diagram and role of each block', 'diagram supplied')
    s += [Sp(1),
          Note("For FM broadcast radio.", "The firmware's FM broadcast radio (88 to 108 MHz) is received by a <b>dedicated FM chip</b>, separate from the BK4829. The diagram below shows it: 65 to 108 MHz stereo FM receiver, Low-IF architecture, controlled over a serial bus. "
               "The original UV-K5 uses the BK1080 for this; check the part number on your own UV-K1. When you fit the Si4732 module (sheet K06), this is the part you desolder."),
          Sp(2),
          Img("bk1080_schema.png", width=FW * 0.9, max_h=96 * mm, caption="Block diagram of the Beken BK1080 (65 to 108 MHz FM receiver), as supplied."),
          Tab([
        ["Block", "What it does"],
        ["LNA, AGC, PGA", "Low-noise amplifier, gain control and programmable amplifier: adjust the level of the signal picked up by the FM antenna (FMIN and FMIP inputs)."],
        ["IF receiver (Low-IF), PLL / DPLL", "Shifts the signal to a low intermediate frequency; the digital PLL makes the tuning frequency from a 32.768 kHz crystal."],
        ["Digital FM demodulator, stereo decoder", "Recovers the sound and splits the left and right channels."],
        ["Left / right DAC, LOUT and ROUT", "Analog audio outputs to the radio's amplifier."],
        ["Internal microcontroller, serial interface, GPIO", "Handles the settings; controlled over I²C or a 3-wire link (SCLK, SDIO, SEN); three GPIO pins. Supply from 1.8 to 3.6 V."],
    ], [2.6, 5.4]), Sp(3)]
    import cmodsi as _cmodsi
    s += _cmodsi.k06()
    s += Fiche("k07", 9, "K07", 'Which tool for which sheet', "Choosing between the UV-K1 / UV-K5 V3 and the SDR dongle, and sharing the roles", 'guide')
    s += [H("Which tool for which sheet"), Tab([
        ["I want to...", "UV-K1 (firmware)", "SDR dongle (software)", "Sheet"],
        ["Listen to aircraft, marine, ham, PMR", "Direct: AM/FM depending on the band, low squelch, memories", "Optional: wide spectrum with SDR++ or GQRX", "2, 9, 11, 12"],
        ["See aircraft and their messages", "Voice; ACARS messages with the ACARS RX app (sheet K18)", "readsb or dump1090 (ADS-B), acarsdec (ACARS), dumpvdl2", "13, 14"],
        ["Track ships", "ATIS RX (Labs) for inland waterways", "AIS-catcher or rtl_ais, OpenCPN", "16"],
        ["Track weather balloons", "Sonde M10, M20, RS41 apps (sheet K21) and GeoNav (sheet K20)", "radiosonde_auto_rx, SondeHub", "18"],
        ["Read wireless sensors", "Burst detection only", "rtl_433", "19"],
        ["Find a beacon or a source", "Sig Finder (Labs), AM on 121.5 or 243 MHz", "Decoding the 406 MHz frame with dec406", "25, 36"],
        ["Identify a tone signal", "SigID (sheet 35), then decoding on a smartphone", "SDR + waterfall to see its shape", "5, 35"],
        ["Decode FT8, RTTY, SSTV, fax, APRS", "Si4732 in USB, audio to PC or smartphone", "Decoder on the computer (fldigi, WSJT-X, Direwolf)", "26 to 32"],
        ["Write to another radio without Internet", "GOGUFW Messenger, between GOGUFW radios", "Not applicable", "K14"],
    ], [2.2, 2.6, 2.6, 0.8])]
    s += [H("Sharing the roles")]
    s += Bul([
        "The radio picks up, filters and delivers the signal or the audio. With the Labs apps (sheets K17 to K21b), it also decodes AIS, ACARS, APRS, POCSAG, SSTV and several radiosondes; it does not decode FT8 or ADS-B (1090 MHz, outside its range).",
        "The SDR dongle digitizes a wide band and decodes, but has no handy squelch and no battery: it stays at home or in the bag with a computer.",
        "UV Studio's Live Viewer mirrors the radio's screen on the computer: handy to capture a Sig Finder reading.",
    ])
    s += [Sp(4), Note("Good to know.", "GOGUFW Messenger messages are transmissions: they require a callsign or an authorized use on the chosen frequency. "
                      "Information on Fusion and GOGUFW checked online; Sonic from its manual; Falcon from its user guide; Labs apps taken from the guide. Apex from the online NR7Y CW docs.")]

    # ------------------------------------------------------------------ SHEET 5
    return s
