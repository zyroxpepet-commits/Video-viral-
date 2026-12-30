"""Dunkle Chronik Nr. 23 - Kaefige von Muenster. Writes one SVG per frame (JSON lines)."""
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
BADGE = "FOLTER NR. 23"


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
    ("kirchturm", "KIRCHTURM", 3.7), ("muenster", "Münster", 4.96), ("bischof", "Bischof", 8.96), ("auf", "Auf", 10.3), ("zangen", "Zangen", 12.8),
    ("ganze", "ganze", 13.78), ("dann", "Dann", 15.56), ("koerper", "Körper", 16.67), ("ziehen", "ziehen", 18.52), ("dort", "Dort", 20.48),
    ("jahrelang", "Jahrelang", 21.78), ("kraehen", "Krähen", 23.11), ("und_das", "Und", 24.37), ("schlimmste", "Schlimmste", 24.7), ("kaefige", "Käfige", 25.7),
    ("heute", "heute", 27.19), ("sie_end", "Sie", 28.07), ("wieder", "wieder", 31.41)]:
    T[key] = wn(word, ap)
T["loop"] = WORDS[-1]["e"] + 0.3
STRIKES = []
IMPACTS = [(T["kirchturm"], 0.6), (T["zangen"], 0.5), (T["ziehen"], 0.3), (T["heute"], 0.7)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
