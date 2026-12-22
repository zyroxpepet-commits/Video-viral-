"""Dunkle Chronik Nr. 07 - Die chinesische Wasserfolter. Writes one SVG per frame (JSON lines)."""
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


T = {}
for key, word, nth in [
    ("tropfen2", "Tropfen", 2), ("stirn", "Stirn", 1), ("wahnsinnig", "wahnsinnig", 1), ("das_ist", "Das", 1), ("chinesische", "chinesische", 1),
    ("wasserfolter", "Wasserfolter", 1), ("italien", "Italien", 1), ("fuenfzehntes", "Fünfzehntes", 1), ("ein_richter", "Ein", 3),
    ("richter", "Richter", 1), ("tropfen_fuer", "Tropfen", 4), ("idee", "Idee", 1), ("sie", "Sie", 1), ("arme", "Arme", 1),
    ("beine", "Beine", 1), ("kopf", "Kopf", 1), ("fixiert", "fixiert", 1), ("ueber", "Über", 1), ("eimer", "Eimer", 1),
    ("tropf1", "Tropf", 1), ("tropf2", "Tropf", 2), ("am", "Am", 1), ("lachst", "Lachst", 1), ("nach1", "Nach", 1), ("stunde", "Stunde", 1),
    ("nach2", "Nach", 2), ("tag", "Tag", 1), ("mal1", "Mal", 1), ("mal2", "Mal", 2), ("weisst", "weißt", 1), ("kommt", "kommt", 1),
    ("du_schlaefst", "Du", 6), ("schlaefst", "schläfst", 1), ("schreist", "schreist", 1), ("stelle", "Stelle", 1), ("brennt", "brennt", 1),
    ("und_warum", "Und", 4), ("chinesisch", "„chinesisch“", 1), ("den", "Den", 2), ("zauberkuenstler", "Zauberkünstler", 1),
    ("harry", "Harry", 1), ("j1912", "1912", 1), ("berlin", "Berlin", 1), ("ein_end", "Ein", 6), ("tropfen_end", "Tropfen", 8)]:
    T[key] = wt(word, nth)

IMPACTS = [(0.02, 0.6), (T["wahnsinnig"], 0.8), (T["wasserfolter"], 0.5), (T["idee"], 0.4), (T["fixiert"], 0.6),
           (T["tropf1"] + 0.05, 0.3), (T["tropf2"] + 0.05, 0.3), (T["kommt"], 0.5), (T["schreist"], 0.8), (T["brennt"], 0.5),
           (T["chinesisch"], 0.5), (T["berlin"], 0.5)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
