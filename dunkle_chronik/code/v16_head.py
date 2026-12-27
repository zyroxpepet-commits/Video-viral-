"""Dunkle Chronik Nr. 16 - Säcken. Writes one SVG per frame (JSON lines)."""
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
    ("sack0", "Sack", 0.9), ("schlange0", "Schlange", 1.94), ("und0", "UND", 2.74), ("sinkt", "SINKT", 3.46), ("wasser0", "WASSER", 4.1),
    ("wie", "Wie", 4.74), ("gesaeckt", "gesäckt", 6.26), ("deutschland", "Deutschland", 7.62), ("jahr", "1700", 8.66), ("du_hast", "Du", 9.78),
    ("vater", "Vater", 10.98), ("getoetet", "getötet", 11.46), ("strafe", "Strafe", 13.44), ("sie_stecken", "Sie", 14.15), ("ledersack0", "Ledersack", 15.28),
    ("tiere", "Tiere", 17.04), ("hund0", "Hund", 17.84), ("hahn0", "Hahn", 18.71), ("schlange1", "Schlange", 19.68), ("der_sack", "Der", 20.39),
    ("zugenaeht", "zugenäht", 21.04), ("dunkel", "dunkel", 22.48), ("luft", "Luft", 23.36), ("sie_tragen", "Sie", 23.91), ("fluss0", "Fluss", 24.88),
    ("hinein", "hinein", 26.16), ("das_wasser", "Das", 26.55), ("hund1", "Hund", 28.07), ("hahn1", "Hahn", 29.11), ("schlange2", "Schlange", 30.88),
    ("bein", "Bein", 32.16), ("trittst", "trittst", 33.03), ("schreist", "schreist", 33.84), ("niemand0", "niemand", 34.85), ("nach", "Nach", 36.05),
    ("still", "still", 37.73), ("am", "Am", 38.69), ("fischer", "Fischer", 39.89), ("niemand1", "Niemand", 42.29), ("ueberlebt", "überlebt", 43.25),
    ("und_das", "Und", 43.89), ("schlimmste", "Schlimmste", 44.21), ("wirklich", "wirklich", 46.93), ("jh", "Jahrhundert", 48.53), ("man", "Man", 49.25),
    ("saecken", "Säcken", 50.53)]:
    T[key] = wn(word, ap)

IMPACTS = [(T["schlange0"], 0.4), (T["sinkt"], 0.6), (T["getoetet"], 0.5), (T["schlange1"], 0.4), (T["zugenaeht"], 0.3), (T["hinein"], 0.8),
           (T["bein"], 0.4), (T["ueberlebt"], 0.4), (T["saecken"], 0.7)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
