# -*- coding: utf-8 -*-
from lib import *


def story():
    s = []
    s += Fiche("39", 7, "39", "Morse, alphabet, Q and CB codes, prefixes", "Quick reference for radio amateurs and listeners", "from memory, to be checked")
    L = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    mo = ["•—", "—•••", "—•—•", "—••", "•", "••—•", "——•", "••••", "••", "•———", "—•—", "•—••", "——",
          "—•", "———", "•——•", "——•—", "•—•", "•••", "—", "••—", "•••—", "•——", "—••—", "—•——", "——••"]
    ic = ["Alfa", "Bravo", "Charlie", "Delta", "Echo", "Foxtrot", "Golf", "Hotel", "India", "Juliett", "Kilo", "Lima", "Mike",
          "November", "Oscar", "Papa", "Quebec", "Romeo", "Sierra", "Tango", "Uniform", "Victor", "Whiskey", "X-ray", "Yankee", "Zulu"]
    fr = ["Anatole", "Berthe", "Célestin", "Désiré", "Émile", "François", "Gaston", "Henri", "Irma", "Joseph", "Kléber", "Louis", "Marcel",
          "Nicolas", "Oscar", "Pierre", "Quintal", "Raoul", "Suzanne", "Thérèse", "Ursule", "Victor", "William", "Xavier", "Yvonne", "Zoé"]
    rows = [["", "Morse", "ICAO", "", "Morse", "ICAO"]]
    for i in range(13):
        j = i + 13
        rows.append([L[i], mo[i], ic[i], L[j], mo[j], ic[j]])
    s += [H("Alphabet, Morse and spelling"), Tab(rows, [0.5, 1.5, 1.8, 0.5, 1.5, 1.8], bold_first=False), Sp(3),
          Tab([["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"],
               ["—————", "•————", "••———", "•••——", "••••—", "•••••", "—••••", "——•••", "———••", "————•"]],
              [0.8] * 10, bold_first=False, hl_rows=[0]), Sp(2),
          P("Digits, international: Zero, Wun, Too, Tree, Fower, Fife, Six, Seven, Ait, Niner.", st_cap)]
    s += [H("Punctuation and procedure signals"), Tab([
        ["Sign", "Morse", "Signal", "Meaning", "Morse"],
        [".", "•—•—•—", "AR", "End of message", "•—•—•"],
        [",", "——••——", "SK", "End of contact", "•••—•—"],
        ["?", "••——••", "BT", "Break (=)", "—•••—"],
        ["/", "—••—•", "KN", "To you only", "—•——•"],
        ["=", "—•••—", "AS", "Wait", "•—•••"],
        ["+", "•—•—•", "CT", "Start of message", "—•—•—"],
        ["-", "—••••—", "SOS", "Distress", "•••———•••"],
        ["(  )", "—•——•  /  —•——•—", "Error", "Correction", "••••••••"],
        [":  \"  '  @", "———•••  /  •—••—•  /  •————•  /  •——•—•", "", "", ""],
    ], [1.1, 2.6, 0.9, 1.9, 1.5], bold_first=False), Sp(2),
        P("Timing: dot = 1 unit, dash = 3, space between signs = 1, between letters = 3, between words = 7. Dot length (ms) = 1200 / speed in words per minute: 60 ms at 20 wpm.", st_cap)]
    s += [H("RST reports and CW abbreviations")]
    s += Bul([
        "RST: R = readability (1 to 5), S = strength (1 to 9), T = tone (1 to 9, CW only). 599 = perfect in CW; 59 in voice.",
        "Typical call: CQ CQ CQ DE F4ABC F4ABC K; answer: F4ABC DE DL1XYZ K.",
        "<b>Where to listen for CW</b>: bottom of each band (sheet 9). QRP (low power) meeting frequencies: 1810, 3560, 7030 (or 7122), 10,106 (or 10,116), 14,060, 18,096, 21,060, 24,906, 28,060 kHz; 50.096 and 144.060 MHz (qrpedia.com, after QRP ARCI). These are centers of activity: listen on either side.",
    ])
    s += [Tab([
        ["Abbr.", "Meaning", "Abbr.", "Meaning", "Abbr.", "Meaning"],
        ["CQ", "General call", "73", "Best regards", "UR", "Your"],
        ["DE", "From (“this is”)", "88", "Love and kisses", "FB", "Fine business"],
        ["K", "Over to you", "GM / GA / GE", "Good morning / afternoon / evening", "DX", "Long distance"],
        ["KN", "To you only", "YL / XYL", "Female operator / wife", "ES", "And"],
        ["AR", "End of message", "RIG / ANT", "Station / antenna", "BK", "Back to you"],
        ["SK", "End of contact", "PWR", "Power", "R", "Received"],
        ["PSE", "Please", "WX", "Weather", "OM", "Friend (old man)"],
        ["TNX / TKS / TU", "Thank you", "AGN", "Again, repeat", "", ""],
    ], [1.1, 1.4, 1.3, 1.9, 0.6, 1.7], bold_first=False)]
    s += [H("Q code (the most useful)"), Tab([
        ["Code", "Meaning", "Code", "Meaning"],
        ["QRA", "Station name", "QRU", "I have nothing for you"],
        ["QRG", "Exact frequency", "QRV", "I am ready"],
        ["QRH", "My frequency varies", "QRX", "Wait, I will call again"],
        ["QRI", "Tone quality", "QRZ", "Who is calling me?"],
        ["QRK", "Signal readability", "QSA", "Signal strength (1 to 5)"],
        ["QRL", "Frequency in use", "QSB", "Fading"],
        ["QRM", "Interference from other stations", "QSL", "Received; QSL card"],
        ["QRN", "Atmospheric noise", "QSO", "Radio contact"],
        ["QRO", "Increase power", "QSP", "Relay a message"],
        ["QRP", "Reduce power / low power", "QSY", "Change frequency"],
        ["QRQ", "Send faster", "QTC", "Messages to send"],
        ["QRS", "Send more slowly", "QTH", "Position, location"],
        ["QRT", "Stop transmitting, end of traffic", "QTR", "Exact time"],
    ], [0.8, 3.2, 0.8, 3.2], bold_first=True), Sp(2),
        P("A Q code followed by “?” is a question (QRZ? = who is calling me?). QNH, QFE, QFU, QDM and QDR are aeronautical Q codes (sheet 12).", st_cap)]
    s += [H("CB code (10 codes and slang)"),
          P("On CB (27 MHz, channels on sheet 11), people use the “10 codes” from the United States, often mixed with slang. Usage varies by region and group: these are guides, not a standard."),
          Tab([
        ["Code", "Meaning", "Code", "Meaning"],
        ["10-1", "Poor reception", "10-20", "Location (your location?)"],
        ["10-2", "Good reception", "10-21", "Phone me"],
        ["10-3", "Stop transmitting", "10-22", "Meet me here"],
        ["10-4", "Received, OK", "10-23", "Stand by"],
        ["10-5", "Relay the message", "10-24", "Assignment completed"],
        ["10-6", "Busy, stand by", "10-26", "Disregard last information"],
        ["10-7", "Off duty, leaving the air", "10-27", "Moving to channel ..."],
        ["10-8", "On duty, listening", "10-28", "Give your identification"],
        ["10-9", "Repeat", "10-32", "Reception test (radio check)"],
        ["10-10", "End of transmission, still listening", "10-33", "Emergency traffic"],
        ["10-13", "Road or weather conditions", "10-36", "Exact time"],
        ["10-16", "Pick up", "10-42", "Road accident"],
        ["10-18", "Anything for us?", "10-62", "Unreadable, phone me"],
        ["10-19", "Nothing for you, return to base", "10-70", "Fire"],
    ], [0.8, 3.2, 0.8, 3.2], bold_first=True), Sp(2),
        Tab([
        ["Slang word", "Meaning"],
        ["Break (break 19)", "I ask to speak (on channel 19, for example)"],
        ["Over", "End of message, your turn to speak; “out”: end of contact"],
        ["Copy, roger", "Received"],
        ["Affirmative, negative", "Yes, no"],
        ["Radio check", "Request for a reception test"],
        ["Mobile, base", "Station in a vehicle, fixed station"],
    ], [2.4, 5.6]), Sp(2),
        P("Values from memory, to be checked: several codes differ from one group to another. Channel 9 is the emergency channel by convention (sheet 24). CW punctuation and abbreviations (73, 88, QSL...) are higher up.", st_cap)]
    s += [H("Amateur radio callsigns"),
          P("Structure: prefix (country) + digit + suffix. F4ABC = F (France), 4, ABC. Suffixes: /P portable, /M mobile, /MM boat at sea, /AM aircraft."),
          Tab([
              ["Prefix", "Territory", "Prefix", "Territory"],
              ["F", "Mainland France", "TK", "Corsica"],
              ["FM", "Martinique", "FG", "Guadeloupe"],
              ["FS", "Saint-Martin", "FY", "French Guiana"],
              ["FR", "Réunion", "FH", "Mayotte"],
              ["FP", "Saint Pierre and Miquelon", "FK", "New Caledonia"],
              ["FO", "French Polynesia", "FW", "Wallis and Futuna"],
              ["FT", "French Southern Lands (TAAF)", "TM / TO", "French special callsigns"],
          ], [0.9, 3.1, 0.9, 3.1])]
    pays = [("Germany", "DL"), ("United Kingdom", "G/M"), ("Spain", "EA"), ("Italy", "I"), ("Belgium", "ON"), ("Netherlands", "PA"), ("Switzerland", "HB9"),
            ("Luxembourg", "LX"), ("Portugal", "CT"), ("Ireland", "EI"), ("Austria", "OE"), ("Poland", "SP"), ("Sweden", "SM"), ("Norway", "LA"),
            ("Denmark", "OZ"), ("Finland", "OH"), ("Greece", "SV"), ("Czech Rep.", "OK"), ("Hungary", "HA"), ("Romania", "YO"), ("Croatia", "9A"),
            ("Slovenia", "S5"), ("Bulgaria", "LZ"), ("Russia", "UA"), ("Ukraine", "UR"), ("Turkey", "TA"), ("Monaco", "3A"), ("Andorra", "C3"),
            ("Morocco", "CN"), ("Algeria", "7X"), ("Tunisia", "3V"), ("Senegal", "6W"), ("Côte d'Ivoire", "TU"), ("Madagascar", "5R"),
            ("South Africa", "ZS"), ("United States", "K/W/N"), ("Canada", "VE"), ("Mexico", "XE"), ("Brazil", "PY"), ("Argentina", "LU"),
            ("Chile", "CE"), ("Japan", "JA"), ("China", "BY"), ("India", "VU"), ("South Korea", "HL"), ("Thailand", "HS"), ("Indonesia", "YB"),
            ("Israel", "4X"), ("Australia", "VK"), ("New Zealand", "ZL")]
    while len(pays) % 3: pays.append(("", ""))
    n = len(pays) // 3
    rows = [["Country", "Pref.", "Country", "Pref.", "Country", "Pref."]]
    for i in range(n):
        rows.append([pays[i][0], pays[i][1], pays[n + i][0], pays[n + i][1], pays[2 * n + i][0], pays[2 * n + i][1]])
    s += [Sp(3), Tab(rows, [1.6, 0.9, 1.6, 0.9, 1.6, 0.9], bold_first=False)]
    s += [Sp(6), Note("A little challenge.", "Decode this message (letters separated by a space, words by /): <b>.. -.-. ...-- .-. .. -.-. ....- / .. -.-. . .-. .. -.-. -.-</b>. Hint: what comes next is on GitHub, at <b>ic3fr</b>.")]
    return s
