# -*- coding: utf-8 -*-
"""Sheet DIY17: 12 V battery built from 18650 cells."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("diy17", 10, "DIY17", "12 V battery with 18650 cells", "A 3S4P pack with protection, motorcycle terminals, USB-A and USB-C outputs, charge controller and display", "build to be checked")
    s += [Note("In short.",
               "Twelve 18650 cells arranged as <b>3 groups in series of 4 cells in parallel (3S4P)</b> make a <b>12 V</b> battery (11.1 V nominal, 12.6 V full) of about <b>130 Wh</b> with 3 Ah cells (12 Ah × 11.1 V). "
               "A <b>BMS</b> protects it, <b>motorcycle terminals</b> make it easy to connect, a module converts to <b>USB-A and USB-C</b>, a <b>charge controller</b> recharges it from the mains or the sun, and a <b>display</b> shows voltage and temperature. "
               "This build involves lithium cells: read the “Safety” part before you start (principles: sheet DIY16).")]
    s += [Sp(3), H("Overall diagram"),
          Img("pack_18650.png", width=FW, max_h=96 * mm, caption="Block diagram: everything goes through the BMS; the charge controller and the outputs connect to the same bus (+ and −) as the terminals.")]
    s += [H("How many cells: choosing the pack"), Tab([
        ["Pack", "Cells", "Capacity (3 Ah cells)", "Energy (≈ 11.1 V)", "Runtime at 1 W", "Suggested continuous current"],
        ["3S2P", "6", "6 Ah", "≈ 67 Wh", "≈ 67 h", "up to 4 A"],
        ["3S4P", "12", "12 Ah", "≈ 133 Wh", "≈ 133 h", "up to 8 A"],
        ["3S6P", "18", "18 Ah", "≈ 200 Wh", "≈ 200 h", "up to 12 A"],
    ], [0.9, 0.9, 1.7, 1.4, 1.5, 1.6]),
          P("Calculation: energy (Wh) = voltage × capacity (Ah); runtime (h) = energy ÷ power drawn (sheet DIY16). Suggested current: about 2 A per cell for salvaged cells, to be adjusted to the datasheet if you know it. Real runtimes are shorter (converter losses, cell age).", st_cap), Sp(2)]
    s += [Note("A “12 V” battery in 3S.", "A 3S Li-ion goes from 9 V (empty) to 12.6 V (full): most 12 V devices accept it, but not all. For a true, stable 12 V range, use 4 LiFePO4 cells in series (4S, 12.8 V nominal, 14.6 V full) with a LiFePO4 BMS and charger; the build stays the same, only the charge voltage and the BMS change.")]

    s += [PageBreak(), H("Parts")]
    s += [Tab([
        ["Item", "Suggested choice", "Remark"],
        ["18650 cells", "12 cells of the same model, same capacity, same age", "Test each cell with a charger-tester; reject swollen or dented cells, or those with too little capacity (less than 60% of the rated value)"],
        ["Holders or nickel strip", "Spring holders (no soldering) or pure nickel strip, spot-welded", "Never put the soldering iron directly on a cell: the heat damages it. Spot welding needs a dedicated welder"],
        ["3S BMS", "3S Li-ion BMS with balancing, 20 to 30 A", "Choose a model with overcharge, deep discharge, overcurrent and short-circuit protection"],
        ["Charge controller", "12.6 V mains supply with current limiting (CC/CV), or MPPT solar controller set for a 3S lithium battery", "Never a lead-acid charger: 14.4 V means 4.8 V per cell, overcharge and fire risk"],
        ["Fuse", "Blade or glass fuse holder, 15 A (to be adjusted)", "On the positive wire, as close as possible to the BMS"],
        ["Switch", "20 A toggle switch, or battery isolator", "Disconnects the battery during transport"],
        ["Motorcycle terminals", "Two M6 screw terminals (red and black), or ring-lug plates", "Placed on top of the case, with caps"],
        ["USB converter", "12 V to USB-A and USB-C (PD) module, 3 A or more", "Ready-made “cigarette lighter” modules are the safest; check the input range (9 to 30 V)"],
        ["Voltage + temperature display", "LCD voltmeter with NTC probe (two-wire model, 4 to 30 V) or small microcontroller with screen", "Probe stuck in the middle of the pack, touching the cells (see below)"],
        ["Cables", "1.5 to 2.5 mm² cross-section depending on current, crimped lugs", "The higher the current, the larger the cross-section must be"],
        ["Case", "Plastic or wooden case, with insulating paper between the cells", "Ventilation and protected cable entries"],
    ], [1.5, 3.0, 3.5]), Sp(2)]
    s += [H("Step-by-step build")]
    s += Bul([
        "<b>1. Sort and test</b>: charge all the cells, measure their resting voltage (they must be within 0.05 V of each other before putting them in parallel) and their capacity if your charger can do it.",
        "<b>2. Form the 3 groups</b>: 4 cells <b>facing the same way</b> in parallel (all + together, all − together) for each group. A group gives 3.7 V.",
        "<b>3. Put them in series</b>: the − of one group to the + of the next, with nickel strip or a thick wire. The pack then gives 11.1 V.",
        "<b>4. Wire the BMS</b>: balance wires on the pack − (B−), between the groups (B1, B2) and on the + (B+), <b>in the order given in the leaflet</b>; the BMS output (P− and the pack +) forms the bus. Follow the diagram for your model.",
        "<b>5. Fuse then switch</b> on the positive wire, then the <b>motorcycle terminals</b>.",
        "<b>6. Connect the charge controller</b> to the bus (+ and −) or to a dedicated connector: same wire as the output, charging goes through the BMS.",
        "<b>7. Add the outputs</b>: the USB converter and the display on the bus, after the switch, with a small fuse if possible.",
        "<b>8. Temperature probe</b>: stick it in the middle of the pack, touching the cells, with heat-resistant tape.",
        "<b>9. First tests</b>: measure the open-circuit voltage (around 11 to 12.6 V depending on charge), then connect a small load (an indicator lamp, a low-power device) before the radio.",
    ])
    s += [H("Voltage and temperature display")]
    s += Bul([
        "<b>Voltage</b>: a two-wire LCD voltmeter (4 to 30 V) connects directly to the terminals; it shows the approximate state of charge. Reference points for a 3S Li-ion pack: 12.6 V full, about 11.1 V at half charge, 9.6 V to 10 V almost empty (the BMS cuts off lower).",
        "<b>Temperature</b>: a 10 kΩ NTC probe stuck on the cells, read by a small display or a microcontroller (like the ESP32 of sheet DIY13). It is used to spot abnormal heating. Reference points: when charging, above 45 °C, stop; when discharging, above 60 °C, stop; no charging below 0 °C (usual values, to be checked on the cell datasheet).",
        "<b>A more complete option</b>: an ESP32 with an OLED screen reads the voltage through a voltage divider (two resistors) and the NTC probe, and shows both; it can also cut the outputs if the temperature gets too high. Only for those who can program.",
    ])
    s += [H("Charge controller")]
    s += Bul([
        "<b>Mains</b>: a 12.6 V (CC/CV) supply with current limiting; do not charge at more than 0.5 C (about 6 A for a 12 Ah pack), 2 to 4 A is gentler on the cells.",
        "<b>Solar</b>: an MPPT solar controller set for a 3S lithium battery (end of charge at 12.6 V, float and equalization disabled); choose a model that lets you set the voltages by hand, many cheap controllers only have lead-acid profiles; a 20 to 50 W panel is fine for slow recharging (sheet DIY16).",
        "<b>The BMS does not replace the controller</b>: it cuts off in case of overcharge, but it is the controller that must stop charging at the right level.",
    ])
    s += [H("Safety")]
    s += [Note("Lithium cells can catch fire.", "A short circuit, an overcharge or a damaged cell can cause overheating and a fire. Work on a non-flammable surface, without metal jewelry, and keep a bucket of sand or a suitable fire extinguisher within reach.")]
    s += Bul([
        "<b>Matched cells</b>: same model, same capacity, same state of charge. Do not mix new and old ones.",
        "<b>No damaged cells</b>: torn wrapper, dent, leak or abnormal heating: set it aside and isolate it.",
        "<b>Insulation</b>: insulating paper between the cells and the case, covered lugs, no bare wire near the terminals.",
        "<b>Fuse and BMS</b>: always, as close to the pack as possible. Never bypass the BMS.",
        "<b>Supervised charging</b>: first charge and first cycles under supervision, never in a bag or on fabric.",
        "<b>Current</b>: do not draw more than the pack's suggested current. A radio or an SDR dongle uses very little; a heater or a 230 V inverter does not.",
        "<b>Storage</b>: around 3.7 V per cell (50% charge) in a cool place, and check the voltage from time to time.",
    ])
    s += [Sp(3)] + NotesBox(4, "Personal notes (cells tested, measured capacity, BMS used, consumption measurements)")
    s += [P("To go further: basic formulas (sheet 40), voltage divider and thermistor (sheets 40 and 42), soldering (sheet 48), salvaged cells (sheet 49).", st_cap)]
    return s
