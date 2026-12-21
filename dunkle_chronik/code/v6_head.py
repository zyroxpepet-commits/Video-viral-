"""Dunkle Chronik Nr. 06 - Die Guillotine. Writes one SVG per frame (JSON lines)."""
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
    ("korb1", "Korb", 1), ("das_ist", "Das", 2), ("guillotine", "Guillotine", 1), ("paris", "Paris", 1), ("j1793", "1793", 1),
    ("revolution", "Revolution", 1), ("kinder", "Kinder", 1), ("wort", "Wort", 1), ("nachbarn", "Nachbarn", 1), ("prozess", "Prozess", 1),
    ("minuten", "Minuten", 1), ("urteil", "Urteil", 1), ("tod", "Tod", 1), ("morgen", "Morgen", 1), ("karren", "Karren", 1),
    ("menge", "Menge", 1), ("spucken", "spucken", 1), ("lachen", "lachen", 1), ("trommeln", "Trommeln", 1), ("du_steigst", "Du", 3),
    ("stufen", "Stufen", 1), ("binden", "binden", 1), ("brett1", "Brett", 1), ("das_brett", "Das", 3), ("kippt", "kippt", 1),
    ("hals", "Hals", 1), ("holzring", "Holzring", 1), ("ueber", "Über", 1), ("kilo", "Kilo", 1), ("stahl", "Stahl", 1),
    ("henker", "Henker", 1), ("seil", "Seil", 1), ("das_fallbeil", "Das", 4), ("weniger", "weniger", 1), ("sekunde", "Sekunde", 1),
    ("ueber2", "Über", 2), ("zehntausend", "zehntausend", 1), ("sogar", "Sogar", 1), ("koenigin", "Königin", 1), ("und_der", "Und", 2),
    ("terror", "Terror", 1), ("robespierre", "Robespierre", 1), ("am_ende", "Am", 2), ("hier", "hier", 1), ("auf2", "Auf", 2),
    ("korb2", "Korb", 2)]:
    T[key] = wt(word, nth)
T["drop"] = T["weniger"] - 0.12
T["hit"] = T["drop"] + 0.22

IMPACTS = [(0.02, 0.9), (T["guillotine"], 0.5), (T["tod"], 0.7), (T["trommeln"], 0.4), (T["kippt"], 0.5), (T["stahl"], 0.4),
           (T["hit"], 1.0), (T["koenigin"], 0.4), (T["robespierre"], 0.5), (T["korb2"], 0.4)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
