# -*- coding: utf-8 -*-
"""Trial: F4HWN Si4732 firmware (IOTCU / K1WEB) and Bluetooth module of the modification board.
Source: “F4HWN si4732短波固件及更新说明” (document supplied by the author) and the k1.iotcu.cn site (3 November 2026)."""
from lib import *
from reportlab.platypus import CondPageBreak

SRC = ("Source: IOTCU leaflet “F4HWN Si4732: shortwave firmware and update notes” (translated from Chinese for this guide) and K1WEB site, k1.iotcu.cn (accessed 3 November 2026). "
       "No licence is stated by the publisher; the base firmware is F4HWN's (Apache 2.0).")


def fw():
    s = Fiche("k16", 9, "K16", "F4HWN Si4732 firmware (IOTCU)",
              "The shortwave, MW, LW and FM receiver of the Si4732 modification board, inside F4HWN",
              "IOTCU leaflet, translated")
    s += [Note("In short.",
               "IOTCU (K1WEB site) sells a modification board for the UV-K1 and UV-K5 / K6 V3 that adds a <b>Si4732</b> receiver (sheet K06) and, depending on the version, a <b>Bluetooth</b> module (sheet K23). "
               "To use it, you need the F4HWN firmware modified by IOTCU, which adds a full “radio” mode: AM, SSB and FM from 0.15 to 30 MHz and from 65 to 108 MHz. "
               "The rest of the radio (menus, keys, apps) is F4HWN's (sheets K09 and K10).")]
    s += [H("The files (version 6.3.0)")]
    s += [Tab([
        ["File", "For whom"],
        ["CN", "original F4HWN translated into Chinese, without Si4732"],
        ["SiCN · SiEN", "Si4732 shortwave, menus in Chinese · in English"],
        ["MB", "version compatible with the F4HWN multiboot (MENU held at power-on, sheet K02)"],
        ["SPP", "version that handles the Bluetooth serial port (Bluetooth module V2.0B)"],
    ], [1.6, 6.4])]
    s += Bul([
        "Based on <b>F4HWN 6.3.0</b>; there is a normal version and a multiboot version. Use UV Studio to install it (sheet 7).",
        "<b>First install</b>: power on the radio while holding <b>PTT + side key 1</b> (hidden menu), do a full reset and choose the <b>right radio model (K1 or K6)</b>. Without this, the Si4732 does not work.",
        "Coming from a 5.x version, the update <b>erases the channels of the Si4732 radio</b>: they are stored elsewhere in memory. Write them down first.",
        "If the radio says the Si4732 or the Bluetooth could not load, switch it off and on again: the module loads at power-on and sometimes fails.",
    ])
    s += [Note("Mind the antenna.",
               "The Si4732 has <b>its own antenna</b> for shortwave, mediumwave and longwave; FM uses the radio's VHF/UHF antenna. "
               "<b>Before transmitting</b>, remove the shortwave antenna or fold it away from the VHF/UHF antenna: right against it, it upsets the SWR and the reflected power can burn out the transmit stage.")]

    s += [CondPageBreak(70 * mm), H("Entering, leaving, dual watch")]
    s += Bul([
        "<b>F + 0</b> from the normal screen: Si4732 radio mode. Short <b>EXIT</b>: back to the VHF/UHF radio.",
        "<b>Long EXIT</b>: dual watch VHF/UHF and Si4732, with “SI” at the top left of the normal screen.",
        "<b>4</b>: freezes the display, to remove a steady noise coming from the screen. Long <b>#</b>: power saving, screen off and no more internal traffic (lowest noise); any long key press wakes it up.",
    ])
    s += [H("Keys in radio mode")]
    s += [Tab([
        ["Key", "Short press", "Long press"],
        ["0", "mode FM → AM → SSB", "—"],
        ["1 / 7", "step + / step − (in FM, 7 changes the de-emphasis 50 / 75 µs)", "1: save a channel · 7: flashlight"],
        ["2 / 8", "previous / next band (broadcast bands in AM, ham bands in SSB)", "2: delete a channel"],
        ["3 / 9", "fast seek up / down", "3: frequency mode / channel mode"],
        ["5", "enter a frequency in MHz (* = decimal point, M confirms) or a channel number (up to 999)", "—"],
        ["6", "bandwidth (FM: AUTO to 40 kHz · AM: 6 to 1 kHz, EQ · SSB: 4 to 0.5 kHz)", "—"],
        ["*", "preamplifier gain (AGC GAIN), −15 to +22 dB in 5 dB steps", "automatic station search and save"],
        ["F (#)", "in SSB: USB / LSB", "power saving"],
        ["Arrows", "tuning at the chosen step (while seeking: reverses direction)", "continuous fast tuning"],
        ["Side keys", "BFO: fine tuning of SSB", "—"],
        ["M", "once: settings · twice: help for short presses · three times: help for long presses", "—"],
    ], [1.3, 4.4, 2.3])]

    s += [CondPageBreak(60 * mm), H("Settings (M, then a key)")]
    s += [Tab([
        ["Key", "Setting", "Key", "Setting"],
        ["0", "AM seek: whole range (ALL) or within the band (BAND)", "5", "automatic AM bandwidth"],
        ["1", "FM soft mute", "6", "automatic gain control"],
        ["2", "AM soft mute", "7", "indicator LED"],
        ["3", "fast tuning (FAST)", "8", "AM mains filter (50 Hz hum)"],
        ["4", "FM high-cut (multipath)", "9", "MW: 9 kHz steps (522 to 1620 kHz, Europe) or 10 kHz (520 to 1710, Americas)"],
        ["*", "seek sensitivity: DX (maximum), NORMAL, LOCAL", "", ""],
    ], [0.7, 3.3, 0.7, 3.3])]
    s += [H("What the screen says")]
    s += [Tab([
        ["Sign", "Meaning", "Sign", "Meaning"],
        ["MU", "soft mute active", "HC", "FM high-cut active"],
        ["MP", "strong multipath (FM): choppy sound", "DX · NOR · LOC", "seek sensitivity"],
        ["EF", "valid signal, well tuned", "SL · SA", "display frozen · frozen and traffic stopped"],
        ["AFC", "automatic frequency correction in progress", "ALL · BAND", "seek over the whole range · within the band"],
        ["DE", "the signal is getting worse (MU will follow)", "SI", "dual watch with the Si4732"],
    ], [1.1, 2.9, 1.3, 2.7])]
    s += [H("Listening tips")]
    s += Bul([
        "Unknown band: first seek with 3 / 9 or change band with 2 / 8, then fine-tune with the arrows.",
        "Noise: change the bandwidth (6) or turn on soft mute; distorted sound on a strong station: lower the gain (*).",
        "SSB you cannot understand: right sideband (F: LSB below 10 MHz, USB above), then BFO with the side keys (sheet 9).",
        "Steady hum: mains filter (M then 8); screen noise: 4, or long # to switch everything off.",
    ])
    s += [Sp(2), P(SRC, st_cap)]
    return s


def bt():
    s = Fiche("k23", 9, "K23", "Bluetooth module of the Si4732 board",
              "Send the radio's sound to headphones, and program or flash without a cable (SPP version)",
              "IOTCU leaflet, translated")
    s += [Note("In short.",
               "The IOTCU modification board can carry a <b>Bluetooth</b> module. It sends everything you hear to headphones or a speaker: the VHF/UHF radio as well as the Si4732 receiver. "
               "Version <b>V2.0B</b> adds an <b>SPP serial port</b>: with a phone or a computer, you can program and flash the radio without a cable (“SPP” firmware, sheet K16). "
               "The older versions V9.1B and V1.2B only carry audio.")]
    s += [H("What goes through the Bluetooth")]
    s += Bul([
        "Everything that comes out of the speaker, with the squelch open; with the squelch closed, the Bluetooth goes quiet too.",
        "The radio's volume knob only sets its own speaker: turn it down to listen discreetly on headphones.",
        "The pause button on the headphones stops and restarts the sound; the headphone volume stays separate.",
        "With no connection for 90 seconds (after power-on or a disconnection), the module switches off; restart the radio to use it again.",
    ])
    s += [CondPageBreak(60 * mm), H("Version V2.0B (with SPP)")]
    s += [P("From the normal screen, <b>long 0</b> opens the Bluetooth menu and turns the module on.")]
    s += [Tab([
        ["Menu", "Effect"],
        ["Switch off", "turns the module off (long 0 turns it back on)"],
        ["Search for a device", "connects to the first headphones or speaker found"],
        ["Visible", "stays discoverable: the phone can connect to it (name “IOTCU”)"],
        ["Reconnect", "goes back to the last connected audio device"],
        ["Disconnect all", "cuts all links"],
        ["Volume + / −", "volume of the sound sent"],
    ], [2.3, 5.7])]
    s += [Tab([
        ["Sign at the top of the screen", "Meaning"],
        ["BT", "module on"],
        ["SCN", "searching for an audio device"],
        ["ACS", "headphones or speaker connected"],
        ["PCS", "phone connected"],
        ["SPP", "serial port connected (programming, flashing)"],
        ["DISC", "module visible"],
    ], [2.3, 5.7])]
    s += [H("Without the menu: with the PTT (all versions)")]
    s += [Tab([
        ["Action", "Effect"],
        ["Power-on", "automatic reconnection to the last device"],
        ["3 quick PTT presses (3 s after power-on)", "older versions: disconnects, searches and connects to the first device found · V2.0B: 3 presses to disconnect, then 3 more a second later to search"],
        ["1 press · 2 quick presses", "Bluetooth volume − · +"],
        ["Pause on the headphones", "stops or restores the sound"],
        ["90 s without connection", "module shuts down"],
    ], [3.0, 5.0])]
    s += [Note("Interference.", "When on, the Bluetooth module can add a slight whistle to the audio and noise on the Si4732. Switch it off when you are not using it: less noise and lower power use. "
                                "On the module's small board, the two rows of pins at the top and on the right are connected together: this is intended, it is not a short circuit.")]
    s += [Sp(2), P(SRC, st_cap)]
    return s


def story():
    return fw() + bt()
