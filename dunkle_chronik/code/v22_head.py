"""Dunkle Chronik Nr. 22 - Schwedentrunk. Writes one SVG per frame (JSON lines)."""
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
BADGE = "FOLTER NR. 22"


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
    ("jauche", "Jauche", 3.77), ("schweden", "SCHWEDENTRUNK", 5.06), ("dreissig", "Dreißigjähriger", 6.72), ("soldaten", "Soldaten", 8.68), ("geld", "Geld", 11.47),
    ("werfen0", "Sie", 12.23), ("werfen", "werfen", 12.38), ("haelt", "hält", 14.42), ("dann", "Dann", 16.1), ("giessen", "gießen", 16.45),
    ("eimer", "Eimer", 17.51), ("dein_b", "Dein", 19.17), ("bauch", "Bauch", 19.47), ("wuergst", "würgst", 21.21), ("keine", "keine", 22.57),
    ("sag", "Sag", 23.62), ("oder", "oder", 25.51), ("weiter", "weiter", 26.34), ("sie_end", "Sie", 27.25), ("wieder", "wieder", 30.53)]:
    T[key] = wn(word, ap)
T["loop"] = WORDS[-1]["e"] + 0.3
STRIKES = []
IMPACTS = [(T["schweden"], 0.6), (T["geld"], 0.4), (T["werfen"] + 0.65, 0.6), (T["giessen"], 0.3), (T["keine"], 0.5), (T["weiter"], 0.4)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
