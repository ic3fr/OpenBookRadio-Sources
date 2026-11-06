# -*- coding: utf-8 -*-
"""Chapter 9 "Going further": practical electronics (sheets 40 to 49)."""
from lib import *
from reportlab.platypus import CondPageBreak
import importlib

CH = 11


def f38():
    s = Fiche("40", CH, "40", "Basic formulas", "Ohm, power, series and parallel circuits, divider, reactance, decibels: with a worked example for each formula", "standard formulas")
    s += [Note("In short.", "A few formulas are enough to understand and fix almost every project in the guide. Units: volt (V), ampere (A), ohm (Ω), watt (W), farad (F), henry (H), hertz (Hz). "
               "Prefixes: m = thousandth, µ = millionth, n = billionth, p = thousandth of a billionth; k = thousand, M = million.")]
    s += [Sp(2), H("Current, voltage, power")]
    s += [Tab([
        ["Formula", "What it says", "Example"],
        ["U = R × I (Ohm's law)", "The voltage across a resistor", "Resistor for a red LED on 12 V: (12 - 2) / 0.020 = 500 Ω, take 560 Ω"],
        ["P = U × I = R × I² = U² / R", "The power dissipated", "560 Ω carrying 18 mA: 0.018² × 560 = 0.18 W; a 1/4 W resistor is just enough, 1/2 W is safer"],
        ["I = P / U", "The current drawn by a device", "A radio transmitting 5 W on a 7.4 V battery draws about 1.5 A (efficiency about 45%)"],
        ["Energy (Wh) = U × capacity (Ah)", "What a battery stores (sheet DIY16)", "3.7 V × 3 Ah = 11 Wh: about 11 h at 1 W"],
    ], [2.2, 2.3, 3.5])]
    s += [H("Series and parallel circuits")]
    s += [Tab([
        ["Circuit", "Resistors", "Capacitors", "Example"],
        ["Series", "R = R1 + R2 + ...", "1 / C = 1 / C1 + 1 / C2 + ...", "100 Ω + 100 Ω = 200 Ω"],
        ["Parallel", "1 / R = 1 / R1 + 1 / R2 + ... (two: R1 × R2 / (R1 + R2))", "C = C1 + C2 + ...", "20 resistors of 1 kΩ in parallel = 50 Ω: a dummy load (sheet 47)"],
        ["Voltage divider", "Vout = Vin × R2 / (R1 + R2)", "-", "Measure 12.6 V with a 3.3 V input: R1 = 33 kΩ, R2 = 10 kΩ give 2.93 V"],
    ], [1.3, 2.6, 2.0, 2.1])]
    s += [H("In AC: reactance and time constant")]
    s += [Tab([
        ["Formula", "What it says", "Example"],
        ["XL = 2π × f × L", "A coil opposes more as the frequency rises", "1 µH at 7 MHz: 44 Ω"],
        ["XC = 1 / (2π × f × C)", "A capacitor passes better as the frequency rises", "100 nF: 1600 Ω at 1 kHz, but 0.16 Ω at 10 MHz (decoupling)"],
        ["τ = R × C", "Charge time: 63% after τ, almost full after 5 τ", "10 kΩ and 100 µF: τ = 1 s"],
        ["f = 1 / (2π √(L × C))", "Resonant frequency (sheet 41)", "230 µH and 300 pF: 606 kHz"],
        ["λ (m) = 300 / f (MHz)", "Wavelength (sheet 1)", "145 MHz: 2.07 m"],
    ], [2.2, 3.0, 2.8])]
    s += [H("Decibels")]
    s += [Tab([
        ["Formula", "Landmarks", "Power in dBm (0 dBm = 1 mW)"],
        ["Power: dB = 10 log (P2 / P1)", "+3 dB = × 2; +10 dB = × 10; -3 dB = half", "10 dBm = 10 mW; 27 dBm = 0.5 W; 30 dBm = 1 W"],
        ["Voltage: dB = 20 log (U2 / U1)", "+6 dB = voltage × 2 (power × 4)", "37 dBm = 5 W; 40 dBm = 10 W; -73 dBm = S9 on HF (sheet 2)"],
    ], [2.6, 2.7, 2.7])]
    s += [P("To go deeper: resonance (sheet 41), resistors (sheet 42), capacitors (sheet 43), coils (sheet 44).", st_cap)]
    return s


def f39():
    s = Fiche("41", CH, "41", "RLC circuits: resonance", "Why a coil and a capacitor pick a station, make a frequency or filter", "principle and calculations")
    s += [Note("The swing picture.", "Push a swing at random: it hardly moves. Push it at its natural rhythm: it goes higher and higher. "
               "A coil (L) and a capacitor (C) together also have a natural rhythm, the <b>resonant frequency</b>: at that frequency the circuit reacts very strongly, and hardly at all to the others. "
               "The resistance (R) plays the part of friction: the more there is, the weaker and “softer” the reaction.")]
    s += [Sp(2), Img("rlc_courbes.png", width=FW, max_h=64 * mm, caption="Left: a sharp circuit (high Q) separates two nearby stations, a soft circuit lets both through. Right: reading the frequency for a given coil and capacitor.")]
    s += [H("The three components")]
    s += [Tab([
        ["Component", "What it does", "In radio"],
        ["R, resistor", "Slows the current the same way at all frequencies; turns energy into heat", "Losses: wire, contacts, load (earphone, antenna)"],
        ["L, coil", "Stores energy in a magnetic field; opposes high frequencies more", "Tuning coils, VFO, filters, toroids (sheet 44)"],
        ["C, capacitor", "Stores energy in an electric field; passes high frequencies better", "Variable tuning capacitor, filters, decoupling (sheet 43)"],
    ], [1.5, 3.4, 3.1])]
    s += [H("Useful calculations")]
    s += [Tab([
        ["Calculation", "Formula", "Example from the guide"],
        ["Resonant frequency", "f = 1 / (2π √(L × C))", "AM radio (sheet DIY11): 230 µH with 30 to 395 pF covers 528 to 1916 kHz"],
        ["Coil for a frequency", "L = 1 / ((2π f)² × C)", "7 MHz with 60 pF: L = 8.6 µH (close to the VFO of sheet DIY12)"],
        ["Quality (series circuit)", "Q = XL / R = (1 / R) × √(L / C)", "Q of 50 to 200 for a good air coil; the higher Q is, the more selective the circuit"],
        ["Bandwidth", "B = f / Q", "Separating AM stations 9 kHz apart around 600 kHz: Q of about 67"],
    ], [1.9, 2.4, 3.7])]
    s += [H("Series or parallel?")]
    s += Bul([
        "<b>Parallel LC (“tank circuit”)</b>: at resonance, its impedance becomes very high. Placed between the antenna and ground, it sends every frequency to ground except the right one, which stays available: this is the tuning of the AM radio (sheet DIY11) and of the oscillator (sheet DIY12).",
        "<b>Series LC</b>: at resonance, its impedance becomes very low. It lets a single frequency through, or, placed to ground, removes it: this is a “trap” against an unwanted station.",
        "<b>Filters</b>: several L and C in a chain pass the low end (low-pass), the high end (high-pass) or a band (band-pass): values of HF low-pass filters on sheet 44.",
        "<b>Antennas</b>: a tuned dipole behaves like a resonant circuit; you shorten it to go up in frequency, just as you reduce C (sheet 1).",
    ])
    s += [H("Small experiment")]
    s += [P("Build the “crystal” part of the AM radio on sheet DIY11: antenna, coil, variable capacitor, diode and earphone. Turn the capacitor slowly: each station appears only over a small range, "
            "that is the resonance curve. With a NanoVNA (sheet 1), you can also see the resonance dip or peak of an LC circuit and its width.")]
    return s


def f40():
    s = Fiche("42", CH, "42", "Resistors", "Read a value, choose the power rating, standard series and surface-mount parts", "standard values")
    s += [H("The color code")]
    s += [Tab([
        ["Color", "Digit", "Multiplier", "Tolerance"],
        ["Black", "0", "× 1", "-"], ["Brown", "1", "× 10", "1%"], ["Red", "2", "× 100", "2%"], ["Orange", "3", "× 1 k", "-"],
        ["Yellow", "4", "× 10 k", "-"], ["Green", "5", "× 100 k", "0.5%"], ["Blue", "6", "× 1 M", "0.25%"], ["Violet", "7", "× 10 M", "0.1%"],
        ["Gray", "8", "-", "-"], ["White", "9", "-", "-"], ["Gold", "-", "× 0.1", "5%"], ["Silver", "-", "× 0.01", "10%"],
    ], [1.6, 1.0, 1.6, 1.2])]
    s += Bul([
        "<b>4 bands</b>: two digits, the multiplier, the tolerance. Yellow, violet, red, gold = 47 × 100 = <b>4.7 kΩ</b> at 5%. Brown, black, orange, gold = <b>10 kΩ</b>.",
        "<b>5 bands</b> (1% resistors): three digits then the multiplier. Brown, black, black, red, brown = 100 × 100 = <b>10 kΩ</b> at 1%.",
        "<b>Which way to read?</b> The tolerance band (gold, silver or brown) is set a little apart from the others. If in doubt, measure with a multimeter (sheet 47).",
        "The <b>Resistor</b> app in the Labs edition does the conversion on the radio (sheet K20).",
    ])
    s += [H("Standard series, power and marking")]
    s += [Tab([
        ["Topic", "Remember"],
        ["E12 series (5 to 10%)", "10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82, then × 10, × 100... Replace a calculated value with the nearest one, or with two resistors in series or in parallel"],
        ["Power", "Work out P = R × I² (sheet 40) and take at least double: 1/4 W for small signals, 1 to 5 W for a dummy load or a power supply"],
        ["Surface-mount parts", "3 digits: 103 = 10 × 10³ = 10 kΩ; 472 = 4.7 kΩ. 4 digits: 1002 = 10 kΩ. “R” marks the decimal point: 4R7 = 4.7 Ω"],
        ["Potentiometers", "Linear (settings) or logarithmic (audio volume): the A / B marking varies between makers, check by measuring"],
        ["Special types", "10 kΩ NTC thermistor (temperature, sheet DIY17), photoresistor (light), non-inductive metal-film resistors for HF"],
    ], [2.0, 6.0])]
    return s


def f41():
    s = Fiche("43", CH, "43", "Capacitors", "Read a marking, choose the right type, polarity and safety", "standard values")
    s += [H("Reading a marking")]
    s += [Tab([
        ["Marking", "Value", "Remark"],
        ["104", "10 × 10⁴ pF = 100 nF", "The third digit is the number of zeros, in picofarads"],
        ["103 · 102 · 471", "10 nF · 1 nF · 470 pF", "The most common on ceramics"],
        ["22 or 22p", "22 pF", "Two digits alone: the value in pF"],
        ["4n7 · n47 · 1µ0", "4.7 nF · 470 pF · 1 µF", "The letter marks the decimal point"],
        ["Letter after the value", "J = 5% · K = 10% · M = 20%", "Example: 104K = 100 nF at 10%"],
        ["Electrolytic", "Value and voltage written in full: 1000 µF 25 V", "“-” stripe on the negative side; the longer lead is +"],
    ], [1.8, 2.6, 3.6])]
    s += [H("Which type for which use")]
    s += [Tab([
        ["Type", "Values", "Use", "Warning"],
        ["C0G / NP0 ceramic", "1 pF to 10 nF", "Tuning, oscillators, HF filters: very stable", "The best choice for HF"],
        ["X7R ceramic", "1 nF to 10 µF", "Decoupling, coupling", "The value changes with temperature and voltage"],
        ["Film (polyester, polypropylene)", "1 nF to a few µF", "Audio, low-frequency filters", "Bulky"],
        ["Aluminum electrolytic", "1 µF to several tens of mF", "Power supply smoothing (sheet 46), reservoir", "Polarized: reversed or over-voltage, it can swell or burst"],
        ["Tantalum", "0.1 to 100 µF", "Compact decoupling", "Polarized; burns in short circuit if reversed"],
        ["Variable (VC) and trimmer", "5 to 500 pF", "Tuning radios (sheets DIY11, DIY12)", "Can be salvaged from old radio sets"],
    ], [1.9, 1.5, 2.4, 2.2])]
    s += Bul([
        "<b>Voltage</b>: choose a voltage rating at least 1.5 times higher than the circuit's (25 V for a 12 V project).",
        "<b>Decoupling</b>: a 100 nF as close as possible to each integrated circuit, plus 10 to 100 µF on the supply, prevents hum and oscillation.",
        "<b>Reactance</b>: XC = 1 / (2π f C) (sheet 40): a capacitor passes AC and blocks DC.",
    ])
    s += [Note("Safety.", "A large capacitor stays charged after switch-off: up to 400 V in a switch-mode power supply, 300 V in a camera flash. Discharge it with a 1 to 10 kΩ resistor of a few watts held by insulated pliers, never with a screwdriver. Never touch a capacitor from a microwave oven or a tube television.")]
    return s


def f43():
    s = Fiche("45", CH, "45", "Diodes and transistors", "The guide's semiconductors: choose, calculate, connect the right way round", "usual values, pinouts to be checked")
    s += [H("Diodes")]
    s += [Tab([
        ["Type", "Examples", "Voltage drop", "Use"],
        ["Rectifier", "1N4007 (1 A, 1000 V), 1N5408 (3 A)", "≈ 0.7 to 1 V", "Power supplies, bridges (sheet 46), protection"],
        ["Signal", "1N4148", "≈ 0.7 V", "Switching, detection, small signals"],
        ["Schottky", "1N5819, BAT43, 1N5711", "≈ 0.2 to 0.45 V", "Low losses; mixers (sheet DIY12), detection"],
        ["Germanium", "1N34A, OA91", "≈ 0.2 to 0.3 V", "Crystal radio (sheet DIY11)"],
        ["Zener", "BZX55 5V1, 12 V...", "Fixed voltage in reverse", "Voltage reference, small regulation"],
        ["LED", "red ≈ 2 V, blue / white ≈ 3 V", "depends on the color", "Indicators; always with a resistor"],
    ], [1.4, 2.4, 1.6, 2.6])]
    s += Bul([
        "<b>Direction</b>: the ring marks the cathode. On a multimeter in diode mode: 0.2 to 0.7 V one way, nothing the other way (sheet 47).",
        "<b>LED resistor</b>: R = (Usupply - ULED) / I. On 5 V, red LED at 10 mA: (5 - 2) / 0.010 = 300 Ω, take 330 Ω.",
        "<b>Zener</b>: R = (Uin - UZ) / I. A 5V1 Zener fed from 12 V with 10 mA: R = 690 Ω, take 680 Ω (P = 0.07 W).",
    ])
    s += [H("The transistor as a switch")]
    s += [Tab([
        ["Step", "Calculation", "Example: a 50 mA relay driven by a 3.3 V output"],
        ["1. Base current", "IB = IC / β × 3 (margin)", "β ≈ 100: IB = 50 / 100 × 3 = 1.5 mA"],
        ["2. Base resistor", "RB = (Ucontrol - 0.7) / IB", "(3.3 - 0.7) / 0.0015 = 1.7 kΩ: take 1.5 kΩ"],
        ["3. Flyback diode", "A 1N4148 across the relay, cathode to +", "Protects the transistor from the voltage spike at switch-off"],
    ], [1.7, 2.6, 3.7])]
    s += [H("Common components")]
    s += [Tab([
        ["Component", "Role", "Remark"],
        ["2N3904, BC547, 2N2222 (NPN); 2N3906, BC557 (PNP)", "Small signals, switches, audio amps", "Pinout differs by model (EBC or CBE): check the datasheet"],
        ["MPF102, J310, BF245 (JFET)", "Oscillators, HF preamps (sheet DIY12)", "MPF102 is no longer made"],
        ["BS170, IRLZ44N (MOSFET)", "Switch current from a logic output", "Sensitive to static electricity"],
        ["7805, 7812", "Fixed 5 V, 12 V regulator", "Input at least 2 to 3 V above the output; gets hot: heatsink"],
        ["LM317", "Adjustable regulator: Uout = 1.25 × (1 + R2 / R1)", "R1 = 240 Ω, R2 = 2 kΩ: 11.7 V (sheet 46)"],
        ["NE555 / TLC555", "Oscillator, timer", "Tone of model E on sheet DIY18"],
    ], [2.6, 2.6, 2.8])]
    return s


def f44():
    s = Fiche("46", CH, "46", "Diode bridges: from AC to DC", "Rectify, smooth, regulate: four small circuits to power and protect", "calculations, circuits to be validated")
    s += [Note("The railway switch.", "Alternating current (mains after a transformer, dynamo, wind turbine) changes direction 50 times a second or more. Radio equipment wants direct current. "
               "The bridge is 4 diodes in a square: whichever way the current comes in, they always send it to the same output, + on one side, - on the other. "
               "A capacitor then smooths out the bumps, and a regulator holds the voltage steady.")]
    s += [Sp(2), Img("pont_diodes.png", width=FW, max_h=62 * mm, caption="The bridge (left) and the voltages (right): 12 V AC, then the bridge (peak minus 1.4 V), then smoothing by 4700 µF with 1 A drawn: about 2 V of ripple remains.")]
    s += [H("The calculations")]
    s += [Tab([
        ["Calculation", "Formula", "Example"],
        ["Smoothed voltage, no load", "U ≈ UAC × 1.41 - 1.4 V (two diodes)", "12 V transformer: 12 × 1.41 - 1.4 = 15.6 V; 15 V: 19.8 V"],
        ["Ripple", "ΔU ≈ I / (100 × C) (50 Hz mains)", "1 A and 4700 µF: 1 / (100 × 0.0047) = 2.1 V"],
        ["Capacitor", "C ≈ I / (100 × ΔU)", "1 A and 1 V of ripple: 10,000 µF"],
        ["Bridge losses", "2 diodes in series: 1.4 V (Schottky: about 0.8 V)", "At 1 A, the bridge dissipates 1.4 W"],
        ["Regulator heat", "P = (Uin - Uout) × I", "19.8 V down to 12 V at 1 A: 8 W, you need a large heatsink"],
    ], [1.8, 3.0, 3.2])]
    s += [CondPageBreak(60 * mm), H("Circuit 1: adjustable 12 V supply for the station")]
    s += [Tab([
        ["Part", "Choice", "Remark"],
        ["Transformer", "230 V to 15 V AC, 30 VA", "250 mA slow-blow fuse on the 230 V side"],
        ["Bridge", "Ready-made 4 A bridge, or 4 × 1N5408", "2 A fuse on the DC side"],
        ["Smoothing", "4700 µF 35 V + 100 nF", "As close as possible to the regulator"],
        ["Regulator", "LM317 on heatsink; R1 = 240 Ω; R2 = 2 kΩ + 500 Ω trimmer", "Adjustable from 11.7 to 14.3 V; 1.5 A at most"],
        ["Output", "10 µF + 100 nF, red and black terminals", "Set 12 V with no load using the multimeter before connecting the radio"],
    ], [1.6, 3.4, 3.0])]
    s += [H("The LM317: choosing R2 and wiring it")]
    s += [Tab([
        ["Voltage wanted", "3.3 V", "5 V", "9 V", "12 V", "13.8 V"],
        ["Calculated R2 (R1 = 240 Ω)", "394 Ω", "720 Ω", "1488 Ω", "2064 Ω", "2410 Ω"],
        ["Standard R2", "390 Ω", "680 + 39 Ω", "1.5 kΩ", "2 kΩ + trimmer", "2.4 kΩ"],
        ["Minimum input", "6.5 V", "8 V", "12 V", "15 V", "17 V"],
    ], [2.2, 1.1, 1.2, 1.1, 1.3, 1.1])]
    s += Bul([
        "R2 = R1 × (Uout / 1.25 - 1). The LM317 needs about 3 V more at the input than at the output, and heats by P = (Uin - Uout) × I (sheet 40).",
        "Safe wiring: 100 nF on the input, 10 µF on the output, 10 µF between the ADJ pin and ground (less ripple); a 1N4002 diode from output to input protects the regulator when the supply is switched off.",
        "<b>Two outputs</b>: two LM317s on the same bridge and the same smoothing capacitor, each with its own resistors (for example 13.8 V for the radio and 5 V for a module). Each one has its own heatsink.",
    ])
    s += [H("Circuit 2: USB charger from a bicycle dynamo")]
    s += Bul([
        "Hub dynamo (6 V, about 3 W) → bridge of 4 Schottky 1N5819 diodes → 1000 µF 50 V → step-down module (“buck” converter) that accepts 6 to 30 V and gives 5 V on USB.",
        "At high speed with no load, the dynamo can go above 20 V: add a 24 V TVS protection diode in parallel with the capacitor.",
        "Current only comes while you ride: charge a power bank (one that can charge and supply at the same time), then the radio from the power bank.",
    ])
    s += [H("Circuit 3: reverse polarity protection")]
    s += Bul([
        "<b>Bridge at the input</b>: the circuit works whichever way it is connected; it loses 1.4 V. Handy with salvaged wires that have no color.",
        "<b>One Schottky diode in series</b>: loses only 0.3 to 0.4 V; if the wires are reversed, nothing passes and nothing breaks.",
        "<b>A P-channel MOSFET</b>: almost no loss, but needs a few more components.",
    ])
    s += [H("Circuit 4: testing a salvaged bridge")]
    s += [P("Multimeter in diode mode (sheet 47): black probe on -, red probe on each ~ terminal: about 0.5 V. Red probe on each ~, black on +: about 0.5 V. "
            "The other way round: nothing (OL). A value close to 0 means a shorted diode: throw the bridge away.")]
    s += [Note("Bridge or ring?", "The mixer of the multiband radio (sheet DIY12) also uses 4 diodes, but wired as a ring, with transformers: it mixes two signals instead of rectifying. It is not a bridge, even if the drawing looks like one.")]
    s += [Note("Safety.", "Work only on the low-voltage side of the transformer; the 230 V stays in a closed box, with a fuse and an earth connection. Discharge large capacitors before touching them (sheet 43).")]
    return s


def f45():
    s = Fiche("47", CH, "47", "Measuring", "Multimeter, dummy load, RF power and other simple measurements", "usual methods")
    s += [H("The multimeter")]
    s += [Tab([
        ["Measurement", "How", "Warning"],
        ["DC voltage (V=)", "In parallel across the component or the supply", "Start with the highest range if the multimeter is not auto-ranging"],
        ["AC voltage (V~)", "In parallel", "Mains is dangerous: CAT II or III multimeter, probes in good condition"],
        ["Current (A)", "In series: you break the circuit and the multimeter closes it", "Red lead in the “A” socket; never in parallel across a battery, it is a short circuit"],
        ["Resistance (Ω)", "Circuit powered off, component unsoldered on one side if possible", "Other components distort the reading in circuit"],
        ["Continuity (beep)", "Wires, solder joints, paddle contacts (sheet DIY18)", "Powered off"],
        ["Diode", "Shows the voltage drop: 0.2 to 0.7 V the right way round", "Tests diodes, bridges (sheet 46) and transistor junctions"],
        ["Capacitance (F)", "On multimeters that have it", "Discharge the capacitor first"],
    ], [1.7, 3.2, 3.1])]
    s += [H("The dummy load: transmit without radiating")]
    s += Bul([
        "A dummy load is a 50 Ω resistor that replaces the antenna while testing a transmitter (model E on sheet DIY18, APRS or CW settings).",
        "<b>To build</b>: 20 metal-film (not wire-wound) 1 kΩ 2 W resistors in parallel = 50 Ω, about 40 W for a few seconds. For a handheld radio, 2 resistors of 100 Ω 3 W in parallel (50 Ω, 6 W) are enough.",
        "<b>Measuring power</b>: a Schottky diode and a 10 nF capacitor on the load give the peak voltage Up; P ≈ (Up + 0.3)² / 100. Example: 22.1 V measured gives about 5 W.",
        "Check with the analyzer (sheet 1): a good load gives an SWR close to 1 across the whole band used.",
    ])
    s += [H("Other useful measurements")]
    s += [Tab([
        ["Measurement", "Tool", "Sheet"],
        ["Antenna matching (SWR, impedance)", "NanoVNA", "1"],
        ["Frequency of an oscillator", "Monitoring receiver, SDR dongle, frequency counter", "3, DIY12"],
        ["Cleanliness of a transmission", "SDR dongle at a distance or behind a strong attenuator, never connected directly", "3"],
        ["Shape of an audio signal", "Oscilloscope, or the radio's AF Scope / AF Spectro app", "K18"],
        ["Capacity of a battery", "Charger-tester, USB power meter", "DIY16, DIY17"],
        ["AL value of an unknown toroid", "10 turns, measure L with the NanoVNA: AL = L (nH) / 100", "44"],
    ], [2.6, 4.4, 1.0])]
    return s


def f46():
    s = Fiche("48", CH, "48", "Soldering and tools", "Make a good solder joint, desolder, build cleanly for radio, and the minimum toolkit", "practical")
    s += [H("A good solder joint in four moves")]
    s += Bul([
        "<b>1. Prepare</b>: clean, tinned tip, clean parts, component held in place (helping hands, tape).",
        "<b>2. Heat</b> the pad and the lead together, 1 to 2 seconds.",
        "<b>3. Feed the solder</b> onto the hot part, not onto the tip; it should flow by itself around the lead.",
        "<b>4. Remove</b> the solder then the iron, without moving while it cools. The joint is smooth, a small cone; a dull gray ball is a “dry” joint to redo.",
    ])
    s += [Tab([
        ["Setting", "Leaded solder (60/40)", "Lead-free solder (SAC, SnCu)"],
        ["Melting point", "≈ 183 to 190 °C", "≈ 217 to 227 °C"],
        ["Tip temperature", "320 to 350 °C", "350 to 380 °C"],
        ["Look", "Shiny", "More matte, this is normal"],
    ], [2.4, 2.8, 2.8])]
    s += [H("Desoldering and repairing")]
    s += Bul([
        "<b>Desoldering braid</b> laid on the joint, iron on top: the solder rises into the braid. <b>Desoldering pump</b> for through-holes.",
        "Adding a little fresh solder (or flux) helps an old joint melt.",
        "Lithium cells are not soldered with an iron (sheet DIY17); handle sensitive parts (MOSFETs, integrated circuits) after first touching a ground.",
    ])
    s += [H("Building for radio")]
    s += Bul([
        "<b>Short wires</b> on HF: every centimeter adds a stray coil and capacitor.",
        "<b>Ground plane</b>: a piece of copper-clad circuit board serves as ground everywhere. Parts are soldered straight onto it (“dead-bug” building) or onto small glued pads (“Manhattan” building): ideal for the radios on sheets DIY11 and DIY12.",
        "<b>Metal box</b> connected to ground for an oscillator or a receiver: less drift and noise.",
    ])
    s += [H("The minimum toolkit")]
    s += [Tab([
        ["Tool", "Choice"],
        ["Soldering iron", "Regulated 40 to 60 W station, 2 mm chisel tip, stand and brass sponge"],
        ["Supplies", "0.8 mm flux-core solder, flux pen, desoldering braid and pump, heat-shrink tubing"],
        ["Hand tools", "Side cutters, wire strippers, flat pliers, precision screwdrivers, utility knife"],
        ["Checking", "Multimeter (sheet 47), magnifier or magnifying lamp, helping hands"],
        ["Going further", "Heat gun, drill and 1 mm bits, NanoVNA (sheet 1)"],
    ], [2.0, 6.0])]
    s += [Note("Safety.", "Safety glasses, fumes extracted or a well-aired room, iron always back on its stand. With leaded solder, wash your hands afterwards and do not eat at the bench.")]
    return s


def f47():
    s = Fiche("49", CH, "49", "Salvaging components", "What you find in discarded devices, how to test it, and what you must never open", "practical")
    s += [Note("In short.", "When you can no longer buy anything, broken devices become a shop. Always unplug the device long beforehand, discharge the capacitors (sheet 43), "
               "desolder cleanly (sheet 48) and test each part before reusing it (sheet 47).")]
    s += [Sp(2), H("Where to find what")]
    s += [Tab([
        ["Device", "What you salvage", "For which sheet"],
        ["Old radio set, car radio", "Variable capacitor, coils, ferrite rod, loudspeaker, potentiometers", "DIY11, DIY12, DIY13"],
        ["PC power supply, chargers", "Schottky diodes, MOSFETs, large capacitors, toroids, fan, colored wires", "44, 42"],
        ["Energy-saving bulbs, ballasts", "Small ferrite toroids, film capacitors, diodes", "42, 41"],
        ["Internet box, router, remote controls", "Cables, connectors, LEDs, small regulators, crystals", "43"],
        ["Laptop and vape batteries", "18650 cells (to be tested one by one)", "DIY17"],
        ["TV antenna cable", "75 Ω coax, connectors", "DIY02, DIY10"],
        ["Printer, scanner", "Motors, springs, rods and screws, small power supplies", "DIY18 (paddle)"],
        ["Bicycle", "Dynamo, cables, sleeves", "44"],
    ], [2.4, 4.0, 1.6])]
    s += [H("Recognize and test")]
    s += Bul([
        "<b>Toroids</b>: those in PC power supplies are often yellow and white (mix 26 iron powder): good for filtering DC and mains, poor on HF. Gray or black uncolored toroids are ferrite. Measure the AL with 10 turns (sheets 44 and 47).",
        "<b>Capacitors</b>: a swollen or leaking electrolytic goes in the bin; measure the capacitance if you can.",
        "<b>Diodes, bridges, transistors</b>: multimeter in diode mode (sheet 47); note the part number and look up the datasheet.",
        "<b>Lithium cells</b>: resting voltage of at least 2.5 V, capacity measured with a charger-tester, no deformation (sheet DIY17).",
    ])
    s += [Note("Never open.", "<b>Microwave oven</b> (deadly high-voltage capacitor, even unplugged), <b>tube television or monitor</b> (very high voltage), <b>camera flash</b> (300 V), "
               "<b>devices containing asbestos</b> or unknown liquids. Take discarded electronics to a recycling center afterwards.")]
    s += [Sp(2)] + NotesBox(3, "Personal notes (stock of salvaged parts, where from, tests)")
    return s


def story():
    import c_tores
    importlib.reload(c_tores)
    s = []
    for f in (f38, f39, f40, f41):
        s += f()
    s += c_tores.story()
    for f in (f43, f44, f45, f46, f47):
        s += f()
    return s
