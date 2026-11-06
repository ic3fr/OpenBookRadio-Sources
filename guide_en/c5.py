# -*- coding: utf-8 -*-
from lib import *


def story():
    s = []
    # ---------------------------------------------------------------- SHEET 18
    s += Fiche("18", 4, "18", "Radiosondes", "Weather balloons: receiving and tracking at 400 - 406 MHz", "partly checked")
    s += [Note("In short.",
               "A radiosonde is a small battery-powered instrument carried by a weather balloon. It measures the atmosphere and sends its readings by radio. About 800 to 900 sites around the world launch balloons, mainly for the 00 and 12 UTC observations (launch about one hour before). "
               "The sonde measures temperature, humidity and, depending on the model, pressure; its GPS gives the position and, from its movement, the wind. It transmits in UHF around 400 to 406 MHz (some models at 1680 MHz). "
               "The free software radiosonde_auto_rx scans the band, identifies the sondes, decodes the telemetry and publishes the positions on SondeHub."),
          Sp(4), Kpi([("400 - 406 MHz", "sonde UHF band"), ("~800 to 900", "launch sites"), ("00 and 12 UTC", "observation times"), ("~100 to 150 g", "typical weight")])]
    s += [H("The flight of a radiosonde"), Img("p35_0.png", width=FW * 0.95),
          P("Typical values: ascent of about 1 h 30 at 5 m/s, burst between 25 and 35 km altitude, then a descent of about forty minutes under a parachute. The wind makes the sonde drift from several tens to more than 100 km.", st_cap)]
    s += [H("What the sonde measures"), Tab([
        ["Quantity", "Source"],
        ["Temperature, relative humidity", "On-board sensors"],
        ["Pressure", "On-board sensor, but some models do not send it"],
        ["Position", "GPS: latitude, longitude, altitude"],
        ["Wind", "Worked out from GPS movement"],
    ], [2.6, 5.4])]
    s += [H("From the sonde to your data"), Img("p36_0.png", width=FW * 0.95)]
    s += [Tab([
        ["Item", "Detail"],
        ["Computer", "Raspberry Pi 3 or newer, or any Linux PC"],
        ["Receiver", "RTL-SDR dongle with a TCXO oscillator, drift correction (ppm) set properly (sheet 3)"],
        ["Several sondes at once", "One dongle decodes only one; an Airspy (via KA9Q-Radio), a HydraSDR or an SDRPlay covers the whole band"],
        ["Antenna", "Quarter-wave 400 - 406 MHz (sizes: sheet 1); a 70 cm amateur antenna will probably do"],
        ["More range", "Preamplifier and band-pass filter recommended; good results are possible without"],
    ], [2, 6]), Sp(3), Tab([
        ["Installing radiosonde_auto_rx", "Detail"],
        ["Docker", "Probably the simplest"],
        ["Raspberry Pi image", "Preconfigured images, listed in the project wiki"],
        ["Native", "Raspberry Pi OS (Bullseye) or newer, Python 3.6 or later"],
        ["Configuration", "station.cfg file: station position, frequency range, upload to SondeHub (on by default)"],
    ], [2.6, 5.4]), Sp(2),
        P("Data sent to SondeHub is under the CC BY-SA 2.0 licence. The local web interface shows the station status, past flights and Skew-T diagrams.", st_cap)]
    s += [H("The spectrum: one peak per sonde"), Img("p37_0.png", width=FW * 0.9),
          P("A sonde stays on the same frequency for the whole flight, with a slight drift: this is what lets auto_rx follow it. Several sondes are often active at the same time.", st_cap)]
    s += [H("Which sondes?"), Tab([
        ["Manufacturer", "Supported models"],
        ["Vaisala", "RS41-SG, RS41-SGP, RS41-SGM; RS92-SGP, RS92-NGP"],
        ["Graw", "DFM-06, DFM-09, DFM-17"],
        ["Meteomodem", "M10, M20"],
        ["Intermet Systems", "iMet-4, iMet-54"],
        ["Lockheed Martin", "LMS6-400, LMS6-1680"],
        ["Meisei", "iMS-100, RS11G"],
        ["Others", "MRZ-N1 and MP3-H1 (400 MHz, Sonde MRZ app), Meteosis MTS01, Changfeng CF-06, Changwang GTH-6, Meteolabor SRS-C50"],
    ], [2, 6]), Sp(2),
        P("The level of support varies with the model and the measurement (some do not send pressure).", st_cap)]
    s += [H("Modulation and data rate by type"), Tab([
        ["Sonde", "Modulation", "Data rate", "Note"],
        ["Vaisala RS41", "GFSK", "4800 baud", "The most common in Europe, frame with error correction (Reed-Solomon)"],
        ["Vaisala RS92", "GFSK", "4800 baud", "Older model, launched less and less"],
        ["Graw DFM-06, DFM-09, DFM-17", "GFSK", "2500 baud", "Launched mainly in Germany"],
        ["Meteomodem M10, M20", "GFSK", "9600 baud", "Launched in France by some sites"],
        ["Other models", "GFSK or FSK", "see the wiki", "The radiosonde_auto_rx wiki gives the details of each model"],
    ], [2.4, 1.2, 1.4, 3.0]), Sp(2),
        P("Usual values from memory: auto_rx detects and identifies the sonde type by itself, you have nothing to set. They help you understand why one sonde is easier to decode than another.", st_cap)]
    s += [H("Where sondes are launched in France")]
    s += Bul([
        "<b>Météo-France launch sites</b>: Trappes (Yvelines), Brest-Guipavas, Bordeaux-Mérignac, Nîmes-Courbessac and Ajaccio (map on sheet 1). Other sites (Nancy, Lyon, Nice) appear on some lists: check on SondeHub whether they still launch. Observations are made at 00 and 12 UTC: balloons leave about one hour before.",
        "<b>Neighboring countries</b>: in Germany (Idar-Oberstein and other sites), Switzerland (Payerne), the United Kingdom (Herstmonceux), Spain and Italy: a sonde from these sites may pass over France.",
        "<b>Check</b>: the SondeHub tracker (further down this sheet) shows the active sites and the <b>predicted path</b> of sondes already launched; the list of sites changes from year to year.",
    ])
    s += [H("With the UV-K1 / UV-K5 V3")]
    s += Bul([
        "The Labs firmware offers the <b>Sonde M10, M20, RS41</b> and <b>Sonde MRZ</b> apps (sheet K21), and the community app <b>Horus RX</b> for Horus Binary amateur balloons (sheet K21b): they decode the frame directly in the radio (ID, position, altitude, temperature).",
        "Without an app, the radio lets you hear the sonde: narrow FM, frequency taken from SondeHub, a narrow-band “whistling” signal. Full decoding is done with the SDR dongle and auto_rx.",
    ])
    s += [H("The telemetry"), Img("p37_1.png", width=FW * 0.9), Sp(3),
          Code('{ "type":"RS41", "serial":"S1234567", "frame":3120, "datetime":"2026-10-15T11:02:14Z",\n  "freq":403.5, "lat":48.1234, "lon":2.3456, "alt":15234, "vel_v":5.1, "temp":-55.2, "humidity":4.3 }'),
          P("Illustrative example, made-up values: altitude in meters, vertical speed in m/s, temperature in °C.", st_cap)]
    s += [H("Tracking and recovery"), Tab([
        ["Tool", "Use"],
        ["SondeHub Tracker", "Live map of all received sondes: tracker.sondehub.org"],
        ["APRS-IS", "Positions viewable on radiosondy.info and wettersonde.net"],
        ["ChaseMapper", "Field tracking, by car, to go and pick up the sonde"],
        ["auto_rx web interface", "Station status, past flights, Skew-T"],
    ], [2, 6])]
    s += [H("Troubleshooting"), Tab([
        ["Symptom", "What to try"],
        ["No signal", "Wait for a nearby launch (00 and 12 UTC), antenna outdoors, check TCXO and ppm correction"],
        ["Intermittent decoding", "Preamplifier and filter, clear antenna, dongle away from the computer"],
        ["Several sondes", "Add dongles or use a wideband SDR"],
        ["No pressure", "Normal for some models"],
    ], [2, 6]), Sp(3),
        Note("Good to know.", "Receiving is free, but in the field do not enter private property and stay away from power lines, tall trees, water and roads. Sondes belong to the weather services and often carry a label saying what to do if you find one. Never transmit on these frequencies.")]

    # ---------------------------------------------------------------- SHEET 19
    s += Fiche("19", 4, "19", "Wireless sensors: rtl_433", "Generic decoder for 433 and 868 MHz sensors, focus on 868 MHz", "partly checked")
    s += [Note("In short.",
               "rtl_433 is a free decoder for wireless sensors in the ISM bands: mainly 433.92 MHz, but also 868 MHz (SRD in Europe), 315, 345 and 915 MHz. It works with an RTL-SDR dongle (or any SDR supported by SoapySDR). "
               "Weather stations, thermostats, detectors and meters send short messages in the clear, without pairing, at regular intervals; rtl_433 identifies them among its decoders (numbered up to 386)."),
          Sp(4), Kpi([("868.3 MHz", "very common channel"), ("250 kHz", "default sample rate"), ("433.92 MHz", "default frequency"), ("386", "highest decoder number")])]
    s += [H("How it flows"), Img("p39_0.png", width=FW * 0.95),
          P("The dongle digitizes the band and sends the raw signal (IQ) to rtl_433, which detects the pulses, demodulates, slices the frames and tests them against each decoder. Most check a checksum before publishing. Quarter-wave antenna: sizes on sheet 1.")]
    s += [H("Installing and running"), Tab([
        ["System", "Command or method"],
        ["Debian, Ubuntu", "sudo apt install rtl-433"],
        ["macOS", "brew install rtl_433"],
        ["FreeBSD", "pkg install rtl-433"],
        ["Docker", "Community images (hertzg's rtl_433_docker project)"],
        ["Source code", "docs/BUILDING.md in the merbanan/rtl_433 GitHub repository"],
        ["First test", "rtl_433 -f 868.3M: let it run for a few minutes, sensors do not transmit all the time"],
    ], [1.8, 6.2])]
    s += [H("The 868 MHz band"), Img("p40_0.png", width=FW * 0.95),
          P("Each sub-band sets a maximum duty cycle: at 1 %, a transmitter does not use the channel for more than 36 s per hour. So sensors send very short messages, often every 30 to 60 s or more: be patient.")]
    s += [H("What you will find there"), Tab([
        ["Family", "Examples (decoder no.)", "Note"],
        ["Weather stations", "Bresser 5-in-1, 6-in-1, 7-in-1 (119, 172, 173); Fine Offset WS80 and WS90 (213, 244); Ecowitt, LaCrosse, TFA", "868 MHz version often sold in Europe: check the model"],
        ["Thermostats", "Eberle Instat 868r1 (358), Watts Vision (366)", "Watts Vision: 868.3 MHz"],
        ["Detectors", "Cavius, door and window (368)", "868.7 MHz"],
        ["Meters", "Wireless M-Bus modes S, T, C, R, F (104 to 107, 238)", "High data rate: sample rate 1000 to 1200 kHz; data sometimes encrypted"],
        ["Home automation", "Somfy io-homecontrol (189)", "Two-way, 868 MHz"],
    ], [1.3, 3.8, 2.9])]
    s += [H("Setting up reception"), Tab([
        ["Option", "Role"],
        ["-f 868.3M", "Listening frequency (default 433.92 MHz)"],
        ["-s 250k", "Sample rate (default 250 kHz); 1000k or 1200k for wM-Bus"],
        ["-g 0", "Automatic gain; if overloaded or silent, try fixed values"],
        ["-p 20", "Dongle drift correction, in ppm (example value)"],
        ["-f 433.92M -f 868.3M -H 30", "Alternate listening, switching every 30 s (default 600 s)"],
    ], [2.6, 5.4]), Sp(2),
        P("With frequency hopping, frames on the other band go unnoticed: one dongle per band is more reliable.", st_cap)]
    s += [H("How sensors encode their bits"), Img("p41_0.png", width=FW * 0.8)]
    s += Bul([
        "The <b>modulation</b> (OOK, FSK) says what changes on the carrier; the <b>coding</b> (NRZ, Manchester, PWM, PPM) says how the bits are represented.",
        "At 868 MHz, FSK is often preferred to OOK, which is more common at 433 MHz: it copes better with noise and distance.",
        "A frame usually holds a preamble, an ID, the readings and a checksum or CRC, which rtl_433 checks and reports in the mic field.",
    ])
    s += [Tab([
        ["No.", "868 MHz decoder", "Suggested setting"],
        ["104", "Wireless M-Bus, modes C and T, 100 kbit/s", "-f 868.95M -s 1200k"],
        ["105", "Wireless M-Bus, mode S", "-f 868.3M -s 1000k"],
        ["106, 107", "Wireless M-Bus, modes R and F", "Disabled by default"],
        ["238", "Wireless M-Bus, mode T", "-f 868.3M -s 1000k"],
        ["358", "Eberle Instat 868r1", "-"],
        ["366", "Watts Vision (thermostat)", "-f 868.3M"],
        ["368", "Cavius (door and window detector)", "-f 868.7M"],
    ], [1, 4, 3]), Sp(3),
        Code('{ "time":"2026-10-14 07:12:03", "model":"Bresser-6in1", "id":12345678, "channel":0,\n  "battery_ok":1, "temperature_C":14.2, "humidity":71, "mic":"CRC" }'),
        P("Illustrative example, made-up values. Fields vary with the sensor; -M level adds the signal level.", st_cap)]
    s += [H("Useful commands"), Tab([
        ["Command", "Effect"],
        ["rtl_433 -f 868.3M", "Listens on 868.3 MHz and shows decoded messages"],
        ["rtl_433 -f 868.3M -F json -M level -M protocol", "JSON output with level and protocol number"],
        ["rtl_433 -f 868.3M -s 1000k -R 105", "Only decoder 105 (wM-Bus mode S)"],
        ["rtl_433 -f 868.3M -F mqtt://localhost:1883", "Publishes to MQTT (Home Assistant, Node-RED)"],
        ["rtl_433 -f 868.3M -A", "Pulse analyzer for an unknown signal"],
        ["rtl_433 -f 868.3M -S unknown", "Saves undecoded signals"],
        ["rtl_433 -r capture.cu8", "Replays a capture without hardware"],
        ["rtl_433 -f 868.3M -T 300", "Stops after 300 s"],
    ], [3.6, 4.4]), Sp(2),
        P("Other outputs: csv, influx, kv, syslog, http. The generic decoder -X lets you describe a simple protocol yourself.", st_cap)]
    s += [H("Troubleshooting"), Tab([
        ["Symptom", "What to try"],
        ["No messages", "Wait several minutes, move the antenna closer, check the sensor's real frequency"],
        ["Noise but no decoding", "Gain too high or too low: -g 0 then fixed values"],
        ["Frequency offset", "Correct with -p or use a TCXO dongle"],
        ["Interference", "Move the dongle away from the computer (USB extension), clean up the power supply"],
        ["Unknown signal", "-A and -S unknown, then ask on the GitHub repository with the capture"],
    ], [2, 6]), Sp(3),
        Note("Good to know.", "Receiving is usually allowed, but data from your neighbors' sensors (meters, alarms, thermostats) stays private: do not publish it or use it. Never transmit to replay a command (shutter, door, alarm): that is an intrusion. To go further: merbanan/rtl_433 repository, Home Assistant, Node-RED, InfluxDB and Grafana.")]

    return s
