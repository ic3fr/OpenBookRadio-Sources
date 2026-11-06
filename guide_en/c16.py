# -*- coding: utf-8 -*-
"""Chapter 10: overview sheet (DIY01), baluns (DIY02), then one sheet per antenna (DIY03 to DIY10)."""
from lib import *
import cap

_items = cap.capture("c1b", "body")
_sec = cap.sections(_items)


def _sect(prefix):
    for k, v in _sec.items():
        if k.startswith(prefix):
            return k, v
    raise KeyError(prefix)


def _tabs(name_part):
    return [x[1] for x in _sec[""] if False]


# components: (quantity / size, remark) per antenna
ANT = [
    ("DIY03", "1. ", "Antenna no. 1: V dipole", "137 MHz · easy", [
        ["Radiating elements", "2 × 51.8 cm (λ/4 × 0.95)", "copper wire Ø 2 mm or aluminum rod, spread at 120°"],
        ["Insulating center support", "1", "PVC, treated wood or plastic box; feed point in the center"],
        ["Chassis connector", "1", "SO-239 or BNC, center conductor on one element, ground on the other"],
        ["50 Ω coax", "5 to 10 m", "RG58; 5 turns of Ø 15 cm at the output (choke)"],
        ["Mast or tube", "1", "PVC, 1.5 to 2 m, clear view of the sky"],
        ["Cable ties, heat-shrink, silicone", "as needed", "protect the solder joints from water"],
    ]),
    ("DIY04", "2. ", "Antenna no. 2: quarter-wave vertical", "VHF to UHF · easy", [
        ["Radiating element", "1 × λ/4 × 0.95", "51.8 cm at 137 MHz; 49.1 cm at 145 MHz; 16.4 cm at 433 MHz"],
        ["Radials", "4 × λ/4", "copper wire or rod, sloping 45° downwards"],
        ["Chassis connector", "1", "SO-239, BNC or SMA; element on the center conductor, radials on ground"],
        ["50 Ω coax", "short (1 to 5 m)", "RG58"],
        ["Mast, plate or metal roof", "1", "holds the connector; for the UV-K1 alone, the element screws on via SMA"],
        ["Heat-shrink, silicone", "as needed", "protects the solder joints"],
        ["ADS-B 1090 MHz (variant)", "element 6.5 cm, radials 7 cm", "on a piece of circuit board or a metal plate"],
    ]),
    ("DIY05", "3. ", "Antenna no. 3: J-pole", "137 to 162 MHz · medium", [
        ["Copper tube (or stiff wire)", "≈ 3λ/4 in total", "e.g. at 145 MHz: stub 49.1 cm + radiator 98.2 cm (total 147 cm)"],
        ["Fittings", "1 × 180° elbow (or 2 × 90°) + 1 tee", "solder copper; bend into a J: short side λ/4, long side λ/2"],
        ["End cap", "1", "closes the top of the tube"],
        ["Connector or coax cable", "1", "SO-239, or coax soldered directly; feed point 3 to 6 cm from the bottom, to be adjusted"],
        ["PVC mast and clamps", "1", "away from metal objects"],
        ["Heat-shrink, silicone", "as needed", "protects the feed point solder joint"],
        ["Antenna analyzer (nanoVNA)", "1, for tuning", "without one: listen to a beacon or a known signal"],
    ]),
    ("DIY06", "4. ", "Antenna no. 4: half-wave wire (EFHW)", "HF 3 to 30 MHz · medium", [
        ["Radiating wire", "20.1 m for 40 m", "39.0 m for 80 m; 10.0 m for 20 m; insulated copper wire"],
        ["49:1 impedance transformer (unun)", "1", "FT140-43 or FT240-43 toroid; 3 turns / 21 turns for 80 m, 2 / 14 possible from 40 m up (calculation: sheet 44)"],
        ["Waterproof box", "1", "houses the unun"],
        ["Chassis connector", "1", "SO-239 on the box"],
        ["Counterpoise", "2 to 3 m", "wire connected to the unun ground; or ferrites on the coax"],
        ["Insulators and rope", "2 + 2", "to stretch the wire 5 m high or more, sloping"],
        ["50 Ω coax", "depends on distance", "RG58; RG213 beyond 10 m"],
    ]),
    ("DIY07", "5. ", "Antenna no. 5: “CJU” (loop and rod)", "~435 MHz · medium", [
        ["Copper wire Ø 2 mm", "232 × 107 mm loop + 336 mm rod", "loop perimeter ≈ 678 mm"],
        ["Parallel insulating supports", "2", "rod 50 mm below the loop; wood, PVC or rigid plastic"],
        ["Connector", "1", "BNC, SMA or SO-239 depending on the radio"],
        ["50 Ω coax", "short", "RG58 or thinner and flexible for hand use"],
        ["Handle", "1", "PVC tube or wooden handle"],
        ["Solder, heat-shrink", "as needed", "waterproof solder joints"],
    ]),
    ("DIY08", "6. ", "Antenna no. 6: “IOio” (EA4CYQ)", "145 and 435 MHz · hard", [
        ["PVC tube Ø 25 mm", "1", "hand-held boom"],
        ["VHF loop + reflector rod", "loop 705 × 324 mm", "copper wire or tube"],
        ["UHF loop + reflector rod", "loop 238 × 108 mm", "copper wire or tube"],
        ["Copper clamps", "per plan", "mount the elements on the tube and make contact"],
        ["RG223 cable", "per plan", "double shielded; one feed line per loop"],
        ["V/U duplexer", "1", "combines both bands onto a single cable"],
        ["Connectors", "2 to 3", "depending on the duplexer and cable (N, BNC or SMA)"],
    ]),
    ("DIY09", "7. ", "Antenna no. 7: EA1HBX SATCOM", "240 to 290 MHz · medium", [
        ["Copper or aluminum plates", "4 × 25.4 × 3.81 cm", "form two crossed dipoles"],
        ["RG59 cable (75 Ω, vf 0.66)", "2 pieces: 34.3 cm and 8.89 cm", "center conductors and braids joined at the connector"],
        ["N connector", "1", "mounted on the support"],
        ["Cross-shaped insulating support", "1", "PVC or wood, to hold the four plates"],
        ["Screws, solder, heat-shrink", "as needed", "sizes taken from the plan, not recalculated: check the phasing"],
    ]),
    ("DIY10", "8. ", "Antenna no. 8: I6IBE turnstile", "255.55 MHz · hard", [
        ["Brass rods Ø 2 mm", "2 dipoles of 58.5 cm", "crossed on a circuit-board hub"],
        ["Reflectors", "2 × 62 cm, crossed", "19.7 cm behind the dipoles"],
        ["Wooden boom", "1", "carries the dipoles and reflectors"],
        ["RG58 cable", "2 pieces: 19.3 cm and 38.9 cm", "the 19.6 cm difference = λ/4 in the cable: 90° phase shift"],
        ["75 Ω TV cable", "2 × 23.44 cm", "in parallel, back to the connector"],
        ["SO-239 connector", "1", "output to the 50 Ω coax"],
        ["Circuit-board hub", "1", "holds the solder joints of the four center conductors"],
    ]),
]


def story():
    s = []
    # --- 42: overview
    s += Fiche("diy01", 10, "DIY01", "Antennas to build: overview", "Choosing a plan, lengths to cut, equipment and safety", "calculated plans, to be tuned")
    s += [x for x in _items_for_overview()]
    import c18, importlib
    importlib.reload(c18)
    s += c18.story()
    # --- 43 to 50
    for key, pref, title, sub, comps in ANT:
        k, v = _sect(pref)
        s += Fiche(key.lower(), 10, key, title, sub, "plan to be tuned")
        if key == "DIY07":
            s += _render(_sect("B. ")[1])
        for it in v:
            if it[0] == "I":
                s += [Img(*it[1], **dict(it[2], max_h=88 * mm))]
            elif it[0] == "B":
                s += Bul(it[1])
        s += [H("Components needed"),
              Tab([["Component", "Quantity / size", "Remark"]] + comps, [2.7, 2.3, 3.0]), Sp(2),
              P("List drawn up from the plan: check part numbers and quantities before buying.", st_cap), Sp(2)]
        s += NotesBox(5, "Personal notes (equipment used, tuning, SWR measurements)")
    return s


def _render(items):
    out = []
    for it in items:
        t = it[0]
        if t == "H":
            out.append(H(it[1]))
        elif t == "T":
            out.append(Tab(it[1], it[2]))
        elif t == "N":
            out.append(Note(it[1], it[2]))
        elif t == "P":
            out.append(P(it[1]) if it[2] is None else P(it[1], it[2]))
        elif t == "S":
            out.append(Sp(it[1]))
        elif t == "B":
            out += Bul(it[1])
        elif t == "C":
            out.append(Code(it[1]))
    return out


def _items_for_overview():
    out = []
    out += _render(_sec[""])
    # Section lookup by position, so it works whatever the language of c1b headings:
    # keys[1] = "which antenna to choose"; sections after "8. ..." = lengths, other antennas, equipment.
    keys = list(_sec)
    out += _render([("H", keys[1])] + _sec[keys[1]])
    last = max(i for i, k in enumerate(keys) if k.startswith("8. "))
    for k in keys[last + 1:]:
        out += _render([("H", k)] + _sec[k])
    return out
