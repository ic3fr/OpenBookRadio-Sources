# -*- coding: utf-8 -*-
from lib import *


def story():
    s = []
    # ------------------------------------------------------------------ SHEET 12
    s += Fiche("12", 2, "12", "Aviation and aviation weather", "Air band listening: bands, traffic, ATIS, VOLMET, METAR, military, balloons and sondes", "values from memory")
    s += [H("The bands to know"), Tab([
        ["Range", "Mode", "Use"],
        ["118.000 - 136.975 MHz", "AM", "Civil aviation: towers, approaches, centers, ATIS"],
        ["138 - 144 MHz", "AM / FM", "Military in several countries (depends on the country)"],
        ["225.000 - 399.975 MHz", "AM", "Military aviation (NATO)"],
        ["400.15 - 406.0 MHz", "Narrow FM (GFSK)", "Weather radiosondes (sheet 18)"],
        ["406.0 - 406.1 MHz", "BPSK", "Distress beacons (sheet 25)"],
        ["1090 MHz", "Pulses", "ADS-B: aircraft positions, SDR required (sheet 13)"],
    ], [2, 1.4, 4.6]), Sp(3),
        P("<b>Aviation emergencies</b>: frequencies 121.500 and 243.000 MHz, search and rescue: sheet 24. Transponder codes <b>7700</b> (emergency), <b>7600</b> (radio failure) and <b>7500</b> (hijack) are visible in ADS-B (sheet 13).")]
    s += [H("Civil traffic (rough breakdown, to be checked in the AIP)"), Tab([
        ["Range", "Typical use"],
        ["118.0 - 121.4 MHz", "Control towers and approaches"],
        ["121.6 - 121.975 MHz", "Ground: taxiing, departure clearances"],
        ["122.0 - 123.65 MHz", "Self-announce, gliders, microlights, air-to-air. 123.450 MHz: air-to-air, official over oceanic and remote areas, widely used elsewhere"],
        ["124 - 136 MHz", "Approaches and en-route centers (Reims, Brest, Paris, Bordeaux, Marseille): aircraft in cruise"],
        ["131.5 - 131.9 MHz", "ACARS (sheet 14)"],
        ["136.7 - 136.975 MHz", "VDL Mode 2, data (sheet 14)"],
    ], [2, 6])]
    s += Bul([
        "<b>Callsigns</b>: AFR (Air France), RYR (Ryanair), EZY (easyJet), DLH (Lufthansa). Languages: English and French.",
        "<b>8.33 kHz spacing</b>: since 2018, many channels use this spacing. The channel name is not the exact frequency: tune the UV-K1 to the nearest value (6.25 kHz step), method below.",
        "<b>Range</b>: line of sight only. An aircraft at 10,000 m can be heard up to ~400 km away; on the ground, only nearby airports.",
    ])
    s += [H("Weather by ear: ATIS, VOLMET and tower"), Tab([
        ["Service", "Content", "Where"],
        ["ATIS", "Looped weather and info for one airfield: runway in use, wind, visibility, clouds, temperature, QNH. Identified by a letter (Alpha, Bravo...).", "VHF 118 - 137 MHz, AM, one frequency per airfield"],
        ["VOLMET", "METAR messages (observations) and sometimes TAF (forecasts) for a list of airports, read out continuously.", "HF in USB (long range) or VHF depending on the country"],
        ["Tower / approach", "Weather messages given to crews (wind, QNH).", "VHF AM, local"],
    ], [1.2, 4.6, 2.4]), Sp(3),
        Tab([["HF VOLMET (kHz, USB)", "Frequencies", "Area"],
             ["Shannon VOLMET (Ireland)", "3413 · 5505 · 8957 · 13264", "Europe, North Atlantic"],
             ["Tokyo VOLMET (Japan)", "8828 (to be checked)", "Asia, North Pacific"], ["Hong Kong VOLMET", "8828 (to be checked)", "Southeast Asia"], ["Auckland VOLMET (New Zealand)", "8828 (to be checked)", "South Pacific"]], [2.4, 3, 2.6]),
        Sp(2), P("VOLMET frequencies from memory, to be checked. Low ones mostly come through at night, high ones by day. For ATIS and VHF VOLMET in France, see the AIP (SIA).", st_cap)]
    s += [H("Reading a METAR (made-up example)"), Code("METAR LFPG 081930Z 24012KT 9999 FEW040 BKN090 18/12 Q1015 NOSIG"), Sp(3), Tab([
        ["Element", "Meaning"],
        ["LFPG", "Airport, ICAO code (Paris-Charles de Gaulle)"],
        ["081930Z", "Day 08, 19:30 UTC (Z = UTC time)"],
        ["24012KT", "Wind from 240°, 12 knots (G25 = gusts to 25 kt; VRB = variable)"],
        ["9999", "Visibility 10 km or more (in meters). CAVOK = good visibility, no low cloud"],
        ["FEW040 BKN090", "Few clouds at 4000 ft, broken at 9000 ft (height in hundreds of feet)"],
        ["18/12", "Temperature 18 °C, dew point 12 °C"],
        ["Q1015", "QNH pressure 1015 hPa"],
        ["NOSIG", "No significant change expected in the next 2 h"],
    ], [1.6, 6.4]), Sp(4)]
    s += [KeepTogether([Tab([["Clouds", "Coverage"], ["FEW", "1 to 2 eighths"], ["SCT", "3 to 4 eighths"], ["BKN", "5 to 7 eighths"], ["OVC", "8 eighths (overcast)"]], [1, 2]),]), Sp(3),
          Tab([["Code", "Weather"], ["RA / DZ", "Rain / drizzle"], ["SN", "Snow"], ["FG / BR", "Fog / mist"], ["TS / SH", "Thunderstorm / shower"]], [1, 2]),
          Sp(3),
          P("Intensity: “-” light, “+” heavy (e.g. +RA = heavy rain). TAF: forecast over 9 to 30 h, with BECMG (becoming), TEMPO (temporary), PROB30 / PROB40 (probability). Aviation Q codes: QNH, QFE, QFU, QDM, QDR (sheet 39).")]
    s += [H("Military")]
    s += Bul([
        "UHF band 225 - 400 MHz in AM: exercises, patrols, air-to-air refuelling, air bases. Frequencies are published in the military AIP and in hobbyist listening databases.",
        "<b>Partial listening</b>: many exchanges use frequency hopping (HAVE QUICK) or encryption: you hear bursts, hiss or nothing.",
        "243.000 MHz is still the military emergency guard frequency: store it in memory along with 121.500 MHz.",
    ])
    s += [H("Hot-air balloons, balloons and sondes"), Tab([
        ["Type", "Frequency / band", "Note"],
        ["Hot-air balloon (ground crew)", "PMR446: 446.0 - 446.2 MHz (FM); CB 27 MHz", "Common, unofficial use: listening to the recovery crew (sheet 11)."],
        ["Hot-air balloon (in flight)", "VHF aviation 118 - 137 MHz, AM", "When the craft has a radio, on the local frequency."],
        ["Weather radiosondes", "400.15 - 406.0 MHz", "Reception, models and tracking: sheet 18."],
        ["Amateur high-altitude balloons", "434 MHz (RTTY, LoRa); APRS 144.800 MHz; WSPR 14.0956 MHz", "Tracking on SondeHub Amateur (habhub shut down in 2022) (sheets 27 and 29)."],
    ], [2, 2.8, 3.2])]
    s += [H("8.33 kHz spacing: from channel name to tuned frequency"),
          P("Since 2018, a 25 kHz channel is split into three 8.33 kHz channels. Controllers and charts give the <b>channel name</b> (6 digits, like 124.835), which is not the actual transmitted frequency. A radio that only tunes in 25, 12.5 or 6.25 kHz steps cannot display this name: you have to convert it."),
          Tab([
        ["End of name (mod 25 kHz)", "Channel type", "Actual frequency (carrier)", "Examples"],
        ["00, 25, 50, 75", "25 kHz", "the name itself", "118.000 → 118.000; 121.500 → 121.500"],
        ["05, 30, 55, 80", "8.33 kHz", "25 kHz block, + 0 kHz", "118.005 → 118.000; 124.830 → 124.825"],
        ["10, 35, 60, 85", "8.33 kHz", "25 kHz block, + 8.333 kHz", "118.010 → 118.0083; 124.835 → 124.8333"],
        ["15, 40, 65, 90", "8.33 kHz", "25 kHz block, + 16.667 kHz", "118.015 → 118.0167; 124.840 → 124.8417"],
    ], [1.9, 1.3, 2.4, 2.4]), Sp(2),
          P("<b>Method</b>: 1) take the last two digits of the name; 2) subtract the remainder of the division by 25 to find the start of the block (35 gives 25 + 10); 3) add 0, 8.333 or 16.667 kHz depending on the remainder (5, 10 or 15); 4) round to your radio's step."),
          Note("Example: your airfield tower is given as 124.835.",
               "The remainder is 10: block start 124.825, plus 8.333 kHz = <b>124.8333 MHz</b> actual. Your radio does not offer this value. With a 6.25 kHz step: you can tune <b>124.83125</b> (2.1 kHz off, good listening in AM). With a 12.5 kHz step: <b>124.8375</b> (4.2 kHz off, borderline but audible). With a 25 kHz step only: 124.825 (8.3 kHz off), the sound is weak or distorted. Preferably store one memory per channel, with the name as its label."),
          Tab([
        ["Channel name", "Remainder", "Actual (MHz)", "6.25 kHz step", "12.5 kHz step"],
        ["118.005", "5", "118.0000", "118.00000", "118.0000"],
        ["118.010", "10", "118.0083", "118.00625", "118.0125"],
        ["118.015", "15", "118.0167", "118.01875", "118.0125"],
        ["127.440", "15", "127.4417", "127.44375", "127.4375"],
    ], [1.6, 1.0, 1.7, 1.8, 1.9]), Sp(2),
          P("Receive only. A stronger neighbouring channel may bleed in (wide AM receiver). If your firmware offers an 8.33 kHz step (to be checked), enter the actual value.", st_cap)]
    s += [H("UV-K1 / UV-K5 V3 settings and tips")]
    s += Bul([
        "<b>Aviation</b>: AM mode (AIR), low squelch, 25 kHz step (8.33 kHz on newer channels). Store in memory: 121.500 / 243.000 MHz, your nearest airport (tower, ATIS), an en-route center. Scan 118 - 137 MHz: note the frequency, time and callsign of each exchange.",
        "<b>ATIS and VOLMET</b>: ATIS in AM on the airfield frequency (line-of-sight range). HF VOLMET in USB with the Si4732 (modified UV-K1); the voice is read fast, in English: note the airport, UTC time, wind and QNH.",
        "<b>ADS-B and ACARS</b>: cannot be decoded in the radio, see sheets 13 and 14 (SDR).",
        "<b>Never transmit</b> on aviation frequencies: it puts crews in danger. To prepare a flight, use official sources (Météo-France Aéro, aviationweather.gov): radio listening is not reliable for navigation.",
    ])

    # ------------------------------------------------------------------ SHEET 13
    s += Fiche("13", 2, "13", "ADS-B", "Aircraft positions on 1090 MHz: pulses, frame, decoding, reception", "checked online")
    s += [Note("In short.",
               "ADS-B (Automatic Dependent Surveillance-Broadcast) is a system in which every equipped aircraft automatically broadcasts, in the clear, its identity, GNSS position, altitude and speed, about once per second or more. "
               "It mostly uses 1090 MHz (“1090ES”, an extension of the Mode S transponder). In the United States, general aviation flying below 18,000 ft can also use 978 MHz (UAT). "
               "The equipment is mandatory in many airspaces: since 1 January 2020 in the United States, and in Europe since June 2020 for aircraft over 5.7 t or flying faster than 250 kt (to be checked). The messages are neither encrypted nor authenticated: any receiver in range can read them."),
          Sp(4), Kpi([("1090 MHz", "ADS-B frequency (1090ES)"), ("1 Mbit/s", "data rate, pulse position modulation"), ("112 bits", "length of an ADS-B frame"), ("24 bits", "aircraft ICAO address")])]
    s += [H("How it flows"), Img("p17_0.png", width=FW * 0.95),
          P("The receiver digitizes the band around 1090 MHz, detects preambles, demodulates the pulses and keeps only frames with a valid CRC. The software then groups messages by aircraft (ICAO address) and publishes them on a map or to the network.")]
    s += [H("Install and run"), Tab([
        ["Item", "Detail"],
        ["Receiver", "RTL-SDR dongle (sheet 3). A 1090 MHz filter and a low-noise amplifier near the antenna improve range (optional)"],
        ["Antenna", "Quarter-wave vertical (size: sheet 1, ADS-B row). Mount it high, in the clear, with a short cable"],
        ["Software", "readsb or dump1090 (including the dump1090-fa variant) to decode, tar1090 for the web map"],
        ["First test", "dump1090 --interactive --net: table of received aircraft. rtl_adsb shows raw frames in hexadecimal"],
        ["Sharing", "FlightAware, FlightRadar24, ADS-B Exchange, OpenSky or airplanes.live accept feeds from personal receivers"],
    ], [1.2, 6.8])]
    s += [H("The pulses"), Img("p18_0.png", width=FW * 0.95)]
    s += Bul([
        "The <b>preamble</b> lasts 8 microseconds: four 0.5 microsecond pulses, at 0, 1, 3.5 and 4.5 microseconds. It lets the receiver detect a message and synchronize.",
        "Each <b>bit</b> lasts 1 microsecond: a 1 is a pulse in the first half-microsecond, a 0 in the second (pulse position modulation).",
        "ADS-B frames are long: 112 bits, i.e. 120 microseconds with the preamble. Short Mode S replies are 56 bits.",
    ])
    s += [H("The frame"), Img("p18_1.png", width=FW * 0.95),
          P("For a DF 17 frame, the 24-bit field at the end of the frame is a CRC (generator polynomial 0xFFF409): dividing the 112 bits must leave a zero remainder. A damaged frame is rejected. DF 17 means ADS-B sent by a transponder, DF 18 the one from equipment without a transponder or relayed by TIS-B.")]
    s += [H("Message types (type code)"), Tab([
        ["Type code", "Content", "Detail"],
        ["1 to 4", "Identification", "Callsign (8 characters) and aircraft category"],
        ["5 to 8", "Surface position", "Position, speed and track on the runway or taxiways"],
        ["9 to 18", "Airborne position", "Barometric altitude, latitude and longitude in CPR"],
        ["19", "Airborne velocity", "Ground speed, track, vertical rate"],
        ["20 to 22", "Airborne position", "GNSS height, latitude and longitude in CPR"],
        ["28, 29, 31", "Aircraft status, target state and status, operational status", "Emergency, targets, equipment capabilities"],
    ], [1, 3, 4])]
    s += [H("Position: CPR decoding"), Img("p19_0.png", width=FW * 0.95)]
    s += Bul([
        "Latitude and longitude fit in 17 bits each: compact, but ambiguous. <b>CPR</b> (Compact Position Reporting) encodes the position within a zone.",
        "The aircraft alternates even and odd frames, which use 60 and 59 latitude zones. By combining one frame of each, the receiver finds the zone.",
        "With a nearby reference position (the receiver, or the previous one), a single frame can be enough.",
    ])
    s += [H("A step-by-step decoded example"), Tab([
        ["Frame", "Decoded content"],
        ["8D4840D6202CC371C32CE0576098", "Identification: ICAO 4840D6, type code 4, callsign KLM1023, valid CRC"],
        ["8D40621D58C382D690C8AC2863A7", "Position, even frame: ICAO 40621D, altitude 38,000 ft, CPR latitude 93000, CPR longitude 51372"],
        ["8D40621D58C386435CC412692AD6", "Position, odd frame: same aircraft, CPR latitude 74158, CPR longitude 50194"],
        ["even + odd", "Position: 52.2572° N, 3.9194° E (most recent even frame)"],
        ["8D485020994409940838175B284F", "Velocity: ICAO 485020, type code 19: 159 kt, track 182.9°, vertical rate -832 ft/min"],
    ], [2.6, 5.4], bold_first=False), Sp(2),
        P("Altitude: 12-bit code; if the Q bit is 1, altitude = N × 25 - 1000 ft. Velocity (subtype 1): East-West and North-South components, giving ground speed and track. Values checked by fully decoding these frames.", st_cap)]
    s += [H("Other Mode S messages"), Tab([
        ["DF", "Message", "Note"],
        ["17", "ADS-B (extended squitter)", "Broadcast spontaneously by the transponder, 112 bits"],
        ["18", "Non-transponder ADS-B, TIS-B", "Equipment that does not answer interrogations"],
        ["11", "All-call reply", "Announces the aircraft's presence to radars and collision avoidance"],
        ["4, 5", "Altitude and identity replies", "Replies to a radar interrogation, 56 bits"],
        ["20, 21", "Comm-B replies", "Onboard data sent back on radar interrogation"],
        ["0, 16", "Collision avoidance (ACAS)", "Dialogue between nearby aircraft"],
    ], [0.8, 3, 4.2]), Sp(2),
        P("Formats other than DF 17 and 18 depend on radar interrogations: a passive receiver mostly picks up the replies, not always their context.", st_cap)]
    s += [H("Range and limits")]
    s += Bul([
        "<b>Line-of-sight range</b>: about 200 to 250 nautical miles for an aircraft in cruise with a good antenna in the clear. It drops sharply behind hills and buildings.",
        "<b>Invisible aircraft</b>: aircraft without ADS-B Out (older ones, some military) do not show up; some networks locate them by multilateration (MLAT).",
        "<b>Congestion</b>: 1090 MHz is shared with secondary radars and collision avoidance; in busy areas, messages overlap and get lost.",
    ])
    s += [H("Troubleshooting"), Tab([
        ["Symptom", "Things to check"],
        ["No aircraft", "Antenna outdoors and vertical, short cable, gain on automatic, check that the dongle is detected"],
        ["Short range", "Raise the antenna, add a 1090 MHz filter and a low-noise amplifier near the antenna"],
        ["Many rejected frames", "Gain too high (overload): reduce it. Move the dongle away from the computer with a USB extension"],
        ["Wrong or late positions", "Only one position frame received: wait for the pair, or give a reference position"],
    ], [2, 6])]
    s += [H("Going further")]
    s += Bul([
        "<b>mode-s.org</b>: online book on Mode S and ADS-B (frame formats, detailed decoding).",
        "<b>pyModeS</b>: Python library to decode Mode S and ADS-B frames.",
        "<b>tar1090</b> and <b>graphs1090</b>: web map and reception statistics.",
    ])
    s += [Sp(3), Note("Good to know.", "ADS-B messages are public, but they are still sensitive: privacy programs exist (LADD in the United States, temporary ICAO address PIA) and some countries restrict or monitor ADS-B receivers. "
                      "Check your local laws. <b>Never transmit on 1090 MHz</b>: this frequency is used for air safety (radars, collision avoidance), and broadcasting fake positions is illegal and dangerous.")]

    # ------------------------------------------------------------------ SHEET 14
    s += Fiche("14", 2, "14", "ACARS", "Air-ground text messages on VHF: links, modulation, frame, reception", "checked online")
    s += [Note("In short.",
               "ACARS is a digital text messaging system between aircraft and the ground, created in 1978 by ARINC. It is mostly used by airlines (operations, maintenance, weather) and, through dedicated applications, by air traffic services. "
               "It is not pilot/ATC voice: these are short messages, automatic or typed by the crew, carried over several kinds of radio links."),
          Sp(4), Kpi([("1978", "year created"), ("2400 bit/s", "data rate of classic VHF ACARS"), ("131.550 MHz", "worldwide VHF frequency"), ("~220 char.", "max. text per block")])]
    s += [H("How it flows"), Img("p21_0.png", width=FW * 0.95),
          P("The onboard equipment (ACARS management unit) picks the available link. Ground stations or the satellite pass the message to the data service provider (DSP, e.g. SITA or ARINC), which routes it to the airline or organization concerned.")]
    s += [H("The links used"), Tab([
        ["Link", "Band", "Rate", "Use"],
        ["VHF (classic ACARS)", "129 - 132 MHz", "2400 bit/s (AM, MSK)", "Continental areas, the most common"],
        ["VDL Mode 2", "136.7 - 136.975 MHz", "31.5 kbit/s (D8PSK)", "Gradually replacing classic VHF"],
        ["HFDL (HF)", "2 - 22 MHz", "300 to 1800 bit/s", "Oceans and polar areas, beyond VHF range"],
        ["Satellite", "Inmarsat ~1545 MHz; Iridium ~1616 - 1626 MHz", "variable", "Worldwide coverage"],
    ], [1.6, 2.4, 1.6, 2.4])]
    s += [H("Classic VHF frequencies"), Tab([
        ["Area", "Frequencies"],
        ["World (common)", "131.550 MHz"],
        ["Europe", "131.725 / 131.525 / 131.825 MHz"],
        ["United States", "129.125 / 130.025 / 130.425 / 130.450 MHz"],
    ], [2, 6]), Sp(2),
        P("25 kHz channels, amplitude modulation (AM). Frequencies vary by region and change over time: check local allocations before programming a receiver.", st_cap)]
    s += [H("Modulation: MSK on a subcarrier"), Img("p22_0.png", width=FW * 0.95)]
    s += Bul([
        "The bits modulate an audio subcarrier (1200 and 2400 Hz tones), sent in AM on the VHF carrier.",
        "A 1 bit is 1200 Hz (half a period per bit), a 0 bit is 2400 Hz (one full period).",
        "The phase stays continuous at bit changes: this is what defines MSK and limits spectral spreading.",
    ])
    s += [H("The frame"), Img("p22_1.png", width=FW * 0.95),
          P("The preamble is for receiver synchronization. The registration identifies the aircraft, the label (2 characters) gives the message type, and the CRC-16 detects transmission errors.")]
    s += [H("What the messages contain"), P("<b>OOOI</b> events mark out a flight and are sent automatically: OUT (leaving the gate), OFF (takeoff), ON (landing), IN (arriving at the gate)."),
          Sp(2)]
    s += Bul([
        "Weather (requests and reports), positions and estimated times of arrival (ETA)",
        "Departure clearances (PDC) and air traffic control messages",
        "Engine and maintenance data, fault reports",
        "Free text between the crew and the airline",
    ])
    s += [Tab([
        ["Label", "Usual meaning"],
        ["Q0", "Link test"],
        ["SQ", "Ground station identification (squitter)"],
        ["H1", "Data messages (reports, ATC applications depending on context)"],
        ["5Z", "Airline-defined message"],
    ], [1, 7]), Sp(2), P("Not a complete list: usage varies between airlines.", st_cap)]
    s += [H("Decoding them"), Tab([
        ["Need", "Detail"],
        ["Receiver", "RTL-SDR dongle (or another SDR covering 130 MHz), sheet 3"],
        ["Antenna", "VHF quarter-wave (size: sheet 1, ACARS row)"],
        ["acarsdec", "Classic VHF ACARS decoder (command line)"],
        ["dumpvdl2", "VDL Mode 2 decoder"],
        ["JAERO", "Satellite ACARS decoder (Inmarsat)"],
        ["acarshub", "Web interface to view and archive received messages"],
        ["airframes.io", "Community site that collects messages received by volunteers"],
    ], [1.4, 6.6]), Sp(3),
        Note("Legality.", "Simply receiving these signals is generally tolerated, but disclosing the content of the messages may be regulated (secrecy of correspondence). Rules vary by country: check your local laws before publishing or sharing what you decode.")]

    # ------------------------------------------------------------------ SHEET 15
    s += Fiche("15", 2, "15", "ILS and VOR", "VHF radio navigation: ILS landing (localizer, glide, DDM, markers) and VOR beacon", "checked online")
    s += [Note("In short.",
               "ILS is an instrument landing system: it guides the aircraft precisely, sideways (localizer) and vertically (glide), down to the runway, even with no visibility. "
               "It is based on two radio beams amplitude-modulated by two tones, 90 Hz and 150 Hz. The aircraft measures the difference in depth of modulation (DDM) between these two tones: it is zero on the centerline and changes sign on either side. "
               "The pilot, or the autopilot, corrects to bring the needle back to the center. The system is standardized by ICAO (Annex 10)."),
          Sp(4), Kpi([("108 - 112 MHz", "localizer (VHF)"), ("329 - 335 MHz", "glide (UHF)"), ("90 / 150 Hz", "the two modulation tones"), ("3°", "nominal slope")])]
    s += [H("Overview"), Img("p24_0.png", width=FW * 0.8),
          P("Both beams are radiated from the ground. The localizer marks the runway centerline, the glide marks the descent slope. Seen from an aircraft on approach, 90 Hz dominates on the left (or above), 150 Hz on the right (or below).")]
    s += [H("The components"), Tab([
        ["Element", "Role", "Remember"],
        ["Localizer (LOC)", "Lateral guidance, runway centerline", "VHF, 108.10 to 111.95 MHz. Antenna at the far end of the runway"],
        ["Glide (GS)", "Vertical guidance, slope", "UHF, 329.15 to 335.00 MHz. Antenna near the threshold, offset from the centerline"],
        ["Markers", "Distance-to-threshold markers", "75 MHz. Less and less used"],
        ["DME", "Distance to the runway", "Frequency paired with the LOC, often replaces the markers"],
        ["Approach lighting", "Switch to visual guidance", "Lights lined up on the centerline, before the threshold"],
        ["Monitors", "Continuous monitoring", "Switch to the standby transmitter or shut down if the signal goes out of tolerance"],
    ], [1.6, 2.4, 4])]
    s += [H("The principle: two tones")]
    s += Bul([
        "The depth of modulation of each tone varies with the aircraft's position in the beam.",
        "On the centerline, both tones have the same depth: the DDM is zero. Off to one side, one tone takes over.",
        "The receiver separates the two tones by filtering, measures their amplitudes and works out the deviation.",
    ])
    s += [Img("p25_0.png", width=FW * 0.95, caption="What the aircraft receives: VHF carrier amplitude-modulated by 90 Hz and 150 Hz."), Sp(2)]
    s += [H("DDM versus offset"), Img("p25_1.png", width=FW * 0.95),
          P("Near the centerline, the DDM grows linearly with the offset: this gives proportional guidance. Beyond full scale, it keeps rising slowly, which keeps the correction in the right direction even at large offsets.")]
    s += [H("Reading it in the cockpit"), Tab([
        ["Aircraft position", "Dominant tone", "Needle", "Correction"],
        ["Left of centerline", "90 Hz", "Course needle to the right", "Correct to the right"],
        ["Right of centerline", "150 Hz", "Course needle to the left", "Correct to the left"],
        ["Above the slope", "90 Hz", "Glide needle down", "Descend"],
        ["Below the slope", "150 Hz", "Glide needle up", "Climb or reduce the descent"],
    ], [2, 1.2, 2.4, 2.4]), Sp(2),
        P("The needle shows where the path to follow is: it “points to the centerline”. Flying toward the needle brings the aircraft back onto the beam.", st_cap)]
    s += [H("The radio in numbers"), Tab([
        ["", "Localizer", "Glide"],
        ["Band", "108.10 to 111.95 MHz (VHF)", "329.15 to 335.00 MHz (UHF)"],
        ["Channels", "40 channels. The 100 kHz digit is odd (108.10, 108.15, 108.30...)", "Frequency paired with each localizer frequency"],
        ["Modulation", "AM, 90 Hz and 150 Hz, 20 % each on the centerline", "AM, 90 Hz and 150 Hz, 40 % each on the centerline"],
        ["Dominant tone", "90 Hz on the left, 150 Hz on the right (seen from the approach)", "90 Hz above, 150 Hz below"],
        ["Full scale", "DDM 0.155 (course sector about 5°, adjustable from 3° to 6°)", "DDM 0.175 (about ±0.7° around the slope)"],
        ["Coverage", "±10° up to 25 NM, ±35° up to 17 NM", "±8° up to 10 NM, from 0.45 to 1.75 times the slope angle"],
        ["Identification", "Morse code of 2 or 3 letters, preceded by “I”, 1020 Hz tone", "No identification of its own"],
        ["Polarization", "Horizontal", "Horizontal"],
    ], [1.2, 3.4, 3.4]), Sp(2),
        P("Frequency pairs: 108.10 MHz with 334.70 MHz, 108.15 with 334.55, 110.30 with 335.00, 110.50 with 329.60, 111.90 with 331.10, 111.95 with 330.95.", st_cap)]
    s += [H("The markers"), Tab([
        ["Marker", "Tone", "Light", "Typical position"],
        ["Outer (OM)", "400 Hz, dashes", "Blue", "About 7 km from the threshold"],
        ["Middle (MM)", "1300 Hz, alternating dots and dashes", "Amber", "About 1 km from the threshold"],
        ["Inner (IM)", "3000 Hz, dots", "White", "A few hundred meters from the threshold"],
    ], [1.6, 2.8, 1, 2.6]), Sp(2), P("Positions vary between runways and are published on the approach charts.", st_cap)]
    s += [H("Approach categories"), Tab([
        ["Category", "Decision height", "RVR (runway visual range)"],
        ["CAT I", "60 m (200 ft) or more", "550 m or more (or 800 m visibility)"],
        ["CAT II", "30 to 60 m (100 to 200 ft)", "300 m or more"],
        ["CAT IIIA", "Less than 30 m, or none", "About 200 m or more"],
        ["CAT IIIB", "Less than 15 m, or none", "About 50 to 200 m"],
        ["CAT IIIC", "None", "None (no routine operational use)"],
    ], [1.2, 2.8, 4]), Sp(2),
        P("Rough values (ICAO and EASA); the exact rules depend on the country and the operator. The category actually usable depends on the ground installation, the aircraft equipment and the crew qualification.", st_cap)]
    s += [H("Traps and limits")]
    s += Bul([
        "<b>False glides</b>: the glide also radiates spurious lobes above the true slope (around 6° and 9°). So you intercept the glide from below.",
        "<b>Back beam</b>: the localizer also radiates backwards, with reversed indications if you follow it carelessly.",
        "<b>Critical areas</b>: vehicles and aircraft must stay behind the holding points, because they reflect the beams and distort them.",
        "<b>Terrain and obstacles</b>: reflections off the ground or buildings cause bends in the centerline or the slope.",
        "<b>A single path</b>: ILS requires a straight-in approach. GLS (GBAS) or LPV (SBAS) approaches are satellite-based alternatives.",
    ])
    s += [H("VOR: the omnidirectional beacon"),
          P("The <b>VOR</b> (VHF Omnidirectional Range) is a ground beacon that lets an aircraft know its <b>bearing</b>: the angle at which it sees the beacon, counted from 0 to 360° from magnetic north (a <b>radial</b>). Two or three VORs are enough to find your position on a map; airways often cross at a VOR. It lives in the same band as the ILS localizer.")]
    s += [Tab([
        ["", "VOR"],
        ["Band", "108.00 to 117.95 MHz, 50 kHz channels. From 108 to 111.95 MHz, even tenths (108.00, 108.20...) are VORs and odd tenths (108.10, 108.15...) are ILS localizers"],
        ["Principle", "The beacon sends two 30 Hz signals. The <b>reference</b> signal is the same in every direction (9960 Hz subcarrier frequency-modulated at 30 Hz). The <b>variable</b> signal rotates with the antenna pattern: its phase shift from the reference equals the aircraft's bearing"],
        ["Modulation", "AM; carrier + 30 Hz variable + 9960 Hz subcarrier (FM, ±480 Hz) + Morse identification"],
        ["Identification", "Morse code of 2 or 3 letters, 1020 Hz tone, repeated about every 30 s; on some beacons, a voice as well"],
        ["Polarization", "Horizontal"],
        ["Range", "Line of sight: up to about 200 NM (370 km) at high altitude, much less at low altitude or on the ground"],
        ["Variant", "The <b>DVOR</b> (Doppler VOR) gives the same result using the Doppler effect: more accurate, it is the type used in recent installations. Nothing changes on the receiver side"],
        ["Companion", "The <b>DME</b> measures distance to the beacon (UHF, 962 to 1213 MHz): its frequency is paired with the VOR's"],
    ], [1.2, 6.8]), Sp(2),
        P("In Europe, the number of VORs is slowly being reduced in favor of GNSS (sheet 23): a minimum network is kept as backup.", st_cap)]
    s += [H("Listening to a VOR")]
    s += Bul([
        "<b>Receiver</b>: RTL-SDR dongle in AM, or UV-K1 in AM if the firmware range goes down to 108 MHz (check).",
        "<b>Antenna</b>: horizontal dipole of about 1.25 m for 113 MHz (size in sheet 1, “ILS: localizer” row).",
        "<b>What you hear</b>: the Morse identification at 1020 Hz, sometimes a voice. The 30 Hz and the 9960 Hz cannot be heard (the first is too low, the second is filtered out); you can see them in an FFT of the audio.",
        "<b>What you get from it</b>: the identification lets you recognize the beacon (the letters are on aviation charts) and so estimate your distance to an airport or an airway.",
    ])
    s += [H("Receiving and observing ILS"), Tab([
        ["Need", "Detail"],
        ["Receiver", "RTL-SDR dongle, in AM mode (sheet 3)"],
        ["Antenna", "Horizontal dipole (horizontal polarization): sizes in sheet 1, ILS rows (two equal elements, each half the given length)"],
        ["Software", "SDR++, SDR# or GQRX to listen, Audacity or a Python script (FFT) to measure"],
        ["What you hear", "The localizer's Morse identification (1020 Hz)"],
        ["What you measure", "In the audio spectrum, two lines at 90 Hz and 150 Hz. Their amplitude ratio varies with the position in the beam"],
    ], [1.4, 6.6]), Sp(2),
        P("Reception is only possible near an airport, and mostly along the approach path: the localizer radiates ahead of the runway and little to the sides. The glide is even more directional.", st_cap),
        Sp(3), Note("Good to know.", "ILS is a safety-critical navigation aid. Never use it to navigate and <b>never transmit on these frequencies</b>: interference can put lives in danger and is heavily punished.")]
    return s
