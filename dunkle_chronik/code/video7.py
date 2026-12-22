"""Dunkle Chronik Nr. 07 - Die chinesische Wasserfolter. Writes one SVG per frame (JSON lines)."""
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


T = {}
for key, word, nth in [
    ("tropfen2", "Tropfen", 2), ("stirn", "Stirn", 1), ("wahnsinnig", "wahnsinnig", 1), ("das_ist", "Das", 1), ("chinesische", "chinesische", 1),
    ("wasserfolter", "Wasserfolter", 1), ("italien", "Italien", 1), ("fuenfzehntes", "Fünfzehntes", 1), ("ein_richter", "Ein", 3),
    ("richter", "Richter", 1), ("tropfen_fuer", "Tropfen", 4), ("idee", "Idee", 1), ("sie", "Sie", 1), ("arme", "Arme", 1),
    ("beine", "Beine", 1), ("kopf", "Kopf", 1), ("fixiert", "fixiert", 1), ("ueber", "Über", 1), ("eimer", "Eimer", 1),
    ("tropf1", "Tropf", 1), ("tropf2", "Tropf", 2), ("am", "Am", 1), ("lachst", "Lachst", 1), ("nach1", "Nach", 1), ("stunde", "Stunde", 1),
    ("nach2", "Nach", 2), ("tag", "Tag", 1), ("mal1", "Mal", 1), ("mal2", "Mal", 2), ("weisst", "weißt", 1), ("kommt", "kommt", 1),
    ("du_schlaefst", "Du", 6), ("schlaefst", "schläfst", 1), ("schreist", "schreist", 1), ("stelle", "Stelle", 1), ("brennt", "brennt", 1),
    ("und_warum", "Und", 4), ("chinesisch", "„chinesisch“", 1), ("den", "Den", 2), ("zauberkuenstler", "Zauberkünstler", 1),
    ("harry", "Harry", 1), ("j1912", "1912", 1), ("berlin", "Berlin", 1), ("ein_end", "Ein", 6), ("tropfen_end", "Tropfen", 8)]:
    T[key] = wt(word, nth)

IMPACTS = [(0.02, 0.6), (T["wahnsinnig"], 0.8), (T["wasserfolter"], 0.5), (T["idee"], 0.4), (T["fixiert"], 0.6),
           (T["tropf1"] + 0.05, 0.3), (T["tropf2"] + 0.05, 0.3), (T["kommt"], 0.5), (T["schreist"], 0.8), (T["brennt"], 0.5),
           (T["chinesisch"], 0.5), (T["berlin"], 0.5)]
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








# ================= Wasserfolter shots (style v3) =================
KEY = {w.lower() for w in ["Tropfen", "einziger", "Stirn", "wahnsinnig", "Wasserfolter", "Italien", "Jahrhundert", "Richter", "Stein",
                           "Idee", "fest", "Arme", "Beine", "Kopf", "fixiert", "bewegen", "Eimer", "Tropf", "lachst", "Stunde", "Tag",
                           "nächsten", "nie", "schläfst", "schreist", "brennt", "chinesisch", "Zauberkünstler", "Houdini", "1912",
                           "Berlin"]}
CHUNKS = make_chunks()
TOP = 1000            # table top
FX, FY = 300, 958     # victim feet (supine, head to the right)
FALL = 0.38           # drop fall time


def supine_pose(fx=FX, fy=FY):
    P = stand(fx, fy, -1)
    P["elbow"] = (fx - 18, fy - 275); P["hand"] = (fx - 22, fy - 205)
    P["elbow2"] = (fx - 6, fy - 280); P["hand2"] = (fx - 10, fy - 210)
    return P


def rot_pt(p, fx=FX, fy=FY):
    dx, dy = p[0] - fx, p[1] - fy
    return (fx - dy, fy + dx)


HEAD = rot_pt(supine_pose()["head"])
FORE = (HEAD[0] + 18, HEAD[1] - 52)   # spot where the drops hit


def victim_supine(t, expr="fear"):
    g_ = character(supine_pose(), -1, "victim", expr, t=t)
    return '<g transform="rotate(90 %s %s)">%s</g>' % (FX, FY, g_)


def table(x0=40, x1=1000):
    o = ['<rect x="%s" y="%s" width="%s" height="44" fill="url(#xWood)" stroke="#ff2d55" stroke-width="2"></rect>' % (x0, TOP, x1 - x0)]
    for x in (x0 + 30, x1 - 60):
        o.append('<rect x="%s" y="%s" width="30" height="330" fill="#2a170c" stroke="#120804" stroke-width="2"></rect>' % (x, TOP + 44))
    for i in range(int((x1 - x0) / 60)):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#1a0e06" stroke-width="2"></line>' % (x0 + i * 60, TOP + 4, x0 + i * 60 + 20, TOP + 40))
    return "".join(o)


STRAPS = {"arme": (FX + 205, 34), "beine": (FX + 70, 34), "kopf": (HEAD[0] + 5, 70)}


def straps(t, k_arme=1.0, k_beine=1.0, k_kopf=1.0, glow=0.0):
    o = []
    for key, kk in (("beine", k_beine), ("arme", k_arme)):
        if kk <= 0:
            continue
        x, w = STRAPS[key]
        y0 = TOP - 95 if key != "kopf" else HEAD[1] - 20
        h = (TOP - y0 + 10) * ease(clamp(kk))
        o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="#3a1a10" stroke="#1a0804" stroke-width="3"></rect>' % (f(x - w / 2), f(TOP + 10 - h), f(w), f(h)))
        o.append('<rect x="%s" y="%s" width="%s" height="16" fill="#c0a060"></rect>' % (f(x - w / 2 + 4), f(TOP - 50), f(w - 8)) if kk >= 1 and key != "kopf" else "")
        if glow > 0 and kk >= 1:
            o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="#ff2a3d" stroke-width="6" opacity="%s" filter="url(#glow)"></rect>' % (
                f(x - w / 2 - 6), f(TOP + 4 - h), f(w + 12), f(h + 12), f(glow)))
    if k_kopf > 0:  # head clamp boards
        hk = ease(clamp(k_kopf))
        for sgn in (-1, 1):
            o.append('<rect x="%s" y="%s" width="26" height="130" fill="url(#xWood)" stroke="#1a0e06" stroke-width="3"></rect>' % (
                f(HEAD[0] + sgn * lerp(170, 92, hk) - 13), f(TOP - 110)))
    return "".join(o)


def bucket(x, y, s=1.0, form=0.0):
    o = ['<g transform="translate(%s %s) scale(%s)">' % (f(x), f(y), f(s))]
    o.append('<line x1="-110" y1="-170" x2="-110" y2="-900" stroke="#5a5a64" stroke-width="5"></line><line x1="110" y1="-170" x2="110" y2="-900" stroke="#5a5a64" stroke-width="5"></line>')
    o.append('<path d="M -100 -170 L 100 -170 L 80 0 L -80 0 Z" fill="url(#xWood)" stroke="#1a0e06" stroke-width="4"></path>')
    for yy in (-140, -40):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#5a5a64" stroke-width="10"></line>' % (-98 + (yy + 170) * 0.1, yy, 98 - (yy + 170) * 0.1, yy))
    o.append('<ellipse cx="0" cy="-170" rx="100" ry="18" fill="#0a2a44" stroke="#1a0e06" stroke-width="3"></ellipse>')
    if form > 0:
        r = 4 + 9 * form
        o.append('<path d="M 0 0 C %s %s %s %s 0 %s C %s %s %s %s 0 0 Z" fill="#9fdcff" stroke="#e8f6ff" stroke-width="2"></path>' % (
            f(-r), f(r), f(-r), f(r * 2.2), f(r * 2.4), f(r), f(r * 2.2), f(r), f(r)))
    o.append('</g>')
    return "".join(o)


def drop_shape(x, y, r=12, stretch=1.0):
    return ('<path d="M %s %s C %s %s %s %s %s %s C %s %s %s %s %s %s Z" fill="#9fdcff" stroke="#e8f6ff" stroke-width="2" opacity="0.95"></path>'
            '<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="0.8"></circle>') % (
        f(x), f(y - r * 2.4 * stretch), f(x - r), f(y - r * stretch), f(x - r), f(y + r * 0.9), f(x), f(y + r * 0.9),
        f(x + r), f(y + r * 0.9), f(x + r), f(y - r * stretch), f(x), f(y - r * 2.4 * stretch), f(x - r * 0.35), f(y - r * 0.1), f(r * 0.28))


def drop_layer(t, hits, src_y, big=1.0):
    """falling drop + splash for every hit time in `hits` (hit = drop reaches the forehead)."""
    o = []
    x, y = FORE
    for h in hits:
        k = (t - (h - FALL)) / FALL
        if 0 <= k < 1:
            yy = lerp(src_y, y, k * k)
            o.append(drop_shape(x, yy, 9 * big, 1.0 + 0.6 * k))
        a = t - h
        if 0 <= a < 0.45:
            r = random.Random(int(h * 100))
            for i in range(9):
                ang = math.radians(r.uniform(195, 345)); v = r.uniform(60, 150) * big
                px = x + math.cos(ang) * v * a * 2.2; py = y + math.sin(ang) * v * a * 2.2 + 260 * a * a
                o.append('<circle cx="%s" cy="%s" r="%s" fill="#bfe8ff" opacity="%s"></circle>' % (f(px), f(py), f(3.2 * big), f(clamp(1 - a / 0.45))))
            o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="none" stroke="#bfe8ff" stroke-width="2.5" opacity="%s"></ellipse>' % (
                f(x), f(y + 4), f(10 + 70 * a * big), f(3 + 14 * a * big), f(clamp(1 - a / 0.45))))
    return "".join(o)


def flinch(t, hits, base="fear", w=0.28):
    for h in hits:
        if 0 <= t - h < w:
            return "pain"
    return base


def wet_spot(op=0.5, burn=0.0, t=0.0):
    x, y = FORE
    o = '<ellipse cx="%s" cy="%s" rx="16" ry="6" fill="#9fdcff" opacity="%s"></ellipse>' % (f(x), f(y + 3), f(op))
    if burn > 0:
        o += '<ellipse cx="%s" cy="%s" rx="22" ry="9" fill="#ff2a3d" opacity="%s" filter="url(#glow)"></ellipse>' % (f(x), f(y + 4), f(burn * (0.55 + 0.45 * math.sin(t * 9))))
    return o


def dungeon(t, light=1.0):
    o = ['<rect x="-1500" y="-1500" width="4080" height="4000" fill="#0b0608"></rect>']
    r = random.Random(4)
    for row in range(-8, 16):
        off = 60 if row % 2 else 0
        for col in range(-6, 16):
            x = col * 130 + off - 300; y = row * 70
            o.append('<rect x="%s" y="%s" width="124" height="64" rx="6" fill="#1a1216" stroke="#05030a" stroke-width="3" opacity="%s"></rect>' % (
                x, y, f(r.uniform(0.6, 1.0))))
    o.append('<rect x="-1500" y="%s" width="4080" height="2000" fill="url(#xStone)" opacity="0.7"></rect>' % (TOP + 380))
    o.append(torch(-60, 620, t) if light else "")
    o.append('<ellipse cx="300" cy="700" rx="900" ry="700" fill="#ff7a1a" opacity="%s" filter="url(#xBlur14)"></ellipse>' % f(0.05 * light))
    return "".join(o)


def table_scene(t, expr="fear", hits=(), straps_k=(1, 1, 1), strap_glow=0.0, bucket_form=0.0, burn=0.0, wet=0.5):
    s = dungeon(t) + table() + victim_supine(t, flinch(t, hits, expr))
    s += straps(t, *straps_k, glow=strap_glow)
    s += wet_spot(wet, burn, t)
    s += bucket(FORE[0], FORE[1] - 560, 1.0, bucket_form)
    s += drop_layer(t, hits, FORE[1] - 560)
    return s


def italy_bg(t):
    r = random.Random(21)
    o = ['<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#xSky)"></rect>']
    for i in range(60):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-400, 1500)), f(r.uniform(-600, 300)), f(r.uniform(0.8, 2)), f(r.uniform(0.2, 0.7))))
    o.append('<circle cx="200" cy="-40" r="130" fill="#ff2d55" opacity="0.08" filter="url(#xBlur14)"></circle><circle cx="200" cy="-40" r="58" fill="#f2e6e6"></circle>')
    o.append('<path d="M -600 700 Q 0 520 540 600 Q 1000 660 1700 560 L 1700 2000 L -600 2000 Z" fill="#0c0608" stroke="#ff2d55" stroke-width="2"></path>')
    for x, h, w in ((180, 520, 70), (300, 640, 80), (430, 470, 64), (560, 700, 86), (700, 540, 70), (820, 610, 76), (960, 450, 64)):
        o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="#0a0508" stroke="#ff2d55" stroke-width="2"></rect>' % (x, 640 - h, w, h))
        for k in range(3):
            o.append('<rect x="%s" y="%s" width="10" height="18" fill="#ffb060" opacity="%s"></rect>' % (x + w / 2 - 5, 640 - h + 40 + k * 120, f(0.7 if (x + k) % 3 else 0.15)))
        o.append('<path d="M %s %s l %s 0 l 0 -14 l -10 0 l 0 8 l -10 0 l 0 -8 l -10 0 l 0 8 l -10 0 l 0 -8 l -10 0 l 0 8 Z" fill="#0a0508" stroke="#ff2d55" stroke-width="1.5"></path>' % (
            x, 640 - h, w))
    o.append('<path d="M -200 640 L 1300 640 L 1300 700 L -200 700 Z" fill="#120a0c"></path>')
    for i in range(16):
        x = -150 + i * 95
        o.append('<path d="M %s 640 l 40 -50 l 40 50 Z" fill="#160c10" stroke="#ff2d55" stroke-width="1"></path>' % x)
    return "".join(o)


def clock(x, y, r, ang_m, ang_h, glow=True):
    o = ['<circle cx="%s" cy="%s" r="%s" fill="#120a0c" stroke="#e8b060" stroke-width="8"></circle>' % (f(x), f(y), f(r))]
    for i in range(12):
        a = math.radians(i * 30)
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#e8b060" stroke-width="5"></line>' % (
            f(x + math.sin(a) * r * 0.82), f(y - math.cos(a) * r * 0.82), f(x + math.sin(a) * r * 0.95), f(y - math.cos(a) * r * 0.95)))
    for ang, ln, w in ((ang_h, 0.5, 10), (ang_m, 0.8, 6)):
        a = math.radians(ang)
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#ff2a3d" stroke-width="%s" stroke-linecap="round"></line>' % (
            f(x), f(y), f(x + math.sin(a) * r * ln), f(y - math.cos(a) * r * ln), w))
    o.append('<circle cx="%s" cy="%s" r="10" fill="#e8b060"></circle>' % (f(x), f(y)))
    return "".join(o)


def counter_box(label, val, y=1560, col="#9fdcff"):
    return ('<g transform="translate(540 %s)"><rect x="-300" y="-80" width="600" height="120" rx="14" fill="#000" opacity="0.65" stroke="%s" stroke-width="4"></rect>'
            '<text x="0" y="10" font-family="Anton" font-size="72" text-anchor="middle" fill="%s">%s %s</text></g>') % (y, col, col, label, val)


# hit schedules
HOOK_HITS = [0.22, T["tropfen2"] + 0.25, T["stirn"] + 0.1, T["wahnsinnig"] + 0.15]
LOOP_HITS = [T["ein_end"] + 0.25, T["tropfen_end"] + 0.15]
TROPF_HITS = [T["tropf1"] + 0.05, T["tropf2"] + 0.05]
IRREG = [T["mal1"] + 0.1, T["mal1"] + 0.45, T["mal2"] + 0.5, T["weisst"] + 0.3, T["weisst"] + 0.55, T["kommt"] + 0.15]


def regular_hits(a, b, period=1.1, phase=0.3):
    out = []
    h = a + phase
    while h < b:
        out.append(h); h += period
    return out


# --------------------------- shots ---------------------------
def hook_world(t, hits, expr="fear", burn=0.0):
    s = dungeon(t) + table() + victim_supine(t, flinch(t, hits, expr)) + straps(t)
    s += wet_spot(0.5, burn, t) + drop_layer(t, hits, FORE[1] - 330, 1.0)
    return s


def shot_hook(t, t0, t1):
    mad = t >= T["wahnsinnig"]
    s = hook_world(t, HOOK_HITS, "scream" if mad else "fear", 0.6 if mad else 0.0)
    over = '<rect width="1080" height="1920" fill="#ff0030" opacity="%s"></rect>' % f((0.12 if mad else 0.04) * (0.5 + 0.5 * math.sin(t * 18)))
    over += pop_text("1 TROPFEN", 540, 1600, 130, t, -0.3, "#9fdcff", glow=True, dur=T["wahnsinnig"] - 0.1)
    over += pop_text("WAHNSINNIG", 540, 1600, 140, t, T["wahnsinnig"], "#ff2a3d", "Pirata One", glow=True)
    z = 4.2 - 0.6 * ease(clamp(t / 4.0))
    sx = 6 * math.sin(t * 40) if mad else 0
    return s, (FORE[0] - 20 + sx, FORE[1] + 30, z), over


def shot_title(t, t0, t1):
    u = t - t0
    hits = regular_hits(t0, t1, 0.9, 0.2)
    s = table_scene(t, "fear", hits)
    over = pop_text("DIE CHINESISCHE", 540, 1500, 100, t, T["chinesische"] - 0.1, "#fff", glow=True)
    over += pop_text("WASSERFOLTER", 540, 1630, 130, t, T["wasserfolter"] - 0.1, "#9fdcff", "Pirata One", glow=True)
    return s, (620, 820, 1.45 + 0.04 * u), over


def shot_italy(t, t0, t1):
    u = t - t0
    s = italy_bg(t)
    over = pop_text("ITALIEN", 540, 1250, 140, t, T["italien"], "#fff", dur=T["fuenfzehntes"] - T["italien"] - 0.1)
    over += pop_text("15. JAHRHUNDERT", 540, 1260, 120, t, T["fuenfzehntes"], "#ff2a3d", glow=True)
    return s, (lerp(400, 640, ease(u / (t1 - t0))), 380, 1.15), over


def shot_judge(t, t0, t1):
    u = t - t0
    s = italy_bg(t) + '<rect x="-1500" y="900" width="4080" height="2000" fill="url(#xStone)" opacity="0.7"></rect>'
    # gutter + stone
    s += '<rect x="560" y="300" width="460" height="40" fill="#2a1418" stroke="#ff2d55" stroke-width="2"></rect><path d="M 760 340 l 0 40" stroke="#5a5a64" stroke-width="12"></path>'
    s += '<path d="M 680 1180 Q 690 1080 790 1070 Q 900 1080 900 1180 Z" fill="url(#xStone)" stroke="#ff2d55" stroke-width="3"></path>'
    s += '<ellipse cx="790" cy="1078" rx="22" ry="8" fill="#5a7a9a"></ellipse>'
    for h in regular_hits(t0 - 1, t1, 0.75, 0.1):
        k = (t - (h - 0.45)) / 0.45
        if 0 <= k < 1:
            s += drop_shape(790, lerp(390, 1072, k * k), 10, 1 + 0.5 * k)
        a = t - h
        if 0 <= a < 0.4:
            s += '<ellipse cx="790" cy="1078" rx="%s" ry="%s" fill="none" stroke="#bfe8ff" stroke-width="3" opacity="%s"></ellipse>' % (f(20 + 90 * a), f(6 + 20 * a), f(1 - a / 0.4))
    J = stand(330, 1250, 1)
    J["elbow"] = (380, 980); J["hand"] = (lerp(400, 420, clamp((t - T["idee"]) / 0.3)), lerp(1040, 880, clamp((t - T["idee"]) / 0.3)))
    s += character(J, 1, "judge", "grin" if t > T["idee"] else "stern", t=t)
    over = pop_text("EIN RICHTER", 540, 1560, 110, t, T["richter"], "#fff", dur=T["idee"] - T["richter"] - 0.2)
    over += pop_text("EINE IDEE", 540, 1560, 130, t, T["idee"] - 0.1, "#ff2a3d", "Pirata One", glow=True)
    if t > T["idee"]:
        hx, hy = J["head"]
        over_eye = '<circle cx="%s" cy="%s" r="%s" fill="#ff2a3d" opacity="0.5" filter="url(#glow)"></circle>' % (f(hx + 22), f(hy - 12), f(14))
        s += over_eye
    return s, (560, 820, 1.05 + 0.04 * u), over


def shot_strap(t, t0, t1):
    u = t - t0
    ka = clamp((t - T["arme"] + 0.1) / 0.3); kb = clamp((t - T["beine"] + 0.1) / 0.3); kk = clamp((t - T["kopf"] + 0.1) / 0.35)
    glow = 0.6 + 0.4 * math.sin(t * 10)
    s = dungeon(t) + table() + victim_supine(t, "fear") + straps(t, ka, kb, kk, glow if t > T["fixiert"] else 0.0) + wet_spot(0.0)
    E = stand(980, 1300, -1)
    E["elbow"] = (920, 1080); E["hand"] = (lerp(840, 880, (math.sin(t * 6) + 1) / 2), 1010)
    s += character(E, -1, "exec", "stern", hat="hood", t=t)
    over = pop_text("FIXIERT", 540, 1600, 140, t, T["fixiert"] - 0.05, "#ff2a3d", glow=True)
    if t < T["kopf"] - 0.2:
        cam = (420, 900, 1.6)
    else:
        cam = (HEAD[0], 930, 2.6)
    return s, cam, over


def shot_bucket(t, t0, t1):
    u = t - t0
    form = clamp((t - t0) / max(0.3, T["tropf1"] - t0))
    s = table_scene(t, "fear", TROPF_HITS, bucket_form=form if t < T["tropf1"] - FALL + 0.05 else 0.0, wet=0.0)
    over = ""
    for w, key in (("TROPF.", "tropf1"), ("…TROPF.", "tropf2")):
        over += pop_text(w, 540, 1600, 90, t, T[key], "#9fdcff", glow=True, dur=0.55)
    if t < T["tropf1"] - 0.5:
        cam = (FORE[0], FORE[1] - 600, 2.2)
    else:
        k = ease(clamp((t - (T["tropf1"] - 0.5)) / 0.45))
        cam = (FORE[0], lerp(FORE[1] - 600, FORE[1] - 200, k), lerp(2.2, 1.9, k))
    return s, cam, over


def shot_laugh(t, t0, t1):
    hits = regular_hits(t0, t1, 0.9, 0.3)
    s = table_scene(t, "grin", hits)
    over = clock(880, 380, 110, (t - t0) * 30, 0)
    return s, (FORE[0] - 60, FORE[1] + 30, 3.0), over


def shot_hour(t, t0, t1):
    u = t - t0
    hits = regular_hits(t0, t1, 0.7, 0.1)
    s = table_scene(t, "stern", hits)
    over = clock(880, 380, 110, u * 720, u * 60)
    over += counter_box("TROPFEN:", "{:,}".format(int(300 + u * 400)).replace(",", "."))
    return s, (FORE[0] - 60, FORE[1] + 30, 2.6), over


def window(x, y, k):
    """k 0..1 : day -> night -> day"""
    sky = "#20345a" if math.sin(k * math.pi * 2) > 0 else "#05060e"
    a = k * 2 * math.pi
    return ('<g><rect x="%s" y="%s" width="200" height="260" fill="%s" stroke="#3a2a20" stroke-width="12"></rect>'
            '<circle cx="%s" cy="%s" r="26" fill="%s"></circle>'
            '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#3a2a20" stroke-width="8"></line><line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#3a2a20" stroke-width="8"></line></g>') % (
        f(x), f(y), sky, f(x + 100 + 70 * math.cos(a)), f(y + 150 - 90 * math.sin(a)), "#ffd27a" if math.sin(a) > 0 else "#f2e6e6",
        f(x + 100), f(y), f(x + 100), f(y + 260), f(x), f(y + 130), f(x + 200), f(y + 130))


def shot_day(t, t0, t1):
    u = t - t0
    hits = regular_hits(t0, t1, 0.8, 0.2)
    s = table_scene(t, "tired", hits)
    s += window(820, 300, clamp(u / (t1 - t0)) * 1.0)
    over = counter_box("", "1 TAG", 1560, "#ff2a3d")
    return s, (720, 760, 1.6), over


def shot_irregular(t, t0, t1):
    u = t - t0
    s = table_scene(t, "fear", IRREG)
    # timeline of hits: irregular ticks
    bar = '<g transform="translate(140 1560)"><line x1="0" y1="0" x2="800" y2="0" stroke="#fff" stroke-width="4" opacity="0.5"></line>'
    for h in IRREG:
        x = (h - t0) / (t1 - t0) * 800
        on = t >= h
        bar += '<circle cx="%s" cy="0" r="%s" fill="%s"></circle>' % (f(x), 14 if on else 8, "#9fdcff" if on else "#444")
    bar += '<line x1="%s" y1="-30" x2="%s" y2="30" stroke="#ff2a3d" stroke-width="5"></line></g>' % (f(u / (t1 - t0) * 800), f(u / (t1 - t0) * 800))
    over = bar + pop_text("WANN?", 540, 1420, 120, t, T["weisst"], "#ff2a3d", glow=True)
    return s, (FORE[0] - 40, FORE[1] + 30, 2.8 + 0.4 * u / (t1 - t0)), over


def shot_scream(t, t0, t1):
    u = t - t0
    hits = regular_hits(t0, t1, 0.6, 0.15)
    burn = clamp((t - T["stelle"]) / 0.6)
    s = table_scene(t, "scream" if t > T["schreist"] - 0.1 else "tired", hits, burn=burn, wet=0.6)
    over = '<rect width="1080" height="1920" fill="#ff0030" opacity="%s"></rect>' % f(0.10 * (0.5 + 0.5 * math.sin(t * 20)))
    over += pop_text("KEIN SCHLAF", 540, 1600, 110, t, T["schlaefst"], "#fff", dur=T["schreist"] - T["schlaefst"])
    over += pop_text("ES BRENNT", 540, 1600, 130, t, T["brennt"] - 0.1, "#ff2a3d", glow=True)
    sh = 8 * math.sin(t * 45) if t > T["schreist"] else 0
    return s, (FORE[0] - 30 + sh, FORE[1] + 30, 3.4 + 0.3 * u / (t1 - t0)), over


def shot_why(t, t0, t1):
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#050203"></rect>'
    over = pop_text("CHINESISCH?", 540, 960, 150, t, T["chinesisch"] - 0.1, "#fff", "Anton", glow=True)
    return s, (540, 960, 1.0), over


def curtains(t):
    o = []
    for side in (-1, 1):
        for i in range(7):
            x = 540 + side * (560 - i * 40)
            o.append('<path d="M %s -400 Q %s 600 %s 1700" stroke="#7a0a1a" stroke-width="44" fill="none"></path>' % (
                f(x), f(x + side * 20 * math.sin(t + i)), f(x)))
            o.append('<path d="M %s -400 Q %s 600 %s 1700" stroke="#c8202d" stroke-width="10" fill="none" opacity="0.6"></path>' % (
                f(x + 12), f(x + 12 + side * 20 * math.sin(t + i)), f(x + 12)))
    o.append('<path d="M -100 -420 Q 540 -280 1180 -420 L 1180 -300 Q 540 -160 -100 -300 Z" fill="#7a0a1a" stroke="#e8b060" stroke-width="5"></path>')
    return "".join(o)


def water_cell(t, x, y):
    o = ['<rect x="%s" y="%s" width="300" height="560" fill="#0e3a5a" opacity="0.6" stroke="#bfe8ff" stroke-width="6"></rect>' % (f(x - 150), f(y - 560))]
    P = stand(x, y - 520, 1)
    P["elbow"] = (x + 40, y - 300); P["hand"] = (x + 50, y - 230)
    body = character(P, 1, "crowd", "stern", t=t)
    o.append('<g transform="rotate(180 %s %s)">%s</g>' % (f(x), f(y - 300), body))
    o.append(bubbles(t, x + 20, y - 120, 10, 7, 40, 140))
    o.append('<rect x="%s" y="%s" width="340" height="40" fill="url(#xWood)" stroke="#e8b060" stroke-width="4"></rect>' % (f(x - 170), f(y - 600)))
    for k in range(4):
        o.append('<circle cx="%s" cy="%s" r="9" fill="#c0c0c8"></circle>' % (f(x - 120 + k * 80), f(y - 580)))
    o.append('<rect x="%s" y="%s" width="380" height="40" fill="#2a1418" stroke="#e8b060" stroke-width="4"></rect>' % (f(x - 190), f(y)))
    return "".join(o)


def shot_houdini(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#0a0406"></rect>'
    s += '<path d="M 400 -600 L 680 -600 L 900 1300 L 180 1300 Z" fill="#fff2c0" opacity="0.08"></path>'
    s += water_cell(t, 540, 1250)
    s += '<rect x="-1500" y="1290" width="4080" height="800" fill="url(#xWood)" opacity="0.8"></rect>'
    s += curtains(t)
    over = pop_text("ZAUBERKÜNSTLER", 540, 1560, 100, t, T["zauberkuenstler"] - 0.1, "#fff", dur=T["harry"] - T["zauberkuenstler"])
    over += pop_text("HARRY HOUDINI", 540, 1560, 120, t, T["harry"], "#e8b060", "Pirata One", glow=True, dur=T["j1912"] - T["harry"] + 0.4)
    over += pop_text("1912 · BERLIN", 540, 1560, 120, t, T["j1912"] + 0.4, "#ff2a3d", "Anton", glow=True)
    return s, (540, 760, 1.0 + 0.05 * u), over


def shot_loop(t, t0, t1):
    s = hook_world(t, LOOP_HITS + [h + (t1 - t0) for h in []], "fear")
    k = ease(clamp((t - t0) / (t1 - t0)))
    return s, (FORE[0] - 20, FORE[1] + 30, lerp(3.2, 4.2, k)), ""


SHOTS = [
    (0.0, shot_hook), (T["das_ist"] - 0.1, shot_title), (T["italien"] - 0.1, shot_italy), (T["ein_richter"] - 0.1, shot_judge),
    (T["sie"] - 0.1, shot_strap), (T["ueber"] - 0.1, shot_bucket), (T["am"] - 0.1, shot_laugh), (T["nach1"] - 0.1, shot_hour),
    (T["nach2"] - 0.1, shot_day), (T["mal1"] - 0.1, shot_irregular), (T["du_schlaefst"] - 0.1, shot_scream),
    (T["und_warum"] - 0.1, shot_why), (T["den"] - 0.1, shot_houdini), (T["ein_end"] - 0.1, shot_loop),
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
