# -*- coding: utf-8 -*-
"""CHIRP sheet (chapter 1): channels, firmware, flashing, developer mode."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("6", 0, "6", "CHIRP: programming the radio's channels", "Channel file, firmware, flashing: do not mix them up; developer mode and Python drivers", "from memory, to be checked")
    s += [Note("In short.",
               "<b>CHIRP</b> is free, open-source software that writes the radio's <b>channels</b> (frequencies, names, tones) and its <b>settings</b>. "
               "It does <b>not</b> replace the firmware: changing the radio's program is <b>flashing</b>, done with another tool (UV Studio, sheet K03). "
               "A channel file is a list; a firmware is the program that reads it.")]
    s += [Sp(3), H("Three things not to mix up"),
          Img("chirp_schema.png", width=FW * 0.92, max_h=84 * mm, caption="Two separate paths: channels go through CHIRP, the radio's program through UV Studio. The calibration belongs to each individual radio."),
          Tab([
        ["", "Channel file", "Firmware", "Calibration"],
        ["What it is", "The list of programmed stations: frequency, name, mode, tones, power, settings", "The microcontroller's program: menus, spectrum, apps, functions", "Factory settings of the radio section, unique to each unit"],
        ["File", "<b>.img</b> (radio image) or <b>.csv</b> (readable list)", "<b>.bin</b> (depends on the project)", "Backup made with UV Studio"],
        ["Tool", "CHIRP (this sheet)", "UV Studio, DFU mode (sheet K03)", "UV Studio"],
        ["Risk", "Low: you rewrite the channels and can restore everything", "Real: a wrong file can make the radio unusable", "A calibration from another radio degrades reception and transmitting"],
        ["When", "When you change stations or settings", "To change firmware or version", "Before any flashing"],
    ], [1.0, 2.6, 2.4, 2.0]), Sp(2)]
    s += [Note("Simple rule.", "After flashing, channels from another firmware may be incompatible: <b>write them with the CHIRP driver of the installed firmware</b>, not with another one. An .img image only makes sense with the driver that produced it.")]
    s += [H("Programming channels step by step")]
    s += Bul([
        "<b>1. Read the radio first</b>: Radio → Download from radio (model and port), then <b>save the image</b> (.img) before any change. This is your backup.",
        "<b>2. Edit</b>: one row per channel (number, name, frequency, offset, tones, mode, power). You can copy-paste from a spreadsheet or import a .csv.",
        "<b>3. Write</b>: Radio → Upload to radio. Keep the radio on and the cable in place until the end.",
        "<b>4. Check</b> on the radio; if it behaves strangely, restore the saved image.",
        "<b>Cable and port</b>: the UV-K1 and UV-K5 V3 connect over USB-C with a data cable (not a charge-only cable), or with a dual-jack programming cable (Kenwood type) on the mic / speaker socket. On Windows, check the COM port; on Linux, your user must belong to the “dialout” group (depends on the distribution).",
        "<b>“Wrong model” or “clone” error</b>: almost always a driver that does not match the installed firmware (see the next part).",
    ])
    s += [CondPageBreak(75 * mm), H(".csv file: a list to share"), P("A channel .csv opens in a spreadsheet. Usual CHIRP columns (from memory):"), Tab([
        ["Column", "Meaning", "Example"],
        ["Location", "Channel number in the radio", "1"],
        ["Name", "Displayed name (limited length)", "ISS"],
        ["Frequency", "Frequency in MHz", "145.800000"],
        ["Duplex, Offset", "Direction and value of the offset (repeaters)", "-, 0.600000"],
        ["Tone, rToneFreq, cToneFreq, DtcsCode", "Sub-tone mode and CTCSS frequency or DCS code", "Tone, 88.5"],
        ["Mode, Tstep, Skip, Power", "Modulation (FM, AM, NFM), step, skip when scanning, power", "FM, 12.5, , Low"],
    ], [2.6, 3.2, 2.2]),
          P("In the file, numbers use a <b>decimal point</b> (145.800000): the comma separates the columns.", st_cap),
          P("A .csv file can be shared and read on any computer; an .img only opens with CHIRP and the right driver. Listening is free: never write into the radio a frequency where you are not allowed to transmit (sheet R01).", st_cap), Sp(2)]

    s += [CondPageBreak(60 * mm), H("Drivers: why a firmware has its own")]
    s += [P("CHIRP knows the memory layout of each radio through a <b>driver</b> (a Python file). But a modified firmware, such as Fusion or GOGUFW, <b>adds or moves settings</b> in memory: the standard driver does not see them or reads them wrongly. "
            "So the projects ship <b>their own driver</b> with each version (sheets K03, K09, K14): take the one from the archive of the firmware you flashed, not an old one.")]
    s += [H("Developer mode and loading a Python driver")]
    s += [Note("Read first.", "A loaded driver is a <b>Python program run on your computer</b>. Only load files from the firmware's official repository (sheet K03). An unknown file can do anything on your machine.")]
    s += Bul([
        "<b>1. CHIRP version</b>: use a recent version. Drivers for recent firmwares load in the current CHIRP version (“chirp-next”, written in Python 3). Check on the firmware's page which one is expected.",
        "<b>2. Get the driver</b>: a .py file in the archive of the firmware version (for example the one from F4HWN, from GOGUFW, or the “chirp” folder of the Falcon archive), saved on your computer.",
        "<b>3. Turn on developer mode</b>: Help menu, “Developer Mode” (from memory); a new menu appears after you confirm, and CHIRP may ask for a restart.",
        "<b>4. Load the module</b>: File → “Load Module”, choose the .py file and confirm the security warning.",
        "<b>5. Choose the radio</b>: in the model list, a new model matching the driver appears; select it, then download from the radio. Loading must be redone at each start (to be checked depending on the version).",
    ])
    s += [H("What developer mode adds")]
    s += Bul([
        "<b>Load a module</b> (the .py driver): the most useful for our radios.",
        "<b>Analysis tools</b> for raw memory (hex view, comparing two images): handy to understand what a firmware changes, useless for everyday use.",
        "<b>More detailed log and diagnostic messages</b> when a read error occurs.",
    ])
    s += [H("When it does not work"), Tab([
        ["Symptom", "Likely cause", "What to do"],
        ["Radio not detected", "Wrong cable or port, radio off", "Other cable, other port, radio on; check the COM port or the dialout group"],
        ["Error when reading, or “clone” error", "Driver that does not match the firmware", "Load the driver shipped with the flashed version"],
        ["Odd names or settings", "Image written with another driver", "Restore the saved image with the right driver"],
        ["Your firmware's model is missing", "Module not loaded", "Developer mode, then Load Module, to redo at each start"],
        ["Radio no longer starts after flashing", "Interrupted flashing or wrong file", "Reflash with UV Studio in DFU mode (sheet K03)"],
    ], [2.2, 2.8, 3.0])]
    s += [Sp(3)] + NotesBox(4, "Personal notes (CHIRP version, drivers used, image backups)")
    return s
