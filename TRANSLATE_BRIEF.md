# Brief: English edition (V6.5) of the radio book "Guide d'écoute radio" (OpenBookRadio)

The book is built with Python + reportlab from modules in
`/tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad/guide_en/` (a copy of the French sources).
Your job: **translate into English, in place, the French text inside the files you are given**, and nothing else.
Several translators work at the same time on other files: **edit only your own files.**

## What to translate
- Every French string a reader sees: titles, subtitles, badges, paragraphs, bullet lists, table headers and cells, notes, captions, figure captions, source lines, canvas `drawString` texts, docstring-free UI text.
- Python comments and docstrings: translate them too if quick, but it is optional.

## What NOT to change
- Code, variable/function names, dict keys used as identifiers, fiche keys (`"k17"`, `"diy14"`, `"7bis"`), image file names, module names, URLs, file names of firmwares/apps, numbers, frequencies, units.
- Radio key names and on-screen texts (MENU, EXIT, F + 7, PTT, SetRxG, "K1 CONNECTED"…), firmware and app names (Fusion, Labs, Sonic, GOGUFW, Apex, Falcon, UV Studio, CHIRP…), callsigns, people's names.
- Markup inside strings: `<b> </b> <i> </i> <u> <br/> <font color='#...'> </font> <a href=...>` must stay balanced and valid; keep `&` escapes as they are.
- f-string placeholders `{...}` and `%` formats must stay identical.
- Do not add or remove list items / table rows / columns (table column widths must stay valid).

## Style
- Plain, simple English, short sentences, addressing the reader as "you" (the French uses "tu"). Practical tone, like a field manual. British or neutral spelling is fine, but be consistent (use "licence" as noun, "colour" → prefer **"color"**; choose US spelling: color, center, meter… except keep "licence" for the radio licence).
- English punctuation: no space before `:` `;` `!` `?`; French quotes « » → “ ”.
- Decimal comma → decimal point (`1,5 V` → `1.5 V`, `144,800 MHz` → `144.800 MHz`); thousands with a space (`120 832`) → comma (`120,832`).
- Dates: "4 novembre 2026" → "4 November 2026".

## Glossary (use exactly)
| French | English |
|---|---|
| fiche / fiches (a book page) | sheet / sheets |
| « fiche 17 », « fiches 12 à 15 », « fiches 3, 13 et 34 » | "sheet 17", "sheets 12 to 15", "sheets 3, 13 and 34" (keep the number formats: K17, DIY14, R01, M02, 7 bis) |
| chapitre / annexe / rubrique / livret | chapter / annex / section / booklet |
| Guide d'écoute radio | Radio Listening Guide |
| En bref. | In short. |
| Attention. | Warning. |
| Notes personnelles (…) | Personal notes (…) |
| Sources : | Sources: |
| émission / émettre / réception seule | transmitting / transmit / receive only |
| (émission) appended to app names | (TX) |
| licence (radioamateur) / indicatif | (amateur radio) licence / callsign |
| radioamateur | radio amateur (ham) |
| bandes libres | licence-free bands |
| écoute | listening |
| vérifié en ligne / vérifié en partie / de mémoire, à vérifier / valeurs de mémoire / à confirmer / à valider | checked online / partly checked / from memory, to be checked / values from memory / to be confirmed / to be validated |
| schémas redessinés, à valider | redrawn diagrams, to be validated |
| doc. en ligne / guide / manuel / notice | online docs / guide / manual / leaflet |
| débutant / intermédiaire / avancé ; Niveau | beginner / intermediate / advanced ; Level |
| clé SDR | SDR dongle |
| firmware, overlay, multiboot | firmware, overlay, multiboot |
| touches latérales / touche | side keys / key |
| canal / canaux mémoire | channel / memory channels |
| squelch, VFO, BLU (bande latérale unique) | squelch, VFO, SSB |
| ondes courtes / grandes ondes / petites ondes | shortwave / longwave / mediumwave |
| ROS | SWR |
| masse | ground |
| Livre / Annexe UV-K1 / UV-K5 V3 / Annexe Manuels | Book / UV-K1 / UV-K5 V3 Annex / Manuals Annex |

## Special cases
- Regulation sheets (R01, R02) describe **France**: translate faithfully, keep French names of bodies (ANFR, REF, ADRASEC…) with a short English gloss in parentheses the first time.
- Manuals (cman_*.py): they are French translations of English originals; translate them back into clear English. Replace the "Traduction française…" notice with: "English text for this guide, based on the original manual. Key names, menus and screen messages stay as on the radio. If in doubt, the original text prevails."
- Strings used as **lookup keys in several places of the same file** must be translated identically everywhere (e.g. app names in c15.py/c12.py, `" (émission)"` → `" (TX)"` including code like `"(émission)" in n` → `"(TX)" in n`).

## When you finish each file
1. `python3 -c "import ast; ast.parse(open('FILE').read())"` must pass.
2. `grep -nE "[éèêàùçôîû]| \b(le|la|les|des|du|et|pour|avec)\b " FILE` — review what is left: only names/identifiers may stay French.
3. Do not run the full book build (others are editing). Report: files done, anything you could not translate or were unsure about (short list).
