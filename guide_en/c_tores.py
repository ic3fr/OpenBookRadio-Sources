# -*- coding: utf-8 -*-
"""Sheet 44: toroids and coils, which one for which need."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("44", 11, "44", "Toroids and coils: which one for which need",
               "Work out the number of turns, choose the mix, and the windings used in the guide's projects", "calculated from AL data, to be measured")
    s += [Note("In short.",
               "A toroid is a ring of iron powder (“T” cores, painted) or ferrite (“FT” cores, gray). You wind enameled wire on it to make a coil, "
               "a transformer or a choke. Each toroid has an <b>AL</b> value given by the maker: it is all you need to work out the number of turns. "
               "The values on this sheet are calculated from the published AL values and the usual rules; always check them with a NanoVNA (sheet 1), "
               "because the tolerance of a toroid can reach ±20% for ferrite.")]
    s += [Sp(2), Img("tores_codes.png", width=FW, max_h=60 * mm,
                     caption="Each pass of the wire through the hole counts as one turn. Colors of iron-powder cores and the usual frequency range of each mix.")]
    s += [H("The formulas")]
    s += [Tab([
        ["Calculation", "Formula", "Example"],
        ["Inductance of a coil", "L (nH) = AL × N² (AL in nH per turn²)", "FT140-43 (AL 885), 3 turns: 885 × 9 = 7.96 µH"],
        ["Number of turns", "N = √(L (nH) / AL)", "8 µH on T50-6 (AL 4.0): √(8000 / 4.0) = 44.7, so 45 turns"],
        ["Reactance", "X (Ω) = 2π × f (Hz) × L (H)", "7.96 µH at 3.5 MHz: 175 Ω"],
        ["Transformer rule", "Winding on the 50 Ω side: X ≥ 4 × 50 = 200 Ω at the lowest frequency", "See the unun table"],
        ["Impedance ratio", "Z2 / Z1 = (N2 / N1)²", "2 turns and 14 turns: 7² = 49 (49:1 unun)"],
        ["Wire needed", "per turn ≈ (outer Ø - inner Ø) + 2 × height; add 5 cm for the leads", "T50: 14.7 mm per turn; 45 turns ≈ 66 cm + 5 cm"],
        ["Maximum turns in one layer", "≈ π × (inner Ø - d) / d, d = wire diameter", "T50 with 0.4 mm wire: about 57 turns"],
    ], [1.7, 3.0, 3.3])]
    s += [P("Units: an AL given in “µH per 100 turns” (old iron-powder catalogs) is the same number in nH per turn². "
            "For ferrite, an AL in “mH per 1000 turns” is also the same number in nH per turn².", st_cap)]

    s += [CondPageBreak(70 * mm), H("The windings used in the guide's projects")]
    s += [Tab([
        ["Need", "Suggested toroid", "Calculated winding", "Check", "Sheet"],
        ["VFO coil, 8 µH (5.4 to 7.3 MHz)", "T50-6 (yellow): the most stable with temperature; or T50-2 (red)", "45 turns (T50-6) or 40 turns (T50-2), 0.4 mm wire, about 70 cm", "L with the NanoVNA; VFO range on the receiver", "DIY12"],
        ["AM coil, 230 µH (mediumwave)", "T68-15 (red and white); or the air coil from the plan", "113 turns, 0.25 mm wire in one layer (115 at most)", "Coverage 530 to 1650 kHz with C1", "DIY11"],
        ["49:1 unun for EFHW, 40 m and up", "FT140-43 or FT240-43", "3 turns and 21 turns (1:7 ratio). Primary: 7.96 µH, X = 350 Ω at 7 MHz", "SWR on the analyzer, 100 to 200 pF capacitor to adjust", "DIY06"],
        ["49:1 unun for EFHW, 80 m", "FT240-43", "3 turns and 21 turns. Primary: 9.7 µH, X = 213 Ω at 3.5 MHz", "With 2 turns: only 95 Ω, too little", "DIY06"],
        ["9:1 unun for long wire (listening)", "FT114-43 or FT140-43", "9 trifilar turns (three wires together). 41 to 72 µH, X ≥ 900 Ω at 3.5 MHz", "Reception from 3 to 30 MHz", "DIY02"],
        ["4:1 balun (Guanella)", "FT140-43", "2 × 8 bifilar turns. 57 µH per winding, X = 1.2 kΩ at 3.5 MHz", "200 Ω load on the analyzer", "DIY02"],
        ["HF coax choke (1:1 balun)", "FT240-43, RG58 or RG316 cable", "12 turns: 155 µH, X ≈ 3.4 kΩ at 3.5 MHz", "The curve no longer moves when you touch the cable", "DIY02, DIY03"],
    ], [2.1, 1.9, 2.6, 1.9, 0.6])]
    s += [P("Reactances calculated from AL: above 10 to 20 MHz, 43 ferrite becomes mostly resistive and the real impedance of a choke is lower than calculated. "
            "It still blocks stray current well, but measure it with a NanoVNA. Sheets DIY02 and DIY06 use these values: 3 / 21 turns for 80 m, 2 / 14 from 40 m up.", st_cap)]

    s += [CondPageBreak(70 * mm), H("HF low-pass filters: values per band")]
    s += [P("5-element π filter (C - L - C - L - C), Butterworth type, for 50 Ω, cut-off at 1.15 times the top of the band. It removes about 24 dB at the 2nd harmonic: "
            "enough to protect a receiver or an SDR dongle from strong signals higher up, <b>not enough for a transmitter</b>, which needs a 7-element filter from a proven kit.")]
    s += [Tab([
        ["Band", "Cut-off", "C1 = C5", "C3", "L2 = L4", "Toroid and turns"],
        ["80 m", "4.6 MHz", "428 pF", "1384 pF", "2.80 µH", "T50-2: 24 turns"],
        ["40 m", "8.4 MHz", "234 pF", "758 pF", "1.53 µH", "T37-2: 20 turns"],
        ["30 m", "11.7 MHz", "169 pF", "545 pF", "1.10 µH", "T37-2: 17 turns"],
        ["20 m", "16.5 MHz", "119 pF", "386 pF", "0.78 µH", "T37-6: 16 turns"],
        ["15 m", "24.7 MHz", "80 pF", "258 pF", "0.52 µH", "T37-6: 13 turns"],
        ["10 m", "34.2 MHz", "58 pF", "186 pF", "0.38 µH", "T37-6: 11 turns"],
    ], [0.8, 1.0, 1.0, 1.0, 1.0, 2.2])]
    s += [P("Capacitors: NP0 / C0G ceramic, nearest standard value (or two in parallel). 0.5 mm wire; spreading or squeezing the turns changes L by a few percent.", st_cap)]

    s += [CondPageBreak(60 * mm), H("Mixes and common toroids")]
    s += [Tab([
        ["Core", "Mix", "AL (nH/turn²)", "Outer Ø / inner Ø / height (mm)", "Use"],
        ["T37-2", "2 (red)", "4.0", "9.5 / 5.2 / 3.3", "Filters and coils 2 to 30 MHz"],
        ["T37-6", "6 (yellow)", "3.0", "9.5 / 5.2 / 3.3", "Filters and coils 10 to 50 MHz"],
        ["T50-2", "2 (red)", "4.9", "12.7 / 7.7 / 4.8", "VFO, filters 2 to 30 MHz"],
        ["T50-6", "6 (yellow)", "4.0", "12.7 / 7.7 / 4.8", "Stable VFO, filters 10 to 50 MHz"],
        ["T68-2", "2 (red)", "5.7", "17.5 / 9.4 / 4.8", "HF power coils"],
        ["T68-15", "15 (red and white)", "18", "17.5 / 9.4 / 4.8", "Mediumwave (0.1 to 2 MHz)"],
        ["FT114-43", "43", "510", "29 / 19 / 7.5", "9:1 unun, chokes"],
        ["FT140-43", "43", "885", "35.6 / 23 / 12.7", "Ununs, baluns, chokes"],
        ["FT240-43", "43", "1075", "61 / 35.6 / 12.7", "Power ununs and chokes"],
        ["FT140-61, FT240-61", "61", "140, 170", "as above", "VHF and upper HF"],
    ], [1.3, 1.2, 1.1, 1.9, 2.5])]
    s += Bul([
        "<b>Iron powder (T)</b>: low permeability, very stable: tuned coils, VFO, filters. Mix 6 drifts the least with temperature.",
        "<b>Ferrite (FT)</b>: high permeability (800 for 43, 125 for 61): wideband transformers and chokes, few turns. Mix 31 (not in the source list) is used for chokes on the lower HF bands.",
        "<b>Power</b>: an FT140 heats up faster than an FT240. For listening, anything works; for transmitting, test at low power and touch the toroid (sheet DIY02).",
    ])
    s += [Note("Going further.", "qrpedia.com: turns calculators for iron powder and ferrite, full toroid data, LC filters. "
               "It needs the Internet: the useful values are copied onto this sheet.")]
    s += [P("Sources: qrpedia.com toroid table (AL values, sizes, colors and ranges, tolerance of ±20% for mix 43 and ±25% for mix 61); "
            "standard winding and Butterworth filter formulas; calculations made for this guide.", st_cap)]
    s += [Sp(2)] + NotesBox(2, "Personal notes (toroids bought, actual turns, measurements)")
    return s
