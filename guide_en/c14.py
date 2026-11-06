# -*- coding: utf-8 -*-
"""Chapter 9: one sheet per firmware (28 to 33)."""
from lib import *
import cap

_sec = cap.sections(cap.capture("c10", "body"))
_ORDER = list(_sec.keys())


def _tab(names, pos, i=0):
    """Table i of a c10 section, found by its title (English or French) or, failing that, by its position."""
    name = next((n for n in names if n in _sec), None)
    if name is None:
        name = _ORDER[pos]
    return [x for x in _sec[name] if x[0] == "T"][i][1]


PAVE = _tab(("Keypad", "Pavé numérique"), 2)
CMD = _tab(("Control keys", "Touches de commande"), 3)
SPEC = _tab(("In the spectrum and Sentinel (Falcon)", "Dans le spectre et Sentinel (Falcon)"), 4)
SONIC1 = _tab(("Sonic V75: different keys", "Sonic V75 : touches différentes"), 5, 0)
SONIC2 = _tab(("Sonic V75: different keys", "Sonic V75 : touches différentes"), 5, 1)
CW = _tab(("NR7Y CW (Apex?): CW keys", "NR7Y CW (Apex ?) : touches CW"), 7)

LEGEND = ("<b>Long</b> = long press; <b>F +</b> = F key (or F #) then the key. SK1 / SK2 = side keys. "
          "UP / DOWN is called LEFT / RIGHT on the UV-K1, depending on the SetNav setting (hidden menu 76 / 77).")


def col(rows, c, head):
    return [[head if i == 0 else r[0] if False else r[0], r[c]] if i else [rows[0][0], head] for i, r in enumerate(rows)]


def keys(rows, c, head):
    out = [[rows[0][0], head]]
    out += [[r[0], r[c]] for r in rows[1:]]
    return out


def ident(rows):
    return [H("In short"), Tab([["Item", "Detail"]] + rows, [2.0, 6.0])]


def notes(n=6):
    return NotesBox(n, "Personal notes (versions, settings, tips)")


def story():
    s = []

    # ---------------------------------------------------------------- 28 Fusion
    s += Fiche("k09", 9, "K09", "Fusion firmware (F4HWN)", "The reference firmware: keys, spectrum, UV Studio", "checked online")
    s += ident([
        ["Origin", "Project by Armel (F4HWN) and muzkr for the UV-K1 and UV-K5 V3."],
        ["Repository", "github.com/armel/uv-k1-k5v3-firmware-custom (CHIRP driver: github.com/armel/uv-k5-chirp-driver)"],
        ["Tools", "UV Studio (flash, calibration, Live Viewer), CHIRP driver shipped with each release."],
        ["Strengths", "Spectrum F + 5 (sheet K08), APRS, hidden menu 76 / 77 (SetNav). It is the base of Labs, GOGUFW, Apex and Falcon."],
        ["Editions (since v6.0.0)", "<b>Fusion</b>: reference edition, recommended for beginners and everyday use. <b>FieldOps</b>: Fusion plus RescueOps, Fox Hunt and Beacon, for fox hunting (ARDF), SOTA / POTA and emergency communications. <b>Transfer</b>: Fusion plus AirCopy and Beam, to clone channels from one radio to another (club, cable, full flash). <b>Labs</b>: experimental edition with the overlay apps (sheet K11). Fusion no longer contains AirCopy / Beam, RescueOps, Fox Hunt / Beacon or Breakout: they are in the other editions."],
        ["Multiboot (since v6.0.0)", "The external flash keeps a “Main” backup of the first firmware installed and <b>four firmware slots</b>, each with its own configuration bank (SetCfg menu). Turn the radio off, hold MENU while switching on, release when the multiboot screen appears: UP / DOWN selects, MENU restores, EXIT quits without changes. <b>Never cut the power during a restore.</b>"],
        ["Version", "<b>6.3.0</b> (latest release in the repository, checked on 3 November 2026), in four editions: Fusion, FieldOps, Labs and Transfer. Check the latest version before flashing."],
        ["V7 (in preparation)", "From the repository's feature_update_v7 branch, read on 3 November 2026, to be confirmed at release: <b>64 app slots</b> (48 in 6.x); a 16 KB area per firmware slot for fonts and menu texts; new Block font and <b>SetFnt</b> menu (12 font combinations); <b>SetRxG</b> menu (receive noise gate) and a fix for the BK4829 compander; choosing an app by its number on the keypad; resuming the running app after power-off; top white LED used as an indicator; K1Viewer remote display on M5Stack (sheet K22). All menu settings: sheet K10."],
    ])
    s += [Sp(3), Note("Reading the tables.", LEGEND)]
    s += [H("Keypad"), Tab(keys(PAVE, 1, "Fusion (F4HWN): long press, then F +"), [1.0, 7.0])]
    s += [H("Control keys"), Tab(keys(CMD, 1, "Fusion"), [1.2, 6.8]), Sp(2),
          P("SetLck: KEYS locks the keypad; KEYS + ACTIONS also locks the side-key shortcuts and M Long; KEYS + PTT locks transmitting; KEYS + ACTIONS + PTT locks everything.", st_cap)]
    s += [Sp(3)] + notes(5)
    s += [P("Source: F4HWN wiki (Button functions).", st_cap)]

    import cmenu as _cmenu
    s += _cmenu.story()

    # ---------------------------------------------------------------- 29 Labs
    s += Fiche("k11", 9, "K11", "Labs firmware (F4HWN): overlay apps", "F + 7 launcher and apps installed with UV Studio", "guide")
    s += ident([
        ["Origin", "Experimental edition by F4HWN (introduced with v6.0.0): apps stored in external flash and loaded into RAM at launch."],
        ["Repository", "github.com/armel/uv-k1-k5v3-firmware-custom (same repository as Fusion)"],
        ["Launching", "F + 7 opens the app launcher. First set the receive VFO (modulation, frequency), then launch the app."],
        ["Installation", "Apps installed with UV Studio (sheet K03, Apps page). They usually need firmware 6.3.0 or later and the matching app version: an app is compiled for a specific firmware version."],
        ["API level", "Each app declares the level of services it needs: 1 (v6.0.0), 2, 3 (v6.3.0), <b>4 (v7)</b>. Level 4 adds reading memory channels and scan lists, per-app transmit power and the GPS position of a K1Viewer (sheet K22). An app of level 1 to 3 also works on v7; a level 4 app, such as ChannelBook, is refused on 6.3 (“This app requires API level 4”)."],
        ["Common keys", "<b>NAV</b> = UP / DOWN on the UV-K5 V3, LEFT / RIGHT on the UV-K1. <b>F then X</b> = F then the key, usually the reverse action. <b>EXIT</b> quits every app."],
        ["Transmitting", "Apps marked “TX” send a signal: an amateur radio callsign or authorized use is required."],
    ])
    import c15 as _c15
    _rows = [["Sheet", "Apps"], ["K17", "Alphabetical list of all apps and what they do"]]
    for _k, _names in zip(_c15.SHEET_KEYS, _c15._chunks()):
        _rows.append([_k, ("Panels (screen, keys, role): " if _k == "K18" else "") + ", ".join(_c15._title(n) for n in _names)])
    _rows.append(["K21b", "User apps: " + ", ".join(c[1] for c in _c15.COMMUNITY)])
    s += [H("Where to find each app"), Tab(_rows, [1.0, 7.0]), Sp(2),
        P("Games are not covered. Labs keys depend on the version of the installed app.", st_cap), Sp(3)]
    s += notes(5)

    # ---------------------------------------------------------------- 30 Falcon
    s += Fiche("k12", 9, "K12", "Falcon firmware", "Spectrum, Sentinel, Full Watch, multi-list watch, log, FM radio", "user guide 3.0.0")
    s += ident([
        ["Repository", "github.com/P-E-lab/Falcon-firmware-UV-K1-K5v3 (since 2 November 2026), author P-E-lab, Apache 2.0 licence, full sources, attributions in the NOTICE file. The English user guide is in the docs folder."],
        ["Version", "<b>Falcon 4K v3.1.1</b> (5 November 2026; file Falcon4K_v3.1.1-OA.bin). UV-K5 V3 and UV-K1. Derived from Sonic, compatible with F4HWN v7 and UV Studio (up to 64 apps). New in 3.1.1: MESSAGES page in the history (replaces the RX / TX log), MESSAGES and FMESSAGE shortcuts, REVERSE function, SetRxG menu, general menu sorted by category, tones and power levels aligned on F4HWN v7. What follows comes from guide 3.0.0: to be reviewed against guide 3.1.1."],
        ["Installation", "Main slot: flash the file with UV Studio in DFU mode, then wait for the automatic installation to finish after the restart. Multiboot slot: boot on F4HWN, delete the old Falcon slot if there is one, install Falcon in a free slot, switch off, boot on Falcon and wait for the installation to finish. Tested with the F4HWN 7.0.0 memory layout: a future update that changes it could disrupt multiboot or UV Studio's online apps."],
        ["Apps supplied", "FGuide (Falcon keys), FSystemInfo (system information), FCatch (nearby transmitter capture, 17-entry history), FMessage and FMessageOption (messaging between radios, install both), FMorse (Morse by torch or radio), FirstAid (first aid ERC 2025, CPR metronome), FSurvival (survival, SOS torch beacon), FSnake (game). Started with F + 5 in Falcon."],
        ["Strengths", "Spectrum and Sentinel (LIST, BAND, RANGE), history of 200 detections, RX / TX log of 512 entries (F4HWN RF Log format), Full Watch (A, B and 4 priority channels) and Multilist Watch, discreet Falcon mode, VOX, FM radio. Full translated manual: “Man” edition of the guide."],
    ])
    s += [H("For listening"), Tab([
        ["Action", "Keys (VFO)"],
        ["Spectrum LIST / BAND / RANGE", "F + 7 / F + 8 / F + 9; Sentinel: F + 6"],
        ["Scan the channel's list / all memories (fast)", "Long press on * / F + *"],
        ["Scan between two free frequencies (VFO A and B)", "Long press on * when A and B are free"],
        ["Monitor a frequency (Monitor group)", "F + EXIT on a memory channel (up to 50)"],
        ["Full Watch or multi-list watch", "Menu RxMode = FULL WATCH or ML WATCH; priority channels PRICH1 to PRICH4 (F + 1 to F + 4)"],
        ["RX / TX log", "In the history (F + 6 then 9, or HISTORY action), * key"],
        ["Squelch threshold in dBm", "SQLSCN and SQLHYS menus, or F + left / right"],
        ["FM broadcast radio", "F + 0; nine favorites, long press 1 to 9 to save"],
        ["Falcon mode (discreet, backlight off)", "Long press on 7 in SINGLE or DUAL"],
    ], [4.2, 3.8])]
    s += [H("Keypad and controls"), Tab(keys(PAVE, 2, "Falcon: long press, then F +"), [1.0, 7.0]), Sp(3),
          Tab(keys(CMD, 2, "Falcon (in addition to Fusion)"), [1.2, 6.8])]
    s += [H("In the spectrum and Sentinel"), Tab(SPEC, [1.6, 6.4]), Sp(2),
          P("In the spectrum and Sentinel, 9 opens the history, SK1 locks or opens the audio, SK2 blacklists the frequency. Keys taken from the Falcon 4K v3.0.0 user guide.", st_cap), Sp(3)]
    s += notes(5)

    # ---------------------------------------------------------------- 31 Sonic
    s += Fiche("k13", 9, "K13", "Sonic firmware (Robby69400)", "Fast spectrum, ULTRA WATCH, history and close call", "manual")
    s += ident([
        ["Origin", "Fork of F4HWN with code from NTOIVOLA, egzumer and Dual Tachyon. Sonic 1K and 4K versions. UV-K1 (USB-C) and RS232 versions."],
        ["Repository", "github.com/Robby69400/Sonic (files in the .DOWNLOAD_HERE folder: f4hwn.sonic1k / sonic4k, CHIRP drivers for 1024 and 4096 channels, manual)"],
        ["Version", "<b>V75</b> (released on 4 November 2026: close call exit fixed, font reworked; V74 of 2 November: font and spectrum), manual V72. Multiboot compatible with Fusion: 5 slots, each with its own settings profile."],
        ["Strengths", "Spectrum at ~300 channels/s with 50 scan lists and 50 custom bands (CHIRP), ULTRA WATCH ~600 channels/s, history of 200 detections, close call, no hidden menu."],
        ["Limits", "No apps; logo and calibration must be handled with F4HWN."],
        ["Reset", "Switch on while holding PTT + SK2 (warning screen, hold for 4 seconds)."],
        ["LED", "Red when transmitting, green when receiving, flashing yellow during a scan or a close call."],
    ])
    s += [H("Main screen"), Tab(SONIC1, [2.6, 5.4])]
    s += [H("In the spectrum / ULTRA WATCH"), Tab(SONIC2, [2.6, 5.4]), Sp(3)]
    s += notes(4)
    s += [P("Source: Sonic V72 manual and repository README (firmware V75, checked on 4 November 2026).", st_cap)]

    # ---------------------------------------------------------------- 32 GOGUFW
    s += Fiche("k14", 9, "K14", "GOGUFW firmware", "FSK Messenger between radios, HEARD, Range Check", "checked online (README 3.6.0)")
    s += ident([
        ["Origin", "Fork of F4HWN 6.3.0, with some of the services and fixes of F4HWN 7.0, for the UV-K1 and UV-K5 V3 (PY32F071 and BK4829 only). Stable version: <b>3.6.0</b> (4 November 2026)."],
        ["Repository", "github.com/Gogu-Qs/GOGUFW-UV-K1-Messenger (release v3.6.0)"],
        ["Messenger", "FSK text messages between GOGUFW radios."],
        ["Other functions", "HEARD, Auto Check, Range Check, CALLTX (melodies), RF Log Lite, Full Watch, named FM memories."],
        ["3.6.0 files", "GOGUFW-v3.6.0.bin and multiboot version, CHIRP module Gogufw_3.6.0_chirp_module.py (1024 memories, same channel fields as the 3.3.5 module), Apps.zip, and the apps FMVFO.app, FMMemory.app (FM radio, install both) and Search.app (frequency and tone search, F + 4 / F + *)."],
        ["Updating", "From 3.3.1 to 3.3.5: flash 3.6.0, then <b>reinstall FMVFO.app and FMMemory.app together</b> (they have changed); Search.app (1.5) has not changed. The other apps remain compatible. Very old GOGUFW apps (experimental APIs 4 to 9, before 3.3.1) are refused. Image of 120,028 / 120,832 bytes. Back up with CHIRP before updating."],
        ["Apps", "48 app slots in external flash memory, installed from the Apps page of UV Studio; multiboot in the official F4HWN format. Since 3.6.0, <b>official F4HWN API 4</b> (the one in Fusion v7): memory access, per-app transmit power, GPS position slot (still without a real position: apps use their saved position)."],
        ["New in 3.6.0", "VFO spectrum from 16 to <b>2048 samples</b> (much wider band observed); <b>SetRxG</b> setting (BK4829 receive audio gate, from F4HWN 7.0: turning it off lets weak modulations through, with more hiss); compander fixed; FM: status bar always visible and keypad lock with F long; Messenger: an AUTO CHECK that cannot transmit stops and says so, with a “dit, diit” alert at 650 Hz."],
    ])
    s += [H("Shortcuts (README 3.6.0)"), Tab([
        ["Function", "Shortcut"],
        ["Messenger", "F + MENU (or a side key assigned to MESSENGER)"],
        ["HEARD / Range Check", "F + 7"],
        ["CALLTX (call melody)", "F + 9"],
        ["FM radio", "F + 0; needs FMVFO.app and FMMemory.app"],
        ["Frequency / tone search", "F + 4 / F + *; needs Search.app"],
        ["Spectrum", "F + 5"],
        ["Forced backlight", "F + 8: always on, always off, setting saved"],
        ["Keypad lock", "F long"],
        ["RF Log Lite", "side key assigned to RF LOG"],
        ["Multiboot", "MENU held at power-on"],
    ], [2.6, 5.4])]
    s += [Sp(3)] + notes(7)

    # ---------------------------------------------------------------- 33 Apex
    s += Fiche("k15", 9, "K15", "Apex firmware (NR7Y CW)", "Morse firmware: iambic keyer, Code Practice, RIT / XIT", "online docs")
    s += ident([
        ["Origin", "CW (Morse) firmware by NR7Y, based on Fusion (F4HWN). UV-K1 and UV-K5 V3."],
        ["Name", "The project documentation calls it “NR7Y CW Firmware” and does not mention “Apex”."],
        ["Repository", "github.com/briand/uv-k1-k5v3-firmware-custom (docs: briand.github.io/cw-firmware-docs)"],
        ["Version", "<b>v1.4</b> (latest release in the repository, checked on 1 November 2026): nr7y.k1-k5v3.v1.4.bin and CHIRP module of the same version. Repository: “NR7Y CW mod for F4HWN Fusion”."],
        ["New in 1.4", "From the repository history: adjustable RIT / XIT (* key in CW); adjustable return-to-receive delay (break-in); end beep (roger) assignable to a key; callsign drills with Farnsworth spacing; new prosigns (SOS, QSO); wider sidetone volume range; 6k / 2k filter display; FM radio enabled and FM channels in the CHIRP module; SetNav setting fixed."],
        ["External paddle", "With a hardware modification, or with a special USB cable without modification. Paddle to build: sheet DIY18."],
        ["Functions", "Automatic iambic keyer (modes A, B, Ultimatic, Bug), paddle on PTT / Side1 or external (with or without hardware modification), macros recorded with the keyer, Code Practice mode (lamp option) and callsign drills with Farnsworth spacing, CW speed popup, end-of-transmission beep (roger) fixed, time limit if the keyer stays stuck, RIT / XIT and quick CW actions on the side keys."],
        ["Licences", "Firmware Apache 2.0; documentation CC BY-NC-SA 4.0."],
    ])
    s += [H("Flashing and setting up CHIRP"),
          P("1) Back up the calibration (file name = the radio's serial number). 2) Switch on while holding PTT (LED on, black screen). 3) Flash with Armel's UVTools2 or n7six's Multi-firmware tool (K1 / K5 v2 mode); the LED flashes at the start of the update.")]
    s += [P("<b>CHIRP-next</b>: enable Help > Developer Mode (once), then File > Load Module with the module of the same version as the firmware. Radio > Download from radio: vendor Quansheng, model “UV-K1 & UV-K5 V3 (F4HWN Fusion)”, NR7Y variant. The module is only loaded for the session: load it again every time you open CHIRP. The built-in Quansheng models do not handle the CW settings. A recent module refuses to write to a firmware that is too old: flash first.")]
    s += [H("CW keys"), Tab(CW, [2.0, 6.0]), Sp(3)]
    s += notes(5)
    import csifw as _csifw
    s += _csifw.fw()
    return s
