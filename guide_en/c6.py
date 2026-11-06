# -*- coding: utf-8 -*-
from lib import *


def story():
    s = []
    # ---------------------------------------------------------------- SHEET 24
    s += Fiche("24", 5, "24", "Emergency frequencies", "Listenable from 1 kHz to 20 GHz: frequency, modulation, coding, listening with the UV-K1 or UV-K5 V3", "from memory, to be checked")
    s += [Note("Reading the table.",
               "<b>Direct</b>: voice can be heard as is (AM, FM, SSB). <b>External decoding</b>: you hear data sounds to feed to a decoder (PC, smartphone, SDR). "
               "<b>Detection only</b>: a burst or a pulse, with no readable content. <b>Not listenable</b>: encrypted or out of reach of a common receiver."),
          Sp(3)]
    hdr = ["Frequency", "Modulation", "Coding / format", "Use", "Listening"]
    W5 = [1.7, 1.2, 2, 2.2, 0.9]
    s += [Tab([hdr,
        ["LF, MF AND HF (30 kHz to 30 MHz): nothing listenable below 457 kHz", "", "", "", ""],
        ["457 kHz", "OOK", "Short pulse about every second", "Avalanche transceivers: avalanche victim detectors", "Detection only"],
        ["500 kHz", "A1A (CW)", "Morse", "Former distress frequency, dropped in 1999", "Historical"],
        ["518 · 490 · 4209.5 kHz", "FSK 100 bd, 170 Hz", "SITOR-B, 7 units", "NAVTEX: notices, relayed distress and SAR (sheet 17)", "External decoding"],
        ["2174.5 kHz", "FSK 100 bd", "NBDP (radio telex)", "MF teleprinter distress", "External decoding"],
        ["2182 kHz", "SSB, USB", "Voice", "MF distress and calling", "Direct"],
        ["2187.5 kHz", "FSK 100 bd", "DSC (ITU-R M.493)", "MF digital alert (sheet 17)", "External decoding"],
        ["3023 · 5680 kHz", "SSB, USB", "Voice", "On-scene SAR, aircraft and ships", "Direct"],
        ["4125 · 6215 · 8291 · 12290 · 16420 kHz", "SSB, USB", "Voice", "HF maritime voice distress (4125 also SAR)", "Direct"],
        ["4177.5 · 6268 · 8376.5 · 12520 · 16695 kHz", "FSK 100 bd", "NBDP", "HF teleprinter distress", "External decoding"],
        ["4207.5 · 6312 · 8414.5 · 12577 · 16804.5 kHz", "FSK 100 bd", "DSC", "HF DSC alerts, worldwide range (sheet 17)", "External decoding"],
        ["8364 kHz", "SSB, USB", "Voice", "Lifeboats and life rafts", "Direct"],
        ["3760 · 7110 (LSB) · 14,300 kHz (USB)", "SSB", "Voice", "IARU Region 1 amateur emergency nets; 18,160 and 21,360 kHz in USB", "Direct"],
        ["27.065 MHz (CB 9)", "AM or FM", "Voice", "CB emergency by convention, monitoring not guaranteed", "Direct"],
        ["VHF (30 - 300 MHz)", "", "", "", ""],
        ["121.500 MHz", "AM", "Voice; ELT beacons: siren 1600 → 300 Hz", "Aviation distress, final homing on beacons", "Direct"],
        ["123.100 MHz", "AM", "Voice", "On-scene SAR, aviation", "Direct"],
        ["156.800 MHz (channel 16)", "FM", "Voice", "Maritime distress, urgency, safety; CROSS on watch", "Direct"],
        ["156.525 MHz (channel 70)", "FM, AFSK 1200 bd", "DSC", "Maritime digital alert (sheet 17)", "External decoding"],
        ["156.300 MHz (channel 6)", "FM", "Voice", "Ship to ship; SAR coordination", "Direct"],
        ["161.975 · 162.025 MHz", "GMSK 9600 bd", "AIS (sheet 16)", "AIS-SART, AIS MOB, AIS EPIRB in distress", "External decoding"],
        ["144.800 MHz", "AFSK 1200 bd", "AX.25 (APRS)", "Positions and messages used in emergencies", "External decoding"],
        ["145.500 MHz", "FM", "Voice", "VHF amateur calling, emergency nets", "Direct"],
        ["162.400 - 162.550 MHz", "FM", "SAME: AFSK 520.83 bd", "NOAA Weather Radio, alerts (United States, not in France)", "External decoding"],
        ["UHF (300 MHz - 3 GHz)", "", "", "", ""],
        ["243.000 MHz", "AM", "Voice", "Military distress", "Direct"],
        ["225 - 400 MHz", "AM; HAVE QUICK", "Voice, sometimes encrypted", "Military aviation and emergencies", "Direct (partial)"],
        ["380 - 400 MHz", "TETRAPOL / TETRA", "Encrypted digital", "French emergency services (ANTARES, INPT, then RRF): SDIS, SAMU, police", "Not listenable"],
        ["406.0 - 406.1 MHz", "BPSK ±1.1 rad, 400 bit/s", "Manchester, 112 or 144 bits, BCH", "EPIRB, PLB, ELT: Cospas-Sarsat (sheet 25)", "Detection only"],
        ["433.500 MHz", "FM", "Voice", "UHF amateur calling, emergency nets", "Direct"],
        ["1090 MHz", "PPM, 1 Mbit/s", "Mode S, 112 bits, CRC-24", "ADS-B: emergency (squawk 7700, sheet 13)", "External decoding"],
        ["1537 - 1545 MHz", "BPSK 1200 symbols/s (600 bit/s)", "Inmarsat-C, SafetyNET", "Maritime alerts by satellite", "Dedicated antenna"],
        ["1544.1 · 1544.5 MHz", "Satellite link", "Relay of the 406 MHz signal", "Cospas-Sarsat downlink", "Not listenable"],
        ["SHF (3 - 30 GHz): nothing listenable with a common receiver", "", "", "", ""],
        ["9.2 - 9.5 GHz", "X-band radar", "Response: 12 dots on the radar screen", "Radar SART", "Not listenable"],
    ], W5, spans=[1, 14, 25, 34]), Sp(3)]
    s += [Note("French emergency services: from ANTARES to RRF.", "Firefighters, the SAMU (emergency medical service) and the police now use encrypted digital networks (ANTARES, INPT): they cannot be heard with a consumer radio. The <b>Réseau radio du futur (RRF, “radio network of the future”)</b>, a reserved, priority 4G/5G mobile network for safety and rescue, is replacing them step by step; its schedule varies by service. So there is nothing to listen to on that side: civilian radio means marine VHF, aviation and beacons."), Sp(2)]
    s += [H("With the UV-K1 / UV-K5 V3"),
          P("VHF and UHF in AM and FM depending on the firmware range; HF with the Si4732 (modified UV-K1) in AM and SSB. FM can only be heard on the VHF/UHF part. Data sounds go through an audio cable or a microphone to a decoder (sheet 3).")]
    s += [H("The three levels of voice call (said three times)"), Tab([
        ["Word", "Meaning"],
        ["MAYDAY", "Distress: life or vessel in grave and immediate danger"],
        ["PAN-PAN", "Urgency: serious situation without immediate danger"],
        ["SÉCURITÉ", "Important safety notice (weather, obstacle)"],
    ], [1.6, 6.4])]
    s += [H("If you hear a real distress call")]
    s += Bul([
        "Write down the time, the position, the boat's name or MMSI and the nature of the problem.",
        "Listen for a CROSS or a ship acknowledging.",
        "If there is no acknowledgement: call the CROSS on 196 (at sea) or 112, by phone.",
        "Respect the privacy of other exchanges: do not disclose their content.",
    ])
    s += [Note("Reminder.", "Never transmit on a distress frequency without a real need: false alerts are punished and tie up the rescue services.")]

    # ---------------------------------------------------------------- SHEET 25
    s += Fiche("25", 5, "25", "Distress beacons", "EPIRB, PLB, ELT, AIS-SART, radar SART: signals, alert and listening", "from memory, to be checked")
    s += [H("Beacon families"), Tab([
        ["Type", "For whom", "Activation", "Signal", "Frequency"],
        ["EPIRB", "Ships, boats", "Automatic (hydrostatic) or manual", "Digital burst + homing", "406 MHz; homing 121.5 MHz"],
        ["PLB", "People (mountains, hiking, boating)", "Manual", "Digital burst + homing", "406 MHz; 121.5 MHz"],
        ["ELT", "Aircraft", "Automatic on impact or manual", "Digital burst + homing", "406 MHz; 121.5 MHz (older: 243 MHz)"],
        ["AIS-SART", "Life rafts and survival craft", "Manual", "AIS message “SART ACTIVE” (MMSI 970xxxxxx)", "161.975 and 162.025 MHz"],
        ["AIS MOB / AIS EPIRB", "Man overboard, boat beacon", "Manual or automatic", "AIS message (MMSI 972 / 974xxxxxx)", "161.975 and 162.025 MHz"],
        ["Radar SART", "Life rafts, lifeboats", "Manual", "Answers a radar: 12 dots in a line", "9.2 - 9.5 GHz (X band)"],
    ], [1.1, 1.8, 1.6, 2, 1.5])]
    s += [H("The 406 MHz signal"), Tab([
        ["Parameter", "Value"],
        ["Band", "406.0 - 406.1 MHz (beacon channels around 406.025 - 406.076 MHz)"],
        ["Modulation", "BPSK, phase ±1.1 rad, 400 bit/s; Manchester; no usable FM"],
        ["Burst", "About 0.5 s, repeated every ~50 s (slightly random interval)"],
        ["Frame", "112 or 144 bits, BCH correction: unique ID, country (MID), beacon type, position if GPS"],
        ["Position", "With GPS: a few tens of meters. Without GPS: Doppler effect, a few km"],
        ["Final homing", "121.5 MHz in AM: continuous descending swept tone, for rescuers with a direction finder"],
    ], [1.6, 6.4])]
    s += [H("Second-generation beacons (SGB)"), Tab([
        ["", "Classic beacon", "SGB beacon (second generation)"],
        ["Modulation", "BPSK, 400 bit/s", "Spread spectrum (DSSS, O-QPSK), about 300 bit/s"],
        ["Message", "112 or 144 bits", "About 250 bits, with more information (ID, GNSS position)"],
        ["What changes", "Doppler (a few km) or GPS; several minutes", "More precise position and faster detection (medium-orbit satellites); return link possible (Galileo)"],
        ["Listening", "Detection only, decoding possible with dec406", "Detection only; classic beacon decoders cannot decode it"],
    ], [1.2, 2.8, 4.0]), Sp(2),
        P("Both types coexist; classic beacons stay in service. Both are on 406 MHz; check the Cospas-Sarsat schedule before buying a new beacon.", st_cap)]
    s += [H("The path of an alert"), Tab([
        ["Step", "Role"],
        ["1. Beacon", "Sends the burst on 406 MHz"],
        ["2. Cospas-Sarsat satellites", "Low orbit (Doppler), geostationary (immediate alert), medium orbit (precise position)"],
        ["3. Ground station and control center", "Work out the position, identify the owner in the registration database"],
        ["4. CROSS at sea, ARCC on land and in the air (in France)", "Contacts the owner to rule out a false alert, then sends rescue"],
    ], [2.4, 5.6])]
    s += [H("Listening with the UV-K1 / UV-K5 V3 and the SDR dongle")]
    s += Bul([
        "<b>406 MHz</b>: detection only. In FM on 406.025 - 406.076 MHz, at best you hear a short burst of noise and the S-meter jumps. BPSK can only be decoded with an SDR and a decoder such as dec406. A burst detector (squelch + 50 s timer) fits in a small app (sheet 35).",
        "<b>121.5 MHz</b>: AM mode (AIR); continuous descending swept tone.",
        "<b>AIS-SART</b> (161.975 / 162.025 MHz): cannot be decoded on the UV-K1; SDR + AIS decoder (sheet 16).",
        "Registration is mandatory (in France: ship beacon with MMSI via the ANFR, the French frequency agency; personal PLB in the FMCC 406 register, at CNES); battery lasts about 5 years; test only with the “self-test” function, never by triggering the beacon.",
        "Never transmit on 406 MHz. If you pick up a real alert, it is not a test: inform the CROSS (196) or 112.",
    ])
    return s
