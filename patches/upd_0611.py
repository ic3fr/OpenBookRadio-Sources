# -*- coding: utf-8 -*-
import sys
S = "/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad/"
def rep(f, pairs):
    p = S + f; t = open(p, encoding="utf-8").read()
    for a, b in pairs:
        n = t.count(a)
        assert n >= 1, (f, a[:60])
        t = t.replace(a, b)
    open(p, "w", encoding="utf-8").write(t); print("ok", f)

# ---------- FR ----------
rep("guide/cuvs.py", [
 ("UV Studio 2.4.0).", "UV Studio 2.5.0)."),
 ("Version décrite : <b>2.4.0</b>.", "Version décrite : <b>2.5.0</b>."),
 ('H("Nouveautés de la version 2.4.0")]\n    s += Bul([\n',
  'H("Nouveautés des versions 2.4.0 et 2.5.0")]\n    s += Bul([\n'
  '        "<b>2.5.0</b> : après un flash, UV Studio attend que la radio redémarre et la retrouve tout seul. Si le navigateur demande « Sélectionner la radio », choisis son port USB (absente de la liste : débranche et rebranche le câble). Si elle ne répond pas, éteins-la puis rallume-la normalement, sans PTT.",\n'),
 ('["Une application refuse de s\'installer"',
  '["Après un flash, « Sélectionner la radio »", "Clique et choisis le port USB de la radio ; si elle ne répond pas, éteins-la et rallume-la normalement (sans PTT)"],\n        ["Une application refuse de s\'installer"'),
 ("et UV Studio 2.4.0, vérifiés le 3 novembre 2026.", "et UV Studio 2.5.0, vérifiés le 6 novembre 2026."),
])
rep("guide/c24.py", [("version 2.4.0, fiche 7", "version 2.5.0, fiche 7")])
rep("guide/c15.py", [('("temp433", "Temp 433", "Maciekbac", "0.3"', '("temp433", "Temp 433", "Maciekbac", "0.4"')])
rep("guide/calt.py", [
 ("version à 2 × 3 VFO\", \"non\", \"non\"]", "version à 2 × 3 VFO ; ses 12 applications « OURO » (jeux, calculatrice, minuteur) ne sont plus dans le pack depuis le 6 novembre 2026\", \"non\", \"non\"]"),
 ('IJV n\'est pas listé : il n\'est ni libre ni gratuit.", st_cap)]\n    return s',
  'IJV n\'est pas listé : il n\'est ni libre ni gratuit.", st_cap)]\n'
  '    s += [CondPageBreak(60 * mm), H("Karina en détail")]\n'
  '    s += [P("D\'après le manuel anglais du projet (version 2026.11.02). Karina remplace tout le firmware : pas de multiboot, pas d\'applications Fusion.")]\n'
  '    s += Bul([\n'
  '        "<b>Spectre</b> très rapide sur une plage, des canaux ou plusieurs bandes, avec une « vue détaillée » qui se cale sur la fréquence active et une liste <b>Loot</b> des fréquences trouvées (4 long), avec liste noire jusqu\'à l\'arrêt.",\n'
  '        "<b>Capture en arrière-plan</b> (1 long, symbole x) : la radio repère une fréquence active pendant que tu écoutes autre chose.",\n'
  '        "<b>Double veille</b> (menu DW) : l\'autre bande peut aussi balayer la liste de balayage.",\n'
  '        "<b>Balayage</b> : trois listes (la troisième prend toute la mémoire), deux canaux prioritaires par liste (F + 9).",\n'
  '        "<b>Réception</b> FM, AM et BLU (menu Modulat), CAG pour l\'AM (menu AM_fix), volume dynamique (9 long).",\n'
  '        "<b>Sous-tons</b> : le CTCSS ou DCS reçu s\'affiche, et F + 0 très long reprend celui de la dernière réception.",\n'
  '        "<b>Émission</b> : correction de fréquence par AFC pour le décalage Doppler (satellites), tonalité 1750 Hz, VOX, durée maximale (TxTime), blocage sur canal occupé (BusyCL).",\n'
  '        "<b>Fonctions à ne pas utiliser</b> : brouilleur analogique, balises automatiques et « randomiseur » de fréquence : voir L02, point 4.",\n'
  '    ])\n'
  '    s += [CondPageBreak(40 * mm), H("Historique du suivi")]\n'
  '    s += [Tab([\n'
  '        ["Date", "Changement"],\n'
  '        ["5 novembre 2026", "Karina v3 (version 2026.11.02) ajouté ; Falcon a son dépôt GitHub (P-E-lab, Apache 2.0, version 3.1.1)"],\n'
  '        ["6 novembre 2026", "KA52M : les 12 applications OURO sont retirées du pack de Dim0s ; Temp 433 passe en 0.4 dans le pack"],\n'
  '    ], [2.0, 6.0])]\n'
  '    return s'),
 ('"<b>Écoute</b> : les règles du livre principal',
  '"<b>Karina</b> : trois fonctions sont à laisser éteintes. Le <b>brouilleur analogique</b> (menu Scrambl, symbole SCR) rend la parole incompréhensible : c\'est un codage, interdit sur les bandes radioamateur. '
  'Les <b>balises automatiques</b> (F + 1, 2 ou 3 très long, symbole RXTX) émettent seules quand un appel arrive : une station qui émet sans opérateur demande une autorisation particulière. '
  'Le <b>randomiseur</b> (F + 8 très long, symbole r) émet sur des fréquences et à des puissances tirées au hasard, micro coupé : c\'est du brouillage, interdit partout.",\n'
  '        "<b>Écoute</b> : les règles du livre principal'),
 ("Relevé du 5 novembre 2026. Ces projets", "Relevé du 6 novembre 2026. Ces projets"),
])
rep("build_alt.py", [("Relevé du 5 novembre 2026.", "Relevé du 6 novembre 2026.")])

# ---------- EN ----------
rep("guide_en/cuvs.py", [
 ("UV Studio 2.4.0).", "UV Studio 2.5.0)."),
 ("Version described: <b>2.4.0</b>.", "Version described: <b>2.5.0</b>."),
 ('H("What is new in version 2.4.0")]\n    s += Bul([\n',
  'H("What is new in versions 2.4.0 and 2.5.0")]\n    s += Bul([\n'
  '        "<b>2.5.0</b>: after a flash, UV Studio waits for the radio to restart and finds it by itself. If the browser asks you to “Select the radio”, choose its USB port (not in the list: unplug and replug the cable). If it does not answer, switch it off, then on again normally, without PTT.",\n'),
])
t = open(S + "guide_en/cuvs.py", encoding="utf-8").read()
import re
m = re.search(r'\n(\s*)\["An app (?:will not|refuses to|won\'t) install[^\n]*', t)
assert m, "EN app row"
t = t[:m.start()] + '\n' + m.group(1) + '["After a flash, “Select the radio”", "Click and choose the radio\'s USB port; if it does not answer, switch it off and on again normally (without PTT)"],' + t[m.start():]
open(S + "guide_en/cuvs.py", "w", encoding="utf-8").write(t)
rep("guide_en/cuvs.py", [("and UV Studio 2.4.0, checked on 3 November 2026.", "and UV Studio 2.5.0, checked on 6 November 2026.")])
rep("guide_en/c24.py", [("version 2.4.0, sheet 7", "version 2.5.0, sheet 7")])
rep("guide_en/c15.py", [('("temp433", "Temp 433", "Maciekbac", "0.3"', '("temp433", "Temp 433", "Maciekbac", "0.4"')])
rep("guide_en/calt.py", [
 ('2 × 3 VFO version", "no", "no"]', '2 × 3 VFO version; its 12 “OURO” apps (games, calculator, timer) are no longer in the pack since 6 November 2026", "no", "no"]'),
 ("Surveyed on 5 November 2026. These", "Surveyed on 6 November 2026. These"),
])
t = open(S + "guide_en/calt.py", encoding="utf-8").read()
i = t.index("def l02"); j = t.rindex("    return s", 0, i)
t = t[:j] + (
  '    s += [CondPageBreak(60 * mm), H("Karina in detail")]\n'
  '    s += [P("Based on the project\'s English manual (version 2026.11.02). Karina replaces the whole firmware: no multiboot, no Fusion apps.")]\n'
  '    s += Bul([\n'
  '        "<b>Spectrum</b>: very fast, over a range, channels or several bands, with a “detailed view” that locks onto the active frequency and a <b>Loot</b> list of the frequencies found (long 4), with a blacklist until power-off.",\n'
  '        "<b>Background capture</b> (long 1, symbol x): the radio spots an active frequency while you listen to something else.",\n'
  '        "<b>Dual watch</b> (DW menu): the other band can also scan the scan list.",\n'
  '        "<b>Scanning</b>: three lists (the third takes the whole memory), two priority channels per list (F + 9).",\n'
  '        "<b>Receive</b> FM, AM and SSB (Modulat menu), AM AGC (AM_fix menu), dynamic volume (long 9).",\n'
  '        "<b>Subtones</b>: the received CTCSS or DCS is shown, and F + very long 0 takes the one from the last reception.",\n'
  '        "<b>Transmit</b>: AFC frequency correction for Doppler shift (satellites), 1750 Hz tone, VOX, maximum duration (TxTime), busy-channel lockout (BusyCL).",\n'
  '        "<b>Functions not to use</b>: analog scrambler, automatic beacons and frequency “randomiser”: see L02, point 4.",\n'
  '    ])\n'
  '    s += [CondPageBreak(40 * mm), H("Survey history")]\n'
  '    s += [Tab([\n'
  '        ["Date", "Change"],\n'
  '        ["5 November 2026", "Karina v3 (version 2026.11.02) added; Falcon has its GitHub repository (P-E-lab, Apache 2.0, version 3.1.1)"],\n'
  '        ["6 November 2026", "KA52M: the 12 OURO apps are removed from the Dim0s pack; Temp 433 moves to 0.4 in the pack"],\n'
  '    ], [2.0, 6.0])]\n') + t[j:]
open(S + "guide_en/calt.py", "w", encoding="utf-8").write(t)
t = open(S + "guide_en/calt.py", encoding="utf-8").read()
m = re.search(r'\n(\s*)"<b>(?:Listening|Reception)</b>', t); assert m, "EN legal"
t = t[:m.start()] + '\n' + m.group(1) + ('"<b>Karina</b>: leave three functions switched off. The <b>analog scrambler</b> (Scrambl menu, symbol SCR) makes speech unintelligible: it is a form of coding, forbidden on the amateur bands. '
  'The <b>automatic beacons</b> (F + very long 1, 2 or 3, symbol RXTX) transmit by themselves when a call comes in: a station that transmits with no operator needs a special authorization. '
  'The <b>randomiser</b> (F + very long 8, symbol r) transmits on random frequencies and powers, with the microphone off: that is jamming, forbidden everywhere.",') + t[m.start():]
open(S + "guide_en/calt.py", "w", encoding="utf-8").write(t)
rep("build_booklets_en.py", [("Survey of 5 November 2026.", "Survey of 6 November 2026.")])
print("done")
