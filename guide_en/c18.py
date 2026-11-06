# -*- coding: utf-8 -*-
"""Sheet DIY02: baluns and ununs."""
from lib import *


def story():
    s = []
    s += Fiche("diy02", 10, "DIY02", "Baluns and ununs", "Matching an antenna to coax: balanced, unbalanced, impedance ratio", "usual values, to be checked")
    s += [Note("In short.",
               "A <b>balun</b> (balanced-unbalanced) connects a <b>balanced</b> antenna (a dipole: two identical elements) to an <b>unbalanced</b> cable (coax: a center conductor and a braid). An <b>unun</b> (unbalanced-unbalanced) only changes the impedance, like the 49:1 transformer of the EFHW antenna (sheet DIY06). "
               "Without them, the coax braid starts to radiate: the pattern is distorted, noise gets into the radio, and the SWR depends on the cable length.")]
    s += [Sp(3), Img("balun_why.png", width=FW * 0.86)]
    s += [H("Which device for which antenna"), Tab([
        ["Antenna", "Impedance at the feed point", "Device", "Sheet"],
        ["Straight or V dipole", "≈ 50 to 75 Ω (balanced)", "1:1 balun or coax choke", "DIY03"],
        ["Folded dipole", "≈ 288 to 300 Ω", "4:1 balun", "-"],
        ["End-fed half-wave wire (EFHW)", "≈ 2500 Ω", "49:1 unun (or 64:1)", "DIY06"],
        ["Any wire (long wire, “random wire”)", "≈ 450 Ω, variable", "9:1 unun and counterpoise", "-"],
        ["Quarter-wave vertical (ground plane), J-pole", "≈ 36 Ω with horizontal radials, ≈ 50 Ω with radials sloping at 45°; J-pole ≈ 50 Ω at the feed point; unbalanced", "No balun; a choke is sometimes useful", "DIY04, DIY05"],
    ], [2.9, 2.2, 2.3, 0.6]), Sp(2),
        P("Usual impedance values, which vary with height, ground and nearby conductors: measure with an analyzer (nanoVNA type) before relying on them.", st_cap)]
    s += [H("The three circuits to know")]
    s += Bul([
        "<b>1:1 balun (choke, or current balun)</b>: does not change the impedance, it only blocks the stray current on the braid. It is the most useful one for a dipole.",
        "<b>4:1 balun</b>: divides the impedance by 4. It is used to go from 200 to 300 Ω (folded dipole, balanced antenna) down to 50 to 75 Ω.",
        "<b>49:1 unun</b>: divides the impedance by 49 (≈ 2500 down to 50 Ω) for an end-fed wire. The impedance ratio is the square of the turns ratio: 14 turns against 2, or 21 against 3, give 7, so 7² = 49.",
    ])
    s += [H("1:1 balun: the coax choke"), Img("balun_choke.png", width=FW * 0.86)]
    s += Bul([
        "The coax loop is the simplest: 5 to 10 turns of Ø 15 cm at the output of the feed point (as on the V dipole of sheet DIY03). It mainly suits the upper HF and VHF; on UHF, prefer ferrites (mix 61) or a sleeve balun.",
        "On HF, more impedance is needed: ferrite beads or a toroid (mix 31 for low HF, 43 for upper HF and low VHF, 61 for VHF). A few turns of coax on an FT240 or FT140 toroid make a good choke.",
    ])
    s += [H("4:1 balun (Guanella)"), Img("balun_41.png", width=FW * 0.86)]
    s += Bul([
        "The Guanella circuit puts two 1:1 lines in parallel at the input and in series at the output. The voltage doubles, the current halves: the impedance is multiplied by 4.",
        "Build it on an FT140-43 toroid with two conductors wound together. The number of turns depends on the band: the lower the band, the more turns you need.",
    ])
    s += [H("49:1 unun for a half-wave wire (EFHW)"), Img("balun_491.png", width=FW * 0.86)]
    s += Bul([
        "A λ/2 wire fed at the end has a very high impedance, about 2500 Ω. The toroid brings it down to 50 Ω with a turns ratio of 1 to 7: 3 turns and 21 turns work from 80 m to 10 m (2 and 14 turns only from 40 m up: calculation in sheet 44).",
        "The counterpoise (2 to 3 m of wire) or the coax braid acts as the return. A few ferrites on the coax at the radio end limit the stray current.",
        "A small capacitor (100 to 200 pF) across the input (the 2 turns, coax side) is often added to improve the SWR; its value is tuned with the analyzer. Protect the circuit in a waterproof box.",
    ])
    s += [H("Components needed"), Tab([
        ["Circuit", "Components", "Remark"],
        ["Coax choke", "RG58 or RG316 coax (3 to 5 m more than needed); tape or cable ties", "Loop of Ø 15 cm, 5 to 10 turns"],
        ["Ferrite choke", "Beads or toroid (FT240-31, FT140-43 or equivalent); coax", "Toroid for HF, beads for VHF"],
        ["4:1 balun", "FT140-43 toroid; enameled wire or twisted cable; box; two terminals or SO-239", "Check turns against a manufacturer's diagram"],
        ["49:1 unun", "FT240-43 or FT140-43 toroid; enameled wire (≈ 1 mm); waterproof box; SO-239; output terminal; 100 to 200 pF capacitor (optional)", "3 turns and 21 turns (2 and 14 from 40 m up)"],
        ["Counterpoise", "Insulated wire 2 to 3 m; lug; insulator", "Can replace the ground"],
    ], [1.6, 4.6, 1.8]), Sp(2),
        P("List drawn up from classic radio amateur circuits: check part numbers and turn counts before soldering, and check the result with the analyzer.", st_cap), Sp(2)]
    s += [Note("Safety.", "Ferrite toroids heat up if the circuit is poorly matched: do a test at low power and touch the toroid. These circuits are first meant for <b>listening</b>; for transmitting, the power and the band depend on your licence.")]
    s += [Sp(3)] + NotesBox(5, "Personal notes (toroid used, number of turns, SWR measurements)")
    s += [P("To go further: turn calculation and toroid choice (sheet 44), measuring the AL of an unknown toroid (sheet 47). Online calculators: qrpedia.com.", st_cap)]
    return s
