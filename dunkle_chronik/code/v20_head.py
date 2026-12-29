"""Dunkle Chronik Nr. 20 - Hexenverbrennung. Writes one SVG per frame (JSON lines)."""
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
BADGE = "FOLTER NR. 20"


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
    ("zuenden", "zünden", 2.49), ("wie", "Wie", 5.36), ("hexe0", "Hexe", 7.17), ("deutschland", "Deutschland", 9.51), ("nachbarin", "Nachbarin", 12.98),
    ("kuh", "Kuh", 16.15), ("foltern", "foltern", 17.28), ("gestehst", "gestehst", 18.49), ("urteil", "Urteil", 20.38), ("scheiter", "Scheiterhaufen", 21.59),
    ("das_ganze", "Das", 22.94), ("dorf", "Dorf", 23.62), ("brenn", "Brenn", 25.74), ("der_henker", "Der", 27.62), ("haelt", "hält", 28.23),
    ("fackel", "Fackel", 28.6), ("rauch", "Rauch", 30.11), ("du_h", "Du", 31.62), ("hustest", "hustest", 31.85), ("augen", "Augen", 33.06),
    ("hitze", "Hitze", 34.57), ("die_fl", "Die", 36.0), ("flammen", "Flammen", 36.23), ("schreist", "schreist", 38.42), ("jubelt", "jubelt", 40.45),
    ("das", "Das", 41.51), ("schlimmste", "Schlimmste", 41.7), ("allein", "Allein", 42.64), ("menschen", "Menschen", 45.96), ("keiner", "keiner", 47.17),
    ("sie_end", "Sie", 49.74), ("feuer_end", "Feuer", 52.3)]:
    T[key] = wn(word, ap)
T["loop"] = WORDS[-1]["e"] + 0.3
STRIKES = []
IMPACTS = [(T["zuenden"], 0.6), (T["kuh"], 0.3), (T["gestehst"], 0.5), (T["scheiter"], 0.7), (T["brenn"], 0.5), (T["haelt"], 0.5), (T["flammen"], 0.7), (T["jubelt"], 0.4), (T["keiner"], 0.6)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
