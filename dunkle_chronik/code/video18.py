"""Dunkle Chronik Nr. 18 - Kielholen. Writes one SVG per frame (JSON lines)."""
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
    ("ziehen0", "ZIEHEN", 0.26), ("schiff0", "SCHIFF", 1.3), ("wasser0", "WASSER", 2.58), ("seil0", "SEIL", 3.62), ("wie", "Wie", 4.34),
    ("kiel", "kielgeholt", 5.3), ("auf", "Auf", 6.66), ("jahr", "1650", 7.89), ("du", "Du", 9.09), ("kapitaen0", "Kapitän", 10.93),
    ("gehorcht", "gehorcht", 11.57), ("fesseln", "fesseln", 12.37), ("haende", "Hände", 13.25), ("seil1", "Seil", 13.81), ("seite0", "Seite", 16.13),
    ("die", "Die", 17.17), ("mannschaft", "Mannschaft", 17.65), ("stossen", "stoßen", 19.16), ("meer", "Meer", 20.2), ("eiskaltes", "Eiskaltes", 20.76),
    ("rumpf", "Rumpf", 23.08), ("muscheln", "Muscheln", 23.64), ("messer", "Messer", 24.92), ("luft", "Luft", 26.28), ("zehn", "Zehn", 26.79),
    ("zwanzig", "Zwanzig", 27.84), ("dreissig", "Dreißig", 28.47), ("herz", "Herz", 30.0), ("auf2", "Auf", 30.39), ("hoch", "hoch", 31.91),
    ("keuchst", "keuchst", 32.48), ("brennt", "brennt", 33.76), ("und_der", "Und", 34.23), ("ruft", "ruft", 35.12), ("noch", "Noch", 35.67),
    ("viele", "Viele", 36.72), ("ertranken", "ertranken", 38.48), ("und_das", "Und", 39.52), ("schlimmste", "Schlimmste", 39.84),
    ("wirklich", "wirklich", 41.1), ("marine", "Marine", 42.3), ("jh", "Jahrhundert", 44.06), ("man", "Man", 44.7), ("kielholen", "Kielholen", 45.91)]:
    T[key] = wn(word, ap)
T["loop"] = WORDS[-1]["e"] + 0.3

IMPACTS = [(T["ziehen0"], 0.5), (T["wasser0"], 0.5), (T["gehorcht"], 0.4), (T["meer"], 0.9), (T["rumpf"], 0.5), (T["muscheln"], 0.4),
           (T["luft"], 0.4), (T["zehn"], 0.3), (T["zwanzig"], 0.4), (T["dreissig"], 0.5), (T["hoch"], 0.5), (T["noch"], 0.8), (T["kielholen"], 0.7), (T["loop"], 0.5)]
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



# ================= Kielholen shots (x-ray) =================
KEY = {w.lower() for w in ["SCHIFF", "WASSER", "SEIL", "kielgeholt", "1650", "Kapitän", "gehorcht", "fesseln", "Seil", "Mannschaft", "Meer",
                           "Eiskaltes", "Rumpf", "Muscheln", "Messer", "Luft", "Zehn", "Zwanzig", "Dreißig", "Herz", "brennt", "einmal",
                           "überlebt", "ertranken", "Schlimmste", "wirklich", "Kielholen"]}
CHUNKS = make_chunks()

SURF = 700          # water surface y
BANK_X = 260        # river bank edge (land at x < BANK_X)
DEFS14 = ('<defs><linearGradient id="wDeep" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b6a8a"></stop><stop offset="0.45" stop-color="#0b3346"></stop><stop offset="1" stop-color="#020a10"></stop></linearGradient>'
          '<linearGradient id="wSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0c22"></stop><stop offset="1" stop-color="#4a2a4a"></stop></linearGradient>'
          '<radialGradient id="wLight" cx="50%" cy="0%" r="80%"><stop offset="0" stop-color="#bfefff" stop-opacity="0.55"></stop><stop offset="1" stop-color="#bfefff" stop-opacity="0"></stop></radialGradient></defs>')


def curled(x, y, face=1, sway=0.0):
    """hog-tied crouch: right hand to left foot, left hand to right foot (crossed). hip at (x,y)."""
    s = sway
    P = {"hip": (x, y), "neck": (x + 40 * face, y - 160), "shoulder": (x + 38 * face, y - 145), "head": (x + 78 * face + 4 * s, y - 214),
         "knee": (x + 110 * face, y - 40 + 4 * s), "ankle": (x + 40 * face, y + 70), "knee2": (x + 96 * face, y - 30 - 4 * s), "ankle2": (x + 22 * face, y + 74),
         "elbow": (x + 64 * face, y - 60), "hand": (x + 30 * face, y + 64), "elbow2": (x + 30 * face, y - 64), "hand2": (x + 44 * face, y + 62)}
    return P


def underwater(t, light=1.0):
    r = random.Random(7)
    o = [DEFS14, '<rect x="-1500" y="-1500" width="4080" height="%s" fill="url(#wSky)"></rect>' % (1500 + SURF)]
    o.append('<rect x="-1500" y="%s" width="4080" height="4000" fill="url(#wDeep)"></rect>' % SURF)
    o.append('<ellipse cx="540" cy="%s" rx="1100" ry="900" fill="url(#wLight)" opacity="%s"></ellipse>' % (SURF, f(light)))
    for i in range(9):
        x = -200 + i * 180 + 50 * math.sin(t * 0.6 + i)
        o.append('<path d="M%s %s L %s %s L %s 2600 L %s 2600 Z" fill="#bfefff" opacity="%s"></path>' % (f(x), SURF, f(x + 60), SURF, f(x + 260), f(x + 120), f(0.05 * light)))
    for i in range(60):
        x = r.uniform(-400, 1500); y0 = r.uniform(SURF, 2400)
        y = SURF + (y0 - SURF - t * 30 * r.uniform(0.5, 1.5)) % (2400 - SURF)
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#bfefff" opacity="0.25"></circle>' % (f(x), f(y), f(r.uniform(1, 3.5))))
    # river bed weeds
    for i in range(16):
        x = -300 + i * 110
        sw = 25 * math.sin(t * 1.5 + i)
        o.append('<path d="M%s 2300 Q %s 2150 %s %s" stroke="#1d5a3a" stroke-width="10" fill="none" stroke-linecap="round"></path>' % (x, f(x + sw), f(x + sw * 1.6), 2000 + (i * 37) % 120))
    return "".join(o)


def surface(t, op=0.35):
    d = "M-1500 %s " % SURF + " ".join("L %s %s" % (x, f(SURF + 8 * math.sin(x / 50 + t * 3))) for x in range(-800, 1900, 30)) + " L 2600 4000 L -1500 4000 Z"
    line = "M-800 %s " % SURF + " ".join("L %s %s" % (x, f(SURF + 8 * math.sin(x / 50 + t * 3))) for x in range(-800, 1900, 30))
    return '<path d="%s" fill="#0a3a52" opacity="%s"></path><path d="%s" fill="none" stroke="#d8f4ff" stroke-width="5" opacity="0.85"></path>' % (d, f(op), line)


def village(t):
    o = [DEFS14, '<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#wSky)"></rect>']
    o.append('<circle cx="820" cy="420" r="70" fill="#f2e6e6" opacity="0.9"></circle>')
    o.append(church_tower(560, 1180, 1.2))
    for i, x in enumerate((-260, 30, 820, 1100)):
        o.append(fachwerk_house(x, 1180, 300, 330, seed=i, lit=(0, 2)))
    o.append('<rect x="-1500" y="1180" width="4080" height="2000" fill="#241a20"></rect>')
    o.append(cobbles(1180, 2200, -600, 1700, 3))
    return "".join(o)


def bank_scene(t, crowd=True):
    """river cross-section: land on the left, water on the right."""
    o = underwater(t, 0.8)
    # land block
    o += '<path d="M -1500 %s L %s %s L %s 2600 L -1500 2600 Z" fill="#2a1e18" stroke="#ff2d55" stroke-width="3"></path>' % (SURF - 60, BANK_X, SURF - 60, BANK_X - 160)
    o += '<path d="M -1500 %s L %s %s" stroke="#3a6a2a" stroke-width="14"></path>' % (SURF - 62, BANK_X, SURF - 62)
    if crowd:
        o += crowd_bank(t, [-520, -400, -280, -160, -40, 80, 190], SURF - 60, 0.95, torches=True, point=True, shout=True, seed=6)
    return o


# --------------------------- shots ---------------------------




# ---------------- ship props ----------------
DECK = 520           # deck height
KEEL = 1060          # keel depth
HULL_L, HULL_R = 60, 1020


def hull_path():
    return ("M %s %s L %s %s C %s %s %s %s %s %s L %s %s C %s %s %s %s %s %s Z" % (
        HULL_L - 40, DECK - 60, HULL_R + 60, DECK - 90, HULL_R + 20, DECK + 200, HULL_R - 80, KEEL - 40, 780, KEEL,
        300, KEEL, 180, KEEL - 40, HULL_L - 20, DECK + 220, HULL_L - 40, DECK - 60))


def hull_y(x):
    """bottom of hull at x (approx)"""
    if x < 300:
        return lerp(DECK + 100, KEEL - 30, clamp((x - HULL_L) / 240))
    if x > 780:
        return lerp(KEEL - 30, DECK + 100, clamp((x - 780) / 240))
    return KEEL


def ship(t, flag=False, glow_rope=0.0, rope=True, barn_glow=0.0, tilt=0.0, pull=1.0, haul=True):
    o = ['<g transform="rotate(%s 540 %s)">' % (f(tilt + 1.2 * math.sin(t * 0.9)), DECK)]
    # mast + sails
    o.append('<rect x="520" y="-700" width="30" height="%s" fill="#4a2e18"></rect>' % (DECK + 700))
    o.append('<path d="M 300 -560 Q 540 -470 780 -560 L 760 -60 Q 540 0 320 -60 Z" fill="#d8ccb0" opacity="0.9" stroke="#ff2d55" stroke-width="3"></path>')
    o.append('<path d="M 280 -580 L 800 -580 M 300 -60 L 780 -60" stroke="#4a2e18" stroke-width="14"></path>')
    if flag:
        for i, c in enumerate(("#c8102e", "#ffffff", "#21468b")):
            o.append('<path d="M 550 %s q 60 %s 130 0 l 0 40 q -70 %s -130 0 Z" fill="%s"></path>' % (-760 + i * 40, f(10 * math.sin(t * 4)), f(10 * math.sin(t * 4 + 1)), c))
    else:
        o.append('<path d="M 550 -760 q 60 %s 130 0 l 0 70 q -70 %s -130 0 Z" fill="#1a1a1a" stroke="#ff2d55" stroke-width="2"></path>' % (f(10 * math.sin(t * 4)), f(10 * math.sin(t * 4 + 1))))
    # hull
    o.append('<path d="%s" fill="#5a3a20" stroke="#ff2d55" stroke-width="4"></path>' % hull_path())
    for i in range(5):
        y = DECK - 30 + i * 70
        o.append('<path d="M %s %s L %s %s" stroke="#3a2410" stroke-width="5" opacity="0.8"></path>' % (HULL_L, y, HULL_R, y - 20))
    for i in range(6):
        o.append('<rect x="%s" y="%s" width="44" height="34" fill="#1a1008" stroke="#c8a070" stroke-width="3"></rect>' % (170 + i * 120, DECK + 30))
    o.append('<path d="M %s %s L %s %s" stroke="#7a5a30" stroke-width="16"></path>' % (HULL_L - 40, DECK - 62, HULL_R + 60, DECK - 92))  # rail
    # barnacles under the hull
    r = random.Random(5)
    for i in range(46):
        x = r.uniform(230, 850); y = hull_y(x) - 4
        s = r.uniform(8, 16)
        o.append('<path d="M %s %s L %s %s L %s %s Z" fill="#cfc8b8" stroke="#6a6458" stroke-width="2"></path>' % (f(x - s), f(y), f(x), f(y + s * 1.3), f(x + s), f(y)))
    if barn_glow > 0:
        o.append('<path d="M 230 %s L 850 %s" stroke="#ff2a3d" stroke-width="30" opacity="%s" filter="url(#glow)"></path>' % (KEEL + 10, KEEL + 10, f(barn_glow)))
    o.append('</g>')
    if rope:
        o.append(keel_rope(glow_rope, 1.0, -t * 160 * pull))
        if haul:
            o.append(haulers(t, [1000, 900, 800, 700], 1, pull))
            o.append(feeder(t, 70, pull))
    return "".join(o)


ROPE_PTS = [(-40, DECK - 70), (HULL_L - 60, DECK + 120), (200, KEEL + 40), (540, KEEL + 50), (880, KEEL + 40), (HULL_R + 70, DECK + 120), (HULL_R + 110, DECK - 90)]


def rope_at(p):
    """point on keel rope, p 0..1"""
    n = len(ROPE_PTS) - 1
    k = min(n - 1e-6, max(0, p * n)); i = int(k); u = k - i
    a, b = ROPE_PTS[i], ROPE_PTS[i + 1]
    return (lerp(a[0], b[0], u), lerp(a[1], b[1], u)), math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))


def keel_rope(glow=0.0, upto=1.0, off=0.0):
    pts = [rope_at(i / 60 * upto)[0] for i in range(61)]
    d = "M " + " L ".join("%s %s" % (f(x), f(y)) for x, y in pts)
    o = ''
    if glow > 0:
        o += '<path d="%s" stroke="#ff2a3d" stroke-width="18" fill="none" opacity="%s" filter="url(#glow)"></path>' % (d, f(glow))
    o += '<path d="%s" stroke="#d8b070" stroke-width="7" fill="none" stroke-dasharray="14 5" stroke-dashoffset="%s"></path>' % (d, f(off))
    return o


ROPE_Y = DECK - 64 - 235


def hauler_pose(x, face, ph, pull):
    lean = 34 * pull
    y = DECK - 64
    P = stand(x, y, face)
    P["ankle"] = (x + 60 * face, y - 10); P["knee"] = (x + 40 * face, y - 105)
    P["ankle2"] = (x - 50 * face, y - 10); P["knee2"] = (x - 30 * face, y - 110)
    P["hip"] = (x - 6 * face * pull, y - 190)
    P["neck"] = (x - lean * face, y - 355); P["shoulder"] = (x - lean * face, y - 338); P["head"] = (x - (lean + 6) * face, y - 415)
    a = math.sin(ph) * pull
    P["hand"] = (x + (52 + 34 * a) * face, ROPE_Y); P["hand2"] = (x + (52 - 34 * a) * face + 30 * face, ROPE_Y)
    sx, sy = P["shoulder"]
    P["elbow"] = ((sx + P["hand"][0]) / 2 - 6 * face, (sy + ROPE_Y) / 2 + 28); P["elbow2"] = ((sx + P["hand2"][0]) / 2, (sy + ROPE_Y) / 2 + 24)
    return P


def haulers(t, xs, face=1, pull=1.0, expr="scream"):
    """sailors hauling the keel rope on the deck (rope comes over the rail on the right)."""
    rail = (HULL_R + 70, DECK - 96)
    o = ['<path d="M %s %s L %s %s L %s %s" stroke="#d8b070" stroke-width="8" fill="none" stroke-dasharray="14 5" stroke-dashoffset="%s"></path>' % (
        f(HULL_R + 110), f(DECK - 90), f(rail[0]), f(ROPE_Y), f(min(xs) - 120), f(ROPE_Y + 30), f(-t * 160 * pull))]
    for i, x in enumerate(xs):
        P = hauler_pose(x, face, t * 7 * (0.4 + 0.6 * pull) + i * 1.3, max(0.15, pull))
        o.append(character(P, face, "crowd", expr if pull > 0.5 else "stern", hat="cap" if i % 2 else "gugel", t=t))
    # coiled slack behind them
    cx = min(xs) - 150
    for k in range(3):
        o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="none" stroke="#c8a070" stroke-width="6"></ellipse>' % (f(cx), DECK - 70 - k * 8, 60 - k * 10, 14))
    return "".join(o)


def feeder(t, x, pull=1.0):
    """executioner at the left rail feeding the rope down."""
    E = stand(x, DECK - 64, -1)
    hy = ROPE_Y + 60 + 20 * math.sin(t * 5) * pull
    E["elbow"] = (x - 40, DECK - 300); E["hand"] = (x - 80, hy); E["elbow2"] = (x - 30, DECK - 290); E["hand2"] = (x - 70, hy + 30)
    o = '<path d="M %s %s L %s %s" stroke="#d8b070" stroke-width="7" stroke-dasharray="14 5" stroke-dashoffset="%s"></path>' % (f(x - 75), f(hy), -40, DECK - 70, f(-t * 160 * pull))
    return o + character(E, -1, "exec", "stern", t=t)


def sea(t, light=1.0):
    o = underwater(t, light)
    return o


def sailor(t, expr="scream", tied=True, limp=0.0):
    """x-ray sailor, origin at hands (tied above head)."""
    P = stand(0, 470, 1)
    if tied:
        P["elbow"] = (24, 120); P["hand"] = (6, 10); P["elbow2"] = (-18, 124); P["hand2"] = (-4, 14)
    kick = (1 - limp) * 30 * math.sin(t * 9)
    P["knee"] = (P["knee"][0] + kick * 0.5, P["knee"][1]); P["ankle"] = (P["ankle"][0] + kick, P["ankle"][1])
    P["knee2"] = (P["knee2"][0] - kick * 0.5, P["knee2"][1]); P["ankle2"] = (P["ankle2"][0] - kick, P["ankle2"][1])
    o = character(P, 1, "victim", expr, t=t)
    o += '<path d="M -6 0 L 10 26" stroke="#d8b070" stroke-width="9"></path>'
    return o, P["head"]


def sailor_on_rope(t, p, expr="scream", s=1.0, limp=0.0, upright=0.0):
    (x, y), ang = rope_at(p)
    body, head = sailor(t, expr, True, limp)
    rot = lerp(ang + 90 if abs(ang) < 90 else ang - 90, -12 + 6 * math.sin(t * 3), upright)
    rot = lerp(-70 + 10 * math.sin(t * 4), -12 + 6 * math.sin(t * 3), upright) if True else rot
    g = '<g transform="translate(%s %s) rotate(%s) scale(%s)">%s</g>' % (f(x), f(y), f(rot), f(s), body)
    a = math.radians(rot)
    hx = x + s * (head[0] * math.cos(a) - head[1] * math.sin(a)); hy = y + s * (head[0] * math.sin(a) + head[1] * math.cos(a))
    return g, (hx, hy)


def crew(t, xs, shout=True, captain_x=None, cap_point=0.0, cap_expr="stern"):
    o = crowd_bank(t, xs, DECK - 64, 0.72, torches=False, point=True, shout=shout, seed=9)
    if captain_x is not None:
        C = stand(captain_x, DECK - 64, -1)
        C["elbow"] = (lerp(captain_x - 14, captain_x - 70, cap_point), lerp(DECK - 334, DECK - 380, cap_point))
        C["hand"] = (lerp(captain_x - 20, captain_x - 150, cap_point), lerp(DECK - 264, DECK - 420, cap_point))
        g = character(C, -1, "judge", cap_expr, t=t)
        hx, hy = C["head"]
        g += '<path d="M %s %s L %s %s L %s %s Q %s %s %s %s Z" fill="#1a1a22" stroke="#ffb21a" stroke-width="3"></path>' % (
            f(hx - 70), f(hy - 40), f(hx + 70), f(hy - 40), f(hx + 40), f(hy - 90), f(hx), f(hy - 120), f(hx - 40), f(hy - 90))
        o += '<g transform="translate(%s %s) scale(0.9) translate(%s %s)">%s</g>' % (f(captain_x), DECK - 64, f(-captain_x), -(DECK - 64), g)
    return o


def waves_top(t, op=0.3):
    return surface(t, op)


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    w = sea(t) + ship(t)
    p = 0.46 + 0.015 * t
    so, head = sailor_on_rope(t, p, "scream", 1.35, upright=1.0)
    w += so + bubbles(t, head[0] + 40, head[1], 28, 7, 50, 400) + waves_top(t, 0.2)
    k = ease(clamp((t - T["seil0"] + 0.2) / 0.9))
    z = lerp(3.3, 1.2, k)
    cx, cy = head[0] + 10, head[1] + lerp(30, 120, k)
    over = pop_text("UNTER DEM SCHIFF", 540, 1640, 104, t, T["seil0"] - 0.6, RED, glow=True)
    sh = 6 * math.sin(t * 41)
    return w, (cx + sh, cy, z), over


def shot_question(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = sea(t, 0.9) + ship(t, glow_rope=0.6 + 0.3 * math.sin(t * 8))
    so, head = sailor_on_rope(t, 0.4 + 0.1 * u, "scream", 0.9)
    w += so + waves_top(t, 0.25)
    over = pop_text("KIELGEHOLT?", 540, 1640, 140, t, T["kiel"] - 0.1, "#9fdcff", glow=True)
    return w, (540, 500, 0.62), over


def shot_sea(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = [DEFS14, '<rect x="-1500" y="-1500" width="4080" height="%s" fill="url(#wSky)"></rect>' % (1500 + SURF)]
    w.append('<circle cx="860" cy="-420" r="90" fill="#f2e6e6" opacity="0.9"></circle>')
    w.append('<rect x="-1500" y="%s" width="4080" height="3000" fill="url(#wDeep)"></rect>' % SURF)
    w.append(ship(t, rope=False))
    w.append(waves_top(t, 0.5))
    over = pop_text("AUF HOHER SEE", 540, 1600, 110, t, T["auf"] - 0.05, "#fff", glow=True)
    over += pop_text("UM 1650", 540, 1740, 120, t, T["jahr"] - 0.1, "#ffb21a", glow=True)
    return "".join(w), (540, lerp(150, 250, u), 0.55), over


def deck_bg(t):
    o = [DEFS14, '<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#wSky)"></rect>']
    o.append('<rect x="520" y="-700" width="30" height="1300" fill="#4a2e18"></rect>')
    o.append('<path d="M 280 -60 L 800 -60" stroke="#4a2e18" stroke-width="14"></path><path d="M 300 -560 Q 540 -470 780 -560 L 760 -60 Q 540 0 320 -60 Z" fill="#d8ccb0" opacity="0.6"></path>')
    o.append('<rect x="-1500" y="%s" width="4080" height="2000" fill="#4a3018"></rect>' % (DECK - 60))
    for i in range(-12, 30):
        o.append('<path d="M %s %s L %s 2000" stroke="#2a1a0a" stroke-width="4"></path>' % (i * 80, DECK - 60, i * 80 - 300))
    o.append('<path d="M -1500 %s L 2600 %s" stroke="#7a5a30" stroke-width="18"></path>' % (DECK - 230, DECK - 230))
    for i in range(-10, 26):
        o.append('<rect x="%s" y="%s" width="12" height="170" fill="#6a4a28"></rect>' % (i * 110, DECK - 230))
    return "".join(o)


def shot_deck(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = deck_bg(t)
    w += crew(t, [-200, -60], shout=False)
    V = stand(420, DECK - 64, 1)
    w += character(V, 1, "victim", "fear", t=t)
    pt = ease(clamp((t - T["kapitaen0"] + 0.2) / 0.3))
    w += crew(t, [], captain_x=720, cap_point=pt, cap_expr="stern")
    over = stamp_red("UNGEHORSAM!", t, T["gehorcht"] - 0.1, 1640, 110, 700)
    return w, (540, 220, lerp(1.15, 1.25, u)), over


def shot_bind(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    if t < T["seil1"] - 0.15:
        w = deck_bg(t)
        P = stand(460, DECK - 64, 1)
        P["elbow"] = (490, DECK - 290); P["hand"] = (476, DECK - 380); P["elbow2"] = (440, DECK - 290); P["hand2"] = (462, DECK - 376)
        w += character(P, 1, "victim", "fear", t=t)
        wrap = clamp((t - t0) / (T["seil1"] - 0.2 - t0))
        for k in range(int(1 + 4 * wrap)):
            w += '<ellipse cx="469" cy="%s" rx="22" ry="7" fill="none" stroke="#d8b070" stroke-width="6"></ellipse>' % (DECK - 392 + k * 7)
        E = stand(640, DECK - 64, -1)
        ang = t * 9
        E["elbow"] = (590, DECK - 300); E["hand"] = (480 + 26 * math.cos(ang), DECK - 385 + 14 * math.sin(ang))
        E["elbow2"] = (600, DECK - 280); E["hand2"] = (500 - 20 * math.cos(ang), DECK - 360 - 10 * math.sin(ang))
        w += character(E, -1, "exec", "stern", t=t)
        w += '<path d="M %s %s Q 560 %s 620 %s" stroke="#d8b070" stroke-width="6" fill="none"></path>' % (f(E["hand"][0]), f(E["hand"][1]), DECK - 250, DECK - 140)
        g = clamp((t - T["haende"] + 0.2) / 0.3)
        if g > 0:
            w += '<circle cx="469" cy="%s" r="46" fill="none" stroke="#ff2a3d" stroke-width="8" opacity="%s" filter="url(#glow)"></circle>' % (DECK - 380, f(g * (0.6 + 0.4 * math.sin(t * 10))))
        over = pop_text("HÄNDE GEFESSELT", 540, 1640, 110, t, T["haende"] - 0.1, "#fff", glow=True)
        return w, (540, DECK - 300, lerp(1.9, 2.2, u)), over
    k = clamp((t - T["seil1"] + 0.1) / (T["seite0"] + 0.6 - T["seil1"]))
    w = sea(t, 0.9) + ship(t, rope=False)
    w += keel_rope(0.8, ease(k), -t * 100)
    w += haulers(t, [1000, 900, 800, 700], 1, 0.8) + feeder(t, 70, 0.8)
    (x, y), _ = rope_at(ease(k))
    w += '<circle cx="%s" cy="%s" r="18" fill="#ff2a3d" filter="url(#glow)"></circle>' % (f(x), f(y))
    w += waves_top(t, 0.25)
    over = pop_text("VON SEITE ZU SEITE", 540, 1640, 96, t, T["seite0"] - 0.3, "#ffb21a", glow=True)
    return w, (540, 420, 0.62), over


def shot_push(t, t0, t1):
    k = clamp((t - T["stossen"] - 0.15) / 0.8)
    w = sea(t, 0.8) + ship(t, haul=False)
    w += haulers(t, [1000, 900, 800, 700], 1, 0.25, "grin")
    w += crowd_bank(t, [380, 500], DECK - 64, 0.72, torches=False, point=True, shout=True, seed=9)
    shove = clamp((t - T["stossen"] + 0.1) / 0.25)
    E = stand(260, DECK - 64, -1)
    E["elbow"] = (lerp(240, 200, shove), DECK - 290); E["hand"] = (lerp(230, 140, shove), DECK - 300)
    E["elbow2"] = (lerp(250, 210, shove), DECK - 270); E["hand2"] = (lerp(236, 150, shove), DECK - 270)
    E["neck"] = (lerp(256, 236, shove), DECK - 434); E["head"] = (lerp(250, 226, shove), DECK - 494)
    w += character(E, -1, "exec", "stern", t=t)
    x = lerp(110, -120, k); y = lerp(DECK - 64, SURF + 260, k * k)
    body, head = sailor(t, "fear" if k <= 0 else "scream", True, 0.0 if k > 0 else 1.0)
    w += '<g transform="translate(%s %s) rotate(%s) scale(0.82)">%s</g>' % (f(x), f(y - 390), f(lerp(0, -150, k)), body)
    w += waves_top(t, 0.3) + splash(t, -120, SURF, T["meer"] - 0.05)
    over = pop_text("DIE GANZE MANNSCHAFT", 540, 1600, 90, t, T["mannschaft"] - 0.2, "#fff", glow=True, dur=T["stossen"] - T["mannschaft"])
    over += stamp_red("INS MEER!", t, T["meer"] - 0.1, 1660, 130, 620)
    z = lerp(1.25, 0.95, ease(clamp((t - T["stossen"]) / 0.8)))
    return w, (lerp(330, 200, ease(clamp((t - T["stossen"]) / 0.8))), lerp(260, 420, ease(clamp((t - T["stossen"]) / 0.8))), z), over


def shot_haul(t, t0, t1):
    u = (t - t0) / max(0.1, t1 - t0)
    w = deck_bg(t)
    w += '<path d="M -1500 %s L 2600 %s" stroke="none"></path>' % (DECK, DECK)
    w += haulers(t, [900, 760, 620, 480], 1, 1.4)
    pt = 0.5 + 0.5 * math.sin(t * 6)
    w += crew(t, [], captain_x=250, cap_point=pt, cap_expr="scream")
    over = pop_text("ZIEHT!", 540, 1640, 170, t, t0 + 0.05, RED, glow=True)
    sh = 5 * math.sin(t * 37)
    return w, (650 + sh, DECK - 260, lerp(1.25, 1.4, u)), over


def shot_under(t, t0, t1):
    u = clamp((t - T["eiskaltes"]) / (T["zehn"] - T["eiskaltes"]))
    p = lerp(0.2, 0.47, u)
    bg = clamp((t - T["muscheln"] + 0.1) / 0.3) * (0.5 + 0.5 * math.sin(t * 9))
    w = sea(t, 0.9) + ship(t, barn_glow=bg)
    so, head = sailor_on_rope(t, p, "scream", 1.2, upright=0.0)
    w += so + bubbles(t, head[0] + 30, head[1], 30, 8, 60, 420) + waves_top(t, 0.2)
    air = 1 - clamp((t - T["eiskaltes"]) / (T["zehn"] + 3 - T["eiskaltes"]))
    over = '<rect width="1080" height="1920" fill="#4aa0ff" opacity="%s"></rect>' % f(0.25 * (1 - clamp((t - t0) / 0.8)))
    over += pop_text("EISKALT!", 540, 1580, 140, t, T["eiskaltes"] - 0.05, "#9fdcff", glow=True, dur=T["rumpf"] - T["eiskaltes"] - 0.15)
    over += pop_text("UNTER DEN RUMPF!", 540, 1580, 110, t, T["rumpf"] - 0.1, "#fff", glow=True, dur=T["muscheln"] - T["rumpf"] - 0.1)
    over += pop_text("SCHARF WIE MESSER", 540, 1580, 100, t, T["muscheln"] - 0.05, RED, glow=True, dur=T["luft"] - T["muscheln"] - 0.1)
    over += pop_text("KEINE LUFT!", 540, 1580, 130, t, T["luft"] - 0.1, RED, glow=True)
    over += bar("LUFT", 240, 1720, 600, air, "#5ab0ff")
    sh = 6 * math.sin(t * 47)
    return w, (head[0] + sh, head[1] + 60, lerp(1.4, 1.7, u)), over


def shot_count(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    p = lerp(0.47, 0.6, u)
    w = sea(t, lerp(0.8, 0.4, u)) + ship(t)
    so, head = sailor_on_rope(t, p, "scream" if t < T["dreissig"] else "pain", 1.2, limp=u * 0.6)
    w += so + bubbles(t, head[0] + 30, head[1], 16, 9, 40, 300) + waves_top(t, 0.2)
    beat = max(0, math.sin(t * 2 * math.pi * 1.6)) ** 8
    air = 1 - clamp((t - T["eiskaltes"]) / (T["zehn"] + 3 - T["eiskaltes"]))
    over = '<rect width="1080" height="1920" fill="#ff0020" opacity="%s"></rect>' % f(0.18 * beat * u + 0.1 * u)
    for key, lab, col in (("zehn", "10 SEK.", "#fff"), ("zwanzig", "20 SEK.", "#ffb21a"), ("dreissig", "30 SEK.", RED)):
        nxt = {"zehn": T["zwanzig"], "zwanzig": T["dreissig"], "dreissig": T["herz"] - 0.2}[key]
        over += pop_text(lab, 540, 1640, 190, t, T[key] - 0.05, col, glow=True, dur=nxt - T[key])
    over += pop_text("NUR DEIN HERZ", 540, 1640, 110, t, T["herz"] - 0.2, RED, glow=True)
    over += bar("LUFT", 240, 1780, 600, air, "#5ab0ff")
    return w, (head[0], head[1] + 60, lerp(1.7, 2.0, u)), over


def shot_up(t, t0, t1):
    k = clamp((t - t0) / 1.3)
    w = sea(t, 0.9) + ship(t, pull=lerp(1.6, 0.2, k), haul=False)
    w += haulers(t, [1000, 900, 800, 700], 1, lerp(1.6, 0.3, k)) + feeder(t, 70, 0.3)
    p = lerp(0.8, 0.985, ease(k))
    so, head = sailor_on_rope(t, p, "pain" if k >= 1 else "scream", 1.0, upright=1.0, limp=0.5)
    w += so + waves_top(t, 0.3) + splash(t, 1080, SURF, t0 + 0.6)
    for c in (T["keuchst"], T["keuchst"] + 0.5):
        kk = t - c
        if 0 <= kk < 0.5:
            r = random.Random(int(c * 10))
            for i in range(12):
                a = math.radians(r.uniform(-60, 20)); v = r.uniform(150, 340)
                w += '<circle cx="%s" cy="%s" r="6" fill="#bfe8ff" opacity="%s"></circle>' % (f(head[0] + 30 + math.cos(a) * v * kk), f(head[1] + 20 + math.sin(a) * v * kk + 300 * kk * kk), f(1 - kk / 0.5))
    over = pop_text("LUFT!", 540, 1600, 150, t, T["hoch"] - 0.1, "#9fdcff", glow=True)
    over += pop_text("DEINE HAUT BRENNT", 540, 1740, 90, t, T["brennt"] - 0.1, RED, glow=True)
    z = lerp(0.95, 1.5, ease(clamp((t - T["keuchst"] + 0.3) / 0.5)))
    return w, (lerp(880, head[0] - 60, ease(clamp((t - T["keuchst"] + 0.3) / 0.5))), lerp(380, head[1] + 120, ease(clamp((t - T["keuchst"] + 0.3) / 0.5))), z), over


def shot_again(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = deck_bg(t)
    w += haulers(t, [1250, 1130], 1, 0.3)
    K = kneel(330, DECK - 64, 1)
    w += character(shift_pose(K, 3 * math.sin(t * 38), 0), 1, "victim", "pain", t=t)
    pt = ease(clamp((t - T["ruft"] + 0.2) / 0.25))
    w += crew(t, [], captain_x=720, cap_point=pt, cap_expr="scream" if t > T["noch"] - 0.1 else "stern")
    grab = clamp((t - T["noch"] - 0.2) / 0.4)
    E = stand(lerp(-100, 200, grab), DECK - 64, 1)
    E["elbow"] = (E["shoulder"][0] + 50, DECK - 300); E["hand"] = (E["shoulder"][0] + 110, DECK - 280)
    w += character(E, 1, "exec", "stern", t=t)
    over = stamp_red("NOCH EINMAL!", t, T["noch"] - 0.1, 1640, 120, 760)
    return w, (520, 240, lerp(1.1, 1.3, u)), over


def shot_death(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = sea(t, 0.5) + ship(t)
    so, head = sailor_on_rope(t, 0.5, "dead" if t > T["ertranken"] - 0.1 else "pain", 1.1, limp=1.0)
    w += so + waves_top(t, 0.2)
    over = '<rect width="1080" height="1920" fill="#000" opacity="%s"></rect>' % f(0.2 + 0.2 * u)
    over += pop_text("VIELE STARBEN", 540, 1600, 120, t, T["viele"] + 0.2, "#fff", glow=True)
    over += pop_text("ERTRUNKEN", 540, 1740, 130, t, T["ertranken"] - 0.05, RED, glow=True)
    return w, (head[0], head[1] + 40, lerp(1.2, 1.5, u)), over


def shot_twist(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = [DEFS14, '<rect x="-1500" y="-1500" width="4080" height="%s" fill="url(#wSky)"></rect>' % (1500 + SURF)]
    w.append('<rect x="-1500" y="%s" width="4080" height="3000" fill="url(#wDeep)"></rect>' % SURF)
    w.append(ship(t, flag=True, rope=True))
    w.append(waves_top(t, 0.5))
    over = '<rect width="1080" height="1920" fill="#000" opacity="0.2"></rect>'
    over += pop_text("DAS SCHLIMMSTE?", 540, 1600, 116, t, T["schlimmste"] - 0.15, RED, glow=True, dur=T["wirklich"] - T["schlimmste"])
    over += pop_text("ES GAB ES WIRKLICH", 540, 1600, 100, t, T["wirklich"] - 0.3, "#fff", glow=True)
    over += pop_text("HOLLÄNDISCHE MARINE", 540, 1730, 84, t, T["marine"] - 0.3, "#ffb21a", glow=True)
    over += pop_text("17. JAHRHUNDERT", 540, 1840, 70, t, T["jh"] - 0.2, "#ffb21a", glow=True)
    return "".join(w), (540, lerp(-200, -60, u), lerp(0.62, 0.7, u)), over


def shot_end(t, t0, t1):
    if t >= T["loop"]:
        return shot_hook(t - T["loop"], 0, 1)
    u = (t - t0) / (t1 - t0)
    w = sea(t) + ship(t, glow_rope=0.6)
    so, head = sailor_on_rope(t, 0.47, "scream", 1.2)
    w += so + waves_top(t, 0.2)
    over = pop_text("MAN NANNTE ES:", 540, 1480, 90, t, T["man"] - 0.05, "#fff", glow=True)
    over += stamp_red("DAS KIELHOLEN", t, T["kielholen"] - 0.05, 1660, 120, 820)
    return w, (540, 900, lerp(0.75, 0.95, u)), over


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["auf"] - 0.1, shot_sea), (T["du"] - 0.1, shot_deck),
    (T["fesseln"] - 0.15, shot_bind), (T["die"] - 0.1, shot_push), (T["eiskaltes"] - 0.1, shot_under), (T["rumpf"] - 0.1, shot_haul), (T["muscheln"] - 0.1, shot_under),
    (T["zehn"] - 0.1, shot_count), (T["auf2"] - 0.1, shot_up), (T["und_der"] - 0.1, shot_again),
    (T["viele"] - 0.1, shot_death), (T["und_das"] - 0.1, shot_twist), (T["man"] - 0.1, shot_end),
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
