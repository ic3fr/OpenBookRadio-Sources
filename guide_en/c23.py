# -*- coding: utf-8 -*-
"""Off-grid power sheet (DIY chapter)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("diy16", 10, "DIY16", "Off-grid power: batteries and solar", "Keep the radio and its accessories running when the mains power stops", "orders of magnitude, to be measured")
    s += [Note("In short.",
               "A radio without power is useless. You need to know <b>how much</b> each device <b>uses</b>, <b>how many Wh</b> you store, and <b>how you recharge</b>. The basic rule: runtime (h) = capacity (Wh) ÷ power (W). "
               "For the capacity in Wh, multiply the battery voltage by its capacity in Ah: a 3.7 V, 3 Ah battery holds 11 Wh.")]
    s += [Sp(3), H("How much each device uses"), Tab([
        ["Device", "Approximate power", "Remark"],
        ["UV-K1 listening", "About 0.3 to 1 W", "More with the screen on and the speaker loud; measure it on your radio"],
        ["UV-K1 transmitting", "10 to 20 times more than listening", "Transmitting is very power-hungry: keep it short (sheet R01)"],
        ["Si4732 + ESP32 + screen radio", "About 0.3 to 0.8 W", "Sheets DIY13 and DIY15"],
        ["RTL-SDR dongle", "About 1 to 1.5 W (USB 5 V)", "Not counting the computer or the smartphone (sheet 3)"],
        ["Single-board computer (Raspberry Pi type)", "About 3 to 6 W", "Depends on the model and the load"],
        ["Smartphone charging", "5 to 15 W", "It uses much less on standby"],
        ["GNSS module (sheet 23)", "About 0.1 W", "Very low"],
    ], [2.2, 2.2, 3.6]),
          P("These values are orders of magnitude: a cheap USB power meter gives the real consumption of each device.", st_cap), Sp(2)]
    s += [Img("alim_autonomie.png", width=FW * 0.62, max_h=64 * mm, caption="Example: a 20 Wh battery powers 1 W for 20 hours, and 5 W for 4 hours.")]
    s += [H("Which battery to choose"), Tab([
        ["Type", "Voltage", "Strengths", "Weaknesses"],
        ["Lithium-ion (18650, radio pack)", "3.7 V per cell", "Light, high energy, very common; TP4056 charge module for one cell (sheet DIY13)", "Sensitive to short circuits, overcharging and cold; needs protection"],
        ["LiFePO4", "3.2 V per cell", "Very durable (thousands of cycles), safer", "A little heavier, lower voltage"],
        ["NiMH (rechargeable AA cells)", "1.2 V per cell", "Easy to find, no electronic protection", "Self-discharges: choose “low self-discharge”"],
        ["12 V lead-acid (car battery or AGM)", "12 V", "Rugged, cheap, large reserve", "Heavy; does not like deep discharges (stay above 50 % charge)"],
    ], [2.0, 1.2, 3.0, 2.6])]
    s += [H("Recharging with the sun"), Img("alim_chaine.png", width=FW, max_h=48 * mm, caption="Solar power chain: the fuse protects the battery and the wires from a short circuit.")]
    s += Bul([
        "<b>Panel</b>: a 5 to 20 W panel is enough for a listening station. Point it south (in the northern hemisphere), tilted, with no shade, even partial (shade on one cell makes output drop).",
        "<b>Energy per day</b> ≈ panel power × equivalent full-sun hours × 0.6 (losses). In winter at our latitudes, count only a few equivalent hours, and fewer in cloudy weather.",
        "<b>Charge controller</b>: essential. The <b>MPPT</b> type gets more energy than the PWM type, especially with a large panel; for 5 to 20 W, PWM is enough. Use the one that matches your battery (lead-acid, lithium).",
        "<b>5 V output</b>: a USB converter (buck module or 12 V car-to-USB charger) powers the radio, the smartphone or the SDR dongle.",
        "<b>Hand-crank dynamo, generator</b>: last-resort solutions, noisy or inefficient.",
    ])
    s += [H("Safety")]
    s += Bul([
        "<b>Fuse</b> on the positive wire, close to the battery: rating a little above the circuit's maximum current.",
        "<b>Polarity</b>: mark red and black, solder or clamp firmly; a reversed wire can destroy the radio.",
        "<b>Lithium</b>: never short-circuit it, never charge it unattended or in a bag; use protected cells or a protection module, and store them away from heat. A swollen or hot cell must be removed and isolated.",
        "<b>Listening first</b>: save the battery by lowering the backlight and the volume, turning off what is not needed, and only monitoring at the times in the plan (sheet R02).",
    ])
    s += [P("To build a 12 V battery with 18650 cells (motorcycle terminals, USB, display), see sheet DIY17."), Sp(3)] + NotesBox(3, "Personal notes (batteries owned, panels, measured consumption)")
    s += [P("To go further: power and energy formulas (sheet 40), diode bridges and dynamo charger (sheet 46), measuring a battery (sheet 47).", st_cap)]
    return s
