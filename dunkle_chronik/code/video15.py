"""Dunkle Chronik Nr. 15 - Streckbank. Writes one SVG per frame (JSON lines)."""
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
    ("umdrehung", "Umdrehung", 0.74), ("und0", "UND", 1.78), ("schultern", "SCHULTERN", 2.42), ("heraus", "HERAUS", 3.46), ("wie", "Wie", 4.26),
    ("streckbank", "Streckbank", 6.1), ("nuernberg", "Nürnberg", 7.54), ("jahr", "1590", 8.5), ("man", "Man", 10.0), ("gestohlen", "gestohlen", 11.2),
    ("nein", "Nein", 12.88), ("sie_legen", "Sie", 13.44), ("holzbank", "Holzbank", 14.48), ("haende", "Hände", 15.44), ("fuesse", "Füße", 16.7),
    ("festgebunden", "festgebunden", 18.14), ("am", "Am", 19.25), ("walze", "Walze", 20.3), ("kurbel", "Kurbel", 22.05), ("er", "Er", 22.86),
    ("dreht", "dreht", 23.02), ("arme", "Arme", 24.05), ("beine", "Beine", 25.73), ("muskel", "Muskel", 27.34), ("brennt", "brennt", 27.82),
    ("neben", "Neben", 28.41), ("schreiber", "Schreiber", 29.61), ("wort", "Wort", 32.17), ("und_das", "Und", 32.66), ("schlimmste", "Schlimmste", 33.05),
    ("gestanden", "gestanden", 34.9), ("unschuldig", "unschuldig", 36.41), ("denn", "Denn", 37.45), ("gestand", "gestand", 38.26), ("fuer", "für", 38.98),
    ("es_end", "es", 39.77)]:
    T[key] = wn(word, ap)

IMPACTS = [(T["und0"], 0.4), (T["heraus"], 0.8), (T["jahr"], 0.4), (T["gestohlen"], 0.4), (T["festgebunden"], 0.4), (T["dreht"], 0.8),
           (T["brennt"], 0.5), (T["unschuldig"], 0.5)]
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



# ================= Streckbank shots — x-ray style, close framing =================
KEY = {w.lower() for w in ["Umdrehung", "SCHULTERN", "SPRINGEN", "HERAUS", "Streckbank", "Nürnberg", "1590", "gestohlen", "Nein", "Holzbank",
                           "Hände", "Kopf", "Füße", "festgebunden", "Walze", "Kurbel", "dreht", "Arme", "Beine", "Muskel", "brennt",
                           "Schreiber", "einziges", "Wort", "Schlimmste", "gestanden", "unschuldig", "gestand"]}
CHUNKS = make_chunks()

BY = 1200            # body axis (lying)
FX = 900             # feet anchor
VSC = 1.12
FLOOR = 1520
ROLL_X = 110         # head-end roller with crank
FOOT_X = 1010
DEFS15 = ('<defs><radialGradient id="sTorch" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ff8a3a" stop-opacity="0.55"></stop>'
          '<stop offset="1" stop-color="#ff8a3a" stop-opacity="0"></stop></radialGradient></defs>')


def to_world(p):
    return (FX + p[1] * VSC, BY - p[0] * VSC)


def victim_pose(t, k=0.0, flail=0.0):
    P = stand(0, 0, 1)
    w = math.sin(t * 9) * flail
    P["elbow"] = (14 + 4 * w, -470 - 40 * k); P["hand"] = (18, -560 - 80 * k)
    P["elbow2"] = (-6, -466 - 40 * k); P["hand2"] = (-4, -552 - 80 * k)
    P["knee"] = (6 + 4 * w, -100 + 20 * k); P["ankle"] = (10, -6 + 60 * k)
    P["knee2"] = (-10, -100 + 20 * k); P["ankle2"] = (-16, -6 + 60 * k)
    P["neck"] = (4, -370 - 10 * k); P["shoulder"] = (2, -352 - 10 * k); P["head"] = (10 + 3 * w, -430 - 14 * k)
    return P


def victim(t, k=0.0, expr="scream", flail=0.6, sh_glow=0.0):
    P = victim_pose(t, k, flail)
    o = '<g transform="translate(%s %s) scale(%s) rotate(-90)">%s</g>' % (FX, BY, VSC, character(P, 1, "victim", expr, t=t))
    if sh_glow > 0:
        sx, sy = to_world(P["shoulder"])
        o += '<circle cx="%s" cy="%s" r="46" fill="#ff2a3d" opacity="%s" filter="url(#glowBig)"></circle>' % (f(sx), f(sy - 6), f(sh_glow))
    return o, P


def room(t, light=1.0):
    o = [DEFS15, stone_blocks(-800, -400, 2700, FLOOR + 400, 26, 5)]
    o.append('<rect x="-800" y="%s" width="2700" height="1400" fill="#141016"></rect>' % FLOOR)
    for i in range(16):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#241e28" stroke-width="3"></line>' % (-800 + i * 180, FLOOR, -1000 + i * 240, FLOOR + 1300))
    o.append('<rect x="-800" y="-400" width="2700" height="%s" fill="#0a0c24" opacity="0.5"></rect>' % (FLOOR + 400))
    for tx in (-40, 560, 1160):
        fl = 0.85 + 0.15 * math.sin(t * 13 + tx)
        o.append('<circle cx="%s" cy="820" r="380" fill="url(#sTorch)" opacity="%s"></circle>' % (tx, f(light * fl)))
        o.append('<rect x="%s" y="840" width="20" height="90" fill="#3a2010"></rect>' % (tx - 10))
        o.append(flames(tx, 845, 46, 90, t, tx))
    for cx in (300, 820):
        o.append(chain_links((cx, 500), (cx + 50, 740), 9, 20))
    return "".join(o)


def bench():
    o = '<rect x="%s" y="%s" width="%s" height="44" rx="6" fill="#6a4424" stroke="#ff2d55" stroke-width="2.5"></rect>' % (ROLL_X - 30, BY + 34, FOOT_X - ROLL_X + 60)
    for x in range(ROLL_X, FOOT_X, 90):
        o += '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#4a2e18" stroke-width="3"></line>' % (x, BY + 36, x, BY + 76)
    for x in (ROLL_X + 10, FOOT_X - 20, (ROLL_X + FOOT_X) // 2):
        o += '<rect x="%s" y="%s" width="30" height="%s" fill="#4a2e18" stroke="#ff2d55" stroke-width="2"></rect>' % (x - 15, BY + 78, FLOOR - BY - 78)
    return o


def roller(x, y, ang, crank=True, r=46, glow=0.0):
    o = '<g transform="translate(%s %s)">' % (f(x), f(y))
    o += '<circle cx="0" cy="0" r="%s" fill="#7a5030" stroke="#ff2d55" stroke-width="3"></circle>' % r
    if crank:
        for i in range(4):
            a = math.radians(ang + i * 90)
            o += '<line x1="0" y1="0" x2="%s" y2="%s" stroke="#5a3418" stroke-width="16" stroke-linecap="round"></line>' % (f(math.cos(a) * r * 2.4), f(math.sin(a) * r * 2.4))
            o += '<circle cx="%s" cy="%s" r="11" fill="#3a2010"></circle>' % (f(math.cos(a) * r * 2.4), f(math.sin(a) * r * 2.4))
        # ratchet teeth
        for i in range(12):
            a = math.radians(ang + i * 30)
            o += '<path d="M%s %s L %s %s" stroke="#c8c8d0" stroke-width="5"></path>' % (f(math.cos(a) * r), f(math.sin(a) * r), f(math.cos(a) * (r + 12)), f(math.sin(a) * (r + 12)))
    a = math.radians(ang)
    o += '<line x1="0" y1="0" x2="%s" y2="%s" stroke="#3a2010" stroke-width="6"></line>' % (f(math.cos(a) * r), f(math.sin(a) * r))
    if glow > 0:
        o += '<circle cx="0" cy="0" r="%s" fill="none" stroke="#ff2a3d" stroke-width="10" opacity="%s" filter="url(#glow)"></circle>' % (r + 14, f(glow))
    return o + '</g>'


def rope(p, q, glow=0.0, taut=1.0, t=0.0):
    sag = 26 * (1 - taut) + 2 * math.sin(t * 30) * taut
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + sag
    o = ''
    if glow > 0:
        o += '<path d="M%s %s Q %s %s %s %s" stroke="#ff2a3d" stroke-width="16" fill="none" opacity="%s" filter="url(#glow)"></path>' % (f(p[0]), f(p[1]), f(mx), f(my), f(q[0]), f(q[1]), f(glow))
    o += '<path d="M%s %s Q %s %s %s %s" stroke="#d8b070" stroke-width="7" fill="none" stroke-dasharray="14 5"></path>' % (f(p[0]), f(p[1]), f(mx), f(my), f(q[0]), f(q[1]))
    return o


def scene(t, k=0.0, ang=0.0, expr="scream", flail=0.6, glow=0.0, sh_glow=0.0, exec_on=True, crank_k=0.0, ropes=(1, 1), scribe=False, light=1.0):
    o = room(t, light)
    if scribe:
        o += scribe_desk(t)
    # executioner at the crank (behind the roller)
    if exec_on:
        E = stand(ROLL_X + 90, FLOOR - 40, -1)
        a = math.radians(ang)
        hx, hy = ROLL_X + math.cos(a) * 110, BY + math.sin(a) * 110
        E["hand"] = (hx, hy); E["hand2"] = (hx - 10, hy + 6)
        E["elbow"] = ((E["shoulder"][0] + hx) / 2 + 10, (E["shoulder"][1] + hy) / 2 + 30)
        E["elbow2"] = (E["elbow"][0] + 14, E["elbow"][1] + 6)
        o += character(E, -1, "exec", "stern", hat="hood", t=t)
    o += bench()
    vo, P = victim(t, k, expr, flail, sh_glow)
    hands = to_world(P["hand"]); feet = to_world(P["ankle"])
    if ropes[0]:
        o += rope((ROLL_X + 30, BY - 20), hands, glow, 1.0, t)
    if ropes[1]:
        o += rope(feet, (FOOT_X - 30, BY - 10), glow, 1.0, t + 1)
    o += vo
    o += roller(ROLL_X, BY - 10, ang, True, 46, glow * 0.6)
    o += roller(FOOT_X, BY - 10, 0, False, 34)
    return o, P


def scribe_desk(t):
    o = '<rect x="1080" y="1250" width="380" height="30" fill="#5a3a1a" stroke="#ff2d55" stroke-width="2"></rect>'
    o += '<rect x="1110" y="1280" width="22" height="240" fill="#4a2e18"></rect><rect x="1410" y="1280" width="22" height="240" fill="#4a2e18"></rect>'
    o += '<path d="M 1150 1248 l 170 0 l 10 -8 l -170 0 Z" fill="#e8dcc0"></path>'
    S = stand(1380, FLOOR, -1)
    S["hand"] = (1260, 1235); S["elbow"] = (1320, 1180)
    o += character(S, -1, "scribe", "stern", hat="cap", t=t)
    o += '<path d="M 1258 1236 l -30 -60" stroke="#fff" stroke-width="5"></path><path d="M 1228 1176 q 20 -10 6 -40" stroke="#fff" stroke-width="3" fill="none"></path>'
    return o


def head_w(P):
    return to_world(P["head"])


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    jolt = 1 - clamp(t / 0.25)
    turns = clamp((t - T["umdrehung"] + 0.2) / 0.6)
    k = 0.5 + 0.4 * turns + 0.08 * math.sin(t * 3)
    ang = -60 + 90 * turns
    w, P = scene(t, k, ang, "scream", 1.4, glow=0.4 + 0.3 * turns, sh_glow=0.6 * clamp((t - T["schultern"] + 0.2) / 0.3) * (0.6 + 0.4 * math.sin(t * 18)))
    hx, hy = head_w(P)
    out = ease(clamp((t - T["und0"] + 0.1) / 0.9))
    z = lerp(2.3, 1.15, out)
    cx = lerp(hx + 30, 540, out); cy = lerp(hy - 30, BY + 40, out)
    over = pop_text("DIE STRECKBANK", 540, 1640, 120, t, T["heraus"] - 0.1, RED, glow=True)
    sh = 14 * jolt * math.sin(t * 90) + 5 * math.sin(t * 43)
    return w, (cx + sh, cy, z), over


def shot_question(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w, P = scene(t, 0.4, -30, "fear", 0.5)
    hx, hy = head_w(P)
    return w, (lerp(540, hx + 120, u), lerp(BY + 40, hy, u), lerp(1.15, 1.6, ease(u))), ""


def shot_city(t, t0, t1):
    u = t - t0
    o = [DEFS15, '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#0c1030"></rect>', '<circle cx="820" cy="420" r="70" fill="#f2e6e6" opacity="0.9"></circle>']
    o.append(church_tower(560, 1300, 1.3))
    for i, x in enumerate((-280, 20, 830, 1120)):
        o.append(fachwerk_house(x, 1300, 300, 360, seed=i + 3, lit=(0, 2)))
    o.append('<rect x="-1500" y="1300" width="4080" height="2000" fill="#241a20"></rect>')
    o.append(cobbles(1300, 2300, -600, 1700, 3))
    G = stand(300, 1620, 1); G["elbow"] = (340, 1340); G["hand"] = (420, 1300)
    o.append(character(G, 1, "judge", "stern", t=t))
    V = stand(760, 1620, -1)
    no = t >= T["nein"] - 0.1
    o.append(character(V, -1, "victim", "fear" if not no else "stern", t=t))
    over = pop_text("NÜRNBERG 1590", 540, 1640, 110, t, T["nuernberg"] - 0.05, "#fff", glow=True, dur=T["man"] - T["nuernberg"])
    over += stamp_red("DIEB?", t, T["gestohlen"] - 0.1, 1640, 150, 480)
    over += pop_text("„NEIN.“", 540, 1820 - 140, 110, t, T["nein"] - 0.05, "#fff", glow=True) if t >= T["nein"] - 0.05 else ""
    return "".join(o), (540, 1300, 1.05 + 0.03 * u), over


def ring(x, y, r_, s, t, t0):
    if t < t0:
        return ""
    k = back_out(clamp((t - t0) / 0.25))
    return ('<g transform="translate(%s %s) scale(%s)"><circle cx="0" cy="0" r="%s" fill="none" stroke="#ff2a3d" stroke-width="8" filter="url(#glow)"></circle>%s</g>') % (
        f(x), f(y), f(k), r_, txt(s, 0, -r_ - 24, 56, "#fff", "Anton", stroke=8))


def shot_tie(t, t0, t1):
    rh = t >= T["haende"] - 0.2; rf = t >= T["fuesse"] - 0.2
    w, P = scene(t, 0.0, -90, "fear", 0.4, exec_on=False, ropes=(rh, rf))
    ha = to_world(P["hand"]); an = to_world(P["ankle"])
    w += ring(ha[0], ha[1], 70, "HÄNDE", t, T["haende"] - 0.1)
    w += ring(an[0], an[1], 70, "FÜSSE", t, T["fuesse"] - 0.1)
    over = pop_text("FESTGEBUNDEN", 540, 1640, 120, t, T["festgebunden"] - 0.1, RED, glow=True)
    return w, (540, BY + 20, 1.15), over


def shot_roller(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w, P = scene(t, 0.05, -90 + 10 * math.sin(t * 2), "fear", 0.4, glow=0.3)
    over = pop_text("DIE WALZE", 540, 1640, 120, t, T["walze"] - 0.1, "#ffb21a", glow=True, dur=T["und0"] if False else T["kurbel"] - T["walze"] - 0.3)
    over += pop_text("DIE KURBEL", 540, 1640, 120, t, T["kurbel"] - 0.2, RED, glow=True)
    return w, (ROLL_X + 40, BY + 80, 1.9 - 0.2 * u), over


def shot_turn(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    k = 0.1 + 0.9 * ease(u)
    ang = -90 + 420 * ease(u)
    w, P = scene(t, k, ang, "scream", 1.6, glow=0.4 + 0.4 * math.sin(t * 10) ** 2, sh_glow=0.5 * k)
    hx, hy = head_w(P)
    cam = (540, BY + 40, 1.15)
    if t >= T["arme"] - 0.15:
        ha = to_world(P["hand"]); cam = (ha[0] + 160, ha[1] - 20, 1.7)
    if t >= T["beine"] - 0.15:
        an = to_world(P["ankle"]); cam = (an[0] - 140, an[1] - 20, 1.7)
    if t >= T["muskel"] - 0.2:
        cam = (hx + 60, hy + 10, 2.0)
    over = pop_text("ER DREHT!", 540, 1640, 140, t, T["dreht"] - 0.1, RED, glow=True, dur=T["arme"] - T["dreht"] - 0.1)
    over += pop_text("JEDER MUSKEL BRENNT", 540, 1640, 92, t, T["muskel"] - 0.15, RED, glow=True)
    over += bar("ZUG", 240, 1760, 600, k, RED)
    sh = 8 * math.sin(t * 45)
    return w, (cam[0] + sh, cam[1], cam[2]), over


def shot_scribe(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w, P = scene(t, 0.9, 330 + 5 * math.sin(t * 3), "pain", 0.6, scribe=True)
    over = pop_text("DER SCHREIBER", 540, 1640, 110, t, T["schreiber"] - 0.2, "#fff", glow=True, dur=T["wort"] - T["schreiber"] - 0.2)
    over += pop_text("„GESTANDEN“?", 540, 1640, 120, t, T["wort"] - 0.15, "#ffb21a", glow=True)
    return w, (1060, BY + 40, 1.15 + 0.1 * u), over


def shot_twist(t, t0, t1):
    w, P = scene(t, 0.9, 330, "pain", 0.3, light=0.6)
    w += '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#000" opacity="0.72"></rect>'
    over = pop_text("DAS SCHLIMMSTE?", 540, 420, 110, t, T["schlimmste"] - 0.1, "#fff", glow=True, dur=T["gestanden"] - T["schlimmste"] - 0.2)
    over += pop_text("FAST ALLE GESTANDEN", 540, 560, 96, t, T["gestanden"] - 0.15, "#ffb21a", glow=True)
    if t >= T["unschuldig"] - 0.15:
        k = back_out(clamp((t - T["unschuldig"] + 0.15) / 0.25))
        over += '<g transform="translate(540 1080) rotate(-6) scale(%s)">%s</g>' % (f(k), txt("UNSCHULDIG", 0, 0, 150, "#7dff9a", "Anton", stroke=12))
        x2 = clamp((t - T["unschuldig"] - 0.5) / 0.3)
        if x2 > 0:
            over += '<line x1="%s" y1="1040" x2="%s" y2="1000" stroke="#ff2a3d" stroke-width="18" stroke-linecap="round"></line>' % (f(160), f(160 + 760 * x2))
            over += stamp_red("SCHULDIG", t, T["unschuldig"] + 0.8, 1300, 150, 640)
    return w, (540, BY + 40, 1.15), over


def shot_loop(t, t0, t1):
    loop_t = T["es_end"] + 0.25
    if t >= loop_t:
        return shot_hook(t - loop_t, 0, 1)
    u = clamp((t - t0) / (loop_t - t0))
    w, P = scene(t, 0.5, -90 + 30 * u, "fear", 0.6)
    hx, hy = head_w(P)
    over = pop_text("WER NICHT GESTAND…", 540, 1640, 100, t, T["gestand"] - 0.3, RED, glow=True)
    return w, (lerp(540, hx + 30, ease(u)), lerp(BY + 40, hy - 30, ease(u)), lerp(1.15, 2.3, ease(u))), over


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["nuernberg"] - 0.1, shot_city), (T["sie_legen"] - 0.1, shot_tie),
    (T["am"] - 0.1, shot_roller), (T["er"] - 0.1, shot_turn), (T["neben"] - 0.1, shot_scribe), (T["und_das"] - 0.1, shot_twist),
    (T["denn"] - 0.1, shot_loop),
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
