# -*- coding: utf-8 -*-
"""Chapter 6a: transmitting and communication (two sheets)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    # ------------------------------------------------------------------ transmitting
    s += Fiche("r01", 8, "R01", "Transmitting: licences, licence-free bands and procedures", "Who may transmit on what, how to make a call and a distress message", "from memory, to be checked")
    s += [Note("In short.",
               "Listening is free; <b>transmitting is not</b>. Depending on the service, you need an amateur radio callsign (exam), an approved device or a certificate. "
               "In this guide, transmitting is about <b>being heard at the right time with the right means</b>: a short-range licence-free band, or HF with a callsign. "
               "The values on this sheet are rough figures for France: check the rules in force (ANFR, the French frequency agency; ARCEP, the telecoms regulator) before transmitting.")]
    s += [Sp(3), H("Who may transmit where"), Img("emission_services.png", width=FW, max_h=70 * mm, caption="Rough overview of the services: in green, approved devices without a licence; in red, a callsign is needed; in grey, a certificate and dedicated equipment.")]
    s += [H("Licence-free services"), Tab([
        ["Service", "Frequencies", "Usual limits", "Remember"],
        ["PMR446", "446.0 to 446.2 MHz, 16 analog channels (32 digital)", "0.5 W, fixed antenna, no repeaters", "Off-the-shelf walkie-talkie, a few hundred meters to a few km (sheet 11)"],
        ["LPD433", "433.075 to 434.775 MHz, 69 channels", "10 mW", "Very short range; approved devices only (sheet 11)"],
        ["CB", "26.965 to 27.405 MHz, 40 channels", "AM: 1 W carrier (4 W peak); FM: 4 W; SSB: 12 W peak (to be checked)", "Channel 9: emergency by convention, channel 19: road (sheet 24)"],
        ["LoRa, Meshtastic, MeshCore", "433 MHz and 868 MHz (licence-free bands)", "Limited power and transmit time", "Mesh network for short messages (sheets 20 and 21)"],
        ["Wi-Fi, Bluetooth", "2.4 and 5 GHz", "Limited power, approved devices", "Sheet 22"],
    ], [1.3, 2.4, 2.1, 2.4]), Sp(2)]
    s += [Note("No transmitting with the UV-K1 or UV-K5 V3 on these services.",
               "These radios can transmit far beyond the amateur bands with an unlocked firmware, but <b>they are not approved devices</b> for PMR446, CB or the marine and aviation bands. "
               "With them, only transmit on the amateur bands and with a callsign. For licence-free bands, use a device made for them.")]
    s += [H("Becoming a radio amateur (ham)")]
    s += Bul([
        "<b>Exam</b>: questions on regulations and technique, taken with the ANFR; once you have the certificate, a personal <b>callsign</b> is assigned and gives you the right to transmit on the amateur bands (sheet 9).",
        "<b>What it opens up</b>: VHF/UHF (2 m and 70 cm) in FM with repeaters and APRS (sheet 29), HF in voice, CW (sheet 39) and digital modes (sheet 26), satellites. Power and sub-bands depend on the licence class.",
        "<b>Why prepare it now</b>: it is the only legal way to transmit on the amateur bands: in VHF/UHF with a radio like the UV-K1 (which only receives on HF), and in HF with an HF transceiver. The amateur emergency nets (3760, 7110 and 14,300 kHz) are already organized (sheet 24).",
    ])
    s += [H("Two other routes: ADRASEC and marine VHF")]
    s += Bul([
        "<b>ADRASEC</b> (Association départementale de radioamateurs au service de la sécurité civile, a county-level association of radio amateurs serving civil protection): a network of volunteer radio amateurs, grouped in the FNRASEC (their national federation), which provides emergency radio links when other networks are down, supports the prefecture during crises and exercises, and helps, at the request of the authorities, to search for distress beacons (121.5 and 406 MHz). You must be a radio amateur to serve; contact the association in your département to find out how to join.",
        "<b>Marine VHF and CRR</b>: the <b>certificat restreint de radiotéléphoniste (CRR, the short-range radio operator's certificate)</b> is a certificate taken with the ANFR that gives you the right to use a marine VHF (channel 16, DSC call: sheet 17). It comes with an <b>MMSI</b> number and a ship station licence, issued by the ANFR. The exact rules (who must hold the certificate, handhelds) have changed: check them on the ANFR website before buying a VHF.",
        "<b>Listening</b> to marine VHF needs nothing: only transmitting requires the certificate.",
    ])
    s += [H("Distress, urgency, safety")]
    s += [Note("Basic rule.",
               "In real distress (grave and immediate danger), any means is allowed to call for help: this is a principle of the Radio Regulations. Outside distress, <b>never</b> transmit on the distress frequencies (121.5; 156.8; 243; 406 MHz; 2182 kHz), and never fake an alert (sheets 24 and 25).")]
    s += [Tab([
        ["Signal", "When", "Example opening"],
        ["MAYDAY", "Distress: grave and immediate danger to a life or a vessel", "“MAYDAY, MAYDAY, MAYDAY. This is…”"],
        ["PAN-PAN", "Urgency: serious situation but no immediate danger", "“PAN-PAN, PAN-PAN, PAN-PAN. All stations…”"],
        ["SÉCURITÉ", "Safety notice (weather, danger to navigation)", "“SÉCURITÉ, SÉCURITÉ, SÉCURITÉ. All stations…”"],
    ], [1.2, 3.8, 3.0])]
    s += [H("Making a voice distress message")]
    s += Bul([
        "<b>1.</b> MAYDAY three times, then “THIS IS” and your name or callsign three times, then MAYDAY and your name once.",
        "<b>2.</b> <b>Where</b>: position (coordinates, or a known landmark: road, kilometer marker, named place) and, if possible, your GPS position (sheet 23).",
        "<b>3.</b> <b>What</b>: nature of the distress (injured, lost, fire, breakdown), help needed, number of people.",
        "<b>4.</b> Useful information (weather, condition, color or sign to spot you), then “OVER”.",
        "<b>5.</b> Repeat at regular intervals, changing means: a call that gets no answer must move to the next level of the plan (sheet R02). Radio silence “SEELONCE MAYDAY” is imposed by the station running the rescue: respect it.",
    ])
    s += [H("Good practice when transmitting")]
    s += Bul([
        "<b>Listen before you transmit</b>: is the frequency free? In AM and SSB, wait a few seconds.",
        "<b>Short and clear</b>: who I am calling, who I am, what I want. Spell what matters (names, callsigns, coordinates) with the phonetic alphabet (sheet 39).",
        "<b>Key words</b>: “THIS IS” (I am), “OVER” (I am waiting), “RECEIVED” (I understood), “SAY AGAIN” (repeat), “OUT” (end of exchange).",
        "<b>Discretion</b>: no private names or sensitive places on a frequency open to all; radio is public.",
        "<b>Minimum power</b>: just enough to be heard: you save the battery (sheet DIY16) and bother others less.",
    ])
    s += [Sp(3)] + NotesBox(3, "Personal notes (callsign, licence class, exam date)")

    # ------------------------------------------------------------------ communication plan
    s += Fiche("r02", 8, "R02", "Crisis communication plan: the PACE method", "Who calls whom, on what, at what time, and how to move to the next means", "method, to be adapted")
    s += [Note("In short.",
               "A good communication plan fits on one page and is prepared <b>before</b> the crisis. The <b>PACE</b> method (Primary, Alternate, Contingency, Emergency) sets out four ranked means; when one stops working, you move to the next. "
               "The plan says <b>who</b>, <b>what</b> (the means), <b>when</b> (the listening time) and <b>where</b> (the frequency or channel).")]
    s += [Sp(3), Img("pace_echelle.png", width=FW, max_h=60 * mm, caption="The PACE method: never depend on a single means. Ranges are rough figures.")]
    s += [H("An example four-level plan"), Tab([
        ["Level", "Means", "Frequency / channel", "Range", "Sheets"],
        ["P: Primary", "Phone, SMS, messaging", "Mobile network or Wi-Fi", "As long as the network works", "22"],
        ["A: Alternate", "PMR446 or CB", "PMR channel 1 (to agree), CB channel 19 or another agreed channel", "A few hundred m to a few km", "11, 8"],
        ["C: Contingency", "Amateur VHF/UHF; Meshtastic / MeshCore", "145.500 MHz (FM calling) or 433.500 MHz; agreed Meshtastic channel", "5 to 50 km, more with a repeater or a mesh network", "9, 20, 21, 29"],
        ["E: Emergency", "HF (NVIS, with an HF transceiver: the UV-K1 only receives on HF); 406 MHz distress beacon if life is in danger", "7110 kHz (LSB) by day, 3760 kHz at night, 14,300 kHz (USB)", "Up to several hundred km (NVIS) or worldwide (DX)", "1, 9, 24, 25"],
    ], [1.1, 1.8, 2.6, 1.8, 0.7]),
          P("The frequencies in the “Contingency” and “Emergency” rows come from the amateur emergency nets (sheet 24): they assume a callsign. Without a callsign, stay on levels P and A, and on the licence-free means of level C (Meshtastic).", st_cap), Sp(2)]
    s += [H("Preparing the plan")]
    s += Bul([
        "<b>Who</b>: list the people to reach (family, neighbors, group), with <b>a role</b> (“relay station”, “listener”) and each person's radio.",
        "<b>Same settings for everyone</b>: same frequency, same mode, same sub-tone (CTCSS); write them on a laminated card kept with the radio and on a sheet of paper kept next to the radio (sheet 2).",
        "<b>Listening windows</b>: a simple example, 10 minutes of listening at fixed times (for example 8:00, 12:00 and 18:00). Outside the windows, save the battery (sheet DIY16). If no one answers, try again at the next window, then move to the next level.",
        "<b>Meeting point</b>: an agreed fallback place if all radios go quiet.",
        "<b>Password</b>: a recognition word or phrase, to be sure you are talking to the right person.",
        "<b>Practice</b>: a test of each level every month; a plan never tested fails on the day you need it.",
    ])
    s += [H("A standard four-line message")]
    s += [Tab([
        ["Line", "Content", "Example"],
        ["1. Who", "My name or callsign, and who I am talking to", "“Base, this is Alpha One”"],
        ["2. Where", "My location or position", "“At the north fallback point, safe and sound”"],
        ["3. Status and need", "Health, urgent need", "“Two people, one slightly injured, need water”"],
        ["4. Next", "Next listening time and fallback means", "“Next listening at 18:00, PMR channel 1 then 145.500”"],
    ], [1.2, 3.4, 3.4]), Sp(2)]
    s += [H("Plan to fill in")]
    s += [Tab([
        ["Level", "Means", "Frequency / channel", "Listening times", "Who"],
        ["P: Primary", "<br/><br/>", "", "", ""],
        ["A: Alternate", "<br/><br/>", "", "", ""],
        ["C: Contingency", "<br/><br/>", "", "", ""],
        ["E: Emergency", "<br/><br/>", "", "", ""],
    ], [1.2, 2.0, 2.2, 1.6, 1.0])]
    s += [Note("Net and control station.", "For a group of more than three people, a <b>control station</b> (“base”) runs the exchange: it calls each station in turn, writes down what is said, relays important messages and decides when to move to the next level. "
                "The others only speak when called, except in an emergency.")]
    s += [Sp(3)] + NotesBox(3, "Personal notes (group members, tests, remarks)")
    return s
