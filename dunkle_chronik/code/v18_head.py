"""Dunkle Chronik Nr. 18 - Kielholen. Writes one SVG per frame (JSON lines)."""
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
    ("ziehen0", "ZIEHEN", 0.26), ("schiff0", "SCHIFF", 1.3), ("wasser0", "WASSER", 2.58), ("seil0", "SEIL", 3.62), ("wie", "Wie", 4.34),
    ("kiel", "kielgeholt", 5.3), ("auf", "Auf", 6.66), ("jahr", "1650", 7.89), ("du", "Du", 9.09), ("kapitaen0", "Kapitän", 10.93),
    ("gehorcht", "gehorcht", 11.57), ("fesseln", "fesseln", 12.37), ("haende", "Hände", 13.25), ("seil1", "Seil", 13.81), ("seite0", "Seite", 16.13),
    ("die", "Die", 17.17), ("mannschaft", "Mannschaft", 17.65), ("stossen", "stoßen", 19.16), ("meer", "Meer", 20.2), ("eiskaltes", "Eiskaltes", 20.76),
    ("rumpf", "Rumpf", 23.08), ("muscheln", "Muscheln", 23.64), ("messer", "Messer", 24.92), ("luft", "Luft", 26.28), ("zehn", "Zehn", 26.79),
    ("zwanzig", "Zwanzig", 27.84), ("dreissig", "Dreißig", 28.47), ("herz", "Herz", 30.0), ("auf2", "Auf", 30.39), ("hoch", "hoch", 31.91),
    ("keuchst", "keuchst", 32.48), ("brennt", "brennt", 33.76), ("und_der", "Und", 34.23), ("ruft", "ruft", 35.12), ("noch", "Noch", 35.67),
    ("viele", "Viele", 36.72), ("ertranken", "ertranken", 38.48), ("und_das", "Und", 39.52), ("schlimmste", "Schlimmste", 39.84),
    ("wirklich", "wirklich", 41.1), ("marine", "Marine", 42.3), ("jh", "Jahrhundert", 44.06), ("man", "Man", 44.7), ("kielholen", "Kielholen", 45.91)]:
    T[key] = wn(word, ap)
T["loop"] = WORDS[-1]["e"] + 0.3

IMPACTS = [(T["ziehen0"], 0.5), (T["wasser0"], 0.5), (T["gehorcht"], 0.4), (T["meer"], 0.9), (T["rumpf"], 0.5), (T["muscheln"], 0.4),
           (T["luft"], 0.4), (T["zehn"], 0.3), (T["zwanzig"], 0.4), (T["dreissig"], 0.5), (T["hoch"], 0.5), (T["noch"], 0.8), (T["kielholen"], 0.7), (T["loop"], 0.5)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
