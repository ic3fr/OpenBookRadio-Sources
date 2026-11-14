# -*- coding: utf-8 -*-
from lib import *
from reportlab.platypus import Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm

FICHES = [
    (8, [('r01', 'R01', 'Émettre : licences, bandes libres et procédures'), ('r02', 'R02', 'Plan de communication de crise : la méthode PACE')]),
    (0, [('1', '1', 'Ondes, propagation et antennes'), ('2', '2', "Réglages d'écoute"), ('3', '3', 'Matériel'), ('4', '4', 'Firmware'), ('5', '5', "Reconnaître un signal à l'oreille"), ('6', '6', 'Visualiser un signal'), ('7', '7', 'CHIRP : programmer les canaux de la radio'), ('8', '8', 'UV Studio'), ('9', '9', 'Le kit hors ligne'), ('10', '10', 'CTCSS, DCS et DTMF : sous-tons et appel sélectif')]),
    (1, [('11', '11', 'Bandes radioamateur'), ('12', '12', 'Bandes broadcast : radio et télévision'), ('12b', '12', 'Régions 2 et 3 : bandes radioamateur et broadcast (suite)'), ('13', '13', 'Radio libre : PMR446, CB, LPD433, LoRa')]),
    (2, [('14', '14', 'Aviation et météo aéronautique'), ('15', '15', 'ADS-B'), ('16', '16', 'ACARS'), ('17', '17', 'HFDL : les avions en ondes courtes'), ('18', '18', 'ILS et VOR')]),
    (3, [('19', '19', 'AIS et ATIS'), ('20', '20', 'DSC, MMSI et NAVTEX'), ('21', '21', "Sous l'océan")]),
    (4, [('22', '22', 'Radiosondes'), ('23', '23', 'Capteurs sans fil : rtl_433'), ('24', '24', 'Meshtastic'), ('25', '25', 'MeshCore'), ('26', '26', 'Bluetooth et Wi-Fi'), ('27', '27', 'GPS et GNSS : se repérer par satellite')]),
    (5, [('28', '28', "Fréquences d'urgence"), ('29', '29', 'Balises de détresse')]),
    (6, [('30', '30', 'Modes DATA HF'), ('31', '31', 'WSPR et balises de propagation'), ('32', '32', "NBEMS : messages et formulaires d'urgence sans Internet"), ('33', '33', 'RTTY'), ('34', '34', 'Selcall CCIR'), ('35', '35', "ALE : l'appel automatique en ondes courtes"), ('36', '36', 'APRS'), ('37', '37', 'KISS TNC'), ('38', '38', 'SSTV'), ('39', '39', 'Fax météo'), ('40', '40', 'Signaux horaires : l\'heure exacte par radio'), ('41', '41', 'Images dans le waterfall'), ('42', '42', 'Satcom'), ('43', '43', 'SigID'), ('44', '44', 'Radars, sondeurs et parasites'), ('45', '45', 'Sig Finder'), ('46', '46', 'POCSAG : les messageurs'), ('47', '47', 'Voix numérique : DMR, D-STAR, Fusion, M17…'), ('48', '48', "Communiquer sous l'eau"), ('49', '49', 'Radioastronomie et radio naturelle VLF'), ('50', '50', 'Décodeurs : quel logiciel pour quel mode')]),
    (7, [('51', '51', 'Morse, alphabet, codes Q et CB, préfixes')]),
    (11, [('52', '52', 'Formules de base'), ('53', '53', 'Circuits RLC : la résonance'), ('54', '54', 'Symboles électroniques : lire un schéma'), ('55', '55', 'Logique et numération : binaire, hexadécimal, ASCII'), ('56', '56', 'Résistances'), ('57', '57', 'Condensateurs'), ('58', '58', 'Tores et bobines'), ('59', '59', 'Diodes et transistors'), ('60', '60', 'Ponts de diodes'), ('61', '61', 'Mesurer'), ('62', '62', 'Souder et outils'), ('63', '63', 'Récupérer des composants')]),
    (9, [('k01', 'K01', "Commandes extérieures de l'UV-K1"), ('k02', 'K02', 'Multiboot (F4HWN) : plusieurs firmwares dans la même radio'), ('k03', 'K03', 'Les firmwares du guide : choisir, flasher, sauvegarder'), ('k04', 'K04', "Technique de l'UV-K1 et puce radio BK4829"), ('k05', 'K05', 'Puce FM Beken BK1080'), ('k06', 'K06', 'Récepteur Si4732 : la modification'), ('k07', 'K07', 'Quel outil pour quelle fiche'), ('k08', 'K08', 'Analyseur de spectre (F + 5)'), ('k09', 'K09', 'Firmware Fusion (F4HWN)'), ('k10', 'K10', 'Menu de la radio : tous les réglages'), ('k11', 'K11', 'Firmware Labs (F4HWN) : applications overlay'), ('k12', 'K12', 'Firmware Falcon'), ('k13', 'K13', 'Firmware Sonic (Robby69400)'), ('k14', 'K14', 'Firmware GOGUFW'), ('k15', 'K15', 'Firmware Brass / NR7Y CW'), ('k16', 'K16', 'Firmware F4HWN Si4732 (IOTCU)'), ('k17', 'K17', 'Applications overlay : liste alphabétique'), ('k18', 'K18', 'Overlay, pavés : ACARS RX à ATIS DSC RX'), ('k19', 'K19', 'Overlay, pavés : ATIS RX à CW QSO Auto'), ('k20', 'K20', 'Overlay, pavés : CW Trainer à QR Map'), ('k21', 'K21', 'Overlay, pavés : Resistor à ToneCall'), ('k22', 'K22', 'Overlay, pavés : applications des utilisateurs'), ('k23', 'K23', 'M5Stack et K1Viewer : un écran déporté'), ('k24', 'K24', 'Module Bluetooth de la carte Si4732')]),
    (12, [('p01', 'P01', 'UV-K10 Pro : première annexe, à compléter')]),
    (10, [('diy01', 'DIY01', "Antennes à fabriquer : vue d'ensemble"), ('diy02', 'DIY02', 'Baluns et ununs'), ('diy03', 'DIY03', 'Dipôle en V'), ('diy04', 'DIY04', "Verticale quart d'onde"), ('diy05', 'DIY05', 'J-pole'), ('diy06', 'DIY06', 'Fil demi-onde (EFHW)'), ('diy07', 'DIY07', 'CJU (boucle et tige)'), ('diy08', 'DIY08', 'IOio (EA4CYQ)'), ('diy09', 'DIY09', "SATCOM d'EA1HBX"), ('diy10', 'DIY10', 'Turnstiles I6IBE et TarSat STE'), ('diy11', 'DIY11', 'Radio AM de survie : diode et transistor'), ('diy12', 'DIY12', 'Radio multibande : AM, ondes courtes, BLU et CW'), ('diy13', 'DIY13', 'Radio FM / AM / OC avec Si4732 et ESP32'), ('diy14', 'DIY14', "M5Stack : des modules ESP32 prêts à l'emploi"), ('diy15', 'DIY15', 'ATS Mini (V4) : récepteur Si4732 et firmwares'), ('diy16', 'DIY16', 'Alimentation autonome : batteries et solaire'), ('diy17', 'DIY17', 'Batterie 12 V avec des cellules 18650'), ('diy18', 'DIY18', 'Paddle CW à fabriquer'), ('diy19', 'DIY19', 'Pont de mesure du ROS'), ('diy20', 'DIY20', 'Câble de programmation pour UV-K1 et UV-K5 V3'), ('diy21', 'DIY21', 'Hydrophone à fabriquer')]),
]
if MAN:
    FICHES.append((13, [('m01', 'M01', 'Manuel Sonic (Robby69400)'), ('m02', 'M02', 'Manuel GOGUFW (Gogu-Qs)'), ('m03', 'M03', 'Manuel Brass (ex-NR7Y CW)'), ('m04', 'M04', 'Manuel Falcon 4K'), ('m05', 'M05', 'Notice TarSat STE (Robin Couton)'), ('m06', 'M06', 'Tutoriel IOTCU : carte Si4732 et Bluetooth'), ('m07', 'M07', 'Manuel Karina (autumn rain)')]))

INDEX = [
    ('Sous-marins : radio VLF et ELF, ZEVS, HWU', ['21', '48']),
    ('Sous l\'eau : sonar, téléphone sous-marin (UQC), modems JANUS, hydrophone', ['21', '48']),
    ('Baleines, cachalots, dauphins : sons sous-marins', ['48']),
    ('Hydrophone à fabriquer (piézo, TL072)', ['DIY21']),
    ('Radioastronomie : Soleil, Jupiter, hydrogène, pulsars', ['49']),
    ('Radio naturelle VLF : sifflements, tweeks, chœur de l\'aube, SID', ['49']),
    ('JT65, MSK144, MFSK16', ['30']),
    ('OFDM, DSSS (étalement de spectre)', ['30']),
    ('NDB (radiophare non directionnel)', ['18']),
    ('SELCAL (appel sélectif des avions)', ['17']),
    ('SITOR-A, AMTOR', ['20']),
    ('TPMS : capteurs des pneus', ['23', 'K17']),
    ('QRN, QSB, fading, aurore, météores, EME', ['1']),
    ('UVB-76, balises à une lettre, CODAR, STANAG, Link-11', ['44']),
    ('CubeSat, ISS, Doppler, Spoutnik', ['42']),
    ('Si4732 : modification, carte IOTCU, firmware', ['K06', 'K16']),
    ('Bluetooth (module, SPP, casque)', ['K24']),
    ('K1WEB, IOTCU', ['K06', 'K16', 'K24']),
    ('POCSAG, messageurs, DAPNET', ['46', 'K17']),
    ('Voix numérique (DMR, D-STAR, Fusion, dPMR, TETRA, M17)', ['47']),
    ('Menu de la radio, réglages', ['K10']),
    ('M5Stack, K1Viewer, Cardputer, Tab5', ['K23', 'DIY14']),
    ('Grove, ESP32, ESP Launchpad, M5Burner', ['DIY13', 'DIY14']),
    ('ChannelBook (application)', ['K17']),
    ('Alphabet phonétique, Morse', ['51']),
    ('Analyseur de spectre (F + 5)', ['K08']),
    ('Spectre des ondes : son, radio, lumière', ['1']),
    ('Régions IARU / UIT', ['11', '12']),
    ('Logos et catalogue des applications UV Studio', ['8', 'K17', 'K18']),
    ('CTCSS, DCS, sous-tons, squelch à tonalité', ['10', '2']),
    ('DTMF, appel sélectif à touches', ['10', '34']),
    ('ACARS', ['16']),
    ('ADS-B, squawk 7700', ['15', '28']),
    ('AIS, AIS-SART', ['19', '29']),
    ('Bluetooth, BLE', ['26']),
    ('GPS, GLONASS, Galileo, GNSS, NMEA', ['27']),
    ('Wi-Fi, 2,4 GHz, 5 GHz, 6 GHz', ['26']),
    ('ATS Mini, firmwares ATS Mini', ['DIY15']),
    ('Meshtastic', ['24']),
    ('MeshCore', ['25']),
    ('LoRa', ['24', '25', '13']),
    ("Touches de l'UV-K1 et de l'UV-K5 V3 par firmware", ['K09', 'K12', 'K13', 'K15']),
    ('Applications overlay Labs (liste, pavés)', ['K11', 'K17', 'K18', 'K19', 'K20', 'K21', 'K22']),
    ('KISS, TNC', ['37']),
    ('Antennes : tailles à utiliser', ['1']),
    ('Radio DIY, radio de survie, radio à fabriquer', ['DIY11', 'DIY12', 'DIY13', 'DIY15']),
    ("NanoVNA, ROS, mesure d'antenne", ['1']),
    ('Balun, unun, choke', ['DIY02', 'DIY03', 'DIY06']),
    ('Antennes à fabriquer, plans (dipôle, J-pole, EFHW)', ['DIY01', 'DIY03', 'DIY04', 'DIY05', 'DIY06']),
    ('APRS', ['36', '37']),
    ('ATIS aéronautique', ['14']),
    ('ATIS voies navigables', ['19']),
    ('Balises 406 MHz (EPIRB, PLB, ELT)', ['29']),
    ('Bandes radioamateur', ['11']),
    ('Broadcast (AM, FM, ondes courtes)', ['12']),
    ('CB, PMR446, LPD433, LoRa', ['13']),
    ('Clé RTL-SDR', ['3']),
    ('Si4732 (récepteur HF)', ['3', 'K06', 'DIY13', 'DIY15']),
    ('Code Q, RST, code CB (codes 10)', ['51']),
    ('CW', ['5', '43', '51']),
    ('DSC', ['20']),
    ('FT8, FT4, PSK31', ['30']),
    ('Fax météo (radiofax)', ['39']),
    ('Firmwares (Fusion, Labs, Brass, Falcon, Sonic, GOGUFW)', ['K03']),
    ('ILS', ['18']),
    ('Indicatifs radioamateur', ['51']),
    ('Images dans le spectre', ['41']),
    ('METAR, météo aéronautique', ['14']),
    ('MMSI, MID', ['20']),
    ('NAVTEX', ['20']),
    ('Propagation', ['1']),
    ('Radiogoniométrie', ['45']),
    ('Radiosondes', ['22']),
    ('Réglages (mode, bande passante, squelch)', ['2']),
    ('RTTY', ['33']),
    ('rtl_433 (capteurs 433 et 868 MHz)', ['23']),
    ('Satellites (NOAA, Meteor, Iridium, Inmarsat)', ['42']),
    ('Selcall', ['34']),
    ('SigID', ['43']),
    ('SSTV', ['38']),
    ('Urgences : fréquences', ['28']),
    ('UV Studio, CHIRP', ['K03', '7']),
    ('Émettre, licence, indicatif, examen radioamateur', ['R01', '11', '13']),
    ('MAYDAY, PAN-PAN, procédure de détresse', ['R01', '28', '29']),
    ('Plan de communication, PACE, veille, réseau de secours', ['R02', '28']),
    ('Alimentation, batterie, solaire, autonomie', ['DIY16', 'DIY17']),
    ('Batterie 12 V, cellules 18650, BMS, bornes de moto, USB', ['DIY17']),
    ('Radio DIY, antennes, alimentation (chapitre 10)', ['DIY01', 'DIY16']),
    ('Multiboot, emplacements de firmware', ['K02']),
    ("BK4829, BK1080, puces de l'UV-K1", ['K04', 'K05']),
    ("Commandes extérieures de l'UV-K1", ['K01']),
    ('CHIRP, fichier .img et .csv, pilote Python, mode développeur', ['7']),
    ('Programmer les canaux de la radio', ['7']),
]

st_t = ParagraphStyle("t", fontName="DV-B", fontSize=34, leading=38, textColor=NAVY)
st_s = ParagraphStyle("s", fontName="DV", fontSize=13, leading=18, textColor=GREY)
st_c = ParagraphStyle("c", fontName="DV-B", fontSize=10, leading=13, textColor=colors.white)
st_f = ParagraphStyle("f", fontName="DV", fontSize=8.6, leading=11)


def pg(key, part=None):
    """Page d'une fiche dans sa partie (la numérotation repart à chaque partie)."""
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
    """Pastilles de niveau pour le sommaire (●●○), couleur du niveau."""
    import levels as _lv
    lv = _lv.level(n)
    if not lv:
        return ""
    return f'<font color="{_lv.COLORS[lv]}">' + "●" * lv + '</font><font color="#B8B2C4">' + "○" * (3 - lv) + "</font>"



BOOKF = "FrOpenBookRadio"
_FD = dict(FICHES)


def fiches_of(part):
    if DOC == "all" and part not in PARTS:
        return []
    out = [(c, _FD[c]) for c in PART_ORDER[part] if c in _FD]
    if HIDE:  # tomes : les fiches du tome 3 (applications overlay) ne sont pas dans ce fichier
        out = [(c, [it for it in items if not re.fullmatch(HIDE, str(it[0]).lower())]) for c, items in out]
        out = [(c, items) for c, items in out if items]
    return out


FICHES_DOC = fiches_of("book" if DOC == "all" else DOC)
_ST_OFF = ParagraphStyle("off", parent=st_f, textColor=colors.HexColor("#5F6B76"))


def _somm(items_list):
    out = []
    for ci, items in items_list:
        num, nom, long_, bg, fg = CHAPS[ci]
        rows = [[Paragraph(f"{num}", st_c), Paragraph(long_, st_c), "", ""]]
        for key, n, title in items:
            rows.append(["", Paragraph(f'<a href="#{key}" color="#1A5FB4"><b>Fiche {n}</b> · {title}</a>', st_f), Paragraph(_lvdots(n), _ST_LV),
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
    """Les trois parties du fichier (la 4e, UV-K10 Pro, à venir), avec leurs pages PDF : pour découper le livre soi-même."""
    ps = STATE.get("part_start", {})
    rows = [["Partie", "Contenu", "Pages du PDF", "Version"]]
    for p, txt in tuple(x for x in (("book", "Introduction, chapitres 1 à 10, rubrique R, crédits, notes à la future IA"),
                   ("uvk", "Fiches K01 à K24"), ("man", "Manuels M01 à M07 : Sonic, GOGUFW, Brass, Falcon, TarSat, IOTCU, Karina"), ("pro", "Fiche P01")) if x[0] in PARTS):
        st = ps.get(p); ln = part_len(p)
        rng = f"{st} à {st + ln}" if st and ln else "-"  # avec la 4e de couverture de la partie
        name = f'<a href="#part_{p}" color="#1A5FB4"><b>{PART_NAME[p]}</b></a>' if p != "book" else "<b>Livre</b>"
        rows.append([name, txt, rng, PART_VER[p].replace(" essai", "")])
    if "pro" not in PARTS:
        rows.append(["<b>Annexe UV-K10 Pro</b>", "À venir : elle rejoindra le fichier comme 4e partie si des firmwares open source sortent pour cette radio", "-", "-"])
    return [Tab(rows, [2.1, 3.7, 1.2, 1.0], bold_first=False)]


def _index(only_local, part="book"):
    import unicodedata
    extra = [
        ('VOR, radial, DVOR, DME', ['18']), ('JS8Call, WSPR', ['30']), ('Winlink, VARA, ARDOP', ['30']),
        ('LoRa APRS, APRS 9600 bauds', ['36']), ('Radiosondes : sites de lancement, modulation', ['22']),
        ('Mode DFU, flash raté', ['K03']), ('SMA mâle et femelle, RTL-SDR Blog V4', ['3']),
        ('Yagi portative, QFH, discône', ['DIY01']), ('ADRASEC', ['R01']), ('CRR, VHF marine, MMSI', ['R01', '20']),
        ('RRF, ANTARES, INPT', ['28']), ('Balises de deuxième génération (SGB)', ['29']),
        ('BeiDou, EGNOS, SBAS', ['27']), ('SFI, indice K, ligne grise', ['1']),
        ('Paddle, manipulateur CW à fabriquer, interface prise micro', ['DIY18']), ('Pont de mesure du ROS (return-loss bridge)', ['DIY19']), ('Câble de programmation (USB-C, double jack type Kenwood, module USB-série)', ['DIY20']), ('Kit hors ligne, UV Studio sans Internet', ['9']), ('NBEMS, fldigi, flmsg, MT63 : formulaires d\'urgence', ['32']), ('ALE (appel automatique HF)', ['35']), ('HFDL (avions en ondes courtes)', ['17']), ('Décodeurs : logiciels par mode', ['50']), ('QRSS (Morse très lent)', ['31']), ('Packet radio, BBS, Winlink VHF', ['37']), ('Stations de nombres', ['44']), ('WSPR, balises de propagation, NCDXF', ['31']), ('Signaux horaires (DCF77, ALS162, WWV, CHU, RWM)', ['40']), ('Heure exacte sans Internet', ['40']), ('Parasites, brouillages, CPL, radars transhorizon', ['44']), ('Waterfall : reconnaître un signal à l\'œil', ['6']), ('Modulations (AM, BLU, FM, FSK, PSK, OFDM…) en images', ['6']), ('LM317, régulateur réglable', ['60']), ('Préampli HF à JFET (J310), filtre de bande', ['DIY12']), ('Fréquences QRP', ['11', '51']), ('Symboles électroniques, lire un schéma, repères R C L D Q', ['54']), ('Portes logiques (ET, OU, NON)', ['54']), ('Tables de vérité des portes logiques', ['55']), ('Binaire, hexadécimal, octal', ['55']), ('ASCII, table des caractères, CR LF', ['55']), ('UV-K10 Pro', ['P01']), ('UV-K5 V3 (avec UV-K1)', ['3', '4', 'K03', 'K09']),
    ]
    if HIDE:
        extra.append(("Applications overlay (une par une) : tome 3, " + TOME_FILES["ov"][1], ['K17']))
    elif part == "uvk" or (DOC == "all" and not only_local):
        import c15 as _c15
        for _key, _names in zip(_c15.SHEET_KEYS, _c15._chunks()):
            for _n in _names:
                extra.append((_c15._title(_n) + " (application overlay)", ['K17', _key]))
        for _c in _c15.COMMUNITY:
            extra.append((_c[1] + " (application des utilisateurs)", ['K17', 'K22']))
    elif DOC != "all":
        extra.append(('Applications overlay (une par une)', ['K17', 'K18', 'K19', 'K20', 'K21', 'K22']))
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
    f = lambda e: ("fiche " + ", ".join(link(k) for k in sorted(e[1], key=_o))) if e[1] else ""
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
    return sum(1 for _c, _i in lst for _k in _i if _k[0] != '12b')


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
         Paragraph((f"{n - 2} manuels de firmwares (Sonic, GOGUFW, Brass, Falcon, Karina) et 2 tutoriels (antenne TarSat, carte IOTCU Si4732), traduits en français, pour compléter le <b>Guide d'écoute radio</b> ({BOOKF})." if man else f"{n} fiche{'s' if n > 1 else ''} pour compléter le <b>Guide d'écoute radio</b> ({BOOKF})."), st_s),
         Spacer(1, 3 * mm),
         Paragraph(("Ils complètent les fiches K12 à K16 de l'annexe UV-K1 / UV-K5 V3, la fiche K06 (carte IOTCU), la fiche DIY10 du livre (antenne TarSat) et le livret des firmwares alternatifs (Karina) : la fiche résume, le manuel détaille." if man else "Cette annexe ne se lit pas seule : elle renvoie au livre pour les bases (ondes, antennes, réglages, loi, bandes, modes) sans les répéter."), st_s),
         Spacer(1, 10 * mm), _chapband(PART_ORDER[part]), Spacer(1, 10 * mm)]
    s += [H("Comment utiliser cette annexe")]
    s += Bul([
        ("<b>Elle forme le tome " + TOME_FILES[part][0] + "</b> (" + TOME_FILES[part][1] + "), à part du livre (tome 1, " + TOME_FILES["book"][1] + "), avec sa propre numérotation de pages et sa propre version (en bas de page)."
         + (" Les applications overlay (K17 à K22) sont dans le tome 3 (" + TOME_FILES["ov"][1] + ")." if part == "uvk" else "")) if TOMES else
        "<b>Elle fait partie du même fichier que le livre</b>, à la suite du livre, et a sa propre numérotation de pages et sa propre version (en bas de page). On peut la découper pour l'imprimer ou l'emporter seule : elle commence à sa page de titre et finit à sa 4e de couverture (tableau « Les parties de ce fichier », dans le sommaire du livre).",
        "<b>Garde le livre à côté.</b> Les fiches à numéro simple (1 à 63), les fiches DIY01 à DIY21 et les fiches R01 et R02 (réglementation) sont dans la partie Livre ; " +
        {"pro": "les fiches K01 à K24 dans l'annexe UV-K1 / UV-K5 V3 ; les manuels M01 à M07 dans l'annexe Manuels.",
         "man": "les fiches K01 à K24 (dont les fiches de chaque firmware) dans l'annexe UV-K1 / UV-K5 V3 ; la fiche P01 dans l'annexe UV-K10 Pro.",
         "uvk": "les manuels complets des firmwares (M01 à M07) dans l'annexe Manuels."}[part] if (part == "pro" or "pro" in PARTS) else {"man": "les fiches K01 à K24 (dont les fiches de chaque firmware) dans l'annexe UV-K1 / UV-K5 V3.", "uvk": "les manuels complets des firmwares (M01 à M07) dans l'annexe Manuels."}[part],
        "Les renvois <font color='#1A5FB4'><u>soulignés en bleu</u></font> sont des liens dans ce tome ; les renvois vers un autre tome restent écrits en gris : ouvre l'autre tome à la fiche indiquée." if TOMES else
        "Les renvois <font color='#1A5FB4'><u>soulignés en bleu</u></font> sont des liens, y compris vers les autres parties. Si tu as découpé l'annexe, ceux qui pointent hors de l'annexe ne marchent plus, mais le numéro de fiche reste écrit : ouvre le livre à ce numéro.",
        "Les niveaux (pastilles), les badges et la couleur de la tranche se lisent comme dans le livre (« Comment lire une fiche », au début du livre).",
        "Mêmes règles que le livre : écouter est libre, émettre demande une licence ou une bande libre (fiche R01) ; licence CC BY-NC-SA 4.0, gratuit, ne pas vendre.",
    ])
    s += [PageBreak(), H("Sommaire de l'annexe")]
    s += _somm(lst)
    s += [Paragraph(f"Pages de cette annexe. <b>Livre</b> : fiches 1 à 63, DIY01 à DIY21, R01 et R02, crédits ({'tome 1, ' + TOME_FILES['book'][1] if TOMES else 'début du fichier'}). <b>Liste des modifications</b> : EN-listofchange-OBRadio.pdf (en anglais).", st_f)]
    if part == "uvk":
        s += [PageBreak(), H("Index de l'annexe")]
        s += [P("Seuls les sujets traités dans cette annexe sont repris ; l'index complet est dans le livre.", st_cap)]
        s += _index(True, part)
    return s


def story_book():
    s = [Spacer(1, 25 * mm), Paragraph("Guide d'écoute radio", st_t), Spacer(1, 4 * mm),
         Paragraph(f"{_nb(FICHES_DOC)} fiches pour comprendre, écouter et identifier les signaux, avec un UV-K1 ou un UV-K5 V3, ses firmwares open source et une clé SDR.", st_s),
         Spacer(1, 3 * mm),
         Paragraph("Toute radio aux caractéristiques équivalentes peut aussi servir pour l'écoute de base. " + ("Trois autres tomes le complètent : tome 2, annexe UV-K1 / UV-K5 V3 ; tome 3, applications overlay ; tome 4, Manuels et tutoriels." if TOMES else "Deux annexes, à la fin de ce fichier, le complètent : UV-K1 / UV-K5 V3 et Manuels (firmwares et tutoriels)."), st_s),
         Spacer(1, 3 * mm),
         Spacer(1, 7 * mm)]
    t = _chapband()
    s += [t, Spacer(1, 10 * mm),
          Paragraph("Les valeurs « de mémoire » doivent être vérifiées avant usage ; les fiches indiquent ce qui a été confirmé en ligne.", st_f),
          PageBreak()]

    # sommaire
    s += [H("Sommaire")]
    s += _somm(FICHES_DOC)
    s += [Spacer(1, 2 * mm), Paragraph(("<b>Annexes</b>, dans les tomes 2 et 4 (applications overlay K17 à K22 : tome 3) ; les numéros de page ci-dessous sont ceux de chaque tome." if TOMES else "<b>Annexes</b>, à la suite du livre dans ce fichier ; chaque partie a sa propre numérotation de pages : les numéros ci-dessous sont ceux de l'annexe."), st_f), Spacer(1, 1.5 * mm)]
    s += _somm(fiches_of("uvk") + fiches_of("man") + fiches_of("pro"))
    if TOMES:
        s += [Spacer(1, 2 * mm), H("Les quatre tomes")]
        s += [P("Le livre et ses annexes forment quatre fichiers, chacun avec sa page de titre, sa numérotation de pages, sa version et sa 4e de couverture. "
                "Le fichier « AIO » (tout en un) les réunit tous, avec les images en tête des fiches.", st_cap)]
        s += [Tab([["Tome", "Fichier", "Contenu", "Version"],
                   ["<b>1</b>", TOME_FILES["book"][1], "Livre : introduction, chapitres 1 à 10, rubrique R, crédits, notes à la future IA", PART_VER["book"]],
                   ["<b>2</b>", TOME_FILES["uvk"][1], "Annexe UV-K1 / UV-K5 V3 : fiches K01 à K16, K23 et K24", PART_VER["uvk"]],
                   ["<b>3</b>", TOME_FILES["ov"][1], "Applications overlay : fiches K17 à K22", PART_VER["uvk"]],
                   ["<b>4</b>", TOME_FILES["man"][1], "Manuels et tutoriels : M01 à M07", PART_VER["man"]]], [0.6, 2.8, 3.6, 1.0], bold_first=False)]
    else:
        s += [Spacer(1, 2 * mm), H("Les parties de ce fichier")]
        s += [P("Le fichier réunit trois parties, chacune avec sa page de titre, sa numérotation de pages et sa version. Chaque partie se termine par sa propre 4e de couverture. Pour n'en garder qu'une, découpe le PDF aux pages indiquées (par exemple avec l'option « Imprimer en PDF » de ton lecteur, pages de début à fin).", st_cap)]
        s += _parts_table()
    s += [Paragraph(f'<a href="#credits" color="#1A5FB4"><b>Crédits</b></a> · <a href="#credits" color="#1A5FB4">p. {pg("credits")}</a> · <a href="#futur" color="#1A5FB4"><b>Notes à la future IA</b></a> · <a href="#futur" color="#1A5FB4">p. {pg("futur")}</a>', st_f),
          Paragraph("<b>Liste des modifications</b> : publiée à part, dans le fichier EN-listofchange-OBRadio.pdf (en anglais), qui accompagne le livre. <b>Firmwares alternatifs</b> (hors famille F4HWN, compatibilités multiboot et applications) : livret à part, FrBookUVK1-K5V3-AltFw (même version que le livre).", st_f), PageBreak()]

    # mode d'emploi
    s += [H("Mode d'emploi")]
    s += [Note("Écouter est libre, émettre ne l'est pas.",
               "Ce guide traite de la réception. Émettre exige, selon le service, un indicatif radioamateur, un équipement agréé et le respect de la réglementation locale. "
               "N'émets jamais sur une fréquence de détresse (121,5 ; 156,8 ; 243 ; 406 MHz ; 2182 kHz) et ne rejoue jamais une commande captée. "
               "Les échanges privés que tu entends ne se divulguent pas."), Sp(4)]
    s += [H("Comment lire une fiche")]
    s += Bul([
        "Chaque chapitre a sa couleur, reprise dans la frise en haut de page : le chapitre en cours est l'onglet plus grand, avec son numéro.",
        "Le bord droit de chaque page porte un liseré de la couleur du chapitre, avec un triangle en bas à droite qui indique le numéro de la fiche : en imprimant en couleur, on retrouve une fiche en feuilletant la tranche du livre.",
        "Le badge en haut à droite indique la fiabilité ou la source : « vérifié en ligne », « vérifié en partie », « de mémoire, à vérifier » ou « valeurs de mémoire », ou encore la source utilisée (guide, manuel, notice).",
        "Sous ce badge, les pastilles donnent le <b>niveau</b> de la fiche, repris dans le sommaire : <font color='#2E9E4F'>●</font>○○ <b>débutant</b> (aucune connaissance nécessaire), <font color='#F29D12'>●●</font>○ <b>intermédiaire</b> (lire d'abord les fiches de base), <font color='#D63B2F'>●●●</font> <b>avancé</b> (soudure, électronique ou programmation). Pour débuter, suis les fiches vertes.",
        "Les renvois (« fiche 20 ») évitent de répéter une information : les tailles d'antenne sont dans la fiche 1, les outils dans la fiche 3, les urgences et le DSC dans les fiches 20, 28 et 29.",
        "Un renvoi <font color='#1A5FB4'><u>souligné en bleu</u></font> est un lien. Les fiches K01 à K24 et les manuels M01 à M07 sont dans les <b>annexes</b>, à la fin du fichier : le livre se lit sans elles. Les pages se comptent à part dans chaque partie : en bas de page, « Annexe UV-K1 / UV-K5 V3 · Page 12 » est la page 12 de cette annexe.",
    ])
    s += [H("Chapitres et annexes")]
    s += Bul([
        "<b>Chapitres 1 à 8</b> : l'écoute (bases, bandes, aviation, mer, sondes, urgences, modes DATA, langage radio). Ils valent pour toute l'Europe (région 1 de l'UIT) ; les pages « Régions 2 et 3 » de la fiche 12 donnent les bandes des autres régions.",
        "<b>Chapitre 9 : Aller plus loin</b> : l'électronique pratique (fiches 52 à 63). Les montages du DIY y renvoient pour approfondir.",
        "<b>Chapitre 10 : DIY, antennes, radios, énergie (fiches DIY01 à DIY21)</b> : ce qu'on peut fabriquer, de l'antenne à la batterie, et les modules M5Stack (fiche DIY14).",
        "<b>Rubrique R : Réglementation et émission (fiches R01 et R02)</b>, après le chapitre 10. <b>Elle dépend du pays</b> : licences, bandes libres, puissances et procédures changent d'un pays à l'autre ; elle décrit la France. Chacun est libre de la garder ou de la remplacer par celle de son pays ; les autres fiches n'en dépendent pas.",
        "Puis les <b>Crédits</b> et les <b>Notes à la future IA</b>, qui ferment la partie Livre.",
        "<b>Annexe UV-K1 / UV-K5 V3 (fiches K01 à K24)</b> : la radio, ses firmwares (Fusion, Labs, Sonic, GOGUFW, Brass, Falcon…), le menu, les applications overlay, K1Viewer et le Bluetooth.",
        "<b>Annexe Manuels (M01 à M07)</b> : les manuels d'origine de Sonic, GOGUFW, Brass, Falcon et Karina, la notice de l'antenne TarSat et le tutoriel IOTCU, traduits en français.",
        "<b>Annexe UV-K10 Pro</b> : à venir. Elle rejoindra ce fichier comme quatrième partie si des firmwares open source sortent pour cette radio.",
        "Les annexes ne se lisent pas sans le livre : elles y renvoient pour les bases. Le livre, lui, se lit seul.",
    ])
    s += [H("Deux outils pour tout le guide")]
    s += Bul([
        "<b>UV-K1 et UV-K5 V3</b> et leurs firmwares open source (Fusion, Labs, Brass, Falcon, Sonic, GOGUFW) : écoute VHF/UHF, HF avec le Si4732, applications embarquées. Voir la fiche 3 et l'annexe UV-K1 / UV-K5 V3 (fiches K01 à K16).",
        "<b>Clé RTL-SDR</b> : tout ce qui demande un décodage (ADS-B, ACARS, AIS, radiosondes, rtl_433, satellites). Voir les fiches 3, 15, 16, 19, 22, 23 et 42.",
    ])
    s += [H("Par où commencer")]
    s += [Tab([
        ["Je veux...", "Fiches"],
        ["Comprendre les bases et choisir l'antenne", "1, 2, 3"],
        ["Savoir ce que j'entends", "5, puis le chapitre du service"],
        ["Programmer les canaux de ma radio (CHIRP)", "7"],
        ["Suivre les avions", "14 à 18"],
        ["Suivre les bateaux", "19, 20"],
        ["Suivre un ballon météo ou des capteurs", "22, 23, 24, 25"],
        ["Comprendre le Bluetooth et le Wi-Fi", "26"],
        ["Savoir quoi faire si j'entends une détresse", "28, 29"],
        ["Décoder du numérique ou des images", "30 à 42"],
        ["Trouver l'origine d'un signal", "43, 45"],
        ["Comprendre l'électronique d'un montage", "52 à 63"],
        ["Flasher, sauvegarder, installer des applications", "4, 8, 9, K03"],
        ["Savoir si et comment je peux émettre", "R01"],
        ["Préparer un plan de communication de crise", "R02"],
        ["Fabriquer une antenne, une radio, son alimentation, un câble ou un manipulateur", "DIY01 à DIY21"],
        ["Tout savoir sur ma UV-K1 ou ma UV-K5 V3 (annexe)", "K01 à K24"],
        ["Lire le manuel complet d'un firmware (Sonic, GOGUFW, Brass, Falcon, Karina)", "M01 à M04, M07"],
    ], [5.2, 2.8], bold_first=False), PageBreak()]

    # index
    s += [H("Index par sujet")]
    s += _index(False, "book")
    return s
