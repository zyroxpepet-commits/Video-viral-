"""Dunkle Chronik Nr. 09 - Lebendig begraben. Writes one SVG per frame (JSON lines)."""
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
    ("begraben", "begraben", 2.26), ("du_bist", "Du", 3.2), ("priesterin", "Priesterin", 3.7), ("rom", "Rom", 4.66), ("man_wirft", "Man", 5.06),
    ("schwur", "Schwur", 6.58), ("gebrochen", "gebrochen", 6.98), ("die_strafe", "Die", 7.78), ("strafe", "Strafe", 8.02), ("toeten", "Töten", 8.66),
    ("also", "also", 10.1), ("verschwinden", "verschwinden", 10.9), ("sie_fuehren", "Sie", 11.54), ("kammer", "Kammer", 12.98), ("erde0", "Erde", 13.62),
    ("bett", "Bett", 14.26), ("lampe0", "Lampe", 14.97), ("brot0", "Brot", 16.18), ("wasser0", "Wasser", 17.21), ("dann1", "Dann", 17.61),
    ("leiter", "Leiter", 18.09), ("hochgezogen", "hochgezogen", 18.5), ("ueber", "Über", 19.21), ("stein", "Stein", 20.34), ("oeffnung", "Öffnung", 20.89),
    ("erde1", "Erde", 21.77), ("schaufeln", "Schaufeln", 22.89), ("leiser", "leiser", 23.86), ("und_dann", "Und", 24.5), ("stille", "Stille", 25.05),
    ("die_lampe", "Die", 25.7), ("flackert", "flackert", 26.25), ("luft", "Luft", 26.89), ("schwer", "schwer", 27.45), ("atemzug", "Atemzug", 28.34),
    ("brennt", "brennt", 29.05), ("schreist", "schreist", 29.86), ("haemmerst", "hämmerst", 30.73), ("wand", "Wand", 31.61), ("niemand", "Niemand", 32.17),
    ("das_brot", "Das", 33.3), ("weg", "weg", 34.09), ("wasser1", "Wasser", 34.53), ("die_flamme", "Die", 35.41), ("flamme", "Flamme", 35.57),
    ("aus", "aus", 36.53), ("nach", "Nach", 37.01), ("berichten", "Berichten", 37.65), ("essen", "Essen", 39.25), ("getoetet", "getötet", 41.89),
    ("fuer1", "Für", 42.45), ("gerechtigkeit", "Gerechtigkeit", 43.33), ("fuer2", "Für", 44.29), ("grab", "Grab", 45.41), ("atmest", "atmest", 46.45)]:
    T[key] = wn(word, ap)

IMPACTS = [(0.02, 0.5), (T["begraben"], 0.6), (T["gebrochen"], 0.6), (T["toeten"], 0.4), (T["kammer"], 0.3), (T["stein"] + 0.5, 0.6),
           (T["erde1"], 0.4), (T["brennt"], 0.4), (T["schreist"], 0.6), (T["wand"], 0.5), (T["aus"], 0.5), (T["gerechtigkeit"], 0.4), (T["grab"], 0.5)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
