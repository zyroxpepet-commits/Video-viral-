"""Dunkle Chronik Nr. 12 - Eiserne Jungfrau. Writes one SVG per frame (JSON lines)."""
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
    ("eiserne0", "eiserne", 1.3), ("frau0", "Frau", 1.86), ("voller", "VOLLER", 2.42), ("stacheln0", "STACHELN", 2.9),
    ("wie", "Wie", 3.7), ("jungfrau0", "Jungfrau", 5.94), ("nuernberg", "Nürnberg", 7.22), ("legende", "Legende", 8.95),
    ("du_wirst", "Du", 9.59), ("sarg", "Sarg", 10.38), ("eisen", "Eisen", 10.95), ("gestellt", "gestellt", 11.35), ("er_sieht", "Er", 11.82), ("frau1", "Frau", 12.79),
    ("innen", "Innen", 13.27), ("eisenstacheln", "Eisenstacheln", 14.3), ("tuer0", "Tür", 15.59), ("ruecken", "Rücken", 16.3), ("augen", "Augen", 17.53),
    ("dann", "Dann", 18.01), ("schliessen", "schließen", 18.25), ("langsam0", "langsam", 19.53), ("ganz", "Ganz", 20.25), ("langsam1", "langsam", 20.57),
    ("die_spitzen", "Die", 21.13), ("naeher", "näher", 22.17), ("du_kannst", "Du", 23.05), ("ausweichen", "ausweichen", 23.77),
    ("die_stacheln", "Die", 24.57), ("gesetzt", "gesetzt", 25.61), ("sofort", "sofort", 26.89), ("toeten", "töten", 27.29),
    ("du_stehst", "Du", 27.68), ("dunkeln", "Dunkeln", 28.55), ("stunde", "Stunde", 29.52), ("zwei", "Zwei", 30.07), ("tage", "Tage", 30.39),
    ("und", "Und", 30.95), ("schlimmste", "Schlimmste", 31.27), ("historiker", "Historiker", 32.0), ("berühmte", "berühmte", 33.67), ("jahr", "1800", 35.76),
    ("zusammengebaut", "zusammengebaut", 36.63), ("vielleicht", "Vielleicht", 37.52), ("nie", "nie", 38.31), ("benutzt", "benutzt", 38.95),
    ("aber", "Aber", 39.52), ("gebaut", "gebaut", 40.55), ("wussten", "wussten", 41.35), ("anfuehlt", "anfühlt", 42.63), ("wenn", "wenn", 43.2), ("einsperren", "einsperren", 43.67)]:
    T[key] = wn(word, ap)

IMPACTS = [(0.02, 0.6), (T["stacheln0"], 0.8), (T["eisen"], 0.4), (T["frau1"], 0.4), (T["tuer0"], 0.3), (T["ruecken"], 0.3), (T["augen"], 0.5),
           (T["naeher"], 0.5), (T["ausweichen"], 0.5), (T["toeten"], 0.4), (T["jahr"], 0.6), (T["benutzt"], 0.4)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
