"""Dunkle Chronik Nr. 03 - Der Pranger. Writes one SVG per frame (JSON lines)."""
import os
os.environ.setdefault('DC_STYLE', 'xray')
import json, math, sys, random
from lib import *
from xr2 import *

FPS = 30
W, H = 1080, 1920
WORDS = json.load(open(sys.argv[1]))
DUR = round(WORDS[-1]["e"] + 1.6, 2)
OUT = sys.argv[2]
BADGE = "FOLTER NR. 03"


def norm_w(s):
    return s.strip(",.!?:").lower()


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
    ("brot1", "Brot", 1), ("nur", "Nur", 1), ("brot2", "Brot", 2), ("und_dafuer", "Und", 1), ("stadt1", "Stadt", 1),
    ("mittelalter", "Mittelalter", 1), ("deutschland", "Deutschland", 1), ("marktplatz", "Marktplatz", 1),
    ("henker", "Henker", 1), ("eisen", "Eisen", 1), ("hals", "Hals", 1), ("halseisen", "Halseisen", 1),
    ("kettet", "kettet", 1), ("saeule", "Säule", 1), ("pranger1", "Pranger", 1),
    ("ueber", "Über", 1), ("schild", "Schild", 1), ("darauf", "Darauf", 1), ("dieb", "Dieb", 1),
    ("dann1", "Dann", 1), ("leute", "Leute", 1), ("lachen", "lachen", 1), ("dann2", "Dann", 2), ("werfen1", "werfen", 1),
    ("eier", "Eier", 1), ("schlamm", "Schlamm", 1), ("mist", "Mist", 1),
    ("wegdrehen", "wegdrehen", 1), ("gesicht", "Gesicht", 1), ("schuetzen", "schützen", 1),
    ("stundenlang", "Stundenlang", 1), ("tage", "Tage", 1), ("hintereinander", "hintereinander", 1),
    ("und_manche", "Und", 2), ("steine1", "Steine", 1), ("nicht_jeder", "Nicht", 3), ("ueberlebt", "überlebt", 1),
    ("aber", "Aber", 1), ("schlimmste", "Schlimmste", 1), ("wer", "Wer", 1), ("ehrlos", "ehrlos", 1),
    ("arbeit", "Arbeit", 1), ("zunft", "Zunft", 1), ("niemand", "Niemand", 1), ("heiraten", "heiraten", 1),
    ("fuer", "Für", 1), ("tot", "tot", 1), ("obwohl", "Obwohl", 1), ("gelebt", "gelebt", 1),
    ("und_heute", "Und", 3), ("heute2", "Heute", 2), ("jemanden", "Jemanden", 1), ("stellen", "stellen", 1),
    ("nur_dass", "Nur", 2), ("steine2", "Steine", 2), ("kommentare", "Kommentare", 1),
    ("jetzt", "Jetzt", 2), ("folge", "Folge", 1), ("naechstes", "Nächstes", 1), ("wasserprobe", "Wasserprobe", 1)]:
    T[key] = wt(word, nth)

HIT_STONE = T["steine1"] + 0.35
THROWS = [  # (impact time, kind, dx, dy) relative to victim head
    (T["eier"] + 0.15, "egg", -6, -10), (T["schlamm"] + 0.12, "mud", 14, 26), (T["mist"] + 0.12, "mud", -10, 60),
    (T["wegdrehen"] + 0.2, "egg", 10, 4), (T["gesicht"] + 0.15, "egg", -14, 18), (T["schuetzen"] + 0.1, "mud", 6, 90),
]
IMPACTS = [(0.5, 0.8), (T["halseisen"], 0.45), (T["pranger1"], 0.6), (T["dieb"], 0.5)] + [(ti, 0.3) for ti, *_ in THROWS] + [
    (HIT_STONE, 1.0), (T["ehrlos"], 0.5), (T["tot"], 0.5), (T["kommentare"], 0.4), (T["naechstes"], 0.5)]
json.dump({"T": T, "impacts": IMPACTS, "throws": THROWS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
