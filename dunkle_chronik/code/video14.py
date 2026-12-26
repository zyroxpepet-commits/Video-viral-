"""Dunkle Chronik Nr. 14 - Wasserprobe. Writes one SVG per frame (JSON lines)."""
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
    ("schwimmst0", "schwimmst", 0.42), ("hexe0", "Hexe", 1.86), ("wenn1", "WENN", 3.7), ("sinkst0", "SINKST", 4.34), ("stirbst", "STIRBST", 5.06),
    ("wie", "Wie", 6.1), ("wasser0", "Wasser", 8.58), ("deutschland", "Deutschland", 10.1), ("jahr", "1630", 10.9), ("nachbarin", "Nachbarin", 12.58),
    ("zeigt", "zeigt", 13.22), ("hexe2", "Hexe", 13.97), ("sie_fesseln", "Sie", 14.93), ("rechte", "rechte", 16.29), ("fuss0", "Fuß", 17.81),
    ("linke", "linke", 18.53), ("fuss1", "Fuß", 20.05), ("seil", "Seil", 20.93), ("bauch", "Bauch", 21.81), ("dann", "Dann", 22.29), ("fluss", "Fluss", 23.1),
    ("und_sie", "Und", 23.58), ("hinein", "hinein", 24.62), ("eiskaltes", "Eiskaltes", 25.18), ("schwimmen", "schwimmen", 27.5), ("atmen", "atmen", 28.7),
    ("am", "Am", 29.25), ("dorf", "Dorf", 30.85), ("warten", "warten", 31.89), ("sinkst1", "sinkst", 32.85), ("und_das", "Und", 33.49),
    ("schlimmste", "Schlimmste", 33.89), ("sinkst2", "Sinkst", 34.61), ("unschuldig", "unschuldig", 35.81), ("aber", "aber", 36.69),
    ("ertrunken", "ertrunken", 37.57), ("schwimmst2", "Schwimmst", 38.37), ("verbrannt", "verbrannt", 39.73), ("denn", "Denn", 40.45),
    ("regel", "Regel", 40.77), ("einfach", "einfach", 41.41)]:
    T[key] = wn(word, ap)

IMPACTS = [(T["hexe0"], 0.3), (T["sinkst0"], 0.5), (T["stirbst"], 0.8), (T["jahr"], 0.4), (T["hexe2"], 0.6), (T["fuss0"], 0.3), (T["fuss1"], 0.3),
           (T["hinein"], 0.8), (T["eiskaltes"], 0.5), (T["atmen"], 0.4), (T["unschuldig"], 0.4), (T["verbrannt"], 0.7)]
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



# ================= Wasserprobe shots — x-ray style, close framing =================
KEY = {w.lower() for w in ["schwimmst", "Hexe", "SINKST", "STIRBST", "Wasser", "Deutschland", "1630", "Nachbarin", "Hexe!", "fesseln", "rechte",
                           "linken", "linke", "rechten", "Seil", "Bauch", "Fluss", "hinein", "Eiskaltes", "schwimmen", "atmen", "Dorf", "sinkst",
                           "Schlimmste", "Sinkst", "unschuldig", "ertrunken", "Schwimmst", "verbrannt", "Regel", "einfach"]}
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


def victim(t, x, y, expr="scream", face=1, s=1.0, sway=1.0, glow_bind=0.0, belly=True, bub=True, tilt=0.0):
    P = curled(0, 0, face, math.sin(t * 6) * sway)
    body = character(P, face, "victim", expr, t=t, dress=True)
    # crossed ropes hand->foot
    ha, a2 = P["hand"], P["ankle2"]; hb, a1 = P["hand2"], P["ankle"]
    col = "#d8b070"
    for (p, q) in ((ha, a2), (hb, a1)):
        if glow_bind > 0:
            body += '<path d="M%s %s L %s %s" stroke="#ff2a3d" stroke-width="16" opacity="%s" filter="url(#glow)"></path>' % (f(p[0]), f(p[1]), f(q[0]), f(q[1]), f(glow_bind))
        body += '<path d="M%s %s L %s %s" stroke="%s" stroke-width="7" stroke-dasharray="10 4"></path>' % (f(p[0]), f(p[1]), f(q[0]), f(q[1]), col)
    if belly:
        hx, hy = P["hip"]; nx, ny = P["neck"]
        bx, by = (hx * 0.7 + nx * 0.3), (hy * 0.7 + ny * 0.3)
        body += '<ellipse cx="%s" cy="%s" rx="44" ry="14" fill="none" stroke="%s" stroke-width="8"></ellipse>' % (f(bx), f(by), col)
    o = '<g transform="translate(%s %s) rotate(%s) scale(%s)">%s</g>' % (f(x), f(y), f(tilt), f(s), body)
    hx, hy = P["head"]
    ar = math.radians(tilt)
    gx = x + s * (hx * math.cos(ar) - hy * math.sin(ar)); gy = y + s * (hx * math.sin(ar) + hy * math.cos(ar))
    bx = x + s * (0.7 * 0 + 0.3 * P["neck"][0]); by = y + s * (0.3 * P["neck"][1])
    if bub:
        o += bubbles(t, gx + 30 * face * s, gy + 10 * s, 16, 5, 30 * s, 220)
    return o, (gx, gy), (bx, by)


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


def rope_up(x, y, top_x=None, glow=0.0):
    tx = x - 40 if top_x is None else top_x
    o = ''
    if glow:
        o += '<path d="M%s %s Q %s %s %s %s" stroke="#ff2a3d" stroke-width="16" fill="none" opacity="%s" filter="url(#glow)"></path>' % (f(x), f(y), f(x - 30), f((y + SURF) / 2), f(tx), f(SURF - 400), f(glow))
    o += '<path d="M%s %s Q %s %s %s %s" stroke="#d8b070" stroke-width="7" fill="none" stroke-dasharray="14 5"></path>' % (f(x), f(y), f(x - 30), f((y + SURF) / 2), f(tx), f(SURF - 400))
    return o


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
def shot_hook(t, t0, t1):
    sink = ease(clamp((t - T["sinkst0"] + 0.2) / 1.4))
    x, y = 520, 1250 + 260 * sink
    w = underwater(t)
    vo, head, belly = victim(t, x, y, "scream", 1, 1.6, 1.4)
    w += rope_up(belly[0], belly[1], belly[0] - 60, glow=0.5 * sink)
    w += vo
    w += surface(t, 0.25)
    z = lerp(2.3, 1.25, ease(clamp((t - T["hexe0"] + 0.3) / 1.2)))
    cx = head[0] - 10; cy = head[1] + 120
    over = ""
    over += pop_text("DIE WASSERPROBE", 540, 1640, 110, t, T["wenn1"] - 0.05, "#9fdcff", glow=True, dur=T["stirbst"] - T["wenn1"])
    over += pop_text("SINKEN = TOD", 540, 1640, 130, t, T["stirbst"] - 0.05, RED, glow=True)
    sh = 6 * math.sin(t * 41)
    return w, (cx + sh, cy, z), over


def shot_question(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = bank_scene(t, crowd=False)
    vo, head, belly = victim(t, 620, 1150 + 40 * u, "fear", 1, 1.2, 0.6)
    w += rope_up(belly[0], belly[1], BANK_X - 60) + vo + surface(t, 0.25)
    over = pop_text("ALS HEXE INS WASSER", 540, 1640, 92, t, T["wie"] + 1.0, "#fff", glow=True)
    return w, (480, 1000, 0.85 + 0.08 * u), over


def shot_village(t, t0, t1):
    u = t - t0
    w = village(t)
    N = stand(300, 1500, 1)
    pt = ease(clamp((t - T["zeigt"] + 0.3) / 0.3))
    N["elbow"] = (lerp(316, 360, pt), lerp(1230, 1150, pt)); N["hand"] = (lerp(320, 430, pt), lerp(1300, 1120, pt))
    w += character(N, 1, "woman", "grin", hat="coif", t=t)
    V = stand(780, 1500, -1)
    w += character(V, -1, "victim", "fear", t=t, dress=True)
    over = pop_text("DEUTSCHLAND 1630", 540, 1640, 100, t, T["deutschland"] - 0.05, "#fff", glow=True, dur=T["nachbarin"] - T["deutschland"])
    over += pop_text("DIE NACHBARIN", 540, 1640, 100, t, T["nachbarin"] - 0.1, "#ffb21a", glow=True, dur=T["hexe2"] - T["nachbarin"])
    over += stamp_red("HEXE!", t, T["hexe2"] - 0.1, 1640, 150, 560)
    return w, (560, 1150, 1.05 + 0.03 * u), over


def shot_bind(t, t0, t1):
    w = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#0a0608"></rect><circle cx="540" cy="960" r="700" fill="#3a0a14" opacity="0.6" filter="url(#xBlur14)"></circle>'
    g = clamp((t - T["rechte"] + 0.2) / 0.4)
    vo, head, belly = victim(t, 470, 1060, "fear", 1, 2.1, 0.3, glow_bind=0.8 * g, belly=t >= T["seil"] - 0.1, bub=False)
    w += vo
    over = pop_text("RECHTE HAND → LINKER FUSS", 540, 1640, 76, t, T["rechte"] - 0.1, "#fff", glow=True, dur=T["linke"] - T["rechte"] - 0.1)
    over += pop_text("LINKE HAND → RECHTER FUSS", 540, 1640, 76, t, T["linke"] - 0.1, "#fff", glow=True, dur=T["seil"] - T["linke"] - 0.2)
    over += pop_text("SEIL UM DEN BAUCH", 540, 1640, 96, t, T["seil"] - 0.1, "#ffb21a", glow=True)
    return w, (540, 900, 1.0), over


def shot_river(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = [DEFS14, '<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#wSky)"></rect>',
         '<rect x="-1500" y="1180" width="4080" height="2000" fill="#2a1e18"></rect>']
    w.append('<path d="M 500 1180 L 2600 1180 L 2600 3000 L 300 3000 Z" fill="#0e4a66"></path>')
    for i in range(6):
        y = 1230 + i * 70
        w.append('<path d="M %s %s q 60 -12 120 0 t 120 0" stroke="#bfefff" stroke-width="4" fill="none" opacity="0.5"></path>' % (f(560 + i * 60 + 40 * math.sin(t * 2 + i)), y))
    w.append(crowd_bank(t, [-150, -20], 1480, 1.0, torches=True, seed=2))
    # two men carry the bound victim towards the water
    walk = lerp(-60, 260, u)
    for dx in (0, 260):
        P = stand(walk + dx, 1500, 1)
        P["elbow"] = (walk + dx + 30, 1240); P["hand"] = (walk + dx + 50, 1180)
        w.append(character(P, 1, "exec", "stern", hat="hood", t=t))
    vo, head, belly = victim(t, walk + 120, 1120, "scream", 1, 0.9, 1.0, bub=False, tilt=-10)
    w.append(vo)
    over = pop_text("ZUM FLUSS", 540, 1640, 120, t, T["dann"] - 0.05, "#9fdcff", glow=True)
    return "".join(w), (420, 1150, 1.0), over


def shot_throw(t, t0, t1):
    k = clamp((t - t0) / (T["hinein"] + 0.2 - t0))
    w = bank_scene(t, crowd=True)
    x = lerp(BANK_X - 80, 640, k); y = lerp(SURF - 380, SURF + 60, k * k) - 220 * math.sin(math.pi * k) * 0.6
    vo, head, belly = victim(t, x, y, "scream", 1, 1.0, 1.2, bub=k >= 1, tilt=lerp(0, 160, k))
    w += vo + surface(t, 0.3)
    w += splash(t, 650, SURF, T["hinein"] - 0.05)
    over = pop_text("HINEIN!", 540, 1640, 150, t, T["hinein"] - 0.1, RED, glow=True)
    return w, (380, SURF, 0.9), over


def shot_under(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = underwater(t, 0.9)
    vo, head, belly = victim(t, 540, 1150 + 120 * u, "scream", 1, 1.9, 1.8)
    w += rope_up(belly[0], belly[1], belly[0] - 80) + vo
    w += bubbles(t, head[0] + 40, head[1], 30, 9, 60, 420, T["atmen"] - 0.2, T["am"])
    air = 1 - clamp((t - T["eiskaltes"]) / (T["am"] - T["eiskaltes"]))
    over = '<rect width="1080" height="1920" fill="#4aa0ff" opacity="%s"></rect>' % f(0.22 * (1 - clamp((t - t0) / 1.0)))
    over += pop_text("EISKALT!", 540, 1580, 140, t, T["eiskaltes"] - 0.05, "#9fdcff", glow=True, dur=T["schwimmen"] - T["eiskaltes"] - 0.1)
    over += pop_text("KEINE LUFT", 540, 1580, 130, t, T["atmen"] - 0.1, RED, glow=True)
    over += bar("LUFT", 240, 1720, 600, air, "#5ab0ff")
    sh = 7 * math.sin(t * 47)
    return w, (head[0] + sh, head[1] + 140, 1.35), over


def shot_shore(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = bank_scene(t, crowd=True)
    vo, head, belly = victim(t, 640, 1050 + 300 * u, "fear", 1, 1.1, 0.5)
    w += rope_up(belly[0], belly[1], BANK_X - 40) + vo + surface(t, 0.3)
    over = pop_text("DAS GANZE DORF", 540, 1660, 100, t, T["dorf"] - 0.2, "#fff", glow=True, dur=T["warten"] - T["dorf"])
    over += pop_text("SINKT SIE?", 540, 1660, 130, t, T["warten"] - 0.1, "#ffb21a", glow=True)
    return w, (300, SURF + 200, 0.72), over


def shot_twist(t, t0, t1):
    u = t - t0
    w = underwater(t, 0.5)
    vo, head, belly = victim(t, 560, 1500 + 40 * u, "dead" if t >= T["ertrunken"] - 0.1 else "fear", 1, 1.3, 0.2, bub=t < T["ertrunken"])
    w += rope_up(belly[0], belly[1], belly[0] - 60) + vo
    over = pop_text("DAS SCHLIMMSTE?", 540, 420, 110, t, T["schlimmste"] - 0.1, "#fff", glow=True, dur=T["sinkst2"] - T["schlimmste"])
    over += pop_text("SINKEN = UNSCHULDIG", 540, 1560, 96, t, T["sinkst2"] - 0.05, "#7dff9a", glow=True)
    over += pop_text("…ABER ERTRUNKEN", 540, 1700, 100, t, T["aber"] - 0.05, RED, glow=True)
    return w, (560, 1300, 1.0), over


def shot_burn(t, t0, t1):
    w = village(t)
    k = clamp((t - T["verbrannt"] + 0.4) / 0.6)
    w += '<rect x="520" y="1000" width="40" height="520" fill="#4a2a14"></rect>'
    w += '<path d="M 380 1500 L 700 1500 L 660 1440 L 420 1440 Z" fill="#5a3a1a"></path>'
    V = stand(540, 1440, 1)
    V["elbow"] = (520, 1200); V["hand"] = (545, 1250); V["elbow2"] = (560, 1205); V["hand2"] = (535, 1255)
    w += character(V, 1, "victim", "scream", t=t, dress=True)
    if k > 0:
        w += flames(540, 1500, 240 * k, 300 * k, t, 3)
    over = pop_text("SCHWIMMEN = HEXE", 540, 1640, 110, t, T["schwimmst2"] - 0.05, "#ffb21a", glow=True, dur=T["verbrannt"] - T["schwimmst2"] - 0.1)
    over += pop_text("VERBRANNT!", 540, 1640, 150, t, T["verbrannt"] - 0.1, RED, glow=True)
    return w, (540, 1220, 1.45), over


def shot_loop(t, t0, t1):
    loop_t = T["einfach"] + 0.1
    if t >= loop_t:
        return shot_hook(t - loop_t, 0, 1)
    w = underwater(t)
    vo, head, belly = victim(t, 520, 1250, "scream", 1, 1.6, 1.4)
    w += rope_up(belly[0], belly[1], belly[0] - 60) + vo + surface(t, 0.25)
    k = ease(clamp((t - t0) / (loop_t - t0)))
    over = pop_text("DIE REGEL:", 540, 1640, 120, t, T["regel"] - 0.1, "#fff", glow=True)
    return w, (head[0] - 10, head[1] + 120, lerp(1.2, 2.3, k)), over


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["deutschland"] - 0.1, shot_village), (T["sie_fesseln"] - 0.1, shot_bind),
    (T["dann"] - 0.1, shot_river), (T["und_sie"] - 0.1, shot_throw), (T["eiskaltes"] - 0.1, shot_under), (T["am"] - 0.1, shot_shore),
    (T["und_das"] - 0.1, shot_twist), (T["schwimmst2"] - 0.1, shot_burn), (T["denn"] - 0.1, shot_loop),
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
