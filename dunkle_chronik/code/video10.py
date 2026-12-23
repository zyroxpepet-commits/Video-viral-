"""Dunkle Chronik Nr. 10 - Unter dem Schiff. Writes one SVG per frame (JSON lines)."""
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
    ("meer0", "Meer", 1.14), ("unter0", "UNTER", 2.5), ("hindurch0", "hindurch", 3.22), ("wie", "Wie", 3.86), ("hindurchgezogen", "hindurchgezogen", 5.94),
    ("hollaendische", "Holländische", 7.14), ("siebzehntes", "Siebzehntes", 8.45), ("du_hast", "Du", 9.78), ("offizier", "Offizier", 10.42),
    ("widersprochen", "widersprochen", 10.9), ("sie_fesseln", "Sie", 11.62), ("haende", "Hände", 12.66), ("links", "links", 13.7), ("rechts", "rechts", 14.82),
    ("unter1", "Unter", 15.38), ("dann0", "Dann", 16.82), ("stoss", "Stoß", 17.52), ("eiskaltes", "Eiskaltes", 18.25), ("schwarz", "schwarz", 19.93),
    ("das_seil", "Das", 20.48), ("tiefer0", "Tiefer", 22.48), ("tiefer1", "tiefer", 23.68), ("ueber", "Über", 24.41), ("schiffsboden", "Schiffsboden", 25.36),
    ("muscheln", "Muscheln", 26.96), ("scharf", "Scharf", 27.68), ("messer", "Messer", 28.32), ("du_haeltst", "Du", 28.89), ("zehn", "Zehn", 30.09),
    ("zwanzig", "Zwanzig", 31.1), ("dreissig", "Dreißig", 31.91), ("deine", "Deine", 32.55), ("brennt", "brennt", 33.2), ("schreien", "schreien", 34.23),
    ("wasser1", "Wasser", 35.59), ("dann1", "Dann", 36.31), ("reisst", "reißt", 36.55), ("oben", "oben", 38.63), ("hustest", "hustest", 39.59),
    ("lebst", "lebst", 40.58), ("noch0", "noch", 41.22), ("und_dann", "Und", 41.7), ("befehl", "Befehl", 42.74), ("noch1", "Noch", 43.38),
    ("schlimmste", "Schlimmste", 44.5), ("regeln", "Regeln", 46.66), ("dreihundert", "dreihundert", 48.74), ("lang", "lang", 49.7),
    ("sie_end", "Sie", 50.1), ("meer_end", "Meer", 51.22), ("seil_end", "Seil", 52.02), ("spannt", "spannt", 52.5)]:
    T[key] = wn(word, ap)

IMPACTS = [(0.02, 0.6), (T["unter0"], 0.6), (T["widersprochen"], 0.5), (T["stoss"], 0.8), (T["schwarz"], 0.4), (T["muscheln"], 0.4),
           (T["brennt"], 0.5), (T["oben"], 0.8), (T["noch1"], 0.9), (T["dreihundert"], 0.5), (T["meer_end"], 0.6)]
json.dump({"T": T, "impacts": IMPACTS, "dur": DUR}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)

# ---------------- frame chrome ----------------
DEFS = ('<defs>'
        '<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"></feGaussianBlur>'
        '<feMerge><feMergeNode in="b"></feMergeNode><feMergeNode in="SourceGraphic"></feMergeNode></feMerge></filter>'
        '<filter id="glowBig" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14" result="b"></feGaussianBlur>'
        '<feMerge><feMergeNode in="b"></feMergeNode><feMergeNode in="SourceGraphic"></feMergeNode></feMerge></filter>'
        '<radialGradient id="bg" cx="50%" cy="45%" r="70%"><stop offset="0" stop-color="#34060d"></stop><stop offset="0.45" stop-color="#150307"></stop><stop offset="1" stop-color="#070303"></stop></radialGradient>'
        '<radialGradient id="bgBlue" cx="50%" cy="45%" r="70%"><stop offset="0" stop-color="#1c2a44"></stop><stop offset="0.5" stop-color="#0d1322"></stop><stop offset="1" stop-color="#05070c"></stop></radialGradient>'
        '<radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset="0.55" stop-color="#000" stop-opacity="0"></stop><stop offset="1" stop-color="#000" stop-opacity="0.85"></stop></radialGradient>'
        '<pattern id="scan" width="4" height="6" patternUnits="userSpaceOnUse"><rect width="4" height="2" fill="#000" opacity="0.22"></rect></pattern>'
        '<linearGradient id="fadeB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"></stop><stop offset="0.35" stop-color="#000" stop-opacity="0.45"></stop><stop offset="1" stop-color="#000" stop-opacity="0.6"></stop></linearGradient>'
        '<linearGradient id="parch" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8d9b5"></stop><stop offset="1" stop-color="#bfa678"></stop></linearGradient>'
        '<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"></feGaussianBlur></filter>'
        '<filter id="fogf" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"></feGaussianBlur></filter>'
        '__GRADS__<linearGradient id="fadeTop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0.85"></stop><stop offset="0.7" stop-color="#000" stop-opacity="0.4"></stop><stop offset="1" stop-color="#000" stop-opacity="0"></stop></linearGradient></defs>')


def txt(s, x, y, size, color="#fff", font="Anton", anchor="middle", stroke=12, extra=""):
    return ('<text x="%s" y="%s" font-family="%s" font-size="%s" fill="%s" text-anchor="%s" stroke="#000" stroke-width="%s" '
            'stroke-linejoin="round" paint-order="stroke" %s>%s</text>') % (f(x), f(y), font, f(size), color, anchor, f(stroke), extra, s)


def pop_text(s, x, y, size, t, t0, color="#fff", font="Anton", glow=False, dur=None):
    if t < t0 or (dur and t > t0 + dur):
        return ""
    k = back_out((t - t0) / 0.22)
    op = 1.0
    if dur:
        op = clamp((t0 + dur - t) / 0.15)
    g = ' filter="url(#glowBig)"' if glow else ""
    return '<g transform="translate(%s %s) scale(%s)" opacity="%s"%s>%s</g>' % (
        f(x), f(y), f(max(0.01, k)), f(op), g, txt(s, 0, 0, size, color, font))


# ---------------- subtitles ----------------
KEY = {w.lower() for w in ["getötet", "Rad", "1532", "Gesetz", "Mörder", "gerädert", "Henker", "Boden", "Knochen", "Holzklötze",
                           "brechen", "Wagenrad", "Eisen", "fallen", "Schienbeine", "Oberschenkel", "Arme", "anderen", "unten",
                           "oben", "grausamste", "Richter", "Hals", "Gnadenstoß", "Schlimmste", "Glieder", "Speichen", "Pfahl",
                           "Krähen", "stundenlang", "kaputt", "Dunkle", "Chronik", "Streckbank", "Reich"]}


def make_chunks():
    chunks, cur = [], []
    for i, w in enumerate(WORDS):
        cur.append(w)
        text = " ".join(x["w"] for x in cur)
        nxt = WORDS[i + 1] if i + 1 < len(WORDS) else None
        end_punct = w["w"][-1] in ",.?!:…"
        long_next = nxt and len(text) + 1 + len(nxt["w"]) > 17
        gap = nxt and nxt["t"] - w["e"] > 0.25
        if end_punct or long_next or gap or len(cur) >= 3 or not nxt:
            chunks.append(cur)
            cur = []
    out = []
    for i, c in enumerate(chunks):
        t0 = c[0]["t"]
        t1 = chunks[i + 1][0]["t"] if i + 1 < len(chunks) else DUR
        t1 = min(t1, c[-1]["e"] + 0.6)
        out.append((t0, t1, c))
    return out


CHUNKS = make_chunks()


def subtitles(t):
    for t0, t1, c in CHUNKS:
        if t0 - 0.03 <= t < t1:
            k = back_out((t - t0 + 0.03) / 0.16)
            spans = []
            for w in c:
                word = w["w"].upper().replace("&", "&amp;")
                bare = w["w"].strip(",.?!:…").lower()
                shown = t >= w["t"] - 0.03
                col = "#ff2a3d" if bare in KEY else "#ffffff"
                op = "1" if shown else "0"
                spans.append('<tspan fill="%s" fill-opacity="%s" stroke-opacity="%s">%s</tspan>' % (col, op, op, word))
            body = " ".join(spans)
            return ('<g transform="translate(540 330) scale(%s)"><text x="0" y="0" font-family="RC" font-weight="700" font-size="70" text-anchor="middle" '
                    'stroke="#000" stroke-width="10" stroke-linejoin="round" paint-order="stroke">%s</text></g>') % (f(max(0.01, 0.9 + 0.1 * k)), body)
    return ""


# ---------------- shots ----------------
def sky_bg(blue=False):
    return '<rect x="-2000" y="-2000" width="5080" height="5000" fill="url(#%s)"></rect>' % ("bgBlue" if blue else "bg")



DEFS = DEFS.replace('</defs>', XR_DEFS + '</defs>')
DEFS = DEFS.replace('</defs>', '<linearGradient id="xWater" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1a33"/><stop offset="1" stop-color="#020610"/></linearGradient>'
  '<linearGradient id="xDeep" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e3a52"/><stop offset="0.6" stop-color="#05161f"/><stop offset="1" stop-color="#010406"/></linearGradient></defs>')





WL = 620  # water line in river scenes


def scaled(svg, x, y, s):
    return '<g transform="translate(%s %s) scale(%s)">%s</g>' % (f(x), f(y), f(s), svg)


def rot(svg, x, y, a):
    return '<g transform="rotate(%s %s %s)">%s</g>' % (f(a), f(x), f(y), svg)


# ---------------- poses ----------------
def bound(x, y, face=1):
    """crouched, thumbs tied crosswise to the big toes. (x,y) = hip."""
    return {"hip": (x, y), "neck": (x + 12 * face, y - 150), "shoulder": (x + 12 * face, y - 136), "head": (x + 34 * face, y - 205),
            "knee": (x + 72 * face, y - 74), "knee2": (x + 64 * face, y - 66), "ankle": (x + 96 * face, y + 18), "ankle2": (x + 84 * face, y + 24),
            "hand": (x + 86 * face, y + 12), "hand2": (x + 98 * face, y + 20), "elbow": (x + 46 * face, y - 44), "elbow2": (x + 58 * face, y - 34)}


def ropes(P, face=1, k1=1.0, k2=1.0):
    o = ""
    for (a, b, k) in ((P["hand"], P["ankle2"], k1), (P["hand2"], P["ankle"], k2)):
        if k <= 0:
            continue
        q = (lerp(a[0], b[0] + 10 * face, k), lerp(a[1], b[1] + 6, k))
        o += '<path d="M%s %s Q %s %s %s %s" stroke="#c8a060" stroke-width="5" fill="none" stroke-linecap="round"></path>' % (
            f(a[0] - 4), f(a[1] - 4), f((a[0] + q[0]) / 2 + 6), f((a[1] + q[1]) / 2 - 8), f(q[0]), f(q[1]))
        o += '<circle cx="%s" cy="%s" r="6" fill="#a08040"></circle>' % (f(q[0]), f(q[1]))
    return o


def woman(P, face=1, expr="fear", t=0.0, tied=False, kind="victim"):
    o = character(P, face, kind, expr, hat="longhair" if kind == "victim" else "coif", t=t, dress=not tied and kind == "victim")
    if tied:
        o += ropes(P, face)
    return o


# ---------------- scenery ----------------
def river(t, moon=True, fire=0.0):
    r = random.Random(5)
    o = ['<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#xSky)"></rect>']
    for i in range(70):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-400, 1500)), f(r.uniform(-500, 420)), f(r.uniform(0.8, 2)), f(r.uniform(0.2, 0.7))))
    if moon:
        o.append('<circle cx="800" cy="80" r="120" fill="#ff2d55" opacity="0.08" filter="url(#xBlur14)"></circle><circle cx="800" cy="80" r="56" fill="#f2e6e6"></circle>')
    # far bank: trees + houses silhouettes
    d = "M-500 %d" % (WL - 40)
    for i in range(40):
        x = -500 + i * 55
        d += " Q %s %s %s %s" % (f(x + 27), f(WL - 100 - r.uniform(0, 60)), f(x + 55), f(WL - 40))
    d += " L 1600 %d L -500 %d Z" % (WL, WL)
    o.append('<path d="%s" fill="#0a0508" stroke="#ff2d55" stroke-width="2" opacity="0.95"></path>' % d)
    o.append(church_tower(980, WL - 40, 0.55))
    # water
    o.append('<rect x="-1500" y="%d" width="4080" height="3000" fill="url(#xWater)"></rect>' % WL)
    for i in range(26):
        y = WL + 8 + i * i * 1.6
        x0 = r.uniform(-400, 1300)
        sh = 30 * math.sin(t * 1.3 + i)
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#5a6a90" stroke-width="%s" opacity="%s" stroke-linecap="round"></line>' % (
            f(x0 + sh), f(y), f(x0 + sh + r.uniform(60, 220)), f(y), f(1 + i * 0.12), f(0.25)))
    if moon:
        for i in range(14):
            y = WL + 10 + i * 26
            w = 60 + 4 * math.sin(t * 3 + i * 1.7) * 10
            o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#f2e6e6" stroke-width="5" opacity="%s" stroke-linecap="round"></line>' % (
                f(800 - w / 2 + 12 * math.sin(t * 2 + i)), f(y), f(800 + w / 2 + 12 * math.sin(t * 2 + i)), f(y), f(0.5 - i * 0.03)))
    if fire > 0:
        for i in range(12):
            y = WL + 12 + i * 30
            w = 140 + 30 * math.sin(t * 6 + i)
            o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#ff7a1a" stroke-width="7" opacity="%s" stroke-linecap="round"></line>' % (
                f(300 - w / 2 + 15 * math.sin(t * 4 + i)), f(y), f(300 + w / 2), f(y), f(fire * (0.6 - i * 0.04))))
    return "".join(o)


def jetty(x0=-300, x1=520, y=WL + 30):
    o = []
    for i in range(int((x1 - x0) / 120) + 1):
        x = x0 + i * 120
        o.append('<rect x="%s" y="%s" width="18" height="260" fill="#2a170c" stroke="#120804" stroke-width="2"></rect>' % (f(x), f(y)))
    o.append('<rect x="%s" y="%s" width="%s" height="26" fill="url(#xWood)" stroke="#1a0e06" stroke-width="3"></rect>' % (f(x0), f(y), f(x1 - x0)))
    for i in range(int((x1 - x0) / 40)):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#2a170c" stroke-width="2"></line>' % (f(x0 + i * 40), f(y), f(x0 + i * 40), f(y + 26)))
    return "".join(o)


def bank(x0=-600, x1=380, y=WL + 30):
    return '<path d="M%s %s L %s %s Q %s %s %s %s L %s 2000 L %s 2000 Z" fill="#120a0c" stroke="#ff2d55" stroke-width="2"></path>' % (
        f(x0), f(y), f(x1 - 120), f(y), f(x1), f(y + 30), f(x1 + 40), f(y + 260), f(x1 + 40), f(x0))


def underwater(t, depth=0.0):
    r = random.Random(8)
    o = ['<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#xDeep)"></rect>']
    for i in range(6):
        x = 60 + i * 190 + 40 * math.sin(t * 0.5 + i)
        o.append('<path d="M%s -200 L %s -200 L %s 1500 L %s 1500 Z" fill="#7fd0ff" opacity="%s"></path>' % (
            f(x), f(x + 50), f(x + 200), f(x + 90), f(max(0, 0.06 - depth * 0.05))))
    o.append('<path d="M-400 %s %s L 1500 -300 L -400 -300 Z" fill="#9fdcff" opacity="%s"></path>' % (
        f(-60 - depth * 600), " ".join("L %s %s" % (f(x), f(-60 - depth * 600 + 10 * math.sin(x / 50 + t * 3))) for x in range(-400, 1500, 60)), f(0.25)))
    for i in range(40):
        x = r.uniform(-200, 1300); y0 = r.uniform(-200, 1600)
        y = (y0 - t * 25 * r.uniform(0.5, 1.5)) % 1800 - 200
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#9fdcff" opacity="0.25"></circle>' % (f(x), f(y), f(r.uniform(1, 3))))
    o.append('<rect x="-1500" y="1300" width="4080" height="2000" fill="#020406"></rect>')
    for i in range(14):
        x = -200 + i * 110
        o.append('<path d="M%s 1300 q 10 -%s 4 -%s" stroke="#16302a" stroke-width="6" fill="none"></path>' % (f(x), f(80 + 40 * (i % 3)), f(120 + 50 * (i % 3))))
    return "".join(o)


def bubbles(t, x, y, n=10, seed=1, spread=40, speed=160, t0=-99, t1=99):
    r = random.Random(seed)
    o = []
    for i in range(n):
        ph = r.uniform(0, 3)
        tt = (t + ph) % 3
        st = t - tt
        if st < t0 or st > t1:
            continue
        bx = x + r.uniform(-spread, spread) + 8 * math.sin(tt * 6 + i)
        by = y - tt * speed * r.uniform(0.7, 1.3)
        rr = r.uniform(3, 10)
        o.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="#bfe8ff" stroke-width="2" opacity="0.8"></circle><circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="0.6"></circle>' % (
            f(bx), f(by), f(rr), f(bx - rr * 0.35), f(by - rr * 0.35), f(rr * 0.25)))
    return "".join(o)


def water_cover(y, t, op=0.78):
    """semi-transparent water in front of everything below y (for half-submerged bodies)."""
    d = "M-1500 %s " % f(y) + " ".join("L %s %s" % (f(x), f(y + 6 * math.sin(x / 40 + t * 4))) for x in range(-600, 1700, 40)) + " L 2600 3000 L -1500 3000 Z"
    return '<path d="%s" fill="#06142a" opacity="%s"></path><path d="%s" fill="none" stroke="#9fdcff" stroke-width="3" opacity="0.7"></path>' % (
        d, f(op), "M-600 %s " % f(y) + " ".join("L %s %s" % (f(x), f(y + 6 * math.sin(x / 40 + t * 4))) for x in range(-600, 1700, 40)))


def ripples(t, x, y, t0, n=3):
    o = []
    for i in range(n):
        k = (t - t0) * 0.8 - i * 0.25
        if 0 < k < 1.5:
            o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="none" stroke="#bfe8ff" stroke-width="3" opacity="%s"></ellipse>' % (
                f(x), f(y), f(60 + k * 260), f(12 + k * 50), f(clamp(1 - k / 1.5))))
    return "".join(o)


def splash(t, x, y, t0):
    k = t - t0
    if not (0 <= k < 1.0):
        return ""
    r = random.Random(3)
    o = []
    for i in range(22):
        a = math.radians(r.uniform(200, 340))
        v = r.uniform(300, 700)
        px = x + math.cos(a) * v * k
        py = y + math.sin(a) * v * k + 900 * k * k
        if py < y + 10:
            o.append('<circle cx="%s" cy="%s" r="%s" fill="#bfe8ff" opacity="%s"></circle>' % (f(px), f(py), f(r.uniform(4, 11)), f(clamp(1 - k))))
    o.append('<path d="M%s %s Q %s %s %s %s Q %s %s %s %s Z" fill="#dff4ff" opacity="%s"></path>' % (
        f(x - 120), f(y), f(x - 60), f(y - 260 * math.sin(min(1, k * 2) * math.pi)), f(x), f(y - 40), f(x + 60), f(y - 240 * math.sin(min(1, k * 2) * math.pi)), f(x + 120), f(y), f(0.8 * (1 - k))))
    return "".join(o)


def flames(x, y, w, h, t, seed=1):
    r = random.Random(seed)
    o = ['<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#ff7a1a" opacity="0.18" filter="url(#xBlur14)"></ellipse>' % (f(x), f(y - h * 0.4), f(w), f(h * 0.8))]
    for i in range(9):
        fx = x + (i - 4) * w / 9
        hh = h * (0.5 + 0.5 * r.random()) * (0.8 + 0.2 * math.sin(t * 9 + i * 1.7))
        sway = 12 * math.sin(t * 5 + i)
        o.append('<path d="M%s %s Q %s %s %s %s Q %s %s %s %s Z" fill="%s" opacity="0.9"></path>' % (
            f(fx - 26), f(y), f(fx - 30 + sway), f(y - hh * 0.6), f(fx + sway * 1.5), f(y - hh), f(fx + 30 + sway), f(y - hh * 0.6), f(fx + 26), f(y),
            "#ff5a1a" if i % 2 else "#ff8a2a"))
        o.append('<path d="M%s %s Q %s %s %s %s Q %s %s %s %s Z" fill="#ffd27a"></path>' % (
            f(fx - 12), f(y), f(fx - 12 + sway), f(y - hh * 0.3), f(fx + sway), f(y - hh * 0.5), f(fx + 12 + sway), f(y - hh * 0.3), f(fx + 12), f(y)))
    for i in range(10):
        k = (t * 0.7 + i * 0.13) % 1
        o.append('<circle cx="%s" cy="%s" r="2.5" fill="#ffb060" opacity="%s"></circle>' % (f(x + (i - 5) * 18 + 20 * math.sin(t * 3 + i)), f(y - h - k * 220), f(1 - k)))
    return "".join(o)


def pyre(x, y, t, fire=1.0):
    o = ['<rect x="%s" y="%s" width="22" height="420" fill="#3a2214" stroke="#120804" stroke-width="3"></rect>' % (f(x - 11), f(y - 420))]
    for j in range(5):
        for i in range(6 - j):
            lx = x - 150 + j * 25 + i * 52
            o.append('<rect x="%s" y="%s" width="54" height="22" rx="10" fill="url(#xWood)" stroke="#1a0e06" stroke-width="2" transform="rotate(%s %s %s)"></rect>' % (
                f(lx), f(y - 22 - j * 20), f((i * 7 - 10) % 14 - 7), f(lx + 27), f(y - 11 - j * 20)))
    o.append('<path d="M%s %s l 0 -20" stroke="#5a5a64" stroke-width="6"></path>' % (f(x), f(y - 300)))
    if fire > 0:
        o.append('<g opacity="%s">%s</g>' % (f(fire), flames(x, y - 10, 170, 240 * fire, t)))
    return "".join(o)


def crowd_bank(t, xs, y, s=1.1, torches=True, point=False, shout=False, seed=4):
    o = []
    for i, x in enumerate(xs):
        face = 1
        P = stand(0, 0, face)
        if point and i % 2 == 0:
            P["elbow"] = (60, -320); P["hand"] = (125, -345)
        elif torches:
            P["elbow"] = (40, -280); P["hand"] = (60, -330)
        bob = 3 * math.sin(t * 7 + i) if shout else 0
        P = shift_pose(P, 0, bob)
        kind = "woman" if i % 3 == 1 else "crowd"
        g_ = character(P, face, kind, "grin" if shout else "stern", hat="coif" if kind == "woman" else ("gugel" if i % 2 else "cap"), t=t)
        if torches and not (point and i % 2 == 0):
            g_ += torch(66, -330, t + i)
        o.append(scaled(g_, x, y, s))
    return "".join(o)









RED = "#ff2a3d"


def wave(label, x, y, w, amp, t, col="#fff", kind="sine", seed=0, lab_col=None):
    pts = []
    r = random.Random(seed)
    for i in range(121):
        u = i / 120
        if kind == "sine":
            v = math.sin(u * 28 + t * 14) * amp
        elif kind == "noise":
            v = (math.sin(u * 61 + t * 23) * 0.5 + math.sin(u * 137 + t * 41) * 0.35 + math.sin(u * 17 + t * 9) * 0.3) * amp
        else:
            v = 0
        pts.append("%s,%s" % (f(x + u * w), f(y + v)))
    return ('<text x="%s" y="%s" font-family="RC" font-weight="700" font-size="26" fill="%s">%s</text>'
            '<polyline points="%s" fill="none" stroke="%s" stroke-width="4" filter="url(#glow)"></polyline><polyline points="%s" fill="none" stroke="#fff" stroke-width="2" opacity="0.8"></polyline>') % (
        f(x), f(y - 60), lab_col or col, label, " ".join(pts), col, " ".join(pts))


def bar(label, x, y, w, k, col=RED):
    return ('<text x="%s" y="%s" font-family="RC" font-weight="700" font-size="26" text-anchor="middle" fill="%s">%s</text>'
            '<rect x="%s" y="%s" width="%s" height="30" rx="15" fill="#1a0a0c" stroke="#fff" stroke-width="3"></rect>'
            '<rect x="%s" y="%s" width="%s" height="20" rx="10" fill="%s" filter="url(#glow)"></rect>') % (
        f(x + w / 2), f(y - 16), col, label, f(x), f(y), f(w), f(x + 5), f(y + 5), f(max(0, (w - 10) * clamp(k))), col)


def card(t, t0, inner, caption):
    k = back_out(clamp((t - t0) / 0.3))
    return ('<g transform="translate(540 1000) scale(%s)"><rect x="-380" y="-460" width="760" height="920" rx="24" fill="#070203" stroke="%s" stroke-width="4" filter="url(#glow)"></rect>'
            '<rect x="-380" y="-460" width="760" height="920" rx="24" fill="#070203" stroke="#ff8a9a" stroke-width="2"></rect>%s'
            '<text x="0" y="400" font-family="RC" font-weight="700" font-size="30" text-anchor="middle" fill="#ff8a9a">%s</text></g>') % (f(k), RED, inner, caption)


def xcross(x, y, w, k):
    if k <= 0:
        return ""
    k = clamp(k)
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="16" stroke-linecap="round" filter="url(#glow)"></line>' % (
        f(x - w / 2), f(y + 10), f(x - w / 2 + w * k), f(y + 10 - 40 * k), RED)


def dark(op):
    return '<rect width="1080" height="1920" fill="#000" opacity="%s"></rect>' % f(clamp(op))



def stamp_red(word, t, t0, y=1300, size=130, w=600, rot_=-7, col="#ff2a3d"):
    if t < t0:
        return ""
    k = clamp((t - t0) / 0.18)
    return ('<g transform="translate(540 %s) rotate(%s) scale(%s)" opacity="%s"><rect x="%s" y="-100" width="%s" height="160" rx="10" fill="none" stroke="%s" stroke-width="12"></rect>'
            '<text x="0" y="30" font-family="Anton" font-size="%s" text-anchor="middle" fill="%s">%s</text></g>') % (
        y, rot_, f(2.2 - 1.2 * k), f(k), -w / 2, w, col, size, col, word)



# ================= Unter dem Schiff (keelhauling) shots — x-ray style =================
KEY = {w.lower() for w in ["Meer", "UNTER", "Schiff", "hindurch", "hindurchgezogen", "Marine", "Jahrhundert", "Offizier", "widersprochen",
                           "Hände", "links", "rechts", "Stoß", "Eiskaltes", "schwarz", "unten", "Tiefer", "tiefer", "Schiffsboden",
                           "Muscheln", "Messer", "Luft", "Zehn", "Zwanzig", "Dreißig", "Lunge", "brennt", "schreien", "Wasser", "oben",
                           "hustest", "lebst", "noch", "Befehl", "einmal", "Schlimmste", "Regeln", "dreihundert", "wieder", "spannt"]}
CHUNKS = make_chunks()

SEA = 620            # waterline
DECK = 400
HULL = [(40, DECK), (1010, 800), (820, 1000), (540, 1010)]   # right half bezier (mirrored)


def bez(p0, p1, p2, p3, k):
    a = (1 - k) ** 3; b = 3 * (1 - k) ** 2 * k; c = 3 * (1 - k) * k * k; d = k ** 3
    return (a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1])


def hull_pts(n=60):
    """outline from left deck corner down to keel and up to the right deck corner."""
    left = [bez((40, DECK), (70, 800), (260, 1000), (540, 1010), i / n) for i in range(n + 1)]
    right = [bez((540, 1010), (820, 1000), (1010, 800), (1040, DECK), i / n) for i in range(1, n + 1)]
    return left + right


HP = hull_pts()


def _off(pts, d):
    out = []
    for i, p in enumerate(pts):
        a = pts[max(0, i - 1)]; b = pts[min(len(pts) - 1, i + 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]
        L = math.hypot(tx, ty) or 1
        nx, ny = -ty / L, tx / L          # outward (left of travel = outside for this orientation)
        out.append((p[0] + nx * d, p[1] + ny * d))
    return out


ROPE = [p for p in _off(HP, 70)]
ROPE_UW = [p for p in ROPE if p[1] >= SEA]
# cumulative length for param
_cum = [0.0]
for a, b in zip(ROPE_UW, ROPE_UW[1:]):
    _cum.append(_cum[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
RLEN = _cum[-1]


def rope_at(s):
    """s 0..1 along the underwater part of the rope (left surface -> under keel -> right surface). returns point + tangent."""
    d = clamp(s) * RLEN
    for i in range(len(_cum) - 1):
        if _cum[i + 1] >= d:
            k = (d - _cum[i]) / max(1e-6, _cum[i + 1] - _cum[i])
            a, b = ROPE_UW[i], ROPE_UW[i + 1]
            return (lerp(a[0], b[0], k), lerp(a[1], b[1], k)), (b[0] - a[0], b[1] - a[1])
    a, b = ROPE_UW[-2], ROPE_UW[-1]
    return b, (b[0] - a[0], b[1] - a[1])


def hull(t, barn=1.0):
    d = "M %s %s " % HP[0] + " ".join("L %s %s" % (f(x), f(y)) for x, y in HP[1:]) + " Z"
    o = ['<path d="%s" fill="url(#xWood)" stroke="#ff2d55" stroke-width="3"></path>' % d]
    for k in range(1, 9):   # planks
        sub = [p for p in _off(HP, -k * 30) if p[1] > DECK + 10]
        o.append('<path d="M %s" stroke="#2a1608" stroke-width="3" fill="none" opacity="0.7"></path>' % " L ".join("%s %s" % (f(x), f(y)) for x, y in sub))
    o.append('<rect x="20" y="%s" width="1040" height="26" fill="#3a2010" stroke="#ff2d55" stroke-width="2"></rect>' % (DECK - 26))
    for x in range(40, 1060, 60):
        o.append('<rect x="%s" y="%s" width="10" height="40" fill="#3a2010"></rect>' % (x, DECK - 66))
    o.append('<rect x="20" y="%s" width="1040" height="10" fill="#4a2a14"></rect>' % (DECK - 70))
    # gun ports
    for x in range(140, 980, 120):
        o.append('<rect x="%s" y="%s" width="44" height="34" fill="#0a0406" stroke="#c0a060" stroke-width="2"></rect>' % (x, DECK + 70))
    # barnacles on the underwater part
    if barn > 0:
        r = random.Random(11)
        for i, (x, y) in enumerate(_off(HP, 6)):
            if y < SEA + 40:
                continue
            for j in range(2):
                bx = x + r.uniform(-14, 14); by = y + r.uniform(-6, 10)
                s = r.uniform(7, 15)
                o.append('<path d="M %s %s l %s %s l %s %s Z" fill="#cfd6d8" stroke="#6a7a80" stroke-width="1.5" opacity="%s"></path>' % (
                    f(bx - s), f(by), f(s), f(s * 1.4), f(s), f(-s * 1.4), f(barn)))
    return "".join(o)


def masts(t):
    o = []
    for x, h in ((300, 760), (620, 900), (880, 640)):
        o.append('<rect x="%s" y="%s" width="18" height="%s" fill="#3a2010" stroke="#ff2d55" stroke-width="2"></rect>' % (x - 9, DECK - 70 - h, h))
        for k, w in ((0.25, 300), (0.6, 340)):
            yy = DECK - 70 - h * (1 - k)
            o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#3a2010" stroke-width="10"></line>' % (x - w / 2, f(yy), x + w / 2, f(yy)))
            bill = 14 * math.sin(t * 1.5 + x)
            o.append('<path d="M %s %s Q %s %s %s %s L %s %s Q %s %s %s %s Z" fill="#d8ccb4" opacity="0.85" stroke="#8a7a60" stroke-width="2"></path>' % (
                x - w / 2 + 10, f(yy + 6), x, f(yy + 30 + bill), x + w / 2 - 10, f(yy + 6), x + w / 2 - 20, f(yy + h * 0.3), x, f(yy + h * 0.3 + 20 + bill), x - w / 2 + 20, f(yy + h * 0.3)))
    # Dutch flag
    fx, fy = 620, DECK - 70 - 900
    w = 10 * math.sin(t * 4)
    for i, c in enumerate(("#c8202d", "#f2f2f2", "#2a4a9a")):
        o.append('<path d="M %s %s q 40 %s 90 0 l 0 22 q -50 %s -90 0 Z" fill="%s"></path>' % (fx + 9, f(fy + i * 22), f(w), f(-w), c))
    return "".join(o)


def sea_bg(t, night=True):
    r = random.Random(5)
    o = ['<rect x="-1500" y="-2000" width="4080" height="%s" fill="url(#xSky)"></rect>' % (2000 + SEA)]
    for i in range(80):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-500, 1600)), f(r.uniform(-900, SEA - 80)), f(r.uniform(0.8, 2)), f(r.uniform(0.2, 0.7))))
    o.append('<circle cx="180" cy="-60" r="130" fill="#ff2d55" opacity="0.08" filter="url(#xBlur14)"></circle><circle cx="180" cy="-60" r="56" fill="#f2e6e6"></circle>')
    o.append('<rect x="-1500" y="%s" width="4080" height="3000" fill="url(#xDeep)"></rect>' % SEA)
    for i in range(8):   # light shafts
        x = -100 + i * 170 + 40 * math.sin(t * 0.5 + i)
        o.append('<path d="M%s %s L %s %s L %s 2200 L %s 2200 Z" fill="#7fd0ff" opacity="0.04"></path>' % (f(x), SEA, f(x + 50), SEA, f(x + 220), f(x + 100)))
    for i in range(50):
        x = r.uniform(-300, 1400); y0 = r.uniform(SEA, 2000)
        y = SEA + (y0 - SEA - t * 25 * r.uniform(0.5, 1.5)) % (2000 - SEA)
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#9fdcff" opacity="0.22"></circle>' % (f(x), f(y), f(r.uniform(1, 3))))
    return "".join(o)


def sea_top(t, op=0.3):
    d = "M-1500 %s " % SEA + " ".join("L %s %s" % (x, f(SEA + 7 * math.sin(x / 45 + t * 3))) for x in range(-600, 1700, 30)) + " L 2600 2600 L -1500 2600 Z"
    line = "M-600 %s " % SEA + " ".join("L %s %s" % (x, f(SEA + 7 * math.sin(x / 45 + t * 3))) for x in range(-600, 1700, 30))
    return '<path d="%s" fill="#06223a" opacity="%s"></path><path d="%s" fill="none" stroke="#bfe8ff" stroke-width="4" opacity="0.8"></path>' % (d, f(op), line)


def rope_line(k_left=1.0, k_right=1.0, glow=0.0):
    """the keel rope: left deck -> down -> under keel -> up -> right deck."""
    n = len(ROPE)
    pts = ROPE
    o = []
    mid = n // 2
    segL = pts[:mid + 1]; segR = pts[mid:][::-1]
    for seg, k in ((segL, k_left), (segR, k_right)):
        m = max(2, int(len(seg) * clamp(k)))
        if k <= 0:
            continue
        sub = seg[:m]
        d = "M %s" % " L ".join("%s %s" % (f(x), f(y)) for x, y in sub)
        if glow > 0:
            o.append('<path d="%s" stroke="#ff2a3d" stroke-width="14" fill="none" opacity="%s" filter="url(#glow)"></path>' % (d, f(glow)))
        o.append('<path d="%s" stroke="#d8b070" stroke-width="6" fill="none" stroke-dasharray="14 5"></path>' % d)
    # rope from deck corners down to the waterline start points
    return "".join(o)


def sailor_body(t, expr="scream", flail=1.0):
    """x-ray sailor with tied hands above the head; hands at (0,0)."""
    P = stand(0, 330 + 230, 1)
    P = {k: (v[0], v[1] - 330 - 230 + 330) for k, v in P.items()}   # hands area near 0
    P["hand"] = (6, 0); P["hand2"] = (-6, 4)
    P["elbow"] = (24, 70); P["elbow2"] = (-18, 74)
    kk = math.sin(t * 9) * flail
    P["knee"] = (P["knee"][0] + 18 * kk, P["knee"][1]); P["ankle"] = (P["ankle"][0] + 30 * kk, P["ankle"][1])
    P["knee2"] = (P["knee2"][0] - 18 * kk, P["knee2"][1]); P["ankle2"] = (P["ankle2"][0] - 30 * kk, P["ankle2"][1])
    body = character(P, 1, "victim", expr, hat="cap", t=t)
    body += '<circle cx="0" cy="2" r="12" fill="none" stroke="#d8b070" stroke-width="6"></circle>'
    return body, P


def sailor_at(t, s, expr="scream", flail=1.0, bub=True, lung=0.0):
    (x, y), (tx, ty) = rope_at(s)
    a = math.degrees(math.atan2(tx, -ty))
    body, P = sailor_body(t, expr, flail)
    o = '<g transform="translate(%s %s) rotate(%s)">%s' % (f(x), f(y), f(a), body)
    if lung > 0:
        nx, ny = P["neck"]; hx, hy = P["hip"]
        o += '<ellipse cx="%s" cy="%s" rx="38" ry="52" fill="#ff2a3d" opacity="%s" filter="url(#glowBig)"></ellipse>' % (
            f(nx + 4), f(ny + 70), f(lung * (0.55 + 0.35 * math.sin(t * 12))))
    o += '</g>'
    hx, hy = P["head"]
    ar = math.radians(a)
    gx = x + hx * math.cos(ar) - hy * math.sin(ar); gy = y + hx * math.sin(ar) + hy * math.cos(ar)
    if bub:
        o += bubbles(t, gx + 10, gy, 14, 5, 25, 260)
    return o, (gx, gy), (x, y)


def world(t, s=None, expr="scream", flail=1.0, lung=0.0, rope_k=(1, 1), rope_glow=0.0, deck="", bub=True, barn=1.0):
    o = sea_bg(t) + masts(t) + hull(t, barn) + rope_line(rope_k[0], rope_k[1], rope_glow) + deck
    head = None
    if s is not None:
        so, head, hands = sailor_at(t, s, expr, flail, bub, lung)
        o += so
    o += sea_top(t, 0.28)
    return o, head


def crew(t, x, face, kind="exec", expr="stern", hat="hood", pose_=None):
    P = pose_ or stand(x, DECK - 26, face)
    return character(P, face, kind, expr, hat=hat, t=t)


# --------------------------- shots ---------------------------
HOOK_S = 0.5     # under the keel


def shot_hook(t, t0, t1):
    s_ = HOOK_S - 0.03 + 0.06 * clamp(t / 3.8)
    w, head = world(t, s_, "scream")
    (x, y), _ = rope_at(s_)
    k = ease(clamp((t - T["unter0"] + 0.15) / 0.8))
    z = lerp(2.5, 1.0, k)
    cx = lerp(x, 540, k); cy = lerp(y - 60, 640, k)
    over = pop_text("UNTER DEM SCHIFF!", 540, 1650, 110, t, T["unter0"] - 0.05, "#ff2a3d", glow=True)
    sh = 6 * math.sin(t * 43) * (1 - k)
    return w, (cx + sh, cy, z), over


def path_arrow(t, k):
    """animated dotted travel path along the rope."""
    pts = ROPE_UW[:max(2, int(len(ROPE_UW) * clamp(k)))]
    d = "M %s" % " L ".join("%s %s" % (f(x), f(y + 0)) for x, y in pts)
    o = '<path d="%s" stroke="#ff2a3d" stroke-width="8" fill="none" stroke-dasharray="4 16" stroke-linecap="round" filter="url(#glow)"></path>' % d
    if k > 0.05:
        (x, y), (tx, ty) = rope_at(clamp(k))
        a = math.degrees(math.atan2(ty, tx))
        o += '<g transform="translate(%s %s) rotate(%s)"><path d="M 0 0 L -30 -18 L -30 18 Z" fill="#ff2a3d"></path></g>' % (f(x), f(y), f(a))
    return o


def shot_question(t, t0, t1):
    u = t - t0
    k = clamp((t - T["hindurchgezogen"] + 0.4) / 1.3)
    w, _ = world(t, None)
    w += path_arrow(t, k)
    return w, (540, 560, 0.98), ""


def shot_navy(t, t0, t1):
    u = t - t0
    w, _ = world(t, None, barn=0.0)
    w += sea_top(t, 0.75)
    over = pop_text("HOLLAND · MARINE", 540, 1500, 100, t, T["hollaendische"], "#fff", dur=T["siebzehntes"] - T["hollaendische"])
    over += pop_text("17. JAHRHUNDERT", 540, 1500, 120, t, T["siebzehntes"], "#ff2a3d", glow=True)
    return w, (560, 120 + 20 * u, 0.85), over


def shot_officer(t, t0, t1):
    u = t - t0
    deck = crew(t, 360, 1, "victim", "fear", "cap")
    O = stand(700, DECK - 26, -1)
    O["elbow"] = (640, DECK - 280); O["hand"] = (560, DECK - 300)
    deck += character(O, -1, "judge", "stern", hat="cap", t=t)
    w, _ = world(t, None, deck=deck)
    over = stamp_red("WIDERSPROCHEN", t, T["widersprochen"] - 0.05, 1520, 100, 720)
    return w, (540, DECK - 250, 2.0), over


def shot_bind(t, t0, t1):
    u = t - t0
    kl = clamp((t - T["links"] + 0.3) / 0.6); kr = clamp((t - T["rechts"] + 0.3) / 0.6)
    glow = 0.6 + 0.4 * math.sin(t * 8)
    if t < T["links"] - 0.3:
        # hands being tied on deck
        P = stand(540, DECK - 26, 1)
        P["elbow"] = (566, DECK - 250); P["hand"] = (548, DECK - 340); P["elbow2"] = (520, DECK - 250); P["hand2"] = (536, DECK - 336)
        deck = character(P, 1, "victim", "fear", hat="cap", t=t)
        deck += '<circle cx="542" cy="%s" r="14" fill="none" stroke="#d8b070" stroke-width="7"></circle>' % (DECK - 338)
        E = stand(650, DECK - 26, -1); E["hand"] = (575, DECK - 330 + 8 * math.sin(t * 10)); E["elbow"] = (620, DECK - 260)
        deck += character(E, -1, "exec", "stern", hat="hood", t=t)
        w, _ = world(t, None, deck=deck, rope_k=(0, 0))
        return w, (580, DECK - 230, 2.1), pop_text("GEFESSELT", 540, 1560, 120, t, T["haende"] - 0.1, "#ff2a3d", glow=True)
    w, _ = world(t, None, rope_k=(kl, kr), rope_glow=glow * 0.8)
    over = pop_text("LINKS", 300, 1500, 100, t, T["links"] - 0.05, "#fff", glow=True)
    over += pop_text("RECHTS", 780, 1500, 100, t, T["rechts"] - 0.05, "#fff", glow=True)
    over += pop_text("UNTER DEM SCHIFF", 540, 1640, 96, t, T["unter1"], "#ff2a3d", glow=True)
    return w, (540, 600, 0.95), over


def shot_push(t, t0, t1):
    k = clamp((t - T["stoss"] + 0.05) / 0.45)
    vx = lerp(130, 40, k); vy = lerp(DECK - 26, SEA + 60, k * k)
    P = stand(vx, vy, -1)
    P["elbow"] = (vx - 10, vy - 260); P["hand"] = (vx - 4, vy - 340); P["elbow2"] = (vx + 10, vy - 255); P["hand2"] = (vx + 2, vy - 335)
    vic = rot(character(P, -1, "victim", "scream" if k > 0 else "fear", hat="cap", t=t), vx, vy - 200, -70 * k)
    E = stand(270, DECK - 26, -1)
    E["elbow"] = (220, DECK - 260); E["hand"] = (lerp(200, 150, clamp((t - T["stoss"] + 0.2) / 0.2)), DECK - 250)
    deck = character(E, -1, "exec", "stern", hat="hood", t=t)
    w, _ = world(t, None, deck=deck + (vic if k < 0.85 else ""))
    w += splash(t, 40, SEA, T["stoss"] + 0.35)
    over = pop_text("DER STOSS!", 540, 1560, 130, t, T["stoss"] - 0.05, "#ff2a3d", glow=True)
    return w, (200, 420, 1.6), over


def shot_cold(t, t0, t1):
    u = t - t0
    s_ = 0.03 + 0.05 * u / (t1 - t0)
    w, head = world(t, s_, "scream")
    (x, y), _ = rope_at(s_)
    over = '<rect width="1080" height="1920" fill="#4aa0ff" opacity="%s"></rect>' % f(0.18 * (1 - clamp((t - t0) / 1.2)))
    over += pop_text("EISKALT", 540, 1580, 140, t, T["eiskaltes"] - 0.05, "#9fdcff", glow=True, dur=T["schwarz"] - T["eiskaltes"] - 0.1)
    over += dark(0.8 * clamp((t - T["schwarz"]) / 0.4))
    return w, (x + 40, y - 40, 2.3), over


def shot_down(t, t0, t1):
    u = t - t0
    s_ = 0.08 + 0.24 * ease(u / (t1 - t0))
    w, head = world(t, s_, "fear")
    (x, y), _ = rope_at(s_)
    depth = 2 + 10 * ease(u / (t1 - t0))
    over = ('<g transform="translate(940 1100)"><rect x="-14" y="-360" width="28" height="720" rx="14" fill="#0a1424" stroke="#9fdcff" stroke-width="3"></rect>'
            '<circle cx="0" cy="%s" r="20" fill="#ff2a3d" filter="url(#glow)"></circle><text x="-40" y="%s" font-family="Anton" font-size="52" text-anchor="end" fill="#9fdcff">%dm</text></g>') % (
        f(-340 + 680 * (depth - 2) / 10), f(-320 + 680 * (depth - 2) / 10), int(depth))
    over += pop_text("TIEFER", 470, 1600, 120, t, T["tiefer0"], "#fff", glow=True, dur=T["tiefer1"] - T["tiefer0"] - 0.6)
    over += pop_text("IMMER TIEFER", 470, 1600, 110, t, T["tiefer1"] - 0.3, "#ff2a3d", glow=True)
    return w, (x + 20, y - 80, 1.7), over


def shot_hull(t, t0, t1):
    u = t - t0
    s_ = 0.36 + 0.1 * u / (t1 - t0)
    w, head = world(t, s_, "fear")
    (x, y), _ = rope_at(s_)
    gl = clamp((t - T["scharf"]) / 0.3)
    if gl > 0:   # sharp glints on the barnacles
        r = random.Random(int(t * 6))
        for i in range(8):
            px, py = HP[r.randint(30, 90)]
            if py > SEA:
                w += impact_star(px, py + 8, 0.6 * gl, 26)
    over = pop_text("MUSCHELN", 540, 1600, 130, t, T["muscheln"] - 0.05, "#cfd6d8", glow=True, dur=T["scharf"] - T["muscheln"])
    over += pop_text("SCHARF WIE MESSER", 540, 1600, 100, t, T["scharf"] - 0.05, "#ff2a3d", glow=True)
    z = 2.4 + 0.3 * ease(u / (t1 - t0))
    return w, (x - 30, y - 150, z), over


def shot_breath(t, t0, t1):
    u = t - t0
    s_ = 0.46 + 0.05 * u / (t1 - t0)
    w, head = world(t, s_, "fear", flail=0.3, bub=False)
    (x, y), _ = rope_at(s_)
    air = 1 - clamp((t - T["du_haeltst"]) / (T["deine"] + 0.6 - T["du_haeltst"]))
    sec = 0
    for key, v in (("zehn", 10), ("zwanzig", 20), ("dreissig", 30)):
        if t >= T[key] - 0.05:
            sec = v
    over = bar("LUFT", 240, 1700, 600, air, "#5ab0ff")
    if sec:
        over += '<g transform="translate(540 1520)"><rect x="-150" y="-78" width="300" height="110" rx="14" fill="#000" opacity="0.6" stroke="#9fdcff" stroke-width="4"></rect><text x="0" y="14" font-family="Anton" font-size="84" text-anchor="middle" fill="#9fdcff">0:%02d</text></g>' % sec
    return w, (x + 10, y - 120, 2.6), over


def shot_lung(t, t0, t1):
    u = t - t0
    s_ = 0.51 + 0.06 * u / (t1 - t0)
    scream = t >= T["schreien"] - 0.1
    w, head = world(t, s_, "scream", flail=1.4, lung=clamp((t - T["deine"]) / 0.4), bub=False)
    (x, y), _ = rope_at(s_)
    if scream:
        w += bubbles(t, head[0], head[1] + 20, 30, 9, 50, 420, T["schreien"] - 0.1, T["wasser1"] + 1.0)
    over = '<rect width="1080" height="1920" fill="#ff0030" opacity="%s"></rect>' % f(0.10 * (0.5 + 0.5 * math.sin(t * 20)))
    over += bar("LUFT", 240, 1700, 600, 0.06 * (1 - u / (t1 - t0)), "#5ab0ff")
    over += pop_text("DIE LUNGE BRENNT", 540, 1560, 110, t, T["brennt"] - 0.1, "#ff2a3d", glow=True, dur=T["schreien"] - T["brennt"])
    over += pop_text("NUR WASSER", 540, 1560, 120, t, T["wasser1"] - 0.1, "#9fdcff", glow=True)
    sh = 8 * math.sin(t * 47)
    return w, (x + sh, y - 120, 2.4), over


def shot_up(t, t0, t1):
    u = t - t0
    k = ease(clamp((t - T["reisst"]) / (T["oben"] - T["reisst"] + 0.05)))
    s_ = lerp(0.6, 1.0, k)
    w, head = world(t, s_, "scream", flail=1.6)
    (x, y), _ = rope_at(s_)
    w += splash(t, x, SEA, T["oben"])
    if t >= T["oben"]:   # out of the water, hanging at the surface
        pass
    over = pop_text("NACH OBEN!", 540, 1600, 120, t, T["reisst"], "#fff", glow=True)
    return w, (lerp(x, 900, k * 0.5), lerp(y - 80, 600, k * 0.6), lerp(1.9, 1.4, k)), over


def shot_cough(t, t0, t1):
    u = t - t0
    # hanging on the rope at the surface, right side of the ship
    hx, hy = 1105, SEA + 40
    body, P = sailor_body(t, "pain" if int(t * 3) % 2 else "scream", 0.3)
    w, _ = world(t, None, deck="")
    w += '<g transform="translate(%s %s) rotate(%s)">%s</g>' % (f(hx), f(hy - 330), f(-8 + 4 * math.sin(t * 2)), body)
    w += '<path d="M %s %s L %s %s" stroke="#d8b070" stroke-width="6"></path>' % (f(hx), f(hy - 330), 1040, DECK)
    w += sea_top(t, 0.6)
    # cough spray
    for c in (T["hustest"], T["hustest"] + 0.45):
        k = t - c
        if 0 <= k < 0.5:
            r = random.Random(int(c * 10))
            hxx, hyy = hx + 20, hy - 330 + P["head"][1] + 10
            for i in range(10):
                a = math.radians(r.uniform(-40, 30)); v = r.uniform(150, 320)
                w += '<circle cx="%s" cy="%s" r="5" fill="#bfe8ff" opacity="%s"></circle>' % (f(hxx + math.cos(a) * v * k), f(hyy + math.sin(a) * v * k + 300 * k * k), f(1 - k / 0.5))
    over = pop_text("DU LEBST…", 540, 1580, 120, t, T["lebst"] - 0.05, "#fff", glow=True, dur=T["noch0"] - T["lebst"] + 0.05)
    over += pop_text("NOCH.", 540, 1580, 150, t, T["noch0"], "#ff2a3d", glow=True)
    return w, (1060, SEA - 160, 2.0), over


def shot_again(t, t0, t1):
    u = t - t0
    O = stand(560, DECK - 26, -1)
    shout = t >= T["noch1"] - 0.1
    O["elbow"] = (500, DECK - 300); O["hand"] = (430 if shout else 470, DECK - 380 if shout else DECK - 300)
    deck = character(O, -1, "judge", "scream" if shout else "stern", hat="cap", t=t)
    w, _ = world(t, None, deck=deck)
    over = pop_text("„NOCH EINMAL!“", 540, 1560, 140, t, T["noch1"] - 0.05, "#ff2a3d", "Pirata One", glow=True)
    z = 2.4 if not shout else 2.4 + 0.5 * ease(clamp((t - T["noch1"]) / 0.3))
    return w, (560, DECK - 250, z), over


def shot_rules(t, t0, t1):
    u = t - t0
    w = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#060204"></rect>'
    over = pop_text("DAS SCHLIMMSTE?", 540, 560, 120, t, T["schlimmste"] - 0.1, "#fff", glow=True)
    if t >= T["regeln"] - 0.3:
        k = back_out(clamp((t - T["regeln"] + 0.3) / 0.3))
        over += ('<g transform="translate(540 1000) scale(%s) rotate(-3)"><rect x="-300" y="-240" width="600" height="480" fill="#d8c49a" stroke="#6a4a2a" stroke-width="6"></rect>'
                 '<text x="0" y="-160" font-family="Pirata One" font-size="64" text-anchor="middle" fill="#3a1a0a">Artikelbrief</text>'
                 '<text x="0" y="-100" font-family="Pirata One" font-size="40" text-anchor="middle" fill="#3a1a0a">der Marine</text>%s</g>') % (
            f(k), "".join('<line x1="-240" y1="%s" x2="%s" y2="%s" stroke="#5a3a1a" stroke-width="5" opacity="0.5"></line>' % (-40 + i * 40, 240 - (i % 3) * 60, -40 + i * 40) for i in range(6)))
        over += '<g transform="translate(540 1000) rotate(-3)"><rect x="-260" y="30" width="520" height="56" fill="none" stroke="#ff2a3d" stroke-width="6" opacity="%s"></rect></g>' % f(clamp((t - T["regeln"]) / 0.3))
    if t >= T["dreihundert"] - 0.2:
        n = int(300 * ease(clamp((t - T["dreihundert"] + 0.2) / 1.0)))
        over += '<g transform="translate(540 1600)"><text x="0" y="0" font-family="Anton" font-size="150" text-anchor="middle" fill="#ff2a3d" filter="url(#glowBig)">%d JAHRE</text></g>' % n
    return w, (540, 960, 1.0), over


def shot_loop(t, t0, t1):
    # thrown in again, then back to the opening picture under the keel
    if t < T["meer_end"] + 0.4:
        k = clamp((t - t0) / (T["meer_end"] + 0.4 - t0))
        vx = lerp(110, 40, k); vy = lerp(DECK - 26, SEA + 60, k * k)
        P = stand(vx, vy, -1)
        P["elbow"] = (vx - 10, vy - 260); P["hand"] = (vx - 4, vy - 340); P["elbow2"] = (vx + 10, vy - 255); P["hand2"] = (vx + 2, vy - 335)
        vic = rot(character(P, -1, "victim", "scream", hat="cap", t=t), vx, vy - 200, -70 * k)
        w, _ = world(t, None, deck=vic if k < 0.85 else "")
        w += splash(t, 40, SEA, T["meer_end"])
        return w, (200, 440, 1.5), ""
    k = clamp((t - T["meer_end"] - 0.4) / (t1 - T["meer_end"] - 0.4))
    s_ = HOOK_S - 0.08 + 0.05 * k
    w, head = world(t, s_, "scream", rope_glow=0.7 if t > T["spannt"] else 0.0)
    (x, y), _ = rope_at(s_)
    return w, (x, y - 60, lerp(2.2, 2.5, ease(k))), pop_text("UND WIEDER…", 540, 1650, 110, t, T["spannt"], "#ff2a3d", glow=True)


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["hollaendische"] - 0.1, shot_navy), (T["du_hast"] - 0.1, shot_officer),
    (T["sie_fesseln"] - 0.1, shot_bind), (T["dann0"] - 0.1, shot_push), (T["eiskaltes"] - 0.1, shot_cold), (T["das_seil"] - 0.1, shot_down),
    (T["ueber"] - 0.1, shot_hull), (T["du_haeltst"] - 0.1, shot_breath), (T["deine"] - 0.1, shot_lung), (T["dann1"] - 0.1, shot_up),
    (T["hustest"] - 0.3, shot_cough), (T["und_dann"] - 0.1, shot_again), (T["schlimmste"] - 0.15, shot_rules), (T["sie_end"] - 0.1, shot_loop),
]

def counter(t):
    return ""


def shake(t):
    dx = dy = 0.0
    for ti, s in IMPACTS:
        if 0 <= t - ti < 0.45:
            a = 28 * s * math.exp(-(t - ti) * 9)
            dx += a * math.sin((t - ti) * 95)
            dy += a * math.cos((t - ti) * 77)
    return dx, dy


def flash(t):
    op = 0.0
    for ti, s in IMPACTS:
        if 0 <= t - ti < 0.2 and ti > 0.9:
            op = max(op, s * 0.55 * (1 - (t - ti) / 0.2))
    return op


def frame(t):
    idx = max(i for i, (ts, _) in enumerate(SHOTS) if t >= ts)
    t0, fn = SHOTS[idx]
    t1 = SHOTS[idx + 1][0] if idx + 1 < len(SHOTS) else DUR
    r = fn(t, t0, t1)
    world, (cx, cy, z) = r[0], r[1]
    over = r[2] if len(r) > 2 else ""
    sx, sy = shake(t)
    # quick zoom punch at shot start
    punch = 1 + 0.06 * (1 - ease((t - t0) / 0.25))
    z *= punch
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__"]
    out.append('<rect width="1080" height="1920" fill="#070303"></rect>')
    out.append('<g transform="translate(%s %s) scale(%s) translate(%s %s)">%s</g>' % (f(540 + sx), f(960 + sy), f(z), f(-cx), f(-cy), world))
    out.append('<rect width="1080" height="1920" fill="url(#vig)"></rect>')
    out.append('<rect y="0" width="1080" height="520" fill="url(#fadeTop)"></rect>')
    fo = flash(t)
    if fo > 0:
        out.append('<rect width="1080" height="1920" fill="#ffe8e0" opacity="%s"></rect>' % f(fo))
    # chrome
    out.append('<text x="540" y="1840" font-family="RC" font-weight="700" font-size="30" letter-spacing="2" text-anchor="middle" fill="#fff" opacity="0.45">@dunkle.chronik</text>')
    out.append(counter(t))
    out.append(over)
    out.append(subtitles(t))
    out.append("</svg>")
    return "".join(out).replace("__DEFS__", DEFS.replace("__GRADS__", grad_defs()), 1)


if __name__ == "__main__":
    n = int(DUR * FPS)
    only = sys.argv[3] if len(sys.argv) > 3 else None
    with open(OUT, "w") as fh:
        if only:
            for ts in only.split(","):
                fh.write(json.dumps(frame(float(ts))) + "\n")
        else:
            for i in range(n):
                fh.write(json.dumps(frame(i / FPS)) + "\n")
    print("frames", n if not only else len(only.split(",")))
