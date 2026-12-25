"""Dunkle Chronik Nr. 13 - Vierteilung. Writes one SVG per frame (JSON lines)."""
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
    ("vier1", "Vier", 1.3), ("seile", "Seile", 1.62), ("und0", "UND", 2.34), ("mitte", "MITTE", 3.46), ("wie", "Wie", 4.02), ("gevierteilt", "gevierteilt", 5.25),
    ("paris", "Paris", 6.9), ("jahr", "1757", 7.7), ("du_hast", "Du", 9.44), ("koenig", "König", 10.64), ("toeten", "töten", 11.2),
    ("sie_binden", "Sie", 11.68), ("arm", "Arm", 13.6), ("bein", "Bein", 14.88), ("jedes", "Jedes", 15.44), ("pferd", "Pferd", 16.96),
    ("norden", "Norden", 17.6), ("sueden", "Süden", 18.16), ("osten", "Osten", 18.64), ("westen", "Westen", 19.12), ("dann", "Dann", 19.52), ("peitsche", "Peitsche", 20.32),
    ("die_pferde", "Die", 21.04), ("ziehen0", "ziehen", 21.76), ("arme", "Arme", 23.68), ("beine", "Beine", 24.64), ("gestreckt", "gestreckt", 25.76),
    ("menge", "Menge", 26.7), ("schreit", "schreit", 27.09), ("ziehen1", "ziehen", 28.38), ("weiter0", "weiter", 28.77), ("weiter1", "weiter", 29.57),
    ("und_das", "Und", 30.14), ("schlimmste", "Schlimmste", 30.54), ("damiens", "Damiens", 32.85), ("zogen", "zogen", 34.22), ("stunde", "Stunde", 35.26),
    ("schafften", "schafften", 36.3), ("nicht", "nicht", 37.41), ("sie_holten", "Sie", 37.81), ("frische", "frische", 38.38), ("und_w", "Und", 39.41), ("wieder", "wieder", 39.66)]:
    T[key] = wn(word, ap)

IMPACTS = [(0.02, 0.7), (T["seile"], 0.4), (T["mitte"], 0.8), (T["jahr"], 0.4), (T["toeten"], 0.5), (T["arm"], 0.3), (T["bein"], 0.3),
           (T["peitsche"], 0.5), (T["ziehen0"], 0.7), (T["gestreckt"], 0.6), (T["damiens"], 0.4), (T["nicht"], 0.6)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
