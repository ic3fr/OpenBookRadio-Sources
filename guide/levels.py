# -*- coding: utf-8 -*-
"""Niveau de chaque fiche : 1 débutant, 2 intermédiaire, 3 avancé (proposition à valider par l'auteur).
Affiché en haut à droite de chaque page, sous le numéro de fiche."""

NAMES = {1: "débutant", 2: "intermédiaire", 3: "avancé"}
COLORS = {1: "#2E9E4F", 2: "#F29D12", 3: "#D63B2F"}

_L1 = ["21", "1", "2", "3", "4", "5", "7", "8", "9", "11", "12", "13", "14", "26", "27", "28", "29", "51", "52", "56", "57", "61", "62", "63",
       "R01", "R02", "K01", "K07", "K08", "K10", "K17", "K18", "K19", "K20", "K21", "K22", "DIY01", "DIY03", "DIY04", "DIY11", "DIY16"]
_L3 = ["43", "K04", "K05", "K06", "DIY12", "DIY13", "DIY17"]

LEVELS = {}
for n in _L1:
    LEVELS[n] = 1
for n in _L3:
    LEVELS[n] = 3


def level(num):
    """Niveau d'une fiche ; par défaut intermédiaire. Les manuels (M) et le livret (L) n'ont pas de niveau."""
    n = str(num)
    if not n or n[0] in "ML":
        return None
    return LEVELS.get(n, 2)
