"""Dunkle Chronik Nr. 25 - Dracula. Writes one SVG per frame (JSON lines)."""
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
BADGE = "FOLTER NR. 25"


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
    ("dieser", "dieser", 2.6), ("mittag", "Mittag", 4.53), ("das", "Das", 5.12), ("walachei", "Walachei", 7.04), ("ein", "Ein", 9.34),
    ("zehnmal", "Zehnmal", 12.41), ("doch", "Doch", 14.5), ("wald", "Wald", 16.73), ("einen", "Einen", 17.12), ("auf", "Auf", 18.77),
    ("kilometer", "Kilometer", 20.84), ("die", "Die", 22.66), ("pferde", "Pferde", 24.16), ("sultan", "Sultan", 25.46), ("dracula2", "Dracula", 26.61),
    ("und_sein", "Und", 28.99), ("vampir", "Vampir", 31.63), ("und_du", "Und", 32.29), ("eins", "Eins", 32.84), ("zwei", "Zwei", 34.48), ("schreib", "Schreib", 35.92)]:
    T[key] = wn(word, ap)
T["loop"] = WORDS[-1]["e"] + 0.3
STRIKES = []
IMPACTS = [(T["mittag"], 0.4), (T["zehnmal"], 0.4), (T["einen"], 0.5), (T["kilometer"], 0.5), (T["vampir"], 0.6)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
