# -*- coding: utf-8 -*-
"""Sheet DIY19: resistive SWR measuring bridge (last sheet of the DIY annex for now).
Original text and diagram, made for this guide from the Wheatstone bridge principle; no published diagram reproduced."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("diy19", 10, "DIY19", "SWR measuring bridge",
               "Find out whether an antenna is 50 Ω without an analyzer: three resistors, a diode and a multimeter",
               "classic principle, values to be checked")
    s += [Note("In short.",
               "A <b>bridge</b> compares the antenna with a 50 Ω resistor. If the antenna is exactly 50 Ω, the bridge is <b>balanced</b> and the multimeter reads 0 V. "
               "The further the antenna is from 50 Ω, the higher the voltage. You use it to <b>adjust the length</b> of an antenna (sheets DIY01 to DIY10): cut, measure, repeat. "
               "The bridge does not replace a NanoVNA (sheet 1): it does not tell you whether the antenna is too long or too short, only whether it is well tuned.")]
    s += [Sp(2), Img("pont_ros.png", width=FW * 0.92, max_h=80 * mm,
                     caption="Diagram drawn for this guide. R1 and R3 form a divide-by-two divider; so do R2 and the antenna. As long as the antenna is 50 Ω, B and C are at the same voltage.")]
    s += [H("The parts")]
    s += [Tab([
        ["Ref.", "Component", "Remark"],
        ["R1, R2, R3", "3 non-inductive 50 Ω resistors (metal film), or 2 × 100 Ω in parallel for each", "All three must be <b>identical</b>: measure and match them (51 Ω also works). R3 is the reference"],
        ["D1", "Schottky diode (1N5711, BAT43) or germanium (1N34A)", "Germanium detects small signals better"],
        ["C1", "10 nF ceramic", "Smooths the rectified voltage"],
        ["Reading", "Multimeter on DC voltage (2 V range), or 100 µA meter with a series resistor", "A digital multimeter has a 10 MΩ input: it does not load the bridge"],
        ["Connectors", "2 BNC or SO-239 (source and antenna), metal box", "Wires as short as possible, common ground"],
        ["Attenuator", "Optional: 6 dB Π attenuator at the input: 150 Ω to ground, 39 Ω in series, 150 Ω to ground", "Makes the source more stable when the bridge load changes"],
    ], [1.2, 3.6, 3.2])]
    s += [CondPageBreak(60 * mm), H("Measuring, step by step")]
    s += Bul([
        "<b>1. The source.</b> You need a low-level RF signal on the antenna's frequency: a signal generator, an Si5351 module, or an amateur radio transmitter set to minimum (1 W at most, and only with a licence). The source must stay constant during the whole measurement.",
        "<b>2. The reference.</b> Leave the antenna socket <b>open</b> (nothing connected): note the voltage <b>V0</b>. This is the maximum possible.",
        "<b>3. The check.</b> Connect a 50 Ω resistor (or a dummy load, sheet 47) instead of the antenna: the voltage must drop almost to 0. If not, the three resistors are not identical enough.",
        "<b>4. The antenna.</b> Connect the antenna: note the voltage <b>V</b>. Calculate <b>Γ = V / V0</b>, then read the SWR in the table.",
        "<b>5. Tuning.</b> Change the source frequency to find where V is lowest: this is the resonance. If it is too low in frequency, shorten the antenna; too high, lengthen it.",
    ])
    s += [H("From voltage to SWR")]
    s += [Tab([
        ["V / V0 (Γ)", "0.05", "0.10", "0.20", "0.33", "0.50", "0.70"],
        ["SWR", "1.1", "1.2", "1.5", "2.0", "3.0", "5.7"],
        ["Return loss", "26 dB", "20 dB", "14 dB", "9.6 dB", "6 dB", "3.1 dB"],
        ["Verdict", "excellent", "very good", "good", "acceptable", "needs tuning", "poor"],
    ], [1.8, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0])]
    s += [P("SWR = (1 + Γ) / (1 - Γ); return loss = -20 × log(Γ). The diode is not accurate below about 0.2 V: below that, take the result as “very good”, without an exact figure.", st_cap)]
    s += [H("Why it works")]
    s += [P("On the left, R1 and R3 always divide the voltage at A by two. On the right, R2 and the antenna divide it by two <b>only if the antenna is 50 Ω</b>. "
            "The voltage between B and C is half the voltage at A multiplied by Γ, the reflection coefficient: Γ = (Z - 50) / (Z + 50). "
            "With the socket open, Γ = 1, hence the reference V0. The bridge does not see the sign of Γ: 25 Ω and 100 Ω give the same reading (SWR of 2).")]
    s += [Note("Warning.",
               "The bridge absorbs about three quarters of the power: it heats up quickly with a transmitter. Stay at 1 W at most, for a few seconds, and remove the bridge to transmit. "
               "With leaded resistors, it works well up to about 30 MHz; above that, you need SMD parts and very short wiring. "
               "The bridge does not exempt you from the licence: with a transmitter, you also transmit through the antenna during the measurement.")]
    s += [Sp(2), P("Wheatstone bridge principle, applied to RF (return-loss bridge). Text and diagram made for this guide. "
                   "To go further: the circuit library of qrpedia.com (Test gear section) and the book <i>Experimental Methods in RF Design</i> (ARRL), which describe more accurate transformer versions.", st_cap)]
    s += [Sp(3)] + NotesBox(4, "Personal notes (V0, measured values, lengths cut)")
    return s
