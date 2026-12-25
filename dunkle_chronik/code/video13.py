"""Dunkle Chronik Nr. 13 - Vierteilung. Writes one SVG per frame (JSON lines)."""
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
    ("vier1", "Vier", 1.3), ("seile", "Seile", 1.62), ("und0", "UND", 2.34), ("mitte", "MITTE", 3.46), ("wie", "Wie", 4.02), ("gevierteilt", "gevierteilt", 5.25),
    ("paris", "Paris", 6.9), ("jahr", "1757", 7.7), ("du_hast", "Du", 9.44), ("koenig", "König", 10.64), ("toeten", "töten", 11.2),
    ("sie_binden", "Sie", 11.68), ("arm", "Arm", 13.6), ("bein", "Bein", 14.88), ("jedes", "Jedes", 15.44), ("pferd", "Pferd", 16.96),
    ("norden", "Norden", 17.6), ("sueden", "Süden", 18.16), ("osten", "Osten", 18.64), ("westen", "Westen", 19.12), ("dann", "Dann", 19.52), ("peitsche", "Peitsche", 20.32),
    ("die_pferde", "Die", 21.04), ("ziehen0", "ziehen", 21.76), ("arme", "Arme", 23.68), ("beine", "Beine", 24.64), ("gestreckt", "gestreckt", 25.76),
    ("menge", "Menge", 26.7), ("schreit", "schreit", 27.09), ("ziehen1", "ziehen", 28.38), ("weiter0", "weiter", 28.77), ("weiter1", "weiter", 29.57),
    ("und_das", "Und", 30.14), ("schlimmste", "Schlimmste", 30.54), ("damiens", "Damiens", 32.85), ("zogen", "zogen", 34.22), ("stunde", "Stunde", 35.26),
    ("schafften", "schafften", 36.3), ("nicht", "nicht", 37.41), ("sie_holten", "Sie", 37.81), ("frische", "frische", 38.38), ("und_w", "Und", 39.41), ("wieder", "wieder", 39.66)]:
    T[key] = wn(word, ap)

IMPACTS = [(0.02, 0.7), (T["seile"], 0.4), (T["mitte"], 0.8), (T["jahr"], 0.4), (T["toeten"], 0.5), (T["arm"], 0.3), (T["bein"], 0.3),
           (T["peitsche"], 0.5), (T["ziehen0"], 0.7), (T["gestreckt"], 0.6), (T["damiens"], 0.4), (T["nicht"], 0.6)]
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



# ================= Vierteilung shots — x-ray style =================
KEY = {w.lower() for w in ["Pferde", "Seile", "MITTE", "gevierteilt", "Paris", "1757", "König", "töten", "Seil", "Arm", "Bein",
                           "Pferd", "Norden", "Süden", "Osten", "Westen", "Peitsche", "ziehen", "Arme", "Beine", "gestreckt",
                           "Menge", "schreit", "weiter", "Schlimmste", "Damiens", "Stunde", "schafften", "nicht", "frische", "wieder"]}
CHUNKS = make_chunks()

GY = 1400                 # ground
BY = 1300                 # body axis (lying)
FX = 800
VSC = 1.15
HZ = GY - 450          # horizon                  # feet anchor (body lies head left)
HL = [(-96, GY + 330), (-10, GY - 300)]      # near (big, low), far (small, high)      # left horses (pull arms)
HR = [(1056, GY + 330), (970, GY - 300)]      # right horses (pull legs)
DEFS13 = ('<defs><linearGradient id="vNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#04061a"></stop><stop offset="1" stop-color="#26306a"></stop></linearGradient>'
          '<radialGradient id="vTorch" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ff7a2a" stop-opacity="0.4"></stop><stop offset="1" stop-color="#ff7a2a" stop-opacity="0"></stop></radialGradient></defs>')


def to_world(p):
    return (FX + p[1] * VSC, BY - p[0] * VSC)


def victim_pose(t, k=0.0, flail=0.0):
    """local (standing) pose, arms overhead; k = stretch 0..1."""
    P = stand(0, 0, 1)
    w = math.sin(t * 9) * flail
    P["elbow"] = (14 + 4 * w, -470 - 40 * k); P["hand"] = (18, -560 - 80 * k)
    P["elbow2"] = (-6, -466 - 40 * k); P["hand2"] = (-4, -552 - 80 * k)
    P["knee"] = (6 + 4 * w, -100 + 20 * k); P["ankle"] = (10, -6 + 70 * k)
    P["knee2"] = (-10, -100 + 20 * k); P["ankle2"] = (-16, -6 + 70 * k)
    P["neck"] = (4, -370 - 10 * k); P["shoulder"] = (2, -352 - 10 * k); P["head"] = (10 + 2 * w, -430 - 14 * k)
    return P


def victim(t, k=0.0, expr="scream", flail=0.6):
    P = victim_pose(t, k, flail)
    return '<g transform="translate(%s %s) scale(%s) rotate(-90)">%s</g>' % (FX, BY, VSC, character(P, 1, "victim", expr, t=t)), P


def horse(x, y, face=1, t=0.0, run=0.0, rear=0.0, s=1.0, dark=0.0):
    """side-view horse, hooves at (x,y). run: gallop amount; rear: 0..1 front up."""
    ph = t * 9
    g = []
    def L(px, py, ang1, ang2, l1=70, l2=72, w1=15, w2=9):
        a1, a2 = math.radians(ang1), math.radians(ang1 + ang2)
        k = (px + math.sin(a1) * l1, py + math.cos(a1) * l1)
        h = (k[0] + math.sin(a2) * l2, k[1] + math.cos(a2) * l2)
        return ('<path d="M%s %s L %s %s L %s %s" stroke="#4a2a1a" stroke-width="%s" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>'
                '<path d="M%s %s L %s %s L %s %s" stroke="#ff4d6d" stroke-width="2.5" fill="none" opacity="0.9"></path>'
                '<rect x="%s" y="%s" width="22" height="12" rx="3" fill="#1e1010"></rect>') % (
            f(px), f(py), f(k[0]), f(k[1]), f(h[0]), f(h[1]), w1, f(px), f(py), f(k[0]), f(k[1]), f(h[0]), f(h[1]), f(h[0] - 11), f(h[1] - 6))
    # legs (local coords: facing right, hooves at y=0)
    sw = run
    hind = [L(-92, -160, -20 * sw * math.sin(ph) - 20 * sw, 30 * sw * max(0, math.sin(ph)), 82, 82, 30, 14),
            L(-66, -160, 20 * sw * math.sin(ph) - 12 * sw, 25 * sw * max(0, -math.sin(ph)), 82, 82, 30, 14)]
    fa = -40 * rear
    front = [L(78, -160, 25 * sw * math.sin(ph + 1) + fa + 10 * sw, -60 * rear - 30 * sw * max(0, math.sin(ph + 1)), 82, 82, 28, 14),
             L(102, -160, -25 * sw * math.sin(ph + 1) + fa - 5 * sw, -60 * rear - 20 * sw * max(0, -math.sin(ph + 1)), 82, 82, 28, 14)]
    g.append(hind[1]); g.append(front[1])
    body = ("M -125 -200 C -130 -250 -90 -265 -40 -262 C 20 -258 70 -262 100 -270 C 130 -300 160 -345 190 -362 "
            "C 205 -370 215 -365 222 -352 L 268 -300 C 274 -290 266 -278 252 -280 L 205 -300 C 185 -290 165 -255 150 -220 "
            "C 140 -180 120 -150 90 -148 L -90 -148 C -120 -150 -128 -170 -125 -200 Z")
    tl = 12 * math.sin(t * 5)
    g.append('<path d="M -124 -215 C -165 -210 -170 -150 %s %s" stroke="#1e1010" stroke-width="22" fill="none" stroke-linecap="round"></path>' % (f(-160 + tl), f(-90)))
    g.append('<path d="%s" fill="#ff2d55" opacity="0.4" filter="url(#glow)"></path>' % body)
    g.append('<path d="%s" fill="#5a3420" stroke="#ff4d6d" stroke-width="4" stroke-linejoin="round"></path>' % body)
    g.append('<path d="M -95 -235 C -40 -250 40 -248 95 -255" stroke="#9a6440" stroke-width="12" fill="none" opacity="0.8" stroke-linecap="round"></path>')
    g.append('<path d="M 108 -272 C 138 -305 168 -350 196 -368" stroke="#1e1010" stroke-width="20" fill="none" stroke-linecap="round"></path>')   # mane
    g.append('<path d="M 200 -360 l -2 -30 l 16 24 Z" fill="#5a3420" stroke="#ff4d6d" stroke-width="3"></path>')     # ear
    g.append('<circle cx="216" cy="-338" r="7" fill="#fff"></circle><circle cx="218" cy="-338" r="3.5" fill="#000"></circle>')
    g.append('<circle cx="258" cy="-292" r="3" fill="#1e1010"></circle>')
    g.append(hind[0]); g.append(front[0])
    # harness: collar + trace to the rear
    g.append('<path d="M 128 -268 C 150 -240 150 -200 140 -180" stroke="#8a5a2a" stroke-width="12" fill="none" stroke-linecap="round"></path>')
    g.append('<path d="M 140 -200 L -125 -205" stroke="#c8903a" stroke-width="6" fill="none"></path>')
    if run > 0.3:   # steam breath
        k = (t * 2) % 1
        g.append('<circle cx="%s" cy="%s" r="%s" fill="#cfd6ff" opacity="%s"></circle>' % (f(280 + 40 * k), f(-290 - 10 * k), f(8 + 14 * k), f(0.35 * (1 - k))))
    rot = -18 * rear
    inner = "".join(g)
    o = '<g transform="translate(%s %s) scale(%s %s) rotate(%s -60 0)">%s</g>' % (f(x), f(y), f(face * s), f(s), f(rot), inner)
    if dark > 0:
        o = '<g opacity="%s">%s</g>' % (f(1 - dark * 0.4), o)
    return o


def harness_pt(x, y, face, s=1.0, rear=0.0):
    return (x - face * 125 * s, y - 205 * s + 10 * rear * s)


def rope(p, q, taut=1.0, glow=0.0, t=0.0):
    sag = 40 * (1 - taut) + 3 * math.sin(t * 30) * taut
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + sag
    o = ''
    if glow > 0:
        o += '<path d="M%s %s Q %s %s %s %s" stroke="#ff2a3d" stroke-width="16" fill="none" opacity="%s" filter="url(#glow)"></path>' % (f(p[0]), f(p[1]), f(mx), f(my), f(q[0]), f(q[1]), f(glow))
    o += '<path d="M%s %s Q %s %s %s %s" stroke="#d8b070" stroke-width="7" fill="none" stroke-dasharray="16 5"></path>' % (f(p[0]), f(p[1]), f(mx), f(my), f(q[0]), f(q[1]))
    return o


def square(t, torch=1.0):
    r = random.Random(5)
    o = [DEFS13, '<rect x="-1500" y="-1500" width="4080" height="%s" fill="url(#vNight)"></rect>' % (1500 + HZ)]
    for i in range(60):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-800, 1900)), f(r.uniform(-600, 700)), f(r.uniform(0.8, 2)), f(r.uniform(0.2, 0.7))))
    # Paris houses (tall, narrow, mansard roofs)
    for i, x in enumerate(range(-900, 2000, 150)):
        hgt = 420 + (i * 53) % 160
        y0 = HZ
        o.append('<path d="M%s %s L %s %s L %s %s L %s %s L %s %s Z" fill="#0e0a14" stroke="#ff2d55" stroke-width="1.5"></path>' % (
            x, y0, x, y0 - hgt, x + 20, y0 - hgt - 50, x + 120, y0 - hgt - 50, x + 140, y0 - hgt))
        o.append('<rect x="%s" y="%s" width="140" height="%s" fill="#0e0a14"></rect>' % (x, y0 - hgt, hgt))
        for wy in range(int(y0 - hgt + 30), int(y0 - 40), 80):
            for wx in (x + 25, x + 85):
                lit = r.random() < 0.3
                o.append('<rect x="%s" y="%s" width="28" height="42" fill="%s"></rect>' % (wx, wy, "#ffb347" if lit else "#1a1424"))
    o.append('<rect x="-1500" y="%s" width="4080" height="2000" fill="#2a2030"></rect>' % (HZ))
    o.append(cobbles(HZ, GY + 900, -1000, 2100, 4))
    o.append('<rect x="-1500" y="%s" width="4080" height="2000" fill="#06081a" opacity="0.25"></rect>' % (HZ))
    for tx in (-500, 540, 1580):
        o.append('<circle cx="%s" cy="%s" r="380" fill="url(#vTorch)" opacity="%s"></circle>' % (tx, HZ - 40, f(torch * (0.85 + 0.15 * math.sin(t * 11 + tx)))))
        o.append('<rect x="%s" y="%s" width="16" height="200" fill="#3a2010"></rect>' % (tx - 8, HZ - 220))
        o.append(flames(tx, HZ - 220, 44, 90, t, tx))
    # low scaffold the victim lies on
    o.append('<rect x="%s" y="%s" width="900" height="46" fill="#5a3a1a" stroke="#ff2d55" stroke-width="2"></rect>' % (FX - 760, BY + 40))
    return "".join(o)


def scene(t, k=0.0, pull=0.0, taut=1.0, rear=0.0, expr="scream", flail=0.8, glow=0.0, horses=True, rope_on=(1, 1, 1, 1), torch=1.0):
    o = square(t, torch)
    vic, P = victim(t, k, expr, flail)
    ends = [to_world(P["hand"]), to_world(P["hand2"]), to_world(P["ankle"]), to_world(P["ankle2"])]
    hs = []
    for i, (hx, hy) in enumerate(HL):
        s = 1.25 if i == 0 else 0.8
        hs.append((hx, hy, -1, s, i))
    for i, (hx, hy) in enumerate(HR):
        s = 1.25 if i == 0 else 0.8
        hs.append((hx, hy, 1, s, i))
    def H(idx):
        hx, hy, face, s_, i = hs[idx]
        return horse(hx + 30 * pull * face, hy, face, t + idx * 0.37, pull, rear * (1 if i == 0 else 0.6), s_, dark=0.2 if i else 0) if horses else ""
    def R(n, idx):
        hx, hy, face, s_, i = hs[idx]
        return rope(harness_pt(hx + 30 * pull * face, hy, face, s_, rear), ends[n], taut, glow, t + n) if rope_on[n] else ""
    # ends: 0 hand (far side), 1 hand2, 2 ankle, 3 ankle2 ; hs: 0 L near, 1 L far, 2 R near, 3 R far
    o += H(1) + H(3) + R(0, 1) + R(2, 3)
    o += vic
    o += R(1, 0) + R(3, 2) + H(0) + H(2)
    return o, P


def limb_world(P, key):
    return to_world(P[key])


def head_world(P):
    return to_world(P["head"])


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    pull = 0.5 + 0.5 * clamp(t / 2)
    w, P = scene(t, 0.25 + 0.15 * math.sin(t * 3) ** 2, pull, 1.0, rear=0.6 + 0.4 * math.sin(t * 4), expr="scream", flail=1.4, glow=0.5)
    hx, hy = head_world(P)
    k = ease(clamp((t - T["vier1"] + 0.2) / 0.7))
    m = clamp((t - T["mitte"] + 0.1) / 0.3)
    z = lerp(0.95, 0.62, k)
    cx = lerp(hx - 40, 470, k); cy = lerp(hy + 140, BY + 60, k)
    if m > 0:
        z = lerp(0.62, 1.5, ease(m)); cx = lerp(470, hx + 160, ease(m)); cy = lerp(BY + 60, hy - 30, ease(m))
    over = ""
    if t < T["und0"] - 0.1:
        over += txt("VIER PFERDE", 540, 1600, 130, "#fff", "Anton", stroke=14)
    over += pop_text("DU IN DER MITTE!", 540, 1640, 120, t, T["und0"] - 0.1, RED, glow=True)
    sh = 7 * math.sin(t * 43)
    return w, (cx + sh, cy, z), over


def shot_question(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w, P = scene(t, 0.2, 0.25, 0.85, rear=0.2, expr="fear", flail=0.5)
    over = pop_text("GEVIERTEILT?", 540, 1640, 130, t, T["gevierteilt"] - 0.1, RED, glow=True)
    return w, (470, BY + 60, 0.62 + 0.05 * u), over


def shot_paris(t, t0, t1):
    u = t - t0
    w = square(t)
    # Notre-Dame silhouette
    nx, ny = 540, GY - 260
    nd = ('<g fill="#0a0812" stroke="#ff2d55" stroke-width="2.5">'
          '<rect x="%s" y="%s" width="120" height="520"></rect><rect x="%s" y="%s" width="120" height="520"></rect>'
          '<rect x="%s" y="%s" width="140" height="380"></rect></g>'
          '<circle cx="%s" cy="%s" r="46" fill="#1a1424" stroke="#ff2d55" stroke-width="3"></circle>') % (
        nx - 200, ny - 520, nx + 80, ny - 520, nx - 70, ny - 380, nx, ny - 260)
    for dx in (-200, 80):
        for i in range(3):
            nd += '<rect x="%s" y="%s" width="26" height="70" rx="13" fill="#ffb347" opacity="0.6"></rect>' % (nx + dx + 20 + i * 32, ny - 460)
    w += nd
    over = pop_text("PARIS", 540, 1560, 150, t, T["paris"] - 0.05, "#fff", glow=True)
    over += pop_text("1757", 540, 1700, 120, t, T["jahr"] - 0.05, RED, glow=True)
    return w, (540, ny - 260 - 20 * u, 0.95 + 0.04 * u), over


def shot_king(t, t0, t1):
    u = t - t0
    w = square(t)
    P = stand(640, GY - 200, -1)
    w += character(P, -1, "judge", "fear", t=t)
    hx, hy = P["head"]
    w += '<path d="M%s %s l 0 -40 l 15 20 l 15 -30 l 15 30 l 15 -20 l 0 40 Z" fill="#ffb21a" stroke="#7a4a00" stroke-width="2"></path>' % (f(hx - 30), f(hy - 40))
    V = stand(330, GY - 200, 1)
    lunge = ease(clamp((t - T["koenig"] + 0.4) / 0.5))
    V["elbow"] = (380 + 40 * lunge, GY - 500); V["hand"] = (430 + 80 * lunge, GY - 560 + 40 * lunge)
    w += character(V, 1, "victim", "stern", t=t)
    kx, ky = V["hand"]
    w += '<path d="M%s %s l 60 -10 l -6 12 Z" fill="#d8dde8" stroke="#6a6e7c" stroke-width="2"></path>' % (f(kx), f(ky))
    over = stamp_red("KÖNIGSMORD", t, T["toeten"] - 0.1, 1640, 120, 720)
    return w, (490, GY - 470, 1.25), over


def ring(x, y, r_, s, t, t0):
    if t < t0:
        return ""
    k = back_out(clamp((t - t0) / 0.25))
    return ('<g transform="translate(%s %s) scale(%s)"><circle cx="0" cy="0" r="%s" fill="none" stroke="#ff2a3d" stroke-width="8" filter="url(#glow)"></circle>%s</g>') % (
        f(x), f(y), f(k), r_, txt(s, 0, -r_ - 24, 60, "#fff", "Anton", stroke=8))


def shot_tie(t, t0, t1):
    ra = clamp((t - T["arm"] + 0.5) / 0.4); rl = clamp((t - T["bein"] + 0.5) / 0.4)
    w, P = scene(t, 0.0, 0.0, 0.3, expr="fear", flail=0.3, rope_on=(ra > 0, ra > 0, rl > 0, rl > 0), horses=False)
    ha = to_world(P["hand"]); an = to_world(P["ankle"])
    w += ring(ha[0], ha[1], 70, "ARM", t, T["arm"] - 0.1)
    w += ring(an[0], an[1], 70, "BEIN", t, T["bein"] - 0.1)
    return w, (470, BY - 40, 1.1), pop_text("EIN SEIL AN JEDES GLIED", 540, 1660, 86, t, T["sie_binden"], "#fff", glow=True)


def compass(t, t0s):
    o = '<g transform="translate(540 1560)"><circle cx="0" cy="0" r="120" fill="#000" opacity="0.55" stroke="#fff" stroke-width="3"></circle>'
    for (lab, ang, key) in (("N", -90, "norden"), ("S", 90, "sueden"), ("O", 0, "osten"), ("W", 180, "westen")):
        if t >= T[key] - 0.1:
            k = back_out(clamp((t - T[key] + 0.1) / 0.25))
            a = math.radians(ang)
            o += '<g transform="scale(%s)"><line x1="0" y1="0" x2="%s" y2="%s" stroke="#ff2a3d" stroke-width="10" filter="url(#glow)"></line>%s</g>' % (
                f(k), f(math.cos(a) * 95), f(math.sin(a) * 95), txt(lab, math.cos(a) * 150, math.sin(a) * 150 + 22, 64, "#fff", "Anton", stroke=6))
    return o + '</g>'


def shot_dirs(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w, P = scene(t, 0.05, 0.15, 0.7, rear=0.3 * math.sin(t * 3) ** 2, expr="fear", flail=0.5)
    over = pop_text("4 PFERDE", 540, 1330, 100, t, T["pferd"] - 0.1, "#fff", glow=True)
    over += compass(t, t0)
    return w, (470, BY + 60, 0.62 + 0.03 * u), over


def shot_whip(t, t0, t1):
    crack = clamp((t - T["peitsche"] + 0.15) / 0.2)
    w, P = scene(t, 0.08, 0.2, 0.75, rear=0.8 * crack, expr="fear", flail=0.6)
    E = stand(560, GY + 520, 1)
    E["elbow"] = (600, GY + 160); E["hand"] = (lerp(540, 650, crack), lerp(GY + 30, GY + 210, crack))
    w += character(E, -1, "exec", "stern", t=t)
    hx, hy = E["hand"]
    tipx, tipy = lerp(hx - 120, hx + 380, crack), lerp(hy - 380, hy - 200, crack)
    w += '<path d="M%s %s Q %s %s %s %s" stroke="#ffd27a" stroke-width="9" fill="none" filter="url(#glow)" stroke-linecap="round"></path>' % (f(hx), f(hy), f((hx + tipx) / 2 + 80), f(min(hy, tipy) - 120), f(tipx), f(tipy))
    if 0 < crack < 1 or abs(t - T["peitsche"]) < 0.15:
        w += impact_star(tipx, tipy, 1.0, 50)
    over = pop_text("PEITSCHE!", 540, 1640, 150, t, T["peitsche"] - 0.1, RED, glow=True)
    return w, (640, GY + 160, 0.78), over


def shot_pull(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    k = 0.25 + 0.75 * ease(u)
    w, P = scene(t, k, 1.0, 1.0, rear=0.15, expr="scream", flail=1.6, glow=0.4 + 0.4 * math.sin(t * 10) ** 2)
    hx, hy = head_world(P)
    cam = (470, BY + 60, 0.62)
    if t >= T["arme"] - 0.15:
        ha = to_world(P["hand"])
        cam = (ha[0] + 120, ha[1] - 60, 1.3)
    if t >= T["beine"] - 0.15:
        an = to_world(P["ankle"])
        cam = (an[0] - 100, an[1] - 60, 1.3)
    if t >= T["gestreckt"] - 0.2:
        cam = (470, BY + 40, 0.8)
    over = pop_text("SIE ZIEHEN!", 540, 1640, 130, t, T["ziehen0"] - 0.1, RED, glow=True, dur=T["arme"] - T["ziehen0"] - 0.2)
    over += pop_text("GESTRECKT!", 540, 1640, 150, t, T["gestreckt"] - 0.1, RED, glow=True)
    over += bar("ZUG", 240, 1760, 600, k, RED)
    sh = 8 * math.sin(t * 45)
    return w, (cam[0] + sh, cam[1], cam[2]), over


def shot_crowd(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w, P = scene(t, 1.0, 1.0, 1.0, expr="scream", flail=1.2, glow=0.5)
    w += crowd_bank(t, [x for x in range(-700, 1900, 160)], GY + 760, 1.1, True, True, True, 7)
    elapsed = int(lerp(5, 40, ease(u)))
    over = pop_text("DIE MENGE SCHREIT", 540, 1560, 100, t, T["menge"] - 0.1, "#fff", glow=True, dur=T["ziehen1"] - T["menge"])
    over += pop_text("UND WEITER…", 540, 1560, 120, t, T["weiter0"] - 0.2, RED, glow=True)
    over += '<g transform="translate(540 1720)"><rect x="-170" y="-80" width="340" height="110" rx="14" fill="#000" opacity="0.6" stroke="#fff" stroke-width="3"></rect>%s</g>' % txt("0:%02d MIN" % elapsed, 0, 8, 80, "#fff", "Anton", stroke=0)
    return w, (470, BY + 260, 0.6 + 0.04 * u), over


def shot_twist(t, t0, t1):
    u = t - t0
    inner = ('<text x="0" y="-330" font-family="Pirata One" font-size="60" text-anchor="middle" fill="#ffb21a">Paris, 28. März 1757</text>')
    if t >= T["damiens"] - 0.3:
        inner += txt("ROBERT-FRANÇOIS", 0, -200, 64, "#fff", "Anton", stroke=0) + txt("DAMIENS", 0, -110, 110, RED, "Anton", stroke=0)
    if t >= T["stunde"] - 0.2:
        mins = int(lerp(0, 60, ease(clamp((t - T["stunde"] + 0.2) / 0.8))))
        inner += '<g transform="translate(0 60)"><circle cx="0" cy="0" r="90" fill="none" stroke="#fff" stroke-width="6"></circle>'
        a = math.radians(-90 + mins * 6)
        inner += '<line x1="0" y1="0" x2="%s" y2="%s" stroke="#ff2a3d" stroke-width="8" stroke-linecap="round"></line><line x1="0" y1="0" x2="0" y2="-50" stroke="#fff" stroke-width="6"></line></g>' % (f(math.cos(a) * 75), f(math.sin(a) * 75))
        inner += txt("ÜBER 1 STUNDE", 0, 230, 76, "#fff", "Anton", stroke=0)
    if t >= T["schafften"] - 0.1:
        inner += txt("ES KLAPPTE NICHT", 0, 330, 64, "#ffb21a", "Anton", stroke=0)
    w = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#060204"></rect>'
    over = pop_text("DAS SCHLIMMSTE?", 540, 420, 110, t, T["schlimmste"] - 0.1, "#fff", glow=True) if t < T["damiens"] - 0.3 else ""
    return w, (540, 960, 1.0), over + (card(t, T["damiens"] - 0.4, inner, "historischer Bericht") if t >= T["damiens"] - 0.4 else "")


def shot_loop(t, t0, t1):
    loop_t = T["wieder"] - 0.05
    if t >= loop_t:
        return shot_hook(t - loop_t, 0, 1)
    k = clamp((t - t0) / (T["und_w"] - t0))
    w = square(t)
    vic, P = victim(t, 0.6, "pain", 0.3)
    w += vic
    # fresh horses being led in
    for i, (hx, hy) in enumerate(HL):
        w += horse(hx - 500 * (1 - k), hy, -1, t + i, 0.6 * (1 - k), 0, 1.0 if i == 0 else 0.86, 0.5 if i else 0)
    for i, (hx, hy) in enumerate(HR):
        w += horse(hx + 500 * (1 - k), hy, 1, t + i, 0.6 * (1 - k), 0, 1.0 if i == 0 else 0.86, 0.5 if i else 0)
    over = pop_text("FRISCHE PFERDE", 540, 1640, 120, t, T["frische"] - 0.1, RED, glow=True)
    return w, (470, BY + 60, 0.62), over


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["paris"] - 0.1, shot_paris), (T["du_hast"] - 0.1, shot_king),
    (T["sie_binden"] - 0.1, shot_tie), (T["jedes"] - 0.1, shot_dirs), (T["dann"] - 0.1, shot_whip), (T["die_pferde"] - 0.1, shot_pull),
    (T["menge"] - 0.1, shot_crowd), (T["und_das"] - 0.1, shot_twist), (T["sie_holten"] - 0.1, shot_loop),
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
