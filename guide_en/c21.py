# -*- coding: utf-8 -*-
"""GPS and GNSS sheet (placed after Bluetooth and Wi-Fi, chapter 5)."""
from lib import *
from reportlab.platypus import CondPageBreak


def story():
    s = []
    s += Fiche("23", 4, "23", "GPS and GNSS: finding your position by satellite", "GPS, GLONASS, Galileo and BeiDou: principle, signals and uses in this guide", "from memory, to be checked")
    s += [Note("In short.",
               "<b>GNSS</b> (global navigation satellite system) gives the position and the exact time anywhere on Earth. This guide covers four of them: the American <b>GPS</b>, the Russian <b>GLONASS</b>, the European <b>Galileo</b> and the Chinese <b>BeiDou</b>. "
               "A receiver only <b>receives</b>: it transmits nothing. The UV-K1 has no GPS; the position is entered by hand (sheet 29 for APRS) or comes from an external module, a smartphone or a tracker.")]
    s += [Sp(3), H("How it works")]
    s += [Img("gps_trilat.png", width=FW * 0.55, max_h=76 * mm, caption="Each satellite sends the time from its atomic clock and its position. The signal delay gives the distance, and three distances give a point.")]
    s += Bul([
        "<b>Distance</b>: the signal travels at the speed of light; by multiplying its delay Δt by c, the receiver gets the distance to each satellite (about 70 to 90 ms of travel).",
        "<b>Position</b>: three distances define a point in space; a <b>fourth satellite</b> is needed because the receiver's clock, much less accurate than an atomic clock, adds an unknown error that the calculation removes.",
        "<b>Very weak signal</b>: at reception, the signal is weaker than the noise (around −130 dBm). It is spread in frequency by a code (CDMA for GPS and Galileo) and then recovered by correlation, which is why active antennas are used.",
        "<b>Accuracy</b>: a few meters with a simple receiver, better with several constellations and two frequencies. The time is accurate to a few tens of nanoseconds: it is what synchronizes networks, radiosondes and clocks.",
    ])
    s += [H("The four systems"), Tab([
        ["", "GPS (United States)", "GLONASS (Russia)", "Galileo (Europe)", "BeiDou (China)"],
        ["Satellites in service", "About 31", "About 24", "About 28 to 30", "About 45 to 50"],
        ["Altitude", "≈ 20,200 km", "≈ 19,100 km", "≈ 23,222 km", "≈ 21,500 km (plus geostationary satellites)"],
        ["Inclination, planes", "55°, 6 planes", "64.8°, 3 planes", "56°, 3 planes", "55°, 3 planes (plus inclined orbits)"],
        ["Civil frequencies", "L1 1575.42 MHz; L2 1227.60 MHz; L5 1176.45 MHz", "L1 ≈ 1598 to 1606 MHz; L2 ≈ 1246 MHz", "E1 1575.42; E5a 1176.45; E5b 1207.14; E6 1278.75 MHz", "B1I 1561.098; B1C 1575.42; B2a 1176.45; B2b 1207.14; B3 1268.52 MHz"],
        ["Sharing method", "CDMA: same frequency, different codes", "Historic FDMA: one frequency per satellite (CDMA added on recent ones)", "CDMA", "CDMA"],
        ["Special feature", "The oldest and most widespread", "Useful at high latitudes; often combined with GPS", "Civil; search and rescue service linked to 406 MHz beacons (sheet 25)", "Worldwide coverage; built-in short messaging, unique to BeiDou"],
    ], [1.0, 1.6, 1.6, 1.8, 2.0]),
          P("Rounded orders of magnitude, which change with launches and retirements: check the current figures (official status pages of each system).", st_cap), Sp(2)]
    s += [H("Improving accuracy: EGNOS and SBAS systems"),
          P("An SBAS system adds to the navigation satellites a few <b>geostationary</b> satellites that broadcast corrections and a confidence index on the GPS L1 frequency (1575.42 MHz). In Europe, it is <b>EGNOS</b>: accuracy improves to about 1 to 2 m, and signal integrity is monitored, which allows aircraft to fly LPV approaches (sheet 15). The same principle exists elsewhere: WAAS (United States), MSAS (Japan), GAGAN (India). A current consumer receiver uses them on its own, with no setting needed.")]
    s += [Img("gps_orbits.png", width=FW * 0.5, max_h=80 * mm, caption="Altitudes to scale: the four systems orbit between 19,000 and 23,000 km, about half the height of the geostationary orbit (sheet 34)."), Sp(2)]
    s += [H("Where the signals are"), Img("gps_freq.png", width=FW, max_h=58 * mm, caption="L band: above the radio's range, but within that of an RTL-SDR dongle (up to about 1.7 GHz) with a suitable active antenna.")]
    s += [H("A GNSS receiver in practice")]
    s += Bul([
        "<b>Modules</b>: small modules with a u-blox chip (NEO-6M to M10 series) or equivalent give the position over a 9600-baud serial link as <b>NMEA</b> sentences. A recent module tracks several constellations at once (GPS, GLONASS, Galileo, BeiDou), which speeds up the fix.",
        "<b>Antenna</b>: a small active patch antenna (powered at 3 to 5 V by the module) laid flat, with a clear view of the sky. Inside a building or under a dense tree, the fix is lost.",
        "<b>Start-up</b>: on a “cold start” (no data in memory) the first fix takes 30 seconds to a few minutes; on a “hot start” a few seconds.",
        "<b>Time</b>: the module also outputs a pulse every second (PPS), used to discipline a clock or a computer.",
    ])
    s += [Code("$GNGGA,092750.000,4807.038,N,01131.000,E,1,10,0.9,545.4,M,46.9,M,,*4A\n"
               "$GNRMC,092750.000,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6E\n"
               "(UTC time 09:27:50; latitude 48°07.038 N; longitude 11°31.000 E; 10 satellites; altitude 545.4 m)"),
          P("Example NMEA sentences: GGA gives the position, the altitude and the number of satellites; RMC the position, the speed and the date. The GN prefix means several constellations; GP, GL and GA mean GPS, GLONASS and Galileo alone.", st_cap), Sp(2)]
    s += [H("What GNSS brings to the other sheets")]
    s += [Tab([
        ["Use", "Role of GNSS", "Sheet"],
        ["Radiosondes", "The sonde finds its position by GPS and sends it: this is what lets you track it and find it.", "18"],
        ["Meshtastic, MeshCore", "Nodes share their position on the network map if a GNSS module is fitted.", "20, 21"],
        ["APRS", "A tracker sends its position from a GPS; with the UV-K1 APRS Edit app, you enter the position by hand.", "29"],
        ["Distress beacons", "Modern 406 MHz beacons add their GNSS position to the message; Galileo sends back the acknowledgement.", "25"],
        ["Fox hunting", "Position of the receiver and of the measuring point to cross-check a bearing.", "36"],
        ["Radiosonde and GeoNav", "The GeoNav app calculates azimuth and distance from your “home” position.", "K20"],
    ], [1.6, 5.2, 0.8])]
    s += [Note("Jamming and spoofing.", "GNSS signals are tiny: a small jammer is enough to drown them, and a fake signal can fool a receiver (spoofing). Conflict zones, ports and areas around sensitive sites suffer from it regularly. "
                "As a user of a receiver, never trust a single source for safety: compare with a map, a watch, a compass. Transmitting on these frequencies is illegal.")]
    s += [Sp(3)] + NotesBox(3, "Personal notes (module used, antenna, position tests)")
    return s
