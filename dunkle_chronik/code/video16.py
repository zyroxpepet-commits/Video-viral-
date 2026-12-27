"""Dunkle Chronik Nr. 16 - Säcken. Writes one SVG per frame (JSON lines)."""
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
    ("sack0", "Sack", 0.9), ("schlange0", "Schlange", 1.94), ("und0", "UND", 2.74), ("sinkt", "SINKT", 3.46), ("wasser0", "WASSER", 4.1),
    ("wie", "Wie", 4.74), ("gesaeckt", "gesäckt", 6.26), ("deutschland", "Deutschland", 7.62), ("jahr", "1700", 8.66), ("du_hast", "Du", 9.78),
    ("vater", "Vater", 10.98), ("getoetet", "getötet", 11.46), ("strafe", "Strafe", 13.44), ("sie_stecken", "Sie", 14.15), ("ledersack0", "Ledersack", 15.28),
    ("tiere", "Tiere", 17.04), ("hund0", "Hund", 17.84), ("hahn0", "Hahn", 18.71), ("schlange1", "Schlange", 19.68), ("der_sack", "Der", 20.39),
    ("zugenaeht", "zugenäht", 21.04), ("dunkel", "dunkel", 22.48), ("luft", "Luft", 23.36), ("sie_tragen", "Sie", 23.91), ("fluss0", "Fluss", 24.88),
    ("hinein", "hinein", 26.16), ("das_wasser", "Das", 26.55), ("hund1", "Hund", 28.07), ("hahn1", "Hahn", 29.11), ("schlange2", "Schlange", 30.88),
    ("bein", "Bein", 32.16), ("trittst", "trittst", 33.03), ("schreist", "schreist", 33.84), ("niemand0", "niemand", 34.85), ("nach", "Nach", 36.05),
    ("still", "still", 37.73), ("am", "Am", 38.69), ("fischer", "Fischer", 39.89), ("niemand1", "Niemand", 42.29), ("ueberlebt", "überlebt", 43.25),
    ("und_das", "Und", 43.89), ("schlimmste", "Schlimmste", 44.21), ("wirklich", "wirklich", 46.93), ("jh", "Jahrhundert", 48.53), ("man", "Man", 49.25),
    ("saecken", "Säcken", 50.53)]:
    T[key] = wn(word, ap)

IMPACTS = [(T["schlange0"], 0.4), (T["sinkt"], 0.6), (T["getoetet"], 0.5), (T["schlange1"], 0.4), (T["zugenaeht"], 0.3), (T["hinein"], 0.8),
           (T["bein"], 0.4), (T["ueberlebt"], 0.4), (T["saecken"], 0.7)]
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



# ================= Säcken shots =================
KEY = {w.lower() for w in ["Sack", "Schlange", "SACK", "SINKT", "WASSER", "gesäckt", "Deutschland", "1700", "Vater", "getötet", "Strafe", "Ledersack", "Tiere", "Hund", "Hahn", "zugenäht", "dunkel", "Luft", "Fluss", "hinein", "Wasser", "bellt", "flattert", "kriecht", "Bein", "trittst", "schreist", "niemand", "still", "Fischer", "Niemand", "überlebt", "Schlimmste", "wirklich", "Säcken"]}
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



# ---------------- animals ----------------
def snake(t, x, y, s=1.0, glow=0.0, ph=0.0, L=260):
    pts = []
    for i in range(24):
        u = i / 23
        pts.append((x + (u - 0.5) * L, y + 26 * math.sin(u * 9 + t * 5 + ph)))
    d = "M %s" % " L ".join("%s %s" % (f(px), f(py)) for px, py in pts)
    o = '<g transform="translate(%s %s) scale(%s) translate(%s %s)">' % (f(x), f(y), f(s), f(-x), f(-y))
    if glow > 0:
        o += '<path d="%s" stroke="#ff2a3d" stroke-width="40" fill="none" opacity="%s" filter="url(#glow)" stroke-linecap="round"></path>' % (d, f(glow))
    o += '<path d="%s" stroke="#2f7a2a" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>' % d
    o += '<path d="%s" stroke="#a8e070" stroke-width="5" fill="none" stroke-dasharray="6 12" stroke-linecap="round"></path>' % d
    hx, hy = pts[-1]
    o += '<ellipse cx="%s" cy="%s" rx="22" ry="15" fill="#2f7a2a" stroke="#a8e070" stroke-width="2"></ellipse>' % (f(hx + 10), f(hy))
    o += '<circle cx="%s" cy="%s" r="4.5" fill="#ffd21a"></circle>' % (f(hx + 16), f(hy - 6))
    if math.sin(t * 9 + ph) > 0:
        o += '<path d="M%s %s l 22 0 l 6 -6 M %s %s l 6 6" stroke="#ff2a3d" stroke-width="3" fill="none"></path>' % (f(hx + 30), f(hy + 3), f(hx + 52), f(hy + 3))
    return o + '</g>'


def dog(t, x, y, s=1.0, bark=0.0, face=1):
    m = 6 * bark * max(0, math.sin(t * 22))
    g = ('<ellipse cx="0" cy="0" rx="62" ry="34" fill="#8a5a32" stroke="#ff4d6d" stroke-width="3"></ellipse>'
         '<path d="M -50 20 l -8 40 M -25 25 l -2 38 M 30 25 l 2 38 M 50 20 l 8 40" stroke="#6a4224" stroke-width="12" stroke-linecap="round"></path>'
         '<path d="M -58 -10 q -30 -30 -24 -50" stroke="#8a5a32" stroke-width="10" fill="none" stroke-linecap="round"></path>'
         '<ellipse cx="70" cy="-28" rx="30" ry="24" fill="#8a5a32" stroke="#ff4d6d" stroke-width="3"></ellipse>'
         '<path d="M 92 -26 l 26 4 l -2 %s l -24 0 Z" fill="#8a5a32" stroke="#ff4d6d" stroke-width="2"></path>'
         '<path d="M 58 -48 q -10 20 4 32" fill="#5a3418"></path>'
         '<circle cx="80" cy="-34" r="5" fill="#fff"></circle><circle cx="81" cy="-34" r="2.5" fill="#000"></circle>'
         '<circle cx="118" cy="-22" r="5" fill="#1a0a0a"></circle>') % f(12 + m)
    return '<g transform="translate(%s %s) scale(%s %s)">%s</g>' % (f(x), f(y), f(s * face), f(s), g)


def rooster(t, x, y, s=1.0, flap=0.0, face=1):
    a = 30 * flap * math.sin(t * 25)
    g = ('<path d="M -40 -10 q -60 -40 -50 -90 q 20 30 40 40 q -10 -40 10 -70 q 10 40 30 70 Z" fill="#2a3a8a" stroke="#ff4d6d" stroke-width="2"></path>'
         '<ellipse cx="0" cy="0" rx="46" ry="36" fill="#c86a2a" stroke="#ff4d6d" stroke-width="3"></ellipse>'
         '<g transform="rotate(%s -5 -10)"><path d="M -5 -10 q -40 -10 -50 30 q 30 -5 50 -10 Z" fill="#a84a1a" stroke="#ff4d6d" stroke-width="2"></path></g>'
         '<path d="M 30 -20 q 10 -40 28 -46 q 14 6 10 30 Z" fill="#c86a2a" stroke="#ff4d6d" stroke-width="2"></path>'
         '<path d="M 46 -66 q 4 -16 10 -4 q 4 -14 10 0 q 6 -10 8 6 Z" fill="#ff2a3d"></path>'
         '<path d="M 68 -50 l 16 6 l -16 6 Z" fill="#ffb21a"></path><path d="M 62 -38 q 4 14 -4 16" fill="#ff2a3d"></path>'
         '<circle cx="60" cy="-52" r="4" fill="#fff"></circle><circle cx="61" cy="-52" r="2" fill="#000"></circle>'
         '<path d="M -10 34 l -4 30 l -10 6 M 14 34 l 2 30 l 10 6" stroke="#ffb21a" stroke-width="5" fill="none"></path>') % f(a)
    return '<g transform="translate(%s %s) scale(%s %s)">%s</g>' % (f(x), f(y), f(s * face), f(s), g)


# ---------------- sack ----------------
SACK_D = "M -230 -300 C -250 -100 -260 120 -210 260 C -150 330 150 330 210 260 C 260 120 250 -100 230 -300 C 120 -330 -120 -330 -230 -300 Z"


def sack(t, x, y, s=1.0, animals=("snake", "dog", "hahn"), sewn=1.0, snake_glow=0.0, expr="scream", chaos=0.0, alpha=0.32, sway=0.0, rot=0.0,
         snake_up=0.0, bub=True, dead=False):
    """translucent (x-ray) leather sack with the victim and animals inside; centre (x,y)."""
    o = ['<g transform="translate(%s %s) rotate(%s) scale(%s)">' % (f(x), f(y), f(rot + 4 * math.sin(t * 3) * sway), f(s))]
    o.append('<path d="%s" fill="#ff2d55" opacity="0.35" filter="url(#glow)"></path>' % SACK_D)
    o.append('<path d="%s" fill="#6a4426" opacity="0.55"></path>' % SACK_D)
    # victim (curled, facing right)
    P = curled(-40, 90, 1, math.sin(t * 7) * (1.2 * chaos + 0.3))
    o.append(character(P, 1, "victim", "dead" if dead else expr, t=t))
    if "dog" in animals:
        o.append(dog(t, -120, 210, 0.95, chaos, 1))
    if "hahn" in animals:
        o.append(rooster(t, 140, 200, 0.95, chaos, -1))
    if "snake" in animals:
        sy = lerp(-170, 120, 1 - snake_up)
        o.append(snake(t, 235, -70, 1.1, snake_glow, 0.0, -230))
    o.append('<path d="%s" fill="#a87a4a" opacity="%s"></path>' % (SACK_D, f(alpha)))
    o.append('<path d="%s" fill="none" stroke="#e0a860" stroke-width="10"></path>' % SACK_D)
    o.append('<path d="%s" fill="none" stroke="#ff4d6d" stroke-width="3"></path>' % SACK_D)
    if sewn > 0:
        n = int(18 * clamp(sewn))
        for i in range(n):
            xx = -220 + i * 25
            o.append('<path d="M %s -322 l 12 26" stroke="#f2e6c8" stroke-width="5" stroke-linecap="round"></path>' % xx)
    o.append('</g>')
    out = "".join(o)
    hx, hy = P["head"]
    ar = math.radians(rot)
    gx = x + s * (hx * math.cos(ar) - hy * math.sin(ar)); gy = y + s * (hx * math.sin(ar) + hy * math.cos(ar))
    if bub:
        out += bubbles(t, x + 60 * s, y - 300 * s, 18, 3, 120 * s, 260)
    return out, (gx, gy)


def ring(x, y, r_, label, t, t0, col="#ff2a3d"):
    if t < t0:
        return ""
    k = back_out(clamp((t - t0) / 0.25))
    return ('<g transform="translate(%s %s) scale(%s)"><circle cx="0" cy="0" r="%s" fill="none" stroke="%s" stroke-width="8" filter="url(#glow)"></circle>%s</g>') % (
        f(x), f(y), f(k), r_, col, txt(label, 0, -r_ - 22, 54, "#fff", "Anton", stroke=8))


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    sink = ease(clamp((t - T["sinkt"] + 0.15) / 1.2))
    x, y = 540, 1150 + 420 * sink
    w = underwater(t)
    sg = clamp((t - T["schlange0"] + 0.15) / 0.25) * (0.6 + 0.4 * math.sin(t * 16))
    so, head = sack(t, x, y, 1.35, snake_glow=sg, chaos=1.0, sway=1.0)
    w += so + surface(t, 0.2)
    z = lerp(1.5, 1.05, ease(clamp((t - T["sack0"]) / 1.4)))
    cx, cy = head[0] + 60, head[1] + 120
    if sink > 0:
        cx = lerp(cx, x, sink * 0.5)
    sh = 6 * math.sin(t * 41)
    over = ""
    return w, (cx + sh, cy, z), over


def shot_question(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = underwater(t, 0.8)
    so, head = sack(t, 540, 1300 + 200 * u, 1.0, chaos=0.6, sway=0.6)
    w += so + surface(t, 0.25)
    over = pop_text("GESÄCKT?", 540, 1660, 130, t, T["gesaeckt"] - 0.1, "#9fdcff", glow=True)
    return w, (540, 1150, 0.85 + 0.05 * u), over


def shot_village(t, t0, t1):
    u = t - t0
    w = village(t)
    J = stand(300, 1500, 1)
    pt = ease(clamp((t - T["getoetet"] + 0.3) / 0.3))
    J["elbow"] = (lerp(316, 360, pt), lerp(1230, 1150, pt)); J["hand"] = (lerp(320, 430, pt), lerp(1300, 1120, pt))
    w += character(J, 1, "judge", "stern", t=t)
    V = stand(780, 1500, -1)
    w += character(V, -1, "victim", "fear", t=t)
    over = pop_text("DEUTSCHLAND UM 1700", 540, 1640, 96, t, T["deutschland"] - 0.05, "#fff", glow=True, dur=T["du_hast"] - T["deutschland"])
    over += stamp_red("VATERMORD", t, T["getoetet"] - 0.15, 1640, 130, 680)
    over += pop_text("NUR EINE STRAFE", 540, 560, 100, t, T["strafe"] - 0.3, "#ffb21a", glow=True)
    return w, (560, 1150, 1.05 + 0.03 * u), over


def shot_pack(t, t0, t1):
    w = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#0a0608"></rect><circle cx="540" cy="960" r="760" fill="#3a1a10" opacity="0.7" filter="url(#xBlur14)"></circle>'
    an = []
    if t >= T["hund0"] - 0.15: an.append("dog")
    if t >= T["hahn0"] - 0.15: an.append("hahn")
    if t >= T["schlange1"] - 0.15: an.append("snake")
    so, head = sack(t, 540, 1020, 1.4, animals=tuple(an), sewn=0, chaos=0.3, alpha=0.2, bub=False, expr="fear",
                    snake_glow=0.6 * clamp((t - T["schlange1"] + 0.15) / 0.2))
    w += so
    w += ring(540 - 120 * 1.4, 1020 + 210 * 1.4, 110, "HUND", t, T["hund0"] - 0.1, "#ffb21a")
    w += ring(540 + 140 * 1.4, 1020 + 200 * 1.4, 110, "HAHN", t, T["hahn0"] - 0.1, "#ffb21a")
    w += ring(540 + 190 * 1.4, 1020 - 40 * 1.4, 130, "SCHLANGE", t, T["schlange1"] - 0.1)
    over = pop_text("IN EINEN LEDERSACK", 540, 1700, 96, t, T["ledersack0"] - 0.2, "#fff", glow=True, dur=T["tiere"] - T["ledersack0"])
    over += pop_text("DANN DIE TIERE…", 540, 1700, 100, t, T["tiere"] - 0.15, "#ffb21a", glow=True, dur=T["hund0"] - T["tiere"])
    return w, (540, 980, 1.0), over


def shot_sew(t, t0, t1):
    sew = clamp((t - T["zugenaeht"] + 0.4) / 0.8)
    w = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#0a0608"></rect>'
    so, head = sack(t, 540, 1150, 1.4, sewn=sew, chaos=0.4, alpha=0.32 + 0.5 * clamp((t - T["dunkel"] + 0.2) / 0.6), bub=False, expr="fear")
    w += so
    nx = 540 + 1.4 * (-220 + 25 * 18 * sew)
    if sew < 1:
        w += '<path d="M%s %s l 50 -70" stroke="#e0e4ee" stroke-width="6" stroke-linecap="round"></path>' % (f(nx), f(1150 - 322 * 1.4))
    dk = clamp((t - T["dunkel"] + 0.2) / 0.6)
    over = '<rect width="1080" height="1920" fill="#000" opacity="%s"></rect>' % f(0.55 * dk)
    over += pop_text("ZUGENÄHT", 540, 1640, 130, t, T["zugenaeht"] - 0.1, "#fff", glow=True, dur=T["luft"] - T["zugenaeht"] - 0.2)
    over += pop_text("KAUM LUFT", 540, 1640, 130, t, T["luft"] - 0.15, RED, glow=True)
    z = lerp(1.0, 1.4, ease(clamp((t - t0) / (t1 - t0))))
    return w, (540, lerp(900, 1050, dk), z), over


def shot_throw(t, t0, t1):
    w = bank_scene(t, crowd=True)
    k = clamp((t - T["hinein"] + 0.6) / 0.6)
    if t < T["hinein"] - 0.6:
        walk = clamp((t - t0) / (T["hinein"] - 0.6 - t0))
        x, y = lerp(-300, BANK_X - 120, walk), SURF - 330
        rot = 0
    else:
        x = lerp(BANK_X - 120, 660, k); y = lerp(SURF - 330, SURF + 120, k * k) - 160 * math.sin(math.pi * k)
        rot = lerp(0, 70, k)
    so, head = sack(t, x, y, 0.55, chaos=0.8, sway=1.0, rot=rot, bub=t > T["hinein"])
    w += so + surface(t, 0.3)
    w += splash(t, 660, SURF, T["hinein"] - 0.05)
    over = pop_text("ZUM FLUSS", 540, 1660, 120, t, T["fluss0"] - 0.1, "#9fdcff", glow=True, dur=T["hinein"] - T["fluss0"] - 0.2)
    over += pop_text("HINEIN!", 540, 1660, 150, t, T["hinein"] - 0.1, RED, glow=True)
    return w, (360, SURF - 60, 0.9), over


def shot_chaos(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = underwater(t, 0.9)
    su = clamp((t - T["schlange2"] + 0.2) / (T["bein"] + 0.3 - T["schlange2"]))
    so, head = sack(t, 540, 1150 + 120 * u, 1.55, chaos=1.6, sway=1.5, snake_glow=0.8 * su, snake_up=0.0, expr="scream")
    w += so
    wt = clamp((t - t0) / 1.0)
    w += bubbles(t, 540, 1150 - 380, 40, 8, 200, 380)
    cam = (540, 1150 + 120 * u, 1.0)
    if t >= T["hund1"] - 0.15:
        cam = (540 - 160 * 1.55, 1150 + 120 * u + 200 * 1.55, 1.6)
    if t >= T["hahn1"] - 0.15:
        cam = (540 + 150 * 1.55, 1150 + 120 * u + 190 * 1.55, 1.6)
    if t >= T["schlange2"] - 0.15:
        cam = (540 + 40 * 1.55, 1150 + 120 * u - 60 * 1.55, 1.25)
    over = '<rect width="1080" height="1920" fill="#4aa0ff" opacity="%s"></rect>' % f(0.2 * (1 - wt))
    over += pop_text("WASSER DRINGT EIN!", 540, 1660, 100, t, t0 + 0.1, "#9fdcff", glow=True, dur=T["hund1"] - t0 - 0.3)
    over += pop_text("DIE SCHLANGE!", 540, 1660, 130, t, T["schlange2"] - 0.1, RED, glow=True)
    sh = 8 * math.sin(t * 47)
    return w, (cam[0] + sh, cam[1], cam[2]), over


def shot_scream(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = underwater(t, 0.8)
    so, head = sack(t, 540, 1300, 1.8, chaos=1.4, sway=1.2)
    w += so
    w += bubbles(t, head[0] + 40, head[1], 30, 9, 60, 420)
    over = pop_text("NIEMAND HÖRT DICH", 540, 1660, 110, t, T["niemand0"] - 0.1, "#fff", glow=True)
    return w, (head[0] + 40, head[1] + 160, 1.5 + 0.2 * u), over


def shot_still(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = underwater(t, 0.6 * (1 - u) + 0.15)
    so, head = sack(t, 540, lerp(1500, 1780, ease(u)), 1.1, chaos=lerp(0.6, 0, u), sway=lerp(0.6, 0, u), bub=u < 0.5, dead=t >= T["still"])
    w += so
    over = '<rect width="1080" height="1920" fill="#000" opacity="%s"></rect>' % f(0.4 * u)
    over += pop_text("STILL.", 540, 1660, 140, t, T["still"] - 0.1, "#fff", glow=False)
    return w, (540, 1550, 0.95), over


def shot_morning(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    o = ['<defs><linearGradient id="mSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a5a9a"></stop><stop offset="1" stop-color="#ffb08a"></stop></linearGradient></defs>',
         '<rect x="-1500" y="-1500" width="4080" height="%s" fill="url(#mSky)"></rect>' % (1500 + SURF)]
    o.append('<circle cx="860" cy="%s" r="90" fill="#ffd8a0" opacity="0.9"></circle>' % (SURF - 40))
    o.append('<rect x="-1500" y="%s" width="4080" height="3000" fill="#2a5a7a"></rect>' % SURF)
    for i in range(8):
        o.append('<path d="M %s %s q 60 -10 120 0" stroke="#ffd8b0" stroke-width="4" fill="none" opacity="0.6"></path>' % (f(300 + i * 90 + 30 * math.sin(t + i)), SURF + 30 + i * 40))
    o.append('<path d="M -1500 %s L %s %s L %s 2600 L -1500 2600 Z" fill="#3a2a1a"></path>' % (SURF - 60, BANK_X, SURF - 60, BANK_X - 160))
    o.append('<path d="M -1500 %s L %s %s" stroke="#4a8a3a" stroke-width="14"></path>' % (SURF - 62, BANK_X, SURF - 62))
    pull = ease(clamp((t - T["fischer"] + 0.3) / 1.6))
    sx, sy = lerp(560, BANK_X - 40, pull), lerp(SURF + 60, SURF - 140, pull)
    so, head = sack(t, sx, sy, 0.5, chaos=0, sway=0, bub=False, alpha=0.85, rot=-80, dead=True)
    o.append(so)
    for i, fx in enumerate((BANK_X - 220, BANK_X - 360)):
        P = stand(fx, SURF - 60, 1)
        P["elbow"] = (fx + 40, SURF - 280); P["hand"] = (fx + 80, SURF - 250)
        o.append(character(P, 1, "crowd", "fear", hat="cap", t=t))
        o.append('<path d="M%s %s L %s %s" stroke="#d8b070" stroke-width="6" stroke-dasharray="12 4"></path>' % (fx + 80, SURF - 250, f(sx - 40), f(sy - 100)))
    over = pop_text("AM NÄCHSTEN MORGEN…", 540, 560, 96, t, T["am"] - 0.05, "#fff", glow=True, dur=T["niemand1"] - T["am"])
    over += pop_text("NIEMAND ÜBERLEBT", 540, 1660, 120, t, T["niemand1"] - 0.1, RED, glow=True)
    return "".join(o), (380, SURF - 100, 1.0 + 0.08 * u), over


def shot_twist(t, t0, t1):
    loop_t = T["saecken"] + 0.45
    if t >= loop_t:
        return shot_hook(t - loop_t, 0, 1)
    w = underwater(t, 0.35)
    so, head = sack(t, 540, 1700, 1.0, chaos=0, sway=0, bub=False, dead=True)
    w += so + '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#000" opacity="0.55"></rect>'
    over = pop_text("DAS SCHLIMMSTE?", 540, 560, 110, t, T["schlimmste"] - 0.1, "#fff", glow=True, dur=T["wirklich"] - T["schlimmste"] - 0.2)
    over += pop_text("ES GAB ES WIRKLICH", 540, 560, 100, t, T["wirklich"] - 0.15, "#ffb21a", glow=True)
    over += pop_text("NOCH IM 18. JAHRHUNDERT", 540, 690, 76, t, T["jh"] - 0.1, "#fff", glow=True)
    over += stamp_red("DAS SÄCKEN", t, T["saecken"] - 0.1, 1100, 150, 760)
    return w, (540, 1450, 1.0), over


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["deutschland"] - 0.1, shot_village), (T["sie_stecken"] - 0.1, shot_pack),
    (T["der_sack"] - 0.1, shot_sew), (T["sie_tragen"] - 0.1, shot_throw), (T["das_wasser"] - 0.1, shot_chaos), (T["trittst"] - 0.15, shot_scream),
    (T["nach"] - 0.1, shot_still), (T["am"] - 0.1, shot_morning), (T["und_das"] - 0.1, shot_twist),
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
