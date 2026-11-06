# -*- coding: utf-8 -*-
"""Sheet 22: Bluetooth and Wi-Fi."""
from lib import *


def story():
    s = []
    s += Fiche("22", 4, "22", "Bluetooth and Wi-Fi", "The 2.4 GHz band and 5 / 6 GHz: channels, power levels, what you can observe", "usual values")
    s += [Note("In short.",
               "Bluetooth and Wi-Fi are the two most common licence-free links: they live in the ISM bands at <b>2.4 GHz</b> (shared with Zigbee, microwave ovens, drones...), then <b>5 GHz</b> and <b>6 GHz</b> for recent Wi-Fi. "
               "Neither the UV-K1 nor a standard RTL-SDR dongle (limited to about 1.7 GHz) reaches these frequencies: to observe them, use a phone, an ESP32 board, a Wi-Fi adapter or a wideband SDR."),
          Sp(3), Kpi([("2.4 GHz", "ISM band: 2400 - 2483.5 MHz"), ("40", "Bluetooth LE channels (2 MHz)"), ("13", "2.4 GHz Wi-Fi channels in Europe"), ("100 mW", "max. e.i.r.p. at 2.4 GHz")]), Sp(3)]
    s += [Img("wifi_ble_24.png", width=FW * 0.9)]
    s += [H("Bluetooth: Classic and Low Energy"), Tab([
        ["", "Bluetooth Classic (BR/EDR)", "Bluetooth Low Energy (BLE)"],
        ["Channels", "79 channels of 1 MHz, frequency hopping (1600 per second)", "40 channels of 2 MHz (2402 to 2480 MHz): 3 advertising (37, 38, 39) and 37 data"],
        ["Modulation", "GFSK, then PSK for faster data rates", "GFSK"],
        ["Use", "Audio (headphones, speakers), car, game controllers", "Sensors, watches, beacons, trackers, Meshtastic and MeshCore nodes (sheets 20 and 21)"],
        ["Power", "Class 1: 100 mW; class 2: 2.5 mW; class 3: 1 mW", "Up to 100 mW in Bluetooth 5, often 1 to 10 mW"],
        ["Range", "About 10 m (class 2)", "A few tens of meters; the Bluetooth 5 “long range” mode goes further"],
    ], [1.0, 3.5, 3.5]), Sp(2),
        P("Adaptive frequency hopping avoids channels used by Wi-Fi. A BLE device announces itself on the three advertising channels; a phone scanner listens to them and shows the name, the device type and the signal strength (RSSI), which gives a very rough idea of the distance.", st_cap)]
    s += [H("Wi-Fi: bands and channels in Europe")]
    s += [Img("wifi_5_6.png", width=FW * 0.9)]
    s += [Tab([
        ["Band", "Channels", "Max. power", "Good to know"],
        ["2.4 GHz", "1 to 13 (2412 to 2472 MHz), 20 MHz wide, one every 5 MHz; channel 14 (2484 MHz) only exists in Japan", "100 mW e.i.r.p.", "Very crowded. Channels 1, 6 and 11 overlap the least"],
        ["5 GHz (5150 - 5350)", "Channels 36 to 64, 20 to 160 MHz wide", "200 mW e.i.r.p.", "Indoors only; DFS from 5250 MHz"],
        ["5 GHz (5470 - 5725)", "Channels 100 to 140", "1 W e.i.r.p.", "DFS mandatory: the access point leaves a channel where it detects a radar"],
        ["6 GHz (5945 - 6425)", "24 channels of 20 MHz (up to 320 MHz bonded)", "LPI 200 mW (indoor); VLP 25 mW (portable)", "Wi-Fi 6E and 7; no DFS; needs recent hardware"],
    ], [1.5, 3.1, 1.6, 2.6]), Sp(2),
        P("5 GHz channel number: center frequency = 5000 + 5 × number (channel 36 is at 5180 MHz). The values come from European regulations as summarized by technical guides: confirm those of your country with your regulator.", st_cap)]
    s += [H("Wi-Fi generations"), Tab([
        ["Name", "Standard", "Bands"],
        ["Wi-Fi 4", "802.11n", "2.4 and 5 GHz"],
        ["Wi-Fi 5", "802.11ac", "5 GHz"],
        ["Wi-Fi 6", "802.11ax", "2.4 and 5 GHz"],
        ["Wi-Fi 6E", "802.11ax", "2.4, 5 and 6 GHz"],
        ["Wi-Fi 7", "802.11be", "2.4, 5 and 6 GHz, channels up to 320 MHz"],
    ], [1.2, 1.4, 5.4]), Sp(2)]
    s += [H("Observing without breaking anything"), Tab([
        ["I want to see...", "Tool", "Remark"],
        ["The Bluetooth LE devices around me", "Phone app (nRF Connect, LightBlue), or an ESP32 board that scans", "Name, address, RSSI; does not read encrypted content"],
        ["Wi-Fi networks and their channels", "Wi-Fi analyzer app, or analyzer on a computer", "Pick the least busy channel"],
        ["Frame details", "Wi-Fi adapter in monitor mode, Wireshark or Kismet; BLE sniffer (nRF52840 dongle); Ubertooth for Bluetooth Classic", "Passive only; see legality below"],
        ["The radio signal", "Wideband SDR: HackRF One, PlutoSDR, bladeRF (about 6 GHz). A standard RTL-SDR dongle stops at about 1.7 GHz and needs a converter", "Instant bandwidth about 20 MHz: one channel at a time"],
    ], [2.4, 3.6, 2.0]), Sp(2),
        P("On a waterfall, 2.4 GHz Wi-Fi forms a block about 20 MHz wide that lights up in bursts; Bluetooth, narrower, hops from one channel to another; the microwave oven is a very wide block around 2.45 GHz.", st_cap)]
    s += [H("Common interference at 2.4 GHz")]
    s += Bul([
        "<b>Microwave oven</b> (≈ 2.45 GHz), <b>Zigbee, Thread and Matter</b> (channels 11 to 26, from 2405 to 2480 MHz), wireless cameras and intercoms, drones and video links, wireless keyboards and mice.",
        "<b>Tips</b>: prefer 5 GHz for fixed devices close to the access point; on 2.4 GHz, stay on channels 1, 6 or 11; keep the access point away from the oven and from poorly shielded USB 3.0 cables.",
        "<b>Antenna</b>: at 2.44 GHz, a quarter wave is about 2.9 cm (formula from sheet 1, coefficient 0.95); at 5.5 GHz, about 1.3 cm.",
    ])
    s += [Note("Legality.", "Picking up public announcements (network names, Bluetooth advertising) is allowed, but <b>intercepting, recording or decrypting other people's traffic is forbidden</b> in most countries, as is connecting to a network without permission. Jammers, deauthentication attacks and amplifiers or antennas that exceed the allowed power are forbidden. Power limits vary by country; check those of your regulator.")]
    s += [Sp(3)] + NotesBox(4, "Personal notes (channels used, devices, measurements)")
    s += [P("Sources: Bluetooth LE specifications and datasheets, SigID Wiki, summaries of European Wi-Fi regulations (rfessentials, Qorvo); to be confirmed with your country's regulator.", st_cap)]
    return s
