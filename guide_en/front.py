# -*- coding: utf-8 -*-
from lib import *
from reportlab.platypus import Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm

FICHES = [
    (8, [('r01', 'R01', 'Transmitting: licences, licence-free bands and procedures'), ('r02', 'R02', 'Crisis communication plan: the PACE method')]),
    (0, [('1', '1', 'Waves, propagation and antennas'), ('2', '2', 'Listening settings'), ('3', '3', 'Equipment'), ('4', '4', 'Firmware'), ('5', '5', 'Recognizing a signal by ear'), ('6', '6', "CHIRP: programming the radio's channels"), ('7', '7', 'UV Studio'), ('7bis', '7 bis', 'The offline kit'), ('8', '8', 'CTCSS, DCS and DTMF: sub-tones and selective calling')]),
    (1, [('9', '9', 'Amateur radio bands'), ('10', '10', 'Broadcast bands: radio and television'), ('10b', '10', 'Regions 2 and 3: amateur radio and broadcast bands (continued)'), ('11', '11', 'Licence-free radio: PMR446, CB, LPD433, LoRa')]),
    (2, [('12', '12', 'Aviation and aviation weather'), ('13', '13', 'ADS-B'), ('14', '14', 'ACARS'), ('15', '15', 'ILS and VOR')]),
    (3, [('16', '16', 'AIS and ATIS'), ('17', '17', 'DSC, MMSI and NAVTEX')]),
    (4, [('18', '18', 'Radiosondes'), ('19', '19', 'Wireless sensors: rtl_433'), ('20', '20', 'Meshtastic'), ('21', '21', 'MeshCore'), ('22', '22', 'Bluetooth and Wi-Fi'), ('23', '23', 'GPS and GNSS: finding your position by satellite')]),
    (5, [('24', '24', 'Emergency frequencies'), ('25', '25', 'Distress beacons')]),
    (6, [('26', '26', 'HF DATA modes'), ('27', '27', 'RTTY'), ('28', '28', 'CCIR Selcall'), ('29', '29', 'APRS'), ('30', '30', 'KISS TNC'), ('31', '31', 'SSTV'), ('32', '32', 'Weather fax'), ('33', '33', 'Images in the waterfall'), ('34', '34', 'Satcom'), ('35', '35', 'SigID'), ('36', '36', 'Sig Finder'), ('37', '37', 'POCSAG: pagers'), ('38', '38', 'Digital voice: DMR, D-STAR, Fusion, M17…')]),
    (7, [('39', '39', 'Morse, alphabet, Q and CB codes, prefixes')]),
    (11, [('40', '40', 'Basic formulas'), ('41', '41', 'RLC circuits: resonance'), ('42', '42', 'Resistors'), ('43', '43', 'Capacitors'), ('44', '44', 'Toroids and coils'), ('45', '45', 'Diodes and transistors'), ('46', '46', 'Diode bridges'), ('47', '47', 'Measuring'), ('48', '48', 'Soldering and tools'), ('49', '49', 'Salvaging components')]),
    (9, [('k01', 'K01', 'UV-K1 external controls'), ('k02', 'K02', 'Multiboot (F4HWN): several firmwares in the same radio'), ('k03', 'K03', "The guide's firmwares: choose, flash, back up"), ('k04', 'K04', 'UV-K1 technical details and BK4829 radio chip'), ('k05', 'K05', 'Beken BK1080 FM chip'), ('k06', 'K06', 'Si4732 receiver: the modification'), ('k07', 'K07', 'Which tool for which sheet'), ('k08', 'K08', 'Spectrum analyzer (F + 5)'), ('k09', 'K09', 'Fusion firmware (F4HWN)'), ('k10', 'K10', 'Radio menu: all the settings'), ('k11', 'K11', 'Labs firmware (F4HWN): overlay apps'), ('k12', 'K12', 'Falcon firmware'), ('k13', 'K13', 'Sonic firmware (Robby69400)'), ('k14', 'K14', 'GOGUFW firmware'), ('k15', 'K15', 'Apex / NR7Y CW firmware'), ('k16', 'K16', 'F4HWN Si4732 firmware (IOTCU)'), ('k17', 'K17', 'Overlay apps: alphabetical list'), ('k18', 'K18', 'Overlay, panels: ACARS RX to ATIS DSC RX'), ('k19', 'K19', 'Overlay, panels: ATIS RX to CW QSO Auto'), ('k20', 'K20', 'Overlay, panels: CW Trainer to QR Map'), ('k21', 'K21', 'Overlay, panels: Resistor to ToneCall'), ('k21b', 'K21b', 'Overlay, panels: user apps'), ('k22', 'K22', 'M5Stack and K1Viewer: a remote screen'), ('k23', 'K23', 'Bluetooth module of the Si4732 board')]),
    (12, [('p01', 'P01', 'UV-K10 Pro: first annex, to be completed')]),
    (10, [('diy01', 'DIY01', 'Antennas to build: overview'), ('diy02', 'DIY02', 'Baluns and ununs'), ('diy03', 'DIY03', 'V dipole'), ('diy04', 'DIY04', 'Quarter-wave vertical'), ('diy05', 'DIY05', 'J-pole'), ('diy06', 'DIY06', 'End-fed half-wave wire (EFHW)'), ('diy07', 'DIY07', 'CJU (loop and whip)'), ('diy08', 'DIY08', 'IOio (EA4CYQ)'), ('diy09', 'DIY09', "EA1HBX's SATCOM"), ('diy10', 'DIY10', 'Turnstile I6IBE'), ('diy11', 'DIY11', 'Survival AM radio: diode and transistor'), ('diy12', 'DIY12', 'Multiband radio: AM, shortwave, SSB and CW'), ('diy13', 'DIY13', 'FM / AM / SW radio with Si4732 and ESP32'), ('diy14', 'DIY14', 'M5Stack: ready-to-use ESP32 modules'), ('diy15', 'DIY15', 'ATS Mini (V4): Si4732 receiver and firmwares'), ('diy16', 'DIY16', 'Off-grid power: batteries and solar'), ('diy17', 'DIY17', '12 V battery from 18650 cells'), ('diy18', 'DIY18', 'CW paddle to build'), ('diy19', 'DIY19', 'SWR bridge'), ('diy20', 'DIY20', 'Programming cable for UV-K1 and UV-K5 V3')]),
]
if MAN:
    FICHES.append((13, [('m01', 'M01', 'Sonic manual (Robby69400)'), ('m02', 'M02', 'GOGUFW manual (Gogu-Qs)'), ('m03', 'M03', 'Apex manual (NR7Y CW)'), ('m04', 'M04', 'Falcon 4K manual')]))

INDEX = [
    ('Si4732: modification, IOTCU board, firmware', ['K06', 'K16']),
    ('Bluetooth (module, SPP, headset)', ['K23']),
    ('K1WEB, IOTCU', ['K06', 'K16', 'K23']),
    ('POCSAG, pagers, DAPNET', ['37', 'K17']),
    ('Digital voice (DMR, D-STAR, Fusion, dPMR, TETRA, M17)', ['38']),
    ('Radio menu, settings', ['K10']),
    ('M5Stack, K1Viewer, Cardputer, Tab5', ['K22', 'DIY14']),
    ('Grove, ESP32, ESP Launchpad, M5Burner', ['DIY13', 'DIY14']),
    ('ChannelBook (app)', ['K17']),
    ('Phonetic alphabet, Morse', ['39']),
    ('Spectrum analyzer (F + 5)', ['K08']),
    ('Spectrum of waves: sound, radio, light', ['1']),
    ('IARU / ITU regions', ['9', '10']),
    ('UV Studio logos and app catalog', ['7', 'K17', 'K18']),
    ('CTCSS, DCS, sub-tones, tone squelch', ['8', '2']),
    ('DTMF, keypad selective calling', ['8', '28']),
    ('ACARS', ['14']),
    ('ADS-B, squawk 7700', ['13', '24']),
    ('AIS, AIS-SART', ['16', '25']),
    ('Bluetooth, BLE', ['22']),
    ('GPS, GLONASS, Galileo, GNSS, NMEA', ['23']),
    ('Wi-Fi, 2.4 GHz, 5 GHz, 6 GHz', ['22']),
    ('ATS Mini, ATS Mini firmwares', ['DIY15']),
    ('Meshtastic', ['20']),
    ('MeshCore', ['21']),
    ('LoRa', ['20', '21', '11']),
    ('UV-K1 and UV-K5 V3 keys by firmware', ['K09', 'K12', 'K13', 'K15']),
    ('Labs overlay apps (list, panels)', ['K11', 'K17', 'K18', 'K19', 'K20', 'K21', 'K21b']),
    ('KISS, TNC', ['30']),
    ('Antennas: sizes to use', ['1']),
    ('DIY radio, survival radio, radio to build', ['DIY11', 'DIY12', 'DIY13', 'DIY15']),
    ('NanoVNA, SWR, antenna measurement', ['1']),
    ('Balun, unun, choke', ['DIY02', 'DIY03', 'DIY06']),
    ('Antennas to build, plans (dipole, J-pole, EFHW)', ['DIY01', 'DIY03', 'DIY04', 'DIY05', 'DIY06']),
    ('APRS', ['29', '30']),
    ('Aviation ATIS', ['12']),
    ('Inland waterways ATIS', ['16']),
    ('406 MHz beacons (EPIRB, PLB, ELT)', ['25']),
    ('Amateur radio bands', ['9']),
    ('Broadcast (AM, FM, shortwave)', ['10']),
    ('CB, PMR446, LPD433, LoRa', ['11']),
    ('RTL-SDR dongle', ['3']),
    ('Si4732 (HF receiver)', ['3', 'K06', 'DIY13', 'DIY15']),
    ('Q code, RST, CB code (10 codes)', ['39']),
    ('CW', ['5', '35', '39']),
    ('DSC', ['17']),
    ('FT8, FT4, PSK31', ['26']),
    ('Weather fax (radiofax)', ['32']),
    ('Firmwares (Fusion, Labs, Apex, Falcon, Sonic, GOGUFW)', ['K03']),
    ('ILS', ['15']),
    ('Amateur radio callsigns', ['39']),
    ('Images in the spectrum', ['33']),
    ('METAR, aviation weather', ['12']),
    ('MMSI, MID', ['17']),
    ('NAVTEX', ['17']),
    ('Propagation', ['1']),
    ('Direction finding', ['36']),
    ('Radiosondes', ['18']),
    ('Settings (mode, bandwidth, squelch)', ['2']),
    ('RTTY', ['27']),
    ('rtl_433 (433 and 868 MHz sensors)', ['19']),
    ('Satellites (NOAA, Meteor, Iridium, Inmarsat)', ['34']),
    ('Selcall', ['28']),
    ('SigID', ['35']),
    ('SSTV', ['31']),
    ('Emergencies: frequencies', ['24']),
    ('UV Studio, CHIRP', ['K03', '6']),
    ('Transmitting, licence, callsign, amateur radio exam', ['R01', '9', '11']),
    ('MAYDAY, PAN-PAN, distress procedure', ['R01', '24', '25']),
    ('Communication plan, PACE, monitoring, emergency network', ['R02', '24']),
    ('Power, battery, solar, autonomy', ['DIY16', 'DIY17']),
    ('12 V battery, 18650 cells, BMS, motorcycle terminals, USB', ['DIY17']),
    ('DIY radio, antennas, power (chapter 10)', ['DIY01', 'DIY16']),
    ('Multiboot, firmware slots', ['K02']),
    ('BK4829, BK1080, UV-K1 chips', ['K04', 'K05']),
    ('UV-K1 external controls', ['K01']),
    ('CHIRP, .img and .csv files, Python driver, developer mode', ['6']),
    ("Programming the radio's channels", ['6']),
]

st_t = ParagraphStyle("t", fontName="DV-B", fontSize=34, leading=38, textColor=NAVY)
st_s = ParagraphStyle("s", fontName="DV", fontSize=13, leading=18, textColor=GREY)
st_c = ParagraphStyle("c", fontName="DV-B", fontSize=10, leading=13, textColor=colors.white)
st_f = ParagraphStyle("f", fontName="DV", fontSize=8.6, leading=11)


def pg(key, part=None):
    """Page of a sheet within its part (numbering restarts in each part)."""
    p = STATE.get("pages", {}).get(key)
    if not p:
        return "-"
    return str(rel_page(p, part or part_of(key))) if DOC == "all" else str(p)


def pdfpage(key):
    p = STATE.get("pages", {}).get(key)
    return str(p) if p else "-"


from reportlab.lib.styles import ParagraphStyle as _PS
_ST_LV = _PS("lv", parent=st_f, fontSize=7.5, leading=9, alignment=1)


def _lvdots(n):
    """Level dots for the contents (●●○), in the level color."""
    import levels as _lv
    lv = _lv.level(n)
    if not lv:
        return ""
    return f'<font color="{_lv.COLORS[lv]}">' + "●" * lv + '</font><font color="#B8B2C4">' + "○" * (3 - lv) + "</font>"



BOOKF = "EnOpenBookRadio"
_FD = dict(FICHES)


def fiches_of(part):
    if DOC == "all" and part not in PARTS:
        return []
    return [(c, _FD[c]) for c in PART_ORDER[part] if c in _FD]


FICHES_DOC = fiches_of("book" if DOC == "all" else DOC)
_ST_OFF = ParagraphStyle("off", parent=st_f, textColor=colors.HexColor("#5F6B76"))


def _somm(items_list):
    out = []
    for ci, items in items_list:
        num, nom, long_, bg, fg = CHAPS[ci]
        rows = [[Paragraph(f"{num}", st_c), Paragraph(long_, st_c), "", ""]]
        for key, n, title in items:
            rows.append(["", Paragraph(f'<a href="#{key}" color="#1A5FB4"><b>Sheet {n}</b> · {title}</a>', st_f), Paragraph(_lvdots(n), _ST_LV),
                         Paragraph(f'<a href="#{key}" color="#1A5FB4">p. {pg(key)}</a>', st_f)])
        t = Table(rows, colWidths=[12 * mm, FW - 48 * mm, 16 * mm, 20 * mm])
        col = colors.HexColor(bg)
        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), col), ("BACKGROUND", (0, 1), (0, -1), col),
                               ("ALIGN", (3, 1), (3, -1), "RIGHT"), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                               ("TOPPADDING", (0, 0), (-1, -1), 1.0), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.0),
                               ("LINEBELOW", (1, 1), (-1, -1), 0.3, RULE)]))
        out += [t, Spacer(1, 1.1 * mm)]
    return out


def _parts_table():
    """The four parts of the file, with their PDF pages: to split the book yourself."""
    ps = STATE.get("part_start", {})
    rows = [["Part", "Contents", "PDF pages", "Version"]]
    for p, txt in tuple(x for x in (("book", "Introduction, chapters 1 to 10, section R, credits, notes to the future AI"),
                   ("uvk", "Sheets K01 to K23"), ("man", "Manuals M01 to M04: Sonic, GOGUFW, Apex, Falcon"), ("pro", "Sheet P01")) if x[0] in PARTS):
        st = ps.get(p); ln = part_len(p)
        rng = f"{st} to {st + ln}" if st and ln else "-"  # including the part's back cover
        name = f'<a href="#part_{p}" color="#1A5FB4"><b>{PART_NAME[p]}</b></a>' if p != "book" else "<b>Book</b>"
        rows.append([name, txt, rng, PART_VER[p].replace(" essai", "")])
    if "pro" not in PARTS:
        rows.append(["<b>UV-K10 Pro Annex</b>", "Coming later: it will join the file as a 4th part if open source firmwares come out for this radio", "-", "-"])
    return [Tab(rows, [2.1, 3.7, 1.2, 1.0], bold_first=False)]


def _index(only_local, part="book"):
    import unicodedata
    extra = [
        ('VOR, radial, DVOR, DME', ['15']), ('JS8Call, WSPR', ['26']), ('Winlink, VARA, ARDOP', ['26']),
        ('LoRa APRS, APRS 9600 baud', ['29']), ('Radiosondes: launch sites, modulation', ['18']),
        ('DFU mode, failed flash', ['K03']), ('SMA male and female, RTL-SDR Blog V4', ['3']),
        ('Portable Yagi, QFH, discone', ['DIY01']), ('ADRASEC', ['R01']), ('CRR, marine VHF, MMSI', ['R01', '17']),
        ('RRF, ANTARES, INPT', ['24']), ('Second-generation beacons (SGB)', ['25']),
        ('BeiDou, EGNOS, SBAS', ['23']), ('SFI, K index, gray line', ['1']),
        ('Paddle, CW key to build, mic socket interface', ['DIY18']), ('SWR bridge (return-loss bridge)', ['DIY19']), ('Programming cable (USB-C, Kenwood-type dual plug, USB-serial module)', ['DIY20']), ('Offline kit, UV Studio without Internet', ['7 bis']), ('LM317, adjustable regulator', ['46']), ('JFET HF preamp (J310), band filter', ['DIY12']), ('QRP frequencies', ['9', '39']), ('UV-K10 Pro', ['P01']), ('UV-K5 V3 (with UV-K1)', ['3', '4', 'K03', 'K09']),
    ]
    if part == "uvk" or (DOC == "all" and not only_local):
        import c15 as _c15
        for _key, _names in zip(_c15.SHEET_KEYS, _c15._chunks()):
            for _n in _names:
                extra.append((_c15._title(_n) + " (overlay app)", ['K17', _key]))
        for _c in _c15.COMMUNITY:
            extra.append((_c[1] + " (user app)", ['K17', 'K21b']))
    elif DOC != "all":
        extra.append(('Overlay apps (one by one)', ['K17', 'K18', 'K19', 'K20', 'K21', 'K21b']))
    def _k(e):
        return unicodedata.normalize('NFD', e[0]).encode('ascii', 'ignore').decode().lower()
    IDX = sorted(INDEX + extra, key=_k)
    IDX = [(a, [k for k in b if DOC != "all" or part_of(k) in PARTS]) for a, b in IDX]
    IDX = [e for e in IDX if e[1]]
    if only_local:
        IDX = [e for e in IDX if any((part_of(k) == part) if DOC == "all" else is_local(k) for k in e[1])]
    half = (len(IDX) + 1) // 2
    rows = []
    _o = lambda k: (0, int(re.match(r'\d+', k).group()), k) if k[0].isdigit() else (1, k)
    f = lambda e: ("sheet " + ", ".join(link(k) for k in sorted(e[1], key=_o))) if e[1] else ""
    for i in range(half):
        a = IDX[i]
        b = IDX[i + half] if i + half < len(IDX) else ("", [])
        rows.append([Paragraph(a[0], st_f), Paragraph(f(a), st_f), Paragraph(b[0], st_f), Paragraph(f(b), st_f)])
    t = Table(rows, colWidths=[FW * 0.28, FW * 0.17, FW * 0.28, FW * 0.17], hAlign="LEFT")
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -1), 0.3, RULE),
                           ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5)]))
    return [t]


def _chapband(order=None):
    rows = []
    sty = [("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("TOPPADDING", (0, 0), (-1, -1), 5)]
    for i, ci_ in enumerate(order or ORDER):
        num, nom, long_, bg, fg = CHAPS[ci_]
        rows.append([Paragraph(num, st_c), Paragraph(long_, st_c)])
        sty += [("BACKGROUND", (0, i), (0, i), colors.HexColor(bg)), ("BACKGROUND", (1, i), (1, i), colors.HexColor(bg))]
    t = Table(rows, colWidths=[14 * mm, FW * 0.62], hAlign="LEFT")
    t.setStyle(TableStyle(sty + [("LINEBELOW", (0, 0), (-1, -1), 2, colors.white)]))
    return t


def _nb(lst):
    return sum(1 for _c, _i in lst for _k in _i if _k[0] != '10b')


def story():
    if DOC in ("uvk", "pro"):
        return story_annex(DOC)
    return story_book()


def story_annex(part):
    pro = part == "pro"
    man = part == "man"
    lst = fiches_of(part)
    titre = PART_NAME[part]
    n = _nb(lst)
    s = [Spacer(1, 25 * mm), Paragraph(titre, st_t), Spacer(1, 4 * mm),
         Paragraph((f"{n} firmware manuals, in English, to complete the <b>Radio Listening Guide</b> ({BOOKF})." if man else f"{n} sheet{'s' if n > 1 else ''} to complete the <b>Radio Listening Guide</b> ({BOOKF})."), st_s),
         Spacer(1, 3 * mm),
         Paragraph(("These manuals complete sheets K12 to K15 of the UV-K1 / UV-K5 V3 Annex: the sheet sums up the firmware, the manual gives the details." if man else "This annex is not meant to be read on its own: it refers to the book for the basics (waves, antennas, settings, law, bands, modes) without repeating them."), st_s),
         Spacer(1, 10 * mm), _chapband(PART_ORDER[part]), Spacer(1, 10 * mm)]
    s += [H("How to use this annex")]
    s += Bul([
        "<b>It is part of the same file as the book</b>, after the book, and has its own page numbering and its own version (at the bottom of the page). You can split it off to print it or carry it on its own: it starts at its title page and ends at its back cover (table “The parts of this file”, in the book's contents).",
        "<b>Keep the book close by.</b> The sheets with a plain number (1 to 49, 7 bis), sheets DIY01 to DIY20 and sheets R01 and R02 (regulations) are in the Book part; " +
        {"pro": "sheets K01 to K23 in the UV-K1 / UV-K5 V3 Annex; manuals M01 to M04 in the Manuals Annex.",
         "man": "sheets K01 to K23 (including the sheet for each firmware) in the UV-K1 / UV-K5 V3 Annex; sheet P01 in the UV-K10 Pro Annex.",
         "uvk": "the full firmware manuals (M01 to M04) in the Manuals Annex."}[part] if (part == "pro" or "pro" in PARTS) else {"man": "sheets K01 to K23 (including the sheet for each firmware) in the UV-K1 / UV-K5 V3 Annex.", "uvk": "the full firmware manuals (M01 to M04) in the Manuals Annex."}[part],
        "Cross-references <font color='#1A5FB4'><u>underlined in blue</u></font> are links, including to the other parts. If you have split off the annex, those pointing outside it no longer work, but the sheet number is still written: open the book at that number.",
        "Levels (dots), badges and the edge color read the same way as in the book (“How to read a sheet”, at the start of the book).",
        "Same rules as the book: listening is free, transmitting needs a licence or a licence-free band (sheet R01); CC BY-NC-SA 4.0 licence, free of charge, not for sale.",
    ])
    s += [PageBreak(), H("Annex contents")]
    s += _somm(lst)
    s += [Paragraph(f"Pages of this annex. <b>Book</b>: sheets 1 to 49, DIY01 to DIY20, R01 and R02, credits (start of the file). <b>List of changes</b>: EN-listofchange-OBRadio.pdf.", st_f)]
    if part == "uvk":
        s += [PageBreak(), H("Annex index")]
        s += [P("Only the subjects covered in this annex are listed; the full index is in the book.", st_cap)]
        s += _index(True, part)
    return s


def story_book():
    s = [Spacer(1, 25 * mm), Paragraph("Radio Listening Guide", st_t), Spacer(1, 4 * mm),
         Paragraph(f"{_nb(FICHES_DOC)} sheets to understand, listen to and identify signals, with a UV-K1 or a UV-K5 V3, its open source firmwares and an SDR dongle.", st_s),
         Spacer(1, 3 * mm),
         Paragraph("Any radio with similar features can also be used for basic listening. Two annexes, at the end of this file, complete it: UV-K1 / UV-K5 V3 and Firmware Manuals.", st_s),
         Spacer(1, 3 * mm),
         Spacer(1, 7 * mm)]
    t = _chapband()
    s += [t, Spacer(1, 10 * mm),
          Paragraph("Values “from memory” must be checked before use; the sheets show what has been confirmed online.", st_f),
          PageBreak()]

    # contents
    s += [H("Contents")]
    s += _somm(FICHES_DOC)
    s += [Spacer(1, 2 * mm), Paragraph("<b>Annexes</b>, after the book in this file; each part has its own page numbering: the numbers below are those of the annex.", st_f), Spacer(1, 1.5 * mm)]
    s += _somm(fiches_of("uvk") + fiches_of("man") + fiches_of("pro"))
    s += [Spacer(1, 2 * mm), H("The parts of this file")]
    s += [P("The file brings together three parts, each with its own title page, page numbering and version. Each part ends with its own back cover. To keep only one, split the PDF at the pages shown (for example with the “Print to PDF” option of your reader, from first page to last).", st_cap)]
    s += _parts_table()
    s += [Paragraph(f'<a href="#credits" color="#1A5FB4"><b>Credits</b></a> · <a href="#credits" color="#1A5FB4">p. {pg("credits")}</a> · <a href="#futur" color="#1A5FB4"><b>Notes to the future AI</b></a> · <a href="#futur" color="#1A5FB4">p. {pg("futur")}</a>', st_f),
          Paragraph("<b>List of changes</b>: published separately, in the file EN-listofchange-OBRadio.pdf, which comes with the book. <b>Alternative firmwares</b> (outside the F4HWN family, multiboot compatibility and apps): separate booklet, EnBookUVK1-K5V3-AltFw (same version as the book).", st_f), PageBreak()]

    # how to use
    s += [H("How to use this book")]
    s += [Note("Listening is free, transmitting is not.",
               "This guide is about reception. Depending on the service, transmitting requires an amateur radio callsign, approved equipment and compliance with local regulations. "
               "Never transmit on a distress frequency (121.5; 156.8; 243; 406 MHz; 2182 kHz) and never replay a command you have picked up. "
               "Do not disclose private exchanges you hear."), Sp(4)]
    s += [H("How to read a sheet")]
    s += Bul([
        "Each chapter has its own color, shown in the band at the top of the page: the current chapter is the larger tab, with its number.",
        "The right edge of each page has a strip in the chapter color, with a triangle at the bottom right showing the sheet number: if you print in color, you can find a sheet by flicking through the edge of the book.",
        "The badge at the top right shows the reliability or the source: “checked online”, “partly checked”, “from memory, to be checked” or “values from memory”, or the source used (guide, manual, leaflet).",
        "Under this badge, the dots give the <b>level</b> of the sheet, also shown in the contents: <font color='#2E9E4F'>●</font>○○ <b>beginner</b> (no prior knowledge needed), <font color='#F29D12'>●●</font>○ <b>intermediate</b> (read the basic sheets first), <font color='#D63B2F'>●●●</font> <b>advanced</b> (soldering, electronics or programming). To get started, follow the green sheets.",
        "Cross-references (“sheet 17”) avoid repeating information: antenna sizes are on sheet 1, tools on sheet 3, emergencies and DSC on sheets 17, 24 and 25.",
        "A cross-reference <font color='#1A5FB4'><u>underlined in blue</u></font> is a link. Sheets K01 to K23 and manuals M01 to M04 are in the <b>annexes</b>, at the end of the file: the book can be read without them. Pages are counted separately in each part: at the bottom of the page, “UV-K1 / UV-K5 V3 Annex · Page 12” is page 12 of that annex.",
    ])
    s += [H("Chapters and annexes")]
    s += Bul([
        "<b>Chapters 1 to 8</b>: listening (basics, bands, aviation, sea, sondes, emergencies, DATA modes, radio language). They apply to all of Europe (ITU region 1); the “Regions 2 and 3” pages of sheet 10 give the bands for the other regions.",
        "<b>Chapter 9: Going further</b>: practical electronics (sheets 40 to 49). The DIY projects refer to it for more depth.",
        "<b>Chapter 10: DIY, antennas, radios, power (sheets DIY01 to DIY20)</b>: what you can build, from the antenna to the battery, and the M5Stack modules (sheet DIY14).",
        "<b>Section R: Regulations and transmitting (sheets R01 and R02)</b>, after chapter 10. <b>It depends on the country</b>: licences, licence-free bands, power levels and procedures change from one country to another; it describes France. You are free to keep it or replace it with your own country's; the other sheets do not depend on it.",
        "Then the <b>Credits</b> and the <b>Notes to the future AI</b>, which close the Book part.",
        "<b>UV-K1 / UV-K5 V3 Annex (sheets K01 to K23)</b>: the radio, its firmwares (Fusion, Labs, Sonic, GOGUFW, Apex, Falcon…), the menu, the overlay apps, K1Viewer and Bluetooth.",
        "<b>Manuals Annex (M01 to M04)</b>: the original manuals of Sonic, GOGUFW, Apex and Falcon, in English.",
        "<b>UV-K10 Pro Annex</b>: coming later. It will join this file as a fourth part if open source firmwares come out for this radio.",
        "The annexes are not read without the book: they refer to it for the basics. The book, however, can be read on its own.",
    ])
    s += [H("Two tools for the whole guide")]
    s += Bul([
        "<b>UV-K1 and UV-K5 V3</b> and their open source firmwares (Fusion, Labs, Apex, Falcon, Sonic, GOGUFW): VHF/UHF listening, HF with the Si4732, built-in apps. See sheet 3 and the UV-K1 / UV-K5 V3 Annex (sheets K01 to K16).",
        "<b>RTL-SDR dongle</b>: everything that needs decoding (ADS-B, ACARS, AIS, radiosondes, rtl_433, satellites). See sheets 3, 13, 14, 16, 18, 19 and 34.",
    ])
    s += [H("Where to start")]
    s += [Tab([
        ["I want to...", "Sheets"],
        ["Understand the basics and choose the antenna", "1, 2, 3"],
        ["Know what I am hearing", "5, then the chapter for the service"],
        ["Program my radio's channels (CHIRP)", "6"],
        ["Follow aircraft", "12 to 15"],
        ["Follow ships", "16, 17"],
        ["Track a weather balloon or sensors", "18, 19, 20, 21"],
        ["Understand Bluetooth and Wi-Fi", "22"],
        ["Know what to do if I hear a distress call", "24, 25"],
        ["Decode digital signals or images", "26 to 34"],
        ["Find where a signal comes from", "35, 36"],
        ["Understand the electronics of a circuit", "40 to 49"],
        ["Flash, back up, install apps", "4, 7, 7 bis, K03"],
        ["Know whether and how I can transmit", "R01"],
        ["Prepare a crisis communication plan", "R02"],
        ["Build an antenna, a radio, its power supply, a cable or a CW key", "DIY01 to DIY20"],
        ["Learn everything about my UV-K1 or UV-K5 V3 (annex)", "K01 to K23"],
        ["Read the full manual of a firmware (Sonic, GOGUFW, Apex, Falcon)", "M01 to M04"],
    ], [5.2, 2.8], bold_first=False), PageBreak()]

    # index
    s += [H("Subject index")]
    s += _index(False, "book")
    return s
