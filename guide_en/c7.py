# -*- coding: utf-8 -*-
from lib import *

V = "from memory, to be checked"


def story():
    s = []
    # ------------------------------------------------------------- SHEET 26
    s += Fiche("26", 6, "26", "HF DATA modes", "FT8, FT4, PSK31, Olivia, Feld Hell: signal, settings and decoding", V)
    s += [Tab([
        ["Mode", "Modulation", "Speed / duration", "Width", "Coding", "Marker (kHz, USB)", "Decoders"],
        ["FT8", "8-GFSK, 8 tones spaced 6.25 Hz", "6.25 Bd; 15 s slots (12.6 s of transmitting)", "50 Hz", "77 bits + CRC 14, LDPC (174,91), 79 symbols incl. 21 sync", "14,074 (20 m)", "WSJT-X, JTDX; Android: FT8CN"],
        ["FT4", "4-GFSK, 4 tones spaced 20.83 Hz", "20.83 Bd; 7.5 s slots (about 5 s of transmitting)", "~90 Hz", "Same coding as FT8, 103 symbols", "14,080 (20 m)", "WSJT-X, JTDX"],
        ["PSK31", "BPSK 31.25 Bd (QPSK31 with FEC)", "~50 words/min", "~31 Hz", "Varicode, no FEC", "14,070 (20 m)", "fldigi, MultiPSK"],
        ["Olivia", "MFSK 4 to 64 tones with FEC", "8/250, 16/500, 32/1000 (tones/Hz)", "125 to 2000 Hz", "Block FEC, Walsh-Hadamard", "Digital segments (e.g. 14,070 - 14,099)", "fldigi, MultiPSK"],
        ["Feld Hell", "OOK, tone ~980 Hz", "122.5 Bd, ~2.5 char./s", "~250 Hz", "None: text drawn in pixels", "Digital segments (e.g. 14,063)", "fldigi, MultiPSK"],
    ], [0.7, 1.4, 1.4, 0.7, 1.5, 1.2, 1.1]), Sp(3)]
    s += [H("By ear and on screen"), Tab([
        ["Mode", "What you notice", "Threshold"],
        ["FT8", "Regular chirping, starting at seconds 00 / 15 / 30 / 45; clock within ±1 s (NTP or GPS)", "-21 dB (2500 Hz band)"],
        ["FT4", "Faster than FT8, designed for contests", "-17.5 dB"],
        ["PSK31", "Soft purring, very thin trace in the waterfall; variants PSK63, PSK125, PSKxxxR (with FEC)", ""],
        ["Olivia", "Burst of sliding tones; very robust (fading, QRM)", "~-14 dB"],
        ["Feld Hell", "Fast Morse-like rhythm; the text shows up as an image (double line) that you read by eye", ""],
    ], [1.1, 5.2, 1.7])]
    s += [H("Slow modes, beacons and emergency messaging"), Tab([
        ["Mode", "Principle", "Marker (kHz, USB)", "What it is for"],
        ["JS8Call", "Same modulation as FT8 (8-GFSK), 6, 10, 15 or 30 s slots depending on the sub-mode; free-text messages, relayed from one station to another", "7,078 (40 m); 14,078 (20 m)", "Text messaging at very weak signal; widely used in emergencies when everything else is down"],
        ["WSPR", "4-FSK, 1.46 Bd, 2 min slots, about 6 Hz wide; beacon only (callsign, locator square, power)", "14,095.6 (20 m); 7,038.6 (40 m)", "Testing propagation: spots show up on wsprnet.org. Listening is enough: a receiver and WSJT-X"],
        ["Winlink", "E-mail by radio, through radio amateur gateways (RMS) linked to the Internet; Pactor, VARA, ARDOP or 1200 Bd packet (VHF) modems", "Gateway frequencies: list in Winlink Express", "Send and receive messages without Internet (emergency network, at sea, expeditions). Needs a callsign to transmit"],
        ["VARA, ARDOP", "Modems for Winlink: VARA HF (OFDM, about 2.4 kHz wide, free version with capped speed) and ARDOP (open)", "In the gateway's band", "A faster modem than packet, to send attachments and maps"],
    ], [0.9, 2.9, 1.7, 2.5]), Sp(2),
        P("JS8Call and WSPR are received like FT8: receiver audio in USB into WSJT-X (WSPR) or JS8Call. Winlink and VARA need a two-way exchange (a gateway answers): do not use them without a callsign.", st_cap)]
    s += [H("Settings and UV-K1")]
    s += Bul([
        "USB, moderate volume with no clipping, 2.4 to 3 kHz filter. For FT8 and FT4, the PC or phone clock must be synchronized (NTP or GPS).",
        "UV-K1: HF with the Si4732 in USB (LSB below 10 MHz), audio to a decoder on a PC or smartphone by cable or microphone. None of these modes can be decoded inside the radio.",
        "Decoding FT8 or FT4 with a home-made FSK decoder is possible in principle, but needs clock sync and LDPC decoding: much heavier than RTTY.",
        "Frequencies of all amateur radio bands, and FT8, FT4, JS8, PSK31, WSPR and QRP markers from 160 m to 2 m: sheet 9 (from qrpedia.com, WSJT-X and JS8Call). On 2 m, FT8 is on 144.174 MHz. Transmitting as a radio amateur requires a callsign.",
    ])

    # ------------------------------------------------------------- SHEET 27
    s += Fiche("27", 6, "27", "RTTY", "Radioteletype: listening and decoding sheet", V)
    s += [Note("What is it?",
               "Text sent in FSK: two tones alternate, one for bit 1 (mark), the other for bit 0 (space). It is the oldest digital mode still in use, used by radio amateurs (mostly in contests), for weather and by commercial or military stations."),
          Sp(3), Tab([
        ["Parameter", "Value"],
        ["Coding", "Baudot (ITA2): 5 bits, two character sets (letters LTRS and figures FIGS)"],
        ["Frame", "1 start bit (space) + 5 bits (least significant first) + 1.5 stop bits (mark): 7.5 bits per character"],
        ["Speed", "45.45 Bd (radio amateur, ~60 words/min); 50 Bd (weather, Europe); 75 and 100 Bd"],
        ["Shift", "170 Hz (radio amateur); 425 / 450 Hz; 850 Hz (commercial, military)"],
        ["Usual tones", "2125 Hz (mark) / 2295 Hz (space) for a 170 Hz shift"],
        ["Width", "About 250 to 300 Hz for 170 Hz / 45.45 Bd"],
        ["Sideband", "LSB by convention. In USB, mark and space are swapped: turn on “Reverse” in the decoder"],
    ], [1.6, 6.4])]
    s += [H("Where to listen"), Tab([
        ["Frequency", "Parameters", "Note"],
        ["3.580 - 3.600 MHz (80 m)", "45.45 Bd, 170 Hz, LSB", "Radio amateur"],
        ["7.035 - 7.045 MHz (40 m)", "45.45 Bd, 170 Hz, LSB", "Radio amateur"],
        ["14.080 - 14.100 MHz (20 m)", "45.45 Bd, 170 Hz, LSB", "The most active, busy during contests"],
        ["21.080 - 21.100 / 28.080 - 28.100 MHz", "45.45 Bd, 170 Hz, LSB", "15 m and 10 m depending on propagation"],
        ["4583 · 7646 · 10,100.8 kHz", "50 Bd, 450 Hz, LSB", "DWD weather; some broadcasts may have stopped"],
        ["518 · 490 kHz", "100 Bd, 170 Hz (SITOR-B)", "NAVTEX: sheet 17"],
    ], [2.8, 2.4, 2.8])]
    s += [H("Baudot ITA2 alphabet (LTRS set)"), Tab([
        ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M"],
        ["00011", "11001", "01110", "01001", "00001", "01101", "11010", "10100", "00110", "01011", "01111", "10010", "11100"],
        ["N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"],
        ["01100", "11000", "10110", "10111", "01010", "00101", "10000", "00111", "11110", "10011", "11101", "10101", "10001"],
    ], [0.61] * 13, bold_first=False, hl_rows=[0, 2]), Sp(2),
        P("Controls: LTRS 11111 · FIGS 11011 · space 00100 · CR 01000 · LF 00010. In the FIGS set, the keys Q W E R T Y U I O P give 1 2 3 4 5 6 7 8 9 0. Classic test: RYRYRY.", st_cap)]
    s += [H("Listening and decoding")]
    s += Bul([
        "By ear: two notes alternating non-stop, about 6 characters per second at 45.45 Bd, with no pause between packets (unlike APRS).",
        "UV-K1 (Si4732): LSB on 14.080 - 14.100 MHz, audio to fldigi (PC), MMTTY or 2Tone (Windows). See sheet K06.",
        "Garbled text: try “Reverse”, then check the speed (45.45 or 50 Bd) and the shift (170 or 450 Hz). Typical CQ: “CQ CQ DE F4ABC F4ABC K”.",
    ])

    # ------------------------------------------------------------- SHEET 28
    s += Fiche("28", 6, "28", "CCIR Selcall", "Selective calling with sequential tones: listening and decoding sheet", V)
    s += [Note("What is it?",
               "Selcall calls one specific station with a sequence of audio tones: one digit = one frequency. The receiver only rings if it recognizes its own number (4 or 5 digits). The 5-tone CCIR set is mostly used on VHF and UHF: commercial networks, NGOs, remote medical services, fleets. On HF, networks (Codan, Barrett) use a different selcall, in FSK (CCIR 493-4). "
               "Do not mix it up with DTMF (two tones at once, sheet 8): here there is one tone at a time, several in a row. The signal goes through the audio path, in FM (VHF/UHF) or SSB (HF); the frequency depends on the network."),
          Sp(3), Tab([
        ["0", "1", "2", "3", "4", "5", "6", "7"],
        ["1981", "1124", "1197", "1275", "1358", "1446", "1540", "1640"],
        ["8", "9", "A", "B", "C", "D", "E (repeat)", ""],
        ["1747", "1860", "2400", "930", "2247", "991", "2110", ""],
    ], [1] * 8, bold_first=False, hl_rows=[0, 2]), Sp(2),
        P("CCIR tones in Hz. E marks a repeated digit; A, B, C, D are service or group tones depending on the network. From tone to tone, the gap is 70 to 120 Hz: you need a good signal-to-noise ratio.", st_cap)]
    s += [H("The signal in short"), Tab([
        ["Parameter", "Value"],
        ["Tone length", "100 ms (CCIR-1, the most common) or 70 ms"],
        ["Call length", "4 to 6 tones, i.e. ~0.5 to 0.6 s for 5 tones of 100 ms"],
        ["Repeat", "Two identical digits in a row: the second becomes E (2110 Hz)"],
        ["Transmission", "Audio over FM or SSB, before or after the spoken phrase"],
    ], [1.8, 6.2]), Sp(3), Tab([
        ["Number", "Sequence (Hz)", "Note"],
        ["12345", "1124 - 1197 - 1275 - 1358 - 1446", "Five different digits"],
        ["11234", "1124 - 2110 - 1197 - 1275 - 1358", "The second “1” becomes E"],
        ["55021", "1446 - 2110 - 1981 - 1197 - 1124", "5 repeated, then 0, 2, 1"],
    ], [1.2, 3.8, 3]), Sp(3), Tab([
        ["Other set", "Tone length", "Marker"],
        ["CCIR", "100 or 70 ms", "Digits 1124 to 1981 Hz, repeat 2110 Hz"],
        ["ZVEI-1", "70 ms", "Digits 1060 to 2400 Hz, repeat 2600 Hz (Germany, fire services, industry)"],
        ["EEA", "40 ms", "Same range as CCIR, shorter tones (United Kingdom)"],
        ["EIA", "33 ms", "Digits from 600 to 1869 Hz (United States)"],
    ], [1.2, 1.6, 5.2]), Sp(2),
        P("To identify the set: measure the length of one tone and the frequency of the highest tone.", st_cap)]
    s += [H("Listening and decoding")]
    s += Bul([
        "By ear: a burst of 5 short notes of different pitch in a little over half a second, like a short tune, often at the start of an exchange.",
        "UV-K1: FM (or SSB on HF with the Si4732) on the network frequency, low squelch so you do not miss the call. The radio does not decode selcall.",
        "Decoding: sequential tone decoder on a PC or smartphone; Goertzel detection on the 15 frequencies, with a 100 ms window, is enough. Simple output format: “11234”.",
        "Idea for SigID (sheet 35): recognize 4 to 6 tones of 100 ms among these 15 frequencies and display “Selcall CCIR”.",
    ])

    # ------------------------------------------------------------- SHEET 29
    s += Fiche("29", 6, "29", "APRS", "Automatic Packet Reporting System: listening and decoding sheet", V)
    s += [Note("What is it?",
               "A radio amateur network for positions, messages, weather and telemetry, created by Bob Bruninga (WB4APR). Stations transmit short packets, relayed by digipeaters and by iGates to the Internet (APRS-IS, visible on aprs.fi). "
               "The packets are AX.25 UI frames in 1200 baud AFSK (Bell 202) on a VHF FM carrier. Transmitting requires an amateur radio callsign."),
          Sp(3), Tab([
        ["Area", "Frequency", "Note"],
        ["Europe / France", "144.800 MHz", "FM, 1200 Bd: the main one to watch"],
        ["ISS (digipeater)", "145.825 MHz", "FM, 1200 Bd, when active; Doppler ±3.5 kHz"],
        ["North America", "144.390 MHz", "FM, 1200 Bd"],
        ["Australia / Japan", "145.175 / 144.640 MHz", "FM, 1200 Bd"],
        ["HF (30 m)", "10.1476 MHz", "USB, 300 Bd, long distance"],
    ], [2, 2, 4]), Sp(3), Tab([
        ["Parameter", "Value"],
        ["Modulation", "AFSK: 1200 Hz (mark) / 2200 Hz (space), 1200 Bd, over FM"],
        ["Coding", "NRZI, bit-stuffing, 0x7E flags, CRC-16 (FCS)"],
        ["Frame", "AX.25 UI: source, destination, path (digipeaters), data"],
        ["Rate", "One beacon every 1 to 10 min, faster when moving (smart beaconing)"],
    ], [1.6, 6.4])]
    s += [H("A decoded packet"), Code("F4ABC-9>APRS,WIDE1-1,WIDE2-1:!4852.00N/00220.00E>Test mobile"), Sp(3), Tab([
        ["Element", "Meaning"],
        ["F4ABC-9", "Source callsign (made up), SSID 9 = mobile"],
        ["APRS", "Generic destination (identifies the software, or encodes the position in Mic-E)"],
        ["WIDE1-1,WIDE2-1", "Requested path: up to 2 relays"],
        ["!", "Position without timestamp or messaging"],
        ["4852.00N / 00220.00E", "48°52.00' N, 002°20.00' E"],
        ["/ ... >", "Symbol: primary table + code > = car"],
        ["Test mobile", "Free comment"],
    ], [2, 6]), Sp(3), Tab([
        ["SSID", "Use", "Start", "Type"],
        ["-1", "Digipeater / fixed", "! or =", "Position"],
        ["-5", "Smartphone", "/ or @", "Position + time"],
        ["-7", "Handheld", "` or '", "Mic-E position"],
        ["-9", "Mobile", ":", "Message"],
        ["-10", "Internet iGate", ";", "Object"],
        ["-11", "Balloon / aircraft", "_", "Weather"],
        ["-15", "Generic", ">", "Status"],
    ], [1, 3, 1.5, 2.5])]
    s += [H("Variants: LoRa APRS and 9600 baud APRS"), Tab([
        ["Variant", "Principle", "Frequency", "Remember"],
        ["LoRa APRS", "The same APRS packet (frame text) sent with LoRa modulation (spread spectrum) instead of AFSK. Usual setting: spreading factor SF12, 125 kHz bandwidth, coding 4/5", "433.775 MHz in Europe", "Long range, low power, cheap hardware (ESP32 + SX126x). Callsign required. Neither the UV-K1 nor your ear understands LoRa: you need a LoRa module"],
        ["APRS 9600 baud", "9600 baud FSK (G3RUH type) instead of 1200 AFSK: 8 times faster", "Depends on the local band plan (usually UHF)", "You need a radio with unfiltered “data” input and output: a handheld's audio will not work"],
    ], [1.2, 3.0, 1.4, 2.4])]
    s += [H("Listening with the UV-K1 / UV-K5 V3")]
    s += Bul([
        "144.800 MHz, narrow FM, squelch open or low: short “screeching” bursts of 0.5 to 1 s.",
        "The radio does not decode APRS: audio to Direwolf, APRSdroid or Xastir by cable or microphone (TNC link: sheet 30). To see stations received by others: aprs.fi.",
    ])

    # ------------------------------------------------------------- SHEET 30
    s += Fiche("30", 6, "30", "KISS TNC", "KISS protocol between a TNC and software: frame, commands, wiring, APRS", "from memory, to be checked")
    s += [Note("In short.",
               "KISS (Keep It Simple, Stupid) is a very simple protocol between a TNC (Terminal Node Controller, the packet modem) and a computer or phone. The TNC handles the radio side: 1200 baud AFSK modulation, detection, AX.25 frames. KISS only carries whole frames, byte by byte, over a serial, USB, Bluetooth or TCP link. "
               "All the intelligence (APRS, connected packet, BBS) stays in the software. Created by Mike Chepponis and Phil Karn in 1987, it is the most common interface between a TNC and APRS software (sheet 29)."),
          Sp(4), Kpi([("0xC0", "FEND: start and end of frame"), ("1200 bd", "AFSK on VHF, APRS"), ("8001", "Direwolf KISS TCP port"), ("1987", "year of the specification")])]
    s += [H("Where the TNC fits"), Img("kiss_0.png", width=FW * 0.9),
          P("A TNC can be a box (Mobilinkd, OpenTracker, Kantronics), a board (TNC-Pi) or software: Direwolf turns a computer's sound card into a TNC and offers a KISS interface.")]
    s += [Tab([
        ["Layer", "Role", "Who handles it"],
        ["APRS", "Meaning of the data: position, message, weather", "Software (APRSdroid, Xastir, YAAC)"],
        ["AX.25", "Addresses, relays, frame type, CRC", "TNC (the software reads the addresses in the frame)"],
        ["KISS", "Carrying frames between TNC and software", "Both ends of the link"],
        ["AFSK 1200", "1200 / 2200 Hz tones over FM, channel access", "TNC and radio"],
    ], [1.2, 3.4, 3.4])]
    s += [H("The KISS frame"), Img("kiss_1.png", width=FW * 0.9)]
    s += Bul([
        "FEND (0xC0) opens and closes each frame. Two FENDs in a row are ignored: you can send an extra one to resynchronize.",
        "The command byte holds the port number (high 4 bits, for a TNC with several radios) and the command (low 4 bits).",
        "The data is the AX.25 frame without flags or CRC: the TNC adds them when transmitting and removes them when receiving.",
        "In the data, 0xC0 becomes 0xDB 0xDC and 0xDB becomes 0xDB 0xDD (escaping).",
    ])
    s += [H("The commands"), Tab([
        ["Code", "Name", "Role", "Usual value"],
        ["0x00", "Data", "AX.25 frame to transmit, or received", "-"],
        ["0x01", "TXDELAY", "Delay between transmitter key-up and the first bit, in 10 ms units", "50 (500 ms)"],
        ["0x02", "P", "Persistence: probability of transmitting when the channel is clear, (P + 1) / 256", "63 (25 %)"],
        ["0x03", "SlotTime", "Length of a wait slot, in 10 ms units", "10 (100 ms)"],
        ["0x04", "TXtail", "Delay after the end of the frame (obsolete)", "0"],
        ["0x05", "FullDuplex", "0 = half duplex, any other value = full duplex", "0"],
        ["0x06", "SetHardware", "TNC hardware-specific setting", "depends on model"],
        ["0xFF", "Return", "Leaves KISS mode (depends on the TNC)", "-"],
    ], [0.8, 1.4, 4.4, 1.4]), Sp(2),
        P("Default values from the specification; Direwolf sets these parameters in its configuration file.", st_cap)]
    s += [H("A decoded example"),
          Code("C0 00 82 A0 A4 A6 40 40 60 8C 68 82 84 86 40 72 AE 92 88 8A 62 40 62\nAE 92 88 8A 64 40 63 03 F0 21 34 38 35 32 2E 30 30 4E 2F 30 30 32 32\n30 2E 30 30 45 3E 54 65 73 74 C0"), Sp(3), Tab([
        ["Bytes", "Content"],
        ["C0 00", "FEND, command 0: data frame on port 0"],
        ["82 A0 A4 A6 40 40 60", "Destination APRS, SSID 0: each letter is shifted one bit to the left (0x41 << 1 = 0x82)"],
        ["8C 68 82 84 86 40 72", "Source F4ABC-9 (made up): SSID 9 is in byte 72"],
        ["AE 92 88 8A 62 40 62", "Relay WIDE1-1"],
        ["AE 92 88 8A 64 40 63", "Relay WIDE2-1: the least significant bit set to 1 marks the end of the addresses"],
        ["03 F0", "UI frame (03), protocol “no layer 3” (F0)"],
        ["21 34 38 ... 54 65 73 74", "ASCII text: !4852.00N/00220.00E>Test, APRS position without timestamp"],
        ["C0", "FEND: end of frame"],
    ], [2.4, 5.6]), Sp(2),
        P("Illustrative example, made-up callsign, worked out by hand. No byte equals 0xC0 or 0xDB: nothing to escape.", st_cap)]
    s += [H("Connecting and using it"), Tab([
        ["Link", "Detail"],
        ["Serial or USB", "Often 9600 baud, 8N1; some TNCs accept 115200. Same speed on both sides"],
        ["Bluetooth", "Mobilinkd and others: serial profile. On Android, APRSdroid picks the TNC from the paired list"],
        ["TCP", "Direwolf listens on port 8001 by default; the software connects to the computer's address"],
        ["Linux", "kattach or kissattach (ax25-tools package) creates an ax0 network interface from the KISS link"],
    ], [1.6, 6.4]), Sp(3), Tab([
        ["Item", "Use"],
        ["Direwolf", "Software TNC: sound card to KISS (TCP, pseudo-terminal, serial), APRS iGate and digipeater"],
        ["APRSdroid", "Android: KISS TNC over Bluetooth, USB or TCP"],
        ["Xastir, YAAC", "Computer: APRS maps, through the KISS port"],
        ["Mobilinkd TNC", "Bluetooth box, on the audio output of a handheld radio"],
        ["OpenTracker, TNC-Pi", "Boards and boxes, with or without GPS"],
        ["Linux ax25", "Kernel AX.25 stacks: connected packet, BBS, network applications"],
    ], [2, 6])]
    s += [H("With the UV-K1 / UV-K5 V3")]
    s += Bul([
        "The radio has no built-in TNC (apart from Labs apps). For APRS, connect its audio output to a TNC: a box, or Direwolf on a computer (sheet 3).",
        "Settings: 144.800 MHz in narrow FM, low squelch, medium volume. Too much volume overloads the TNC input.",
        "To transmit, the TNC must control PTT: suitable cable or VOX, and an amateur radio callsign. Listening only: a phone with APRSdroid and a Mobilinkd on the headphone output is enough.",
    ])
    s += [H("Troubleshooting"), Tab([
        ["Symptom", "Things to check"],
        ["No frames received", "Audio level, frequency 144.800 MHz, squelch, same serial speed"],
        ["Garbage characters", "Wrong serial speed, or TNC not in KISS mode (text command mode)"],
        ["Many rejected frames", "Audio level too high or too low, power supply noise, frequency offset"],
        ["Transmitting has no effect", "PTT wired wrong, TXDELAY too short, busy channel (P and SlotTime)"],
        ["Port 8001 refused", "Direwolf not running, or firewall between the computer and the phone"],
    ], [2.4, 5.6]), Sp(3),
        Note("Good to know.", "Default values, ports and speeds from memory, based on the KISS specification: to be confirmed with the documentation of your TNC or of Direwolf. APRS positions are public, but do not share positions of people who did not want them shared.")]

    # ------------------------------------------------------------- SHEET 31
    s += Fiche("31", 6, "31", "SSTV", "Slow-Scan Television: listening and decoding sheet", V)
    s += [Note("What is it?",
               "Still pictures sent as sound, line by line, in a few tens of seconds to a few minutes. A pixel's brightness is an audio frequency: 1500 Hz = black, 2300 Hz = white; line syncs at 1200 Hz (same principle as fax, sheet 32). "
               "The signal fits in 3 kHz: SSB on HF, FM on VHF. Transmitting requires an amateur radio callsign."),
          Sp(3), Tab([
        ["Frequency", "Mode", "Note"],
        ["145.800 MHz", "FM", "ISS (ARISS) during SSTV events; ~10 min pass, Doppler ±3.5 kHz"],
        ["14.230 MHz", "USB", "International calling (20 m), the most active"],
        ["28.680 / 21.340 MHz", "USB", "10 m and 15 m depending on propagation"],
        ["7.171 MHz", "LSB", "40 m, mostly Europe"],
        ["3.730 MHz", "LSB", "80 m, regional traffic"],
    ], [2, 1, 5])]
    s += [H("Common modes"), Tab([
        ["Mode", "Duration", "Resolution", "VIS", "Note"],
        ["Robot 36", "36 s", "320 x 240", "8", "Fast, very common on VHF"],
        ["Robot 72", "72 s", "320 x 240", "12", ""],
        ["Martin M1 / M2", "114 s / 58 s", "320 x 256", "44 / 40", "Very common in Europe"],
        ["Scottie S1 / S2", "110 s / 71 s", "320 x 256", "60 / 56", "Very common in America"],
        ["Scottie DX", "269 s", "320 x 256", "76", "Long distance, slow"],
        ["PD50 / PD90", "50 s / 90 s", "320 x 256", "93 / 99", ""],
        ["PD120", "126 s", "640 x 496", "95", "Usual ISS mode"],
        ["PD180", "187 s", "640 x 496", "96", "High quality"],
    ], [1.6, 1.4, 1.4, 1.1, 2.5])]
    s += [H("Start of a transmission (VIS header)"), Tab([
        ["Element", "Frequency", "Duration"],
        ["Leader tone", "1900 Hz", "300 ms"],
        ["Break", "1200 Hz", "10 ms"],
        ["Leader tone", "1900 Hz", "300 ms"],
        ["Start bit", "1200 Hz", "30 ms"],
        ["7 bits of VIS code (least significant first)", "1100 Hz = 1 / 1300 Hz = 0", "30 ms each"],
        ["Parity (even) then stop bit", "1100 or 1300 Hz, then 1200 Hz", "30 ms each"],
    ], [3.6, 2.8, 1.6])]
    s += [H("Listening and decoding")]
    s += Bul([
        "ISS: UV-K1 on 145.800 MHz, narrow FM, moderate volume; correct the Doppler in 1 to 2 kHz steps during the pass.",
        "HF: USB above 10 MHz, LSB below; frequency drift slants the picture, so tune finely.",
        "The radio does not decode the picture: audio to Robot36 (Android), Black Cat SSTV (iOS), MMSSTV (Windows) or QSSTV (Linux), in a quiet room.",
    ])
    s += [Tab([
        ["Fault", "Likely cause"],
        ["Slanted picture", "Frequency drift or inaccurate audio clock"],
        ["Shifted colors, torn picture", "Wrong mode, or sync lost (weak signal)"],
        ["Streaks, noise", "Weak signal, QSB, interference or volume too high"],
        ["Top of picture cut off", "Start missed (VIS header not received)"],
    ], [3, 5])]

    # ------------------------------------------------------------- SHEET 32
    s += Fiche("32", 6, "32", "Weather fax", "HF radiofax: weather maps by radio", V)
    s += [Note("What is it?",
               "Official weather stations broadcast maps on HF (analyses, forecasts, waves, ice, satellite images), widely used by ocean sailors. Same principle as SSTV (1500 Hz black, 2300 Hz white), but much longer. Reception is free for anyone."),
          Sp(3), Tab([
        ["Parameter", "Value"],
        ["Modulation", "FM of an audio subcarrier, sent in USB"],
        ["Audio frequencies", "Center 1900 Hz; black 1500 Hz; white 2300 Hz (±400 Hz)"],
        ["Speed", "120 lines/min (2 per second), the most common; 60, 90 and 240 exist"],
        ["IOC", "576 (standard, ~1810 points per line) or 288"],
        ["Start", "Tone ~5 s (300 Hz for IOC 576, 675 Hz for IOC 288), then phasing ~30 s"],
        ["End", "450 Hz tone ~5 s, then a black line"],
        ["Tuning", "In USB, 1.9 kHz below the announced frequency (assigned carrier)"],
    ], [1.6, 6.4]), Sp(3), Tab([
        ["Station", "Assigned frequencies (kHz)", "Note"],
        ["DWD Pinneberg DDH3 / DDK3 / DDK6 (Germany)", "3855 · 7880 · 13,882.5", "Europe and North Atlantic: the easiest from France"],
        ["Northwood GYA (United Kingdom)", "2618.5 · 4610 · 8040 · 11,086.5", "North Atlantic"],
        ["Boston NMF (United States)", "4235 · 6340.5 · 9110 · 12,750", "Northwest Atlantic"],
        ["New Orleans NMG (United States)", "4317.9 · 8503.9 · 12,789.9 · 17,146.4", "Gulf of Mexico, tropical Atlantic"],
        ["Point Reyes NMC (United States)", "4346 · 8682 · 12,786 · 17,151.2 · 22,527", "Northeast Pacific"],
        ["Kodiak NOJ (Alaska)", "2054 · 4298 · 8459 · 12,412.5", "Alaska, North Pacific"],
        ["Tokyo JMH (Japan)", "3622.5 · 7795 · 13,988.5", "Northwest Pacific, Asia; at night in Europe, with luck"],
    ], [2.6, 2.8, 2.6]), Sp(2),
        P("Assigned frequencies from the NOAA worldwide schedule (Worldwide Marine Radiofacsimile Broadcast Schedules, 7 March 2025). In USB, tune the radio 1.9 kHz lower (carrier frequency). "
          "Schedules and frequencies change: check the official schedules (DWD, NOAA, UK Met Office, JMA). Low frequencies mostly at night, high ones by day.", st_cap)]
    s += [H("What you receive")]
    s += Bul([
        "Surface analyses (isobars, fronts), forecasts for 24, 48, 72 and 96 h.",
        "Wind, wave and swell maps; sea temperature; ice; satellite images; broadcast schedule.",
        "APT from the old NOAA satellites on 137 MHz, stopped in 2025, was a cousin of fax (2400 Hz subcarrier in AM, 2 lines/s): sheet 34.",
    ])
    s += [H("Listening and decoding")]
    s += Bul([
        "By ear: a low, regular “tick-tick”, 2 lines per second, with tone changes for light and dark areas.",
        "UV-K1 (Si4732): USB on the announced frequency minus 1.9 kHz; audio to fldigi (WEFAX 576 and 288), MultiPSK, Black Cat HF Weather Fax (iOS) or HF Weather Fax (Android).",
    ])
    s += [Tab([
        ["Fault", "Likely cause"],
        ["Slanted picture", "Wrong speed (60/90/120/240) or inaccurate audio clock"],
        ["Shifted picture", "Phasing missed: realign or wait for the next map"],
        ["Negative picture", "Wrong sideband (LSB instead of USB) or “invert” option"],
        ["Noise, streaks", "Weak signal, fading: change frequency (day / night)"],
    ], [2.4, 5.6])]

    # ------------------------------------------------------------- SHEET 33
    s += Fiche("33", 6, "33", "Pictures in the waterfall", "Drawing a picture in the spectrum: principle, maths, reception", V)
    s += [Note("Principle.",
               "You build a sound whose spectrogram draws a picture. Each line of the picture is a chunk of sound of length T; each column is an audio frequency; the pixel brightness becomes the amplitude of the matching sine wave. In a waterfall (SDR, WSJT-X, fldigi), the picture appears. "
               "There is no decoding: no coding, no error correction, no fixed frequency; you read the picture by eye, within the SSB audio band (about 300 to 2700 Hz). Feld Hell (sheet 26) already does this for text."),
          Sp(3), Tab([
        ["Calculation", "Formula", "Example"],
        ["Column width", "df = B / N (B audio band, N columns)", "B = 2400 Hz, N = 100: df = 24 Hz"],
        ["Minimum line length", "T ≥ 1 / df; use 1.5 to 2 times more for a sharp picture", "df = 24 Hz: T ≥ 42 ms, so ~80 ms"],
        ["Picture length", "Timage = number of lines x T", "60 lines x 80 ms = 4.8 s"],
        ["Column frequency", "fk = f0 + k x df", "f0 = 300 Hz, k = 50: 1500 Hz"],
        ["Signal of one line", "s(t) = sum Ak sin(2π fk t + φk), Ak = brightness", "Random phases φk to avoid a power peak"],
        ["Trade-off", "More columns: more detail but longer lines", "200 columns at 12 Hz: T ≥ 83 ms"],
    ], [1.8, 3.4, 2.8])]
    s += [H("Reception and good practice")]
    s += Bul([
        "Reception: USB, moderate volume, waterfall over 0 to 3 kHz. In LSB the picture is flipped (mirror). Set the FFT size: too fine and it smears the picture; too coarse and it blurs it.",
        "Test without transmitting: generate the sound on your computer and look at it in Spectrum Lab or Audacity (spectrogram). No radio needed.",
        "Transmitting: only if your callsign and the band allow it. The signal is wide: keep away from active frequencies, FT8, distress and beacons.",
    ])

    # ------------------------------------------------------------- SHEET 34
    s += Fiche("34", 6, "34", "Satcom", "Weather, amateur radio, Inmarsat, Iridium and military UHF: frequencies, formats and hardware", V)
    s += [Tab([
        ["Service", "Frequency", "Format", "Content", "Hardware / decoding"],
        ["Civil and amateur radio satellites (downlink)", "", "", "", ""],
        ["NOAA APT", "137.100 · 137.620 · 137.9125 MHz", "FM, 2400 Hz subcarrier (AM), 2 lines/s", "Polar weather image: history, NOAA 15, 18 and 19 were shut down in 2025 (no more APT on 137 MHz)", "V-dipole 52 cm; RTL-SDR; satdump, WXtoImg"],
        ["Meteor-M2-3 / M2-4 LRPT", "137.9 MHz mostly (137.1 possible)", "QPSK 72 or 80 kbit/s", "High-resolution digital images", "SDR, SatDump"],
        ["Orbcomm", "137 - 138 MHz", "SDPSK 4800 bit/s", "Fleet data", "SDR, dedicated decoder"],
        ["GOES HRIT / EMWIN", "1694.1 MHz", "BPSK, about 927 kbit/s (GRB on 1686.6 MHz is DVB-S2)", "Images, maps, warnings (Americas)", "Dish, SDR, SatDump; very low on the horizon from western Europe"],
        ["Meteosat (MSG)", "Around 1686.8 MHz (raw link); HRIT broadcast replaced by EUMETCast (to be checked)", "BPSK + FEC", "Geostationary images", "Dish + SDR; also EUMETCast (Ku)"],
        ["FM amateur radio satellites", "Downlink 435 - 438 MHz; uplink 145 MHz", "FM, sometimes CTCSS 67 Hz", "Voice (SO-50, AO-91...), beacons", "UV-K1 + handheld Yagi; Doppler ±10 kHz"],
        ["QO-100 (Es'hail-2)", "10,489.5 - 10,490 MHz; uplink 2400 MHz", "SSB, CW, digital", "Geostationary transponder (Europe, Africa)", "Ku LNB + SDR, 60 to 90 cm dish"],
        ["Commercial and military satcom (SDR)", "", "", "", ""],
        ["Inmarsat-C (STD-C)", "1537 - 1545 MHz", "BPSK 1200 symbols/s (600 bit/s of data), TDM", "SafetyNET, EGC: maritime warnings, distress", "1.5 GHz patch, SDR, STD-C decoder"],
        ["Inmarsat AERO", "1545 - 1555 MHz", "BPSK / QPSK 600 to 1200 bit/s", "ACARS by satellite", "Patch, SDR; partly encrypted"],
        ["Iridium", "1616 - 1626.5 MHz", "QPSK 25 kbaud, TDMA", "Voice, SMS, ACARS, signalling", "SDR, gr-iridium, iridium-toolkit"],
        ["Military UHF", "243 - 270 MHz", "AM, FM, DAMA 25 kHz, encryption", "Military voice and data", "SDR + 250 MHz Yagi; partial listening"],
    ], [1.5, 1.7, 1.5, 1.8, 1.5], spans=[1, 8]), Sp(3)]
    s += [H("Reading and limits")]
    s += Bul([
        "UV-K1: FM amateur radio satellites (435 - 438 MHz, ISS voice on 145.800 MHz) with a suitable antenna. 137 MHz needs a wider bandwidth than narrow FM: SDR. Inmarsat, Iridium, GOES and QO-100 are out of the radio's reach.",
        "406 MHz beacons: sheet 25. The old NOAA APT images were close to weather fax (sheet 32) through the 2400 Hz subcarrier; today, on 137 MHz you receive the LRPT images from the Meteor satellites.",
        "Listening is free; do not transmit without a callsign; commercial and military satcom are restricted; do not disclose the content of private exchanges.",
    ])
    return s
