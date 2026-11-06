# -*- coding: utf-8 -*-
from lib import *


def story():
    s = []
    # ------------------------------------------------------------------ SHEET 9
    s += Fiche("9", 1, "9", "Amateur radio bands", "Allocations (IARU region 1 / France), sub-bands, modes and reference frequencies", "values from memory")
    # --- IARU regions map (before the sheet 9 table)
    s += [P("The amateur radio world is divided into <b>three regions</b>, those of the ITU (International Telecommunication Union): "
            "the IARU is organized by region. Frequency allocations, sub-bands and some habits change "
            "from one region to another: the tables in sheet 9 and sheet 10 are those of <b>region 1</b> (Europe, France). "
            "The bands for regions 2 and 3 come after sheet 10."),
          Sp(3), Img("iaru_regions.png", max_h=58 * mm, caption="The three IARU / ITU regions. Simplified map: outlines are approximate; the dotted lines are lines A, B and C, which define the regions."),
          H("The three regions"), Tab([
        ["Region", "Area covered", "Examples", "Key points"],
        ["<b>1</b>", "Europe, Africa, Middle East west of the Persian Gulf (including Iraq), Russia and former USSR, Turkey, Mongolia", "Mainland France, Germany, United Kingdom, Morocco, Saudi Arabia, Russia", "Line A to the east (40° E then 60° E), line B to the west (10° W then 20° W). Iran is excluded."],
        ["<b>2</b>", "The Americas, Greenland and part of the eastern Pacific", "United States, Canada, Mexico, Brazil, Argentina, Hawaii, French West Indies, French Guiana", "Only region with the 1.25 m (222 MHz) and 33 cm (902 MHz) bands."],
        ["<b>3</b>", "Asia east of line A (including Iran) and Oceania", "Japan, China, India, Korea, Australia, New Zealand, New Caledonia, French Polynesia", "Allocations close to region 1 on HF, wider on VHF (2 m: 144 - 148 MHz)."],
    ], [0.6, 2.6, 2.6, 2.6]),
        H("What changes most from one region to another"), Tab([
        ["Band", "Region 1", "Region 2", "Region 3"],
        ["160 m", "1810 - 2000 kHz", "1800 - 2000 kHz", "1800 - 2000 kHz"],
        ["80 m", "3500 - 3800 kHz", "3500 - 4000 kHz", "3500 - 3900 kHz"],
        ["40 m", "7000 - 7200 kHz", "7000 - 7300 kHz", "7000 - 7200 kHz"],
        ["6 m", "50 - 52 MHz in general (50 - 54 MHz in some countries)", "50 - 54 MHz", "50 - 54 MHz"],
        ["2 m", "144 - 146 MHz", "144 - 148 MHz", "144 - 148 MHz"],
        ["1.25 m", "not allocated in general", "220 - 225 MHz (222 - 225 in the United States)", "not allocated in general"],
        ["70 cm", "430 - 440 MHz", "420 - 450 MHz", "430 - 440 MHz (wider in some countries)"],
        ["33 cm", "not allocated in general", "902 - 928 MHz", "not allocated in general"],
        ["Other HF (30, 20, 17, 15, 12, 10 m)", "identical", "identical", "identical"],
    ], [1.2, 2, 2, 2]), Sp(3)]
    s += Bul([
        "<b>Which region am I in?</b> An island or territory follows its position, not its country: mainland France is in region 1, "
        "but Guadeloupe, Martinique, French Guiana and Saint-Pierre-et-Miquelon are in region 2, and New Caledonia, French Polynesia and Wallis and Futuna in region 3. "
        "Réunion and Mayotte are in region 1.",
        "<b>For listening</b>: you hear stations from all regions on HF. On VHF and UHF, the frequencies of the country you are in are enough; the reference points of your region are what count.",
        "<b>For transmitting</b>: only the allocation of your country and your licence count (sheet R01). The IARU band plan is a recommendation for use, not a law.",
    ])
    s += [PageBreak()]

    hdr = ["Band", "Range", "Usual segments", "Reference frequencies", "Mode / note"]
    fr = [0.8, 1.3, 3.2, 2.2, 1.9]
    s += [Tab([hdr,
        ["<b>LF, MF and HF</b>", "", "", "", ""],
        ["2200 m", "135.7 - 137.8 kHz", "CW and slow modes (WSPR, QRSS)", "136.000 kHz (WSPR)", "Secondary, limited power"],
        ["630 m", "472 - 479 kHz", "CW and slow modes", "474.2 kHz (WSPR, dial)", "Secondary, limited power"],
        ["160 m", "1810 - 2000 kHz", "CW 1810-1838 · digital 1838-1843 · phone 1843-2000", "—", "LSB. Night band, atmospheric noise"],
        ["80 m", "3500 - 3800 kHz", "CW 3500-3570 · digital 3570-3600 · phone 3600-3800", "3580 (RTTY) · 3730 (SSTV)", "LSB. Night and regional"],
        ["60 m", "5351.5 - 5366.5 kHz", "CW, digital and phone on the narrow range", "—", "USB. Secondary, limited power"],
        ["40 m", "7000 - 7200 kHz", "CW 7000-7040 · digital 7040-7060 · phone 7060-7200", "7110 (emergency) · 7171 (SSTV)", "LSB. Day and night"],
        ["30 m", "10,100 - 10,150 kHz", "CW 10,100-10,130 · digital 10,130-10,150", "—", "No phone. Reduced power"],
        ["20 m", "14,000 - 14,350 kHz", "CW 14,000-14,070 · digital 14,070-14,099 · IBP beacons 14,100 · phone 14,101-14,350", "14,080 (RTTY) · 14,230 (SSTV) · 14,300 (emergency)", "USB. The most active for DX"],
        ["17 m", "18,068 - 18,168 kHz", "CW 18,068-18,095 · digital 18,095-18,109 · phone 18,111-18,168", "—", "USB. WARC band"],
        ["15 m", "21,000 - 21,450 kHz", "CW 21,000-21,070 · digital 21,070-21,149 · phone 21,151-21,450", "21,340 (SSTV)", "USB. Depends on the solar cycle"],
        ["12 m", "24,890 - 24,990 kHz", "CW 24,890-24,915 · digital 24,915-24,929 · phone 24,931-24,990", "—", "USB. WARC band"],
        ["10 m", "28.000 - 29.700 MHz", "CW 28.000-28.070 · digital 28.070-28.190 · beacons 28.190-28.225 · phone 28.225-29.100 · FM simplex 29.100-29.200 · satellites 29.300-29.510 · repeaters 29.520-29.700", "28.680 (SSTV) · 29.600 (FM calling)", "USB; FM above 29.1 MHz"],
        ["<b>VHF, UHF and microwaves</b>", "", "", "", ""],
        ["6 m", "50 - 52 MHz (France: 50.2 - 51.2 MHz, to be checked)", "CW 50.0-50.1 · SSB 50.1-50.5 · beacons 50.4-50.5 · digital 50.3-50.4", "50.150 (SSB calling) · 51.510 (FM calling)", "Opened by sporadic propagation in summer"],
        ["2 m", "144 - 146 MHz", "CW 144.000-144.150 · SSB 144.150-144.400 · beacons 144.400-144.491 · FM 145.200-145.5875 · repeaters 145.600-145.7875 · satellites 145.800-146.000", "144.300 (SSB calling) · 145.500 (FM calling) · 144.800 (APRS)", "FM, -600 kHz shift. ISS: 145.800 (voice) and 145.825 (APRS)"],
        ["70 cm", "430 - 440 MHz", "SSB/CW 432.000-432.100 · beacons 432.400-432.500 · FM 433.400-433.575 · repeaters and digital 430-431.9 and 438-440 · satellites 435-438", "432.200 (SSB calling) · 433.500 (FM calling) · 433.775 (LoRa APRS)", "FM, repeaters shifted by -7.6 MHz (IARU region 1); some French repeaters use +9.4 MHz. Also DMR, D-STAR, Fusion"],
        ["23 cm", "1240 - 1300 MHz", "Repeaters, ATV, satellites, EME", "1296.200 MHz (SSB calling)", "FM, digital, amateur TV"],
        ["13 cm", "2300 - 2450 MHz", "Links, ATV, EME", "2320.200 MHz (SSB calling)", "Shared with 2.4 GHz Wi-Fi"],
        ["5 cm", "5650 - 5850 MHz", "Links, ATV, satellites", "5760.200 MHz (SSB calling)", "Shared with 5 GHz Wi-Fi"],
        ["3 cm", "10 - 10.5 GHz", "Links, EME, beacons", "10,368.200 MHz (SSB calling)", "The most used microwave band"],
        ["24 GHz and up", "24 - 24.25 · 47 - 47.2 · 76 - 81 · 122.25 - 123 GHz", "Experimental links", "24,048.200 MHz (SSB calling)", "Specialized equipment"],
    ], fr, hl_rows=(1, 14), spans=(1, 14), zebra=False)]
    s += [H("Reference frequencies for digital modes (kHz, USB unless stated)"), Tab([
        ["Mode", "160 m", "80 m", "40 m", "30 m", "20 m", "17 m", "15 m", "12 m", "10 m", "6 m"],
        ["FT8", "1840", "3573", "7074", "10,136", "14,074", "18,100", "21,074", "24,915", "28,074", "50,313"],
        ["FT4", "-", "3575", "7047.5", "10,140", "14,080", "18,104", "21,140", "24,919", "28,180", "50,318"],
        ["QRP CW", "1810", "3560", "7030", "10,106", "14,060", "18,096", "21,060", "24,906", "28,060", "50,096"],
        ["QRP SSB (R1)", "1843", "3690", "7090", "-", "14,285", "18,130", "21,285", "24,950", "28,365", "50,185"],
        ["WSPR", "1836.6", "3568.6", "7038.6", "10,138.7", "14,095.6", "18,104.6", "21,094.6", "24,924.6", "28,124.6", "50,293 (R2, R3)"],
        ["JS8", "1842", "3578", "7078", "10,130", "14,078", "18,104", "21,078", "24,922", "28,078", "50,318"],
        ["PSK31", "1838.15", "3580.15", "7035.15", "10,140.15", "14,070.15", "18,100.15", "21,080.15", "24,920.15", "28,120.15", "-"],
    ], [0.8] + [1] * 10), Sp(3),
        P("Dial frequencies in USB: centers of activity, not reserved channels; listen around them. QRP = low power (about 5 W). Outside region 1: QRP SSB 3985, 7285, 21,385 and 28,385 kHz (region 2), PSK31 around 7080 kHz (region 2). WSPR: the signal is 1400 to 1600 Hz above the dial; FT8: most stations between 200 and 3000 Hz above.", st_cap),
        P("<b>On 2 m</b> (listening with the UV-K in USB): QRP CW 144.060 · QRP SSB 144.285 · FT4 144.170 · FT8 144.174 · JS8 144.178 · WSPR 144.489 MHz. "
          "Sources: qrpedia.com, “QRP Frequencies” (2026), based on QRP ARCI and the Flying Pigs QRP Club (CW, SSB), the default lists of WSJT-X (FT8, FT4, WSPR) and JS8Call (JS8), and the IARU list published by ARAC (PSK31).", st_cap)]
    s += [H("Practices, calls and conventions")]
    s += Bul([
        "<b>Sideband</b>: LSB below 10 MHz (160, 80, 40 m), USB from 10 MHz up. Exception: 60 m in USB.",
        "<b>Calls</b>: “CQ” general call; “QRZ?” who is calling me; emergency nets on 3760 and 7110 kHz (region 1) and 14,300 kHz (worldwide).",
        "<b>Callsigns, RST reports, CW abbreviations and Q code</b>: sheet 39. Digital modes: sheet 26.",
        "<b>Power</b>: depends on licence class and band, with lower limits on secondary bands (2200 m, 630 m, 60 m). Check the ARCEP (French telecom regulator) decision.",
        "<b>Transmitting</b>: it requires a callsign (ANFR exam, French frequency agency). For listening, the UV-K1 covers VHF/UHF in FM and HF with its Si4732 (sheet K06).",
    ])

    # ------------------------------------------------------------------ SHEET 10
    s += Fiche("10", 1, "10", "Broadcast bands", "Radio and television: frequencies, modulation and listening (region 1 / Europe)", "values from memory")
    s += [H("AM radio (HF and below)"), Tab([
        ["Band", "Range", "Modulation / format", "Step", "Notes"],
        ["Longwave (LW)", "148.5 - 283.5 kHz (Europe: 153 - 279 kHz)", "AM, DRM", "9 kHz", "Range of several hundred km. Many transmitters have been shut down."],
        ["Mediumwave (MW)", "526.5 - 1606.5 kHz (region 1: 531 - 1602 kHz)", "AM, DRM, HD Radio (Americas)", "9 kHz (10 kHz in the Americas)", "Ground wave by day, sky wave at night."],
        ["Shortwave (SW)", "2.3 - 26.1 MHz (14 bands below)", "AM, DRM, SSB for utilities", "5 kHz", "International broadcasting, depending on propagation."],
    ], [1.4, 2.2, 1.8, 1.2, 3])]
    s += [H("Shortwave: the broadcast bands (kHz)"), Tab([
        ["Band", "Range", "Format", "Best time", "Notes"],
        ["120 m", "2300 - 2495", "AM", "Tropical", "Mostly tropical regions"],
        ["90 m", "3200 - 3400", "AM", "Tropical", "Mostly tropical regions"],
        ["75 m", "3900 - 4000", "AM", "Night", "Europe, night and regional"],
        ["60 m", "4750 - 5060", "AM", "Tropical / night", "Regional stations"],
        ["49 m", "5900 - 6200", "AM, DRM", "Night", "The most active in the evening"],
        ["41 m", "7200 - 7450", "AM, DRM", "Day and night", "Just above the 40 m amateur band (7000-7200) in region 1; shared with 7200-7300 in region 2"],
        ["31 m", "9400 - 9900", "AM, DRM", "Day and night", "Most used band"],
        ["25 m", "11,600 - 12,100", "AM, DRM", "Day", "Good range during the day"],
        ["22 m", "13,570 - 13,870", "AM, DRM", "Day", ""],
        ["19 m", "15,100 - 15,800", "AM, DRM", "Day", "Depends on the solar cycle"],
        ["16 m", "17,480 - 17,900", "AM, DRM", "Day", "Depends on the solar cycle"],
        ["15 m", "18,900 - 19,020", "AM, DRM", "Day", "Narrow band"],
        ["13 m", "21,450 - 21,850", "AM, DRM", "Day", "Depends on the solar cycle"],
        ["11 m", "25,670 - 26,100", "AM, DRM", "Day", "Little used"],
    ], [0.8, 1.6, 1.2, 1.4, 3.4])]
    s += [H("FM, digital radio and TV"), Tab([
        ["Band", "Range", "Modulation / format", "Step / channel", "Notes"],
        ["FM (band II)", "87.5 - 108 MHz", "Wide FM (WFM), +/-75 kHz", "100 kHz (European grid)", "Stereo: 19 kHz pilot; RDS: 57 kHz subcarrier; 50 μs pre-emphasis."],
        ["VOR / ILS (aviation)", "108 - 118 MHz", "AM (VOR: 30 Hz)", "50 kHz", "Radio navigation, not public radio: VOR (omnidirectional radio beacon) and ILS (sheet 15)."],
        ["DAB / DAB+ (band III)", "174 - 240 MHz (blocks 5A to 13F)", "OFDM, COFDM", "1.536 MHz per block", "5A: 174.928 MHz; 13F: 239.200 MHz."],
        ["DTT (UHF)", "470 - 694 MHz (France)", "DVB-T / DVB-T2 depending on the multiplex, MPEG-4 (H.264)", "8 MHz per channel", "700 MHz band freed in 2019 for mobile phones."],
        ["Old VHF TV", "47 - 68 · 174 - 230 MHz", "Analog (switched off in France in 2011)", "7 / 8 MHz", "The bands have now been reassigned."],
        ["Satellite TV (Ku)", "10.7 - 12.75 GHz", "DVB-S2, QPSK / 8PSK", "Transponders of 33 to 36 MHz (typical rate 27.5 Msym/s)", "Local oscillator 9.75 / 10.6 GHz; Astra 19.2 E, Hotbird 13 E."],
        ["Satellite TV (C)", "3.4 - 4.2 GHz", "DVB-S, analog FM", "36 MHz", "Larger dishes, better resistance to rain."],
    ], [1.5, 1.8, 2, 1.5, 3])]
    s += [H("Time signals (for reference)"), Tab([
        ["Station", "Frequency", "Modulation / format", "Notes"],
        ["WWV / WWVH", "2.5 · 5 · 10 · 15 MHz (WWV also 20 MHz)", "AM, voice announcements", "UTC time, seconds and service tones."],
        ["ALS162 (France, Allouis)", "162 kHz", "Phase modulation, time code", "French time signal (formerly France Inter longwave), used by clocks and automated systems."],
        ["DCF77 (Germany)", "77.5 kHz", "AM, BCD time code", "Used by radio-controlled clocks in Europe."],
        ["MSF (United Kingdom)", "60 kHz", "AM, time code", "Also WWVB (United States) on 60 kHz."],
    ], [1.5, 2, 2, 3.5])]
    s += [H("Listening with the UV-K1")]
    s += Bul([
        "<b>FM (87.5 - 108 MHz)</b>: received by the Si4732 as well as by the VHF section, in wide FM. RDS (station name, title) can only be read if the firmware decodes it.",
        "<b>LW, MW, SW</b>: the Si4732 covers 0.15 - 30 MHz in AM (bandwidth 2 to 6 kHz) and in SSB with the patch. SSB is used for utilities and radio amateurs, AM for broadcasting.",
        "<b>Tuning step</b>: on mediumwave, channels are 9 kHz apart in Europe; on shortwave, 5 kHz. Set the firmware step to match.",
        "<b>DRM, DAB and DTT</b> are digital: the UV-K1 only gets noise from them, you need an SDR or a dedicated receiver.",
        "<b>Tips</b>: listen to mediumwave at night and shortwave according to the time (49 m in the evening, 25 and 19 m during the day). Broadcasters' schedules and frequencies change with the seasons (A and B): check the HFCC schedules.",
    ])

    # ------------------------------------------------------------------ CONTINUATION OF SHEETS 9 AND 10: REGIONS 2 AND 3
    s += [PageBreak(), Marker("10b", 1, "10", "Regions 2 and 3: amateur radio and broadcast",
                              "Additions to sheets 9 and 10 for the Americas (region 2) and Asia-Pacific (region 3)", "values from memory")]
    hdr = ["Band", "Range", "Usual segments", "Reference frequencies", "Mode / note"]
    fr = [0.8, 1.3, 3.3, 2.1, 1.9]
    s += [H("Region 2 (Americas): amateur radio bands"),
          P("Based on the IARU region 2 band plan (2020). Segments are recommendations; national rules (FCC in the United States, ISED in Canada...) take precedence."),
          Tab([hdr,
        ["<b>HF</b>", "", "", "", ""],
        ["160 m", "1800 - 2000 kHz", "Digital 1800-1810 · CW 1810-1840 · CW/phone 1840-1850 · all modes 1850-2000", "—", "LSB. AM allowed (6 kHz max)"],
        ["80 m", "3500 - 4000 kHz", "CW 3500-3570 · CW/digital 3570-3600 · all modes 3600-4000", "3750 and 3985 (emergency)", "LSB. The 80 and 75 m bands are combined"],
        ["60 m", "5351.5 - 5366.5 kHz", "CW/digital 5351.5-5354 · all modes 5354-5366", "—", "USB. Not allowed everywhere"],
        ["40 m", "7000 - 7300 kHz", "CW 7000-7040 · CW/digital 7040-7050 · all modes 7050-7300", "7060 (emergency) · 7240 and 7275 (emergency)", "LSB. 7200-7300: amateurs in region 2 only"],
        ["30 m", "10,100 - 10,150 kHz", "CW 10,100-10,130 · CW/digital 10,130-10,150", "—", "No phone"],
        ["20 m", "14,000 - 14,350 kHz", "CW 14,000-14,070 · CW/digital 14,070-14,099 · IBP beacons 14,099-14,101 · all modes 14,101-14,350", "14,300 (worldwide emergency)", "USB"],
        ["17 m", "18,068 - 18,168 kHz", "CW 18,068-18,095 · CW/digital 18,095-18,109 · IBP 18,109-18,111 · all modes 18,111-18,168", "18,160 (emergency)", "USB. WARC band"],
        ["15 m", "21,000 - 21,450 kHz", "CW 21,000-21,070 · CW/digital 21,070-21,149 · IBP 21,149-21,151 · all modes 21,151-21,450", "21,360 (emergency)", "USB"],
        ["12 m", "24,890 - 24,990 kHz", "CW 24,890-24,915 · CW/digital 24,915-24,929 · IBP 24,929-24,931 · all modes 24,931-24,990", "—", "USB. WARC band"],
        ["10 m", "28.000 - 29.700 MHz", "CW 28.000-28.070 · CW/digital 28.070-28.190 · beacons 28.190-28.225 · all modes 28.225-29.300 · satellites 29.300-29.510 · FM repeaters 29.520-29.700", "29.600 (FM calling)", "USB; FM above 29 MHz"],
        ["<b>VHF, UHF and microwaves</b>", "", "", "", ""],
        ["6 m", "50 - 54 MHz", "CW and beacons 50.000-50.100 · CW/SSB 50.100-50.400 · all modes 50.500-51.000 · FM repeaters 51.1-52.0 · all modes 52.1-54.0", "50.110 (SSB calling) · 50.305 (activity)", "Wider than in region 1"],
        ["2 m", "144 - 148 MHz", "CW/SSB 144.000-144.400 · beacons 144.400-144.500 · FM repeaters 144.6-145.0 and 145.2-145.5 · all modes 145.5-145.8 · satellites 145.800-146.000 · FM repeaters 146.0-148.0", "144.200 (SSB calling) · 144.300 · 144.390 (APRS, United States) · 146.520 (FM calling)", "FM, +/-600 kHz shift"],
        ["1.25 m", "220 - 225 MHz", "All modes 220-222 · weak signals 222.000-222.150 · FM repeaters 222.250-223.380 (input) and 223.850-225.000 (output)", "222.100 (SSB/CW calling)", "Region 2 only. 1.6 MHz shift"],
        ["70 cm", "420 - 450 MHz", "Amateur TV 420-432 · weak signals 432.000-432.400 · beacons 432.300-432.420 · satellites 435-438 · the rest as local option", "432.100 (SSB/CW calling)", "Repeaters per national plans (shift often 5 MHz)"],
        ["33 cm", "902 - 928 MHz", "Weak signals 902.075-902.125 and 903.100-903.400 · FM repeaters 902.125-903.000 / 927.125-928.000 · wideband multimedia 909-927", "902.100 and 903.100 (calling)", "Region 2 only. 25 MHz shift"],
        ["23 cm", "1240 - 1300 MHz", "Amateur TV · links · FM repeaters 1270-1276 / 1282-1288 · weak signals 1295.8-1296.4 · beacons 1296.2-1296.4", "1294.5 (FM calling) · 1296.100 (SSB calling)", "FM, digital, amateur TV"],
    ], fr, hl_rows=(1, 12), spans=(1, 12), zebra=False),
          Sp(2),
          P("The FT8, FT4 and WSPR reference frequencies are almost the same worldwide (table in sheet 9); notable exception: PSK31 on 40 m is around 7070 kHz in regions 2 and 3.")]

    s += [PageBreak(), H("Region 3 (Asia-Pacific): amateur radio bands"),
          P("Based on the IARU region 3 band plan (revision 2, 2024). Allocations vary a lot from country to country (Japan, China, India, Australia...): check the national regulations."),
          Tab([hdr,
        ["<b>HF</b>", "", "", "", ""],
        ["160 m", "1800 - 2000 kHz", "CW 1800-1830 · CW/narrow band 1830-1840 · all modes 1840-2000", "1836.6 (WSPR) · 1840 (FT8)", "LSB"],
        ["80 m", "3500 - 3900 kHz", "CW 3500-3535 · CW/phone/digital 3535-3600 · all modes 3600-3775 · DX 3775-3800 · all modes 3800-3900", "3600 (emergency) · 3690 (digital voice) · 3573 (FT8)", "LSB"],
        ["60 m", "5351.5 - 5366.5 kHz", "CW/digital 5351.5-5354 · all modes 5354-5366 · weak signals 5366-5366.5", "—", "USB. Secondary"],
        ["40 m", "7000 - 7200 kHz", "CW 7000-7030 · CW/narrow band 7030-7040 · all modes 7040-7200", "7110 (emergency) · 7074 (FT8)", "LSB"],
        ["30 m", "10,100 - 10,150 kHz", "CW 10,110-10,130 · digital narrow band 10,130-10,150", "10,136 (FT8)", "Secondary. Phone allowed in some countries"],
        ["20 m", "14,000 - 14,350 kHz", "CW 14,000-14,070 · CW/narrow band 14,070-14,100 · IBP beacon 14,100 · CW/phone 14,112-14,350", "14,074 (FT8) · 14,300 (worldwide emergency)", "USB"],
        ["17 m", "18,068 - 18,168 kHz", "CW 18,068-18,095 · digital 18,095-18,110 · beacon 18,110 · CW/phone 18,110-18,168", "18,160 (emergency) · 18,100 (FT8)", "USB. WARC band"],
        ["15 m", "21,000 - 21,450 kHz", "CW 21,000-21,070 · narrow band 21,070-21,150 · CW/phone 21,150-21,450", "21,074 (FT8) · 21,360 (emergency)", "USB. Satellite uplink 21,125-21,450"],
        ["12 m", "24,890 - 24,990 kHz", "CW 24,890-24,915 · narrow band 24,915-24,930 · CW/phone 24,930-24,990", "24,915 (FT8)", "USB. WARC band"],
        ["10 m", "28.000 - 29.700 MHz", "CW 28.000-28.070 · CW/narrow band 28.070-28.190 · beacons 28.190-28.225 · all modes 28.225-29.100 · wide 29.100-29.300 · satellites 29.300-29.510 · FM repeaters 29.510-29.700", "28.074 (FT8) · 29.600 (FM calling)", "USB; FM above 29.1 MHz"],
        ["<b>VHF, UHF and microwaves</b>", "", "", "", ""],
        ["6 m", "50 - 54 MHz", "CW 50.000-50.100 (beacons 50.020-50.080) · CW/SSB/digital 50.100-50.500 · all modes 50.5-54.0", "50.110 (DX) · 50.313 (FT8)", "Check the national regulations"],
        ["2 m", "144 - 148 MHz", "Narrow digital/satellites 144.000-144.025 · weak signals 144.025-144.035 · all modes 144.035-145.800 · satellites 145.800-146.000 · all modes 146-148", "144.100 (DX calling) · 144.800 (APRS) · 145.825 (satellite APRS)", "FM. The shift depends on the country"],
        ["70 cm", "430 - 440 MHz", "All modes 430-431.9 · weak signals 431.9-432.24 · all modes 432.24-435 · satellites 435-438 · all modes 438-440", "435 (start of satellites)", "Secondary, shared with ISM"],
        ["23 cm", "1240 - 1300 MHz", "All modes 1240-1260 · satellites (uplink) 1260-1270 · all modes 1270-1296 · weak signals 1296-1297 · all modes 1297-1300", "—", "Secondary"],
    ], fr, hl_rows=(1, 12), spans=(1, 12), zebra=False),
          Sp(2),
          P("The 70 cm, 23 cm and 60 m bands are secondary in a large part of region 3: the right to use them varies a lot.")]

    s += [PageBreak(), H("Regions 2 and 3: radio and television (broadcast)"),
          P("The shortwave broadcast bands are the same worldwide (table in sheet 10). What changes: the mediumwave range, the channel step, FM and television."),
          Tab([
        ["Service", "Region 1 (reminder)", "Region 2 (Americas)", "Region 3 (Asia-Pacific)"],
        ["Longwave", "148.5 - 283.5 kHz (Europe: 153 - 279)", "No broadcasting (aviation NDB beacons 190 - 535 kHz)", "No broadcasting in general"],
        ["Mediumwave", "531 - 1602 kHz, 9 kHz step", "530 - 1700 kHz, 10 kHz step. AM and HD Radio (IBOC) in the United States", "531 - 1602 kHz, 9 kHz step in most countries (Australia: up to 1701 kHz)"],
        ["Shortwave", "Same bands (120 m to 11 m), 5 kHz step", "Same bands", "Same bands"],
        ["FM (band II)", "87.5 - 108 MHz, 100 kHz step (200 kHz in some countries)", "88 - 108 MHz, 200 kHz step: odd frequencies from 87.9 to 107.9 MHz (United States, Canada, Mexico). Brazil: 76 - 108 MHz (extended band since 2021)", "87.5 - 108 MHz in Australia and New Zealand; Japan: 76 - 95 MHz"],
        ["FM pre-emphasis", "50 µs", "75 µs (United States, Canada, Brazil)", "50 µs in Japan, China, India, Australia; 75 µs in Korea"],
        ["RDS", "RDS", "RBDS (US version, different codes)", "RDS, but not in Japan"],
        ["Digital radio", "DAB / DAB+, DRM", "HD Radio (United States, Mexico), DRM", "DAB+ (Australia), DRM (India)"],
        ["Television", "DVB-T / DVB-T2, 7 and 8 MHz channels", "ATSC 1.0 / 3.0 (United States, Canada, Mexico), ISDB-Tb (Brazil, South America), 6 MHz channels", "ISDB-T (Japan, Philippines), DTMB (China), DVB-T / DVB-T2 (Australia, India), ATSC (Korea)"],
    ], [1.4, 2, 3, 3]), Sp(3)]
    s += [H("Time signals (regions 2 and 3)"), Tab([
        ["Station", "Frequency", "Modulation / format", "Notes"],
        ["WWV (Colorado) and WWVH (Hawaii)", "2.5 · 5 · 10 · 15 MHz (WWV also 20 MHz)", "AM, voice announcements", "Already listed above in sheet 10. UTC time."],
        ["WWVB (United States)", "60 kHz", "Time code", "Radio-controlled clocks in North America."],
        ["CHU (Canada)", "3.330 · 7.850 · 14.670 MHz", "USB, announcements in French and English", "Ottawa time, voice announcements and FSK signal."],
        ["JJY (Japan)", "40 kHz and 60 kHz", "Time code", "Two transmitters: Fukushima (40 kHz) and Kyushu (60 kHz)."],
        ["BPC (China)", "68.5 kHz", "Time code", "Radio-controlled clocks in China."],
        ["BPM (China)", "2.5 · 5 · 10 · 15 MHz", "AM, tones and announcements", "UTC time and China time."],
    ], [1.6, 1.8, 1.8, 3.4]), Sp(2)]
    s += [H("Listening with the UV-K1 / UV-K5 V3 in region 2 or 3")]
    s += Bul([
        "<b>Channel step</b>: in the Americas, mediumwave stations are 10 kHz apart (9 kHz elsewhere). Set the firmware step to 10 kHz, otherwise you land between two stations.",
        "<b>FM</b>: in the Americas, stations are on odd frequencies (88.1 - 88.3 - 88.5...); set the step to 200 kHz if the firmware offers it. In Japan, the 76 - 87.5 MHz band is outside the usual FM range: check that the firmware accepts it.",
        "<b>Amateur VHF-UHF</b>: in region 2, 2 m repeaters have a 600 kHz shift; check the repeater's shift, which changes from country to country.",
        "<b>Digital</b>: HD Radio, ATSC and ISDB are digital; the UV-K1 only gets noise from them, you need an SDR or a dedicated receiver.",
    ])
    s += [Sp(2), Note("Sources.", "IARU band plans for region 2 (2020) and region 3 (rev. 2, 2024); ITU region layout. Broadcast bands and time signals are values from memory, to be checked for the country concerned.")]

    # ------------------------------------------------------------------ SHEET 11
    s += Fiche("11", 1, "11", "Licence-free radio: PMR446, CB, LPD433, LoRa", "Licence-free radio in France: frequencies and listening", "values from memory")
    s += [H("Comparison"), Tab([
        ["Service", "Frequencies", "Mode", "Power", "Range"],
        ["PMR446", "446.00625 - 446.19375 MHz (16 channels)", "Narrow FM, or digital (dPMR / DMR Tier 1)", "0.5 W", "1 to 3 km"],
        ["CB 27 MHz", "26.965 - 27.405 MHz (40 channels)", "AM, FM, SSB", "AM: 1 W carrier (4 W peak); FM: 4 W; SSB: 12 W peak", "A few km, more with propagation"],
        ["LPD433", "433.075 - 434.775 MHz (69 channels)", "FM", "10 mW", "Less than 1 km"],
        ["LoRa", "863 - 870 MHz (and 433 MHz)", "Spread spectrum (chirp)", "~25 mW, 1 % duty cycle", "Several km to tens of km"],
    ], [1, 2.4, 2.2, 1.6, 1.8]), Sp(3),
        P("PMR446, CB, LPD433 and LoRa are licence-free in France: no licence and no fee, with equipment that complies with the rules (approved devices).")]
    s += [H("PMR446: the 16 channels (narrow FM, 12.5 kHz step)"), Tab([
        ["Channel 1", "Channel 2", "Channel 3", "Channel 4", "Channel 5", "Channel 6", "Channel 7", "Channel 8"],
        ["446.00625", "446.01875", "446.03125", "446.04375", "446.05625", "446.06875", "446.08125", "446.09375"],
        ["Channel 9", "Channel 10", "Channel 11", "Channel 12", "Channel 13", "Channel 14", "Channel 15", "Channel 16"],
        ["446.10625", "446.11875", "446.13125", "446.14375", "446.15625", "446.16875", "446.18125", "446.19375"],
    ], [1] * 8, bold_first=False, hl_rows=(2,), zebra=False)]
    s += Bul([
        "Users add CTCSS or DCS codes (sub-tones): the squelch hides them, so turn them off to hear everything (sheets 2 and 8).",
        "Digital (dPMR, DMR) is not decoded by the UV-K1: you hear a “buzz” or nothing (sheet 38).",
    ])
    s += [H("CB 27 MHz: reference channels"), Tab([
        ["Channel", "Frequency", "Usual use"],
        ["1", "26.965 MHz", "Start of band"],
        ["9", "27.065 MHz", "Emergency channel by convention (sheet 24). Monitoring not guaranteed."],
        ["19", "27.185 MHz", "Truckers and traffic info"],
        ["40", "27.405 MHz", "End of band"],
    ], [0.6, 1.2, 4]), Sp(2),
        P("SSB (USB/LSB) is used on some upper channels of the band, with long distance when propagation opens (summer, daytime).")]
    s += [H("LPD433 and the 433 MHz ISM band")]
    s += Bul([
        "69 channels of 25 kHz from 433.075 to 434.775 MHz, FM, 10 mW. Channel 1: 433.075 MHz.",
        "The 433 MHz band also hosts remote controls, weather stations, doorbells and sensors: 433.920 MHz is the most common frequency. They transmit in OOK or FSK, in short bursts (sheet 19).",
        "The band overlaps the 70 cm amateur radio band (secondary use).",
    ])
    s += [H("LoRa: usual frequencies"), Tab([
        ["Use", "Frequency", "Common settings"],
        ["LoRaWAN EU868", "868.1 / 868.3 / 868.5 MHz", "BW 125 kHz, SF7 to SF12"],
        ["Meshtastic (Europe 868)", "869.525 MHz", "LongFast: BW 250 kHz, SF11"],
        ["LoRaWAN EU433", "433.175 / 433.375 / 433.575 MHz", "BW 125 kHz"],
        ["LoRa APRS", "433.775 MHz", "BW 125 kHz, SF12 (amateur radio callsign required to transmit)"],
    ], [1.6, 2.2, 3.2])]
    s += Bul([
        "LoRa modulates the frequency in a fast sweep (“chirp”): SF7 is fast and short range, SF12 is slow and long range.",
        "<b>Detection only</b>: at best the UV-K1 hears a short hiss. To decode, you need an SDR or a LoRa module (SX127x) set to the same settings (SF, BW).",
    ])
    s += [H("Listening with the UV-K1 / UV-K5 V3")]
    s += Bul([
        "<b>PMR446 and LPD433</b>: narrow FM, 12.5 kHz step (PMR) or 25 kHz (LPD). Store the channels in memory and scan.",
        "<b>CB</b>: 26.965 - 27.405 MHz in AM or SSB with the HF receiver (Si4732, UV-K1 modification). CB FM is only received if the firmware goes low enough in VHF.",
        "PMR446 and CB require approved devices for transmitting.",
    ])
    return s
