# -*- coding: utf-8 -*-
from lib import *


def body():
    s = []
    s += Fiche("k11", 9, "K11", "Antennas to build", "Eight plans: V dipole, vertical, J-pole, half-wave wire, then four antennas for satellites", "calculated plans, to be tuned")
    s += [Note("Before you start.",
               "The lengths come from the formula on sheet 1 (λ = 299.79 / f in m, with f in MHz) and the 0.95 factor for a conductor in air. They are <b>theoretical</b>: cut 3 to 5 % too long, then shorten in small steps while watching the SWR on an analyzer (nanoVNA type) or, without a meter, while listening to a beacon or a known signal. These antennas are for <b>listening</b>; to transmit, you must be a radio amateur on that band and hold the matching authorization.")]
    s += [H("Which antenna to choose"), Tab([
        ["Plan", "Frequency", "To listen to", "Difficulty"],
        ["1. V dipole", "137 MHz", "137 MHz weather satellites (Meteor LRPT), VHF in general", "Easy"],
        ["2. λ/4 vertical", "VHF to UHF", "FM, aviation, ADS-B, PMR, sondes", "Easy"],
        ["3. J-pole", "137 to 162 MHz", "Marine VHF, AIS, 2 m", "Medium"],
        ["4. Half-wave wire (EFHW)", "HF 3 to 30 MHz", "80 / 40 / 20 / 15 / 10 m, broadcasting, radio amateurs", "Medium"],
        ["5. CJU (loop + rod)", "~435 MHz", "UHF satellites, hand-held", "Medium"],
        ["6. IOio (EA4CYQ)", "145 and 435 MHz", "FM amateur satellites, hand-held", "Hard"],
        ["7. SATCOM EA1HBX", "240 to 290 MHz", "Military UHF satellites (listening only)", "Medium"],
        ["8. Turnstile I6IBE", "255.55 MHz", "Military UHF satellites, circular polarization", "Hard"],
    ], [2.6, 2.0, 4.6, 1.5])]
    s += [H("A. Simple antennas")]
    s += [H("1. V dipole"), Img("ant_vdipole.png", width=FW * 1.0)]
    s += Bul([
        "Two elements of λ/4 × 0.95, 120° apart, horizontal, with a clear view of the sky. The feed point is in the center, on an insulating mount.",
        "The coax comes in from below. Make 5 turns of Ø 15 cm at the feed point, to stop currents running back down the cable (choke).",
        "For another frequency, take the element length from the table further down.",
    ])
    s += [H("2. Quarter-wave vertical (ground plane)"), Img("ant_gp.png", width=FW * 1.0)]
    s += Bul([
        "One element of λ/4 × 0.95 connected to the center pin of a socket, four radials of the same length as the element (≈ λ/4) connected to its ground, sloping down at 45°. The antenna is <b>omnidirectional</b>, vertically polarized, like the whips of handheld radios and repeaters.",
        "For the UV-K1, the element alone screws onto the SMA (the radio's case acts as the ground plane); with the radials, put the socket on a mast or a roof and connect it to the radio with a short coax.",
        "Variant for ADS-B (1090 MHz): 6.5 cm element, 7 cm radials, on a piece of circuit board or a metal plate.",
    ])
    s += [H("3. J-pole"), Img("ant_jpole.png", width=FW * 1.0)]
    s += Bul([
        "A 3λ/4 tube bent into a J: the short side (λ/4 stub) matches the impedance, the long side (λ/2) radiates. No radials, no balun: the antenna is fixed at the top of a mast, away from metal objects.",
        "The cable tap point is set by sliding it (3 to 6 cm from the bottom on VHF), using the analyzer. Solder once the SWR is at its lowest, then protect the joint (heat-shrink, silicone) and plug the top of the tube.",
        "Gain of 2 to 3 dBi, vertical polarization: suited to marine, AIS and repeaters.",
    ])
    s += [H("4. End-fed half-wave wire (EFHW)"), Img("ant_efhw.png", width=FW * 1.0)]
    s += Bul([
        "A λ/2 × 0.95 wire connected to a 49:1 impedance transformer (unun): the end of a half-wave wire shows about 2500 Ω, which the unun brings down to around 50 Ω. Cut for 40 m, it also works on 20 m, 15 m and 10 m (harmonics). Cut for 80 m around 3.65 MHz, its harmonics fall above the 20 and 15 m bands: cut it for around 3.55 MHz, or accept a compromise.",
        "A 2 to 3 m counterpoise starts from the unun; otherwise the coax acts as the counterpoise, with a few ferrites near the unun. Stretch the wire 5 m high or more, sloping toward a tree or a mast.",
        "It is the quickest to put up on HF: one wire, two ropes. The unun winding is 3 turns and 21 turns on an FT240-43 toroid to go down to 80 m (2 and 14 turns are only enough from 40 m up): calculation on sheet 44.",
    ])
    s += [H("B. Antennas for satellites (UHF)"),
          P("Satellites pass quickly and change direction: a directional antenna has to be followed by hand. The antennas in this chapter are therefore <b>light</b>, to hold in your hand or set on a tripod, and several have <b>circular polarization</b> (turnstile), which avoids fading caused by the satellite's rotation. The dimensions come from amateur plans redrawn for this guide, not built or tried. For frequencies and link content, see sheet 34. <b>Listening is free; never transmit</b> to military satellites.")]
    s += [H("5. “CJU” antenna: loop and rod"), Img("sat_cju.png", width=FW * 1.0)]
    s += Bul([
        "A 232 × 107 mm rectangular loop and a 336 mm rod, 50 mm below it, on two parallel supports: very compact, it fits in a bag.",
        "Italian plan, author not stated. The frequency is not given: the dimensions match about 435 MHz (loop perimeter ≈ λ, rod ≈ λ/2).",
        "The original plan gives no tuning: measure the SWR before using the antenna. Ø 2 mm wire, watertight solder joints.",
    ])
    s += [H("6. “IOio” antenna (EA4CYQ): FM satellites on VHF and UHF"), Img("sat_ioio.png", width=FW * 1.0)]
    s += Bul([
        "Two rectangular loops, each with its reflector rod, on a Ø 25 mm PVC tube held in the hand: one for 145 MHz, one for 435 MHz. A V/U duplexer joins the two onto a single cable.",
        "VHF loop 705 × 324 mm (perimeter ≈ λ at 145 MHz), UHF loop 238 × 108 mm (≈ λ at 435 MHz): the frequency is worked out from the dimensions. Plan dated 31-10-2000.",
        "It is the most complex in this chapter: copper clamps, RG223 cable and duplexer. Allow half a day.",
    ])
    s += [H("7. EA1HBX SATCOM antenna: two crossed dipoles"), Img("sat_ea1hbx.png", width=FW * 1.0)]
    s += Bul([
        "Four copper or aluminum plates of 25.4 × 3.81 cm form two crossed dipoles. They are fed by two pieces of RG59 (75 Ω, vf 0.66) of 34.3 and 8.89 cm, whose center conductors and braids are joined at the N connector.",
        "Stated band: 240 to 290 MHz (military UHF satellites). Dimensions taken from the plan; they are not recalculated, so check the phase difference before relying on them.",
    ])
    s += [H("8. I6IBE 255.55 MHz turnstile"), Img("sat_i6ibe.png", width=FW * 1.0)]
    s += Bul([
        "Two crossed 58.5 cm dipoles (Ø 2 mm brass on a circuit board hub), with two 62 cm reflectors crossed 19.7 cm behind, on a wooden boom. Right-hand circular polarization.",
        "Feed: two RG58 cables of 19.3 and 38.9 cm. The 19.6 cm difference is a quarter wave in the cable and shifts the dipoles by 90°. The four center conductors are soldered, then two 23.44 cm 75 Ω TV cables in parallel lead back to the SO-239 connector.",
        "Plan by I6IBE (Ivo Brugnera, 2009), designed for receiving and transmitting on military UHF satellites. In this guide, it is for listening only.",
    ])
    s += [H("Lengths to cut (0.95 factor)"), Tab([
        ["Band / use", "f (MHz)", "V dipole: each element", "Vertical: element; radials", "J-pole: stub / radiator / total", "J spacing"],
        ["137 MHz weather satellites", "137.5", "51.8 cm", "51.8 cm; 52 cm", "51.8 / 103.6 / 155 cm", "4.0 cm"],
        ["2 m / APRS", "145", "49.1 cm", "49.1 cm; 49 cm", "49.1 / 98.2 / 147 cm", "3.8 cm"],
        ["Marine VHF", "156.8", "45.4 cm", "45.4 cm; 45 cm", "45.4 / 90.8 / 136 cm", "3.5 cm"],
        ["AIS", "162", "44.0 cm", "44.0 cm; 44 cm", "44.0 / 87.9 / 132 cm", "3.4 cm"],
        ["70 cm / LPD433", "433", "16.4 cm", "16.4 cm; 16 cm", "16.4 / 32.9 / 49 cm", "1.3 cm"],
        ["PMR446", "446.1", "16.0 cm", "16.0 cm; 16 cm", "16.0 / 32.0 / 48 cm", "1.2 cm"],
        ["ADS-B", "1090", "6.5 cm", "6.5 cm; 7 cm", "not recommended", "-"],
    ], [2.0, 1.0, 1.8, 2.0, 2.5, 1.2]), Sp(2),
        Tab([
        ["EFHW (λ/2 wire)", "f (MHz)", "Wire length", "Counterpoise", "Usable bands"],
        ["80 m", "3.55", "40.1 m", "3 to 5 m", "80 m, 40 m (2nd harmonic), 20 m, 15 m"],
        ["40 m", "7.1", "20.1 m", "2 to 3 m", "40 m, 20 m, 10 m"],
        ["20 m", "14.2", "10.0 m", "1.5 to 2 m", "20 m, 10 m"],
    ], [2.0, 1.0, 1.8, 1.6, 4.0]), Sp(2),
        P("Values calculated for elements in air, to be checked with an analyzer: a thick tube or an insulated wire shortens the length by a few percent. These plans are amateur radio classics calculated from memory: check the unun and the J-pole tap point against a reliable diagram before any use for transmitting.", st_cap)]
    s += [H("Other useful antennas: portable Yagi, QFH, discone"), Tab([
        ["Antenna", "What for", "Principle and size", "Good to know"],
        ["Portable 2 m / 70 cm Yagi", "FM amateur satellites (listening, and transmitting with a callsign), fox hunting", "A directional antenna with 3 elements on 2 m and 7 on 70 cm on a single boom of about 1 m, hand-held (“Arrow” type). Gain about 7 to 10 dBi", "Point it at the satellite and follow its path (tracking app). Doppler means correcting the frequency during the pass: about ±3 kHz on 2 m, ±10 kHz on 70 cm"],
        ["QFH (quadrifilar helix)", "137 MHz weather satellites (Meteor LRPT; NOAA APT has stopped), which transmit with circular polarization", "Two crossed helical loops of different sizes, about 50 to 60 cm tall for 137 MHz. Dome-shaped pattern pointing up", "No tracking needed: mount it vertically, in the clear. More sensitive than the V dipole toward the zenith. Follow the plan to the letter (PVC tube and copper wire)"],
        ["Discone", "Wideband listening 25 to 1300 MHz: aviation, marine, PMR, emergencies", "A disc above a cone. For a lowest frequency f in MHz: cone side length ≈ 71 / f in meters, disc diameter ≈ 0.7 times that length", "Vertical polarization, low gain, but one cable to listen to everything. For 108 MHz, 66 cm cone and 46 cm disc. SO-239 or N connector, 50 Ω"],
    ], [1.3, 1.8, 2.7, 2.2]), Sp(2),
        P("Indicative dimensions: a Yagi or a QFH is tuned to the millimeter. Rely on a published plan and check the result with an analyzer.", st_cap)]
    s += [H("Materials and safety")]
    s += Bul([
        "<b>Supplies</b>: 50 Ω coax (RG58, or better RG213 beyond 10 m), SMA / BNC / SO-239 socket, 2 mm copper wire, heat-shrink, stainless clamps, ferrites, PVC tube for the mast.",
        "<b>Soldering</b>: element to the center pin, radials to the socket ground; then protect against water (varnish, silicone, heat-shrink).",
        "<b>Safety</b>: put them up far from any power line, in calm weather and with two people. A mast or wire that touches a power line can kill. An outdoor antenna needs grounding and a lightning arrester.",
    ])
    return s
