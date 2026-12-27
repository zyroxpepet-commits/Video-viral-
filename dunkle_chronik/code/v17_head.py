"""Dunkle Chronik Nr. 17 - Bäckerschupfen. Writes one SVG per frame (JSON lines)."""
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
    ("dein0", "Dein", 0.08), ("klein", "klein", 1.07), ("jetzt", "JETZT", 1.9), ("eiskalte", "EISKALTE", 3.12), ("wasser0", "WASSER", 3.73),
    ("wie", "Wie", 4.72), ("baecker0", "Bäcker", 6.7), ("getauft", "getauft", 7.12), ("sued", "Süddeutschland", 8.69), ("jahr", "1600", 10.06),
    ("du", "Du", 11.41), ("brot1", "Brot", 12.84), ("wenig", "wenig", 13.68), ("stadtwache", "Stadtwache", 14.55), ("backstube", "Backstube", 15.77),
    ("der", "Der", 16.69), ("markt", "Markt", 17.37), ("sperren", "sperren", 18.74), ("eisenkorb", "Eisenkorb", 19.66), ("holzarm", "Holzarm", 21.9),
    ("fluss", "Fluss", 23.62), ("dann", "Dann", 24.3), ("los", "los", 24.99), ("eiskaltes", "Eiskaltes", 25.68), ("schluckst", "schluckst", 27.09),
    ("strampelst", "strampelst", 27.89), ("luft", "Luft", 29.64), ("ziehen", "ziehen", 30.48), ("hoch", "hoch", 30.93), ("menge", "Menge", 31.7),
    ("lacht", "lacht", 32.08), ("und_dann", "dann", 33.0), ("runter", "runter", 33.9), ("einmal", "Einmal", 34.67), ("zweimal", "Zweimal", 35.56),
    ("dreimal", "Dreimal", 36.39), ("am", "Am", 37.33), ("zitternd", "zitternd", 38.55), ("korb", "Korb", 39.24), ("nass", "Nass", 39.92),
    ("gedemuetigt", "Gedemütigt", 40.61), ("lebendig", "lebendig", 42.06), ("und_das", "Und", 42.97), ("schlimmste", "Schlimmste", 43.28),
    ("wirklich", "wirklich", 44.76), ("staedten", "Städten", 46.4), ("man", "Man", 47.16), ("schupfen", "Bäckerschupfen", 48.69)]:
    T[key] = wn(word, ap)
T["loop"] = WORDS[-1]["e"] + 0.3

IMPACTS = [(T["jetzt"], 0.6), (T["wasser0"], 0.5), (T["wenig"], 0.4), (T["stadtwache"], 0.4), (T["los"] + 0.35, 0.9), (T["luft"], 0.4),
           (T["runter"] + 0.15, 0.6), (T["einmal"], 0.5), (T["zweimal"], 0.5), (T["dreimal"], 0.6), (T["schupfen"], 0.7), (T["loop"], 0.5)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
