"""Dunkle Chronik Nr. 04 - Die Wasserprobe. Writes one SVG per frame (JSON lines)."""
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
BADGE = "FOLTER NR. 04"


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
    ("ertrinkst", "ertrinkst", 1), ("unschuldig", "unschuldig", 1), ("wenn2", "Wenn", 2), ("ueberlebst", "überlebst", 1), ("hexe", "Hexe", 1),
    ("das_ist", "Das", 1), ("wasserprobe", "Wasserprobe", 1), ("deutschland", "Deutschland", 1), ("jahrhundert", "Jahrhundert", 1),
    ("nachbarin", "Nachbarin", 1), ("beschuldigt", "beschuldigt", 1), ("hexerei", "Hexerei", 1), ("sie_fesseln", "Sie", 1), ("kreuz", "Kreuz", 1),
    ("rechter", "Rechter", 1), ("zeh1", "Zeh", 1), ("linker", "Linker", 1), ("zeh2", "Zeh", 2), ("dann1", "Dann", 1), ("werfen", "werfen", 1),
    ("fluss", "Fluss", 1), ("wasser", "Wasser", 1), ("rein", "rein", 1), ("es_nimmt", "Es", 1), ("unschuldige", "Unschuldige", 1),
    ("gehst", "Gehst", 1), ("unter", "unter", 1), ("ziehen", "ziehen", 1), ("rechtzeitig", "rechtzeitig", 1), ("vielleicht2", "Vielleicht", 2),
    ("nicht", "nicht", 1), ("treibst", "Treibst", 1), ("oben", "oben", 1), ("schuldig", "schuldig", 1), ("dann2", "Dann", 2),
    ("folter", "Folter", 1), ("scheiterhaufen", "Scheiterhaufen", 1), ("du_konntest", "Du", 8), ("verlieren", "verlieren", 1),
    ("folge", "Folge", 1), ("naechstes", "Nächstes", 1), ("stiefel", "Stiefel", 1)]:
    T[key] = wt(word, nth)

IMPACTS = [(0.02, 0.9), (T["hexe"], 0.6), (T["wasserprobe"], 0.5), (T["hexerei"], 0.5), (T["fluss"], 1.0),
           (T["vielleicht2"] + 0.4, 0.4), (T["schuldig"], 0.6), (T["scheiterhaufen"], 0.6), (T["verlieren"], 0.5), (T["naechstes"], 0.5)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)
