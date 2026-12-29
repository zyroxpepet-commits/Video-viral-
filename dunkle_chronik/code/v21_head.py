"""Dunkle Chronik Nr. 21 - Spiessrutenlaufen. Writes one SVG per frame (JSON lines)."""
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
BADGE = "FOLTER NR. 21"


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
    ("folter", "Folter", 3.7), ("spiess", "SPIESSRUTENLAUFEN", 4.74), ("preussen", "Preußen", 6.67), ("ein", "Ein", 9.56), ("desertiert", "desertiert", 10.8),
    ("gefasst", "gefasst", 12.44), ("zweihundert", "Zweihundert", 13.33), ("kameraden", "Kameraden", 13.85), ("jeder", "Jeder", 16.07), ("rute", "Rute", 16.96),
    ("sie_r", "Sie", 17.78), ("reissen", "reißen", 18.0), ("du_m", "Du", 19.78), ("hindurch", "hindurch", 20.33), ("vor", "Vor", 21.19),
    ("offizier", "Offizier", 22.0), ("rueckwaerts", "rückwärts", 22.52), ("bajonett", "Bajonett", 23.56), ("du_k", "Du", 25.19), ("rennen", "rennen", 25.93),
    ("die_t", "Die", 26.52), ("trommeln", "Trommeln", 26.67), ("damit", "damit", 27.7), ("niemand", "niemand", 28.0), ("zehn1", "Zehnmal", 29.7),
    ("zehn2", "Zehnmal", 30.89), ("viele", "Viele", 32.19), ("ueberlebt", "überlebt", 33.33), ("dieses_end", "Dieses", 34.44), ("trommeln_end", "Trommeln", 37.0)]:
    T[key] = wn(word, ap)
T["loop"] = WORDS[-1]["e"] + 0.3
STRIKES = []
IMPACTS = [(T["spiess"], 0.6), (T["gefasst"], 0.5), (T["reissen"], 0.4), (T["hindurch"], 0.4), (T["bajonett"], 0.4), (T["rennen"], 0.5), (T["ueberlebt"], 0.6)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
