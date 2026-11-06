# -*- coding: utf-8 -*-
from lib import *


def story():
    s = []
    # ------------------------------------------------------------------ SHEET 16
    s += Fiche("16", 3, "16", "AIS and ATIS", "Identifying ships by VHF radio: AIS and ATIS", "checked online")
    s += [Note("In short.",
               "AIS is a system for identifying and locating ships by VHF radio. Each transmitter automatically broadcasts, in the clear, its identity, position, course and speed. "
               "The aim: avoid collisions, help authorities follow traffic and make rescue at sea easier. Carriage was made mandatory by the SOLAS convention (IMO) for the merchant ships concerned from 2002, phased in until 2004."),
          Sp(4), Kpi([("2 channels", "161.975 and 162.025 MHz"), ("9600 bit/s", "GMSK, 25 kHz channels"), ("2250", "slots per minute per channel"), ("9 digits", "MMSI identifier (sheet 17)")])]
    s += [H("How it flows"), Img("p28_0.png", width=FW * 0.95),
          P("There is no addressee: all transmitters (ships, base stations, buoys) broadcast and all receivers in range decode. Coast stations relay the data to traffic centers; low-orbit satellites pick up the same signals over the oceans.")]
    s += [H("Equipment classes"), Tab([
        ["Equipment", "For whom", "Power", "Access", "Reporting rate"],
        ["Class A", "Ships under SOLAS: passenger ships, cargo ships of 300 GT and over on international voyages, 500 GT and over otherwise", "12.5 W", "SOTDMA", "2 s to 3 min depending on speed and maneuvers"],
        ["Class B (CS)", "Leisure craft, fishing, small vessels", "2 W", "CSTDMA", "about 30 s (3 min when stopped)"],
        ["Class B (SO)", "Same, higher-performance version", "5 W", "SOTDMA", "faster than CS"],
    ], [1.2, 3.4, 0.9, 1, 2.2]), Sp(2),
        P("Class A reporting rate: about 3 min at anchor or alongside, 10 s up to 14 knots, 6 s from 14 to 23 knots, 2 s above, and faster still while changing course.", st_cap)]
    s += [H("The radio layer"), Tab([
        ["Parameter", "Value"],
        ["Channels", "AIS 1: 161.975 MHz (channel 87B) / AIS 2: 162.025 MHz (channel 88B), the transmitter alternates between the two"],
        ["Spacing", "25 kHz"],
        ["Modulation", "GMSK, BT = 0.4, frequency deviation of ±2.4 kHz"],
        ["Data rate", "9600 bit/s"],
        ["Coding", "HDLC frame, NRZI coding, bit stuffing"],
        ["Range", "About 20 to 40 nautical miles between ships (line of sight, depending on antenna height)"],
    ], [1.2, 6.8]), Sp(2),
        P("Satellites pick up the same signals (satellite AIS). In very dense areas, transmissions overlap in their field of view, which limits detection. Message 27 was defined for long range.", st_cap)]
    s += [H("The modulation: GMSK"), Img("p29_0.png", width=FW * 0.95)]
    s += Bul([
        "GMSK is a continuous-phase frequency modulation: the frequency deviation goes from +2.4 to -2.4 kHz depending on the bit.",
        "A Gaussian filter (BT = 0.4) rounds off the transitions: the spectrum stays narrow enough to fit in a 25 kHz channel, at the cost of a slight overlap between consecutive bits.",
        "With NRZI coding, a 0 bit causes a change of frequency, while a 1 bit does not.",
        "Bit stuffing inserts a 0 after five consecutive 1s, so that the frame flag (01111110, i.e. 7E in hexadecimal) never appears by chance in the data.",
    ])
    s += [H("Identifying a transmitter: the MMSI"),
          P("The MMSI has 9 digits; for a ship, the first three (MID) give the country. The full formats (ship, coast station, aid to navigation, AIS-SART beacons) and the list of MIDs are in sheet 17.")]
    s += [H("Sharing time: TDMA"), Img("p30_0.png", width=FW * 0.95)]
    s += Bul([
        "<b>SOTDMA</b> (class A): each station picks a free slot and announces its future slots in the radio status field. Stations are synchronized to UTC, usually via GPS.",
        "<b>CSTDMA</b> (class B CS): the station listens before transmitting and uses a slot only if it is free.",
        "<b>ITDMA</b>: one-off reservation, for example when joining the network or for longer messages.",
        "<b>FATDMA</b>: fixed slots reserved by base stations.",
    ])
    s += [H("A position message"), Img("p30_1.png", width=FW * 0.95),
          P("A position message fits in a single slot (168 data bits). Longer messages, such as the type 5 static data (424 bits), take several slots.")]
    s += [H("Common messages"), Tab([
        ["Type", "Content"],
        ["1, 2, 3", "Class A position report"],
        ["4", "Base station report (UTC time and position)"],
        ["5", "Static and voyage data: name, callsign, ship type, dimensions, draught, destination, ETA (2 slots)"],
        ["9", "Search and rescue aircraft position"],
        ["14", "Free-text safety message (also used by AIS-SART beacons)"],
        ["18, 24", "Class B position and static data"],
        ["21", "Aid to navigation (AtoN): buoy, beacon, including virtual ones"],
        ["27", "Long-range position report (satellite detection)"],
    ], [0.8, 7.2])]
    s += [H("Decoded example"), Code("!AIVDM,1,1,,B,177KQJ5000G?tO`K>RA1wUbN0TKH,0*5C"), Sp(3), Tab([
        ["Element", "Meaning"],
        ["!AIVDM,1,1,,B", "AIS NMEA sentence received, fragment 1 of 1, no sequence number, channel B"],
        ["177KQJ5000G?...", "Data in 6-bit ASCII (168 bits)"],
        ["0*5C", "0 fill bits, checksum (XOR) 5C"],
        ["Decoded", "Type 1, MMSI 477553000 (MID 477, Hong Kong), status 5 (moored), speed 0.0 knots, position 47.58283 N and 122.34583 W, course over ground 51.0 degrees, heading 181 degrees, UTC time: second 15"],
    ], [1.6, 6.4], bold_first=False)]
    s += [H("Receiving them"), Tab([
        ["Need", "Detail"],
        ["Receiver", "RTL-SDR dongle (or another SDR covering 162 MHz), sheet 3"],
        ["Antenna", "Quarter-wave vertical (size: sheet 1, AIS row)"],
        ["AIS-catcher", "Decoder with a web interface, for RTL-SDR"],
        ["rtl_ais", "Command-line decoder, NMEA output"],
        ["OpenCPN", "Nautical charting software that shows AIS targets"],
        ["MarineTraffic, VesselFinder, AISHub", "Community aggregators where you can share the data you receive"],
    ], [2, 6]), Sp(3),
        Note("Good to know.", "Transmitting is a different matter from receiving: you need approved equipment and an assigned MMSI, and broadcasting false positions or false beacons is illegal and dangerous. The data is entered by crews: it can be wrong or missing (AIS switched off), so never rely on it alone to navigate.")]
    s += [H("Bonus: inland waterway ATIS"),
          P("On European rivers and canals, another identification system exists alongside AIS: ATIS (Automatic Transmitter Identification System). Instead of transmitting continuously like AIS, the boat sends a short digital burst each time the transmit button (PTT) is released after a VHF voice call, on the same channel. "
            "It shows who just spoke. Do not confuse it with aviation ATIS, the airports' voice information message (sheet 12)."),
          Sp(3), Tab([
              ["", "AIS", "ATIS"],
              ["Use", "Worldwide, seagoing ships", "European inland waterways"],
              ["Transmission", "Continuous, periodic reports", "One burst after each voice message"],
              ["Frequency", "161.975 and 162.025 MHz", "The working channel used for voice"],
              ["Modulation", "GMSK, 9600 bit/s", "FSK 1300 / 2100 Hz, 1200 baud, about 285 ms"],
              ["Content", "Position, course, speed, ship data", "Identity only (coded callsign or MMSI)"],
          ], [1.2, 3, 3.8]), Sp(2),
          P("The burst is built on DSC signalling, but on the voice channel. The modulation figures come from general sources (encyclopedia), not from the app's docs: to be checked.", st_cap)]
    s += [H("ATIS RX on UV-K1 / UV-K5 V3 (Labs edition)"),
          P("The ATIS RX app of the experimental Labs firmware decodes this burst directly on the radio. Install the version matching your firmware with UV Studio (sheet K03), then launch it with <b>F + 7</b>. First choose an inland waterway working channel, in FM."),
          Sp(3), Tab([
              ["Element", "Detail"],
              ["Decoding", "Ten-digit identity; callsign and country rebuilt when possible. The decoded identity is what counts, the rebuilt part is a convenience"],
              ["List", "Eight stations in RAM, the last one received goes to the top. The list is cleared when you leave the app"],
              ["Display", "Callsign or identity, country, received level, number of receptions, age of the last burst, frequency, recognized marine channel number"],
              ["Speaker", "Off by default and not needed for decoding; the setting is saved"],
          ], [1.2, 6.8]), Sp(3), Tab([
              ["Key", "Action"],
              ["UP / LEFT or DOWN / RIGHT", "Newer or older station (UP / DOWN on UV-K5 V3, LEFT / RIGHT on UV-K1, depending on SetNav)"],
              ["1", "Turns the speaker sound on or off, opened by the squelch"],
              ["2", "Clears the station list and the counters"],
              ["EXIT", "Leaves the app"],
          ], [2, 6])]

    # ------------------------------------------------------------------ SHEET 17
    s += Fiche("17", 3, "17", "DSC, MMSI and NAVTEX", "Digital selective calling (ITU-R M.493) and notices to mariners: signal, codes, settings", "values from memory")
    s += [H("DSC (Digital Selective Calling): signals by band"), Tab([
        ["Band", "Frequency(ies)", "Modulation", "Audio tones", "Rate", "Remark"],
        ["VHF channel 70", "156.525 MHz", "FM, AFSK", "1300 Hz / 2100 Hz", "1200 baud", "Distress, urgency, safety, individual or group calls. No voice on this channel."],
        ["MF", "2187.5 kHz (distress); 2177 kHz (ship to ship)", "FSK, SSB (J2B)", "1615 Hz / 1785 Hz (170 Hz shift)", "100 baud", "Range of a few hundred km."],
        ["HF", "4207.5 · 6312 · 8414.5 · 12,577 · 16,804.5 kHz (distress)", "FSK, SSB (J2B)", "1615 Hz / 1785 Hz (170 Hz shift)", "100 baud", "Worldwide range. Alerts repeated every 3.5 to 4.5 min until acknowledged."],
    ], [0.9, 2, 1.1, 1.5, 0.8, 2.6])]
    s += [H("Structure of a distress call (in order)"), Tab([
        ["Part of the call", "Content", "Details"],
        ["Dot pattern", "Alternating 1s and 0s", "Bit synchronization: 200 bits on MF/HF, 20 bits on VHF"],
        ["Phasing sequence", "6 DX symbols (125) and 8 RX symbols (111 to 104)", "Frame synchronization; the DX and RX paths carry the same message with time diversity"],
        ["Format specifier (×2)", "112 = distress", "Others: 116 all ships, 120 individual call, 123 semi-automatic individual, 102 geographic area, 114 group"],
        ["Address and category", "Not present in a distress alert", "They exist in other calls: recipient's MMSI (9 digits) and category (112 in a distress relay or acknowledgement; 100 routine, 108 safety, 110 urgency)"],
        ["Caller identity", "MMSI, 9 digits", "The first three digits (MID) give the country"],
        ["Nature of distress", "3-digit code", "100 fire, 101 flooding, 102 collision, 103 grounding, 104 listing, 105 sinking, 106 adrift, 107 undesignated, 108 abandoning ship, 109 piracy, 110 man overboard, 112 EPIRB"],
        ["Position", "Quadrant + latitude and longitude", "5 symbols, in degrees and minutes (e.g. 48°52' N, 002°20' E)"],
        ["Time", "4 UTC digits", "HHMM; 8888 = time not available"],
        ["Subsequent communication", "Mode code", "100 = FM telephony (F3E/G3E, VHF 156.800 MHz); 109 = SSB telephony (J3E, 2182 kHz on MF); 126 = not specified"],
        ["End of sequence (EOS)", "117, 122 or 127", "117: acknowledgement requested; 122: acknowledgement; 127: end, no acknowledgement"],
        ["ECC", "Check character", "Error check over the whole call"],
    ], [1.6, 2, 4.6]), Sp(2),
        P("A DSC symbol is a 10-bit word: 7 information bits and 3 check bits (number of zeros in the 7 bits). A distress alert is sent 5 times in a row, then repeated until acknowledged by a coast station or a ship. Voice follows on channel 16 or on 2182 kHz.", st_cap)]
    s += [H("Listening to and decoding DSC")]
    s += Bul([
        "<b>VHF (channel 70)</b>: UV-K1 on 156.525 MHz in FM. You hear a short “bzzz” of a few seconds (1200 baud, two fast tones). A decoder on a PC or smartphone, fed with the audio, reads the message.",
        "<b>HF</b>: USB or LSB, tones at 1615 and 1785 Hz (center around 1700 Hz). In USB, set the dial 1700 Hz below the listed carrier frequency.",
        "<b>Decoders</b>: YADD (Yet Another DSC Decoder) and MultiPSK on Windows; for a home-made decoder, same approach as for NAVTEX: FSK detection, sync on the dot pattern, DX / RX voting, check of the 3 check bits. To be checked: availability of these programs.",
        "If you decode a real distress call (format 112), note the MMSI, position and time, then alert the CROSS (French maritime rescue coordination centre, 196) or 112 if no acknowledgement is heard (sheet 24).",
    ])
    s += [H("MMSI and MID: reading a maritime identifier"), Tab([
        ["Identifier type", "Format", "Example / remark"],
        ["Ship", "MID + 6 digits", "226 123456: MID 226 = France"],
        ["Coast station", "00 + MID + 4 digits", "00 226 1234 (France)"],
        ["Group of ships", "0 + MID + 5 digits", "Group call"],
        ["SAR aircraft", "111 + MID + 3 digits", "Aeronautical search and rescue"],
        ["Aid to navigation (AtoN)", "99 + MID + 4 digits", "Buoy, beacon (sheet 16)"],
        ["AIS-SART / MOB AIS / EPIRB-AIS", "970 / 972 / 974 + 6 digits", "AIS distress devices (sheet 25)"],
    ], [2.2, 2.2, 3.4]), Sp(3),
        Tab([["Common MIDs", ""],
             ["France", "226, 227, 228"], ["United Kingdom", "232 to 235"], ["Germany", "211, 218"], ["Spain", "224, 225"], ["Italy", "247"],
             ["Netherlands", "244 to 246"], ["Belgium", "205"], ["Ireland", "250"], ["United States", "338, 366 to 369"], ["Canada", "316"]], [2, 3]),
        Sp(2), P("The MID is the 3-digit country code.", st_cap)]
    s += [H("NAVTEX (notices to mariners)"), Tab([
        ["Parameter", "Value"],
        ["Frequencies", "518 kHz (English, international); 490 kHz (national language); 4209.5 kHz (HF, additional broadcasts)"],
        ["Modulation", "FSK 100 baud, 170 Hz shift, in LSB or USB depending on the decoder (SITOR-B, FEC mode)"],
        ["Coding", "7-bit code (CCIR 476): each character has 4 bits at 1 and 3 bits at 0, which detects errors. Each character is sent twice: direct (DX), then repeated (RX) 4 characters later (time diversity)"],
        ["Message format", "ZCZC B1 B2 B3 B4 (text) NNNN: B1 = station letter; B2 = type (A navigational warnings, B meteorological - gale warnings, C ice reports, D SAR and piracy, E weather forecasts, F pilot service, L additional warnings, Z nothing to broadcast); B3B4 = serial number 00 to 99 (00 = urgent)"],
        ["Schedule", "Each station transmits in a 10-minute slot, every 4 hours. The slot is shifted by 10 minutes per letter (A at 00:00, B at 00:10, C at 00:20...) so that two stations do not interfere. The French Atlantic and Channel coasts are in NAVAREA II, the Mediterranean in NAVAREA III"],
        ["Decoding", "MultiPSK, YAND (Windows), fldigi (NAVTEX / SITOR-B mode in recent versions, to be checked); or a home-made 100 baud FSK decoder with phase detection then DX / RX voting"],
    ], [1.4, 6.6])]
    return s
