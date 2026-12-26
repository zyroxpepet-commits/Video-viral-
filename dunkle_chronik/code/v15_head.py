"""Dunkle Chronik Nr. 15 - Streckbank. Writes one SVG per frame (JSON lines)."""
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
    ("umdrehung", "Umdrehung", 0.74), ("und0", "UND", 1.78), ("schultern", "SCHULTERN", 2.42), ("heraus", "HERAUS", 3.46), ("wie", "Wie", 4.26),
    ("streckbank", "Streckbank", 6.1), ("nuernberg", "Nürnberg", 7.54), ("jahr", "1590", 8.5), ("man", "Man", 10.0), ("gestohlen", "gestohlen", 11.2),
    ("nein", "Nein", 12.88), ("sie_legen", "Sie", 13.44), ("holzbank", "Holzbank", 14.48), ("haende", "Hände", 15.44), ("fuesse", "Füße", 16.7),
    ("festgebunden", "festgebunden", 18.14), ("am", "Am", 19.25), ("walze", "Walze", 20.3), ("kurbel", "Kurbel", 22.05), ("er", "Er", 22.86),
    ("dreht", "dreht", 23.02), ("arme", "Arme", 24.05), ("beine", "Beine", 25.73), ("muskel", "Muskel", 27.34), ("brennt", "brennt", 27.82),
    ("neben", "Neben", 28.41), ("schreiber", "Schreiber", 29.61), ("wort", "Wort", 32.17), ("und_das", "Und", 32.66), ("schlimmste", "Schlimmste", 33.05),
    ("gestanden", "gestanden", 34.9), ("unschuldig", "unschuldig", 36.41), ("denn", "Denn", 37.45), ("gestand", "gestand", 38.26), ("fuer", "für", 38.98),
    ("es_end", "es", 39.77)]:
    T[key] = wn(word, ap)

IMPACTS = [(T["und0"], 0.4), (T["heraus"], 0.8), (T["jahr"], 0.4), (T["gestohlen"], 0.4), (T["festgebunden"], 0.4), (T["dreht"], 0.8),
           (T["brennt"], 0.5), (T["unschuldig"], 0.5)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
