"""Dunkle Chronik Nr. 19 - Spanischer Stiefel. Writes one SVG per frame (JSON lines)."""
import os
os.environ.setdefault('DC_STYLE', 'xray')
import json, math, sys, random
from lib import *
from xr2 import *

FPS = 30
W, H = 1080, 1920
WORDS = json.load(open(sys.argv[1]))
DUR = round(WORDS[-1]["e"] + 0.7, 2)
OUT = sys.argv[2]
BADGE = "FOLTER NR. 19"


def norm_w(s):
    return s.strip(",.!?:…").lower()


def wt(word, nth=1):
    n = 0
    for w in WORDS:
        if norm_w(w["w"]) == word.lower():
            n += 1
            if n == nth:
                return w["t"]
    raise KeyError(word)


def we(word, nth=1):
    n = 0
    for w in WORDS:
        if norm_w(w["w"]) == word.lower():
            n += 1
            if n == nth:
                return w["e"]
    raise KeyError(word)


def wn(word, approx):
    """occurrence of word nearest to approx time"""
    c = [w for w in WORDS if norm_w(w["w"]).strip("–„“").strip(",.!?:…") == word.lower()]
    assert c, word
    return min(c, key=lambda w: abs(w["t"] - approx))["t"]


T = {}
for key, word, ap in [
    ("legen", "legen", 0.38), ("eisen0", "Eisen", 1.43), ("schlagen", "schlagen", 2.57), ("keile", "Keile", 3.02), ("hinein", "hinein", 3.4),
    ("knochen0", "Knochen", 4.45), ("bricht", "BRICHT", 4.9), ("wie", "Wie", 5.89), ("spanischen", "Spanischen", 7.55), ("deutschland", "Deutschland", 10.04),
    ("jahr", "1600", 11.32), ("man", "Man", 12.83), ("hexe", "Hexe", 13.74), ("sie_binden", "Sie", 14.72), ("stuhl", "Stuhl", 15.77),
    ("eisenplatten", "Eisenplatten", 17.89), ("dann1", "Dann", 19.17), ("schrauben", "Schrauben", 20.15), ("die", "Die", 21.43), ("richter", "Richter", 21.66),
    ("gestehe", "Gestehe", 23.62), ("du_schw", "Du", 24.98), ("schweigst", "schweigst", 25.13), ("der_h", "Der", 26.19), ("hammer", "Hammer", 27.32),
    ("erste", "erste", 28.23), ("keil1", "Keil", 28.68), ("fleisch", "Fleisch", 30.87), ("zweite", "zweite", 31.85), ("keil2", "Keil", 32.3),
    ("knacken", "knacken", 33.66), ("dritte", "dritte", 34.64), ("taub", "taub", 36.45), ("schreien", "schreien", 37.66), ("luft", "Luft", 39.25),
    ("dann3", "Dann", 40.15), ("alles", "alles", 41.36), ("das", "Das", 43.77), ("schlimmste", "Schlimmste", 44.0), ("gesetz", "Gesetz", 46.26),
    ("jahr2", "1776", 47.4), ("sie_end", "Sie", 49.74), ("hammer_end", "Hammer", 52.3), ("wieder", "wieder", 53.13)]:
    T[key] = wn(word, ap)
T["loop"] = WORDS[-1]["e"] + 0.3
HOOK_STR = [0.45, 1.3, T["schlagen"] + 0.05, T["keile"] + 0.05, T["hinein"] + 0.15, T["bricht"]]
STRIKES = HOOK_STR + [T["keil1"], T["keil2"], T["knacken"], T["dritte"], T["dritte"] + 0.55]
END_STR = [T["sie_end"] + s for s in HOOK_STR if T["sie_end"] + s < WORDS[-1]["e"] + 0.7]
IMPACTS = [(s, 0.6) for s in STRIKES + END_STR] + [(T["hexe"], 0.4), (T["gestehe"], 0.5), (T["alles"], 0.5)]
json.dump({"T": T, "impacts": IMPACTS, "strikes": STRIKES, "end_strikes": END_STR, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
