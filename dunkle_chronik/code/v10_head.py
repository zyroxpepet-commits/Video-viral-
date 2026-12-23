"""Dunkle Chronik Nr. 10 - Unter dem Schiff. Writes one SVG per frame (JSON lines)."""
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
    ("meer0", "Meer", 1.14), ("unter0", "UNTER", 2.5), ("hindurch0", "hindurch", 3.22), ("wie", "Wie", 3.86), ("hindurchgezogen", "hindurchgezogen", 5.94),
    ("hollaendische", "Holländische", 7.14), ("siebzehntes", "Siebzehntes", 8.45), ("du_hast", "Du", 9.78), ("offizier", "Offizier", 10.42),
    ("widersprochen", "widersprochen", 10.9), ("sie_fesseln", "Sie", 11.62), ("haende", "Hände", 12.66), ("links", "links", 13.7), ("rechts", "rechts", 14.82),
    ("unter1", "Unter", 15.38), ("dann0", "Dann", 16.82), ("stoss", "Stoß", 17.52), ("eiskaltes", "Eiskaltes", 18.25), ("schwarz", "schwarz", 19.93),
    ("das_seil", "Das", 20.48), ("tiefer0", "Tiefer", 22.48), ("tiefer1", "tiefer", 23.68), ("ueber", "Über", 24.41), ("schiffsboden", "Schiffsboden", 25.36),
    ("muscheln", "Muscheln", 26.96), ("scharf", "Scharf", 27.68), ("messer", "Messer", 28.32), ("du_haeltst", "Du", 28.89), ("zehn", "Zehn", 30.09),
    ("zwanzig", "Zwanzig", 31.1), ("dreissig", "Dreißig", 31.91), ("deine", "Deine", 32.55), ("brennt", "brennt", 33.2), ("schreien", "schreien", 34.23),
    ("wasser1", "Wasser", 35.59), ("dann1", "Dann", 36.31), ("reisst", "reißt", 36.55), ("oben", "oben", 38.63), ("hustest", "hustest", 39.59),
    ("lebst", "lebst", 40.58), ("noch0", "noch", 41.22), ("und_dann", "Und", 41.7), ("befehl", "Befehl", 42.74), ("noch1", "Noch", 43.38),
    ("schlimmste", "Schlimmste", 44.5), ("regeln", "Regeln", 46.66), ("dreihundert", "dreihundert", 48.74), ("lang", "lang", 49.7),
    ("sie_end", "Sie", 50.1), ("meer_end", "Meer", 51.22), ("seil_end", "Seil", 52.02), ("spannt", "spannt", 52.5)]:
    T[key] = wn(word, ap)

IMPACTS = [(0.02, 0.6), (T["unter0"], 0.6), (T["widersprochen"], 0.5), (T["stoss"], 0.8), (T["schwarz"], 0.4), (T["muscheln"], 0.4),
           (T["brennt"], 0.5), (T["oben"], 0.8), (T["noch1"], 0.9), (T["dreihundert"], 0.5), (T["meer_end"], 0.6)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
