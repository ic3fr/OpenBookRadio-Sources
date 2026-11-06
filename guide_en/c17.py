# -*- coding: utf-8 -*-
"""Sheets 20 (Meshtastic) and 21 (MeshCore)."""
from lib import *


def story():
    s = []
    # ==== Meshtastic
    s += Fiche("20", 4, "20", "Meshtastic", "LoRa mesh network: principle, roles, EU 868 MHz settings, getting started", "checked online")
    s += [Note("In short.",
               "Meshtastic is a free firmware that turns a small LoRa board (Heltec, LilyGO T-Beam or T-Deck, RAK, Seeed XIAO) into a messenger with no Internet and no cell tower, controlled from a phone. "
               "Each board is a node: it sends its own messages and relays those of others. It does not talk to MeshCore (sheet 21), even though both use the same LoRa modulation. "
               "In Europe it lives in the SRD sub-band 869.4 - 869.65 MHz, next to the 868 MHz sensors of sheet 19."),
          Sp(3), Kpi([("869.5 MHz", "center of the EU sub-band (869.4 - 869.65)"), ("10 %", "max. transmit time"), ("27 dBm", "max. power (500 mW)"), ("3 / 7", "hops default / maximum")]), Sp(3)]
    s += [Img("mesh_principe.png", width=FW * 0.8)]
    s += [H("How a message travels"), Img("mt_flood.png", width=FW * 0.8)]
    s += Bul([
        "<b>Managed flooding</b>: a node that hears a new packet rebroadcasts it once, unless it has already heard another node do so. The further a node is from the sender (weak signal), the sooner it rebroadcasts, so the packet moves forward quickly.",
        "<b>Hop limit</b>: 3 by default, 7 maximum. Each relay removes one hop; at zero, the packet is received but no longer rebroadcast. Raising the limit loads the network: keep 3 unless you really need more.",
        "<b>Direct messages</b>: since 2.6, the first message to a contact is flooded to learn the route; later ones follow the learned neighbor, which reduces congestion.",
        "<b>Encryption</b>: each channel is AES-encrypted with a key (PSK) shared by all its members; the default channel has a public key known to everyone. Direct messages use public-key encryption (to be checked for your version).",
    ])
    s += [H("Node roles (Device Role setting)"), Tab([
        ["Role", "Behavior", "Use for"],
        ["CLIENT", "Relays a packet only if nobody else did", "Normal use with the phone (default)"],
        ["CLIENT_MUTE", "Takes part but does not relay", "Nodes that must not load the network"],
        ["CLIENT_BASE", "Relays traffic from favorite nodes", "Well-placed node (roof, attic) for your other nodes"],
        ["ROUTER", "Infrastructure relay: rebroadcasts each packet once, visible in the list", "Strategic high point, sparingly"],
        ["ROUTER_LATE", "Rebroadcasts after all the others", "Covering a local dead spot"],
        ["REPEATER", "Like ROUTER but hidden; deprecated since 2.7.11", "Not recommended for new installations"],
        ["TRACKER / SENSOR", "Priority to position / telemetry", "Tracking a person or an object; low-power measurements"],
        ["TAK, TAK_TRACKER, LOST_AND_FOUND, CLIENT_HIDDEN", "Special cases: ATAK, finding a device, discretion", "Special uses"],
    ], [1.5, 3.9, 2.6]), Sp(2),
        P("Too many routers degrade a network: one good high point is better than ten routers at ground level.", st_cap)]
    s += [H("Settings in Europe"), Tab([
        ["Region", "Frequencies", "Transmit time", "Max. power"],
        ["EU_868", "869.4 - 869.65 MHz", "10 %", "27 dBm"],
        ["EU_N_868", "869.4 - 869.65 MHz (narrow channel)", "10 %", "27 dBm"],
        ["EU_866", "865.6 - 867.6 MHz", "2.5 % (10 % for ROUTER and ROUTER_LATE)", "27 dBm"],
        ["EU_433", "433.0 - 434.0 MHz", "10 %", "10 dBm"],
    ], [1.2, 3.0, 2.2, 1.6]), Sp(2),
        Tab([
        ["Setting", "Value and remark"],
        ["Modem preset", "LONG_FAST by default (250 kHz, SF 11, CR 4/5). Scale from SHORT_TURBO (fast, short range) to LONG_MODERATE / LONG_SLOW (slow, long range). The “TURBO” presets (500 kHz) are restricted depending on the region"],
        ["Narrow presets", "NARROW_FAST / SLOW (62.5 kHz) for EU_N_868; LITE_FAST / SLOW (125 kHz) for EU_866; TINY (15.6 kHz) reserved for 2 m ham regions and boards with a TCXO"],
        ["Frequency slot", "If 0, derived from the primary channel name. All nodes must use the same slot"],
        ["Hop limit / power", "3 hops; power 0 = the region's default legal maximum"],
    ], [2.0, 6.0]), Sp(2),
        P("Nodes must share the same region, preset, slot and channel key to talk to each other. The power shown by the firmware is a software ceiling, not the legal limit in your country.", st_cap)]
    s += [Img("duty10.png", width=FW * 0.72)]
    s += [H("Getting started"), Img("mt_setup.png", width=FW * 0.8)]
    s += Bul([
        "Flash the board with the web tool at meshtastic.org, set the <b>region</b> (until it is set, the node does not transmit), then pair the Android or iOS app over Bluetooth.",
        "Never power a board without its antenna: the transmit stage can be damaged. Quarter-wave antenna for 869 MHz: see sheet 1.",
        "Boards with an nRF52 processor (RAK4631) use the least power; ESP32 boards (Heltec V3) are cheaper but drain faster.",
        "Privacy: position and telemetry broadcasts use airtime. Keep long intervals; in public, avoid showing your exact position.",
    ])
    s += [H("What changes with 2.8 (preview version seen online)")]
    s += Bul([
        "New nodes in the United States: default preset LONG_TURBO instead of LONG_FAST. The two cannot hear each other: to join a LONG_FAST network, choose that preset again.",
        "Node ID taken from the public key (no longer the MAC address), packet signing, telemetry and position off by default, traffic management (duplicate filtering, rate limiting) and new ham regions (70 cm, 1.25 m, 2 m).",
        "The page consulted listed 2.8.0 as alpha and 2.8.1 as the latest release, with no date: check the stable version before flashing.",
    ])
    s += [H("Listening with the UV-K1 / UV-K5 V3 and the SDR dongle")]
    s += Bul([
        "<b>UV-K1</b>: no use. LoRa modulation (chirps) cannot be demodulated in FM or AM; the radio only shows activity. GOGUFW Messenger (sheet K14) is the radio equivalent, in FSK.",
        "<b>RTL-SDR dongle</b>: a waterfall centered on 869.5 MHz (SDR++ or GQRX) shows the packets as small slanted strokes. They cannot be decoded with rtl_433 (sheet 19); you read them with a Meshtastic node.",
    ])
    s += [Note("Legality.", "These are transmissions: the 869.4 - 869.65 MHz sub-band imposes a 10 % duty cycle and 500 mW e.r.p. (27 dBm); antenna gain and cable losses count. An amateur radio callsign gives no extra rights on this band; encrypted messages are not allowed on amateur bands. Check your regulator's rules.")]
    s += [Sp(3)] + NotesBox(5, "Personal notes (hardware, channel, settings of your local network)")
    s += [P("Sources: Meshtastic docs (LoRa Configuration, Device Config), firmware release notes, community guides.", st_cap)]

    # ==== MeshCore
    s += Fiche("21", 4, "21", "MeshCore", "LoRa mesh network with repeaters: roles, path routing, settings, getting started", "checked online")
    s += [Note("In short.",
               "MeshCore is another free LoRa messaging firmware, designed for larger networks. Instead of having every node relay every message, it splits the roles: <b>personal devices (companions)</b> send and receive, dedicated <b>repeaters</b> relay, and a <b>room server</b> keeps messages for those who are away. "
               "The first message to a contact is flooded to discover the path; later ones follow it. MeshCore does not talk to Meshtastic (sheet 20): the two systems do not mix on the same network."),
          Sp(3), Kpi([("64", "max. hops (direct path)"), ("3", "roles: companion, repeater, room"), ("868 MHz", "European version of the board"), ("1 byte", "ID of a repeater in the path")]), Sp(3)]
    s += [H("The three roles"), Img("mc_roles.png", width=FW * 0.74)]
    s += [Tab([
        ["Role", "What it is for", "Good to know"],
        ["Companion", "Your personal device, paired with the phone over Bluetooth", "Does not relay other people's traffic. Two companions in range talk directly"],
        ["Repeater", "Infrastructure: relays packets", "Neither receives nor sends personal messages; place it high up (roof, window), with power and an antenna"],
        ["Room Server", "Keeps the history and hands it to those who were offline", "Anonymous login, rate-limited"],
    ], [1.5, 3.0, 3.5]), Sp(2),
        P("The role is set by the firmware: to change it, you must reflash the board. Start with a companion; add infrastructure later.", st_cap)]
    s += [H("How a message finds its path"), Img("mc_routing.png", width=FW * 0.86)]
    s += Bul([
        "<b>1. Discovery</b>: with no known path, the message is flooded. Each repeater that retransmits it adds its one-byte ID.",
        "<b>2. Path return</b>: the recipient sends this path back, reversed, to the sender, who keeps it for that contact.",
        "<b>3. Direct path</b>: later messages carry the path. Each repeater checks whether the leading byte is its own: if so, it removes it and forwards; otherwise it stays silent.",
        "<b>Self-healing</b>: if no acknowledgement arrives after several tries, the path is erased and the message goes back to flooding.",
        "<b>Filters</b>: a repeater ignores a packet it has already seen or whose path has reached its <i>flood_max</i> limit (settable from 0 to 64). A random delay, linked to the airtime, staggers retransmissions (exact order to be checked in the MeshCore docs); hearing a duplicate cancels its own retransmission.",
    ])
    s += [H("Adverts: making yourself known"), Tab([
        ["Type", "Reach", "Use"],
        ["Advert Zero Hop", "Direct neighbors only; repeaters do not retransmit it", "Announce your presence locally"],
        ["Advert Flood", "The whole network, retransmitted by repeaters", "Get discovered far away; use sparingly"],
    ], [1.6, 3.2, 3.2]), Sp(2),
        P("Passive discovery takes 2 to 5 minutes; the “radio” button in the app forces an advert. Since 1.16.0, the default flood advert interval is 47 h (12 h before), and flood.max.advert limits these adverts to 8 hops by default.", st_cap)]
    s += [H("Radio settings in Europe"), Tab([
        ["", "Value", "Remark"],
        ["Band", "868 MHz board (Europe); 433 MHz possible", "Choose the right board variant when buying"],
        ["Example (Essex Ham)", "869.618 MHz, 62.5 kHz, SF 8, CR 8", "Settings vary from one network to another: a Czech group publishes 869.525 MHz, SF 7, CR 5. Ask your local network for theirs"],
        ["Bandwidth", "62.5 kHz by default", "Narrower than Meshtastic LONG_FAST (250 kHz)"],
        ["Duty cycle", "Settable from 1 to 100 %, 50 % by default", "In Europe the limit is 10 %: lower it (see the diagram on sheet 20)"],
        ["Client repeat (EU)", "869.495 MHz since 1.16.0", "Replaces 869.0 MHz"],
    ], [1.6, 2.8, 3.6]), Sp(2),
        P("All nodes on the network must have exactly the same frequency, bandwidth, SF and CR.", st_cap)]
    s += [H("Getting started"), Img("mc_setup.png", width=FW * 0.8)]
    s += Bul([
        "<b>Flash</b> from flasher.meshcore.io with Chrome or Edge (WebSerial; Firefox and Safari do not support it). Connect the antenna <b>before</b> powering the board, use a data cable, and hold the boot button while plugging in if the board is not detected. Choose the model, the “Companion” variant, then Flash (1 to 2 minutes).",
        "<b>Mobile app</b>: MeshCore on Android and iOS (the Meshtastic app does not work). Bluetooth pairing with the code shown on the screen. There are also community web clients; the map of active nodes is at map.meshcore.io.",
        "<b>Channels</b>: a public channel exists from the start; for a private channel, share a code or a QR code (Channels, then Add Channel), or join a “hashtag” channel such as #yourlocalnetwork. Name your channels clearly.",
        "<b>Common hardware</b>: Heltec LoRa 32 V3, RAK4631, Seeed Wio Tracker L1, SenseCAP T1000-E, Seeed XIAO ESP32-S3 with SX1262, LilyGO T-Deck. nRF52 boards last several weeks on battery, ESP32 boards a few days.",
        "<b>Repeater</b>: place it as high as possible, with a good antenna. A badly placed repeater does not help; two well-placed ones are often enough.",
    ])
    s += [H("Meshtastic or MeshCore?"), Tab([
        ["", "Meshtastic (sheet 20)", "MeshCore"],
        ["Routing", "Managed flooding; direct messages: learned route since 2.6", "Flood once, then stored path; back to flooding if the ACK is missing"],
        ["Hops", "3 by default, 7 maximum", "Up to 64"],
        ["Roles", "All nodes relay (configurable)", "Companion does not relay; dedicated repeaters"],
        ["Background noise", "Periodic position, telemetry and node info", "Adverts at long intervals, few automatic broadcasts"],
        ["Apps", "Android, iOS, web, Python CLI, ATAK, MQTT, Home Assistant", "Android, iOS, community web clients, T-Deck, Home Assistant"],
        ["Best for", "Beginners, small groups, lots of documentation, GPS and telemetry", "Larger, planned network, confirmed delivery, high-up repeaters"],
    ], [1.1, 3.4, 3.5]), Sp(2),
        P("Both use the same boards: switching from one to the other is done by reflashing. MeshCore weak points reported by users: short documentation, Bluetooth pairing sometimes unreliable, unclear channel sharing, and a companion placed between two others relays nothing, which looks like a fault.", st_cap)]
    s += [H("Versions")]
    s += Bul([
        "Release 1.16.0 (6 June 2026): variables flood.max.unscoped and flood.max.advert, longer preamble at low SF, extended 6-byte ACKs (update the <b>repeaters first</b>), power savings, new boards (T-Echo Card, T-Impulse Plus, Station G3, Heltec Mesh Node T1, new XIAO S3 variants), flood advert every 47 h.",
    ])
    s += [Note("Legality.", "The rules of sheet 20 also apply: 10 % duty cycle, 500 mW e.r.p., no encrypted messages on amateur bands. Traffic you overhear from other people must not be disclosed.")]
    s += [Sp(3)] + NotesBox(4, "Personal notes (local repeaters, channels, local settings)")
    s += [P("Sources: MeshCore 1.16.0 release notes, EastMesh wiki (routing), community guides, comparisons published in 2026.", st_cap)]
    return s
