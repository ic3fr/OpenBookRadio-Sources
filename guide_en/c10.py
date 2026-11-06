# -*- coding: utf-8 -*-
from lib import *


def body():
    s = []
    s += [H("UV-K1 / UV-K5 V3 keys by firmware")]
    s += [Note("How to read.",
               "<b>Long</b> = long press; <b>F +</b> = F key (or F #) then the key. Fusion is the base: Labs is an experimental edition of it, GOGUFW and NR7Y CW are derived from it, Falcon takes up its logic with its own additions. "
               "The actions of the side keys SK1 and SK2 and of “M Long” can be programmed in the menu (F1Shrt, F1Long, F2Shrt, F2Long, M Long): the values below are those in the documentation. An UP / DOWN arrow is called LEFT / RIGHT on the UV-K1, depending on the SetNav setting (hidden menu 76 / 77)."),
          Sp(3)]
    s += [H("Keypad"), Tab([
        ["Key", "Fusion (F4HWN): long press, then F +", "Falcon: long press, then F +"],
        ["1 BAND", "Long: same as F +. F +: changes band 1 to 7; in memory mode, copies the channel to the VFO", "Long: copies the displayed channel to frequency mode, with its settings. F +: priority channel PRICH1 (or removes it)"],
        ["2 A/B", "F +: switches the main VFO (top / bottom)", "Long: changes VFO A/B (DUAL, FULL WATCH, ML WATCH). F +: priority channel PRICH2"],
        ["3 VFO/MR", "F +: switches frequency / memory", "Long: switches frequency / memory. F +: priority channel PRICH3"],
        ["4 FC", "F +: frequency and CTCSS copy; save with M", "Long: changes the step (saved in the channel in memory mode). F +: priority channel PRICH4"],
        ["5 NOAA", "Long: in memory mode, cycles the scan list (OFF, 1 to 24, ALL); in frequency mode, scan range. F +: spectrum analyzer", "Long: wide / narrow bandwidth (narrow FM follows SetNFM). F +: apps menu"],
        ["6 H/M/L", "F +: channel power", "Long: power (LOW 1 to 5, MID, HIGH). F +: Sentinel (LIST / BAND / RANGE)"],
        ["7 VOX", "Long: VOX on/off. F +: Labs: app launcher", "Long: Falcon stealth mode. F +: LIST spectrum"],
        ["8 R", "Long: reverse (TX on the RX frequency). F +: manual backlight on/off", "Long: squelch 1 to 9. F +: BAND spectrum"],
        ["9 Call", "Long: call channel. F +: ends manual backlight", "Long: backlight. F +: RANGE spectrum"],
        ["0 FM", "F +: FM broadcast radio", "Long: FM, AM, USB modulation. F +: FM broadcast radio"],
        ["* SCAN", "Short: DTMF input. Long: channel or frequency scanner. F +: DCS / CTCSS scanner", "Long: scans the channel's list, with the Monitor frequencies (or the range between A and B in frequency mode). F +: fast scan (FastScan) of all memories, or from the VFO frequency"],
    ], [0.95, 3.6, 3.45])]
    s += [H("Control keys"), Tab([
        ["Key", "Fusion", "Falcon (extra)"],
        ["MENU (M)", "Short: menu. Long: “M Long” action; while scanning, excludes the channel. While scanning, keeps the last channel found", "Long: “M Long” action (default: flashlight). F + MENU: creates a channel in frequency mode; on a channel: EDIT / NEW / DEL CH; on 4067 to 4096: band actions"],
        ["EXIT", "Short: quit, delete a digit. Long: clears the input, quits DTMF, monitor and ScnRng", "Short: deletes the last digit. Long: new frequency input. F + EXIT (memory channel): adds or removes its frequency from the Monitor group (50 max.)"],
        ["UP / DOWN", "Menus and lists. F +: squelch", "F + left / right: squelch threshold in dBm (SQLSCN)"],
        ["F #", "Short: activates F +. Long: locks the keypad (SetLck chooses what is locked)", "Same"],
        ["PTT", "Transmits (SetPTT mode: CLASSIC or ONEPUSH). PTT + SK2: 1750 Hz tone. PTT + key: DTMF", "SK1 / SK2: PTT 2 (transmits on the unselected VFO)"],
        ["SK1 / SK2", "F1Shrt, F1Long, F2Shrt, F2Long programmable. F + SK1 / SK2: changes the step. F + long press: chooses the action", "Same + RXMOD, ScanLst Up / Dw, HISTORY, VOX, PTT 2, VFO A/B. Default: F1 short ScanLst Up, F1 long MONITOR, F2 short ScanLst Dw, F2 long RXMOD"],
    ], [1, 3.6, 3.4]), Sp(2),
        P("SetLck: KEYS locks the keypad; KEYS + ACTIONS also locks the side shortcuts and M Long; KEYS + PTT locks transmitting; KEYS + ACTIONS + PTT locks everything.", st_cap)]
    s += [H("In the spectrum and Sentinel (Falcon)"), Tab([
        ["Key", "Action"],
        ["1 / SK2", "Skips the current reception / blacklists the frequency"],
        ["2 · 3", "Backlight · normal / fast speed"],
        ["5 · 6 · 7", "Detailed frequency screen · LIST / BAND / RANGE · saves the settings"],
        ["9 · 0", "History (200 detections) · session modulation"],
        ["* / F", "Spectrum: squelch threshold in dBm up or down; Sentinel: relative squelch"],
        ["SK1", "NORMAL, FREQ LOCK, MONITOR"],
        ["Left / right", "Previous / next list or band; in RANGE, shifts the range by its width"],
        ["PTT · EXIT", "Transmits according to the PTT option (CHANNEL or LAST RX) · back to the VFO"],
        ["MENU · long MENU", "List or band selection · settings page"],
    ], [1.6, 6.4])]
    s += [H("Sonic V75: different keys"), Tab([
        ["Main screen (L = long press)", "Action"],
        ["L0 · L1 · L2", "MR: copies the channel to the VFO · tighter squelch · bandwidth"],
        ["L3 · L4 · L5", "AM / FM / USB modulation · power L / M / H · step"],
        ["L6 · L7", "Switches MR / VFO · MR: channel's list number"],
        ["L8 · L9", "Flashlight indication on receive · constant backlight"],
        ["F2", "MR: deletes the channel; VFO: keeps the frequency"],
        ["F6 · F7 · F8", "Spectrum by range (RANGE) · by lists · by bands"],
        ["F0", "FM broadcast radio"],
    ], [2.6, 5.4]), Sp(3), Tab([
        ["In the spectrum / ULTRA WATCH", "Action"],
        ["1 · 2 · 3", "Skips the frequency · backlight · fast or slow scan"],
        ["4 · 5 · 6", "Scanned lists or bands · options menu (values with 1 and 3) · changes mode lists / bands / range"],
        ["7 · 8 · 9", "Saves the settings · raw or smoothed spectrum and ULTRA WATCH · modulation"],
        ["0", "History (200 entries)"],
        ["* · #", "DYNSQL threshold up or down; long press: DYNSQL off"],
        ["SK1 · SK2", "Locks the frequency (FL), then monitor · blacklist (# in the history)"],
        ["MENU", "Low-level registers: LNA, PGA, MIX... (navigate with 2 and 8)"],
        ["In the history", "1: scans the history · 2: saves to a free channel · 3: deletes · 5: menu · 6: close call · 8: saves to flash"],
    ], [2.6, 5.4]), Sp(2),
        P("Sonic: full reset by powering on with PTT + SK2 held (warning screen, hold for 4 seconds). Red LED when transmitting, green when receiving, flashing yellow during a scan or a close call.", st_cap)]
    s += [H("Labs: apps (F + 7)"), Tab([
        ["App", "Main keys"],
        ["Sig Finder (sheet 36)", "1: FOLLOW / SWEEP · 2: audio mode · 3: attenuation · 4: auto attenuation · 5: decay speed · M: reset · hold F: lock · EXIT: quit"],
        ["ATIS RX (sheet 16)", "UP / LEFT and DOWN / RIGHT: newer / older station · 1: speaker · 2: clear · EXIT: quit"],
    ], [1.8, 6.2])]
    s += [H("NR7Y CW (Apex?): CW keys"), Tab([
        ["Key (long press)", "Action"],
        ["0 FM", "FM, AM, USB, CW modulation (squelch opens in USB and CW)"],
        ["4 FC", "CW filter width (on K1: F then long 4)"],
        ["5 NOAA", "CW practice oscillator (VFO in CW; on K1: F then long 5)"],
        ["7 VOX", "CW break-in"],
        ["8 R", "Cross-mode SSB: transmit offset by the tone (CWfreq)"],
    ], [2, 6])]
    s += [Sp(3), Note("To be completed.",
                      "GOGUFW: shortcuts on sheet K14. Fusion: the detailed spectrum keys are not included here. Labs keys depend on the version of the installed app. Sources: F4HWN wiki (Button functions), Falcon user guide (to be checked on 3.0), Sonic V72 manual, NR7Y CW documentation.")]
    return s
