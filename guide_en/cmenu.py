# -*- coding: utf-8 -*-
"""Sheet K10: the radio menu (Fusion F4HWN), all settings by category.
Based on the F4HWN manual (Menu page, v6) and the menu list of the v7 branch (ui/menu_list.def, ui/menu.c)."""
from lib import *
from reportlab.platypus import CondPageBreak

W4 = [1.25, 2.9, 2.15, 1.7]


def cat(title, rows):
    return [CondPageBreak(35 * mm), H(title), Tab([["Menu", "Purpose", "Values", "For listening"]] + rows, W4)]


def story():
    s = []
    s += Fiche("k10", 9, "K10", "The radio menu: all settings",
               "Fusion (F4HWN) and its editions: each setting, its values and the suggested setting for listening",
               "F4HWN manual + v7 branch")
    s += [Note("Opening and browsing the menu.",
               "<b>M</b> opens the menu on the list of <b>categories</b> (Channels, Scan, Keys, Power, Display, Timers, Audio, Radio, DTMF, then All). "
               "UP / DOWN selects (LEFT / RIGHT on the UV-K1 depending on SetNav), <b>M</b> opens the category then the setting, <b>M</b> confirms, <b>EXIT</b> goes back. "
               "The <b>All</b> category keeps the original numbered order: on the categories screen, typing a setting's number takes you straight to it. "
               "Labs, FieldOps, Transfer, GOGUFW and Apex use this menu and add their own settings (sheets K11, K14 and K15). Sonic and Falcon have a menu of their own (sheets K13 and K12).")]
    s += [P("The “For listening” column gives a starting point, not a rule. Settings marked <b>v7</b> belong to the upcoming version (public branch of the repository, 3 November 2026).", st_cap)]

    s += cat("Channels: the current channel or VFO", [
        ["Step", "Frequency step (UP / DOWN move by this step)", "0.01 to 500 kHz", "12.5 (PMR, marine) · 25 or 8.33 (aviation) · 9 or 10 (MW)"],
        ["Power", "Transmit power", "USER, LOW 1 to 5, MID, HIGH", "no effect when listening"],
        ["SetPwr", "Value of the USER power", "&lt; 20 mW to 5 W", "—"],
        ["RxDCS / RxCTCS", "DCS code or CTCSS sub-tone needed to open the squelch; * SCAN in this menu searches for the received code", "OFF or a code", "OFF to hear everything (sheet 8)"],
        ["TxDCS / TxCTCS", "Code or sub-tone sent when transmitting", "OFF or a code", "—"],
        ["TxODir / TxOffs", "Direction and value of the transmit offset (repeaters)", "OFF, +, − · MHz", "—"],
        ["W/N · SetNFM", "Bandwidth · how narrow narrow FM is", "WIDE / NARROW · NARROW / NARROWER", "NARROW for PMR and ham; WIDE for broadcast FM"],
        ["BusyCL", "Blocks transmitting when the channel is busy", "OFF / ON", "—"],
        ["Compnd", "Compander (compression on transmit, expansion on receive); both radios must use it", "OFF, TX, RX, TX/RX", "OFF, unless the other station uses it"],
        ["Mode", "Demodulation", "FM, AM, USB (AM and USB: receive only)", "AM for aviation, USB for SSB"],
        ["TXLock", "Allows or blocks transmitting on this channel (outside the F Lock plan)", "OFF / ON", "ON on receive-only channels"],
        ["PTT ID", "Sends the DTMF code at the start or end of transmitting", "OFF, UP CODE, DOWN CODE, UP+DOWN, APOLLO QUINDAR", "—"],
        ["ChList", "Scan list of the memory channel", "OFF, 1 to 24, ALL", "put each topic in its own list"],
        ["ChSave / ChDele / ChName", "Save, delete, name a memory channel", "1 to 1024 · 10 characters", "—"],
        ["SetCfg", "Configuration bank used by the firmware (multiboot)", "CFG M, 1 to 4", "sheet K02"],
    ])
    s += cat("Scan: scanning", [
        ["ScList", "Lists scanned in memory mode", "01 to 24, ALL, MIX (several lists)", "one list per use (aviation, marine…)"],
        ["ScPri · PriCh1 / PriCh2", "Priority channels checked during the scan", "OFF / ON · a channel", "the channel you must not miss"],
        ["ScnRev", "Resume after a signal", "CARRIER (0.25 to 20 s after the end), STOP, TIMEOUT (5 s to 2 min)", "CARRIER 2 to 3 s"],
        ["SetScn", "Scan engine", "NORMAL / FAST", "FAST to scan quickly, NORMAL if signals are missed"],
    ])
    s += cat("Keys: keys and locking", [
        ["F1Shrt, F1Long, F2Shrt, F2Long, M Long", "Action of the side keys (short, long) and of M long", "list of actions (MONITOR, SCAN, flashlight, spectrum…)", "MONITOR on a key: opens the squelch"],
        ["KeyLck · SetLck", "Automatic lock · what gets locked", "OFF, 15 s to 10 min · KEYS, + ACTIONS, + PTT", "KEYS + PTT for a listening radio"],
        ["SetKey", "Key that starts RescueOps at power-on (FieldOps)", "MENU, UP, DOWN, EXIT…", "—"],
        ["SetPTT", "PTT behavior", "CLASSIC (hold) / ONEPUSH (press, press)", "—"],
        ["1 Call", "Call channel recalled by 9 Call", "a channel", "your favorite listening frequency"],
    ])
    s += cat("Power and Timers: energy and timers", [
        ["BatSav", "Battery saver (sleep / listen ratio)", "OFF, 1:1 to 1:5", "1:2 or 1:3 for long standby; OFF for short signals"],
        ["BatTxt", "Battery indication in addition to the icon", "NONE, VOLTAGE, PERCENT", "VOLTAGE"],
        ["SetOff", "Deep sleep after inactivity", "OFF, 1 min to 2 h", "OFF during a radio watch"],
        ["SetSav", "Screen saver", "OFF, LOGO, LOGO+, MATRIX", "—"],
        ["TxTOut · SetTOT", "Maximum transmit time · end alert", "seconds · OFF, SOUND, VISUAL, ALL", "—"],
        ["SetEOT", "End-of-transmission alert", "OFF, SOUND, VISUAL, ALL", "—"],
        ["SetTmr", "Shows the RX and TX timers", "OFF / ON", "ON to note how long a message lasts"],
    ])
    s += cat("Display: the screen", [
        ["ChDisp", "How channels are shown", "FREQ, CHANNEL NUMBER, NAME, NAME + FREQ", "NAME + FREQ"],
        ["POnMsg", "Start-up screen", "ALL, SOUND, FULL, MESSAGE, VOLTAGE, LOGO, NONE", "—"],
        ["BLTime · BLMin · BLMax", "Backlight duration and brightness", "OFF to always · 0 to 10", "low BLMin for night and battery"],
        ["BLTxRx", "Backlight on transmit or receive", "OFF, TX, RX, TX/RX", "RX: the screen lights up when someone talks"],
        ["SetCtr · SetInv", "Contrast · inverted screen", "value · OFF / ON", "SetInv ON at night"],
        ["SetMet · SetGUI", "Style of the S-meter · of the interface", "TINY / CLASSIC", "—"],
        ["SetFnt (v7)", "Font of the interface and digits", "12 combinations (NORMAL, CAPS, BLOCK × TERMINUS, ALT, 7 SEGMENT, ORIGINAL)", "to taste; a preview is shown"],
        ["SysInf", "System information in pages: firmware, build, battery, memory, QR codes", "read only", "check the version and the slot"],
    ])
    s += cat("Audio and Radio: sound and reception", [
        ["Sql", "Squelch level", "0 (open) to 9", "2 to 4; 0 for very weak signals"],
        ["Mic · MicBar", "Mic gain · level bar when transmitting", "levels · OFF / ON", "—"],
        ["Beep", "Key beep", "OFF / ON", "OFF for discreet listening"],
        ["SetVol", "Receive audio gain", "OFF, 1 to 63", "raise it if the speaker is weak"],
        ["SetRxA", "Receive audio profile (depends on the modulation)", "FM: FLAT, CLEAN, MID, BOOST, MAX · AM: SHARP, STOCK, OPEN", "AM: OPEN for aviation, SHARP if it whistles"],
        ["SetRxG (v7)", "Noise gate on the receive audio", "OFF / ON (forced ON if the RX compander is active: COMPND badge)", "ON to cut the hiss between two messages"],
        ["STE · RP STE", "Removes the noise at the end of a transmission (direct · repeater)", "OFF / ON · OFF, 1 to 10 × 100 ms", "ON"],
        ["Roger", "End-of-transmission beep", "OFF, ROGER, MDC", "—"],
        ["VOX", "Voice-activated transmit", "OFF, levels", "OFF"],
        ["RxMode", "Use of the upper and lower VFOs", "MAIN ONLY, DUAL RX RESPOND, CROSS BAND, MAIN TX DUAL RX, FULL RX RESPOND, MAIN TX FULL RX", "DUAL to watch two frequencies"],
    ])
    s += cat("DTMF: keypad codes", [
        ["UPCode · DWCode", "DTMF code at the start · end of transmitting", "up to 16 characters", "—"],
        ["D ST", "Hear your own DTMF tones", "OFF / ON", "—"],
        ["D Prel", "Preload time before the DTMF", "× 10 ms", "—"],
        ["D Live", "Shows received DTMF codes in the middle of the screen", "OFF / ON", "ON to read the codes you hear (sheet 8)"],
    ])

    s += [CondPageBreak(60 * mm), H("Hidden menu (Service)")]
    s += [Note("Warning.",
               "It opens by holding <b>PTT + side key 1</b> at power-on, then shows up in the <b>Service</b> category and at the end of All. "
               "<b>F Lock</b> sets the bands where transmitting is allowed: only transmit within your licence (sheet R01). <b>Reset ALL</b> also erases all channels: back up first (sheet 7).")]
    s += [Tab([["Menu", "Purpose", "Values", "Advice"],
               ["F Lock", "Transmit band plan", "DEFAULT+, FCC HAM, CA HAM, CE HAM, GB HAM, PMR 446, GMRS FRS MURS, DISABLE ALL, UNLOCK ALL…", "CE HAM (144-146, 430-440) in Europe"],
               ["350 En", "Reception of the 350 MHz band", "OFF / ON", "—"],
               ["BatCal · BatTyp", "Voltage calibration · battery type (for the %)", "value · 1600, 2200, 3500 mAh K5; 1400, 2500 mAh K1", "compare with a multimeter"],
               ["SetNav", "Navigation direction", "LEFT / RIGHT (UV-K1) or UP / DOWN (UV-K5)", "depends on your radio"],
               ["Reset", "Reset", "VFO (channels only) or ALL (everything)", "back up first"]], W4)]
    s += [Sp(2), P("Sources: F4HWN manual in French (“Menu” page, armel.github.io/manual) and menu list of the feature_update_v7 branch of the repository github.com/armel/uv-k1-k5v3-firmware-custom (3 November 2026). "
                   "Some settings only exist in some editions or versions: if one is missing on your radio, that is normal.", st_cap)]
    return s
