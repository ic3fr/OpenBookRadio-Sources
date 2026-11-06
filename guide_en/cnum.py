# -*- coding: utf-8 -*-
"""Sheets 37 (POCSAG) and 38 (digital voice), at the end of chapter 7 “DATA modes and images”."""
from lib import *
from reportlab.platypus import CondPageBreak

CH = 6


def f37():
    s = Fiche("37", CH, "37", "POCSAG: pagers",
              "The pager protocol: signal, structure, where to hear it, decoding in the radio and with an SDR dongle",
              "partly checked")
    s += [Note("What is it?",
               "<b>POCSAG</b> (Post Office Code Standardisation Advisory Group, ITU-R M.584 standard) is the protocol of <b>pagers</b> or “beepers”: "
               "a powerful transmitter sends short messages to small pocket receivers, with no return channel. "
               "It is still used by fire services, hospitals, technical alarms, and the ham network <b>DAPNET</b>.")]
    s += [Sp(3), H("The signal")]
    s += [Tab([
        ["Parameter", "Value"],
        ["Modulation", "FSK over narrow FM: direct 2FSK at 512 baud, FFSK at 1200 and 2400 baud; deviation about ±4.5 kHz"],
        ["Rates", "512, 1200 (the most common) or 2400 baud"],
        ["Preamble", "at least 576 alternating bits 1010… to lock the receiver's clock"],
        ["Batch", "a 32-bit sync word (0x7CD215D8), then 8 frames of 2 32-bit words: 544 bits"],
        ["Address", "21 bits (the receiver's “RIC”): 18 bits in the word, 3 bits given by the frame number; 2 function bits (4 alert types)"],
        ["Messages", "numeric (BCD digits, 4 bits) or alphanumeric (7-bit ASCII, often up to 80 characters); tone-only possible"],
        ["Protection", "BCH (31,21) error-correcting code and one parity bit per word"],
    ], [1.7, 6.3])]
    s += [P("By ear, in FM: a regular, fast “buzz” of a few seconds, starting with a purer tone (the preamble). "
            "In a waterfall, two close lines that alternate (sheet 5).", st_cap)]
    s += [H("Where to hear it")]
    s += [Tab([
        ["Use", "Frequency", "Remark"],
        ["DAPNET (hams)", "439.9875 MHz", "open ham messaging network (Germany, Netherlands, Belgium, Switzerland, and local relays); fine to listen to"],
        ["P2000 (Netherlands)", "169.650 MHz", "Dutch emergency services pagers, FLEX protocol: community app FLEX RX (sheet K21b)"],
        ["Professional pagers", "VHF bands (around 146 to 170 MHz) and UHF (around 440 to 470 MHz) depending on the country", "frequencies to be found with the spectrum (sheet K08) or the waterfall; private content"],
    ], [2.2, 2.4, 3.4])]
    s += [Note("The law.", "Professional messages (emergency services, health, businesses) are covered by the secrecy of correspondence: you may recognize the signal, but <b>not write down, keep or share</b> the content. "
                         "To practice decoding, DAPNET and a pager you own yourself are the right places (see “Respecting the law”, at the start of the book).")]

    s += [CondPageBreak(60 * mm), H("Decoding")]
    s += [Tab([
        ["Tool", "How"],
        ["UV-K1 / UV-K5 V3: <b>POCSAG RX</b> app", "Labs, F + 7 (sheets K11 and K17): 512 and 1200 baud, 10 pages kept, compact view, details and statistics, option to keep tone-only pages. VFO in <b>wide FM</b> on the frequency."],
        ["SDR dongle + multimon-ng", "rtl_fm -f 439.9875M -M fm -s 22050 - | multimon-ng -t raw -a POCSAG512 -a POCSAG1200 -a POCSAG2400 -f alpha /dev/stdin"],
        ["SDR dongle + PC", "SDR++ or SDR# in NFM, audio output to PDW (Windows) or multimon-ng; moderate audio gain, no filter"],
    ], [2.6, 5.4])]
    s += [Code("rtl_fm -f 439.9875M -M fm -s 22050 -g 40 - | multimon-ng -t raw -a POCSAG1200 -f alpha /dev/stdin")]
    s += Bul([
        "<b>Nothing comes out?</b> Try the other polarity (the decoder's invert option, “invert” in PDW) and all three rates.",
        "<b>Unreadable message</b>: choose the right type (-f numeric, -f alpha or auto); a numeric message shown as alpha gives symbols.",
        "<b>Weak signal</b>: a noise spike breaks a 32-bit word, but the BCH code corrects 2 bits per word; an outdoor antenna helps a lot.",
    ])
    s += [Sp(2), P("Sources: ITU-R M.584 standard, Wavecom POCSAG documentation, DAPNET page (Wikipedia), Labs POCSAG RX app (F4HWN).", st_cap)]
    s += [Sp(3)] + NotesBox(4)
    return s


def f38():
    s = Fiche("38", CH, "38", "Digital voice: DMR, D-STAR, Fusion, M17…",
              "Recognize digital voice modes, know what you can listen to, and with what",
              "partly checked")
    s += [Note("In short.",
               "A digital radio turns the voice into data (a <b>vocoder</b>, often AMBE), then sends it in FSK. "
               "The UV-K1 and UV-K5 V3 <b>decode none of these modes</b>: you hear a buzz or a crackle, or nothing if the squelch stays closed. "
               "To listen to them, you need an SDR dongle and decoder software, or a radio of the same mode. Among hams, these modes are meant to be listened to; "
               "professional networks are often encrypted and protected by law.")]
    s += [Sp(3), H("The main modes")]
    s += [Tab([
        ["Mode", "Technique", "Width", "Who uses it", "By ear / on the waterfall"],
        ["DMR", "4FSK, 2 TDMA slots per channel, AMBE+2 vocoder", "12.5 kHz", "hams (Brandmeister network…), businesses, transport; digital PMR446 (DMR Tier 1)", "choppy buzz, 30 ms bursts; solid block over 12.5 kHz"],
        ["D-STAR", "GMSK 4800 bit/s, AMBE (Icom, JARL)", "6.25 kHz", "hams", "harsh continuous hiss, not choppy"],
        ["C4FM / System Fusion", "4FSK, AMBE+2 (Yaesu)", "12.5 kHz", "hams (Wires-X repeaters)", "continuous hiss, close to DMR without the chopping"],
        ["NXDN · dPMR", "narrow 4FSK (FDMA)", "6.25 kHz", "professionals; dPMR on digital PMR446 (446.1 to 446.2 MHz)", "thin, continuous hiss"],
        ["P25", "C4FM, IMBE or AMBE+2", "12.5 kHz", "North American emergency services", "continuous hiss"],
        ["TETRA · TETRAPOL", "TETRA: π/4-DQPSK, 4 TDMA slots; TETRAPOL: GMSK", "25 kHz · 12.5 kHz", "emergency services and public networks (in France: 380 to 400 MHz, sheet 24)", "permanent noisy block; encrypted"],
        ["M17", "4FSK, open Codec2 vocoder", "9 kHz", "hams: open, patent-free project", "continuous hiss"],
    ], [1.3, 1.9, 0.9, 2.2, 1.7])]

    s += [CondPageBreak(60 * mm), H("Listening with an SDR dongle")]
    s += Bul([
        "<b>SDR++</b> or <b>SDR#</b> in NFM, audio output without de-emphasis or filter, to a decoder: <b>DSD-FME</b> (DMR, D-STAR, NXDN, dPMR, P25, YSF, M17), <b>DSDPlus</b> (Windows) or <b>SDRTrunk</b> (DMR, P25, follows trunked networks).",
        "The AMBE vocoder is patented: some decoders do not ship it, or need a separate module. M17 uses Codec2, which is open.",
        "Set the <b>gain</b> and <b>frequency</b> carefully: an offset of 1 to 2 kHz is enough to make 4FSK decoding fail. Correct the dongle's offset (PPM, sheet 3).",
        "For DMR, choose the right <b>slot</b> 1 or 2 and the repeater's <b>color code</b>: a repeater carries two conversations at once.",
    ])
    s += [H("Where to listen")]
    s += [Tab([
        ["Band", "What you find"],
        ["2 m and 70 cm ham bands", "DMR, D-STAR and Fusion repeaters, often linked to the Internet; repeater lists on club websites (REF in France)"],
        ["PMR446", "446.1 to 446.2 MHz: dPMR and DMR Tier 1 digital channels (sheet 11)"],
        ["Professional", "VHF and UHF: often encrypted; their content is protected, even when it is not encrypted"],
    ], [2.4, 5.6])]
    s += [Note("The law.", "Listening to ham repeaters is allowed. Professional and safety communications are covered by the secrecy of correspondence: "
                         "do not try to decode them, and do not write down or share anything you might hear by chance. Breaking encryption is forbidden.")]
    s += [Sp(2), P("The book does not go into decoding professional networks. Sources: ETSI specifications (DMR, dPMR, TETRA), documentation of DSD-FME, SDRTrunk and the M17 project.", st_cap)]
    s += [Sp(3)] + NotesBox(4)
    return s


def story():
    return f37() + f38()
