# -*- coding: utf-8 -*-
from lib import *
from reportlab.platypus import CondPageBreak

V = "de mémoire, à vérifier"


class DopplerSchema(Flowable):
    """Effet Doppler d'un satellite en orbite basse : passage vu du sol (gauche) et courbe en S de la fréquence reçue (droite)."""
    def __init__(self, w=None, h=70 * mm):
        Flowable.__init__(self)
        self.w = w or FW; self.h = h

    def wrap(self, aw, ah):
        return self.w, self.h

    def draw(self):
        import math
        c = self.canv; col = cc(); w, h = self.w, self.h
        # ---- gauche : le passage
        L = w * 0.47
        cx, gy = L / 2, 9 * mm
        c.setFillColor(tint(col, 0.10)); c.setStrokeColor(GREY); c.setLineWidth(0.6)
        c.rect(0, 0, L, gy, stroke=0, fill=1)
        c.line(0, gy, L, gy)
        # station
        c.setFillColor(INK); c.setStrokeColor(INK)
        p = c.beginPath(); p.moveTo(cx - 2.6 * mm, gy); p.lineTo(cx + 2.6 * mm, gy); p.lineTo(cx, gy + 4.2 * mm); p.close(); c.drawPath(p, stroke=0, fill=1)
        c.setFont("DV", 6.2); c.drawCentredString(cx, gy - 4 * mm, "Toi (récepteur)")
        # trajectoire
        R = L * 0.46; ccy = gy + 2 * mm
        c.setStrokeColor(GREY); c.setDash(2, 2); c.setLineWidth(0.6)
        c.arc(cx - R, ccy - R, cx + R, ccy + R, 12, 156); c.setDash()
        pos = [(150, "Approche", "f + Δf", "plus haute"), (90, "Au plus près", "f", "juste"), (30, "Éloignement", "f − Δf", "plus basse")]
        for ang, nom, fr_, mot in pos:
            a = math.radians(ang); x = cx + R * math.cos(a); y = ccy + R * math.sin(a)
            # ligne de visée
            c.setStrokeColor(tint(col, 0.55)); c.setLineWidth(0.5); c.setDash(1, 1.6); c.line(cx, gy + 4.2 * mm, x, y); c.setDash()
            # vitesse (tangente, sens gauche -> droite)
            tx, ty = math.sin(a), -math.cos(a)
            ax, ay = x + tx * 7 * mm, y + ty * 7 * mm
            c.setStrokeColor(col); c.setFillColor(col); c.setLineWidth(1.1); c.line(x, y, ax, ay)
            hx, hy = ax - tx * 2.2 * mm, ay - ty * 2.2 * mm
            p = c.beginPath(); p.moveTo(ax, ay); p.lineTo(hx - ty * 1.1 * mm, hy + tx * 1.1 * mm); p.lineTo(hx + ty * 1.1 * mm, hy - tx * 1.1 * mm); p.close(); c.drawPath(p, stroke=0, fill=1)
            # satellite
            c.setFillColor(INK); c.rect(x - 1.6 * mm, y - 1.1 * mm, 3.2 * mm, 2.2 * mm, stroke=0, fill=1)
            c.setFillColor(GREY); c.rect(x - 4.4 * mm, y - 0.5 * mm, 2.4 * mm, 1.0 * mm, stroke=0, fill=1); c.rect(x + 2.0 * mm, y - 0.5 * mm, 2.4 * mm, 1.0 * mm, stroke=0, fill=1)
            ly = y + 5.4 * mm if ang == 90 else y - 8.4 * mm
            if ang != 90: x = x + (7 * mm if ang > 90 else -10 * mm)
            c.setFillColor(INK); c.setFont("DV-B", 6.6); c.drawCentredString(x, ly + 3.4 * mm, nom)
            c.setFillColor(col); c.setFont("DVM-B", 7.2); c.drawCentredString(x, ly, fr_)
            c.setFillColor(GREY); c.setFont("DV", 5.8); c.drawCentredString(x, ly - 2.9 * mm, mot)
        # ---- droite : la courbe en S
        X0 = L + 13 * mm; X1 = w - 3 * mm; Y0 = 11 * mm; Y1 = h - 7 * mm; YM = (Y0 + Y1) / 2
        c.setStrokeColor(GREY); c.setLineWidth(0.6)
        c.line(X0, Y0, X0, Y1); c.line(X0, YM, X1, YM)
        c.setFillColor(INK); c.setFont("DV-B", 6.6); c.drawString(X0, Y1 + 2.5 * mm, "Fréquence reçue, ISS sur 145,800 MHz")
        c.setFont("DVM", 6.0); c.setFillColor(GREY)
        A = 3.5
        for v, lab in ((A, "+3,5 kHz"), (0, "145,800"), (-A, "−3,5 kHz")):
            yy = YM + v / A * (YM - Y0) * 0.86
            c.drawRightString(X0 - 1.2 * mm, yy - 2, lab)
            c.setStrokeColor(tint(GREY, 0.35)); c.setDash(1, 1.5); c.line(X0, yy, X1, yy); c.setDash()
        # courbe : distance minimale 420 km, vitesse 7,66 km/s, ±5 min
        d, v = 420.0, 7.66; pts = []
        for i in range(101):
            t = -300 + 6 * i; xk = v * t
            df = -3.72 * xk / math.sqrt(d * d + xk * xk)
            pts.append((X0 + (X1 - X0) * i / 100, YM + df / A * (YM - Y0) * 0.86))
        c.setStrokeColor(col); c.setLineWidth(1.5)
        p = c.beginPath(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        c.drawPath(p, stroke=1, fill=0)
        c.setFillColor(GREY); c.setFont("DV", 5.8)
        for fx, lab in ((0.0, "lever"), (0.5, "au plus près"), (1.0, "coucher")):
            xx = X0 + (X1 - X0) * fx
            (c.drawString if fx == 0 else c.drawRightString if fx == 1 else c.drawCentredString)(xx, Y0 - 3.4 * mm, lab)
        c.drawCentredString((X0 + X1) / 2, Y0 - 6.6 * mm, "temps (environ 10 minutes)")
        c.setFillColor(col); c.setFont("DV", 5.8)
        c.drawString(X0 + (X1 - X0) * 0.53, YM + 2 * mm, "pente la plus forte")


def story():
    s = []
    # ------------------------------------------------------------- FICHE 30
    s += Fiche("30", 6, "30", "Modes DATA HF", "FT8, FT4, PSK31, Olivia, Feld Hell, JT65, MSK144, MFSK16 : signal, réglages et décodage", V)
    s += [Tab([
        ["Mode", "Modulation", "Vitesse / durée", "Largeur", "Codage", "Repère (kHz, USB)", "Décodeurs"],
        ["FT8", "8-GFSK, 8 tons espacés de 6,25 Hz", "6,25 bd ; créneaux de 15 s (12,6 s d'émission)", "50 Hz", "77 bits + CRC 14, LDPC (174,91), 79 symboles dont 21 de synchro", "14 074 (20 m)", "WSJT-X, JTDX ; Android : FT8CN"],
        ["FT4", "4-GFSK, 4 tons espacés de 20,83 Hz", "20,83 bd ; créneaux de 7,5 s (émission d'environ 5 s)", "~90 Hz", "Même codage que FT8, 103 symboles", "14 080 (20 m)", "WSJT-X, JTDX"],
        ["PSK31", "BPSK 31,25 bd (QPSK31 avec FEC)", "~50 mots/min", "~31 Hz", "Varicode, sans FEC", "14 070 (20 m)", "fldigi, MultiPSK"],
        ["Olivia", "MFSK 4 à 64 tons avec FEC", "8/250, 16/500, 32/1000 (tons/Hz)", "125 à 2000 Hz", "FEC par blocs, Walsh-Hadamard", "Segments numériques (ex. 14 070 - 14 099)", "fldigi, MultiPSK"],
        ["Feld Hell", "OOK, tonalité ~980 Hz", "122,5 bd, ~2,5 car./s", "~250 Hz", "Aucun : texte tracé en pixels", "Segments numériques (ex. 14 063)", "fldigi, MultiPSK"],
    ], [0.7, 1.4, 1.4, 0.7, 1.5, 1.2, 1.1]), Sp(3)]
    s += [H("À l'oreille et à l'écran"), Tab([
        ["Mode", "Ce qu'on perçoit", "Seuil"],
        ["FT8", "Gazouillis régulier, début aux secondes 00 / 15 / 30 / 45 ; horloge à ±1 s (NTP ou GPS)", "-21 dB (bande 2500 Hz)"],
        ["FT4", "Plus rapide que FT8, conçu pour les concours", "-17,5 dB"],
        ["PSK31", "Ronronnement doux, trace très fine dans la cascade ; variantes PSK63, PSK125, PSKxxxR (avec FEC)", ""],
        ["Olivia", "Rafale de tons qui glissent ; très robuste (fading, QRM)", "~-14 dB"],
        ["Feld Hell", "Rythme de morse rapide ; le texte apparaît comme une image (double ligne) que l'on lit à l'œil", ""],
    ], [1.1, 5.2, 1.7])]
    s += [H("Modes lents, balise et messagerie de secours"), Tab([
        ["Mode", "Principe", "Repère (kHz, USB)", "À quoi ça sert"],
        ["JS8Call", "Même modulation que FT8 (8-GFSK), créneaux de 6, 10, 15 ou 30 s selon le sous-mode ; messages libres, relais d'un poste à l'autre", "7 078 (40 m) ; 14 078 (20 m)", "Messagerie texte à très faible signal ; très utilisée en secours quand tout le reste est coupé"],
        ["WSPR", "4-FSK, 1,46 bd, créneaux de 2 min, environ 6 Hz de large ; balise seule (indicatif, carré locator, puissance)", "14 095,6 (20 m) ; 7 038,6 (40 m)", "Tester la propagation : les spots s'affichent sur wsprnet.org. Écouter suffit : un récepteur et WSJT-X"],
        ["Winlink", "Messagerie e-mail par radio, via des passerelles radioamateur (RMS) reliées à Internet ; modems Pactor, VARA, ARDOP ou paquet 1200 bd (VHF)", "Fréquences des passerelles : liste dans Winlink Express", "Envoyer et recevoir des messages sans Internet (réseau d'urgence, mer, expédition). Nécessite un indicatif pour émettre"],
        ["VARA, ARDOP", "Modems pour Winlink : VARA HF (OFDM, environ 2,4 kHz de large, version gratuite à débit bridé) et ARDOP (libre)", "Dans la bande de la passerelle", "Un modem plus rapide que le paquet pour envoyer des pièces jointes et des cartes"],
    ], [0.9, 2.9, 1.7, 2.5]), Sp(2),
        P("JS8Call et WSPR se reçoivent comme FT8 : audio du récepteur USB vers WSJT-X (WSPR) ou JS8Call. Winlink et VARA demandent un échange à deux sens (une passerelle répond) : à ne pas utiliser sans indicatif.", st_cap)]
    s += [CondPageBreak(60 * mm), H("Trois autres modes à reconnaître : JT65, MSK144, MFSK16"), Tab([
        ["Mode", "Signal", "Rythme", "Largeur", "Où l'entendre (USB)", "Décodeur"],
        ["JT65", "65 tons espacés de 2,69 Hz (un ton de synchro, 64 tons de données), 2,69 bd", "Créneaux de 60 s : 46,8 s d'émission ; décode jusqu'à -25 dB", "~180 Hz", "14 076 et 7 076 kHz (rare en HF depuis le FT8) ; EME en VHF-UHF (fiche 1)", "WSJT-X (mode JT65)"],
        ["MSK144", "MSK à 2000 bauds, deux tonalités de 1000 et 2000 Hz ; trames de 72 ms répétées tant qu'on émet", "Créneaux de 15 s ; on décode les « pings » laissés par les traînées de météores", "~2,4 kHz", "50,280 MHz (6 m) ; 144,360 MHz (2 m, région 1), surtout pendant les essaims de météores", "WSJT-X (mode MSK144)"],
        ["MFSK16", "16 tons espacés de 15,625 Hz, un seul à la fois, 15,625 bd ; FEC et entrelacement", "Texte en continu, environ 42 mots/min", "~316 Hz", "Segments numériques HF (ex. 14 070 - 14 112 kHz) ; peu utilisé, mais robuste au fading", "fldigi, MultiPSK"],
    ], [0.8, 2.1, 1.6, 0.7, 1.8, 1.0]), Sp(2),
        P("Sur le waterfall : le JT65 forme une échelle de points très fins qui sautent pendant presque une minute ; le MSK144 n'apparaît qu'en éclairs de quelques dixièmes de seconde, "
          "à l'instant où un météore passe ; le MFSK16 est une bande étroite où un seul petit trait saute de marche en marche. Les trois sont simulés en fiche 6.", st_cap)]
    s += [H("Les signaux larges : OFDM et étalement de spectre")]
    s += Bul([
        "<b>OFDM</b> (multiplexage par répartition orthogonale de fréquence) : des dizaines à des milliers de sous-porteuses très serrées, chacune lente, émises en même temps. "
        "Un trajet qui efface une partie de la bande n'abîme que quelques sous-porteuses, que le code correcteur répare. Sur le waterfall : un rectangle plat aux bords nets, toujours présent. "
        "Exemples : <b>DRM</b> en ondes courtes (4,5 à 10 kHz de large), <b>DAB+</b> (1536 sous-porteuses, 1,5 MHz), TNT (8 MHz), Wi-Fi 802.11a/g/n/ac, 4G et 5G, VARA HF.",
        "<b>DSSS</b> (étalement de spectre à séquence directe) : chaque bit est multiplié par un code pseudo-aléatoire beaucoup plus rapide (les « chips »). "
        "L'énergie s'étale sur une grande largeur et peut passer <b>sous le bruit</b> ; seul un récepteur qui connaît le code la regroupe. "
        "Exemples : <b>GPS</b> L1 C/A (1023 chips par milliseconde, environ 2 MHz de large sur 1575,42 MHz, 20 dB sous le bruit : on ne le voit pas sans traitement, fiche 27), "
        "Wi-Fi 802.11b (11 chips par bit, 22 MHz), balise 406 MHz de deuxième génération (fiche 29).",
        "<b>Le reconnaître</b> : l'OFDM fait un bloc net et plein ; le DSSS une bosse large et douce, à peine au-dessus du bruit. Ni l'un ni l'autre ne se décode à l'oreille : "
        "il faut le récepteur du système (radio DAB+, récepteur GPS) ou un logiciel spécialisé (DREAM pour le DRM, welle.io pour le DAB+).",
    ])
    s += [H("Réglages et UV-K1")]
    s += Bul([
        "USB, volume modéré sans saturation, filtre de 2,4 à 3 kHz. Pour FT8 et FT4, l'heure du PC ou du téléphone doit être synchronisée (NTP ou GPS).",
        "UV-K1 : HF avec le Si4732 en USB (LSB sous 10 MHz), audio vers un décodeur sur PC ou smartphone par câble ou micro. Aucun de ces modes ne se décode dans la radio.",
        "Décoder FT8 ou FT4 avec un décodeur FSK maison est possible en principe, mais demande synchronisation d'horloge et décodage LDPC : bien plus lourd que le RTTY.",
        "Fréquences de toutes les bandes radioamateur, et repères FT8, FT4, JS8, PSK31, WSPR et QRP de 160 m à 2 m : fiche 11 (d'après qrpedia.com, WSJT-X et JS8Call). En 2 m, le FT8 est sur 144,174 MHz. Émettre en radioamateur exige un indicatif.",
    ])

    s += [FillNotes()]  # remplit la page laissée à moitié vide par la vignette waterfall
    import cdata2
    s += cdata2.wspr()
    import cdata3
    s += cdata3.nbems()

    # ------------------------------------------------------------- FICHE 33
    s += Fiche("33", 6, "33", "RTTY", "Radiotélétype : fiche d'écoute et de décodage", V)
    s += [Note("C'est quoi ?",
               "Transmission de texte en FSK : deux tonalités alternent, l'une pour le bit 1 (mark), l'autre pour le bit 0 (space). C'est le plus ancien mode numérique encore actif, utilisé en radioamateur (surtout en concours), pour la météo et par des stations commerciales ou militaires."),
          Sp(3), Tab([
        ["Paramètre", "Valeur"],
        ["Codage", "Baudot (ITA2) : 5 bits, deux jeux de caractères (lettres LTRS et chiffres FIGS)"],
        ["Trame", "1 bit de départ (space) + 5 bits (poids faible d'abord) + 1,5 bit d'arrêt (mark) : 7,5 bits par caractère"],
        ["Vitesse", "45,45 bd (radioamateur, ~60 mots/min) ; 50 bd (météo, Europe) ; 75 et 100 bd"],
        ["Décalage (shift)", "170 Hz (radioamateur) ; 425 / 450 Hz ; 850 Hz (commercial, militaire)"],
        ["Tonalités usuelles", "2125 Hz (mark) / 2295 Hz (space) pour 170 Hz de décalage"],
        ["Largeur", "Environ 250 à 300 Hz pour 170 Hz / 45,45 bd"],
        ["Bande latérale", "LSB par convention. En USB, mark et space sont inversés : active « Reverse » dans le décodeur"],
    ], [1.6, 6.4])]
    s += [H("Où écouter"), Tab([
        ["Fréquence", "Paramètres", "Remarque"],
        ["3,580 - 3,600 MHz (80 m)", "45,45 bd, 170 Hz, LSB", "Radioamateur"],
        ["7,035 - 7,045 MHz (40 m)", "45,45 bd, 170 Hz, LSB", "Radioamateur"],
        ["14,080 - 14,100 MHz (20 m)", "45,45 bd, 170 Hz, LSB", "La plus active, chargée en concours"],
        ["21,080 - 21,100 / 28,080 - 28,100 MHz", "45,45 bd, 170 Hz, LSB", "15 m et 10 m selon la propagation"],
        ["4583 · 7646 · 10 100,8 kHz", "50 bd, 450 Hz, LSB", "Météo DWD ; certaines émissions peuvent être arrêtées"],
        ["518 · 490 kHz", "100 bd, 170 Hz (SITOR-B)", "NAVTEX : fiche 20"],
    ], [2.8, 2.4, 2.8])]
    s += [H("Alphabet Baudot ITA2 (jeu LTRS)"), Tab([
        ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M"],
        ["00011", "11001", "01110", "01001", "00001", "01101", "11010", "10100", "00110", "01011", "01111", "10010", "11100"],
        ["N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"],
        ["01100", "11000", "10110", "10111", "01010", "00101", "10000", "00111", "11110", "10011", "11101", "10101", "10001"],
    ], [0.61] * 13, bold_first=False, hl_rows=[0, 2]), Sp(2),
        P("Commandes : LTRS 11111 · FIGS 11011 · espace 00100 · CR 01000 · LF 00010. En jeu FIGS, les touches Q W E R T Y U I O P donnent 1 2 3 4 5 6 7 8 9 0. Test classique : RYRYRY.", st_cap)]
    s += [H("Écoute et décodage")]
    s += Bul([
        "À l'oreille : deux notes qui alternent sans arrêt, environ 6 caractères par seconde à 45,45 bd, sans pause entre les paquets (contrairement à l'APRS).",
        "UV-K1 (Si4732) : LSB sur 14,080 - 14,100 MHz, audio vers fldigi (PC), MMTTY ou 2Tone (Windows). Voir fiche K05.",
        "Texte brouillé : essaie « Reverse », puis vérifie la vitesse (45,45 ou 50 bd) et le décalage (170 ou 450 Hz). CQ type : « CQ CQ DE F4ABC F4ABC K ».",
    ])

    # ------------------------------------------------------------- FICHE 34
    s += Fiche("34", 6, "34", "Selcall CCIR", "Appel sélectif par tons séquentiels : fiche d'écoute et de décodage", V)
    s += [Note("C'est quoi ?",
               "Le selcall appelle une station précise par une suite de tons audio : un chiffre = une fréquence. Le récepteur ne sonne que s'il reconnaît son numéro (4 ou 5 chiffres). Le jeu CCIR à 5 tons sert surtout en VHF et UHF : réseaux commerciaux, ONG, services médicaux isolés, flottes. En HF, les réseaux (Codan, Barrett) utilisent un autre selcall, en FSK (CCIR 493-4). "
               "À ne pas confondre avec le DTMF (deux tons simultanés, fiche 10) : ici un seul ton à la fois, plusieurs à la suite. Le signal passe par la voie audio, en FM (VHF/UHF) ou en BLU (HF) ; la fréquence dépend du réseau."),
          Sp(3), Tab([
        ["0", "1", "2", "3", "4", "5", "6", "7"],
        ["1981", "1124", "1197", "1275", "1358", "1446", "1540", "1640"],
        ["8", "9", "A", "B", "C", "D", "E (répétition)", ""],
        ["1747", "1860", "2400", "930", "2247", "991", "2110", ""],
    ], [1] * 8, bold_first=False, hl_rows=[0, 2]), Sp(2),
        P("Tons CCIR en Hz. E marque un chiffre répété ; A, B, C, D sont des tons de service ou de groupe selon le réseau. Ton à ton, l'écart est de 70 à 120 Hz : il faut un bon rapport signal/bruit.", st_cap)]
    s += [H("Le signal en bref"), Tab([
        ["Paramètre", "Valeur"],
        ["Durée d'un ton", "100 ms (CCIR-1, le plus courant) ou 70 ms"],
        ["Longueur d'un appel", "4 à 6 tons, soit ~0,5 à 0,6 s pour 5 tons à 100 ms"],
        ["Répétition", "Deux chiffres identiques consécutifs : le second devient E (2110 Hz)"],
        ["Transmission", "Audio sur FM ou BLU, avant ou après la phrase vocale"],
    ], [1.8, 6.2]), Sp(3), Tab([
        ["Numéro", "Séquence (Hz)", "Remarque"],
        ["12345", "1124 - 1197 - 1275 - 1358 - 1446", "Cinq chiffres différents"],
        ["11234", "1124 - 2110 - 1197 - 1275 - 1358", "Le deuxième « 1 » devient E"],
        ["55021", "1446 - 2110 - 1981 - 1197 - 1124", "Répétition du 5, puis 0, 2, 1"],
    ], [1.2, 3.8, 3]), Sp(3), Tab([
        ["Autre jeu", "Durée du ton", "Repère"],
        ["CCIR", "100 ou 70 ms", "Chiffres 1124 à 1981 Hz, répétition 2110 Hz"],
        ["ZVEI-1", "70 ms", "Chiffres 1060 à 2400 Hz, répétition 2600 Hz (Allemagne, pompiers, industrie)"],
        ["EEA", "40 ms", "Même plage que le CCIR, tons plus courts (Royaume-Uni)"],
        ["EIA", "33 ms", "Chiffres de 600 à 1869 Hz (États-Unis)"],
    ], [1.2, 1.6, 5.2]), Sp(2),
        P("Pour identifier le jeu : mesure la durée d'un ton et la fréquence du ton le plus aigu.", st_cap)]
    s += [H("Écoute et décodage")]
    s += Bul([
        "À l'oreille : une rafale de 5 petites notes de hauteurs différentes en un peu plus d'une demi-seconde, comme une courte mélodie, souvent au début d'un échange.",
        "UV-K1 : FM (ou BLU en HF avec le Si4732) sur la fréquence du réseau, squelch bas pour ne pas rater l'appel. La radio ne décode pas le selcall.",
        "Décodage : décodeur de tons séquentiels sur PC ou smartphone ; une détection de Goertzel sur les 15 fréquences, fenêtre de 100 ms, suffit. Format de sortie simple : « 11234 ».",
        "Idée pour SigID (fiche 43) : reconnaître 4 à 6 tons de 100 ms parmi ces 15 fréquences et afficher « Selcall CCIR ».",
    ])

    # ------------------------------------------------------------- FICHE 36
    s += cdata3.ale()
    s += Fiche("36", 6, "36", "APRS", "Automatic Packet Reporting System : fiche d'écoute et de décodage", V)
    s += [Note("C'est quoi ?",
               "Réseau radioamateur de positions, messages, météo et télémétrie, créé par Bob Bruninga (WB4APR). Les stations émettent de courts paquets, relayés par des digipeaters et des iGates vers Internet (APRS-IS, visible sur aprs.fi). "
               "Les paquets sont des trames AX.25 UI en AFSK 1200 bauds (Bell 202) sur porteuse FM VHF. Émettre exige un indicatif radioamateur."),
          Sp(3), Tab([
        ["Zone", "Fréquence", "Remarque"],
        ["Europe / France", "144,800 MHz", "FM, 1200 bd : la principale à surveiller"],
        ["ISS (digipeater)", "145,825 MHz", "FM, 1200 bd, quand actif ; Doppler ±3,5 kHz"],
        ["Amérique du Nord", "144,390 MHz", "FM, 1200 bd"],
        ["Australie / Japon", "145,175 / 144,640 MHz", "FM, 1200 bd"],
        ["HF (30 m)", "10,1476 MHz", "USB, 300 bd, longue distance"],
    ], [2, 2, 4]), Sp(3), Tab([
        ["Paramètre", "Valeur"],
        ["Modulation", "AFSK : 1200 Hz (mark) / 2200 Hz (space), 1200 bd, sur FM"],
        ["Codage", "NRZI, bit-stuffing, fanions 0x7E, CRC-16 (FCS)"],
        ["Trame", "AX.25 UI : source, destination, chemin (digipeaters), données"],
        ["Rythme", "Une balise toutes les 1 à 10 min, plus vite en mouvement (smart beaconing)"],
    ], [1.6, 6.4])]
    s += [H("Un paquet décodé"), Code("F4ABC-9>APRS,WIDE1-1,WIDE2-1:!4852.00N/00220.00E>Test mobile"), Sp(3), Tab([
        ["Élément", "Sens"],
        ["F4ABC-9", "Indicatif source (fictif), SSID 9 = mobile"],
        ["APRS", "Destination générique (identifie le logiciel, ou encode la position en Mic-E)"],
        ["WIDE1-1,WIDE2-1", "Chemin demandé : jusqu'à 2 relais"],
        ["!", "Position sans horodatage ni messagerie"],
        ["4852.00N / 00220.00E", "48°52,00' N, 002°20,00' E"],
        ["/ ... >", "Symbole : table primaire + code > = voiture"],
        ["Test mobile", "Commentaire libre"],
    ], [2, 6]), Sp(3), Tab([
        ["SSID", "Usage", "Début", "Type"],
        ["-1", "Digipeater / fixe", "! ou =", "Position"],
        ["-5", "Smartphone", "/ ou @", "Position + heure"],
        ["-7", "Portatif", "` ou '", "Position Mic-E"],
        ["-9", "Mobile", ":", "Message"],
        ["-10", "iGate Internet", ";", "Objet"],
        ["-11", "Ballon / avion", "_", "Météo"],
        ["-15", "Générique", ">", "Statut"],
    ], [1, 3, 1.5, 2.5])]
    s += [H("Variantes : LoRa APRS et APRS à 9600 bauds"), Tab([
        ["Variante", "Principe", "Fréquence", "À retenir"],
        ["LoRa APRS", "Le même paquet APRS (texte de la trame) envoyé en modulation LoRa (étalement de spectre) plutôt qu'en AFSK. Réglage usuel : facteur d'étalement SF12, bande 125 kHz, codage 4/5", "433,775 MHz en Europe", "Longue portée, peu de puissance, matériel à petit prix (ESP32 + SX126x). Indicatif obligatoire. Ni l'UV-K1 ni l'oreille ne comprennent le LoRa : il faut un module LoRa"],
        ["APRS 9600 bauds", "FSK 9600 bauds (type G3RUH) au lieu de l'AFSK 1200 : 8 fois plus rapide", "Selon le plan de bandes local (en général en UHF)", "Il faut une radio avec entrée et sortie « données » non filtrées : l'audio d'un portatif ne passe pas"],
    ], [1.2, 3.0, 1.4, 2.4])]
    s += [H("Écoute avec l'UV-K1 / UV-K5 V3")]
    s += Bul([
        "144,800 MHz, FM étroite, squelch ouvert ou bas : courtes rafales de « crissement » de 0,5 à 1 s.",
        "<b>Avec Fusion v8</b> (fiche K08) : installe l'application <b>APRS</b> (F + 7). Elle affiche les trames, l'indicatif, la position et le symbole ; SIDE1 passe de la réception à la balise puis aux messages (touches : fiche K16). Avec le menu <b>AprsRx</b> sur ON, la radio reçoit en arrière-plan et garde un journal de 40 à 80 trames ; le nombre de trames non lues s'affiche en haut de l'écran.",
        "<b>Émettre demande un indicatif.</b> Sans licence, laisse <b>MyCall</b> vide et <b>AprsAk</b> et <b>AprsBn</b> sur OFF : ces deux menus font émettre la radio toute seule.",
        "<b>Avec un autre firmware</b> : audio vers Direwolf, APRSdroid ou Xastir par câble ou micro (liaison TNC : fiche 37). Pour voir les stations reçues par d'autres : aprs.fi.",
    ])

    s += [FillNotes()]
    # ------------------------------------------------------------- FICHE 37
    s += Fiche("37", 6, "37", "KISS TNC", "Protocole KISS entre un TNC et un logiciel : trame, commandes, branchement, APRS", "de mémoire, à vérifier")
    s += [Note("En bref.",
               "KISS (Keep It Simple, Stupid) est un protocole très simple entre un TNC (Terminal Node Controller, le modem de paquets) et un ordinateur ou un téléphone. Le TNC s'occupe de la radio : modulation AFSK 1200 bauds, détection, trames AX.25. KISS ne fait que transporter les trames entières, octet par octet, sur une liaison série, USB, Bluetooth ou TCP. "
               "Toute l'intelligence (APRS, paquet connecté, BBS) reste dans le logiciel. Créé par Mike Chepponis et Phil Karn en 1987, c'est l'interface la plus répandue entre un TNC et un logiciel APRS (fiche 36)."),
          Sp(4), Kpi([("0xC0", "FEND : début et fin de trame"), ("1200 bd", "AFSK en VHF, APRS"), ("8001", "port TCP KISS de Direwolf"), ("1987", "année de la spécification")])]
    s += [H("Où se place le TNC"), Img("kiss_0.png", width=FW * 0.9),
          P("Un TNC peut être un boîtier (Mobilinkd, OpenTracker, Kantronics), une carte (TNC-Pi) ou un logiciel : Direwolf transforme la carte son d'un ordinateur en TNC et expose une interface KISS.")]
    s += [Tab([
        ["Couche", "Rôle", "Qui s'en charge"],
        ["APRS", "Sens des données : position, message, météo", "Logiciel (APRSdroid, Xastir, YAAC)"],
        ["AX.25", "Adresses, relais, type de trame, CRC", "TNC (le logiciel lit les adresses dans la trame)"],
        ["KISS", "Transport des trames entre TNC et logiciel", "Les deux côtés du lien"],
        ["AFSK 1200", "Tons 1200 / 2200 Hz sur FM, accès au canal", "TNC et radio"],
    ], [1.2, 3.4, 3.4])]
    s += [H("La trame KISS"), Img("kiss_1.png", width=FW * 0.9)]
    s += Bul([
        "FEND (0xC0) ouvre et ferme chaque trame. Deux FEND consécutifs sont ignorés : on peut en envoyer un de plus pour se resynchroniser.",
        "L'octet de commande porte le numéro de port (4 bits forts, pour un TNC à plusieurs radios) et la commande (4 bits faibles).",
        "Les données sont la trame AX.25 sans fanions ni CRC : le TNC les ajoute à l'émission et les retire à la réception.",
        "Dans les données, 0xC0 devient 0xDB 0xDC et 0xDB devient 0xDB 0xDD (échappement).",
    ])
    s += [H("Les commandes"), Tab([
        ["Code", "Nom", "Rôle", "Valeur usuelle"],
        ["0x00", "Données", "Trame AX.25 à émettre, ou reçue", "-"],
        ["0x01", "TXDELAY", "Délai entre la montée de l'émetteur et le premier bit, en unités de 10 ms", "50 (500 ms)"],
        ["0x02", "P", "Persistance : probabilité d'émettre quand le canal est libre, (P + 1) / 256", "63 (25 %)"],
        ["0x03", "SlotTime", "Durée d'un créneau d'attente, en unités de 10 ms", "10 (100 ms)"],
        ["0x04", "TXtail", "Délai après la fin de la trame (obsolète)", "0"],
        ["0x05", "FullDuplex", "0 = semi-duplex, autre valeur = duplex intégral", "0"],
        ["0x06", "SetHardware", "Réglage propre au matériel du TNC", "selon modèle"],
        ["0xFF", "Return", "Quitte le mode KISS (selon le TNC)", "-"],
    ], [0.8, 1.4, 4.4, 1.4]), Sp(2),
        P("Valeurs par défaut de la spécification ; Direwolf règle ces paramètres dans son fichier de configuration.", st_cap)]
    s += [H("Un exemple décodé"),
          Code("C0 00 82 A0 A4 A6 40 40 60 8C 68 82 84 86 40 72 AE 92 88 8A 62 40 62\nAE 92 88 8A 64 40 63 03 F0 21 34 38 35 32 2E 30 30 4E 2F 30 30 32 32\n30 2E 30 30 45 3E 54 65 73 74 C0"), Sp(3), Tab([
        ["Octets", "Contenu"],
        ["C0 00", "FEND, commande 0 : trame de données sur le port 0"],
        ["82 A0 A4 A6 40 40 60", "Destination APRS, SSID 0 : chaque lettre est décalée d'un bit vers la gauche (0x41 << 1 = 0x82)"],
        ["8C 68 82 84 86 40 72", "Source F4ABC-9 (fictif) : le SSID 9 est dans l'octet 72"],
        ["AE 92 88 8A 62 40 62", "Relais WIDE1-1"],
        ["AE 92 88 8A 64 40 63", "Relais WIDE2-1 : le bit de poids faible à 1 marque la fin des adresses"],
        ["03 F0", "Trame UI (03), protocole « aucune couche 3 » (F0)"],
        ["21 34 38 ... 54 65 73 74", "Texte ASCII : !4852.00N/00220.00E>Test, position APRS sans horodatage"],
        ["C0", "FEND : fin de la trame"],
    ], [2.4, 5.6]), Sp(2),
        P("Exemple illustratif, indicatif inventé, calculé à la main. Aucun octet ne vaut 0xC0 ou 0xDB : rien à échapper.", st_cap)]
    s += [H("Brancher et utiliser"), Tab([
        ["Liaison", "Détail"],
        ["Série ou USB", "Souvent 9600 bauds, 8N1 ; certains TNC acceptent 115200. Même vitesse des deux côtés"],
        ["Bluetooth", "Mobilinkd et d'autres : profil série. Sur Android, APRSdroid choisit le TNC dans la liste appairée"],
        ["TCP", "Direwolf écoute sur le port 8001 par défaut ; le logiciel se connecte à l'adresse de l'ordinateur"],
        ["Linux", "kattach ou kissattach (paquet ax25-tools) crée une interface réseau ax0 à partir du lien KISS"],
    ], [1.6, 6.4]), Sp(3), Tab([
        ["Élément", "Usage"],
        ["Direwolf", "TNC logiciel : carte son vers KISS (TCP, pseudo-terminal, série), iGate et digipeater APRS"],
        ["APRSdroid", "Android : TNC KISS par Bluetooth, USB ou TCP"],
        ["Xastir, YAAC", "Ordinateur : cartes APRS, via le port KISS"],
        ["Mobilinkd TNC", "Boîtier Bluetooth, sur la sortie audio d'une radio portative"],
        ["OpenTracker, TNC-Pi", "Cartes et boîtiers, avec ou sans GPS"],
        ["Linux ax25", "Piles AX.25 du noyau : paquet connecté, BBS, applications réseau"],
    ], [2, 6])]
    s += [H("Au-delà de l'APRS : le packet radio")]
    s += Bul([
        "Le même AX.25 à 1200 bauds (ou 9600) sert aussi à des <b>messageries</b> : BBS radioamateur (on y lit et dépose des messages), nœuds qui relaient d'une station à l'autre (NET/ROM), et passerelles <b>Winlink</b> en VHF pour envoyer des courriels sans Internet local (fiche 30).",
        "Côté logiciel : Direwolf joue le TNC (KISS sur le réseau ou le port série), LinBPQ fait BBS et nœud, Winlink Express ou Pat envoient le courrier.",
        "Pour <b>écouter</b> seulement, Direwolf affiche toutes les trames reçues, APRS ou non ; sans licence, on reste en réception.",
    ])
    s += [H("Avec l'UV-K1 / UV-K5 V3")]
    s += Bul([
        "La radio n'a pas de TNC intégré (hors applications KISS TNC et APRS de Fusion). Pour l'APRS, branche sa sortie audio sur un TNC : un boîtier, ou Direwolf sur un ordinateur (fiche 3).",
        "Réglage : 144,800 MHz en FM étroite, squelch bas, volume moyen. Un volume trop fort sature l'entrée du TNC.",
        "Pour émettre, le TNC doit commander le PTT : câble adapté ou VOX, et un indicatif radioamateur. Écouter seulement : un téléphone avec APRSdroid et un Mobilinkd sur la sortie casque suffit.",
    ])
    s += [H("Dépannage"), Tab([
        ["Symptôme", "Pistes"],
        ["Aucune trame reçue", "Niveau audio, fréquence 144,800 MHz, squelch, vitesse série identique"],
        ["Caractères incohérents", "Mauvaise vitesse série, ou TNC pas en mode KISS (mode commande texte)"],
        ["Beaucoup de trames rejetées", "Niveau audio trop fort ou trop faible, bruit d'alimentation, décalage de fréquence"],
        ["Émission sans effet", "PTT mal câblé, TXDELAY trop court, canal occupé (P et SlotTime)"],
        ["Port 8001 refusé", "Direwolf non lancé, ou pare-feu entre l'ordinateur et le téléphone"],
    ], [2.4, 5.6]), Sp(3),
        Note("À savoir.", "Valeurs par défaut, ports et vitesses de mémoire d'après la spécification KISS : à confirmer avec la documentation de ton TNC ou de Direwolf. Les positions APRS sont publiques, mais ne diffuse pas celles de personnes qui ne l'ont pas voulu.")]

    # ------------------------------------------------------------- FICHE 38
    s += Fiche("38", 6, "38", "SSTV", "Slow-Scan Television : fiche d'écoute et de décodage", V)
    s += [Note("C'est quoi ?",
               "Images fixes envoyées sous forme de sons, ligne par ligne, en quelques dizaines de secondes à quelques minutes. La luminosité d'un pixel est une fréquence audio : 1500 Hz = noir, 2300 Hz = blanc ; synchros de ligne à 1200 Hz (même principe que le fax, fiche 39). "
               "Le signal tient dans 3 kHz : BLU en HF, FM en VHF. Émettre exige un indicatif radioamateur."),
          Sp(3), Tab([
        ["Fréquence", "Mode", "Remarque"],
        ["145,800 MHz", "FM", "ISS (ARISS) lors d'événements SSTV ; passage de ~10 min, Doppler ±3,5 kHz"],
        ["14,230 MHz", "USB", "Appel international (20 m), la plus active"],
        ["28,680 / 21,340 MHz", "USB", "10 m et 15 m selon la propagation"],
        ["7,171 MHz", "LSB", "40 m, surtout Europe"],
        ["3,730 MHz", "LSB", "80 m, trafic régional"],
    ], [2, 1, 5])]
    s += [H("Modes courants"), Tab([
        ["Mode", "Durée", "Résolution", "VIS", "Remarque"],
        ["Robot 36", "36 s", "320 x 240", "8", "Rapide, très répandu en VHF"],
        ["Robot 72", "72 s", "320 x 240", "12", ""],
        ["Martin M1 / M2", "114 s / 58 s", "320 x 256", "44 / 40", "Très courant en Europe"],
        ["Scottie S1 / S2", "110 s / 71 s", "320 x 256", "60 / 56", "Très courant en Amérique"],
        ["Scottie DX", "269 s", "320 x 256", "76", "Longue distance, lent"],
        ["PD50 / PD90", "50 s / 90 s", "320 x 256", "93 / 99", ""],
        ["PD120", "126 s", "640 x 496", "95", "Mode habituel de l'ISS"],
        ["PD180", "187 s", "640 x 496", "96", "Haute qualité"],
    ], [1.6, 1.4, 1.4, 1.1, 2.5])]
    s += [H("Début d'une transmission (entête VIS)"), Tab([
        ["Élément", "Fréquence", "Durée"],
        ["Tonalité d'appel (leader)", "1900 Hz", "300 ms"],
        ["Cassure (break)", "1200 Hz", "10 ms"],
        ["Tonalité d'appel", "1900 Hz", "300 ms"],
        ["Bit de départ", "1200 Hz", "30 ms"],
        ["7 bits du code VIS (poids faible d'abord)", "1100 Hz = 1 / 1300 Hz = 0", "30 ms chacun"],
        ["Parité (paire) puis bit d'arrêt", "1100 ou 1300 Hz, puis 1200 Hz", "30 ms chacun"],
    ], [3.6, 2.8, 1.6])]
    s += [H("Écoute et décodage")]
    s += Bul([
        "ISS : UV-K1 sur 145,800 MHz, FM étroite, volume modéré ; corrige le Doppler par pas de 1 à 2 kHz pendant le passage.",
        "HF : USB au-dessus de 10 MHz, LSB en dessous ; une dérive de fréquence penche l'image, accorde finement.",
        "La radio ne décode pas l'image : audio vers Robot36 (Android), Black Cat SSTV (iOS), MMSSTV (Windows) ou QSSTV (Linux), dans une pièce calme.",
    ])
    s += [Tab([
        ["Défaut", "Cause probable"],
        ["Image penchée", "Dérive de fréquence ou horloge audio imprécise"],
        ["Couleurs décalées, image déchirée", "Mauvais mode, ou synchro perdue (signal faible)"],
        ["Stries, bruit", "Signal faible, QSB, interférences ou volume trop fort"],
        ["Image coupée en haut", "Début manqué (entête VIS non reçu)"],
    ], [3, 5])]

    # ------------------------------------------------------------- FICHE 39
    s += Fiche("39", 6, "39", "Fax météo", "Radiofax HF : cartes météo par radio", V)
    s += [Note("C'est quoi ?",
               "Des stations météo officielles diffusent en HF des cartes (analyses, prévisions, vagues, glaces, images satellite), très utilisées par les navigateurs hauturiers. Même principe que la SSTV (1500 Hz noir, 2300 Hz blanc), mais bien plus long. Réception libre et gratuite."),
          Sp(3), Tab([
        ["Paramètre", "Valeur"],
        ["Modulation", "FM d'une sous-porteuse audio, transmise en USB"],
        ["Fréquences audio", "Centre 1900 Hz ; noir 1500 Hz ; blanc 2300 Hz (±400 Hz)"],
        ["Vitesse", "120 lignes/min (2 par seconde), la plus courante ; 60, 90 et 240 existent"],
        ["IOC", "576 (standard, ~1810 points par ligne) ou 288"],
        ["Début", "Tonalité ~5 s (300 Hz en IOC 576, 675 Hz en IOC 288), puis phasage ~30 s"],
        ["Fin", "Tonalité 450 Hz ~5 s, puis ligne noire"],
        ["Réglage", "En USB, 1,9 kHz sous la fréquence annoncée (porteuse assignée)"],
    ], [1.6, 6.4]), Sp(3), Tab([
        ["Station", "Fréquences assignées (kHz)", "Remarque"],
        ["DWD Pinneberg DDH3 / DDK3 / DDK6 (Allemagne)", "3855 · 7880 · 13 882,5", "Europe et Atlantique Nord : la plus facile depuis la France"],
        ["Northwood GYA (Royaume-Uni)", "2618,5 · 4610 · 8040 · 11 086,5", "Atlantique Nord"],
        ["Boston NMF (États-Unis)", "4235 · 6340,5 · 9110 · 12 750", "Atlantique Nord-Ouest"],
        ["New Orleans NMG (États-Unis)", "4317,9 · 8503,9 · 12 789,9 · 17 146,4", "Golfe du Mexique, Atlantique tropical"],
        ["Point Reyes NMC (États-Unis)", "4346 · 8682 · 12 786 · 17 151,2 · 22 527", "Pacifique Nord-Est"],
        ["Kodiak NOJ (Alaska)", "2054 · 4298 · 8459 · 12 412,5", "Alaska, Pacifique Nord"],
        ["Tokyo JMH (Japon)", "3622,5 · 7795 · 13 988,5", "Pacifique Nord-Ouest, Asie ; de nuit en Europe, avec de la chance"],
    ], [2.6, 2.8, 2.6]), Sp(2),
        P("Fréquences assignées d'après le programme mondial de la NOAA (Worldwide Marine Radiofacsimile Broadcast Schedules, 7 mars 2025). En USB, règle la radio 1,9 kHz plus bas (fréquence de la porteuse). "
          "Horaires et fréquences changent : consulte les programmes officiels (DWD, NOAA, UK Met Office, JMA). Basses fréquences surtout la nuit, hautes le jour.", st_cap)]
    s += [H("Ce qu'on reçoit")]
    s += Bul([
        "Analyses de surface (isobares, fronts), prévisions à 24, 48, 72 et 96 h.",
        "Cartes de vent, de vagues et de houle ; température de la mer ; glaces ; images satellite ; programme d'émission.",
        "L'APT des anciens satellites NOAA à 137 MHz, arrêté en 2025, était un cousin du fax (sous-porteuse 2400 Hz en AM, 2 lignes/s) : fiche 42.",
    ])
    s += [H("Écoute et décodage")]
    s += Bul([
        "À l'oreille : un « tic-tic » grave et régulier, 2 lignes par seconde, avec des variations de ton selon les zones claires et sombres.",
        "UV-K1 (Si4732) : USB sur la fréquence annoncée moins 1,9 kHz ; audio vers fldigi (WEFAX 576 et 288), MultiPSK, Black Cat HF Weather Fax (iOS) ou HF Weather Fax (Android).",
    ])
    s += [Tab([
        ["Défaut", "Cause probable"],
        ["Image penchée", "Mauvaise vitesse (60/90/120/240) ou horloge audio imprécise"],
        ["Image décalée", "Phasage manqué : recale ou attends la carte suivante"],
        ["Image en négatif", "Mauvaise bande latérale (LSB au lieu d'USB) ou option « inverser »"],
        ["Bruit, stries", "Signal faible, fading : change de fréquence (jour / nuit)"],
    ], [2.4, 5.6])]

    # ------------------------------------------------------------- FICHE 41
    s += cdata2.horaires()
    s += Fiche("41", 6, "41", "Images dans le waterfall", "Dessiner une image dans le spectre : principe, calculs, réception", V)
    s += [Note("Principe.",
               "On construit un son dont le spectrogramme dessine une image. Chaque ligne de l'image est un morceau de son de durée T ; chaque colonne est une fréquence audio ; la luminosité du pixel devient l'amplitude de la sinusoïde correspondante. Dans un waterfall (SDR, WSJT-X, fldigi), l'image apparaît. "
               "Il n'y a pas de décodage : ni codage, ni correction d'erreurs, ni fréquence fixe ; l'image se lit à l'œil, dans la bande audio de la BLU (300 à 2700 Hz environ). Le Feld Hell (fiche 30) fait déjà cela pour du texte."),
          Sp(3), Tab([
        ["Calcul", "Formule", "Exemple"],
        ["Largeur d'une colonne", "df = B / N (B bande audio, N colonnes)", "B = 2400 Hz, N = 100 : df = 24 Hz"],
        ["Durée minimale d'une ligne", "T ≥ 1 / df ; prendre 1,5 à 2 fois plus pour une image nette", "df = 24 Hz : T ≥ 42 ms, soit ~80 ms"],
        ["Durée de l'image", "Timage = nombre de lignes x T", "60 lignes x 80 ms = 4,8 s"],
        ["Fréquence d'une colonne", "fk = f0 + k x df", "f0 = 300 Hz, k = 50 : 1500 Hz"],
        ["Signal d'une ligne", "s(t) = somme Ak sin(2π fk t + φk), Ak = luminosité", "Phases φk aléatoires pour éviter un pic de puissance"],
        ["Compromis", "Plus de colonnes : plus de détails mais lignes plus longues", "200 colonnes à 12 Hz : T ≥ 83 ms"],
    ], [1.8, 3.4, 2.8])]
    s += [H("Réception et bonnes pratiques")]
    s += Bul([
        "Réception : USB, volume modéré, waterfall sur 0 à 3 kHz. En LSB l'image est inversée (miroir). Règle la taille de FFT : trop fine, elle étale l'image ; trop grossière, elle la brouille.",
        "Essai sans émettre : génère le son sur ton ordinateur et regarde-le dans Spectrum Lab ou Audacity (spectrogramme). Aucune radio nécessaire.",
        "Émission : seulement si ton indicatif et la bande le permettent. Le signal est large : reste à l'écart des fréquences actives, de FT8, de détresse et de balises.",
    ])

    # ------------------------------------------------------------- FICHE 42
    s += Fiche("42", 6, "42", "Satcom", "Météo, radioamateur, Inmarsat, Iridium et UHF militaire : fréquences, formats et matériel", V)
    s += [Tab([
        ["Service", "Fréquence", "Format", "Contenu", "Matériel / décodage"],
        ["Satellites civils et radioamateur (descente)", "", "", "", ""],
        ["NOAA APT", "137,100 · 137,620 · 137,9125 MHz", "FM, sous-porteuse 2400 Hz (AM), 2 lignes/s", "Image météo polaire : historique, NOAA 15, 18 et 19 ont été arrêtés en 2025 (plus d'APT à 137 MHz)", "V-dipôle 52 cm ; RTL-SDR ; satdump, WXtoImg"],
        ["Meteor-M2-3 / M2-4 LRPT", "137,9 MHz surtout (137,1 possible)", "QPSK 72 ou 80 kbit/s", "Images numériques haute résolution", "SDR, SatDump"],
        ["Orbcomm", "137 - 138 MHz", "SDPSK 4800 bit/s", "Données de flotte", "SDR, décodeur dédié"],
        ["GOES HRIT / EMWIN", "1694,1 MHz", "BPSK, environ 927 kbit/s (le GRB sur 1686,6 MHz est en DVB-S2)", "Images, cartes, avis (Amériques)", "Parabole, SDR, SatDump ; très bas sur l'horizon depuis l'ouest de l'Europe"],
        ["Meteosat (MSG)", "Vers 1686,8 MHz (liaison brute) ; diffusion HRIT remplacée par EUMETCast (à vérifier)", "BPSK + FEC", "Images géostationnaires", "Parabole + SDR ; aussi EUMETCast (Ku)"],
        ["Satellites radioamateur FM", "Descente 435 - 438 MHz ; montée 145 MHz", "FM, parfois CTCSS 67 Hz", "Voix (SO-50, AO-91...), balises", "UV-K1 + Yagi portative ; Doppler ±10 kHz"],
        ["QO-100 (Es'hail-2)", "10 489,5 - 10 490 MHz ; montée 2400 MHz", "SSB, CW, numérique", "Transpondeur géostationnaire (Europe, Afrique)", "LNB Ku + SDR, parabole 60 à 90 cm"],
        ["Satcom commerciaux et militaires (SDR)", "", "", "", ""],
        ["Inmarsat-C (STD-C)", "1537 - 1545 MHz", "BPSK 1200 symboles/s (600 bit/s de données), TDM", "SafetyNET, EGC : avis maritimes, détresse", "Patch 1,5 GHz, SDR, décodeur STD-C"],
        ["Inmarsat AERO", "1545 - 1555 MHz", "BPSK / QPSK 600 à 1200 bit/s", "ACARS par satellite", "Patch, SDR ; en partie chiffré"],
        ["Iridium", "1616 - 1626,5 MHz", "QPSK 25 kbaud, TDMA", "Voix, SMS, ACARS, signalisation", "SDR, gr-iridium, iridium-toolkit"],
        ["UHF militaire", "243 - 270 MHz", "AM, FM, DAMA 25 kHz, chiffrement", "Voix et données militaires", "SDR + turnstile à réflecteur (fiches DIY09, DIY10) ; écoute partielle"],
    ], [1.5, 1.7, 1.5, 1.8, 1.5], spans=[1, 8]), Sp(3)]
    s += [H("Lecture et limites")]
    s += Bul([
        "UV-K1 : satellites radioamateur FM (435 - 438 MHz, ISS en voix sur 145,800 MHz) avec une antenne adaptée. Le 137 MHz demande une bande plus large que la FM étroite : SDR. Inmarsat, Iridium, GOES et QO-100 sont hors de portée de la radio.",
        "Balises 406 MHz : fiche 29. Les anciennes images APT des NOAA étaient proches du fax météo (fiche 39) par la sous-porteuse de 2400 Hz ; aujourd’hui, on reçoit à 137 MHz les images LRPT des Meteor.",
        "Écouter est libre ; n'émets pas sans indicatif ; satcom commerciaux et militaires réservés ; ne divulgue pas le contenu des échanges privés.",
    ])
    s += [CondPageBreak(60 * mm), H("Petits satellites, ISS et sons historiques")]
    s += [Tab([
        ["Signal", "Où et comment", "Ce qu'on voit et entend", "Décodage"],
        ["CubeSat (télémétrie)", "Segment satellite radioamateur 435 - 438 MHz (parfois 145,8 - 146 MHz), au passage du satellite (5 à 12 min)", "Salves courtes de données toutes les quelques secondes ; la fréquence glisse de +10 à -10 kHz (Doppler) pendant le passage", "AFSK 1200 bd, GMSK 9600 bd, parfois LoRa ou CW : gr-satellites, SatDump ; le réseau <b>SatNOGS</b> (network.satnogs.org : plus de 4000 stations bénévoles inscrites, près de 500 actives) publie les passages et, pour chaque observation, l'audio, le waterfall et les trames décodées : on y retrouve un passage manqué, et on peut y inscrire sa propre station de réception"],
        ["ISS (station spatiale)", "Voix 145,800 MHz FM (descente) ; APRS 145,825 MHz ; SSTV lors d'événements (fiche 38)", "Une FM forte quand l'ISS est haute, qui dérive de ±3,5 kHz avec le Doppler ; contacts ARISS avec des écoles", "Aucun pour la voix ; APRS et SSTV comme sur Terre (fiches 36 et 38)"],
        ["Effet Doppler", "Tout satellite en orbite basse : la fréquence reçue baisse pendant le passage", "Une courbe en « S » sur le waterfall : haute à l'approche, juste au point le plus proche, basse en s'éloignant", "Corriger l'accord à la main par pas de 5 kHz en UHF, ou avec un logiciel (Gpredict) ; l'application Doppler de l'UV-K1 le fait toute seule (fiche K16)"],
        ["Spoutnik 1 (1957)", "20,005 et 40,002 MHz ; il s'est tu au bout de 21 jours", "Des bips d'environ 0,3 s, en alternance sur les deux fréquences", "Historique : on l'entend aujourd'hui en enregistrement, ou par les répliques radioamateur lancées pour les anniversaires"],
        ["Bips Quindar (Apollo)", "Dans la voix des liaisons NASA des années 1960 et 1970", "Une tonalité de 2525 Hz (250 ms) au début de chaque phrase du contrôle au sol, 2475 Hz à la fin", "Historique : elles commandaient l'émetteur à distance ; on les entend dans les archives et les films"],
    ], [1.3, 2.3, 2.3, 2.1])]
    s += [CondPageBreak(150 * mm), H("Encadré · L'effet Doppler en radio"),
          P("Quand l'émetteur et toi vous rapprochez, chaque onde part un peu plus près de toi que la précédente : elles arrivent plus serrées, la fréquence reçue est <b>plus haute</b> que la fréquence émise. Quand vous vous éloignez, elle est <b>plus basse</b>. Seule compte la vitesse de rapprochement (dans l'axe qui vous relie), pas la vitesse totale : un satellite qui passe juste au-dessus de toi est reçu à la bonne fréquence au moment où il est au plus près."),
          Sp(2), DopplerSchema(), Cap("Un satellite en orbite basse vu du sol : la fréquence reçue part au-dessus, passe par la bonne valeur au point le plus proche, puis finit en dessous. Sur le waterfall, cela dessine une courbe en « S »."), Sp(2),
          Note("Le calcul.", "Décalage Δf = f × v / c, avec f la fréquence, v la vitesse de rapprochement et c = 300 000 km/s. Le décalage est proportionnel à la fréquence : à vitesse égale, il est trois fois plus grand en 70 cm qu'en 2 m, et huit fois plus grand à 1090 MHz qu'à 137 MHz."), Sp(3)]
    s += [Tab([
        ["Situation", "Vitesse de rapprochement", "Fréquence", "Décalage maximal"],
        ["ISS, satellite en orbite basse", "jusqu'à environ 7 km/s", "145,8 MHz", "environ ±3,5 kHz"],
        ["Le même, en 70 cm", "jusqu'à environ 7 km/s", "437 MHz", "environ ±10 kHz"],
        ["Satellite géostationnaire (QO-100)", "presque nulle", "10 489 MHz", "presque rien, dérive lente"],
        ["Avion de ligne (900 km/h)", "250 m/s", "1090 MHz · 125 MHz", "environ ±0,9 kHz · ±0,1 kHz"],
        ["Voiture sur autoroute (130 km/h)", "36 m/s", "145 MHz", "environ ±17 Hz, négligeable"],
    ], [2.3, 1.9, 1.6, 2.2]), Sp(3)]
    s += [H("Ce que cela change à l'écoute")]
    s += Bul([
        "<b>FM étroite (2 m)</b> : ±3,5 kHz tiennent à peu près dans un canal de 12,5 kHz ; la voix de l'ISS se déforme surtout en début et fin de passage.",
        "<b>FM en 70 cm</b> : ±10 kHz sortent du filtre. Corrige à la main par pas de 5 kHz : 5 kHz au-dessus au lever (437,805 pour 437,800), la fréquence nominale au plus près, 5 kHz en dessous au coucher.",
        "<b>BLU, CW et modes numériques étroits</b> : le décalage s'entend comme une tonalité qui glisse sans arrêt. Il faut corriger en continu : logiciel de poursuite (Gpredict) qui pilote le récepteur, ou application de l'UV-K1 qui recentre l'accord toute seule (Doppler, Sat FM : fiche K16).",
        "<b>Montée et descente</b> : pour émettre vers un satellite (indicatif obligatoire), on corrige en sens inverse, plus bas à l'approche, pour qu'il reçoive la bonne fréquence. Règle courante : corriger la fréquence la plus haute et garder l'autre fixe.",
        "<b>Le Doppler sert aussi</b> : localisation des balises 406 MHz par les satellites en orbite basse (fiche 29), VOR Doppler (fiche 18), vitesse en sonar (fiche 48), rotation de la Voie lactée par la raie à 21 cm (fiche 49). En HF, l'ionosphère qui bouge décale aussi légèrement les signaux (quelques hertz).",
    ])
    s += [CondPageBreak(60 * mm), H("Encadré · QO-100, le satellite radioamateur qui ne bouge pas"),
          P("<b>QO-100</b> (Es'hail-2) est le premier transpondeur radioamateur sur un satellite <b>géostationnaire</b>, à 25,9° Est, en service depuis 2019. Il couvre en permanence l'Europe, l'Afrique, le Moyen-Orient, l'Inde et l'est du Brésil. Toujours au même endroit dans le ciel, il s'écoute 24 h sur 24 avec une antenne fixe, et son effet Doppler est presque nul.")]
    s += [Tab([
        ["Élément", "Valeur"],
        ["Transpondeur bande étroite (BLU, CW, numérique)", "montée 2400,000 - 2400,500 MHz · descente 10 489,500 - 10 490,000 MHz"],
        ["Balises de repère", "CW 10 489,550 MHz (balise basse) · BPSK 400 bit/s 10 489,800 MHz (balise haute)"],
        ["Fréquence d'urgence internationale", "descente 10 489,860 MHz (montée 2400,360 MHz), canal BLU de 2,7 kHz"],
        ["Transpondeur large bande (télévision numérique amateur)", "descente 10 491 - 10 499 MHz"],
        ["Visée depuis la France", "azimut vers 150° (sud-sud-est), élévation de 30° (nord) à 36° (sud)"],
    ], [3.0, 5.0]), Sp(2)]
    s += Bul([
        "<b>Matériel pour écouter</b> : une parabole de 60 à 80 cm, une tête de réception TV satellite ordinaire (LNB, oscillateur 9750 MHz), une clé SDR. La tête ramène la descente vers 739,5 - 740 MHz, que la clé reçoit directement.",
        "<b>Alimenter la tête</b> : 12 à 18 V envoyés dans le câble coaxial (té de polarisation, ou fonction « bias-T » de certaines clés SDR). La clé seule ne suffit pas toujours.",
        "<b>Dérive</b> : l'oscillateur d'une tête ordinaire dérive de plusieurs dizaines de kHz avec la température. Accorde-toi sur la balise CW et corrige, ou utilise une tête modifiée avec oscillateur stabilisé.",
        "<b>Ce qu'on entend</b> : des stations en BLU et en CW de tout le continent, sans propagation à attendre, de jour comme de nuit.",
        "<b>Émettre</b> vers QO-100 demande un indicatif et un émetteur 2,4 GHz. Source : AMSAT-DL (plan de bande QO-100) et IARU région 1 (fréquence d'urgence).",
    ])
    return s
