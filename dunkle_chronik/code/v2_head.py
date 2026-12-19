"""Dunkle Chronik Nr. 02 - Die Streckbank. Writes one SVG per frame (JSON lines)."""
import json, math, sys, random
from lib import *

FPS = 30
W, H = 1080, 1920
WORDS = json.load(open(sys.argv[1]))
DUR = 64.0
OUT = sys.argv[2]
BADGE = "FOLTER NR. 02"


def wt(word, after=0.0, nth=1):
    n = 0
    for w in WORDS:
        if w["t"] >= after and w["w"].strip(",.!?").lower() == word.lower():
            n += 1
            if n == nth:
                return w["t"]
    raise KeyError(word)


T = {}
for key, word, after in [
    ("hexerei", "Hexerei", 0), ("diebstahl", "Diebstahl", 0), ("mord", "Mord", 0), ("ob", "Ob", 0), ("egal", "egal", 0),
    ("denn", "Denn", 0), ("gestaendnis1", "Geständnis", 0), ("zuerst", "Zuerst", 0), ("werkzeuge", "Werkzeuge", 0),
    ("das_nannte", "Das", 13), ("territion", "Territion", 0), ("viele", "Viele", 0), ("gestanden", "gestanden", 0),
    ("du_nicht", "Du", 17), ("dann_kommt", "Dann", 18), ("streckbank", "Streckbank", 0), ("deine1", "Deine", 20),
    ("haende", "Hände", 0), ("fest", "festgebunden", 0), ("fuesse", "Füße", 0), ("unten", "unten", 0), ("dann_dreht", "Dann", 24.5),
    ("walze", "Walze", 0), ("langsam", "Langsam", 0), ("umdr1", "Umdrehung", 0), ("umdr2", "Umdrehung", 29),
    ("deine_m", "Deine", 30), ("muskeln", "Muskeln", 0), ("reissen", "reißen", 0), ("schultern", "Schultern", 0),
    ("springen", "springen", 0), ("gelenken", "Gelenken", 0), ("dann_h", "Dann", 34.5), ("hueften", "Hüften", 0),
    ("und_neben", "Und", 35.5), ("schreiber", "Schreiber", 0), ("notiert", "notiert", 0), ("schreist", "schreist", 0),
    ("aber", "aber", 0), ("ein_g", "Ein", 43), ("folter1", "Folter", 44), ("reichte", "reichte", 0), ("am", "Am", 0),
    ("freiwillig", "freiwillig", 0), ("und_wenn", "und", 48.8), ("widerrufen", "widerrufen", 0), ("vorne", "vorne", 0),
    ("und_heute", "Und", 52.5), ("warten", "warten", 0), ("spann", "spann", 0), ("folter2", "Folter", 57), ("jetzt", "Jetzt", 0),
    ("folge", "Folge", 0), ("naechstes", "Nächstes", 0), ("pranger", "Pranger", 0)]:
    T[key] = wt(word, after)

# impacts (time, strength)
HIT_SCHULTER = T["springen"] + 0.1
HIT_HUEFTE = T["hueften"] + 0.05
IMPACTS = [(0.65, 0.8), (T["hexerei"], 0.35), (T["diebstahl"], 0.35), (T["mord"], 0.5), (T["streckbank"], 0.7),
           (HIT_SCHULTER, 1.0), (HIT_HUEFTE, 1.0), (T["reichte"], 0.4), (T["vorne"], 0.5), (T["folter2"], 0.5), (T["naechstes"], 0.5)]
json.dump({"T": T, "impacts": IMPACTS}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)

TD = dict(head=(540, 190), neck=(540, 235), shoulder=(540, 245), hip=(540, 430), elbow=(440, 215), hand=(350, 170),
          elbow2=(640, 215), hand2=(730, 170), knee=(480, 560), ankle=(430, 690), knee2=(600, 560), ankle2=(650, 690), foot=0)
# victim lying on the rack (side view), head left, arms over head to the left roller
V_RACK = dict(head=(470, 552), neck=(505, 560), shoulder=(505, 560), hip=(670, 566), knee=(752, 566), knee2=(755, 558),
              ankle=(820, 572), ankle2=(822, 562), elbow=(415, 540), elbow2=(418, 530), hand=(345, 560), hand2=(348, 550), foot=0)
E_CRANK = dict(head=(150, 410), neck=(162, 455), shoulder=(165, 462), hip=(150, 590), knee=(120, 670), knee2=(185, 672),
               ankle=(100, 750), ankle2=(205, 750), elbow=(200, 500), elbow2=(185, 492), hand=(230, 508), hand2=(225, 500), foot=0)
STAND = dict(head=(540, 330), neck=(540, 375), shoulder=(540, 385), hip=(540, 550), knee=(520, 650), knee2=(560, 650),
             ankle=(515, 745), ankle2=(565, 745), elbow=(505, 470), elbow2=(575, 470), hand=(525, 540), hand2=(555, 540), foot=0)
