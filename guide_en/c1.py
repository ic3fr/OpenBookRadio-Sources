# -*- coding: utf-8 -*-
from lib import *
from reportlab.platypus import CondPageBreak


def fm(x):
    s = f"{x:.2f} m" if x >= 1 else f"{x * 100:.1f} cm"
    return s


def size_row(name, f):
    fs = (f"{f:.4f}".rstrip("0").rstrip("."))
    return [name, fs, fm(300 / f), fm(142.5 / f), fm(71.25 / f)]


def story():
    s = []
    # ------------------------------------------------------------------ SHEET 1
    s += Fiche("1", 0, "1", "Waves, propagation and antennas", "Principles, formulas and sizes to use", "values from memory")
    s += [H("From sound to light: where radio waves fit"),
          Img("spectre_frise.png", caption="Wave timeline, on a logarithmic scale (each mark multiplies the frequency by 10). Sound is a vibration of matter: the ear hears from 20 Hz to 20 kHz. Radio waves, light and X-rays are all electromagnetic waves: only a small window is visible. The higher the frequency, the shorter the wave (λ = 300 / f, in meters and MHz).")]
    s += [H("Reference stations around the world"),
          Img("antennes_monde_v2.png", caption="Main stations you can listen to, with their frequencies: time signals (circle: range of about 1500 km for longwave stations), VOLMET, radiofax, geostationary weather satellites, radiosonde launch sites and the 18 beacons of the IBP, the NCDXF / IARU International Beacon Project (sheet 26 bis; approximate positions). "
              "Positions and frequencies from memory: check before use (CHU, BPC, RWM, VOLMET and radiofax not confirmed online). Broadcast stations are not shown: their frequencies change with the season.", max_h=96 * mm)]
    s += [PageBreak()]
    s += [H("Radio waves in short")]
    s += Bul([
        "A radio wave is an electromagnetic wave: an electric field and a magnetic field that travel together, at the speed of light, <b>c = 300,000 km/s</b> (299,792 km/s in a vacuum).",
        "Frequency <b>f</b> (in Hz: oscillations per second) and wavelength <b>λ</b> (distance covered during one oscillation) are linked by <b>λ = c / f</b>. The higher the frequency, the shorter the wavelength, so the smaller the antennas.",
        "<b>Polarization</b>: direction of the electric field, vertical or horizontal depending on the antenna. Two antennas with crossed polarizations lose about 20 dB. In VHF/UHF FM, polarization is vertical; in weak-signal SSB/CW, horizontal.",
        "An antenna transmits and receives in the same way (<b>reciprocity</b>): a good transmitting antenna is also a good listening antenna.",
    ])
    s += [H("How waves travel"), Img("p03_prop.png", caption="Principle diagram: ground wave, sky wave reflected by the ionosphere, line of sight.")]
    s += Bul([
        "<b>Ground wave</b> (below ~3 MHz): follows the curve of the Earth, better over the sea. By day, the D layer absorbs MF: only the ground wave carries (a few hundred km). At night, the D layer disappears and the sky wave brings distant stations on mediumwave.",
        "<b>Sky wave</b> (HF, 3 - 30 MHz): the ionosphere (E and F layers, ionized by the Sun) reflects the wave. One hop reaches 2000 to 4000 km, several hops go round the world. Between the end of the ground wave and the point where the wave comes back down lies the <b>skip zone</b>.",
        "<b>MUF</b> (maximum usable frequency): above it, the wave goes through the ionosphere. It rises with solar activity (cycle of about 11 years) and by day. The high bands (15, 12, 10 m) only open when it is high; the low bands (80, 160 m) work mostly at night.",
        "<b>Line of sight</b> (VHF, UHF and above): the wave does not follow the Earth. Range is limited to the <b>radio horizon</b>, a little beyond the optical horizon because of refraction.",
        "<b>Special propagation</b>: sporadic E (50 - 144 MHz, mostly in summer, 1000 to 2000 km), tropospheric ducting (temperature inversion: a few hundred km in VHF/UHF), meteor scatter (50 - 144 MHz), moonbounce (EME), satellites. Above 10 GHz, rain strongly weakens the signal.",
    ])
    s += [H("Reading space weather and the grey line"), Tab([
        ["Indicator", "What it is", "How to use it"],
        ["SFI (solar flux)", "Measure at 10.7 cm of the Sun's activity, published every day (NOAA SWPC)", "Around 70: high bands closed. From 100 to 150: 15 m and 12 m open. Above 150: 10 m often open. Rough values from memory"],
        ["K index (and A)", "Disturbance of the Earth's magnetic field, from 0 to 9 (A is the daily average)", "K from 0 to 2: quiet, stable HF. K from 3 to 4: unsettled. K of 5 or more: geomagnetic storm, degraded HF, blackouts at high latitudes, auroras"],
        ["Grey line", "Day-night transition zone around the Earth (the terminator)", "At sunrise and sunset, D-layer absorption is low while the F layer still reflects: long-distance contacts on 160 to 40 m are at their best along this line. Online grey-line maps on many amateur radio sites"],
    ], [1.3, 2.7, 4.0]), Sp(2),
        P("Common sources: NOAA SWPC bulletin, amateur radio propagation sites (showing SFI, K and the grey line). Values are for the current day and change within a few hours.", st_cap)]
    s += [H("Bands and main propagation"), Tab([
        ["Band (ITU)", "Frequencies", "Wavelength", "Main propagation", "Typical range"],
        ["LF", "30 - 300 kHz", "10 km - 1 km", "Ground wave", "Several hundred to thousands of km"],
        ["MF", "300 kHz - 3 MHz", "1 km - 100 m", "Ground by day, sky at night", "~300 km by day, very far at night"],
        ["HF", "3 - 30 MHz", "100 m - 10 m", "Sky (ionosphere)", "Regional to worldwide, depending on time and Sun"],
        ["VHF", "30 - 300 MHz", "10 m - 1 m", "Line of sight; Es, tropo", "Radio horizon; exceptionally 1000 km and more"],
        ["UHF", "300 MHz - 3 GHz", "1 m - 10 cm", "Line of sight; tropo", "Radio horizon"],
        ["SHF", "3 - 30 GHz", "10 cm - 1 cm", "Strict line of sight", "Point-to-point links, satellites"],
    ], [1, 1.4, 1.4, 2, 2.6])]

    s += [H("How an antenna works"), Img("p04_antenne.png", caption="Half-wave dipole, quarter-wave vertical, Yagi.")]
    s += Bul([
        "An alternating current in a conductor radiates a wave. The antenna is efficient when it is <b>resonant</b>: its electrical length is an odd multiple of λ/4 (seen from the feed point), the current is then at its maximum at the feed point and the impedance is purely resistive, so little energy is sent back to the transmitter.",
        "<b>Half-wave dipole</b>: two λ/4 elements, fed in the center. Impedance of about 73 Ω in free space (close to 50 Ω as an “inverted V”).",
        "<b>Quarter-wave vertical</b>: one λ/4 element above a ground plane (or λ/4 radials). The ground “mirrors” the other half. Impedance of about 36 Ω with horizontal radials, close to 50 Ω with radials sloping at 45°. Radiates in all horizontal directions, at a low angle, useful for DX.",
        "<b>Gain</b>: an antenna adds no power, it concentrates the radiation. It is given in dBi (compared with an isotropic source) or in dBd (compared with a dipole). +3 dB = power × 2; +6 dB = range × 2 in free space.",
        "<b>Height</b>: a horizontal antenna more than λ/2 above ground has a low take-off angle (DX). Lower (λ/8 to λ/4), it sends energy upward: regional NVIS propagation on 80 and 40 m (0 - 500 km).",
        "<b>Balanced and unbalanced</b>: a dipole is balanced, a coax is unbalanced. A <b>balun</b> (1:1 or 4:1) stops current from flowing back on the cable (stray radiation, noise). End-fed half-wave antennas (EFHW) use a <b>49:1 unun</b>.",
    ])
    s += [H("Formulas"), Tab([
        ["Calculation", "Formula", "Example"],
        ["Wavelength", "λ (m) = 300 / f (MHz)", "145 MHz: 300 / 145 = 2.07 m"],
        ["Half-wave dipole", "L (m) = 142.5 / f (MHz)", "7.1 MHz: 142.5 / 7.1 = 20.1 m (2 × 10.0 m)"],
        ["Quarter-wave vertical", "L (m) = 71.25 / f (MHz)", "145 MHz: 71.25 / 145 = 49 cm"],
        ["5/8-wave vertical", "L (m) = 178 / f (MHz) (with 0.95)", "145 MHz: 178 / 145 = 1.23 m"],
        ["Full-wave loop", "L (m) = 306 / f (MHz)", "14.2 MHz: 306 / 14.2 = 21.5 m perimeter"],
        ["Half-wave cable", "L (m) = 150 × VF / f (MHz)", "145 MHz, VF 0.66: 150 × 0.66 / 145 = 68 cm"],
        ["Yagi (rough values)", "Driven element 0.47 λ; reflector 0.49 λ; directors 0.43 to 0.45 λ", "Spacing 0.15 to 0.25 λ"],
        ["Discone", "Cone side length (m) = 71.25 / fmin (MHz)", "fmin 100 MHz: 71 cm"],
        ["Gain in dB", "G (dB) = 10 log (P2 / P1); dBi = dBd + 2.15", "× 10 in power: +10 dB"],
        ["Reflection coefficient", "Γ = (ZL - Z0) / (ZL + Z0)", "100 Ω on 50 Ω: Γ = 1/3"],
        ["SWR", "SWR = (1 + |Γ|) / (1 - |Γ|)", "Γ = 1/3: SWR = 2.0"],
        ["Reflected power", "Preflected / P = Γ<super>2</super>", "SWR 2: 11 %; SWR 3: 25 %"],
        ["EIRP / ERP", "EIRP (dBm) = P (dBm) - cable loss (dB) + G (dBi); ERP = EIRP - 2.15 dB", "5 W, 1 dB loss, 2.15 dBi: 5 W × 0.79 × 1.64 = 6.5 W EIRP"],
        ["Radio horizon", "d (km) = 4.12 × (√h1 + √h2), h in meters", "Aircraft at 10,000 m, ground at 10 m: 4.12 × (100 + 3.2) = 425 km"],
        ["Free-space path loss", "A (dB) = 32.44 + 20 log f (MHz) + 20 log d (km)", "145 MHz, 100 km: 32.4 + 43.2 + 40 = 115.7 dB"],
        ["Link budget", "Preceived = Ptransmitted + Gt + Gr - A - losses", "Each dB of loss costs 1 dB of signal"],
        ["Dish gain", "G = 10 log (η (π D / λ)<super>2</super>), η ≈ 0.55", "D 0.6 m at 12 GHz: about 35 dBi"],
    ], [1.5, 3, 3])]
    s += [Sp(3), P("<b>Velocity factor (VF)</b>: solid coax 0.66; foam-dielectric coax 0.80; twin-lead line 0.90 to 0.95. For a wire element in air, the 0.95 “shortening” factor is already included in the 142.5 and 71.25 lengths above.")]

    s += [H("Sizes to use (theoretical values)")]
    items = [("160 m", 1.85), ("80 m", 3.65), ("40 m", 7.1), ("30 m", 10.12), ("20 m", 14.2), ("15 m", 21.2), ("10 m", 28.5),
             ("CB (channel 19)", 27.185), ("6 m", 50.15), ("ILS: localizer", 110), ("Aviation distress", 121.5), ("Aviation (mid-band)", 125),
             ("ACARS", 131.725), ("Weather satellites 137 MHz", 137.5), ("2 m / APRS", 145), ("Marine VHF", 156.8), ("AIS", 162),
             ("ILS: glide (UHF)", 332), ("Radiosondes", 403), ("70 cm", 433), ("PMR446", 446), ("868 MHz sensors", 868.3),
             ("ADS-B", 1090), ("23 cm", 1296)]
    rows = [["Band / use", "Frequency (MHz)", "λ", "Dipole λ/2", "Vertical λ/4"]] + [size_row(n, f) for n, f in sorted(items, key=lambda x: x[1])]
    s += [Tab(rows, [2.6, 1.6, 1.4, 1.4, 1.4]), Sp(3),
          P("<b>Single reference table.</b> All receiving sheets point here for antenna size: do not recalculate elsewhere. Lengths for wire elements in air (0.95 factor included); for the ILS, the dipole is horizontal, with two equal elements each half the given length. "
            "For weather satellites at 137 MHz (Meteor LRPT), use a V dipole: two elements of about 52 cm at an angle of 120°, horizontal. Always measure: walls, the mast and the height shift the resonance. Cut 3 to 5 % long, then trim with the analyzer.")]

    s += [H("Which antenna for what?"), Tab([
        ["Antenna", "Principle and size", "Gain / impedance", "Use"],
        ["Half-wave dipole", "2 elements of λ/4, center-fed, horizontal or inverted V", "2.15 dBi, 50 to 73 Ω", "Basis of every HF antenna, good listening on 40 and 80 m"],
        ["Vertical λ/4", "Vertical element + at least 4 radials of λ/4", "~0 dBi, 36 Ω", "DX, VHF/UHF FM, CB, car antenna"],
        ["Long / random wire", "10 to 20 m of wire, with a 9:1 unun or a tuner", "Variable", "HF and shortwave multi-band listening, discreet"],
        ["EFHW (end-fed)", "λ/2 wire on the lowest band, 49:1 unun, multi-band (harmonics)", "~2 dBi, ~2500 Ω at the feed point", "Portable, 80/40/20/15/10 m"],
        ["Full-wave loop", "Perimeter of 306 / f (MHz)", "~3 dBi, 100 to 120 Ω", "Less sensitive to noise, good for receiving"],
        ["Yagi", "Driven element + reflector + directors, boom of 0.5 to 3 λ", "3 el.: 7 dBi; 5 el.: 10 dBi; 10 el.: 13 dBi", "Directional: DX, satellites, VHF/UHF"],
        ["Discone / wideband", "Disc + cone, covers ~25 to 1300 MHz", "0 to 2 dBi, vertical", "Scanner, aviation, marine, PMR listening"],
        ["Collinear / 5/8 λ", "Several stacked sections; 5/8 λ = 178 / f", "3 to 6 dBi", "VHF/UHF repeaters, ADS-B, base stations"],
        ["Magnetic / active loop", "Small tuned loop, or short sensor + amplifier", "Low efficiency, narrow band", "HF and LF in a small space, listening"],
        ["Dish", "Reflector + feed at the focus", "30 to 40 dBi", "Satellites, microwaves"],
    ], [1.6, 3.2, 2.2, 2.6])]
    s += [H("Practical tips")]
    s += Bul([
        "<b>Height and clearance</b> matter more than gain: in VHF/UHF, each extra meter extends the radio horizon. Keep the antenna away from metal walls and cables.",
        "<b>Cable</b>: losses rise with frequency and length (rough values: RG58 ~15 dB / 100 m at 145 MHz, ~30 dB / 100 m at 435 MHz; RG213 about half). Keep the cable short in UHF.",
        "<b>SWR</b>: below 1.5 is very good, 2 is acceptable. When receiving, a high SWR mostly shows a fault (contact, length, cable).",
        "<b>Safety</b>: no antenna near power lines; grounding and lightning arrester outdoors.",
        "<b>UV-K1</b>: the stock whip is a compromise. An SMA quarter-wave tuned to the band you listen to (table above), or an outdoor antenna, clearly improves reception.",
    ])

    # ------------------------------------------------------------------ SHEET 2
    s += [CondPageBreak(100 * mm), H("Measuring your antenna: the NanoVNA"),
          Note("In short.", "The <b>NanoVNA</b> is a small, cheap, portable vector network analyzer. Connected to the antenna, it plots its <b>matching curve</b> over a frequency range in a few seconds: you see where it resonates, its SWR and its impedance, without transmitting any power. "
               "It is the tool for the antenna sheets (sheets DIY01 to DIY10) and baluns (sheet DIY02): cut, measure, correct."),
          Sp(2),
          Img("nanovna_setup.png", width=FW, max_h=70 * mm, caption="Measurement setup (left) and Smith chart (right): the closer the curve passes to the center (50 Ω), the better the antenna is matched."),
          Img("nanovna_s11.png", width=FW, max_h=64 * mm)]
    s += Bul([
        "<b>What it measures</b>: on port CH0, the reflection coefficient S11 (return loss in dB, SWR, impedance R + jX, Smith chart); between CH0 and CH1, the transmission S21 (filters, attenuators, cables). The range depends on the model (from a few tens of kHz to 1.5 GHz on the common NanoVNA-H and H4 models, more on pricier versions).",
        "<b>Calibration</b>: before each series of measurements, calibrate over the range used with OPEN (nothing), SHORT (short circuit) and LOAD (50 Ω), <b>at the end of the cable</b> you use. Change range or cable: calibrate again.",
        "<b>Tuning an antenna</b>: sweep wide, find the S11 dip (the lowest SWR), then shorten the elements to move up in frequency or lengthen them to move down. One millimeter counts in VHF and UHF.",
        "<b>Reading the result</b>: an SWR below 2 (S11 under −9.5 dB) is acceptable, below 1.5 very good. A good SWR says nothing about gain or radiation: a 50 Ω dummy load gives a perfect SWR.",
        "<b>Precautions</b>: keep the antenna away from objects and your body during the measurement; add a choke (sheet DIY02) if the curve changes when you touch the cable; never connect the NanoVNA to an antenna linked to a transmitter that is on.",
        "<b>Software</b>: NanoVNA-Saver on a computer lets you save curves, overlay them and export files.",
    ])
    s += [P("To go further: resonance of a circuit and an antenna (sheet 41), decibels and power (sheet 40).", st_cap)]
    s += Fiche("2", 0, "2", "Listening settings", "Modes, bandwidth, squelch, gain and audio connection", "values from memory")
    s += [H("The settings that make the difference"), Tab([
        ["Setting", "Usual values"],
        ["Modulation", "<b>FM</b>: marine, VHF/UHF amateur radio, PMR, radiosondes (narrow FM). <b>AM</b>: civil and military aviation, broadcasting, CB. <b>LSB / USB</b>: HF amateur radio and utilities (LSB below 10 MHz, USB above), all digital modes in USB. <b>CW</b>: Morse."],
        ["Bandwidth", "SSB: 2.4 to 3 kHz. Aviation AM: 8 to 10 kHz. Narrow FM: 12.5 kHz; wide FM (FM radio): about 180 to 200 kHz. CW: 300 to 500 Hz. Narrower = less noise, but the signal may be cut."],
        ["Frequency step", "12.5 or 25 kHz in VHF/UHF; 8.33 kHz on some aviation channels (set the closest step, 6.25 kHz); 9 kHz (Europe) or 10 kHz for mediumwave; 5 kHz on shortwave."],
        ["S-meter", "Measures the received level in S units. IARU standard: S9 = -73 dBm (50 µV into 50 Ω) on HF, -93 dBm on VHF/UHF; one S unit = 6 dB; above S9, count in dB (S9 + 20 dB). A handheld's S-meter is often approximate."],
        ["Squelch", "Mutes the noise when there is no signal. Open to hear a weak signal or a digital burst; closed for monitoring. If a CTCSS / DCS sub-tone is set for receiving, the radio stays silent for other stations: turn it off to hear everything (sheet 8)."],
        ["Gain and attenuation", "Too much gain overloads (false lines, ghost signals); too little hides weak signals. Attenuate near a strong transmitter. A band-pass or notch filter helps in busy areas (FM, DAB)."],
        ["Drift correction (ppm)", "For an SDR without TCXO, set on a known signal. Essential for narrow modes (radiosondes, FT8)."],
    ], [1.3, 5.7])]
    s += [H("Which mode for what?"), Tab([
        ["I want to listen to...", "Mode and setting", "Sheet"],
        ["Aviation (towers, approach)", "AM, 118 - 137 MHz, 25 kHz step (8.33 kHz on newer channels), low squelch", "12"],
        ["Marine VHF", "FM, 156 - 162 MHz, channel 16 for monitoring", "24"],
        ["HF amateur radio", "USB / LSB, 2.4 kHz bandwidth", "9"],
        ["DATA modes (FT8, RTTY, SSTV...)", "USB, audio sent to a decoder on PC or smartphone", "26"],
        ["Live aircraft, ships, sondes, sensors", "SDR with the matching decoder", "13, 16, 18, 19"],
    ], [3, 4.4, 1.4])]
    s += [H("From receiver to decoder")]
    s += Bul([
        "<b>Audio cable</b>: headphone or speaker output to the computer's line or mic input, at medium volume. A signal that is too loud distorts and makes decoding fail.",
        "<b>Through the mic</b>: without a cable, the smartphone mic placed near the speaker is enough for slow modes, in a quiet room.",
        "<b>Local noise</b>: switching power supplies, chargers, screens and LEDs radiate noise. Move the antenna and receiver away, add ferrites on the cables.",
        "<b>Antenna</b>: the biggest improvement almost always comes from the antenna, outdoors and in the clear (sheet 1).",
        "<b>Hardware</b>: choosing the receiver and SDR dongle: sheet 3; the UV-K1, its firmwares and its chips: sheets K01 to K15.",
    ])
    s += [H("Quick troubleshooting"), Tab([
        ["Symptom", "Things to check"],
        ["No sound", "Squelch too high, wrong modulation, frequency off by one step, antenna disconnected"],
        ["Distorted or overloaded sound", "Gain or volume too high, signal too strong: attenuate, move the antenna away from the transmitter"],
        ["Muffled or distorted voice in SSB", "Wrong sideband (USB / LSB) or frequency slightly off: fine-tune"],
        ["Constant noise", "Switching power supply, charger, nearby screen: move away, add ferrites, try on battery"],
        ["Nothing decodes", "Audio level, sideband, dial frequency, clock (for FT8), SDR drift correction. These causes are more common than a faulty decoder."],
        ["Ghost signals", "Receiver overload: reduce gain, add a filter, change location"],
    ], [2, 5.4])]

    # ------------------------------------------------------------------ SHEET 3
    s += Fiche("3", 0, "3", "Hardware", "Choosing your receiver: UV-K1 or UV-K5 V3, Si4732 module, ATS Mini, SDR dongle", "usual values")
    s += [Note("In short.",
               "This guide relies on two tools. The <b>UV-K1</b> and the <b>UV-K5 V3</b> (PY32F071 microcontroller, BK4829 radio chip) listen to VHF/UHF, and to HF with the Si4732 when the hardware and firmware support it. "
               "<b>The UV-K5 V1 and V2 models are not compatible</b> with the firmwares in this guide. "
               "An open-source firmware adds applications, a spectrum analyzer and tuning tools. The <b>SDR dongle</b> takes over for everything that needs decoding: ADS-B, ACARS, AIS, radiosondes, sensors. "
               "The following sheets do not repeat these basics: they point back here.")]
    s += [H("Choosing your receiver"), Tab([
        ["Receiver", "What it hears", "Limits"],
        ["UV-K1 (VHF/UHF)", "FM and AM over the range allowed by the firmware: aviation, marine, amateur radio, PMR, beacons", "No built-in digital decoding (except Labs applications); sensitive to strong signals"],
        ["UV-K1 modified with Si4732 module (HF)", "0.15 to 30 MHz in AM, and in LSB/USB with the SSB patch: broadcasting, utilities, radio amateurs", "Modest sensitivity and filters; audio output to send to an external decoder"],
        ["ATS Mini V4 (Si4732 + ESP32-S3)<br/>sheet DIY15", "Ready-to-use pocket receiver: FM 64 to 108 MHz, longwave, mediumwave and shortwave up to 30 MHz, in AM, LSB and USB, with RDS; 1.9-inch color screen and 800 mAh battery", "No aviation or marine VHF/UHF; no transmitting; open-source firmware to choose (sheet DIY15)"],
        ["RTL-SDR dongle", "About 24 to 1700 MHz: ADS-B (1090 MHz), AIS, radiosondes, 433 / 868 MHz sensors, ACARS, APRS, fax and weather satellites. HF needs “direct sampling” mode or a converter", "Instant bandwidth of about 2 MHz; drift correction (ppm) matters, especially around 400 MHz"],
        ["Wideband SDR (Airspy, SDRplay, HackRF...)", "Wider coverage and larger instant bandwidth: the whole radiosonde band or several channels at once", "More expensive, needs a more powerful computer"],
    ], [1.6, 3.6, 2.6])]
    s += [Sp(3), H("The SDR dongle: a receiver driven by a computer"),
          P("An <b>SDR dongle</b> (software-defined radio) is a small USB receiver with no screen or speaker: it digitizes the spectrum, and software on a computer, smartphone or Raspberry Pi does the rest (display, demodulation, decoding). "
            "The most common dongle is the <b>RTL-SDR</b> (RTL2832U chip with an R820T2-type tuner), sold for a few tens of euros. Figures from memory, to be checked for each model: coverage of about 24 to 1700 MHz, usable instant bandwidth of about 2 MHz (so the software shows one slice of the spectrum at a time), 8-bit sampling."),
          Img("sdr_schema.png", width=FW * 0.92, max_h=48 * mm, caption="Receiving chain with an SDR dongle: the antenna matters as much as the dongle; the same software can run on a computer or on a Raspberry Pi.")]
    s += Bul([
        "<b>Computer</b>: SDR++ or SDRangel to listen and see the spectrum, SatDump for weather satellites, plus the decoders from sheets 13 (ADS-B), 14 (ACARS), 16 (AIS), 18 (radiosondes), 19 (rtl_433).",
        "<b>Raspberry Pi</b>: a station that runs on its own, for example an ADS-B or rtl_433 receiver connected to the network; expect a few watts of consumption (sheet DIY16).",
        "<b>Antenna</b>: a dongle supplied with a small telescopic antenna receives poorly; an antenna suited to the band (sheets 1 and DIY01) changes the result much more than the dongle.",
        "<b>HF</b>: the dongle does not naturally go below 24 MHz; you need “direct sampling” mode (depending on the model) or a converter, with reduced sensitivity.",
        "<b>Precautions</b>: a USB extension cable keeps the dongle away from computer noise; an FM broadcast filter prevents overload near a transmitter; the dongle gets hot, let it breathe.",
    ])
    s += [H("Identifying and connecting the right hardware"), Tab([
        ["Topic", "How to do it", "Why"],
        ["UV-K5 V3 or older version?", "Look at the label and the box: “V3” must be on it. If in doubt, UV Studio or CHIRP-next (sheet 6) show the detected model when connecting. Inside, the V3 microcontroller is a PY32F071 (the V1 and V2 have a different one)", "A firmware from this guide on a V1 or V2 can make the radio unusable"],
        ["RTL-SDR Blog V4 dongle", "Aluminum case, “V4” label, R828D tuner, female SMA connector. It receives HF directly (built-in converter, about 0.5 to 28.8 MHz) without “direct sampling” mode, and filters FM broadcast, DAB and the AM band", "The V3 has an R820T2 tuner and uses “direct sampling” mode for HF, with poorer results. Use the maker's drivers for the V4: older software may handle it badly"],
        ["Male or female SMA?", "<b>Male</b>: a pin in the center, nut with inner thread. <b>Female</b>: a hole in the center, outer thread. The RTL-SDR dongle and most receiving antennas are female SMA", "Quansheng handhelds often have a radio connector with a center pin: the supplied antenna is therefore female. Check both sides before buying an adapter"],
        ["RP-SMA", "“Reverse” connector (Wi-Fi): looks identical but the center is reversed", "Does not screw onto a standard SMA without an adapter"],
        ["Transmitting into an SDR dongle", "Never connect a transmitting radio to the SDR dongle input", "A few milliwatts are enough to burn the tuner"],
    ], [1.6, 3.8, 2.6]), Sp(2)]
    import importlib, cfw
    importlib.reload(cfw)
    s += cfw.story()
    s += Fiche("5", 0, "5", "Identifying a signal by ear", "From the sound you hear to the service and the sheet to read", "clues, not certainties")
    s += [H("A method in four questions")]
    s += Bul([
        "<b>On what frequency?</b> The band already gives the service: 118 - 137 MHz aviation, 156 - 162 MHz marine, 144 MHz amateur radio...",
        "<b>In which modulation does the signal become clear?</b> Clear voice in AM or FM: speech. Whistling or crackling: data.",
        "<b>How many tones, and what rhythm?</b> One chopped tone (CW), two alternating tones (RTTY, NAVTEX, DSC), several tones in a row (Selcall, FT8).",
        "<b>When and how often?</b> A single burst after a voice, repeats every second, 15 s cycle, continuous loop...",
    ])
    s += [H("What I hear on VHF, UHF and above"), Tab([
        ["What I hear", "What is it?", "Where?", "Sheet"],
        ["Looping voice: “Information Alpha, wind...”", "Aeronautical ATIS", "VHF 118 - 137 MHz, AM", "12"],
        ["Short “bzzz” burst every few minutes", "ACARS, aircraft-ground text messages", "VHF about 131.5 to 131.9 MHz, AM", "14"],
        ["A few Morse letters, fixed tone, looping", "Identification of an ILS or a navigation beacon", "VHF 108 - 112 MHz (ILS), AM", "15"],
        ["Nothing audible but pulses on the SDR", "ADS-B, aircraft positions", "1090 MHz, SDR", "13"],
        ["Data hiss, two channels", "AIS, ship positions", "161.975 and 162.025 MHz, FM", "16"],
        ["Short digital burst at the end of a sentence", "Inland waterways ATIS", "Marine working channel, FM", "16"],
        ["Marine voice then fast high “beep-beep”", "DSC, digital selective calling", "156.525 MHz (channel 70), 2187.5 kHz", "17"],
        ["Two fast tones, continuous", "NAVTEX, notices to mariners", "518, 490, 4209.5 kHz", "17"],
        ["Continuous data, narrow signal, no silence", "Radiosonde", "400 - 406 MHz, narrow FM", "18"],
        ["Short burst, no voice, once or twice a minute", "Wireless sensor (weather, probe)", "433.92 and 868 MHz, SDR", "19"],
        ["Sweeping downward tone, repeated", "Homing signal of a distress beacon", "121.5 and 243 MHz, AM", "25"],
        ["Whistle in bursts of 1 to 2 seconds", "APRS, amateur radio positions", "144.800 MHz, FM", "29"],
    ], [3.2, 2.6, 2.6, 0.6])]
    s += [H("On HF and in USB"), Tab([
        ["What I hear", "What is it?", "Where?", "Sheet"],
        ["Fixed tone chopped into dots and dashes", "CW, Morse", "Amateur bands, bottom of band", "39"],
        ["Two tones alternating without pause, steady chirping", "RTTY", "HF, amateur and utility bands", "27"],
        ["Tone sequence in 15 s cycles", "FT8", "Reference frequencies: sheet 9", "26"],
        ["Burst of 4 to 6 short notes in half a second", "CCIR Selcall", "VHF / HF, network channels", "28"],
        ["Screech that changes pitch, more than a minute", "SSTV, slow-scan images", "14.230 MHz, 28.680 MHz...", "31"],
        ["Machine noise with a rhythm per line, low and high tones", "Weather fax", "HF, weather stations", "32"],
    ], [3.2, 2.6, 2.6, 0.6])]
    s += [Sp(4), Note("Reference frequencies and emergency frequencies",
                      "are gathered in one place only: distress and emergencies in sheet 24, amateur bands in sheet 9. To classify a tone signal automatically, use the SigID application (sheet 35); "
                      "to find the direction of a transmitter, Sig Finder (sheet 36). For an unknown signal, record a few seconds of audio and look at it in a spectrogram: the shape it draws helps you decide."),
          Sp(3), P("This table gives clues, not certainties: several services use similar sounds, and frequencies vary from country to country.", st_cap)]
    import c25, cuvs, c27
    for _m in (c25, cuvs, c27):
        importlib.reload(_m)
        s += _m.story()
    return s
