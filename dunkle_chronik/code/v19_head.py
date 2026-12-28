"""Dunkle Chronik Nr. 19 - Spanischer Stiefel. Writes one SVG per frame (JSON lines)."""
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
BADGE = "FOLTER NR. 19"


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
    c = [w for w in WORDS if norm_w(w["w"]).strip("–„“").strip(",.!?:…") == word.lower()]
    assert c, word
    return min(c, key=lambda w: abs(w["t"] - approx))["t"]


T = {}
for key, word, ap in [
    ("schlagen", "SCHLAGEN", 0.24), ("keile", "KEILE", 0.72), ("bein0", "BEIN", 1.44), ("knochen0", "KNOCHEN", 2.48), ("brechen", "BRECHEN", 2.96),
    ("wie", "Wie", 4.05), ("spanischen", "Spanischen", 5.76), ("deutschland", "Deutschland", 8.3), ("jahr", "1600", 9.6), ("man", "Man", 11.04),
    ("hexe", "Hexe", 11.76), ("und_du", "Und", 12.64), ("unschuldig", "unschuldig", 14.08), ("der", "Der", 15.25), ("henker", "Henker", 15.36),
    ("bein1", "Bein", 16.2), ("eisenplatten", "Eisenplatten", 17.04), ("schraubt", "schraubt", 18.48), ("langsam", "Langsam", 19.92),
    ("die", "Die", 21.02), ("richter", "Richter", 21.12), ("gestehe", "Gestehe", 22.56), ("schweigst", "schweigst", 24.0), ("dann2", "Dann", 24.95),
    ("hammer", "Hammer", 25.68), ("erste", "erste", 26.64), ("keil1", "Keil", 27.04), ("zweite", "zweite", 27.92), ("knochen1", "Knochen", 29.04),
    ("knackt", "knackt", 29.52), ("taub_dein", "Dein", 30.55), ("taub", "taub", 31.2), ("hammer2", "Hammer", 32.96), ("noch1", "Noch", 33.83),
    ("keil3", "Keil", 34.16), ("einer", "einer", 35.36), ("gestehst", "gestehst", 36.88), ("viele", "Viele", 39.2), ("laufen", "laufen", 40.8),
    ("und_das", "Und", 41.66), ("schlimmste", "Schlimmste", 41.88), ("wirklich", "wirklich", 43.36), ("jh", "18", 44.56), ("gesetz", "Gesetz", 46.0),
    ("man2", "Man", 46.8), ("stiefel", "Stiefel", 48.72)]:
    T[key] = wn(word, ap)
T["loop"] = WORDS[-1]["e"] + 0.3
# hammer strikes (visual + audio)
STRIKES = [0.3, 0.85, 1.45, 2.05, 2.5, 2.98, 3.45,
           T["keil1"], T["zweite"] + 0.05, T["knackt"],
           T["taub_dein"] + 0.1, T["taub"] + 0.5, T["hammer2"],
           T["keil3"], T["keil3"] + 0.6, T["einer"], T["einer"] + 0.5,
           T["loop"] + 0.3, T["loop"] + 0.85]
IMPACTS = [(s, 0.6) for s in STRIKES] + [(T["hexe"], 0.4), (T["gestehe"], 0.5), (T["gestehst"], 0.5), (T["stiefel"], 0.7)]
json.dump({"T": T, "impacts": IMPACTS, "strikes": STRIKES, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
