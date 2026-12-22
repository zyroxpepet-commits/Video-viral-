"""Dunkle Chronik Nr. 08 - Die Rattenfolter. Writes one SVG per frame (JSON lines)."""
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
    return min(c, key=lambda w: abs(w["t"] - approx))["t"]


T = {}
for key, word, ap in [
    ("eimer0", "Eimer", 0.3), ("bauch0", "Bauch", 1.6), ("ratte0", "Ratte", 3.4), ("was", "Was", 4.2), ("erhitzt", "erhitzt", 5.9),
    ("das_ist", "Das", 6.7), ("rattenfolter", "Rattenfolter", 7.3), ("holland", "Holland", 8.4), ("sechzehntes", "Sechzehntes", 9.1),
    ("sie_binden", "Sie", 10.3), ("tisch", "Tisch", 11.5), ("fest", "Fest", 12.1), ("ruehren", "rühren", 13.4), ("dann", "Dann", 14.0),
    ("stuelpen", "stülpen", 14.2), ("bauch1", "Bauch", 15.7), ("du_spuerst", "Du", 16.2), ("krallen", "Krallen", 17.7), ("haut", "Haut", 18.9),
    ("jetzt", "Jetzt", 19.3), ("kohlen", "Kohlen", 20.6), ("metall0", "Metall", 22.0), ("heiss", "heiß", 22.6), ("heisser1", "Heißer", 23.1),
    ("immer", "Immer", 23.75), ("die_ratte", "Die", 24.6), ("panik", "Panik", 25.7), ("ausweg", "Ausweg", 26.8), ("nach_oben", "Nach", 27.3),
    ("feuer", "Feuer", 28.1), ("zur", "Zur", 28.6), ("metall1", "Metall", 29.3), ("es_gibt", "Es", 30.1), ("unten", "unten", 31.8),
    ("durch", "Durch", 32.4), ("und_sie", "Und", 33.7), ("graben", "graben", 35.1), ("schreist", "schreist", 35.9), ("aber", "Aber", 36.7),
    ("schlimmste", "Schlimmste", 38.3), ("legende", "Legende", 39.7), ("gouverneur", "Gouverneur", 40.4), ("sonoy", "Sonoy", 41.5),
    ("wirklich", "wirklich", 42.5), ("j1570", "1570", 43.4), ("und_george", "Und", 44.7), ("orwell", "Orwell", 45.2), ("albtraum", "Albtraum", 46.9),
    ("buch", "Buch", 48.0), ("j1984", "1984", 48.35), ("ein_end", "Ein", 49.95), ("ratte_end", "Ratte", 51.1), ("und_nur", "Und", 51.6), ("draussen", "draußen", 53.1)]:
    T[key] = wn(word, ap)

IMPACTS = [(0.02, 0.6), (T["ratte0"], 0.5), (T["erhitzt"], 0.6), (T["rattenfolter"], 0.5), (T["fest"], 0.6), (T["bauch1"], 0.4),
           (T["kohlen"], 0.4), (T["immer"], 0.5), (T["panik"], 0.5), (T["durch"], 0.8), (T["graben"], 0.7), (T["schreist"], 0.8),
           (T["legende"], 0.6), (T["j1570"], 0.5), (T["j1984"], 0.6)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
