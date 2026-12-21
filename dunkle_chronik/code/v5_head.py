"""Dunkle Chronik Nr. 05 - Der eherne Stier. Writes one SVG per frame (JSON lines)."""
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
    ("und_genau", "Und", 1), ("gebaut", "gebaut", 1), ("das_ist", "Das", 1), ("eherne", "eherne", 1), ("sizilien", "Sizilien", 1),
    ("sechstes", "Sechstes", 1), ("tyrann", "Tyrann", 1), ("phalaris", "Phalaris", 1), ("hinrichtung", "Hinrichtung", 1), ("vergisst", "vergisst", 1),
    ("also", "Also", 1), ("perilaos", "Perilaos", 1), ("stier3", "Stier", 3), ("bronze", "Bronze", 1), ("innen", "Innen", 1), ("tuer", "Tür", 1),
    ("sie_oeffnen", "Sie", 1), ("stossen", "stoßen", 1), ("und_dann", "Und", 2), ("ab", "ab", 1), ("darunter", "Darunter", 1), ("feuer", "Feuer", 1),
    ("warm", "warm", 1), ("heiss", "heiß", 1), ("gluehend", "glühend", 1), ("du_schreist", "Du", 1), ("haemmerst", "hämmerst", 1),
    ("doch", "Doch", 1), ("roehren", "Röhren", 1), ("verwandeln", "verwandeln", 1), ("schrei", "Schrei", 1), ("bruellen", "Brüllen", 1),
    ("zuschauer", "Zuschauer", 1), ("musik", "Musik", 1), ("erfinder", "Erfinder", 1), ("phalaris2", "Phalaris", 2), ("ersten", "Ersten", 1),
    ("denn", "Denn", 1), ("stier_end", "Stier", 4)]:
    T[key] = wt(word, nth)

IMPACTS = [(0.02, 0.9), (T["eherne"], 0.5), (T["hinrichtung"], 0.4), (T["bronze"], 0.4), (T["ab"], 0.9), (T["feuer"], 0.6),
           (T["gluehend"], 0.7), (T["haemmerst"], 0.6), (T["bruellen"], 0.8), (T["ersten"], 0.6)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
