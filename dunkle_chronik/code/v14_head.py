"""Dunkle Chronik Nr. 14 - Wasserprobe. Writes one SVG per frame (JSON lines)."""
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
BADGE = "FOLTER NR. 04"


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
    c = [w for w in WORDS if norm_w(w["w"]).strip("–„“") == word.lower()]
    assert c, word
    return min(c, key=lambda w: abs(w["t"] - approx))["t"]


T = {}
for key, word, ap in [
    ("schwimmst0", "schwimmst", 0.42), ("hexe0", "Hexe", 1.86), ("wenn1", "WENN", 3.7), ("sinkst0", "SINKST", 4.34), ("stirbst", "STIRBST", 5.06),
    ("wie", "Wie", 6.1), ("wasser0", "Wasser", 8.58), ("deutschland", "Deutschland", 10.1), ("jahr", "1630", 10.9), ("nachbarin", "Nachbarin", 12.58),
    ("zeigt", "zeigt", 13.22), ("hexe2", "Hexe", 13.97), ("sie_fesseln", "Sie", 14.93), ("rechte", "rechte", 16.29), ("fuss0", "Fuß", 17.81),
    ("linke", "linke", 18.53), ("fuss1", "Fuß", 20.05), ("seil", "Seil", 20.93), ("bauch", "Bauch", 21.81), ("dann", "Dann", 22.29), ("fluss", "Fluss", 23.1),
    ("und_sie", "Und", 23.58), ("hinein", "hinein", 24.62), ("eiskaltes", "Eiskaltes", 25.18), ("schwimmen", "schwimmen", 27.5), ("atmen", "atmen", 28.7),
    ("am", "Am", 29.25), ("dorf", "Dorf", 30.85), ("warten", "warten", 31.89), ("sinkst1", "sinkst", 32.85), ("und_das", "Und", 33.49),
    ("schlimmste", "Schlimmste", 33.89), ("sinkst2", "Sinkst", 34.61), ("unschuldig", "unschuldig", 35.81), ("aber", "aber", 36.69),
    ("ertrunken", "ertrunken", 37.57), ("schwimmst2", "Schwimmst", 38.37), ("verbrannt", "verbrannt", 39.73), ("denn", "Denn", 40.45),
    ("regel", "Regel", 40.77), ("einfach", "einfach", 41.41)]:
    T[key] = wn(word, ap)

IMPACTS = [(T["hexe0"], 0.3), (T["sinkst0"], 0.5), (T["stirbst"], 0.8), (T["jahr"], 0.4), (T["hexe2"], 0.6), (T["fuss0"], 0.3), (T["fuss1"], 0.3),
           (T["hinein"], 0.8), (T["eiskaltes"], 0.5), (T["atmen"], 0.4), (T["unschuldig"], 0.4), (T["verbrannt"], 0.7)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
