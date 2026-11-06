# -*- coding: utf-8 -*-
"""Level of each sheet: 1 beginner, 2 intermediate, 3 advanced (proposal to be validated by the author).
Shown at the top right of each page, under the sheet number."""

NAMES = {1: "beginner", 2: "intermediate", 3: "advanced"}
COLORS = {1: "#2E9E4F", 2: "#F29D12", 3: "#D63B2F"}

_L1 = ["1", "2", "3", "4", "5", "6", "7", "7 bis", "9", "10", "11", "12", "22", "23", "24", "25", "39", "40", "42", "43", "47", "48", "49",
       "R01", "R02", "K01", "K07", "K08", "K10", "K17", "K18", "K19", "K20", "K21", "K21b", "DIY01", "DIY03", "DIY04", "DIY11", "DIY16"]
_L3 = ["35", "K04", "K05", "K06", "DIY12", "DIY13", "DIY17"]

LEVELS = {}
for n in _L1:
    LEVELS[n] = 1
for n in _L3:
    LEVELS[n] = 3


def level(num):
    """Level of a sheet; intermediate by default. Manuals (M) and the booklet (L) have no level."""
    n = str(num)
    if not n or n[0] in "ML":
        return None
    return LEVELS.get(n, 2)
