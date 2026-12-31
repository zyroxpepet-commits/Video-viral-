"""Dunkle Chronik Nr. 24 - Brandmarken. Writes one SVG per frame (JSON lines)."""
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
BADGE = "FOLTER NR. 24"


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
    ("gluehend", "glühendes", 2.67), ("gesicht", "GESICHT", 3.85), ("dein", "Dein", 4.74), ("brot", "Brot", 6.44), ("nur", "Nur", 7.63),
    ("der", "Der", 9.26), ("henker", "Henker", 9.41), ("feuer", "Feuer", 10.74), ("rot", "rot", 11.85), ("zwei", "Zwei", 13.11),
    ("maenner", "Männer", 13.41), ("kopf", "Kopf", 14.37), ("dann", "Dann", 15.63), ("zischt", "zischt", 16.07), ("verbrannt", "verbranntem", 17.63),
    ("das", "Das", 19.11), ("zeichen", "Zeichen", 19.41), ("immer", "immer", 20.52), ("jeder", "Jeder", 21.33), ("dieb", "Dieb", 23.19),
    ("keine", "Keine", 23.85), ("arbeit", "Arbeit", 24.15), ("familie", "Familie", 25.11), ("zurueck", "Zurück", 26.22), ("deshalb", "Deshalb", 27.04),
    ("gebrandmarkt", "gebrandmarkt", 28.67), ("sie_end", "Sie", 30.15), ("eisen_end", "Eisen", 32.07), ("wieder", "wieder", 32.93)]:
    T[key] = wn(word, ap)
T["loop"] = WORDS[-1]["e"] + 0.3
STRIKES = []
IMPACTS = [(T["gesicht"], 0.7), (T["brot"], 0.3), (T["zischt"], 0.8), (T["dieb"], 0.5), (T["gebrandmarkt"], 0.6)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
