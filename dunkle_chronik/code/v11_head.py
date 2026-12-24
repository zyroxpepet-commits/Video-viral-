"""Dunkle Chronik Nr. 11 - Skaphismus. Writes one SVG per frame (JSON lines)."""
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
    ("zwei", "zwei", 0.98), ("booten", "Booten", 1.14), ("honig0", "Honig", 2.66), ("bis", "BIS", 3.22), ("insekten0", "INSEKTEN", 3.54), ("kommen", "KOMMEN", 4.02),
    ("wie", "Wie", 4.66), ("lebendigem", "lebendigem", 5.94), ("verfaulen", "verfaulen", 7.17),
    ("persien", "Persien", 7.97), ("vierhundert", "Vierhundert", 8.61), ("du_hast", "Du", 10.05), ("bruder", "Bruder", 10.53), ("koenigs", "Königs", 10.93), ("getoetet", "getötet", 11.33),
    ("sie_legen", "Sie", 11.81), ("boot1", "Boot", 12.61), ("zweites", "zweites", 13.09), ("drauf", "drauf", 14.1), ("kopf", "Kopf", 14.93), ("haende", "Hände", 15.57),
    ("fuesse", "Füße", 16.37), ("heraus", "heraus", 17.01),
    ("dann_zw", "Dann", 17.41), ("trinken", "trinken", 18.37), ("milch", "Milch", 18.85), ("honig1", "Honig", 19.33), ("immer0", "Immer", 19.89), ("immer1", "Immer", 20.38),
    ("schlecht", "schlecht", 21.58), ("sie_best", "Sie", 22.14), ("gesicht", "Gesicht", 23.02), ("honig2", "Honig", 23.42), ("lassen", "lassen", 24.06), ("sonne", "Sonne", 24.7),
    ("zuerst", "Zuerst", 25.34), ("fliege", "Fliege", 26.14), ("zehn", "zehn", 26.78), ("hundert", "hundert", 27.3), ("dann_w", "DANN", 27.82), ("wespen", "WESPEN", 28.22),
    ("du_kannst", "Du", 28.78), ("verjagen", "verjagen", 29.42), ("du_kannst2", "Du", 30.07), ("bewegen", "bewegen", 30.87),
    ("im_boot", "Im", 31.35), ("dreck", "Dreck", 32.71), ("faulen0", "faulen", 33.75), ("dann_f", "Dann", 34.15), ("dein", "DEIN", 34.63), ("faulen1", "faulen", 35.35),
    ("waehrend", "während", 35.83), ("lebst", "lebst", 36.39),
    ("jeden", "Jeden", 36.95), ("morgen0", "Morgen", 37.19), ("fuettern", "füttern", 38.39), ("nicht", "Nicht", 39.35), ("retten", "retten", 39.91), ("sondern", "sondern", 40.31),
    ("stirbst", "stirbst", 41.51), ("ein_tag", "Ein", 42.07), ("fuenf", "Fünf", 42.59), ("zehn_t", "Zehn", 43.47),
    ("nach", "Nach", 44.11), ("plutarch", "Plutarch", 44.27), ("mithridates", "Mithridates", 45.71), ("siebzehn", "siebzehn", 46.75), ("durch", "durch", 47.55),
    ("am", "Am", 47.87), ("siebzehnten", "siebzehnten", 48.03), ("endlich", "endlich", 49.23), ("atmen", "atmen", 49.87),
    ("als", "Als", 50.35), ("abnahmen", "abnahmen", 51.31), ("insekten1", "Insekten", 52.19), ("uebernommen", "übernommen", 53.15),
    ("und_am", "Und", 53.63), ("morgen1", "Morgen", 54.27), ("naechsten", "Nächsten", 55.31), ("und_w", "Und", 55.79), ("heisst", "heißt", 56.19)]:
    T[key] = wn(word, ap)
T["drauf"] = max(T["drauf"], T["zweites"] + 0.6)

IMPACTS = [(0.02, 0.6), (T["booten"], 0.4), (T["bis"], 0.7), (T["getoetet"], 0.5), (T["zweites"] + 0.6, 0.6), (T["schlecht"], 0.3),
           (T["wespen"], 0.8), (T["dein"], 0.6), (T["lebst"], 0.5), (T["siebzehn"], 0.5), (T["atmen"], 0.5), (T["abnahmen"], 0.7)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
