# -*- coding: utf-8 -*-
"""Manuals M01 (Sonic) and M02 (GOGUFW)."""
from cman_base import *
from cman_base import CH, TRAD, head, keys


def m01():
    s = Fiche("m01", CH, "M01", "Sonic manual (Robby69400)",
              "Original manual of the Sonic firmware: keys, spectrum, Ultra Watch, Close Call, menus, CHIRP",
              "manual V72")
    s += head([
        ["Firmware", "Sonic, by Robby69400: a fork of the F4HWN firmware, with code from NTOIVOLA, EGZUMER and DUAL TACHYON. Guide sheet: K13."],
        ["Manual", "“Sonic Firmware manual V72” (file Sonic Manual V72.docx in the DOWNLOAD_HERE folder). Firmware available at the time of writing: V73."],
        ["Repository", "github.com/Robby69400/Sonic · Telegram t.me/SonicFw · YouTube @robby_69400"],
        ["Licence", "Apache 2.0 (project repository). The author thanks the “Sonic Team”: Zylka, Kolyan, Toni, Yves, François and Adam."],
    ])

    s += [H("Key symbols")]
    s += [keys([["1", "short press"], ["L1", "long press"], ["F1", "press after the F key"]])]
    s += [Sp(3), H("Main screen: MR (channels) and VFO (frequency)")]
    s += [Img("man_sonic_touches.png", width=FW * 0.8, max_h=62 * mm,
              caption="Main screen and the role of keys 1 to 5 (image from the original manual).")]
    s += [keys([
        ["L0", "(MR) Copy the channel frequency to the VFO."],
        ["L1", "Raise the squelch level."],
        ["L2", "(MR and VFO) Change the bandwidth."],
        ["L3", "Change the modulation AM / FM / USB."],
        ["L4", "(MR and VFO) Change the power (L / M / H)."],
        ["L5", "(MR and VFO) Change the step."],
        ["L6", "Switch between MR mode and VFO mode."],
        ["L7", "(MR) Change the channel's list number."],
        ["L8", "(MR and VFO) Turn on or off the flashlight blinking when a signal is received."],
        ["L9", "(MR and VFO) Turn on or off the permanent backlight."],
        ["F2", "(MR) Delete the channel. (VFO) Keep the frequency."],
        ["F6", "Spectrum analyzer in range mode (scanrange)."],
        ["F7", "Spectrum analyzer in scan list mode (scanlist)."],
        ["F8", "Spectrum analyzer by bands."],
        ["F9", "Start Close Call."],
        ["F0", "FM radio (broadcast)."],
        ["SK1, SK2", "Side keys, programmable."],
        ["Arrows", "Navigation keys."],
        ["MA", "Menu."],
        ["EXIT", "Exit."],
        ["#F", "Function key “F”."],
    ])]

    s += [CondPageBreak(60 * mm), H("How the spectrum modes work")]
    s += [P("In this mode, the scan speed is about 300 channels per second. The scan is interleaved: the minimum step is 25 kHz, "
            "and the spectrum is swept with different start frequencies to cover all frequencies. For example 125.100, 125.125… "
            "then 125.10833, 125.13333… then 125.11666, 125.13666… This improves detection.")]
    s += [P("The different spectrum types are called with the shortcut keys:")]
    s += Bul([
        "<b>F6 – Range</b>: start and end frequencies and step set in menu [5]. Scans between two chosen frequencies, with the given step.",
        "<b>F7 – Scan lists</b>: scans the frequencies of the scan lists, defined in VFO or in CHIRP. 50 lists are available, each with its own name.",
        "<b>F8 – Bands</b>: scans the ranges defined in the bands, set in CHIRP or in the channels.",
    ])
    s += [Sp(2), keys([
        ["1", "Skip the frequency during the scan."],
        ["2", "Turn the backlight on or off: when on, it follows BLTime from the main menu to stay lit and lights up on reception and on key presses; when off, it stays dark until you press 2 again in the spectrum screen."],
        ["3", "Fast or slow scan; the speed in channels per second shows on the bottom line."],
        ["4", "List of the scanned lists or bands. In range mode: enter the START and STOP frequencies."],
        ["5", "Options menu. Navigate with the arrows, change values with keys 1 and 3."],
        ["6", "Change the analyzer mode: scan lists, bands, range. In range mode, enter the START and STOP frequencies."],
        ["7", "Save the settings. Save after setting up and choosing the lists: the options will apply once enabled."],
        ["8", "Change the display: RAW or Smooth spectrum, and ULTRA WATCH."],
        ["9", "Change the modulation AM / FM / USB."],
        ["0", "Switch to history mode: shows received frequencies, channels, code and duration in seconds."],
        ["* and #", "Set the DYNSQL level: threshold of RSSI peaks to catch an instant peak. For weak and fuzzy signals, raise it or turn it off."],
        ["L* and L#", "DYNSQL off: the history fills up, but the scan does not stop."],
        ["SK1", "Frequency lock (FL), then Monitor, then back to normal mode. FL locks the frequency and opens audio on reception; Monitor keeps the frequency locked and the audio open."],
        ["SK2", "Blacklist a frequency; it shows in the history with a #."],
    ])]
    s += [Sp(2), Img("man_sonic_spectre.png", width=FW, max_h=52 * mm, caption="Smoothed spectrum (Smooth) on the left and raw spectrum (Raw) on the right.")]

    s += [CondPageBreak(50 * mm), H("ULTRA WATCH mode")]
    s += [P("In this mode, the scan speed is about 600 channels per second (about 300 in spectrum). The keys are the same as in spectrum.")]
    s += [Img("man_sonic_uw.png", width=FW, max_h=52 * mm, caption="Ultra Watch in scan list mode (left) and in band mode (right).")]
    s += [Tab([
        ["Mode", "What the screen shows"],
        ["UW in scan lists", "The frequency in large type; the DCS and CTCSS codes sent or received in small type. RX shows the last channel received, RX> during reception. "
         "In PTT Channel mode, TX shows the chosen channel, changed with the arrows within the selected scan lists. In PTT LastRx mode, TX shows the last channel received, ready to transmit. "
         "TX+ or TX− when an offset is used; TX> while transmitting with the PTT."],
        ["UW in bands", "The frequency in large type; the DCS and CTCSS codes in small type. Bx shows the current band. On reception, RX> is shown with an S-meter below it. "
         "TX shows the last frequency received, ready to transmit. In band mode, no channel settings are used."],
    ], [2.0, 6.0])]

    s += [CondPageBreak(50 * mm), H("Experimental CLOSE CALL mode")]
    s += [keys([
        ["F + 9", "Start the Close Call application."],
        ["MENU", "Open the frequency band selection."],
        ["UP", "Raise the squelch threshold (ignore weaker signals)."],
        ["DOWN", "Lower the squelch threshold (accept weaker signals)."],
        ["1", "Open the history (newest first)."],
        ["9", "Clear the temporary block list."],
        ["SIDE2", "BLOCK: never stop again on the displayed or locked frequency during this session, then resume scanning."],
        ["F", "Cycle the backlight: full, half, off, full."],
        ["*", "Go straight back to the live scan and clear the review view."],
    ])]

    s += [CondPageBreak(50 * mm), H("History keys")]
    s += [P("This mode lists received signals with a time counter. Up to 200 entries are kept.")]
    s += [keys([
        ["Arrows", "Previous or next entry; the frequency of the chosen entry is locked automatically."],
        ["1", "Scan the history entries."],
        ["2", "Save the frequency to a free channel (the first empty one found)."],
        ["3", "Delete the entry."],
        ["5", "History menu: Clear history, Clear blacklist (deletes all blacklisted entries), Clear non blacklist (deletes entries not in the blacklist), "
              "Save history, Save hist to ch (saves all entries to free channels; tip: avoids gaps)."],
        ["8", "Save the history to flash memory."],
        ["EXIT", "Back to UW or SPECTRUM."],
    ])]
    s += [Sp(3), H("Band selection keys")]
    s += [keys([
        ["Arrows", "Previous or next item."],
        ["1, 3", "Choose a preset."],
        ["4", "Enable or disable a band."],
        ["5", "Enable one band and disable all the others."],
        ["7", "Save the current preset."],
        ["MENU", "Enable the chosen item and start the scan."],
        ["EXIT", "Back to SCAN or SPECTRUM."],
    ])]
    s += [Sp(3), H("Scan list selection keys")]
    s += [keys([
        ["Arrows", "Previous or next item."],
        ["4", "Enable or disable a scan list."],
        ["5", "Enable one scan list and disable all the others."],
        ["MENU", "Enable the chosen item and start the scan."],
        ["EXIT", "Back to SCAN or SPECTRUM."],
    ])]
    s += [Sp(3), H("LED behavior")]
    s += [Tab([
        ["Color", "Meaning"],
        ["Red", "transmitting"],
        ["Green", "receiving"],
        ["Yellow, blinks every 5 s", "scanning (UW or spectrum)"],
        ["Yellow, blinks every second", "Close Call"],
        ["Blue (in addition)", "USB cable connected"],
    ], [3.0, 5.0])]

    s += [CondPageBreak(60 * mm), H("Spectrum analyzer parameters")]
    s += [Tab([
        ["Parameter", "Role"],
        ["PTT", "What to do when PTT is pressed: LAST VFO, NINJA, LAST RECEIVED or AUTO ROGER. NINJA picks a random frequency from the current scan list. "
                "AUTO ROGER: choose your Roger in the VFO menu, choose a frequency or channel in VFO, then in the spectrum choose “ptt auto Roger” in the menu: the radio sends a Roger beep at the chosen interval."],
        ["SPECTRUMDELAY", "Pause after a signal is detected (in ms); 0 = scan resumes at once."],
        ["MAXLISTENTIME", "Maximum time listening to a signal (in seconds); then the scan goes on."],
        ["STEP", "Scan step (in kHz): 0.01; 0.05; 0.1; 0.5; 1.0; 2.0; 5.0; 6.25; 10.0; 12.5; 20.0; 25.0; 50.0; 100.0."],
        ["LISTENBW", "Bandwidth: Wide (25 kHz), Narrow (12.5 kHz), AIR (8.33 kHz)."],
        ["MODULATION", "Modulation type: FM, AM, USB."],
        ["POWERSAVE", "Power saving: Off, 200 ms, 500 ms, 1 s, 2 s, 5 s."],
        ["KEY UNLOCKED", "Delay before the keypad locks."],
        ["NOIS LVL OFF", "Noise level that cuts reception (above it, the signal is counted)."],
        ["POPUPS", "How long pop-up windows are shown (in ms); 0 = off."],
        ["RECORD TRIG", "Extra threshold for recording to the history: the higher it is, the stronger the signal must be to be recorded."],
        ["SOUND BOOST", "Amplifies the sound, boosts the bass."],
        ["AM AUDIO", "Choice between STOCK, OPEN and SHARP."],
        ["MONITOR SL", "Adds the priority list “MON” to all scan lists."],
        ["SPECTRUM", "SMOOTH or RAW."],
        ["RESET DEFAULT", "Resets all spectrum parameters to factory settings."],
    ], [2.2, 5.8])]

    s += [CondPageBreak(60 * mm), H("Fine tuning in spectrum mode (MENU key)")]
    s += [P("Navigate the low-level register menu with keys 2 and 8; change values with the arrows.")]
    s += [Tab([
        ["Setting", "Role"],
        ["LNAS", "Low-noise amplifier (LNA): amplification stages before the mixer."],
        ["LNA", "Gain of the first LNA stage: higher = stronger signal but more interference."],
        ["PGA", "Programmable gain amplifier (after the LNA): balance between sensitivity and distortion."],
        ["MIX", "Mixer gain: higher = better dynamic range but more noise."],
        ["XTAL F MODE SELECT", "Crystal filter mode: filter (reduces noise, but can distort)."],
        ["OFF AF RX DE-EMP", "Turns off de-emphasis on reception."],
        ["GAIN AFTER FM DEMOD", "Sets the receive volume."],
        ["RF TX DEVIATION", "FM deviation on transmit: affects the width of the transmitted signal (higher = louder)."],
        ["COMPRESS AF TX RATIO", "Compression ratio of the transmit audio (reduces dynamic range)."],
        ["COMPRESS AF TX 0 DB", "0 dB compression level on transmit: the point where compression starts."],
        ["COMPRESS AF TX NOISE", "Noise reduction in quiet passages."],
        ["MIC AGC DISABLE", "Turns off the microphone automatic gain control."],
        ["AFC RANGE SELECT", "Range of the automatic frequency control (AFC)."],
        ["AFC DISABLE", "Turns off the AFC."],
        ["AFC SPEED", "AFC speed."],
    ], [2.6, 5.4])]

    s += [CondPageBreak(40 * mm), H("FM radio (broadcast)")]
    s += [P("The firmware has a simplified FM radio. The arrows automatically search for the nearest available station; the * key switches between automatic and manual search.")]
    s += Bul([
        "Keys 1 to 9: select the matching memory.",
        "Long press on 1 to 9: save the frequency to that memory.",
        "Key 0: turn on or off listening to the VFO frequency (RX MON shown or removed).",
        "Menu key: show the name or the memory.",
        "Radio frequencies can be given a name with CHIRP (see below).",
    ])

    s += [CondPageBreak(60 * mm), H("Main menu")]
    s += [P("<b>There is no hidden menu in this firmware.</b>")]
    s += [Tab([
        ["Menu", "Role"],
        ["Step", "Frequency step (in kHz)."],
        ["SQL", "Squelch level, from 0 (always open) to 9 (very strict). Set for both bands (A and B)."],
        ["Mode", "Demodulation mode: FM by default; AM and USB are for listening only."],
        ["RxDCS", "Digital coded squelch (DCS): the squelch opens only when this code is received. FM only."],
        ["RxCTCS", "Analog sub-tone (CTCSS) on receive: the squelch opens only when this sub-tone is received. FM only."],
        ["TxDCS", "DCS code sent: the radio transmits this code. FM only."],
        ["TxCTCS", "CTCSS sub-tone sent: the radio transmits this sub-tone. FM only."],
        ["TxOffs", "Transmit offset value in MHz (transmit and receive on different frequencies)."],
        ["TxODir", "Direction (+ or −) of the transmit offset."],
        ["W/N", "Bandwidth: WIDE (25 kHz) or NARROW (12.5 kHz)."],
        ["SetNFM", "Sets narrow FM to Narrow or Narrower."],
        ["Scramb", "Scrambler type."],
        ["Compnd", "Compander: soft audio filter for clearer sound; improves the signal-to-noise ratio. Must be on in both radios."],
        ["Roger", "Turns on or off the end-of-transmission beep (roger beep)."],
        ["STE", "Squelch tail elimination: when PTT is released, a short 55 Hz tone tells the other radios to mute."],
        ["RP STE", "Repeater squelch tail elimination."],
        ["ChList", "Scan list of the current channel."],
        ["ChSave", "Saves the frequency to the chosen memory."],
        ["ChDele", "Deletes a memory."],
        ["ChName", "Name of the memory channel."],
        ["F1Shrt / F1Long", "Function of side key F1, short press / long press."],
        ["F2Shrt / F2Long", "Function of side key F2, short press / long press."],
        ["M Long", "Function of a long press on the M key."],
        ["KeyLck", "Automatic keypad lock after a delay."],
        ["TxOut", "Maximum transmit time with the PTT (in seconds): protects against a stuck PTT."],
        ["BatSav", "Battery saving: OFF, 1:1, 1:2, 1:4, 1:8."],
        ["Mic", "Microphone sensitivity."],
        ["POnMsg", "Power-on message, on or off."],
        ["BLTime", "Backlight duration after a key press."],
        ["BLMin / BLMax", "Minimum / maximum backlight brightness (in %)."],
        ["BLTxRx", "Backlight on transmit / receive: OFF, TX, RX, TX+RX."],
        ["SetInv", "Inverts the screen colors."],
        ["BtnInv", "Swaps the direction of the UP and DOWN keys."],
        ["SetLck", "Keypad lock type, with or without the PTT."],
        ["BatTxt", "Battery display: %, V or nothing."],
        ["SetTmr", "Shows the RX / TX timers on screen."],
        ["SetRXA", "Choice of AM or FM filtering."],
        ["F Lock", "Frequency lock: allowed or forbidden bands."],
        ["BatCal", "Battery calibration."],
        ["BatTyp", "Battery type (Li-ion, NiMH…) and capacity."],
        ["Reset", "Reset keeping the channels (NOCH) or full reset, channels included (ALL)."],
    ], [1.9, 6.1])]

    s += [CondPageBreak(50 * mm), H("Installation")]
    s += Bul([
        "The <b>RS232</b> version uses the Kenwood cable; the <b>USB</b> version uses a USB-C cable.",
        "Use the same procedure as for F4HWN (sheet K03).",
        "If needed, do a full reset: hold PTT and side key 2 (Fn2) while turning the radio on. A warning appears: hold the keys for 4 seconds before the reset.",
        "If installation fails, first install the N7SIX firmware to reset the memory.",
    ])
    s += [H("CHIRP driver")]
    s += [P("The Chirp_Sonic.py driver is in DOWNLOAD_HERE (one version for 1024 channels and one for 4096). It also lets you customize the 50 bands: start frequency, "
            "offset as end frequency, step and modulation. Scan lists can be given a name in the CHIRP settings.")]
    s += Bul([
        "Channels 975 to 1024 hold the custom band settings for Sonic 1K; channels 4047 to 4096 for Sonic 4K.",
        "For each band: band name, start and end frequencies (through the offset), modulation and step.",
        "Watch list (Scanlist Monitor): choose up to 20 channels to watch, anywhere among the channels.",
        "FM station names: enter the channel frequencies in the first section, then the frequencies and names in the second.",
    ])
    s += [Sp(2), Img("man_sonic_chirp.png", width=FW, max_h=82 * mm, caption="CHIRP: scan list names (left) and FM station names (right).")]
    s += [CondPageBreak(40 * mm), H("Flash memory layout")]
    s += Bul([
        "Sonic 1K uses its own slot, or the one chosen with the SetCfg option, for its settings. Sonic 4K uses a fixed area for its channels: several installed Sonic 4K share the same area.",
        "When you first install Sonic, a RESET ALL with PTT + SK2 at power-on is recommended.",
        "The LOGO and CALIBRATION cannot be reached in Sonic from UV Studio: use F4HWN to manage them.",
        "The RESET function is not available in UV Studio.",
        "Overlay applications are not available in Sonic.",
    ])
    return s


# ============================================================================ M02 GOGUFW
def m02():
    s = Fiche("m02", CH, "M02", "GOGUFW manual (Gogu-Qs)",
              "Original manual of the GOGUFW firmware: Messenger, HEARD, Range Check, RF Log Lite, CALLTX, FM, multiboot",
              "README 3.6.0")
    s += head([
        ["Firmware", "GOGUFW 3.6.0, by Gogu-Qs, for Quansheng UV-K1 / UV-K5 V3, based on F4HWN 6.3.0 with part of the F4HWN 7.0 services and fixes. Guide sheet: K14."],
        ["Manual", "Repository README (version 3.6.0, read on 5 November 2026) and CHANGELOG release notes. The repository counters (views, downloads, stars) are not included."],
        ["Repository", "github.com/Gogu-Qs/GOGUFW-UV-K1-Messenger · full history: CHANGELOG.md"],
        ["Licence", "Apache 2.0 for the firmware; third-party components keep their own licence (Arm CMSIS and CherryUSB: Apache 2.0; printf by mpaland: MIT)."],
    ])
    s += [P("GOGUFW is a custom firmware for the Quansheng UV-K1 / UV-K5 V3, based on <b>F4HWN 6.3.0</b>, with part of the F4HWN 7.0 services and fixes. It keeps the radio features of F4HWN and adds built-in radio-to-radio messaging (Messenger), "
            "a HEARD list, a multi-radio range check (Range Check), CALLTX melodies, RF Log Lite, named FM memories and a multiboot environment.")]
    s += [H("The firmware at a glance"), Tab([
        ["Item", "Project status"],
        ["Stable version", "GOGUFW 3.6.0"],
        ["Base", "F4HWN 6.3.0 + part of F4HWN 7.0"],
        ["Radios", "Quansheng UV-K1 / UV-K5 V3"],
        ["Hardware", "PY32F071 microcontroller · BK4829 radio chip"],
        ["Build preset", "Fusion · Release · ARM GNU Embedded"],
        ["Firmware image", "120,028 / 120,832 bytes · 99.33% · 804 bytes free, including the 920-byte multiboot loader image"],
        ["Stack", "4,096-byte reservation; current and peak values shown by SystemInfo.app"],
        ["GOGUFW tools", "Messenger · HEARD · Auto Check · Range Check · CALLTX · RF Log Lite · Full Watch · FM names and RSSI"],
        ["CHIRP", "matching 3.6.0 module: 1024 memories, Messenger settings, FM names and all channel rules"],
    ], [2.4, 5.6])]

    s += [CondPageBreak(60 * mm), H("Compatibility and downloads")]
    s += [P("GOGUFW is made only for the Quansheng <b>UV-K1 / UV-K5 V3</b> built around the <b>PY32F071 microcontroller and the BK4829 radio chip</b>. "
            "Do not install it on other radios with a BK4819 chip. The current release contains:")]
    s += Bul([
        "<b>GOGUFW-v3.6.0.bin</b> and <b>GOGUFW-v3.6.0-multiboot.bin</b>: normal and multiboot images;",
        "<b>Gogufw_3.6.0_chirp_module.py</b>: the matching custom CHIRP module;",
        "<b>Apps.zip</b>: the bundle with Search, FM VFO and FM Memory;",
        "<b>FMVFO.app</b> and <b>FMMemory.app</b>: the two applications required for the FM radio;",
        "<b>Search.app</b>: the matching frequency and tone search application.",
    ])
    s += [Note("Warning.",
               "GOGUFW 3.3.1 replaced the old experimental GOGUFW API levels 4 to 9 with the official F4HWN ABI 1 / API 3 layout. "
               "<b>Old GOGUFW applications built for those experimental APIs 4 to 9 do not work and are rejected on purpose.</b> "
               "GOGUFW 3.6.0 now adds the official F4HWN API 4 services; API 3 applications built for GOGUFW 3.3.1 and later stay compatible. GOGU-specific services use a separately versioned capability extension.")]
    s += [P("<b>The FM radio is not a resident screen. Install the updated FMVFO.app and FMMemory.app from this release after flashing 3.6.0; installing only one leaves mode switching incomplete. "
            "Install the Search.app from this release for F + 4 and F + *.</b>")]
    s += [P("FMVFO.app and FMMemory.app changed in 3.6.0: reinstall both. Search.app is the same as in 3.3.5: if it is already installed, you do not need to reinstall it.")]
    s += [H("What is new in 3.6.0 (from the CHANGELOG)")]
    s += Bul([
        "<b>Spectrum</b>: 16 to 2048 samples in VFO, fixed centered-window and band-edge calculation, unchanged graph height, fixed a “M---” value that stayed on screen, battery icon the same as on the radio.",
        "<b>Overlay API</b>: move to the official F4HWN API 4, which only adds services; memory selection applied safely when the application closes; GPS position “unavailable” until a real position is provided, so applications use their saved position.",
        "<b>Voice transmit from an application</b>: it goes through the same path as the radio's PTT (audio filtering, PTT-ID); leaving the application restores the squelch and power of the selected VFO.",
        "<b>SetRxG</b> (new setting, from F4HWN 7.0): BK4829 receive audio gate. The receive compander forces it on; otherwise, turning it off lets weaker modulation through, with more hiss between words. Compander settings fixed for the BK4829.",
        "<b>FM</b>: FM VFO and FM Memory move to 3.6.0-gogu (continuous status bar, keypad lock); reinstall them together.",
        "<b>Messenger</b>: a blocked AUTO CHECK is handled like a blocked SEND PING, the 650 Hz “dit, diit” alert plays at once, new small icons (Zz for power saving, envelope, AUTO CHECK link, No FSK, No Roger).",
        "<b>Memory</b>: 520 bytes of RAM saved without shrinking the stack or the application space; RF Log Lite keeps its 20 entries.",
    ])
    s += [P("Back up the radio with CHIRP before updating and keep a working DFU recovery image at hand. The full list of changes since 2.3.1 is in CHANGELOG.md.")]

    s += [CondPageBreak(60 * mm), H("Messenger")]
    s += [P("Messenger sends and receives short text messages directly between compatible GOGUFW radios, using FSK. It works alongside normal analog use: "
            "you do not need to keep the Messenger screen open to receive messages.")]
    s += [P("New messages use a classic monophonic phone alert, measured against the requested Nokia reference: four equal 932 Hz, 200 ms notes in two close pairs, "
            "with a longer pause between the pairs. The acknowledgement (ACK) uses the same short confirmation beep as a manual PONG. Both follow the Messenger MsgBeep setting.")]
    s += Bul([
        "36-character messages, T9-style input;",
        "16-message inbox, 8-message sent list and 8 editable quick-message drafts;",
        "acknowledgements, retry status and up to three callsigns that replied;",
        "Reply, Resend and Delete commands; protection against duplicate messages;",
        "one shared station callsign, <b>CllSgn</b>, used by Messenger and by compatible APRS TX / Beacon applications, with receive, ACK, alert beep and LED settings;",
        "a short wake-up frame before the first send attempt, for better reception when the destination radio is idle;",
        "a per-channel <b>No FSK TX</b> protection, for channels where Messenger transmission must stay forbidden;",
        "checks of transmit frequency, F Lock, modulation and channel rules before every message, retry, ACK, PING or PONG;",
        "a clear “transmit blocked” window that shows the cause: No FSK, frequency, modulation, configuration or battery.",
    ])
    s += [P("Open Messenger with <b>F + MENU</b>, or assign <b>MESSENGER</b> to a side key. This action is a toggle: use it again on the Messenger home screen to go back to the radio.")]
    s += [Img("man_gogu_msg1.png", width=FW, max_h=44 * mm, caption="Messenger home, messaging settings and new message editor."),
          Img("man_gogu_msg2.png", width=FW, max_h=44 * mm, caption="Quick-message drafts, an opened received message and the sent message list.")]
    s += [H("Messenger commands"), Tab([
        ["Screen", "Commands"],
        ["Home", "UP / DOWN chooses Inbox, Compose, Sent or Drafts; MENU opens; EXIT goes back to the radio."],
        ["Inbox / Sent", "Four visible lines; UP / DOWN chooses; MENU reads; F deletes; EXIT goes back. Inbox lines show the unread state, sender, a preview and the age; "
                         "sent lines show the delivery state, a preview and the age."],
        ["Reading", "UP / DOWN changes message; MENU replies or resends; F deletes; EXIT goes back."],
        ["Compose / draft", "Number keys enter text; a long press gives the digit; * cycles B / b / 2; F erases; MENU sends; EXIT goes back."],
    ], [2.0, 6.0])]

    s += [CondPageBreak(60 * mm), H("HEARD and Range Check")]
    s += [P("HEARD records recently received Messenger packets: callsign, battery voltage when available, RSSI bar and value, packet type and age. "
            "Range Check now works directly in the same list, without opening a separate result view.")]
    s += Bul([
        "Open HEARD with <b>F + 7</b>, or assign <b>HEARD</b> to a side key.",
        "Press <b>MENU</b> in HEARD to open <b>SEND PING</b> and <b>AUTO CHECK</b>. SEND PING starts the normal 12-second Range Check.",
        "AUTO CHECK offers <b>OFF, 30 seconds, 1, 5 and 10 minutes</b> and can repeat the check on all normal screens. A received PONG updates HEARD silently; a cycle with no reply at once gives "
        "a discreet falling double tone (450 then 320 Hz). Voice transmit or receive in progress and scanning delay the check until the radio channel is free.",
        "Choosing a periodic AUTO CHECK sends the first PING at once. Its place in the status bar (the VOX one) stays empty until the first result. A link icon stays steady after a PONG; "
        "the same icon blinks every second if the 12-second reply window ends with no reply. Later checks keep the last result shown until the next one. If VOX is on, its icon takes priority and the AUTO CHECK mark is hidden.",
        "The Messenger envelope does not depend on AUTO CHECK: it appears only while at least one unread message remains and disappears as soon as the last one is read or deleted.",
        "MSG, ACK, PNG and PON lines stay visible during the check. Each station that replies moves to the top with its voltage and RSSI.",
        "Each line has four separate groups: station ID with voltage, RSSI bar with value, packet type and age, in a small font aligned with the ID.",
        "<b>UP / DOWN</b> scrolls the entries; <b>EXIT</b> goes back to the radio.",
        "If a PING, manual or automatic, cannot be sent (channel or frequency rule, modulation, battery), the same “transmit blocked” warning appears, with a short-long 650 Hz error tone (“dit, diit”). A blocked AUTO CHECK is then cancelled, instead of looking as if it were still active.",
        "<b>RngRsp</b> controls automatic PONG replies. Random ACK and PONG delays reduce collisions when several radios reply together.",
    ])
    s += [P("The HEARD action assigned to a key also works as a toggle.")]
    s += [Img("man_gogu_heard.png", width=FW, max_h=44 * mm, caption="AUTO CHECK result in the status bar, HEARD list with a PONG, HEARD action menu.")]

    s += [CondPageBreak(50 * mm), H("RF Log Lite")]
    s += [P("RF Log Lite is the compact, memory-saving activity history of GOGUFW. It keeps the last 20 completed analog RX / TX events and shows the channel name or VFO frequency, "
            "the direction, the MM:SS duration and the age. The list is kept only in RAM and is cleared on restart, which avoids writing to the external flash memory.")]
    s += [P("Assign <b>RF LOG</b> directly to a side key action. <b>UP / DOWN</b> steps through the entries one by one, <b>MENU / SELECT</b> loads the chosen memory channel or frequency into the active VFO, "
            "and <b>EXIT</b> goes back without changing anything.")]
    s += [H("CALLTX")]
    s += [P("CALLTX transmits one of five selectable alert melodies, through the radio's normal transmit path.")]
    s += Bul([
        "<b>F + 9</b> transmits the chosen melody.",
        "<b>CllTon</b> chooses the melody and lets you preview it; <b>CllVol</b> chooses a low or high tone generator level.",
        "The melody finishes its current phrase without cutting the last note. CALLTX adds neither the normal Roger beep nor the MDC tail.",
        "Assign <b>CALLTX</b> to a side key for direct access.",
    ])
    s += [Img("man_gogu_outils.png", width=FW, max_h=44 * mm, caption="RF Log Lite, CALLTX melody choice and a saved FM station with its name.")]

    s += [CondPageBreak(50 * mm), H("FM radio (broadcast)")]
    s += [P("GOGUFW 3.2.0 keeps the BK1080 driver and the memory link resident, but runs the interface from two required overlay applications. Install <b>FMVFO.app</b> and <b>FMMemory.app</b> "
            "from the <b>Apps</b> page of UV Studio. This split is invisible in use, frees space in the firmware and does not change the saved FM data.")]
    s += Bul([
        "<b>F + 0</b> opens the last used FM mode from the normal radio screen.",
        "Long press on <b>3</b>: switch between FM VFO and FM Memory.",
        "<b>EXIT</b> or <b>F + 0</b> closes FM and goes back to the radio screen, in the VFO / MR state it was opened from.",
        "If the selected radio channel receives a signal, FM temporarily gives way to the normal receive screen and audio. Five seconds after reception ends, the same FM mode, band and frequency or memory come back automatically.",
        "<b>MENU</b> opens the GOGUFW FM menu. <b>*</b> starts the manual scan and <b>F + *</b> the automatic scan with confirmation. During the manual scan, UP / DOWN continues in either direction and EXIT goes back to the normal VFO.",
        "The radio keeps 48 named FM memories, with rename and delete, channel saving, four adjustable bands and <b>LIVE RSSI</b>. Existing settings, memories and names are carried over without conversion.",
        "In the 3.6.0 FM applications, the full status bar stays visible during tuning and in the menus. A long press on <b>F</b> locks or unlocks the keypad as usual, and the F / lock indicators stay correct.",
    ])
    s += [H("Frequency and tone search")]
    s += [P("Open <b>Search Frequency</b> with <b>F + 4</b>, or <b>Search Tone</b> with <b>F + *</b>. Both screens have the same header, status, frequency and tone lines and bottom commands as the other GOGUFW tools. "
            "Install the Search.app from the release to use these shortcuts. Search v1.5 uses the fixed overlay API, follows the Full Watch A / B / C / D channel shown after the standby rotations, "
            "and centers the status, frequency and tone lines between the dotted separators.")]
    s += [P("Once a result is found, press <b>MENU / SAVE</b>, choose a destination memory with UP / DOWN or the number keys, then press <b>MENU</b> and confirm SAVE?. "
            "Empty memories are marked CH-xxxx; used ones show the channel number and name, shortened with “..” if needed. A saved result opens directly in MR mode, without also opening the main menu.")]
    s += [P("Memories created by the search keep the power set before the search, use the <b>NARROW</b> bandwidth and save airband results in <b>AM</b> instead of FM.")]
    s += [Img("man_gogu_search.png", width=FW, max_h=44 * mm, caption="Frequency search, tone identification and memory channel spectrum.")]

    s += [CondPageBreak(50 * mm), H("Overlay applications")]
    s += [P("GOGUFW offers 48 application slots in external flash memory. Empty slots are hidden; a long press on UP / DOWN scrolls the list quickly and * switches the right column between the application's size and version. "
            "Install the .app files from the <b>Apps</b> page of Armel's UV Studio, with the radio in normal operation.")]
    s += [P("GOGUFW 3.6.0 exposes the official F4HWN ABI 1 / API 4 contract, which only appends services: memory channel access and memory selection, per-application transmit power, GPS position service slot. GOGUFW-specific services use APP_CAP_GOGU_EXT and a separately versioned extension table. "
            "This replaces the experimental API 4 to 9 layout: old GOGUFW applications built for it are not compatible. Applications built for the official API 3 prefix of GOGUFW 3.3.1 to 3.3.5 stay compatible "
            "with 3.6.0 and do not need to be reinstalled for a firmware-only update. Official API 3 applications work when the resident capabilities they declare are available; Beam is still not supported.")]
    s += [H("Per-channel rules and main screen indicators")]
    s += Bul([
        "<b>No FSK TX</b> blocks Messenger and Range Check transmission on a memory channel, while normal voice transmit and FSK reception stay available.",
        "<b>No Roger</b> suppresses the chosen Roger beep or MDC tail on a memory channel.",
        "The radio wave icon shows that FSK transmission is allowed on this memory channel.",
        "The music note icon shows that the global Roger / MDC choice is active and allowed on this memory channel.",
        "These settings appear as normal columns in the memory list and under <b>Properties → Extra</b> in the custom CHIRP module.",
    ])
    s += [Img("man_gogu_signes.png", width=FW * 0.45, max_h=34 * mm, caption="FSK and Roger symbols on the radio screen.")]

    s += [CondPageBreak(50 * mm), H("Spectrum")]
    s += [P("Open the spectrum with <b>F + 5</b>.")]
    s += Bul([
        "From MR mode, it scans the valid saved memories and shows the name and frequency of the selected channel. From VFO mode, it scans a continuous frequency range.",
        "In VFO mode, you choose 16, 32, 64, 128, 256, 512, 1024 or 2048 samples. Large values group several measurements into each of the 128 screen columns to cover a wider range; from 512 up, the scale ruler is simplified.",
        "Press <b>PTT</b> on a peak to stop and listen. <b>MENU</b> while listening lets you view or adjust the LNA / PGA controls.",
        "Press <b>PTT</b> again to open the saved MR channel or move a VFO peak into the active VFO; this does not transmit.",
        "<b>UP / DOWN</b> resumes the scan, <b>EXIT</b> goes back and <b>SIDE1</b> temporarily excludes the current peak.",
    ])
    s += [H("Multiboot")]
    s += [P("Hold <b>MENU while turning the radio on</b> to open the firmware slot selection.")]
    s += Bul([
        "On first use, GOGUFW creates a one-time backup of the main firmware in slot 0. Do not interrupt Init Main.",
        "Slot images are fully checked (CRC) before the internal flash memory is erased.",
        "By default, each slot uses its own settings bank, including Messenger settings and drafts and FM station names. SetCfg can deliberately link a slot to a compatible settings bank.",
        "Calibration and the boot logo stay shared.",
        "GOGUFW can run as the main firmware or from a slot, and uses the official F4HWN multiboot image format.",
    ])
    s += [CondPageBreak(50 * mm), H("Quick shortcuts"), Tab([
        ["Function", "Shortcut"],
        ["Messenger", "F + MENU"],
        ["HEARD / Range Check", "F + 7"],
        ["CALLTX", "F + 9"],
        ["FM radio", "F + 0; needs FMVFO.app and FMMemory.app"],
        ["Search Frequency", "F + 4; needs the release's Search.app"],
        ["Search Tone", "F + *; needs the release's Search.app"],
        ["Spectrum", "F + 5"],
        ["Forced backlight cycle", "F + 8: always on, always off, saved setting"],
        ["Keypad lock", "long press on F"],
        ["RF Log Lite", "assign RF LOG to a side key"],
        ["Multiboot", "MENU held at power-on"],
    ], [2.8, 5.2])]
    s += [Sp(3), H("CHIRP")]
    s += [P("Use the module that matches the firmware version. For GOGUFW 3.6.0:")]
    s += Bul([
        "1. Start CHIRP and choose <b>File → Load Module</b>.",
        "2. Choose Gogufw_3.6.0_chirp_module.py.",
        "3. Read the radio with <b>Quansheng → UV-K1 / UV-K5 V3 GOGUFW Messenger</b>.",
        "4. Edit as needed the channels, side key actions, Messenger / Call settings, FM names, No FSK TX, No Roger, Scrambler and Compander.",
        "5. Upload the finished image to the radio.",
    ])
    s += [P("The firmware and module handle all 1024 memory channels of the radio. Do not use an older GOGUFW module with this version: it might not understand the new key action or channel fields and overwrite them.")]
    s += [H("Building from source")]
    s += [P("The Fusion preset needs CMake, Ninja and the ARM GNU Embedded toolchain (arm-none-eabi-gcc):")]
    s += [Code("cmake --preset Fusion --fresh\ncmake --build --preset Fusion")]
    s += [P("The build produces the normal gogufw.bin and the multiboot file with the standard name f4hwn.gogufw.v3.6.0.bin. The matching FM applications are built with build.sh in App/apps/fm and App/apps/fmmemory: "
            "they produce FMVFO.app and FMMemory.app. To set up the environment, see BUILD_VSCODE_MAC.md or BUILD_WITH_VSCODE.md.")]

    s += [CondPageBreak(60 * mm), H("Credits and licence")]
    s += [P("GOGUFW is not a firmware written from scratch. It builds on several generations of work by the Quansheng community; the table below describes the parts that directly joined the project or served as a documented reference.")]
    s += [Tab([
        ["Project / contributor", "Contribution used by GOGUFW"],
        ["Dual Tachyon", "Base of the original open UV-K5 firmware, hardware drivers and the AirCopy / FSK mechanics that the Messenger radio layer adapts to the BK4829 platform."],
        ["OneOfEleven", "Groundwork inherited by the firmware lineage, including the AM fix and low-level radio basics."],
        ["fagci", "Original spectrum analyzer, taken up and adapted by egzumer and then F4HWN."],
        ["egzumer", "The custom firmware base that brought together the OneOfEleven changes, fagci's spectrum and the whole set of extended radio features."],
        ["Armel / F4HWN", "The direct Fusion base of GOGUFW: UV-K1 / UV-K5 V3 integration, radio and interface improvements, Action Picker, official multiboot and the original RF Log, which inspired RF Log Lite."],
        ["muzkr", "Shared UV-K1 / UV-K5 V3 port to PY32F071, board support, drivers and work on the external SPI flash and settings."],
        ["mrkusypl and Tunas1337", "Optimizations, FM work, interface, spectrum and hardware merged into the F4HWN base."],
        ["joaquimorg and Kamil / NUNU", "Earlier radio-to-radio messaging work on UV-K5, which established the feature and served for comparison; NUNU's manual spectrum served as a reference. "
                                       "GOGUFW uses its own packet format, storage, interface, wake-up / ACK logic and multi-radio Range Check."],
        ["Gogu-Qs", "Messenger, HEARD, multi-radio Range Check, wake-up / ACK / PONG reliability, CALLTX and its melodies, FM names and Live RSSI, channel rules, interface adaptations and CHIRP integration. "
                    "RF Log Lite, inspired by Armel's RF Log, was rewritten independently as a reduced 20-entry RAM version."],
    ], [2.2, 5.8])]
    s += [P("Special thanks from the author to lohtse, mkalin22, Konstantin Leibovitch and Robby69, and to the community members who provided reproducible reports on real radios, "
            "build configuration feedback and regression tests for Messenger, Range Check, the spectrum, FM and radio safety.", st_cap)]
    s += [P("This firmware is provided as is. Everyone is responsible for following their country's rules on licensing, frequencies, power and transmission.", st_cap)]
    return s


# ============================================================================ M03 Apex (NR7Y CW)
