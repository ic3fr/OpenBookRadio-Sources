# -*- coding: utf-8 -*-
"""Fichiers CSV des fréquences et des bandes du livre, pour le kit (dossier Kit/Frequences).
Usage : python3 gen/gen_freq_csv.py DOSSIER fr|en
Sortie :
  OBR_Frequences_VHF-UHF_CHIRP.csv : canaux de 18 à 1300 MHz (plage de l'UV-K1 et de l'UV-K5 V3), format CSV de CHIRP
  OBR_Frequences_HF_CHIRP.csv      : canaux sous 18 MHz (récepteur HF : Si4732, ATS Mini, SDR), même format
  OBR_Bandes.csv                   : bandes avec début et fin, modulation, pas, usage
Toutes les fréquences viennent des fiches du livre (numéro de fiche dans le commentaire). Tous les canaux sont en
« Duplex = off » : émission bloquée dans CHIRP (le livre est un guide d'écoute ; émettre demande une licence ou un appareil agréé).
Nom : 10 caractères au plus, sans accent (écran de la radio)."""
import csv, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "."; LG = sys.argv[2] if len(sys.argv) > 2 else "fr"
os.makedirs(OUT, exist_ok=True)
FR = LG == "fr"; PT = LG in ("pt", "de", "nl", "cs", "es", "uk", "ru"); DE = LG == "de"; NL = LG == "nl"; CS = LG == "cs"; ES = LG == "es"; UK = LG == "uk"; RU = LG == "ru"
E = "écoute" if FR else "Empfang" if DE else "luisteren" if NL else "poslech" if CS else "escucha" if ES else "прослуховування" if UK else "прослушивание" if RU else "escuta" if PT else "listen"
F = "fiche" if FR else "Blatt" if DE else "blad" if NL else "list" if CS else "аркуш" if UK else "лист" if RU else "ficha" if PT else "sheet"
_PTD = {}
if PT:   # traduction portugaise des commentaires et des bandes (tr/book/kit_freq_pt.json : {français: portugais})
    import json as _json
    _PTD = _json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tr", "book", f"kit_freq_{LG}.json"), encoding="utf-8"))
def _pt(fr, en): return _PTD.get(fr, en)

# (nom 10 car., fréquence MHz, mode CHIRP, pas kHz, commentaire FR, commentaire EN, fiche)
CH = []
def add(n, f, m, st, cfr, cen, fi): CH.append((n, f, m, st, cfr, cen, fi))

# --- Radio libre (fiche 13)
for i in range(16):
    add(f"PMR {i+1}", 446.00625 + i * 0.0125, "NFM", 6.25, f"PMR446 canal {i+1}" + (" ; 9 à 16 aussi en numérique dPMR / DMR" if i >= 8 else ""), f"PMR446 channel {i+1}" + ("; 9 to 16 also dPMR / DMR digital" if i >= 8 else ""), "13")
CB = [26.965, 26.975, 26.985, 27.005, 27.015, 27.025, 27.035, 27.055, 27.065, 27.075, 27.085, 27.105, 27.115, 27.125, 27.135, 27.155, 27.165, 27.175, 27.185, 27.205,
      27.215, 27.225, 27.255, 27.235, 27.245, 27.265, 27.275, 27.285, 27.295, 27.305, 27.315, 27.325, 27.335, 27.345, 27.355, 27.365, 27.375, 27.385, 27.395, 27.405]
CBNOTE = {1: ("début de bande", "start of band"), 9: ("urgence par convention, veille non garantie (fiche 28)", "emergency by convention, no guaranteed watch (sheet 28)"),
          19: ("routiers et info trafic", "truckers and traffic info"), 40: ("fin de bande", "end of band")}
for i, f in enumerate(CB, 1):
    c = CBNOTE.get(i, ("", ""))
    add(f"CB {i}", f, "AM", 5, f"CB 27 MHz canal {i}" + (" : " + c[0] if c[0] else ""), f"CB 27 MHz channel {i}" + (": " + c[1] if c[1] else ""), "13")
add("LPD 1", 433.075, "NFM", 25, "LPD433 canal 1 (69 canaux de 25 kHz jusqu'à 434,775)", "LPD433 channel 1 (69 channels of 25 kHz up to 434.775)", "13")
add("LPD 69", 434.775, "NFM", 25, "LPD433 canal 69", "LPD433 channel 69", "13")
add("ISM433", 433.920, "NFM", 25, "Télécommandes, stations météo, capteurs (rtl_433)", "Remotes, weather stations, sensors (rtl_433)", "13, 23")
add("LORA APRS", 433.775, "NFM", 25, "LoRa APRS (SDR, LoRa)", "LoRa APRS (SDR, LoRa)", "13, 36")
for f in (433.175, 433.375, 433.575): add(f"LWAN{round(f*1000)}", f, "NFM", 25, "LoRaWAN EU433", "LoRaWAN EU433", "13")
for f in (868.1, 868.3, 868.5): add(f"LWAN{round(f*1000)}", f, "NFM", 100, "LoRaWAN EU868" + (" ; capteurs 868 MHz (rtl_433 -f 868.3M)" if f == 868.3 else ""), "LoRaWAN EU868" + ("; 868 MHz sensors (rtl_433 -f 868.3M)" if f == 868.3 else ""), "13, 23")
add("MESHTASTC", 869.525, "NFM", 25, "Meshtastic Europe 868, LongFast (paquets LoRa, SDR)", "Meshtastic Europe 868, LongFast (LoRa packets, SDR)", "13, 24")
add("MESHCORE", 869.618, "NFM", 1, "MeshCore, exemple Essex Ham (réglages selon le réseau)", "MeshCore, Essex Ham example (settings vary by network)", "25")
add("CAVIUS", 868.7, "NFM", 100, "Détecteurs Cavius (rtl_433)", "Cavius detectors (rtl_433)", "23")

# --- Aviation (fiches 14, 16, 28, 29)
add("URG AIR", 121.500, "AM", 25, "Détresse aviation, sirène des balises ELT", "Aviation distress, ELT beacon siren", "14, 28, 29")
add("SAR AIR", 123.100, "AM", 25, "Recherche et sauvetage sur zone", "On-scene search and rescue", "28")
add("AIR-AIR", 123.450, "AM", 25, "Air-air (zones océaniques et isolées)", "Air-to-air (oceanic and remote areas)", "14")
add("ELT 121375", 121.375, "AM", 25, "Balises ELT de réserve (veille Scan 406)", "Backup ELT beacons (Scan 406 watch)", "6")
add("URG MIL", 243.000, "AM", 25, "Détresse militaire", "Military distress", "14, 28")
for f, n in ((131.550, "ACARS MOND"), (131.725, "ACARS EU1"), (131.525, "ACARS EU2"), (131.825, "ACARS EU3")):
    add(n, f, "AM", 25, "ACARS (données avions, décodeur sur SDR)", "ACARS (aircraft data, SDR decoder)", "16")
add("VDL2", 136.975, "AM", 25, "VDL Mode 2, données (SDR)", "VDL Mode 2, data (SDR)", "14, 16")
add("ADS-B", 1090.0, "AM", 25, "ADS-B, positions des avions (SDR seulement)", "ADS-B, aircraft positions (SDR only)", "15")

# --- Marine (fiches 19, 20, 28)
add("MAR 16", 156.800, "FM", 25, "Canal 16 : détresse, urgence, sécurité ; CROSS en veille", "Channel 16: distress, urgency, safety", "20, 28")
add("MAR 06", 156.300, "FM", 25, "Canal 6 : entre bateaux, coordination SAR", "Channel 6: ship-to-ship, SAR coordination", "28")
add("MAR 70 DSC", 156.525, "FM", 25, "Canal 70 : appel sélectif numérique (bzzz, décodeur)", "Channel 70: DSC (decoder needed)", "20, 28")
add("AIS 1", 161.975, "FM", 25, "AIS canal 87B (décodeur sur SDR)", "AIS channel 87B (SDR decoder)", "19")
add("AIS 2", 162.025, "FM", 25, "AIS canal 88B (décodeur sur SDR)", "AIS channel 88B (SDR decoder)", "19")

# --- Radioamateur VHF / UHF (fiches 11, 28, 30, 36, 38, 42, R02)
add("APRS EU", 144.800, "FM", 12.5, "APRS Europe, 1200 bauds", "APRS Europe, 1200 baud", "36, 37")
add("APRS ISS", 145.825, "FM", 12.5, "APRS de l'ISS quand actif, Doppler ±3,5 kHz", "ISS APRS when active, Doppler ±3.5 kHz", "36")
add("ISS SSTV", 145.800, "FM", 12.5, "ISS : voix et SSTV (ARISS), Doppler ±3,5 kHz", "ISS: voice and SSTV (ARISS), Doppler ±3.5 kHz", "38, 42")
add("APPEL 2M", 145.500, "FM", 12.5, "Appel FM 2 m, réseaux de secours (PACE : C)", "2 m FM calling, emergency nets", "11, 28, R02")
add("APPEL 70CM", 433.500, "FM", 12.5, "Appel FM 70 cm", "70 cm FM calling", "11, 28, R02")
add("SSB 2M", 144.300, "USB", 1, "Appel BLU 2 m", "2 m SSB calling", "11")
add("SSB 70CM", 432.200, "USB", 1, "Appel BLU 70 cm", "70 cm SSB calling", "11")
add("CW QRP 2M", 144.060, "USB", 1, "CW QRP 2 m (écoute en USB)", "2 m QRP CW (listen in USB)", "11")
add("FT4 2M", 144.170, "USB", 1, "FT4 2 m (dial USB)", "2 m FT4 (USB dial)", "11")
add("FT8 2M", 144.174, "USB", 1, "FT8 2 m (dial USB)", "2 m FT8 (USB dial)", "11, 30")
add("JS8 2M", 144.178, "USB", 1, "JS8 2 m (dial USB)", "2 m JS8 (USB dial)", "11")
add("SSB QRP 2M", 144.285, "USB", 1, "BLU QRP 2 m", "2 m QRP SSB", "11")
add("WSPR 2M", 144.489, "USB", 1, "WSPR 2 m (dial USB)", "2 m WSPR (USB dial)", "11")
add("SSB 6M", 50.150, "USB", 1, "Appel BLU 6 m", "6 m SSB calling", "11")
add("FM 6M", 51.510, "FM", 10, "Appel FM 6 m", "6 m FM calling", "11")
add("DAPNET", 439.9875, "NFM", 12.5, "DAPNET, bipeurs radioamateur (POCSAG)", "DAPNET, amateur pagers (POCSAG)", "46")
add("POCSAG", 466.075, "NFM", 12.5, "POCSAG (exemple de la fiche 6)", "POCSAG (sheet 6 example)", "6, 46")
add("P2000 NL", 169.650, "NFM", 12.5, "P2000, bipeurs des secours néerlandais (FLEX)", "P2000, Dutch emergency pagers (FLEX)", "46")

# --- Satellites, sondes, balises (fiches 22, 29, 42)
add("METEOR", 137.900, "FM", 12.5, "Meteor-M LRPT (QPSK, SDR + SatDump)", "Meteor-M LRPT (QPSK, SDR + SatDump)", "42")
add("METEOR 2", 137.100, "FM", 12.5, "Meteor-M LRPT, autre fréquence", "Meteor-M LRPT, other frequency", "42")
add("EPIRB 406", 406.025, "NFM", 12.5, "Balises de détresse 406 MHz : détection seule, n'émets jamais", "406 MHz distress beacons: detection only, never transmit", "29")

# --- HF (sous 18 MHz) : récepteur Si4732, ATS Mini, SDR
HF = []
def hf(n, khz, m, cfr, cen, fi): HF.append((n, khz / 1000.0, m, 1 if m in ("USB", "LSB", "CW") else 5, cfr, cen, fi))
for k in (162,): hf("ALS162", k, "AM", "Signal horaire français, Allouis (le Si4732 le reçoit)", "French time signal, Allouis", "12, 40")
hf("DCF77", 77.5, "AM", "Signal horaire allemand (SDR en échantillonnage direct)", "German time signal (direct-sampling SDR)", "12, 40")
hf("MSF", 60, "AM", "Signal horaire britannique (SDR)", "UK time signal (SDR)", "12, 40")
for k in (2500, 5000, 10000, 15000): hf(f"WWV {k/1000:g}", k, "AM", "WWV / WWVH, heure UTC" + (" ; BPM sur la même fréquence" if k >= 5000 else ""), "WWV / WWVH, UTC time" + ("; BPM on the same frequency" if k >= 5000 else ""), "12, 40")
for k in (3330, 7850, 14670): hf(f"CHU {k}", k, "USB", "CHU Canada, heure annoncée en français et en anglais", "CHU Canada, time in French and English", "12, 40")
for k in (4996, 9996, 14996): hf(f"RWM {k}", k, "AM", "RWM Moscou, tops en Morse", "RWM Moscow, Morse ticks", "40")
for k in (518, 490): hf(f"NAVTEX {k}", k, "USB", "NAVTEX " + ("international (anglais)" if k == 518 else "langue nationale") + ", décodeur", "NAVTEX " + ("international (English)" if k == 518 else "national language") + ", decoder", "20, 28")
hf("NAVTEX HF", 4209.5, "USB", "NAVTEX HF", "NAVTEX HF", "20, 28")
hf("DSC MF", 2187.5, "USB", "Appel sélectif numérique MF, détresse", "MF DSC, distress", "20, 28")
hf("MAR 2182", 2182, "USB", "Détresse et appel MF (phonie)", "MF distress and calling (voice)", "28")
hf("NBDP 2174", 2174.5, "USB", "Détresse imprimante MF (télex radio)", "MF distress radiotelex", "28")
for k in (3023, 5680): hf(f"SAR {k}", k, "USB", "SAR sur zone, avions et navires", "On-scene SAR, aircraft and ships", "28")
for k in (4125, 6215, 8291, 12290, 16420): hf(f"MAR {k}", k, "USB", "Détresse voix HF maritime" + (" (aussi SAR)" if k == 4125 else ""), "HF maritime distress voice" + (" (also SAR)" if k == 4125 else ""), "28")
for k in (4207.5, 6312, 8414.5, 12577, 16804.5): hf(f"DSC {int(k)}", k, "USB", "Alertes DSC HF (décodeur)", "HF DSC alerts (decoder)", "20, 28")
hf("CANOTS", 8364, "USB", "Canots et radeaux de survie", "Survival craft", "28")
for k in (3413, 5505, 8957, 13264): hf(f"VOLMT{k}", k, "USB", "Shannon VOLMET : météo des aéroports", "Shannon VOLMET: airport weather", "14")
for n, ks in (("DDH", (3855, 7880, 13882.5)), ("GYA", (2618.5, 4610, 8040, 11086.5))):
    for k in ks: hf(f"FAX {int(k)}", k - 1.9, "USB", f"Radiofax {n} (fréquence annoncée {k:g} kHz, réglée 1,9 kHz plus bas)", f"{n} radiofax (published {k:g} kHz, tuned 1.9 kHz lower)", "39")
for k in (4583, 7646, 10100.8): hf(f"DWD {int(k)}", k, "LSB", "RTTY météo DWD, 50 bauds, 450 Hz", "DWD weather RTTY, 50 baud, 450 Hz", "33")
for k, b in ((3760, "LSB"), (7110, "LSB"), (14300, "USB")): hf(f"URG {k}", k, b, "Réseau de secours radioamateur IARU région 1", "IARU Region 1 amateur emergency net", "11, 28, R02")
# fréquences reconnues HF (frise de la fiche 1 : IARU région 1 et WSJT-X)
BANDS = [(1836, 1840, None, 1836.6), (3560, 3573, 3575, 3568.6), (7030, 7074, 7047.5, 7038.6), (10116, 10136, 10140, 10138.7), (14060, 14074, 14080, 14095.6)]
for cw, ft8, ft4, wspr in BANDS:
    m = "LSB" if cw < 10000 else "USB"
    hf(f"CW {cw}", cw, "CW", "CW QRP (IARU)", "QRP CW (IARU)", "1, 11")
    hf(f"FT8 {ft8}", ft8, "USB", "FT8, dial en USB (WSJT-X)", "FT8, USB dial (WSJT-X)", "1, 30")
    if ft4: hf(f"FT4 {int(ft4)}", ft4, "USB", "FT4, dial en USB (WSJT-X)", "FT4, USB dial (WSJT-X)", "1, 30")
    hf(f"WSPR {int(wspr)}", wspr, "USB", "WSPR, dial en USB", "WSPR, USB dial", "1, 31")
for k in (3690, 7090, 14285): hf(f"QRP {k}", k, "LSB" if k < 10000 else "USB", "BLU QRP (IARU)", "QRP SSB (IARU)", "1, 11")
for k, b in ((3735, "LSB"), (7165, "LSB"), (14230, "USB")): hf(f"SSTV {k}", k, b, "SSTV (IARU)", "SSTV (IARU)", "1, 38")
hf("IBP 14100", 14100, "CW", "Balises du projet IBP (NCDXF / IARU), 10 s toutes les 3 min", "IBP beacons (NCDXF / IARU), 10 s every 3 min", "1, 31")
hf("APRS 30M", 10147.6, "USB", "APRS HF 30 m, 300 bauds", "HF APRS 30 m, 300 baud", "36")
hf("RTTY 20M", 14080, "USB", "RTTY radioamateur 20 m (14,080 - 14,100)", "Amateur RTTY 20 m (14.080 - 14.100)", "33")
hf("QRSS 30M", 10140, "CW", "Fenêtre QRSS, Morse très lent (10,140 000 - 10,140 100)", "QRSS window, very slow Morse", "31")
for k in (3596, 7102, 14109): hf(f"ALE {k}", k, "USB", "ALE radioamateur (HFLink, région 2)", "Amateur ALE (HFLink, Region 2)", "35")

# --- 18 à 30 MHz : avec la VHF/UHF (plage de l'UV-K1 et de l'UV-K5 V3)
for cw, ft8, ft4, wspr in ((18086, 18100, 18104, 18104.6), (21060, 21074, 21140, 21094.6), (24906, 24915, 24919, 24924.6), (28060, 28074, 28180, 28124.6)):
    add(f"CW {cw}", cw / 1000, "USB", 1, "CW QRP (IARU), en USB", "QRP CW (IARU), in USB", "1, 11")
    add(f"FT8 {ft8}", ft8 / 1000, "USB", 1, "FT8, dial en USB (WSJT-X)", "FT8, USB dial (WSJT-X)", "1, 30")
    add(f"FT4 {ft4}", ft4 / 1000, "USB", 1, "FT4, dial en USB (WSJT-X)", "FT4, USB dial (WSJT-X)", "1, 30")
    add(f"WSPR {int(wspr)}", wspr / 1000, "USB", 1, "WSPR, dial en USB", "WSPR, USB dial", "1, 31")
for k in (18110, 21150, 24930, 28200): add(f"IBP {k}", k / 1000, "USB", 1, "Balises du projet IBP (NCDXF / IARU)", "IBP beacons (NCDXF / IARU)", "1, 31")
for k in (18130, 21285, 24950, 28360): add(f"QRP {k}", k / 1000, "USB", 1, "BLU QRP (IARU)", "QRP SSB (IARU)", "1, 11")
for k in (21340, 28680): add(f"SSTV {k}", k / 1000, "USB", 1, "SSTV (IARU)", "SSTV (IARU)", "1, 38")
for k in (18160, 21360): add(f"URG {k}", k / 1000, "USB", 1, "Centre d'activité d'urgence (IARU)", "Emergency centre of activity (IARU)", "1, 28")
add("FT8 6M", 50.313, "USB", 1, "FT8 6 m (dial USB)", "6 m FT8 (USB dial)", "12")
add("ALE 28146", 28.146, "USB", 1, "ALE radioamateur (HFLink, région 2)", "Amateur ALE (HFLink, Region 2)", "35")

# --- Canaux de l'auteur (fichier CHIRP FUSIONV7Falcon_4K, v2), tels quels (ordre et emplacements de l'auteur), émission bloquée
#     sur tous les canaux (Duplex = off, décalage nul) :
#     - version française : frcan.csv = l'original sans la liste locale du 49 (gen/data/frcan.csv) ;
#     - versions traduites : intcan.csv = sans aucune donnée française (relais, balises, ADRASEC/FNRASEC, aérodromes, centres de
#       contrôle, usages français du PMR et de l'aviation) ni la liste du 49 (gen/data/intcan.csv).
#     Commentaires de intcan.csv traduits segment par segment (séparateur « ; », chiffres conservés) avec tr/book/kit_seg_<langue>.json ;
#     les segments sans traduction restent en français et sont listés dans le dossier temporaire.
import re as _re, json as _json2, tempfile as _tf
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_SEG = {}
if not FR:
    _sp = os.path.join(_ROOT, "tr", "book", f"kit_seg_{LG}.json")
    if os.path.exists(_sp): _SEG = _json2.load(open(_sp, encoding="utf-8"))
_SEG_MISS = set()
def _seg_tr(c):
    out = []
    for sg in c.split(" ; "):
        tag = _re.match(r"^(\[[A-Z]+\] )?(.*)$", sg); pre, body = tag.group(1) or "", tag.group(2)
        nums = _re.findall(r"\d+(?:[.,]\d+)?", body); key = _re.sub(r"\d+(?:[.,]\d+)?", "#", body)
        t = _SEG.get(key)
        if t is None:
            if _re.search(r"[A-Za-zÀ-ÿ]", key) and not _re.fullmatch(r"[A-Z0-9 #./-]+", key): _SEG_MISS.add(key)
            t = key
        for n in nums: t = t.replace("#", n, 1)
        out.append(pre + t)
    return " ; ".join(out)


def write_author(path):
    rows = list(csv.DictReader(open(os.path.join(_ROOT, "gen", "data", "frcan.csv" if FR else "intcan.csv"), encoding="utf-8")))
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader()
        for r in rows:
            r = dict(r); r["Duplex"] = "off"; r["Offset"] = "0.000000"
            if not FR and r["Comment"].strip(): r["Comment"] = _seg_tr(r["Comment"].strip())
            w.writerow(r)
    if _SEG_MISS:
        open(os.path.join(_tf.gettempdir(), f"kit_seg_manquants_{LG}.txt"), "w", encoding="utf-8").write("\n".join(sorted(_SEG_MISS)) + "\n")
        print(len(_SEG_MISS), "segments de commentaires sans traduction (", LG, ")")
    return len(rows)

HDR = ["Location", "Name", "Frequency", "Duplex", "Offset", "Tone", "rToneFreq", "cToneFreq", "DtcsCode", "DtcsPolarity", "RxDtcsCode",
       "CrossMode", "Mode", "TStep", "Skip", "Power", "Comment", "URCALL", "RPT1CALL", "RPT2CALL", "DVCODE"]


def strip(s):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def write_chirp(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(HDR)
        for i, (n, f, m, st, cfr, cen, fi) in enumerate(sorted(rows, key=lambda r: r[1]), 1):
            name = strip(n).upper()
            assert len(name) <= 10, name
            pl = ("fiches" if FR else "Blätter" if DE else "bladen" if NL else "listy" if CS else "fichas" if ES else "аркуші" if UK else "листы" if RU else "fichas" if PT else "sheets") if ("," in fi) else F
            com = (cfr if FR else _pt(cfr, cen) if PT else cen) + (f" · {pl} {fi}" if fi else "") + f" · {E}"
            com = com.lstrip(" ·")
            w.writerow([i, name, f"{f:.6f}", "off", "0.000000", "", "88.5", "88.5", "023", "NN", "023", "Tone->Tone", m, f"{st:g}", "", "1.0W", com, "", "", "", ""])
    return len(rows)


VU = [r for r in CH if r[1] >= 18]; HFR = HF + [r for r in CH if r[1] < 18]
_FQ = "OBR_Frequences" if FR else "OBR_Frequenzen" if DE else "OBR_Frequenties" if NL else "OBR_Frekvence" if CS else "OBR_Frecuencias" if ES else "OBR_Frequencies" if UK or RU else "OBR_Frequencias" if PT else "OBR_Frequencies"
n1 = write_chirp(os.path.join(OUT, _FQ + "_VHF-UHF_CHIRP.csv"), VU)
n2 = write_chirp(os.path.join(OUT, _FQ + "_HF_CHIRP.csv"), HFR)
_AUTH = "frcan.csv" if FR else "intcan.csv"
n3 = write_author(os.path.join(OUT, _AUTH))

# --- Bandes (début et fin)
# (nom FR, nom EN, début MHz, fin MHz, modulation, pas kHz, usage FR, usage EN, fiche)
B = []
def b(nf, ne, d, f, m, st, uf, ue, fi): B.append((nf, ne, d, f, m, st, uf, ue, fi))
b("Grandes ondes (GO)", "Long wave (LW)", 0.1485, 0.2835, "AM", 9, "Radiodiffusion (Europe 153 - 279 kHz)", "Broadcasting (Europe 153 - 279 kHz)", "12")
b("Petites ondes (PO)", "Medium wave (MW)", 0.5265, 1.6065, "AM", 9, "Radiodiffusion (région 1 : 531 - 1602 kHz)", "Broadcasting (Region 1: 531 - 1602 kHz)", "12")
for n, d, f in (("120 m", 2300, 2495), ("90 m", 3200, 3400), ("75 m", 3900, 4000), ("60 m", 4750, 5060), ("49 m", 5900, 6200), ("41 m", 7200, 7450), ("31 m", 9400, 9900),
                ("25 m", 11600, 12100), ("22 m", 13570, 13870), ("19 m", 15100, 15800), ("16 m", 17480, 17900), ("15 m", 18900, 19020), ("13 m", 21450, 21850), ("11 m", 25670, 26100)):
    b(f"Ondes courtes {n}", f"Shortwave {n}", d / 1000, f / 1000, "AM", 5, "Radiodiffusion internationale", "International broadcasting", "1, 12")
b("FM (bande II)", "FM (band II)", 87.5, 108, "WFM", 100, "Radio FM, RDS", "FM radio, RDS", "12")
b("DAB / DAB+", "DAB / DAB+", 174, 240, "OFDM", 1536, "Radio numérique (blocs 5A à 13F)", "Digital radio (blocks 5A to 13F)", "12")
b("TNT (UHF)", "DTT (UHF)", 470, 694, "OFDM", 8000, "Télévision numérique (France)", "Digital TV (France)", "12")
for n, d, f, m, u in (("2200 m", 0.1357, 0.1378, "CW", "Modes lents (WSPR, QRSS)"), ("630 m", 0.472, 0.479, "CW", "Modes lents"), ("160 m", 1.81, 2.0, "LSB", "Nuit"), ("80 m", 3.5, 3.8, "LSB", "Nuit et régional"),
                      ("60 m", 5.3515, 5.3665, "USB", "Bande étroite (USB)"), ("40 m", 7.0, 7.2, "LSB", "Jour et nuit"), ("30 m", 10.1, 10.15, "CW", "CW et numérique"), ("20 m", 14.0, 14.35, "USB", "DX de jour"),
                      ("17 m", 18.068, 18.168, "USB", "DX"), ("15 m", 21.0, 21.45, "USB", "DX de jour"), ("12 m", 24.89, 24.99, "USB", "DX"), ("10 m", 28.0, 29.7, "USB", "DX selon le cycle solaire ; FM vers 29,6 MHz"),
                      ("6 m", 50.0, 52.0, "USB", "Ouvertures sporadiques en été"), ("2 m", 144.0, 146.0, "FM", "Relais, APRS, satellites"), ("70 cm", 430.0, 440.0, "FM", "Relais, satellites 435 - 438"),
                      ("23 cm", 1240.0, 1300.0, "FM", "Relais, ATV, satellites")):
    b(f"Radioamateur {n}", f"Amateur {n}", d, f, m, 1 if m in ("USB", "LSB", "CW") else 12.5, u + " (IARU région 1)", "IARU Region 1", "11")
b("CB 27 MHz", "CB 27 MHz", 26.965, 27.405, "AM / FM / BLU", 10, "40 canaux ; canal 9 urgence par convention", "40 channels; channel 9 emergency by convention", "13")
b("PMR446", "PMR446", 446.00625, 446.19375, "NFM", 12.5, "16 canaux, 0,5 W, libre avec un appareil agréé", "16 channels, 0.5 W, licence-free with an approved set", "13, R01")
b("LPD433", "LPD433", 433.075, 434.775, "NFM", 25, "69 canaux, 10 mW", "69 channels, 10 mW", "13, R01")
b("ISM 433", "ISM 433", 433.05, 434.79, "OOK / FSK / LoRa", 25, "Capteurs, télécommandes, LoRa", "Sensors, remotes, LoRa", "13, 23")
b("SRD 868 (LoRa, Meshtastic)", "SRD 868 (LoRa, Meshtastic)", 869.4, 869.65, "LoRa", 25, "10 % du temps, 500 mW e.r.p.", "10 % duty cycle, 500 mW e.r.p.", "24")
b("LoRa / SRD 863 - 870", "LoRa / SRD 863 - 870", 863.0, 870.0, "LoRa / FSK", 25, "Capteurs 868 MHz, LoRaWAN", "868 MHz sensors, LoRaWAN", "13, 23")
b("VOR / ILS localizer", "VOR / ILS localizer", 108.0, 117.95, "AM", 50, "Radionavigation aviation", "Aviation radio navigation", "18")
b("Aviation civile VHF", "Civil aviation VHF", 118.0, 136.975, "AM", 25, "Tours, approches, centres, ATIS (pas de 8,33 kHz)", "Towers, approach, centres, ATIS (8.33 kHz spacing)", "14")
b("ACARS", "ACARS", 131.5, 131.9, "AM (MSK)", 25, "Données avions", "Aircraft data", "14, 16")
b("VDL Mode 2", "VDL Mode 2", 136.7, 136.975, "D8PSK", 25, "Données avions", "Aircraft data", "14, 16")
b("Satellites météo 137 MHz", "137 MHz weather satellites", 137.0, 138.0, "QPSK (LRPT)", 12.5, "Meteor-M ; Orbcomm", "Meteor-M; Orbcomm", "42")
b("Marine VHF", "Marine VHF", 156.0, 162.05, "FM", 25, "Canal 16 en veille ; AIS 161,975 et 162,025", "Channel 16 watch; AIS 161.975 and 162.025", "19, 20, 28")
b("Glide path ILS", "ILS glide path", 329.15, 335.0, "AM", 150, "Guidage vertical (apparié au localizer)", "Vertical guidance (paired with localizer)", "18")
b("Aviation militaire UHF", "Military aviation UHF", 225.0, 399.975, "AM", 25, "243,000 : détresse militaire", "243.000: military distress", "14, 28")
b("Secours (TETRA, TETRAPOL)", "Emergency services (TETRA, TETRAPOL)", 380.0, 400.0, "numérique chiffré", 25, "Non écoutable (chiffré)", "Not listenable (encrypted)", "28, 47")
b("Radiosondes météo", "Weather radiosondes", 400.15, 406.0, "GFSK / FSK", 10, "Ballons lancés à 00 et 12 UTC", "Balloons launched at 00 and 12 UTC", "22")
b("Balises de détresse 406", "406 distress beacons", 406.0, 406.1, "BPSK", 1, "Détection seule, n'émets jamais", "Detection only, never transmit", "29")
b("ADS-B / mode S", "ADS-B / Mode S", 1090.0, 1090.0, "PPM", 0, "Positions des avions (SDR)", "Aircraft positions (SDR)", "15")
b("GPS L1 / Galileo E1", "GPS L1 / Galileo E1", 1575.42, 1575.42, "BPSK / BOC", 0, "Navigation par satellite (SDR, antenne active)", "Satellite navigation (SDR, active antenna)", "27")
b("Inmarsat-C", "Inmarsat-C", 1537.0, 1545.0, "BPSK", 0, "Alertes maritimes SafetyNET", "SafetyNET maritime alerts", "28, 42")
b("Iridium", "Iridium", 1616.0, 1626.5, "QPSK", 0, "Voix, SMS, ACARS", "Voice, SMS, ACARS", "42")
b("Wi-Fi et Bluetooth 2,4 GHz", "Wi-Fi and Bluetooth 2.4 GHz", 2400.0, 2483.5, "OFDM / GFSK", 0, "Bande ISM", "ISM band", "26")
with open(os.path.join(OUT, "OBR_Bandes.csv" if FR else "OBR_Baender.csv" if DE else "OBR_Banden.csv" if NL else "OBR_Pasma.csv" if CS else "OBR_Bands.csv" if UK or RU else "OBR_Bandas.csv" if PT else "OBR_Bands.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Nom", "Debut_MHz", "Fin_MHz", "Modulation", "Pas_kHz", "Usage", "Fiche"] if FR else ["Name", "Anfang_MHz", "Ende_MHz", "Modulation", "Raster_kHz", "Nutzung", "Blatt"] if DE else ["Naam", "Begin_MHz", "Einde_MHz", "Modulatie", "Stap_kHz", "Gebruik", "Blad"] if NL else ["Nazev", "Zacatek_MHz", "Konec_MHz", "Modulace", "Krok_kHz", "Pouziti", "List"] if CS else ["Nombre", "Inicio_MHz", "Fin_MHz", "Modulacion", "Paso_kHz", "Uso", "Ficha"] if ES else ["Назва", "Початок_МГц", "Кінець_МГц", "Модуляція", "Крок_кГц", "Використання", "Аркуш"] if UK else ["Название", "Начало_МГц", "Конец_МГц", "Модуляция", "Шаг_кГц", "Использование", "Лист"] if RU else ["Nome", "Inicio_MHz", "Fim_MHz", "Modulacao", "Passo_kHz", "Uso", "Ficha"] if PT else ["Name", "Start_MHz", "End_MHz", "Modulation", "Step_kHz", "Use", "Sheet"])
    for nf, ne, d, f, m, st, uf, ue, fi in sorted(B, key=lambda r: r[2]):
        w.writerow([nf if FR else _pt(nf, ne) if PT else ne, f"{d:.6f}", f"{f:.6f}", m, f"{st:g}", uf if FR else _pt(uf, ue) if PT else ue, fi])
print("ok", OUT, n1, "canaux VHF-UHF,", n2, "canaux HF,", n3, "canaux dans", _AUTH + ",", len(B), "bandes")
