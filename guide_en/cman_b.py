# -*- coding: utf-8 -*-
"""Manuals M03 (Apex) and M04 (Falcon)."""
from cman_base import *
from cman_base import CH, TRAD, head, keys


def m03():
    s = Fiche("m03", CH, "M03", "Apex manual (NR7Y CW)",
              "Original manual of the NR7Y CW firmware: flashing, screen, CW menus, Code Practice, paddle, modifications",
              "documentation v1.4, English text")
    s += head([
        ["Firmware", "CW firmware by NR7Y (called “Apex” in this guide), based on Fusion by F4HWN, for UV-K5 V3 and UV-K1. Guide sheet: K15."],
        ["Manual", "“CW Firmware Docs”, companion manual (repository updated 27 October 2026), for firmware v1.4. Only the UV-K5 V3 and UV-K1 parts are included."],
        ["Sources", "Documentation: briand.github.io/cw-firmware-docs (repository github.com/briand/cw-firmware-docs). Firmware: github.com/briand/uv-k1-k5v3-firmware-custom"],
        ["Licence", "Documentation: CC BY-NC-SA 4.0, © 2026 NR7Y and contributors (same licence as this book). Firmware: Apache 2.0. Original modification diagram: MentalDetector."],
    ])
    s += [H("Why CW mode?")]
    s += [P("This mod builds on the existing open source firmwares for these radios. They are excellent, but they cannot transmit CW (continuous wave, Morse code). "
            "The CW mod gives accurate Morse transmitting and adds a rich set of features for the CW operator:")]
    s += Bul([
        "automatic iambic keyer, modes A, B, Ultimatic and Bug;",
        "paddle using the PTT and Side1 keys;",
        "external paddle with a modification (plug a standard paddle straight in, no cable change) or without a modification (with a special cable);",
        "message recording with the keyer, and playback;",
        "Code Practice mode with optional sending on the LED flashlight, callsign sending and copying drills with Farnsworth spacing;",
        "“proper roger”, CW speed window, transmit timeout if the key stays stuck;",
        "RIT / XIT and other quick CW actions for the side keys.",
    ])
    s += [P("Armel's (F4HWN) Fusion firmware for the UV-K5 V3 and UV-K1 is the base: very complete and actively developed. The author tries to follow its changes and new features. "
            "Each upstream project has its own documentation; this manual only describes the CW additions. Corrections and additions are welcome on the documentation repository.", st_cap)]

    s += [CondPageBreak(60 * mm), H("Identify your radio")]
    s += [P("The firmware (source and compiled files) is not the same for every radio model; the UV-K5 V3 and UV-K1 use the same one. You must load the firmware for your model: "
            "the wrong one will not work and will need a new flash; in the worst reported cases, heavy methods were needed to bring the radio back. "
            "The paddle modification is similar from one model to another, but the board, solder points and pictures differ.")]
    s += Bul([
        "<b>UV-K5 V3</b>: the case looks like the older models, black with a grey screen surround. You can only tell if the listing says “V3”, or by looking at the label behind the battery: it says “V3”. Inside, the board is marked V2.x (2.0 and 2.1 seen so far).",
        "<b>Warning</b>: there is a version whose label says V3 but whose board is marked V1.8, with a different microcontroller (sometimes “V2” written in marker on the board). It is a <b>version 2</b>: it works with none of these firmwares. It seems to be rare (discussion no. 54 in Armel's repository).",
        "<b>UV-K1</b>: it is a K1. Both cases, with or without the “chin”, have the same electronics.",
    ])
    s += [Img("man_apex_etiquettes.png", width=FW * 0.6, max_h=62 * mm, caption="Labels behind the battery: UV-K5 V3 (left) and UV-K1 (right). Photos from the original manual.")]

    s += [CondPageBreak(60 * mm), H("Download and flash")]
    s += [Note("Danger.", "Make sure you know your radio model and use the right firmware family and the right flashing tool or mode. "
                         "It is very easy to flash the wrong firmware or use the wrong mode, and very hard to repair afterwards.")]
    s += [P("Download a ready-to-flash file from the repository's Releases page: no need to compile anything (the sources let you do it too). "
            "For UV-K5 V3 / UV-K1: <b>nr7y.k1-k5v3.v1.4.bin</b> and the CHIRP module <b>nr7y.k1-k5v3.chirp.v1.4a.py</b> (module updated to 1.4a on 15 October to fix an action selection problem).")]
    s += [P("Use the CHIRP module with the same version as the firmware. Recent modules check the radio before uploading and refuse to write to a radio running an older firmware, because that would scramble its CW and USB channel settings. "
            "If CHIRP says the radio's firmware is too old, flash the new firmware first, then upload. An image saved with an older firmware still opens and is converted on load.")]
    s += Bul([
        "<b>Tip</b>: if you have never backed up your radio's calibration data, now is the time. Start in normal mode and use the web tool below to copy the calibration. "
        "Keep it somewhere safe, for example under the radio's serial number. The tools and firmwares do everything they can not to damage it, but a backup is a good safety net.",
        "<b>Flashing mode</b>: turn the radio on while holding PTT. The LED flashlight comes on, the screen stays black and off. When the tool starts the update, the LED blinks.",
        "<b>Tools for UV-K5 V3 / UV-K1</b>: Armel's UVTools2 (armel.github.io/uvtools2) or n7six's Multi-firmware tool (n7six.github.io/UVTools) in K1 / K5 version 2 mode. Both can copy and restore the calibration.",
        "The web tools talk to the radio over WebSerial, which only works in some recent browsers.",
    ])
    s += [H("Program the radio with CHIRP")]
    s += [P("The CHIRP module lets you change channels, CW messages, side key actions and other settings from the computer. CHIRP does not ship it: it is loaded from the downloaded file, which needs CHIRP's developer mode, off by default.")]
    s += Bul([
        "1. Install a recent version of CHIRP-next if you do not have one.",
        "2. Turn on developer mode: <b>Help → Developer Mode</b>. CHIRP asks to restart: accept. You only need to do this once.",
        "3. Load the module: <b>File → Load Module</b>, then pick the downloaded .py file. CHIRP warns that modules can run code on the computer: accept to continue.",
        "4. Read the radio: <b>Radio → Download from radio</b>. Choose vendor <b>Quansheng</b>, model <b>UV-K1 & UV-K5 V3 (F4HWN Fusion)</b> with variant <b>NR7Y</b>, then your serial port.",
        "5. Make your changes, then <b>Radio → Upload to radio</b>.",
    ])
    s += [Note("Warning.", "A loaded module only lasts until CHIRP is closed. Each time you start it, do File → Load Module again before reading or writing the radio: otherwise the NR7Y model does not appear. "
                            "Do not use a built-in CHIRP Quansheng model instead: it does not know the CW settings. If CHIRP cannot talk to the radio, check that it is not in CW mode with a port paddle input.")]

    s += [CondPageBreak(60 * mm), H("Main screen: CW decoding")]
    s += [P("In CW mode, the firmware decodes what is keyed, both your own sending and the Morse heard on receive, and shows it on the middle line of the screen.")]
    s += Bul([
        "Up to about 19 characters at a time; when the line is full, older text scrolls to the left.",
        "A small play triangle appears at the left of the line while a recorded message is played back.",
        "Zeros are dotted so they are not confused with the letter O.",
        "The prosigns SK, BK, KA, SN, UR (U and R joined) and SOS are shown as underlined letters. Those with the same code as a punctuation mark are shown as the symbol: BT =, AR +, KN ( and AS &.",
    ])
    s += [H("Main screen shortcuts"), keys([
        ["0 / FM long", "Cycles the modulation: FM → AM → USB → CW → FM."],
        ["F then 0 / FM long", "Turns on FM (broadcast) radio."],
        ["F then 4 long", "Changes the filter width."],
        ["F then 5 long", "Starts the Code Practice Oscillator."],
        ["7 / VOX long", "Turns CW break-in (CWbkin) on or off."],
        ["8 / R long", "Turns SSB cross-mode on or off."],
        ["* (in CW)", "Opens the RIT / XIT setting. In other modes, * works as before."],
    ], fr=(2.2, 5.8))]
    s += Bul([
        "<b>Modulation</b>: the firmware opens the squelch permanently when switching to USB and CW. Use side key 1 (or another key assigned to the monitor action) to close it again. "
        "<b>Warning</b>: USB mode lets you <i>receive</i> upper sideband, it <b>does not transmit</b> SSB: on transmit, the radio sends ordinary FM. An SSB operator will probably understand your voice, but it will sound bad.",
        "<b>Filter</b>: F then 4 long switches the filter from wide to narrow in FM and AM; the VFO info line shows the width. CW and USB only have a 6.25 kHz filter: nothing to change, the press gives an error (a short 500 Hz dit in CW), "
        "the line shows no width and the Filter menu only offers 6.25k. The BK4829 chip has narrower settings on paper, but in CW they measure like 6.25 kHz: about 6.5 to 7 kHz around the received frequency, so a signal 3 kHz away is still heard. "
        "The FILTER WIDTH side key action does the same thing.",
        "<b>Code Practice</b>: the radio must already be in CW mode on the current VFO, otherwise an error beep sounds (see below).",
        "<b>Break-in</b>: same setting as CWbkin in the menu. A BKIN indicator appears at the top of the screen when break-in is active in CW.",
        "<b>SSB cross-mode</b>: shifts your transmitted CW frequency by the tone value (CWfreq), so it falls inside the passband of an SSB operator on the same frequency. "
        "Example: they listen on 144.200 USB and your tone is set to 600 Hz: transmitting on 144.200 with cross-mode, your radio actually transmits on 144.2006 then goes back to .200 to listen to them; they hear a 600 Hz note. "
        "Without cross-mode, your CW signal is at 0 Hz from their frequency and the SSB audio filter stops them from hearing you. During cross-mode, the modulation indicator shows CWx. Default: off, and it goes back to off at every power-on.",
    ])

    s += [CondPageBreak(60 * mm), H("RIT / XIT")]
    s += [P("RIT shifts your receive frequency and XIT your transmit frequency by the same amount, up to ±9.99 kHz in 10 Hz steps, without moving the frequency setting. You can turn on one, the other or both. "
            "The offset and the switches are only kept in RAM: the radio always powers on with both off and a zero offset.")]
    s += [P("In CW mode, press * to open the setting screen. If RIT and XIT are both off when it opens, RIT turns on. The screen shows the received signal (in S units or S9+dB, and in dBm) to set the offset on a station, "
            "the offset in kHz, RIT and XIT (highlighted when active), the resulting frequency and a key legend.")]
    s += [keys([
        ["1 / 3", "−10 Hz / +10 Hz"],
        ["4 / 6", "−100 Hz / +100 Hz"],
        ["7 / 9", "−1 kHz / +1 kHz"],
        ["Arrows", "±10 Hz; the arrow direction follows the SetNav setting."],
        ["2", "RIT on / off"],
        ["8", "XIT on / off"],
        ["5", "Resets the offset to zero."],
        ["0", "Moves the frequency by the offset and resets the offset to zero (VFO mode, and only if the new frequency is in band)."],
        ["* or EXIT", "Closes the screen."],
    ])]
    s += [P("The screen also closes when you start keying, or after 5 seconds without a key press. While an offset is active, the VFO info line shows a label such as R+0.12 (RIT), X-0.05 (XIT) or RX+0.12 (both), in kHz, instead of MONI / SQL. "
            "The error beep cannot sound in CW: a key with no effect plays a short low 500 Hz dit in the sidetone (beyond ±9.99 kHz, 0 when it cannot move the frequency, M or F).")]

    s += [CondPageBreak(60 * mm), H("CW side key actions")]
    s += [P("These actions are assigned to the side keys and to a long press on M, in the F1Shrt, F1Long, F2Shrt, F2Long and M Long menus, or from CHIRP. The CW message play and repeat actions are in the same list.")]
    s += [Tab([
        ["Action", "Effect"],
        ["PROPER ROGER", "Sends a “proper roger”: an R with a long dah (di-daaaah-dit). CWrgr sets the dah length. The LED lights orange while sending. CW mode only; elsewhere, error beep."],
        ["CW SPEED", "Opens a window where the arrows change the speed at once (10 to 45 words per minute). The speed is saved when the window closes."],
        ["CW KEYER MODE", "The first press shows the current keyer mode; each further press (or the arrows) steps through Iambic A, Iambic B, Ultimatic and Bug. Press M to apply."],
        ["CW KEY INPUT", "Like CW KEYER MODE, for the key input. If the new input seems stuck, the radio goes back to PTT HandKey and shows KEY STUCK."],
        ["CW BREAK-IN", "Turns break-in on or off, like 7 long. The BKIN icon shows the result."],
        ["CODE PRACTICE", "Opens the Code Practice Oscillator."],
    ], [2.2, 5.8])]
    s += Bul([
        "The mode, speed and input windows appear in the middle of the screen. Their arrows follow SetNav. In CW, a step beyond 10 or 45 words per minute plays a short low 500 Hz dit.",
        "Keyer mode and input work like a menu: nothing changes until you press <b>M</b> (the title shows M and a check mark on the left, above the M key). "
        "EXIT, keying, transmitting or 20 seconds without a key press close the window without changing anything.",
        "The speed changes as soon as you press an arrow and stays set however the window closes, even when you start keying. The window closes by itself after 2 seconds without a key press.",
        "Any other key closes the window then does its normal job: you can type a frequency straight away. A mode or input not applied is dropped.",
        "Pressing the same side key again advances the mode or input, and closes the speed window. A side key with another action closes the window and runs that action.",
        "<b>Run an action once</b>: F then a long press on a side key opens the list of all actions; the arrows scroll through it, M runs the one shown, EXIT or F closes. "
        "The list also closes after 5 seconds without a key press, on PTT or when a signal comes in. Each side key remembers its last choice until power-off, without changing its assignment.",
    ])
    s += [H("Default key assignment"), Tab([
        ["Key", "Default action"],
        ["F1Shrt", "PROPER ROGER"], ["F1Long", "PLAY CW MSG 1"], ["F2Shrt", "CW SPEED"], ["F2Long", "CW KEY INPUT"], ["M Long", "MONITOR"],
    ], [2.2, 5.8])]
    s += [P("These values apply on a new radio or after a Reset ALL, and only to keys never set: an action assigned from the menu or CHIRP is kept, and a radio updated from an older firmware keeps its actions.", st_cap)]
    s += [H("Transmit timeout")]
    s += [P("If keying lasts 7 seconds without a gap of at least two dits, the radio stops keying and goes back to receive, with TX TIMEOUT / RELEASE KEY on the screen. "
            "Normal sending always pauses between characters: this catches a stuck key or a shorted paddle, even if it sends an endless string of dits. "
            "A long tune carrier also trips the safety. Keying stays blocked until the key has been released for 1 second; a message being played also stops.")]

    s += [CondPageBreak(60 * mm), H("CW menus and settings")]
    s += [P("The firmware adds a block of settings to the menu, all prefixed CW. Press <b>M</b> to open the menu: it opens on a list of categories with CW at the top; press <b>M</b> again to see the CW settings. "
            "<b>EXIT</b> goes back to the category list, and the menu reopens on the last category used. The All category, at the very bottom, holds every setting in the original numbered order; "
            "typing a setting's number on the category screen takes you straight to it.")]
    s += [Tab([
        ["Menu", "Purpose", "Values (default)"],
        ["CWfreq", "Frequency of the sidetone and of the transmitted CW tone.", "450 to 800 Hz in 50 Hz steps (600 Hz)"],
        ["CWvol", "Volume of the sidetone heard while sending. Each level also sets the audio converter gain: low levels stay quiet even with the volume turned up for a weak station. "
                  "A radio updated from a 6-level firmware keeps the same volume under another number (old 1 to 6 → 6, 11, 12, 13, 14, 15). No effect on the transmitted signal; OFF is mostly for an external keyer with its own tone.", "OFF then 1 to 15 (7)"],
        ["CWkmod", "Iambic keyer mode, when a paddle input is chosen in CWkin (details below).", "Mode A, Mode B, Ultimatic, Bug (Mode B)"],
        ["CWwpm", "Speed in words per minute, for the iambic keyer and message playback.", "10 to 45 (18)"],
        ["CWkin", "Hardware used as key input, with or without iambic logic (details below).", "(PTT HandKey)"],
        ["CWmsg1 to CWmsg4", "Four memories for short CW messages (callsign, CQ call, report…): up to 46 characters each, spaces not counted.", "Record new?, Play, Repeat"],
        ["CWmrpt", "Pause between two repeats of a message in Repeat mode.", "0 to 127 s (4 s)"],
        ["CWrgr", "Length of the PROPER ROGER dah, in dits; the radio shows it as “Dah” and a number. 3 sends a plain R.", "3 to 20 (9)"],
        ["CWbkin", "Break-in: keying controls the transmitter while sending (full break-in / QSK behavior), without pressing PTT.", "OFF / ON (ON)"],
        ["CWhang", "Delay after the last element before going back to receive: with break-in, how long the transmitter stays on; without break-in, how long the sidetone keeps the audio.", "10 to 2000 ms in 10 ms steps (300 ms)"],
    ], [1.5, 4.4, 2.1])]
    s += [H("Keyer modes (CWkmod)")]
    s += Bul([
        "<b>Mode A</b>: Curtis mode A style iambic, edge-triggered dot / dash memory.",
        "<b>Mode B</b>: Accu-keyer mode B style iambic, dot / dash memory, adds the opposite element when both paddles are released during an element, partial edge triggering in the Elecraft style.",
        "<b>Ultimatic</b>: both paddles squeezed together send the one pressed <b>last</b>, instead of alternating dot and dash. No dot / dash memory.",
        "<b>Bug</b>: semi-automatic key. The dash paddle acts as a straight key (continuous dah of the length you want). The dot paddle repeats dits at CWwpm speed while held, "
        "with no element or gap added on release. The radio leaves an element space after a dah; a dit given during that space, or while the dah is still pressed, is memorized and sent as soon as the space ends: a quick dit right after a dah is never lost.",
    ])
    s += [H("Key inputs (CWkin)")]
    s += [P("When an input other than PTT or Side Btn is chosen, the firmware tests the iambic inputs. If it detects a short circuit, the screen shows key err and refuses the change. "
            "The test also runs at power-on: if a stuck key is detected, the screen shows CW KEY STUCK and temporarily falls back to PTT HandKey. To fix it: turn the radio off, release the keys and turn it back on.")]
    s += [Tab([
        ["Setting", "Description"],
        ["PTT HandKey", "PTT is used as a straight key. No iambic keyer."],
        ["Port HandKey *", "The external port is used as a straight key. No iambic keyer."],
        ["Side Btn Iambic", "PTT = dah, side key 1 = dit. Iambic keyer active."],
        ["Side Btn Iambic Reversed", "As above, dit and dah swapped."],
        ["Port Iambic *", "2-contact external port wired as a paddle. Iambic keyer active."],
        ["Port Iambic Reversed *", "As above, dit and dah swapped."],
        ["Port+Btn Iambic *", "Paddle on the port plus side key 1: both send dit and dah. Iambic keyer active."],
        ["Port+Btn Iambic Reversed *", "As above, dit and dah swapped."],
        ["USB Port Iambic **", "Paddle wired through the USB-C connector. Iambic keyer active."],
        ["USB Port Iambic Reversed **", "As above, dit and dah swapped."],
        ["USB Port Handkey **", "USB-C input treated as a straight key on either paddle contact, without the iambic keyer."],
    ], [2.6, 5.4])]
    s += [P("* The “Port” inputs need the hardware modification. ** The “USB Port” inputs need a USB-C to TRS cable. Default: PTT HandKey.", st_cap)]
    s += [H("CW messages (CWmsg1 to CWmsg4)")]
    s += Bul([
        "<b>Record new?</b>: starts recording. Key the message with your configured input, then press M to save it; EXIT leaves without saving. You need an iambic input: recording with a straight key does not work.",
        "<b>Play</b>: sends the message once. <b>Repeat</b>: sends it in a loop, with the CWmrpt pause between sends.",
        "A message can contain the prosigns SK, BK, KA, SN, UR and SOS: each counts as one character and is played back as one unit. CHIRP shows them between angle brackets (&lt;SK&gt;, &lt;BK&gt;…), and you can type them that way.",
        "Recording and playback need CW mode (CW transmit modulation). Break-in (CWbkin) must be on for a message to be transmitted; otherwise, only the sidetone sounds. Messages play back at CWwpm speed.",
        "Play and repeat can be assigned to a key (F1Shrt, F1Long, F2Shrt, F2Long, M Long).",
    ])

    s += [CondPageBreak(60 * mm), H("Code Practice Oscillator (CPO)")]
    s += [P("CPO mode turns the radio into a practice oscillator: no receiving, no transmitting, only the sidetone and on-screen decoding of what you key in iambic mode. "
            "It is for practising copying and sending without transmitting. Since it does not transmit, it needs no licence, except in countries where owning a radio needs one.")]
    s += Bul([
        "<b>Enter</b>: F then a long press on 5, or the CODE PRACTICE side key action. It works from any modulation: the radio switches to CW for the session and restores the VFO mode on exit.",
        "Use your usual key input (CWkin). To change style or input, leave the CPO and use the menu from the main screen.",
        "<b>Exit</b>: EXIT. If the speed was changed in the CPO, it becomes the CWwpm setting; the spacing settings are saved the same way.",
    ])
    s += [keys([
        ["EXIT", "Leaves the CPO and goes back to the main screen."],
        ["UP / DOWN", "Sets the speed (10 to 45 words per minute); saved as CWwpm on exit if it changed."],
        ["*", "Turns the backlight on or off during the CPO."],
        ["4", "The LED flashlight blinks with your keying, or not."],
        ["5", "Clears the decoded text. In a drill, restarts the callsign (Send Callsigns) or replays it (Copy Callsigns) without counting a miss."],
        ["F", "Chooses a drill: Off, Send Callsigns, Copy Callsigns, then Off."],
        ["2 / 8", "In Copy Callsigns, reduces or widens Farnsworth spacing."],
        ["0", "In Copy Callsigns, turns auto spacing on or off."],
    ])]
    s += [H("Drills")]
    s += Bul([
        "<b>Send Callsigns</b>: key the callsign shown. <b>Copy Callsigns</b>: listen to a callsign and key what you heard. The drills work with a paddle or in Bug mode; HandKey inputs do not feed the decoder.",
        "<b>Screen</b>: drill name; the target in large type (the callsign to send, or “?” in copy until it is found); what you keyed in large type, each character under the expected one; OK after a correct callsign or MISS after a mistake "
        "(or the new spacing setting for a moment); finally the speed, the hits / misses score (up to 999/999) and the indicators A (auto spacing), * (backlight) and ^ (flashlight).",
        "Each character is checked as soon as it is decoded; the score resets when you change drill. Keying that cannot be decoded (unknown code, more than nine elements) shows as * and counts as a miss. "
        "The drills wait for a word-space pause before playing anything or reacting to a mistake; the rest of the word after a mistake does not count again.",
        "<b>Send Callsigns</b>: a random callsign is shown. A mistake counts, shows MISS and gives the same callsign again. A fully correct callsign gives OK, then a new one a second later. "
        "About two thirds are in US format (1x2, 1x3, 2x1, 2x2, 2x3 with the prefixes K, N, W and AA to AL), the rest use 28 common DX prefixes, up to six characters.",
        "<b>Copy Callsigns</b>: the callsign is played and stays hidden. Correct: OK, it is shown, the radio sends “dit dit” and moves to the next one. Wrong: MISS and it is replayed; after the third miss, it is shown for 3 seconds and the next one comes. "
        "Key “?” or press 5 to hear it again with no penalty. As on the air, you can key the part you are sure of followed by “?” (for example W1A?): that part stays noted until the next callsign.",
        "<b>Farnsworth spacing</b>: you learn to copy better with fast characters and more space between them. In copy, characters are played at the keyer speed (UP / DOWN) and the gaps are stretched for a slower effective speed: "
        "8 widens by one effective word per minute at a time (down to 5), 2 reduces; reducing down to the keyer speed removes the spacing. The bottom line shows for example 25(12): characters at 25 words per minute, effective speed 12. "
        "The firmware uses the ARRL Farnsworth method (KE3Z): at 25 words per minute, the gap between characters goes from 144 ms to 238, 396, 554 and 712 ms for 20, 15, 12 and 10 effective words per minute. Only the drill callsign is spaced.",
        "<b>Auto spacing</b>: key 0 in copy (A on the bottom line). Five callsigns in a row copied first time reduce the spacing by one step; a callsign missed three times widens it by one step (and turns it on if it was off).",
    ])

    s += [CondPageBreak(60 * mm), H("Connecting a paddle: cable or modification?")]
    s += [Tab([
        ["You want…", "Choice", "Trade-off"],
        ["Not to open the radio", "A special USB-C to TRS cable", "The paddle only works with this cable, which you must make or get"],
        ["To use any off-the-shelf TRS paddle cable", "The hardware modification", "You must open the case and solder"],
    ], [2.6, 2.6, 2.8])]
    s += [Note("Important.", "In CW mode with a port input, the serial port does not work properly while the main firmware is running: CHIRP programming fails. Leave CW mode or the port input before using a programmer. "
                            "The port works normally when the radio starts in flashing mode (bootloader).")]
    s += Bul([
        "<b>Microphone after the modification</b>: the internal mic works when the paddle is unplugged, but the PTT of an external mic no longer works, and accessories plugged into the headset jack no longer get +5 V. "
        "Voice modes (such as FM) need the paddle to be <b>unplugged</b> from the jack, otherwise the internal mic is disconnected: unplug it for voice and plug it back in for CW.",
        "<b>CHIRP after the modification</b>: serial programming works as before, as long as the radio is out of CW mode or the input is not a port input. Flashing mode (power-on with PTT held) is not affected.",
        "<b>CW KEY STUCK</b>: each time a port input is chosen, and at each power-on with such an input set, the firmware checks that the contacts are not closed. If they are, it shows CW KEY STUCK and disables the input until the next power-on. "
        "Turn off, fix the problem, turn back on. The message also appears if you choose a port input without having done the modification, or if the resistors were not properly removed. "
        "It often happens after programming in bootloader mode: the radio restarts by itself with the cable still plugged in. Unplug the cable, turn off and back on: the input stays set and the message goes away.",
    ])

    s += [CondPageBreak(70 * mm), H("USB-C to TRS cable (no modification)")]
    s += [P("The UV-K5 V3 and UV-K1 have a USB-C port connected to the microcontroller. The CW firmware can read a paddle directly on the DP / DM data lines of this port, as simple logic inputs: "
            "it does not speak the USB protocol, it only reads the state of the lines. A cable that connects a standard TRS paddle plug directly to the data pins of the USB-C connector lets you use any off-the-shelf iambic paddle without opening the radio. "
            "The wiring is direct, with no resistor and no calibration.")]
    s += [Note("Important.", "This cable is <b>not</b> a “USB-C audio adapter” or any off-the-shelf USB-C to 3.5 mm jack adapter. It is a passive cable, with no electronics, that matches no standard cable: you have to make it.")]
    s += [Tab([
        ["USB-C line", "Paddle TRS plug", "Note"],
        ["DP (USB D+)", "tip (dit)", "usually the green wire in USB cables"],
        ["DM (USB D−)", "ring (dah)", "usually the white wire"],
        ["USB ground", "sleeve (common, ground)", ""],
    ], [2.2, 2.6, 3.2])]
    s += [P("Choose a USB Port input in CWkin. If D+ and D− are swapped because of non-standard colors, just choose the Reversed mode. "
            "The built-in USB functions (serial port…) do not work while the radio is in CW with a USB Port input; they come back when you leave that mode. The serial port on the headset jack keeps working.")]
    s += [Img("man_apex_cable.png", width=FW * 0.55, max_h=56 * mm, caption="Wiring of the USB-C to TRS cable (diagram from the original manual). See also sheet DIY18.")]
    s += [H("RF interference (RFI)")]
    s += [P("Tests show that this input works but is very sensitive to interference from the radio itself while transmitting, because of the electrical design of the USB port ground: "
            "transmission that does not stop after a key-down, or occasional sending of the other contact. If transmission gets stuck, <b>hold EXIT</b> to stop it. To avoid the problem:")]
    s += Bul([
        "keep the key cable short and shielded;",
        "use only the power you need: Medium causes far fewer problems than High;",
        "use a balanced antenna, or move the antenna away from the radio with a coax cable; one operator succeeded by adding a counterpoise (“rat tail”) to the antenna;",
        "radical fix: run a wire from the paddle ground (or the USB port ground / shield) to the radio's real ground, for example the antenna shield or the negative terminal on the back of the battery. The USB ground is not the radio ground, which partly explains the problem.",
    ])

    s += [CondPageBreak(70 * mm), H("The paddle hardware modification")]
    s += [P("UV-K radios were not designed to take a paddle directly in the 3.5 mm jack, but with a small modification and the firmware, they can read the paddle contacts directly. "
            "You have to open the radio (very easy on these models) and do a little soldering. The modification is reversible in theory, but it means removing two tiny SMD resistors, which will vanish as soon as they are unsoldered. "
            "You remove two resistors and add two wires; their positions differ a little between models.")]
    s += [Note("Warning.", "Opening the radio and soldering inside voids the warranty. The PTT of an external mic will no longer work; the internal mic works when the paddle is unplugged, but it is cut off when the paddle is plugged in: unplug the paddle for voice.")]
    s += Bul([
        "<b>Tools</b>: a standard pencil-type soldering iron is enough to remove the resistors without damaging nearby parts; conical, chisel or bevel tips are fine. A drop of solder on the tip helps if it is very fine.",
        "<b>Wires</b>: two wires about 50 mm and 80 mm long, of small gauge (about 22 AWG or thinner). The inner wires of the USB cable supplied with the radio are fine. Solid or stranded; with stranded wire, watch for stray strands that could cause a short circuit.",
    ])
    s += [Img("man_apex_schema.png", width=FW * 0.6, max_h=58 * mm, caption="Modification diagram (after MentalDetector, diagram from the original manual). Pin 23 / PB11 is SWDIO; its number differs on the UV-K5 V3 / UV-K1 microcontroller, but its role and the wire's solder pad are the same.")]
    s += [P("What each change does:")]
    s += Bul([
        "1. Removing <b>R72</b> disconnects the sleeve of the TRS jack from PTT: it becomes the key ground, created by driving the SERIAL_TX output low. Consequence: the PTT of an external mic no longer works.",
        "2. Removing <b>R70</b> disconnects the tip of the TRS jack from +3.3 V: without this, the dit input would not read correctly. Consequence: no more +3.3 V for an external mic.",
        "3. Adding the wire between the ring of the TRS jack and the <b>PB11</b> input: it creates the dah read input.",
        "4. Adding the wire between the tip of the TRS jack and the PTT input: it creates the dit read input.",
        "<b>“But isn't that the SWDIO line for SWD programming?”</b> Yes: this modification stops SWD from working (even in bootloader), because of too strong a pull on the line. To debug over SWD, remove the wire from the SWDIO pad. If you do not know what SWD is, do not worry about it.",
    ])

    s += [CondPageBreak(80 * mm), H("UV-K5 V3 modification")]
    s += [P("The board is marked V2.0. The resistors to remove and the wire positions are practically the same as on the older models. "
            "If the radio already has the older “straight key” modification, remove its wire first: the resistor removed then is one of those to remove here.")]
    s += [P("<b>Opening the radio</b>")]
    s += Bul([
        "1. Remove the battery, the volume knob and the antenna. No need to unscrew the nuts of the antenna connector and the volume knob.",
        "2. At the bottom rear edge, slide a thin flat screwdriver or a pry tool between the metal chassis and the plastic case, and lift. Do this face down, so the rubber keypad stays in the case without catching the screen. "
        "The chassis pivots up until you can pull it “down” and take the top part (volume and antenna) fully out of the case.",
        "3. Open the chassis by pivoting it; note the speaker wires and do not pull on them when you put the top half down.",
        "4. With your fingers or a non-metal tool, push inwards and upwards on the bottom left corner of the screen's plastic frame to free the tab that goes through the board. That corner lifts; by wiggling the frame slightly, the top right tab frees too, and the screen folds gently over the top of the board.",
    ])
    s += [P("<b>Modifying the radio</b>")]
    s += Bul([
        "1. Remove the two resistors shown in the photo. Heat each end in turn until it comes loose, or use a wide tip that heats the whole resistor at once. A small drop of solder on the tip helps transfer the heat.",
        "2. Fit the new wires where shown in the photos: wire 1 links the third solder blob on the left edge to the fourth blob in the center-right, counting from the headset jack; "
        "wire 2 links the highest of the four solder blobs of the headset jack to the third gold pad on the bottom right edge of the board.",
        "3. Route wire 2 to the right of the key pads, so it does not get in the way of pressing the keys.",
    ])
    s += [Img("man_apex_k5v3.png", width=FW * 0.8, max_h=92 * mm, caption="UV-K5 V3: resistors to remove (left) and wires to add (right). Photos from the original manual.")]

    s += [CondPageBreak(80 * mm), H("UV-K1 modification")]
    s += [P("Same principle as on the UV-K5, but the board is slightly different. Check that you really are working on a UV-K1 and reread the general notes above.")]
    s += Bul([
        "1. Remove the battery, the volume knob and the antenna.",
        "2. Remove only the two screws behind the battery, at the bottom edge of the case. The screws on the front and those near the battery release button do not matter.",
        "3. Pry up at the bottom edge of the case, between the plastic chassis and the inner metal back.",
        "4. Once lifted far enough, the metal part comes free of the plastic chassis and slides down. Slide it just far enough for the volume knob shaft to clear the top of the chassis, without moving it too far away yet.",
        "5. A thin flexible ribbon cable runs between the board (fixed to the metal back) and the front of the plastic chassis: do not fold or twist it too much, it can tear or damage its connector on the board.",
        "6. Once the metal back and board are free, set them beside the chassis or turn them over gently to see the ribbon connector. Opposite the ribbon entry, a locking “door” runs along the whole length of the connector: "
        "lift it gently from below to pivot it. The ribbon comes free and slides out of the connector; the two halves are now separated.",
        "7. Free the screen from the board by pushing the bottom left corner of the screen frame, near the board, with your fingers or a non-metal tool. That corner lifts; by wiggling the frame slightly, the top right corner frees too, and the screen folds gently towards the top edge, where a ribbon links it to the board.",
        "8. With the screen out of the way, remove the two resistors and fit the two wires as shown.",
        "9. Put the screen back starting with the top right corner tab, then the bottom left corner in its hole. A light inward push helps the tab seat without pressing on the screen.",
        "10. Look at the screen surface and clean it if needed: it will then be behind the window and you will not be able to remove fingerprints or dust.",
        "11. Bring the plastic chassis and the board together, connector door raised, slide the gold contacts of the ribbon into the connector and close the door.",
        "12. Put the metal back and board back into the plastic chassis, sliding the top part in first, then pressing on the bottom.",
        "13. Refit the two screws.",
    ])
    s += [Img("man_apex_k1.png", width=FW * 0.8, max_h=92 * mm, caption="UV-K1: resistors to remove (left) and wires to add (right). Photos from the original manual.")]
    s += [P("<b>After the modification</b>: choose a Port input in the CWkin menu and plug in a paddle. The Handkey input also works with a straight key plugged into the jack.")]
    return s


# ============================================================================ M04 Falcon
def m04():
    s = Fiche("m04", CH, "M04", "Falcon 4K manual",
              "Original manual of the Falcon firmware: key reference and detailed guide",
              "guide 3.0.0, English text")
    s += head([
        ["Firmware", "Falcon 4K v3.0.0 for Quansheng UV-K5 V3 and UV-K1, derived from Sonic, compatible with F4HWN v7 and UV Studio. Guide sheet: K12."],
        ["Manual", "“Falcon 4K v3.0.0 — Guide EN”, key reference and detailed guide (10 pages, 27 October 2026), written from the Falcon USER GUIDE and the firmware code."],
        ["Repository", "No public GitHub repository: firmware and guide are distributed directly by the author."],
        ["Author, licence", "P-E-lab, Apache 2.0 licence (repository github.com/P-E-lab/Falcon-firmware-UV-K1-K5v3, NOTICE file). Falcon derives from Sonic (Robby69400) and reuses F4HWN code. This manual follows guide 3.0.0; the current version is 3.1.1 (guide in the docs folder of the repository)."],
    ])
    s += [Note("Read this.", "The guide is a quick reference: always check the behavior on your radio.")]

    s += [H("What's new in this version")]
    s += [P("The list is titled “2.3.0-OA Changelog” in the v3.0.0 guide.", st_cap)]
    s += Bul([
        "<b>Single-file installation</b>: automatic installer, which installs then boots into Falcon.",
        "Compatible with F4HWN v7.0.0 and UV Studio v2.2.0: up to 64 applications.",
        "VOX function added to the menu.",
        "<b>Journal page</b> (short * in the history): 512 permanent entries, which log RX and TX events in VFO, VFO scan, Full Watch and Multilist Watch, with the memory names. "
        "Same memory area and same format as the F4HWN RF Log: entries can be read in both firmwares and extracted in UV Studio by booting into F4HWN.",
        "History shortcut for F1 / F2 / M Long in VFO: no receiving while viewing the history from the VFO; history scan and all its functions remain.",
        "<b>Full Watch</b> replaces Triple and Quad Watch, with 4 priority channels instead of 2: up to 6 channels watched with VFO A and B. F + 1 to F + 4 saves or removes a priority channel directly from the VFO. Faster receive detection.",
        "F + 4 to put a channel under monitoring is replaced by <b>F + EXIT</b>.",
        "PONSCR added to the menu: the radio's power-on screen or mode. PTT2 added to the programmable M Long shortcut.",
        "New yellowish LED color while scanning. New firmware architecture, cleaner code; flash memory: 91.50%.",
        "<b>Small fixes</b>: spectrum recording threshold tied to the DS value in Sentinel; MHz entry (5, 50 and 500 give 5, 50 and 500 MHz as expected); explicit decimal entry, including with four MHz digits such as 1000*0; "
        "visual artefacts removed during dual VFO entry; short EXIT (clear) and long EXIT (cancel) in the channel, band and list editors; name cursor placed on the last character; "
        "navigation inversion fixed in the editors and the Edit / New / Delete windows; a released long EXIT no longer triggers another action when leaving an editor; unified entry and clearing in the range editor; "
        "range arrows keep the interval width, respect the limits and no longer show a band name.",
    ])
    s += [H("Installation")]
    s += Bul([
        "<b>Main slot</b>: flash Falcon4K_v3.0.0-OA.bin with UV Studio in DFU mode, then wait for the automatic installation to finish after the restart.",
        "<b>Multiboot slot</b>: boot into F4HWN (or a UV Studio compatible multiboot firmware), delete the old Falcon slot if there is one, install Falcon in a free slot (or the same one), turn off, boot into Falcon and wait for the automatic installation to finish.",
        "Falcon v3.0.0 is tested with the F4HWN 7.0.0 memory layout. A future F4HWN update that changes it could disturb multiboot or UV Studio online applications.",
        "<b>Falcon applications supplied</b>: FGuide (all Falcon keys and shortcuts in one application) and FSystemInfos (Falcon-compatible system information).",
    ])
    s += [P("<b>Notation</b>: Long X = long press on X. F + X = short press on F, then on X. ◄ / ► = arrows. SK1 / SK2 = side keys (F1 / F2). F (#) opens the “Keys Infos” window on screens that offer it.")]

    s += [CondPageBreak(60 * mm), H("Key reference · 1. Main VFO keys")]
    s += [keys([
        ["0 to 9", "Enter a frequency (frequency mode) or a channel number (memory mode). Six digits = XXX.xxx MHz, confirmed automatically; MENU confirms earlier."],
        ["* (during entry)", "Inserts the decimal point (for example 1000 * 0 = 1000.0 MHz)."],
        ["◄ / ►", "Frequency mode: changes the frequency by the chosen step. Memory mode: steps through the channels, grouped by list."],
        ["MENU", "Opens the main menu. During entry: confirms the frequency."],
        ["EXIT", "Clears the last digit entered. Backlight off: the first press only turns it back on."],
        ["Long EXIT", "Starts a new entry (clears the current entry)."],
        ["Long 1", "Memory channel → frequency mode, on the same frequency with the same settings."],
        ["Long 2", "Switches VFO A ↔ B (DUAL, FULL WATCH and ML WATCH)."],
        ["Long 3", "Frequency mode ↔ memory mode."],
        ["Long 4", "Changes the step. In memory mode, the new step is saved in the channel."],
        ["Long 5", "WIDE / NARROW (narrow FM follows SetNFM)."],
        ["Long 6", "Changes transmit power (LOW 1 to 5, MID, HIGH)."],
        ["Long 7", "Turns Falcon mode on or off (SINGLE or DUAL)."],
        ["Long 8", "Squelch 1 → 9, in a loop. Level 0 and fine setting: Sql menu."],
        ["Long 9", "Backlight ON / OFF, or on demand."],
        ["Long 0", "Modulation FM → AM → USB."],
        ["Long MENU", "Action set in the “M Long” menu (default: flashlight; press again within 3 s to change mode)."],
        ["Long *", "On a memory channel: scans its list at normal speed, with the Monitor frequencies. A and B in frequency mode (DUAL): scans the range between A and B."],
        ["Long F", "Keypad lock (SetLck: keys only, or keys + PTT)."],
    ], fr=(2.0, 6.0))]
    s += [P("A long press on a digit cancels the current entry before acting. In SINGLE, Long 2 has no effect. In the status bar, SW / DW / FW / MW shows the receive mode (Single, Dual, Full Watch, ML Watch) and VX that VOX is on.", st_cap)]

    s += [CondPageBreak(60 * mm), H("2. F + key shortcuts")]
    s += [keys([
        ["F + MENU", "In frequency mode: creates a channel with the current settings. On a memory channel: EDIT / NEW / DEL CH. On a band slot (4067 to 4096): band actions (BND)."],
        ["F + EXIT", "Memory channels only: adds its frequency to or removes it from the Monitor group (“MONI ADD” / “MONI DEL”, 50 at most). No effect on an unsaved VFO frequency."],
        ["F + 0", "Enters or leaves FM radio."],
        ["F + 1 to F + 4", "Makes the displayed memory channel priority channel PRICH1 to PRICH4 (“CH PRI n”), or removes it if it already is."],
        ["F + 5", "Applications menu."],
        ["F + 6", "Opens Sentinel (LIST / BAND / RANGE, changed with key 6)."],
        ["F + 7 / 8 / 9", "Opens the spectrum in LIST / BAND / RANGE mode."],
        ["F + ◄ / ►", "Sets the VFO squelch threshold in dBm (SQLSCN). The value is shown for a moment."],
        ["F + SK1 / SK2", "Increases / decreases the step (saved in the channel in memory mode)."],
        ["F + *", "On a memory channel: fast scan (FastScan) of all eligible channels, except the Monitor group and bands. In frequency mode: fast scan from the VFO frequency, with its modulation, width and step."],
    ], fr=(2.0, 6.0), h=("Combination", "Action"))]
    s += [P("Press F briefly: the F icon appears, then press the key you want. Priority channels are used by Full Watch mode (detailed guide, section 2).", st_cap)]

    s += [H("3. Programmable side keys and M Long")]
    s += [P("Menus F1Shrt, F1Long, F2Shrt, F2Long (short / long press on SK1 and SK2) and M Long (long press on MENU). Available actions:")]
    s += [Tab([
        ["Action", "Effect"],
        ["NONE", "No action."],
        ["FLASHLIGHT", "Flashlight (ON, SOS, BEACON modes set in the LIGHT menu)."],
        ["POWER", "Changes transmit power."],
        ["MONITOR", "Opens the squelch while the key is held."],
        ["FM RADIO", "Enters or leaves FM radio."],
        ["LOCK KEYPAD", "Locks / unlocks the keypad."],
        ["FREQ / MEM", "Frequency mode ↔ memory mode."],
        ["MODE", "Changes the modulation."],
        ["PTT TOGGLE", "Changes PTT mode: hold to talk, or one press to transmit and one to stop."],
        ["WIDE NARROW", "WIDE / NARROW."],
        ["ScanLst Up / Dw", "Next / previous memory list."],
        ["RXMOD", "SINGLE → DUAL → FULL WATCH → ML WATCH (unavailable modes are skipped)."],
        ["SCAN / SCAN ALL", "Same functions as Long * and F + * in VFO."],
        ["PTT 2", "Transmits on the unselected VFO; the main PTT stays on the active VFO."],
        ["HISTORY", "Opens the history from the VFO, without listening; * switches to the Journal."],
        ["VOX", "Turns VOX on / off."],
        ["VFO A/B", "Switches VFO A ↔ B (not offered for M Long)."],
    ], [2.0, 6.0])]
    s += [P("Factory settings: F1 short = ScanLst Up, F1 long = MONITOR, F2 short = ScanLst Dw, F2 long = RXMOD, M Long = FLASHLIGHT.", st_cap)]

    s += [CondPageBreak(60 * mm), H("4. Spectrum and Sentinel")]
    s += [keys([
        ["1", "Skips the current reception (temporary, nothing is deleted)."],
        ["2", "Backlight ON / OFF. ON: follows BLTime and lights up on receive and on key presses. OFF: stays off until 2 is pressed again or the scan is reopened."],
        ["3", "Speed Normal ↔ FastScan."],
        ["5", "Detail screen for the current or last received frequency."],
        ["6", "LIST → BAND → RANGE in the current view."],
        ["7", "Saves the scanner settings."],
        ["9", "Opens the history."],
        ["0", "Changes the modulation for the scan session (channels and bands are not changed)."],
        ["* / F", "Spectrum: raises / lowers the squelch in dBm (dotted line). Sentinel: raises / lowers the relative squelch (values loop)."],
        ["◄ / ►", "Previous / next list or band. In RANGE: shifts the whole range by its own width."],
        ["SK1", "NORMAL → FREQ LOCK (stays on the last received frequency) → MONITOR (squelch open)."],
        ["SK2", "Blacklists the received frequency and resumes scanning."],
        ["MENU", "List or band choice; in RANGE, the SCANRANGE editor."],
        ["Long MENU", "Scanner parameters page (F (#) for help)."],
        ["PTT", "Transmits according to the PTT option: CHANNEL (VFO chosen before entering) or LAST RX (last received frequency). PTT 2 has its own option."],
        ["EXIT", "Back to the VFO."],
    ])]
    s += [P("The spectrum applies a dBm threshold on top of relative detection; Sentinel only uses relative detection. Each mode keeps its own settings and selections. Remember to press 7 to keep your settings.", st_cap)]
    s += [H("5. Choosing lists and bands")]
    s += [keys([
        ["◄ / ►", "Steps through the entries (selected entries are shown first)."],
        ["4", "Adds / removes the highlighted entry from the multiple selection."],
        ["MENU", "Selects only this entry and starts scanning."],
        ["Long MENU", "EDIT / NEW / DEL of the list or band."],
        ["*", "Select all / deselect all."],
        ["EXIT", "Starts scanning the multiple selection (empty: “SELECT A LIST” or “SELECT A BAND”)."],
        ["F (#)", "Keys Infos."],
    ])]

    s += [CondPageBreak(60 * mm), H("6. History")]
    s += [keys([
        ["9 (in the scanner)", "Opens the history: up to 200 detected frequencies, with the received code, duration, number of receptions and blacklist."],
        ["◄ / ►", "Selects an entry and listens to it with its modulation and width; scanning pauses."],
        ["MENU", "Menu: CLEAR HISTORY, CLEAR BLACKLIST, CLEAR NON BLACKLIST, SAVE HISTORY, SAVE HIST TO CH (run with MENU or 1)."],
        ["Long MENU", "Creates a pre-filled channel (frequency, step, modulation, width, code); MENU saves it."],
        ["*", "Switches to the Journal."],
        ["Long *", "Starts / stops scanning the history frequencies."],
        ["6", "Deletes the entry (a channel already saved is not touched)."],
        ["Long 1", "Sends the entry to the VFO in frequency mode, with its modulation, width and code, and closes the scanner."],
        ["SK2", "Adds / removes the entry from the blacklist."],
        ["SK1", "NORMAL → FREQ LOCK → MONITOR."],
        ["0", "Changes the modulation."],
        ["F (#)", "Keys Infos."],
        ["EXIT", "During history scan: stops it and stays on the page. Otherwise: back to the scanner or the VFO."],
    ], fr=(2.0, 6.0))]
    s += [P("Opened from the spectrum or Sentinel, the history is shown over the scanner, which keeps running: new entries arrive as long as none is selected. Opened from the VFO (HISTORY action), it listens to nothing: not in the background, not on the selected entry, and the LED stays off; "
            "only the history scan (Long *) listens. SAVE HISTORY keeps the history for later sessions; SAVE HIST TO CH copies all entries into free channels.", st_cap)]
    s += [H("7. Journal")]
    s += [keys([
        ["* (in the history)", "Opens the Journal; * goes back to the history."],
        ["◄ / ►", "Selects an entry."],
        ["F then ◄ / ►", "Goes to the newest or oldest entry."],
        ["MENU", "FILTER: ALL / RX / TX (active filter marked “&lt;====”, MENU confirms and goes back to the Journal). CLEAR JOURNAL clears everything after confirmation (SURE?, second press on MENU)."],
        ["Long MENU", "Saves the frequency in a channel (pre-filled editor)."],
        ["6", "Deletes the entry."],
        ["Long 1", "Sends the frequency to the VFO, with the saved settings."],
        ["EXIT", "Leaves (back to the scanner or the VFO)."],
    ], fr=(2.0, 6.0))]
    s += [P("The Journal keeps 512 entries in permanent memory, in the F4HWN RF Log format. It logs receptions of at least 1 s and the radio's transmissions in VFO and memory mode, including during scans started from the VFO, in Full Watch and in ML Watch. "
            "Spectrum and Sentinel receptions and transmissions are not included (they stay in the history). Each line shows the channel number and name (or the frequency), the S level or “TX” and the power, then the duration. "
            "A VFO line whose frequency exists in memory shows the first channel found. A dotted line marks each power-on. No scanning, no listening and no LED on this page.", st_cap)]

    s += [CondPageBreak(60 * mm), H("8. Falcon mode")]
    s += [Tab([
        ["Action", "How to"],
        ["Turn on", "Long 7 in SINGLE or DUAL: 3 green flashes. The backlight and flashlight turn off."],
        ["Turn off", "Short EXIT or Long 7: normal controls come back."],
        ["Switch A / B", "In DUAL, Long 2: 1 red flash = VFO A, 2 slower red flashes = VFO B."],
        ["Active keys", "Only PTT and Long 2 (in DUAL); all other keys are blocked."],
        ["Indications", "Receive: short green flash. Transmit: red LED, limited to 1 s."],
    ], [2.0, 6.0])]
    s += [H("9. FM radio")]
    s += [keys([
        ["F + 0 / EXIT", "Enters FM radio / goes back to the VFO."],
        ["◄ / ►", "Auto mode: next station. Manual mode: 0.1 MHz steps, wrapping at the band limits."],
        ["*", "Auto search ↔ manual tuning."],
        ["1 to 9", "Recalls a favorite (no effect if it is empty)."],
        ["Long 1 to 9", "Saves the station in that favorite (replaces the previous one)."],
        ["MENU", "Shows / hides the station name."],
        ["0", "Turns background VFO reception on / off; the FM radio keeps playing."],
        ["PTT", "Transmits on the radio VFO (never on the FM station), then FM listening resumes."],
    ])]
    s += [P("While listening to FM, actions that would change the radio VFO settings are blocked; the flashlight and other compatible actions remain available.", st_cap)]
    s += [H("10. Editors (channel, list, band)")]
    s += [keys([
        ["◄ / ►", "Previous / next field."],
        ["1 / 3", "Previous / next value. On NAME: moves the cursor."],
        ["4 / 6 (NAME)", "Scrolls through letters (hold to repeat)."],
        ["7 / 9 (NAME)", "Scrolls through space, digits and symbols."],
        ["Digits (frequency)", "Enter the frequency or offset, up to 5 decimals."],
        ["* (frequency)", "Inserts the decimal point. Enter all 5 decimals to avoid rounding to the step."],
        ["MENU", "Checks, saves and leaves. On an error, the editor stays open so you can correct it."],
        ["EXIT", "Clears the pending digit; otherwise, leaves without saving."],
        ["Long EXIT", "Leaves without saving."],
        ["F (#)", "Keys Infos (not in SCANRANGE)."],
        ["PTT", "Leaves without saving and transmits."],
        ["Long 4 / Long MENU", "In a list's channel list (EDIT LST): puts the channel in Monitor / opens it to manage it."],
    ], fr=(2.0, 6.0))]

    s += [CondPageBreak(60 * mm), H("Detailed guide · 1. Single and dual VFO")]
    s += [P("Each VFO works in frequency mode (free frequency) or memory mode. Long 3 switches between them, keeping the stored state; Long 1 copies the displayed channel exactly into frequency mode, with its settings. "
            "In DUAL, FULL WATCH and ML WATCH, Long 2 changes the active VFO (A or B). Direct six-digit entry works in both layouts. 5, 50 and 500 are confirmed as 5, 50 and 500 MHz; * inserts the decimal point for frequencies with four MHz digits (1000 * 0). "
            "In memory mode, the arrows step through the channels grouped by list, without renumbering the memory.")]
    s += [H("2. Full Watch and Multilist Watch")]
    s += [P("Set RxMode = FULL WATCH: the radio watches A, B and up to four priority channels (PRICH1 to PRICH4), six channels at most. ML WATCH scans the memory lists of A and B in the background.")]
    s += [Tab([
        ["Item", "Function"],
        ["PRICH1 to PRICH4", "Ordinary memory channels (not bands) or NONE. Set in the menu or with F + 1 to F + 4 from the VFO."],
        ["Display", "In Full Watch, the priority channels appear as numbered bubbles in the middle of the screen. ML WATCH shows no bubbles."],
        ["Receive", "A watched channel that receives moves onto the active VFO; the one it replaces stays in the watch cycle."],
        ["Long 2", "Changes the selected VFO A / B, without clearing the priorities."],
        ["Cycle", "Channels are checked one after the other, not at the same time: there is only one receiver."],
        ["Restrictions", "Falcon mode is only available in SINGLE and DUAL."],
    ], [2.0, 6.0])]
    s += [P("<b>Multilist Watch rules</b>")]
    s += Bul([
        "RXMOD cycles Single → Dual → Full Watch → ML Watch → Single; unavailable modes are skipped.",
        "With two different lists: list A → Monitor → PRICH1 → … → PRICH4 → list B → Monitor → PRICH1 → … → PRICH4, then it starts again. Each list keeps its position.",
        "If A and B are in the same list, it is scanned only once (by A).",
        "A memory with no list selects the channels with no list. Band slots and internal Monitor copies are excluded.",
        "A VFO in frequency mode brings no list; the other one can still be scanned. With no list at all, the radio goes back to Dual.",
        "Valid priorities that are not in the scanned lists are checked between the lists; a duplicate is checked only once.",
        "At rest, A and B show their original frequency. A reception shows the received channel on its VFO, then the display goes back when the reception ends.",
        "PTT always uses the selected VFO and its transmit settings, never the temporarily received channel.",
        "Switching VFO does not interrupt reception on the other one; acting on the receiving VFO, or EXIT, can interrupt it.",
        "SQLSCN sets the scan opening threshold; SQLHYS adds a hold margin of 0 to 8 dBm (opens at the threshold, closes below threshold − SQLHYS).",
        "Manual scan, spectrum, Sentinel, FM radio, menus and applications take priority; ML Watch resumes on returning to the VFO screen.",
        "Falcon mode is turned off when entering ML Watch. Scanning runs continuously in FastScan, without the Dual Watch power-saving cycle.",
    ])
    s += [H("3. Falcon mode")]
    s += [P("Discreet, battery-saving mode for simple RX / TX exchanges: backlight off, almost all keys blocked, indications by LED only. It uses the SINGLE or DUAL reception chosen.")]

    s += [CondPageBreak(60 * mm), H("4. Spectrum and Sentinel")]
    s += [Tab([
        ["Mode / view", "Description"],
        ["LIST", "Scans the channels of one or more lists. Each channel brings its modulation and step; the listening width comes from ListenBW."],
        ["BAND", "Scans one or more saved bands: limits, modulation and step."],
        ["RANGE", "Scans a temporary range; MENU opens SCANRANGE (FSTART, FSTOP, STEP, MOD, BANDW)."],
        ["Spectrum", "Full-width activity graph, with a footer (selected lists or bands, or the range limits)."],
        ["Sentinel", "Compact display: active frequency, progress or S-meter, last reception, counter. The timer counts the time since the last reception."],
        ["Normal / FastScan", "Key 3 changes the speed. FastScan measures the signal more briefly; the actual speed depends on the scan and the signals."],
    ], [2.0, 6.0])]
    s += [P("<b>Scans started from the VFO</b>: Long * scans the channel's list at normal speed; F + * scans all eligible channels in FastScan; in frequency mode, F + * starts from the VFO frequency with its settings. The VFO display is kept: "
            "1 skips the reception, SK2 blacklists the frequency, EXIT or another key stops the scan. With A and B in frequency mode, Long * scans the range between them; the blacklist of this scan is temporary and separate from the history one.")]
    s += [H("5. History and blacklists")]
    s += [P("The history keeps up to 200 scanner detections: frequency, received code, blacklist, duration and number of receptions. VFO receptions in SINGLE, DUAL or FULL WATCH are not added to it: they go to the Journal. "
            "SK2 toggles the blacklist, Long MENU creates a pre-filled channel, Long 1 sends the entry to the VFO.")]
    s += [H("6. RX / TX Journal")]
    s += [P("The Journal is a permanent log of the radio's activity (key reference, section 7). It shares the F4HWN RF Log format: its entries remain readable under the F4HWN firmware. The ALL / RX / TX filter in the menu limits the display without deleting anything.")]
    s += [H("7. VOX")]
    s += [P("VOX menu: OFF or levels 1 to 10. VOX works in FM and shows “VX” in the status bar; a side key can toggle it with the VOX action. Sensitivity also depends on the mic gain (Mic menu): "
            "if key clicks trigger short transmissions, lower Mic or choose another VOX level.")]

    s += [CondPageBreak(60 * mm), H("8. Channel, list and band editors")]
    s += [P("<b>Create or edit a channel</b>: from a VFO in frequency mode, F + MENU creates a channel with the current settings. From a memory, F + MENU offers EDIT CH, NEW CH and DEL CH: choose with the arrows and confirm with MENU (DEL asks for a second confirmation). "
            "A new channel assigned to a list is placed after that list's channels if there is room left.")]
    s += [Tab([
        ["Field", "Function"],
        ["LIST and NAME", "List membership (or BAND / MONITOR destination when offered) and channel name (7 characters; lists: 6, bands: 8)."],
        ["STEP and FREQ", "Step and receive frequency. An incomplete entry may be rounded to the step; 5 decimals keep the exact value."],
        ["MOD and BAND", "FM, AM or USB, then WIDE / NARROW width."],
        ["POWER", "LOW 1 to 5, MID or HIGH (actual power depends on calibration and frequency)."],
        ["OFFSET", "Transmit offset and direction OFF, + or −."],
        ["CTCSS RX / TX", "OFF or a subtone, separately for receive and transmit; replaces a DCS code in the same direction."],
        ["DCS RX / TX", "OFF or a normal / inverted DCS code, separately for RX and TX; replaces a CTCSS subtone in the same direction."],
    ], [2.0, 6.0])]
    s += [P("<b>Create or edit a list</b>: in the spectrum or Sentinel LIST mode, MENU opens the selection; Long MENU offers EDIT LST, NEW LST and DEL LST. NEW asks for a free number from 1 to 25 and a name of 6 characters at most. "
            "Changing a list's number moves its channels there without changing their frequencies. DEL LST deletes the list and its channels, after confirmation. In EDIT LST, Long 4 puts a channel in Monitor or removes it, Long MENU opens it to manage it.")]
    s += [P("<b>Create or edit a band</b>: in the spectrum or Sentinel BAND mode, Long MENU in the selection offers EDIT BND, NEW BND and DEL BND. The same actions open with F + MENU on memories 4067 to 4096, which hold the 30 band definitions.")]
    s += [Tab([
        ["Field", "Function"],
        ["Slot and NAME", "Band slot and optional name (8 characters). A new band needs a free slot."],
        ["STEP", "Scan step."],
        ["FSTART / FSTOP", "Valid receive limits, FSTOP strictly higher than FSTART."],
        ["MOD / BANDW", "Modulation and width used to scan the band."],
        ["Save / delete", "MENU saves. DEL BND asks for confirmation and does not delete the channels inside the band."],
    ], [2.0, 6.0])]
    s += [P("<b>Temporary range (SCANRANGE)</b>: in RANGE, MENU opens SCANRANGE: FSTART, FSTOP, STEP, MOD and BANDW. The arrows change field, 1 / 3 change the values, MENU applies the range. EXIT first clears the pending digit, then cancels.")]
    s += [P("<b>Monitor frequencies and priority channels</b>: on a memory channel, F + EXIT makes a Monitor copy in a free slot, keeping the original channel's list; a second F + EXIT removes it. The group holds 50 frequencies at most (“MONI FULL”), depending on free space; "
            "band slots cannot be added to it. Turn on MONITOR CH in the scanner parameters to include it in scans. F + 1 to F + 4 assign the displayed channel to PRICH1 to PRICH4 in the same way.")]
    s += [H("9. FM radio")]
    s += [P("Enter with F + 0 or a side key set to FM RADIO. Nine favorites, separate from the radio channels, auto search or 0.1 MHz steps, station name and reception measurements. VFO reception can stay active in the background (key 0).")]

    s += [CondPageBreak(60 * mm), H("10. Falcon-specific menus")]
    s += [Tab([
        ["Menu", "Function"],
        ["RxMode", "SINGLE, DUAL, FULL WATCH or ML WATCH."],
        ["PRICH1 to PRICH4", "Priority channels for Full Watch and ML Watch."],
        ["F1Shrt … M Long", "Actions of the side keys and of the long press on MENU (key reference, section 3)."],
        ["POWER", "Power LOW 1 to 5, MID or HIGH."],
        ["Sql / SQLSCN / SQLHYS", "Squelch in levels (fixed VFO); opening threshold in dBm for the VFO and its scans; hold margin of 0 to 8 dBm."],
        ["VOX", "OFF or levels 1 to 10."],
        ["Roger / AUROG", "End-of-transmission beep (OFF, STARWARS, R2D2, FALCON, ROGGER, OURO); automatic Roger transmission every 10 s, 30 s, 2, 5, 10 or 30 min."],
        ["Tone", "OFF or 1750 Hz: SK2 sends the tone while transmitting."],
        ["LIGHT", "Flashlight mode: ON, SOS, BEACON, OFF."],
        ["SetCtr / SetVol / SetMet", "Screen contrast; receive volume; S-meter style."],
        ["BatTyp", "Battery model and capacity (UV-K1 / UV-K5)."],
        ["ListenBW FM / AM", "In the scanner parameters: FM listening width (25k / 12.5k / 6.25k) and AM (Wide / Narrow)."],
        ["PONSCR", "The radio's power-on screen or mode (new in this version)."],
    ], [2.2, 5.8])]
    s += [H("Annex: differences from Sonic")]
    s += [Tab([
        ["Topic", "In Falcon"],
        ["Ultra Watch", "Becomes Sentinel, with LIST / BAND / RANGE and a compact display."],
        ["Scan access", "F + 7 / 8 / 9: LIST / BAND / RANGE spectrum; F + 6: Sentinel. The SPECTRUM / ULTRA WATCH / SMOOTH SPECTRUM cycle and the view change with key 8 are removed."],
        ["History", "Compact lines, Keys Infos; Long * scans, MENU opens the actions, Long MENU creates a channel, 6 deletes, SK2 handles the blacklist. Close Call and the old shortcuts are removed."],
        ["Lists and bands", "25 lists (6-character names) and 30 bands (8 characters) in memories 4067 to 4096."],
        ["VFO entry", "Direct six-digit entry in single and dual VFO; Long 1 copies the memory, Long 3 toggles frequency / memory."],
        ["Navigation", "Memories grouped by list, without renumbering the memory."],
        ["RF filters", "F4HWN FM and AM Narrow profiles for the UV-K1; scanner-specific AM listening filter."],
        ["Display", "CTCSS / DCS codes shown instead of AM / FM when useful; F4HWN-style screen refresh."],
        ["Startup", "The radio restarts on the VFO; the welcome screen shows the battery and the processor temperature."],
        ["Additions", "On-radio editors, Full Watch, ML Watch, Falcon mode, Monitor group, ListenBW AM, menus SetVol, AUROG, POWER, SetMet, LIGHT and Tone."],
    ], [2.0, 6.0])]
    return s


