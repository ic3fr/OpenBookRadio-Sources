# -*- coding: utf-8 -*-
"""Sheet DIY20: programming cable for UV-K1 / UV-K5 V3 (USB-C data cable, or Kenwood-type dual plug with a 3.3 V USB-serial module).
Original text and diagram (gen/gen_cable_prog.py). Pinout from the cable guides of miklor.com and CHIRP (Baofeng / Kenwood-type cables, same socket on the Quansheng radios)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("diy20", 10, "DIY20", "Programming cable for UV-K1 and UV-K5 V3",
               "The USB-C cable that works, and a dual-plug cable to build with a USB-serial module",
               "pinout partly checked, to be measured")
    s += [Note("In short.",
               "The UV-K1 and the UV-K5 V3 are programmed first through their <b>USB-C socket</b>: all you need is a USB-C cable that carries <b>data</b>. "
               "The <b>dual-plug</b> cable (Kenwood type, in the mic / speaker socket) is plan B: damaged USB-C socket, software that only talks to a serial port, or no USB-C cable at hand. "
               "You build it with a small USB-serial module set to <b>3.3 V</b>, two jack plugs and three wires.")]
    s += [H("Plan A: the right USB-C cable")]
    s += Bul([
        "Many USB-C cables supplied with devices only <b>charge</b>: they have no data wires. With them, the computer sees nothing.",
        "<b>The test</b>: plug in the radio, switched on normally. On Windows, a new COM port appears in Device Manager; on Linux, a /dev/ttyACM0 (command <i>ls /dev/ttyACM*</i>). UV Studio (sheet 7) then offers the port. Nothing shows up: change the cable.",
        "Keep a short, good-quality cable, and a spare in the offline kit (sheet 7 bis). Mark it (colored tape) so you do not mix it up with a charging cable.",
        "Flashing the firmware with UV Studio goes through USB-C, in DFU mode (sheet 7). The dual-plug cable is mainly for programming channels with CHIRP.",
    ])
    s += [CondPageBreak(95 * mm), H("Plan B: the dual-plug cable to build")]
    s += [Img("cable_prog.png", width=FW, max_h=85 * mm,
              caption="Diagram drawn for this guide. Only three contacts are used: the sleeve of the 3.5 mm plug, the ring and the sleeve of the 2.5 mm plug.")]
    s += [Tab([
        ["USB-serial module", "Plug", "Contact", "Role"],
        ["TXD (module output)", "3.5 mm", "sleeve", "data sent to the radio"],
        ["RXD (module input)", "2.5 mm", "ring", "data sent by the radio"],
        ["GND", "2.5 mm", "sleeve", "ground"],
        ["VCC, 3V3, DTR, RTS…", "–", "–", "nothing: leave them free"],
        ["–", "3.5 mm", "tip and ring", "nothing: do not connect them to any wire"],
        ["–", "2.5 mm", "tip", "nothing"],
    ], [2.4, 1.2, 1.6, 2.8])]
    s += [H("What you need")]
    s += [Tab([
        ["Part", "Choice", "Note"],
        ["USB-serial module", "CP2102, CH340 or FT232RL, with a <b>3.3 V</b> output", "On modules with a 3.3 V / 5 V jumper, set the jumper to 3.3 V. Avoid counterfeit PL2303 chips (drivers that refuse to work)"],
        ["Plugs", "One 3.5 mm and one 2.5 mm stereo jack plug (3 contacts), solder type", "Or reuse the dual plug of a broken speaker-mic, as long as each plug has 3 contacts"],
        ["Cable", "3 flexible conductors, 1 m at most", "An old USB cable will do"],
        ["Finishing", "Heat-shrink tubing, hot glue, spacer", "The two plugs must keep the spacing of the radio's sockets: measure it on your radio"],
    ], [1.8, 3.0, 3.2])]
    s += [CondPageBreak(70 * mm), H("Step by step")]
    s += Bul([
        "<b>1. Measure first.</b> With the radio <b>off</b>, push the plugs into the sockets and check with a multimeter (continuity) that the sleeve of the 2.5 mm plug really goes to the radio's ground (the negative battery contact). Not all radios are wired the same way: if your measurement does not match, do not solder anything and look up the pinout for your model.",
        "<b>2. Solder</b> three wires: TXD to the 3.5 mm sleeve, RXD to the 2.5 mm ring, GND to the 2.5 mm sleeve. Nothing else. Sleeve each joint.",
        "<b>3. Check</b> with the multimeter: no short between the contacts of one plug, nor between the two plugs (except through the module).",
        "<b>4. Install the driver</b> for the module if the computer asks for it (CP210x, CH34x or FTDI, from the chip maker's website). On Linux, it is already in the system; add your user to the “dialout” group.",
        "<b>5. Try it</b> with CHIRP (sheet 6): Radio → Download from radio, choosing the module's port and the driver that matches your radio's firmware. Radio on, volume low, plugs pushed all the way in.",
        "<b>6. No answer?</b> Swap the TXD and RXD wires: many modules have these two names the wrong way round. Then check that the plugs are fully in, then the 3.3 V jumper.",
    ])
    s += [Note("Warning.",
               "<b>3.3 V, not 5 V</b>: the radio's microcontroller works at 3.3 V; a module set to 5 V can damage its serial input. "
               "<b>Never connect VCC or 3V3</b> to the radio: it has its own battery. "
               "The sleeve of the 3.5 mm plug is also used for <b>PTT</b> on these sockets: if the radio starts transmitting when you plug in the cable, unplug everything and check the wiring (TXD wire grounded by mistake, or module not powered). "
               "Do your tests with a dummy load (sheet 47) or the original antenna and a permitted frequency.")]
    s += [H("No module: an Arduino Uno board")]
    s += [P("An Arduino Uno can act as a USB-serial bridge: connect its RESET pin to GND (the microcontroller stops, only the USB chip works). "
            "The pin names are then <b>reversed</b>: pin 0 (RX) sends to the radio, pin 1 (TX) receives from the radio. "
            "The Uno works at <b>5 V</b>: put a voltage divider on pin 0 (1 kΩ in series to the radio, 2.2 kΩ to ground) to bring it down to about 3.3 V. Suggested adaptation, not tried.")]
    s += [Sp(2), P("Pinout of Baofeng / Kenwood-type programming cables: cable guides of miklor.com (Technical Section, Programming Cable) and CHIRP (CableGuide); the cables sold for the UV-K5 use the same socket. Text and diagram made for this guide.", st_cap)]
    s += [Sp(3)] + NotesBox(4, "Personal notes (module used, port, CHIRP driver)")
    return s
