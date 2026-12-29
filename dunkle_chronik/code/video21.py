"""Dunkle Chronik Nr. 21 - Spiessrutenlaufen. Writes one SVG per frame (JSON lines)."""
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
BADGE = "FOLTER NR. 21"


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
    ("folter", "Folter", 3.7), ("spiess", "SPIESSRUTENLAUFEN", 4.74), ("preussen", "Preußen", 6.67), ("ein", "Ein", 9.56), ("desertiert", "desertiert", 10.8),
    ("gefasst", "gefasst", 12.44), ("zweihundert", "Zweihundert", 13.33), ("kameraden", "Kameraden", 13.85), ("jeder", "Jeder", 16.07), ("rute", "Rute", 16.96),
    ("sie_r", "Sie", 17.78), ("reissen", "reißen", 18.0), ("du_m", "Du", 19.78), ("hindurch", "hindurch", 20.33), ("vor", "Vor", 21.19),
    ("offizier", "Offizier", 22.0), ("rueckwaerts", "rückwärts", 22.52), ("bajonett", "Bajonett", 23.56), ("du_k", "Du", 25.19), ("rennen", "rennen", 25.93),
    ("die_t", "Die", 26.52), ("trommeln", "Trommeln", 26.67), ("damit", "damit", 27.7), ("niemand", "niemand", 28.0), ("zehn1", "Zehnmal", 29.7),
    ("zehn2", "Zehnmal", 30.89), ("viele", "Viele", 32.19), ("ueberlebt", "überlebt", 33.33), ("dieses_end", "Dieses", 34.44), ("trommeln_end", "Trommeln", 37.0)]:
    T[key] = wn(word, ap)
T["loop"] = WORDS[-1]["e"] + 0.3
STRIKES = []
IMPACTS = [(T["spiess"], 0.6), (T["gefasst"], 0.5), (T["reissen"], 0.4), (T["hindurch"], 0.4), (T["bajonett"], 0.4), (T["rennen"], 0.5), (T["ueberlebt"], 0.6)]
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



# ================= Spanischer Stiefel shots (x-ray) =================
KEY = {w.lower() for w in ["Wort", "ständig", "Folter", "SPIESSRUTENLAUFEN", "Preußen", "1750", "desertiert", "gefasst", "Zweihundert", "Rute",
                           "Hemd", "hindurch", "Offizier", "rückwärts", "Bajonett", "Brust", "rennen", "Trommeln", "Schreie", "Zehnmal", "überlebt"]}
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




# ================= Spanischer Stiefel props =================
FLOOR = 1500
VX, VS = 330, 1.5            # victim chair position / scale
EX = 800                     # executioner x
DEFS19 = ('<defs><radialGradient id="sTorch" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ff9a4a" stop-opacity="0.6"></stop>'
          '<stop offset="1" stop-color="#ff9a4a" stop-opacity="0"></stop></radialGradient>'
          '<linearGradient id="iron" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9aa0ac"></stop><stop offset="1" stop-color="#4a4e58"></stop></linearGradient></defs>')


def room(t, light=1.0):
    o = [DEFS19, '<rect x="-900" y="-500" width="2900" height="%s" fill="url(#xSky)"></rect>' % (FLOOR + 500)]
    o.append('<g opacity="0.55">' + stone_blocks(-900, -500, 2900, FLOOR + 500, 26, 5, base="#3a3044") + '</g>')
    o.append('<rect x="-900" y="%s" width="2900" height="1400" fill="#100c14"></rect>' % FLOOR)
    for i in range(18):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#2c2630" stroke-width="3"></line>' % (-900 + i * 180, FLOOR, -1100 + i * 240, FLOOR + 1300))
    for tx in (-80, 540, 1160):
        fl = 0.6 + 0.12 * math.sin(t * 13 + tx)
        o.append('<circle cx="%s" cy="760" r="430" fill="url(#sTorch)" opacity="%s"></circle>' % (tx, f(light * fl)))
        o.append('<rect x="%s" y="780" width="20" height="90" fill="#3a2010"></rect>' % (tx - 10))
        o.append(flames(tx, 785, 46, 90, t, tx))
    for cx in (130, 960):
        o.append(chain_links((cx, 380), (cx + 40, 640), 9, 18))
    return "".join(o)


def seated_pose(t, flail=0.6):
    w = math.sin(t * 11) * flail
    P = {'hip': (0, -210), 'knee': (110, -215), 'ankle': (240, -200), 'knee2': (95, -205), 'ankle2': (100 + 10 * w, -10),
         'neck': (-6 + 6 * w, -380), 'shoulder': (-8 + 5 * w, -362), 'head': (2 + 12 * w, -440 + 4 * abs(w)),
         'elbow': (30, -282), 'hand': (80, -226), 'elbow2': (12, -286), 'hand2': (66, -230)}
    return P


def to_w(p, X=VX, Y=FLOOR, S=VS):
    return (X + p[0] * S, Y + p[1] * S)


def chair():
    o = '<rect x="%s" y="1180" width="210" height="34" fill="#6a4424" stroke="#ff2d55" stroke-width="2.5"></rect>' % (VX - 130)
    o += '<rect x="%s" y="760" width="30" height="740" fill="#5a3418" stroke="#ff2d55" stroke-width="2"></rect>' % (VX - 140)
    o += '<rect x="%s" y="1214" width="24" height="286" fill="#5a3418"></rect><rect x="%s" y="1214" width="24" height="286" fill="#5a3418"></rect>' % (VX - 120, VX + 50)
    o += '<rect x="%s" y="1150" width="190" height="20" fill="#7a5030" stroke="#ff2d55" stroke-width="2"></rect>' % (VX - 110)   # armrest
    # stool under the leg
    o += '<rect x="640" y="1225" width="110" height="26" fill="#6a4424" stroke="#ff2d55" stroke-width="2"></rect>'
    o += '<rect x="652" y="1251" width="18" height="249" fill="#5a3418"></rect><rect x="720" y="1251" width="18" height="249" fill="#5a3418"></rect>'
    return o


def wedges_in(t):
    return len([s for s in STRIKES if T["keil1"] - 0.05 <= s <= t])


def boot(t, P, clamp_k=1.0, nw=0, glow=0.0, crack=0.0):
    """iron plates around the shin, screws and wedges, in world coords."""
    k = to_w(P["knee"]); a = to_w(P["ankle"])
    ang = math.degrees(math.atan2(a[1] - k[1], a[0] - k[0]))
    L = math.hypot(a[0] - k[0], a[1] - k[1])
    gap = lerp(40, 22, clamp_k)
    o = ['<g transform="translate(%s %s) rotate(%s)">' % (f(k[0]), f(k[1]), f(ang))]
    o.append('<rect x="20" y="%s" width="%s" height="28" rx="4" fill="url(#iron)" stroke="#ff2d55" stroke-width="2.5"></rect>' % (f(-gap - 28), f(L - 30)))
    o.append('<rect x="20" y="%s" width="%s" height="28" rx="4" fill="url(#iron)" stroke="#ff2d55" stroke-width="2.5"></rect>' % (f(gap), f(L - 30)))
    for i, sx in enumerate((50, L / 2, L - 40)):
        rot = clamp_k * 720 + i * 40
        o.append('<rect x="%s" y="%s" width="10" height="%s" fill="#c8c8d0"></rect>' % (f(sx - 5), f(-gap - 50), f(2 * gap + 100)))
        for yy in (-gap - 56, gap + 50):
            w_ = 26 * abs(math.cos(math.radians(rot)))
            o.append('<rect x="%s" y="%s" width="%s" height="10" fill="#e0e0e8" stroke="#555" stroke-width="1"></rect>' % (f(sx - w_ - 4), f(yy), f(2 * w_ + 8)))
    # wedges hammered between top plate and shin
    for i in range(nw):
        wx = 70 + i * (L - 120) / 4.0
        depth = 28
        o.append('<path d="M %s %s L %s %s L %s %s Z" fill="#8a5a30" stroke="#ff2d55" stroke-width="2"></path>' % (
            f(wx - 14), f(-gap - 22 - 46 + depth * 0.3), f(wx + 14), f(-gap - 22 - 46 + depth * 0.3), f(wx), f(-gap + 10)))
    if glow > 0:
        o.append('<rect x="10" y="%s" width="%s" height="%s" fill="none" stroke="#ff2a3d" stroke-width="12" opacity="%s" filter="url(#glow)"></rect>' % (
            f(-gap - 30), f(L - 10), f(2 * gap + 60), f(glow)))
    if crack > 0:
        r = random.Random(7)
        for c in range(int(1 + 3 * crack)):
            cx = L * (0.35 + 0.12 * c)
            d = "M %s %s" % (f(cx), f(-gap + 4))
            yy = -gap + 4
            while yy < gap - 4:
                yy += 9; d += " L %s %s" % (f(cx + r.uniform(-10, 10)), f(yy))
            o.append('<path d="%s" stroke="#ff2a3d" stroke-width="7" fill="none" filter="url(#glow)" opacity="%s"></path>' % (d, f(min(1, crack * 1.5))))
            o.append('<path d="%s" stroke="#fff" stroke-width="2.5" fill="none"></path>' % d)
    o.append('</g>')
    return "".join(o)


def swing_angle(t):
    """hammer angle (deg, world): -70 raised, -222 hit."""
    up, hit = -70.0, -197.0
    best = up
    for s in STRIKES:
        d = t - s
        if -0.32 <= d <= 0:
            return lerp(up, hit, ((d + 0.32) / 0.32) ** 2)
        if 0 < d <= 0.3:
            return lerp(hit, up, ease(d / 0.3))
    return best + 6 * math.sin(t * 3)


def executioner(t, idle=False):
    E = stand(0, 0, -1)
    X, Y, S = EX, FLOOR, 1.45
    sh = to_w(E["shoulder"], X, Y, S)
    th = math.radians(-70 + 6 * math.sin(t * 3) if idle else swing_angle(t))
    R = 245
    hand = (sh[0] + 0.55 * R * math.cos(th), sh[1] + 0.55 * R * math.sin(th))
    head = (sh[0] + R * math.cos(th), sh[1] + R * math.sin(th))
    loc = lambda p: ((p[0] - X) / S, (p[1] - Y) / S)
    perp = (-math.sin(th), math.cos(th))
    el = ((sh[0] + hand[0]) / 2 + 30 * perp[0], (sh[1] + hand[1]) / 2 + 30 * perp[1])
    E["hand"] = loc(hand); E["elbow"] = loc(el); E["hand2"] = loc((hand[0] + 8, hand[1] + 6)); E["elbow2"] = loc((el[0] + 10, el[1] + 8))
    o = '<g transform="translate(%s %s) scale(%s)">%s</g>' % (X, Y, S, character(E, -1, "exec", "stern", hat="hood", t=t))
    o += '<path d="M %s %s L %s %s" stroke="#5a3418" stroke-width="16" stroke-linecap="round"></path>' % (f(hand[0]), f(hand[1]), f(head[0]), f(head[1]))
    hd = math.degrees(th)
    o += '<g transform="translate(%s %s) rotate(%s)"><rect x="-26" y="-34" width="52" height="68" rx="6" fill="url(#iron)" stroke="#ff2d55" stroke-width="3"></rect></g>' % (f(head[0]), f(head[1]), f(hd))
    return o


def last_strike(t):
    p = [s for s in STRIKES if s <= t]
    return (t - p[-1]) if p else 9.0


def victim_seated(t, expr="scream", flail=0.6, clamp_k=1.0, nw=0, glow=0.0, crack=0.0, kind="victim"):
    P = seated_pose(t, flail)
    o = chair()
    o += '<g transform="translate(%s %s) scale(%s)">%s</g>' % (VX, FLOOR, VS, character(P, 1, kind, expr, hat="longhair", t=t))
    for hp in (P["hand"], P["hand2"]):
        x, y = to_w(hp)
        o += '<ellipse cx="%s" cy="%s" rx="20" ry="9" fill="none" stroke="#d8b070" stroke-width="6"></ellipse>' % (f(x), f(y + 6))
    o += boot(t, P, clamp_k, nw, glow, crack)
    return o, to_w(P["head"])


def chamber(t, expr="scream", flail=0.6, clamp_k=1.0, nw=0, glow=0.0, crack=0.0, exec_on=True, idle=False, light=1.0):
    o = room(t, light)
    vo, head = victim_seated(t, expr, flail, clamp_k, nw, glow, crack)
    o += vo
    if exec_on:
        o += executioner(t, idle)
    # impact sparks
    d = last_strike(t)
    if d < 0.18 and exec_on and not idle:
        r = random.Random(int(t * 7))
        for i in range(10):
            a = r.uniform(0, 2 * math.pi); v = r.uniform(30, 110) * (d / 0.18 + 0.3)
            o += '<circle cx="%s" cy="%s" r="4" fill="#ffd27a"></circle>' % (f(585 + math.cos(a) * v), f(1120 + math.sin(a) * v))
    return o, head


def impact_over(t, k=0.25):
    d = last_strike(t)
    if d < 0.12:
        return '<rect width="1080" height="1920" fill="#fff" opacity="%s"></rect>' % f(k * (1 - d / 0.12))
    return ''


def hshake(t, amp=14):
    d = last_strike(t)
    if d < 0.25:
        return amp * (1 - d / 0.25) * math.sin(t * 90)
    return 0


def judges_table(t, point=0.0, shout=False, scribe=True):
    o = room(t, 0.9)
    xs = (300, 540, 780)
    for i, x in enumerate(xs):
        J = stand(x, 1240, 1 if i == 0 else -1)
        if i == 1:
            J["elbow"] = (x - 50, lerp(1000, 900, point)); J["hand"] = (x - lerp(60, 170, point), lerp(1060, 820, point))
        o += character(J, -1 if i else 1, "judge", "scream" if (shout and i == 1) else "stern", hat="coif", t=t)
    o += '<rect x="120" y="1180" width="840" height="60" fill="#5a3418" stroke="#ff2d55" stroke-width="3"></rect>'
    o += '<rect x="140" y="1240" width="800" height="260" fill="#3a2010" stroke="#ff2d55" stroke-width="2"></rect>'
    for cx in (200, 880):
        o += '<rect x="%s" y="1120" width="16" height="60" fill="#eee"></rect>' % (cx - 8) + flames(cx, 1120, 18, 34, t, cx)
    o += '<path d="M 420 1176 l 120 0 l 8 -6 l -120 0 Z" fill="#e8dcc0"></path>'
    return o




# ================= Spiessrutenlaufen props =================
GR = 1250           # ground line of the corridor
SP = 150            # soldier spacing in a row
VSPEED = 70         # victim walking speed (px/s) - he cannot run
BEAT = 0.42         # drum beat


def label(x, y, text, t, t0, col="#fff"):
    if t < t0:
        return ''
    k = ease(clamp((t - t0) / 0.25))
    w_ = 26 * len(text) + 40
    o = '<g opacity="%s" transform="translate(%s %s) scale(%s)">' % (f(k), f(x), f(y - 20 * (1 - k)), f(0.8 + 0.2 * k))
    o += '<rect x="%s" y="-64" width="%s" height="54" rx="10" fill="#0a0a10" stroke="#ff2d55" stroke-width="3" opacity="0.9"></rect>' % (f(-w_ / 2), f(w_))
    o += '<path d="M -14 -10 L 14 -10 L 0 12 Z" fill="#ff2d55"></path>'
    o += '<text x="0" y="-25" text-anchor="middle" font-family="Anton" font-size="38" fill="%s">%s</text>' % (col, text)
    return o + '</g>'


def tricorn(head, face=1, s=1.0, trim="#e8e0d0"):
    hx, hy = head
    return ('<path d="M %s %s Q %s %s %s %s Q %s %s %s %s Q %s %s %s %s Z" fill="#0b0a10" stroke="%s" stroke-width="3.5"></path>' % (
        f(hx - 58 * s), f(hy - 26 * s), f(hx - 46 * s), f(hy - 76 * s), f(hx + 2 * s), f(hy - 66 * s),
        f(hx + 48 * s), f(hy - 78 * s), f(hx + 60 * s), f(hy - 26 * s), f(hx), f(hy - 42 * s), f(hx - 58 * s), f(hy - 26 * s), trim)
        + '<circle cx="%s" cy="%s" r="%s" fill="#ff2d55"></circle>' % (f(hx + 10 * face * s), f(hy - 48 * s), f(6 * s)))


def crossbelt(P, face=1):
    n, h = P["neck"], P["hip"]
    return '<path d="M %s %s L %s %s" stroke="#e8e0d0" stroke-width="9" opacity="0.85"></path>' % (
        f(n[0] - 18 * face), f(n[1] + 14), f(h[0] + 22 * face), f(h[1] - 18))


def arm_to(P, ang, face, L1=80, L2=75):
    """put near arm at angle ang (deg, 0 = forward horizontal, -90 = straight up) seen from facing side."""
    sx, sy = P["shoulder"]
    a = math.radians(ang)
    ex, ey = sx + math.cos(a) * L1 * face, sy + math.sin(a) * L1
    a2 = math.radians(ang + 15)
    hx, hy = ex + math.cos(a2) * L2 * face, ey + math.sin(a2) * L2
    P["elbow"] = (ex, ey); P["hand"] = (hx, hy)
    return a2


def rod(P, a2, face, L=230):
    hx, hy = P["hand"]
    tx, ty = hx + math.cos(a2) * L * face, hy + math.sin(a2) * L
    mx, my = (hx + tx) / 2 - 10 * face, (hy + ty) / 2 - 12
    return ('<path d="M %s %s Q %s %s %s %s" stroke="#a87a48" stroke-width="7" fill="none" stroke-linecap="round"></path>'
            '<path d="M %s %s Q %s %s %s %s" stroke="#ffd9a8" stroke-width="2" fill="none" opacity="0.6"></path>') % (
        f(hx), f(hy), f(mx), f(my), f(tx), f(ty), f(hx), f(hy), f(mx), f(my), f(tx), f(ty)), (tx, ty)


def swing_k(t, i):
    """0 raised .. 1 struck, fast down-stroke, slower recovery"""
    ph = (t / (2 * BEAT) + i * 0.37) % 1.0
    return ease_in(ph / 0.25) if ph < 0.25 else 1 - ease((ph - 0.25) / 0.75)


def soldier(x, y, t, i, vx=None, mode="auto", s=1.0, expr="stern"):
    """soldier with a rod. mode auto: strikes when the victim (vx) passes."""
    face = 1 if (vx is None or vx >= x) else -1
    P = stand(x, y, face)
    bob = 2 * math.sin(t * 3 + i)
    P = shift_pose(P, 0, bob)
    k = 0.0
    if mode == "rest":
        ang = 70
    elif mode == "raised":
        ang = -125 + 6 * math.sin(t * 2 + i)
    else:
        d = abs(vx - x) if vx is not None else 9999
        if d < 190:
            k = swing_k(t, i)
            ang = lerp(-130, 25, k)
        elif vx is not None and vx < x:
            ang = -125 + 6 * math.sin(t * 2 + i)       # waiting, rod up
        else:
            ang = lerp(25, 60, clamp((d - 190) / 200))  # already struck, lowered
    a2 = arm_to(P, ang, face)
    o = character(P, face, "crowd", expr, t=t, hat=None)
    o += crossbelt(P, face) + tricorn(P["head"], face)
    r, tip = rod(P, a2, face)
    o += r
    return o, k, tip


def walk_pose(x, y, face, t, sp=5.0, hunch=0.0, guard=True):
    P = stand(x, y, face)
    ph = t * sp
    a = math.sin(ph); b = math.sin(ph + math.pi)
    P["knee"] = (x + (6 + 26 * a) * face, y - 105 + 6 * max(0, a)); P["ankle"] = (x + (8 + 44 * a) * face, y - 10 - 14 * max(0, a))
    P["knee2"] = (x + (-12 + 26 * b) * face, y - 105 + 6 * max(0, b)); P["ankle2"] = (x + (-18 + 44 * b) * face, y - 10 - 14 * max(0, b))
    bob = 6 * abs(math.sin(ph))
    for k_ in ("hip", "neck", "shoulder", "head", "elbow", "hand", "elbow2", "hand2"):
        P[k_] = (P[k_][0], P[k_][1] + bob)
    if hunch:
        for k_, m in (("neck", 1.0), ("shoulder", 1.0), ("head", 1.3), ("elbow", 0.8), ("elbow2", 0.8), ("hand", 0.8), ("hand2", 0.8)):
            P[k_] = (P[k_][0] + 40 * hunch * m * face, P[k_][1] + 30 * hunch * m)
    if guard:   # arms crossed in front of the chest
        n = P["neck"]
        P["elbow"] = (n[0] + 46 * face, n[1] + 110); P["hand"] = (n[0] + 20 * face, n[1] + 40)
        P["elbow2"] = (n[0] + 36 * face, n[1] + 120); P["hand2"] = (n[0] + 4 * face, n[1] + 50)
    return P


def shirt(P, face=1, off=0.0, gx=0, gy=0):
    """white shirt over the victim's torso; off 0..1 flies to (gx, gy)."""
    n, h = P["neck"], P["hip"]
    if off <= 0:
        cx, cy, r = (n[0] + h[0]) / 2, (n[1] + h[1]) / 2, 0
    else:
        cx, cy, r = lerp((n[0] + h[0]) / 2, gx, ease(off)), lerp((n[1] + h[1]) / 2, gy, ease(off)) - 80 * math.sin(math.pi * off), 160 * off
    hh = abs(h[1] - n[1])
    return ('<g transform="translate(%s %s) rotate(%s)"><path d="M -44 %s L 44 %s L 54 %s L 26 %s L 30 %s L -30 %s L -26 %s L -54 %s Z" fill="#e8e2d6" stroke="#b0142e" stroke-width="3" opacity="0.97"></path>'
            '<path d="M -8 %s L 0 %s L 8 %s" stroke="#9a9080" stroke-width="3" fill="none"></path></g>') % (
        f(cx), f(cy), f(r), f(-hh / 2), f(-hh / 2), f(-hh / 2 + 70), f(-hh / 2 + 60), f(hh / 2 + 10), f(hh / 2 + 10), f(-hh / 2 + 60), f(-hh / 2 + 70),
        f(-hh / 2), f(-hh / 2 + 22), f(-hh / 2))


def victim(P, face, expr, t, bare=True):
    o = character(P, face, "victim", expr, t=t)
    if not bare:
        o += shirt(P, face)
    return o


def parade_bg(t, x0=-1200, x1=2600):
    o = ['<rect x="-3000" y="-1500" width="9000" height="5000" fill="url(#xSky)"></rect>']
    o.append('<circle cx="760" cy="430" r="62" fill="#f2e6e6" opacity="0.85"></circle>')
    # long barracks
    o.append('<rect x="%s" y="%s" width="%s" height="300" fill="#191420" stroke="#3a1a28" stroke-width="3"></rect>' % (x0 - 600, GR - 380, x1 - x0 + 1200))
    o.append('<path d="M %s %s L %s %s L %s %s L %s %s Z" fill="#110d16"></path>' % (x0 - 640, GR - 380, x0 - 560, GR - 470, x1 + 560, GR - 470, x1 + 640, GR - 380))
    for wx in range(int(x0 - 560), int(x1 + 560), 120):
        lit = (wx // 120) % 3 == 0
        o.append('<rect x="%s" y="%s" width="44" height="64" fill="%s" opacity="%s"></rect>' % (wx, GR - 320, "#ffb35a" if lit else "#2a2232", 0.85 if lit else 1))
    # flag pole
    o.append('<rect x="%s" y="%s" width="10" height="560" fill="#5a4a3a"></rect>' % (300, GR - 860))
    fw = 6 * math.sin(t * 3)
    o.append('<path d="M 310 %s Q 380 %s 450 %s L 450 %s Q 380 %s 310 %s Z" fill="#e8e2d6"></path>' % (
        GR - 850, GR - 860 + fw, GR - 850, GR - 760, GR - 770 + fw, GR - 760))
    o.append('<rect x="310" y="%s" width="140" height="30" fill="#0b0a10"></rect>' % (GR - 820))
    o.append('<rect x="-3000" y="%s" width="9000" height="2000" fill="#1c1518"></rect>' % (GR - 80))
    o.append('<rect x="-3000" y="%s" width="9000" height="6" fill="#3a1a28"></rect>' % (GR - 80))
    return "".join(o)


def front_silhouettes(t, vx, cam_x, y=GR + 640, s=1.15, seed=0):
    """near row, dark silhouettes at the bottom with rods swinging up."""
    o = []
    base = int((cam_x - 900) // 230) * 230
    for j in range(10):
        x = base + j * 230 + 90
        i = int(x // 230) + 50
        d = abs(vx - x)
        k = swing_k(t, i + 3) if d < 220 else 0.0
        a = math.radians(lerp(-60, -150, k) if d < 220 else (-70 if x > vx else -110))
        hx, hy = x + 40, y - 300 * s
        tx, ty = hx + math.cos(a) * 300, hy + math.sin(a) * 300
        o.append('<path d="M %s %s L %s %s" stroke="#1a1218" stroke-width="12" stroke-linecap="round"></path>' % (f(hx), f(hy), f(tx), f(ty)))
        o.append('<g fill="#050407" stroke="#2a0a14" stroke-width="3">')
        o.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%s"></rect>' % (f(x - 70 * s), f(y - 330 * s), f(140 * s), f(400 * s), f(50 * s)))
        o.append('<circle cx="%s" cy="%s" r="%s"></circle>' % (f(x), f(y - 390 * s), f(48 * s)))
        o.append('</g>')
        o.append('<path d="M %s %s Q %s %s %s %s Q %s %s %s %s Z" fill="#030205" stroke="#3a1622" stroke-width="3"></path>' % (
            f(x - 70 * s), f(y - 410 * s), f(x), f(y - 480 * s), f(x + 70 * s), f(y - 410 * s), f(x), f(y - 432 * s), f(x - 70 * s), f(y - 410 * s)))
    return "".join(o)


def officer(x, y, t, face=-1, walk=True, bayo_to=None):
    P = walk_pose(x, y, face, t, 4.0, 0, guard=False) if walk else stand(x, y, face)
    # musket held level, both hands
    sx_, sy_ = P["shoulder"]
    P["elbow"] = (sx_ + 50 * face, sy_ + 70); P["hand"] = (sx_ + 110 * face, sy_ + 60)
    P["elbow2"] = (sx_ + 10 * face, sy_ + 90); P["hand2"] = (sx_ + 30 * face, sy_ + 80)
    o = character(P, face, "official", "stern", t=t)
    o += crossbelt(P, face) + tricorn(P["head"], face, 1.0, "#e8c060")
    bx, by = P["hand2"][0] - 60 * face, P["hand2"][1] + 6
    tip = bayo_to if bayo_to else (P["hand"][0] + 260 * face, P["hand"][1] - 6)
    mx, my = tip[0] - 70 * face, tip[1]
    o += '<path d="M %s %s L %s %s" stroke="#4a2e18" stroke-width="16" stroke-linecap="round"></path>' % (f(bx), f(by), f(mx), f(my))
    o += '<path d="M %s %s L %s %s" stroke="#6a6a74" stroke-width="7"></path>' % (f(bx + 40 * face), f(by - 8), f(mx), f(my - 8))
    o += '<path d="M %s %s L %s %s L %s %s Z" fill="#dfe6f0" stroke="#ff2d55" stroke-width="2" filter="url(#glow)"></path>' % (
        f(mx), f(my - 7), f(tip[0]), f(tip[1]), f(mx), f(my + 5))
    return o, P


def drum(x, y, s=1.0):
    o = '<g transform="translate(%s %s) scale(%s)">' % (f(x), f(y), f(s))
    o += '<rect x="-60" y="-50" width="120" height="100" fill="#d8d0c0" stroke="#ff2d55" stroke-width="3"></rect>'
    o += '<path d="M -60 -50 ' + ' '.join('L %s %s' % (-60 + i * 20, 50 if i % 2 else -50) for i in range(1, 7)) + '" stroke="#b0142e" stroke-width="5" fill="none"></path>'
    o += '<rect x="-66" y="-60" width="132" height="14" fill="#7a1020"></rect><rect x="-66" y="46" width="132" height="14" fill="#7a1020"></rect>'
    o += '<ellipse cx="0" cy="-60" rx="66" ry="14" fill="#f2ece0" stroke="#7a1020" stroke-width="3"></ellipse>'
    return o + '</g>'


def drummer(x, y, t, face=1, s=1.0):
    P = stand(x, y, face)
    hit = (t % BEAT) / BEAT
    up = 1 - ease_out(clamp(hit / 0.25)) if hit < 0.25 else ease((hit - 0.25) / 0.75)
    hit2 = ((t + BEAT / 2) % BEAT) / BEAT
    up2 = 1 - ease_out(clamp(hit2 / 0.25)) if hit2 < 0.25 else ease((hit2 - 0.25) / 0.75)
    dx, dy = x + 70 * face, y - 230
    P["elbow"] = (x + 50 * face, y - 300 + 20 * up); P["hand"] = (dx + 10 * face, dy - 70 - 80 * up)
    P["elbow2"] = (x + 30 * face, y - 300 + 20 * up2); P["hand2"] = (dx - 20 * face, dy - 70 - 80 * up2)
    o = character(P, face, "crowd", "stern", t=t) + crossbelt(P, face) + tricorn(P["head"], face)
    o += drum(dx, dy)
    for (hx, hy), u in ((P["hand"], up), (P["hand2"], up2)):
        o += '<path d="M %s %s L %s %s" stroke="#e8d8b0" stroke-width="6" stroke-linecap="round"></path>' % (f(hx), f(hy), f(dx + (hx - dx) * 0.2), f(dy - 60 - 10 * u))
    return o


def corridor(t, vx, cam_x, expr="scream", officer_on=True, hunch=0.5, face=1, sp=4.0, front=True, back=True, bare=True, guard=True, collapse=0.0):
    o = [parade_bg(t, cam_x - 1200, cam_x + 1200)]
    hits = []
    if back:
        base = int((cam_x - 900) // SP) * SP
        for j in range(14):
            x = base + j * SP + 40
            i = int(x // SP) + 100
            so, k, tip = soldier(x, GR - 40, t, i, vx)
            o.append('<g opacity="0.82">' + so + '</g>')
            if k > 0.86:
                hits.append((tip, k))
    # victim
    if collapse > 0:
        P = lerp_pose(walk_pose(vx, GR + 130, face, t, sp, hunch), kneel(vx, GR + 130, face), clamp(collapse * 2))
        if collapse > 0.5:
            P = lerp_pose(P, curled(vx, GR + 50, face, 0), clamp((collapse - 0.5) * 2))
    else:
        P = walk_pose(vx, GR + 130, face, t, sp, hunch, guard)
    flinch = any(k > 0.92 for _, k in hits)
    if flinch:
        P = shift_pose(P, 6 * face, 4)
    o.append('<ellipse cx="%s" cy="%s" rx="190" ry="300" fill="#ff2d55" opacity="0.12" filter="url(#glowBig)"></ellipse>' % (f(P["hip"][0]), f(P["hip"][1] - 60)))
    o.append(victim(P, face, expr, t, bare))
    if officer_on:
        oo, OP = officer(vx + 300 * face, GR + 130, t, -face, True, bayo_to=(P["neck"][0] + 40 * face, P["neck"][1] + 60))
        o.append(oo)
    for (tx, ty), k in hits:
        kk = (k - 0.86) / 0.14
        o.append(impact_star(P["neck"][0] - 10 * face, P["neck"][1] + 70 + 20 * math.sin(tx), kk, 46))
    if front:
        o.append(front_silhouettes(t, vx, cam_x))
    return "".join(o), P


# --------------------------- shots ---------------------------
def hook_view(t, zoom_out=True, title=True):
    vx = 520 + VSPEED * t
    w, P = corridor(t, vx, vx, "scream", officer_on=True, hunch=0.6)
    k = ease(clamp((t - T["spiess"] + 0.25) / 0.8)) if zoom_out else 0.0
    z = lerp(2.3, 0.95, k)
    cx = lerp(P["neck"][0] + 30, vx + 60, k); cy = lerp(P["neck"][1] + 90, GR - 260, k)
    over = ''
    if title:
        over += pop_text("DIESES WORT SAGST DU STÄNDIG…", 540, 1650, 78, t, -1, "#fff", glow=True, dur=T["folter"] - 0.1 + 1)
        over += pop_text("…ES WAR FOLTER!", 540, 1650, 110, t, T["folter"] - 0.1, "#ff2a3d", glow=True, dur=T["spiess"] - T["folter"] - 0.15)
        over += pop_text("SPIESSRUTENLAUFEN!", 540, 1650, 104, t, T["spiess"] - 0.1, "#ff2a3d", glow=True)
    sh = 5 * math.sin(t * 41) * (1 - k)
    return w, (cx + sh, cy, z), over


def shot_hook(t, t0, t1):
    return hook_view(t)


def shot_prussia(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = parade_bg(t)
    # line of soldiers standing at attention
    for j in range(8):
        x = -100 + j * 170
        so, _, _ = soldier(x, GR, t, j, None, "rest")
        w += so
    over = pop_text("PREUSSEN · 1750", 540, 1650, 110, t, T["preussen"] - 0.05, "#fff", glow=True)
    return w, (540, lerp(900, 980, u), lerp(1.0, 1.15, u)), over


def field_bg(t):
    o = ['<rect x="-3000" y="-1500" width="9000" height="5000" fill="url(#xSky)"></rect>']
    o.append('<circle cx="760" cy="430" r="62" fill="#f2e6e6" opacity="0.85"></circle>')
    o.append('<path d="M -2000 1180 Q -600 1080 400 1150 T 3000 1120 L 3000 3000 L -2000 3000 Z" fill="#141018"></path>')
    for i in range(14):
        x = -800 + i * 200
        o.append(tree(x, 1150, 0.9 + 0.2 * (i % 3)) if i % 3 == 0 else '')
    o.append('<rect x="-3000" y="%s" width="9000" height="2000" fill="#1a141a"></rect>' % (GR - 80))
    # fence
    for i in range(30):
        x = -1500 + i * 140
        o.append('<rect x="%s" y="%s" width="14" height="150" fill="#3a2a20"></rect>' % (x, GR - 220))
    o.append('<rect x="-1500" y="%s" width="4200" height="12" fill="#3a2a20"></rect><rect x="-1500" y="%s" width="4200" height="12" fill="#3a2a20"></rect>' % (GR - 200, GR - 130))
    return "".join(o)


def shot_desert(t, t0, t1):
    tg = T["gefasst"]
    if t < tg - 0.35:
        vx = 1150 - 260 * (t - t0)
        w = field_bg(t)
        P = walk_pose(vx, GR + 40, -1, t, 11.0, 0.4, guard=False)
        P["elbow"] = (P["shoulder"][0] - 50, P["shoulder"][1] + 40); P["hand"] = (P["shoulder"][0] - 90, P["shoulder"][1] + 10)
        P["elbow2"] = (P["shoulder"][0] + 50, P["shoulder"][1] + 60); P["hand2"] = (P["shoulder"][0] + 80, P["shoulder"][1] + 110)
        w += character(P, -1, "victim", "fear", t=t) + shirt(P, -1) + tricorn(P["head"], -1)
        # lanterns chasing far behind
        for i in range(2):
            lx = vx + 520 + 80 * i
            w += lantern(lx, GR - 260 + 10 * math.sin(t * 9 + i), t)
        over = pop_text("DESERTIERT", 540, 1650, 120, t, T["desertiert"] - 0.1, "#ff2a3d", glow=True)
        return w, (vx - 40, GR - 330, 1.25), over
    # caught: two guards grab his arms
    k = ease(clamp((t - tg + 0.35) / 0.3))
    vx = 560
    w = field_bg(t)
    P = stand(vx, GR + 40, -1)
    P = shift_pose(P, 8 * math.sin(t * 18), 0)
    P["elbow"] = (vx - 60, GR - 280); P["hand"] = (vx - 110, GR - 300)
    P["elbow2"] = (vx + 60, GR - 280); P["hand2"] = (vx + 110, GR - 300)
    w += character(P, -1, "victim", "scream", t=t) + shirt(P, -1) + tricorn(P["head"], -1)
    for gx, fc, hk in ((lerp(220, 380, k), 1, "hand"), (lerp(900, 740, k), -1, "hand2")):
        G_ = stand(gx, GR + 40, fc)
        G_["elbow"] = (gx + 70 * fc, GR - 290); G_["hand"] = P[hk]
        w += character(G_, fc, "crowd", "stern", t=t) + crossbelt(G_, fc) + tricorn(G_["head"], fc)
    w += lantern(250, GR - 120, t)
    over = stamp_red("GEFASST!", t, tg - 0.05, 1650, 130, 600)
    return w, (560, GR - 330, lerp(1.1, 1.3, clamp((t - tg) / 1.5))), over


def shot_rows(t, t0, t1):
    """perspective: two long rows converging to the horizon, victim small in the middle."""
    w = parade_bg(t)
    VPX, VPY = 540, GR - 140
    n = 13
    for side in (-1, 1):
        for d in range(n, 0, -1):
            z_ = d / n
            sc = 0.12 + 0.95 * (1 - z_) ** 1.6
            x = VPX + side * (60 + 520 * (1 - z_) ** 1.6)
            y = VPY + 820 * (1 - z_) ** 1.6
            raised = t > T["rute"] - 0.4 - (1 - z_) * 0.4
            so, _, _ = soldier(0, 0, t, d * 3 + (side > 0), None, "raised" if raised else "rest")
            w += scaled(so, x, y, sc) if side < 0 else '<g transform="translate(%s %s) scale(%s %s)">%s</g>' % (f(x), f(y), f(-sc), f(sc), so)
    n200 = int(200 * ease(clamp((t - T["zweihundert"]) / 1.6)))
    over = '<text x="540" y="1560" text-anchor="middle" font-family="Anton" font-size="200" fill="#ff2a3d" stroke="#000" stroke-width="10" paint-order="stroke" filter="url(#glowBig)">%d</text>' % n200 if t > T["zweihundert"] - 0.1 else ''
    over += pop_text("SOLDATEN", 540, 1690, 80, t, T["kameraden"] - 0.1, "#fff", glow=True, dur=T["jeder"] - T["kameraden"] - 0.1)
    over += pop_text("JEDER EINE RUTE", 540, 1690, 80, t, T["jeder"] - 0.1, "#ffb21a", glow=True)
    u = (t - t0) / (t1 - t0)
    return w, (540, lerp(1060, 1000, u), lerp(1.0, 1.12, u)), over


def shot_shirt(t, t0, t1):
    tr = T["reissen"]
    w = parade_bg(t)
    if t < T["du_m"] - 0.1:
        vx = 540
        P = stand(vx, GR + 40, 1)
        P = shift_pose(P, 4 * math.sin(t * 15), 0)
        off = clamp((t - tr) / 0.45)
        G_ = stand(820, GR + 40, -1)
        pull = ease(clamp((t - tr + 0.15) / 0.3))
        G_["elbow"] = (lerp(760, 790, pull), GR - 290); G_["hand"] = (lerp(620, 880, pull), lerp(GR - 250, GR - 380, pull))
        w += character(P, 1, "victim", "fear" if off < 1 else "scream", t=t)
        w += shirt(P, 1, off, G_["hand"][0], G_["hand"][1]) if off < 1 else shirt(P, 1, 1.0, G_["hand"][0] + 10, G_["hand"][1] + 30)
        w += character(G_, -1, "crowd", "grin", t=t) + crossbelt(G_, -1) + tricorn(G_["head"], -1)
        G2 = stand(300, GR + 40, 1)
        G2["elbow"] = (360, GR - 300); G2["hand"] = (P["shoulder"][0] - 20, P["shoulder"][1] + 40)
        w += character(G2, 1, "crowd", "stern", t=t) + crossbelt(G2, 1) + tricorn(G2["head"], 1)
        over = pop_text("HEMD RUNTER", 540, 1650, 120, t, tr - 0.05, "#fff", glow=True)
        return w, (560, GR - 330, lerp(1.35, 1.6, clamp((t - t0) / 2))), over
    # shove into the corridor
    k = ease(clamp((t - T["du_m"]) / 0.5))
    vx = 380 + 120 * k + VSPEED * max(0, t - T["du_m"] - 0.5)
    w, P = corridor(t, vx, 600, "fear", officer_on=False, hunch=0.3)
    over = pop_text("HINDURCH!", 540, 1650, 130, t, T["hindurch"] - 0.1, "#ff2a3d", glow=True)
    return w, (620, GR - 240, 1.05), over


def shot_officer(t, t0, t1):
    vx = 400 + VSPEED * (t - t0)
    w, P = corridor(t, vx, vx + 150, "pain", officer_on=True, hunch=0.4, front=True)
    w += label(vx + 300, P["head"][1] - 100, "OFFIZIER", t, T["offizier"] - 0.05)
    tb = T["bajonett"]
    if t > tb - 0.2:
        w += label(P["neck"][0] + 110, P["neck"][1] + 10, "BAJONETT", t, tb - 0.1, "#ff2a3d")
    over = pop_text("GEHT RÜCKWÄRTS", 540, 1650, 100, t, T["rueckwaerts"] - 0.1, "#fff", glow=True, dur=tb - T["rueckwaerts"] - 0.2)
    over += pop_text("AN DEINER BRUST", 540, 1650, 100, t, tb - 0.1, "#ff2a3d", glow=True, dur=T["du_k"] - tb - 0.15)
    over += stamp_red("KEIN ENTKOMMEN", t, T["rennen"] - 0.1, 1650, 100, 760)
    if t < tb - 0.25:
        cam = (vx + 150, GR - 240, lerp(1.15, 1.3, clamp((t - t0) / 1.5)))
    else:
        k = ease(clamp((t - tb + 0.25) / 0.5))
        cam = (lerp(vx + 150, P["neck"][0] + 80, k), lerp(GR - 240, P["neck"][1] + 60, k), lerp(1.3, 2.0, k))
    return w, cam, over


def shot_drums(t, t0, t1):
    if t < T["damit"] - 0.1:
        w = parade_bg(t)
        w += drummer(420, GR + 40, t, 1) + drummer(700, GR + 40, t + 0.1, 1)
        over = pop_text("DIE TROMMELN", 540, 1650, 120, t, T["trommeln"] - 0.1, "#ffb21a", glow=True)
        u = (t - t0) / max(0.1, T["damit"] - t0)
        return w, (560, GR - 300, lerp(1.4, 1.65, u)), over
    vx = 600 + VSPEED * (t - t0)
    w, P = corridor(t, vx, vx, "scream", officer_on=True, hunch=0.6)
    over = '<rect width="1080" height="1920" fill="#000" opacity="0.25"></rect>'
    over += pop_text("NIEMAND HÖRT DICH", 540, 1650, 100, t, T["niemand"] - 0.1, "#ff2a3d", glow=True)
    return w, (P["head"][0] + 20, P["head"][1] + 120, 2.2 + 0.1 * math.sin(t * 2)), over


def shot_laps(t, t0, t1):
    # fast laps: direction flips each lap
    n_lap = 1 + int(19 * clamp((t - t0) / (T["viele"] - t0)))
    lap_t = (t - t0) / (T["viele"] - t0) * 20 % 1.0
    face = 1 if n_lap % 2 else -1
    vx = (200 + 800 * lap_t) if face > 0 else (1000 - 800 * lap_t)
    w, P = corridor(t, vx, 600, "pain", officer_on=True, hunch=0.8, face=face, sp=6.0, front=True)
    lap = min(10, (n_lap + 1) // 2)
    over = '<text x="540" y="1580" text-anchor="middle" font-family="Anton" font-size="190" fill="#ff2a3d" stroke="#000" stroke-width="10" paint-order="stroke" filter="url(#glowBig)">%d×</text>' % lap
    over += pop_text("HIN", 540, 1700, 80, t, T["zehn1"] - 0.1, "#fff", glow=True, dur=T["zehn2"] - T["zehn1"] - 0.1)
    over += pop_text("UND ZURÜCK", 540, 1700, 80, t, T["zehn2"] - 0.1, "#fff", glow=True)
    return w, (600, GR - 260, 1.05), over


def shot_dead(t, t0, t1):
    col = ease(clamp((t - t0) / 1.0))
    vx = 560
    w, P = corridor(t, vx, 560, "pain", officer_on=False, hunch=0.8, collapse=col, front=False)
    over = '<rect width="1080" height="1920" fill="#000" opacity="%s"></rect>' % f(0.2 + 0.25 * clamp((t - t0) / 2))
    over += pop_text("VIELE STARBEN", 540, 1650, 120, t, T["ueberlebt"] - 0.1, "#ff2a3d", glow=True)
    u = (t - t0) / (t1 - t0)
    return w, (560, GR - 60, lerp(1.5, 1.9, u)), over


def shot_end(t, t0, t1):
    tt = t - T["dieses_end"]
    w, cam, over = hook_view(tt, zoom_out=False, title=False)
    over += pop_text("UND WIEDER…", 540, 1650, 110, t, T["trommeln_end"] - 0.1, "#ff2a3d", glow=True)
    return w, cam, over


SHOTS = [
    (0.0, shot_hook), (T["preussen"] - 0.15, shot_prussia), (T["ein"] - 0.15, shot_desert), (T["zweihundert"] - 0.15, shot_rows),
    (T["sie_r"] - 0.1, shot_shirt), (T["vor"] - 0.15, shot_officer), (T["die_t"] - 0.1, shot_drums), (T["zehn1"] - 0.1, shot_laps),
    (T["viele"] - 0.1, shot_dead), (T["dieses_end"] - 0.05, shot_end),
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
