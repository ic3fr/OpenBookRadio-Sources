# -*- coding: utf-8 -*-
"""Capture le contenu (tableaux, textes) d'un module d'histoire sans fabriquer les flowables."""
import importlib


def capture(modname, func="story"):
    mod = importlib.import_module(modname)
    rec = {
        "H": lambda t: [("H", t)],
        "Tab": lambda rows, fr=None, **k: ("T", rows, fr),
        "Note": lambda t, x: ("N", t, x),
        "P": lambda t, s=None: ("P", t, s),
        "Sp": lambda h=4: ("S", h),
        "Bul": lambda items: [("B", items)],
        "Code": lambda t: ("C", t),
        "Img": lambda *a, **k: ("I", a, k),
        "Fiche": lambda *a, **k: [("F", a)],
    }
    saved = {k: getattr(mod, k) for k in rec if hasattr(mod, k)}
    for k, v in rec.items():
        if hasattr(mod, k):
            setattr(mod, k, v)
    try:
        items = getattr(mod, func)()
    finally:
        for k, v in saved.items():
            setattr(mod, k, v)
    flat = []
    for it in items:
        if isinstance(it, list):
            flat += it
        else:
            flat.append(it)
    return flat


def sections(items):
    """Découpe en {titre H: [items]} (le premier bloc a pour clé '')."""
    out = {"": []}
    cur = ""
    for it in items:
        if isinstance(it, tuple) and it[0] == "H":
            cur = it[1]
            out[cur] = []
        else:
            out[cur].append(it)
    return out
