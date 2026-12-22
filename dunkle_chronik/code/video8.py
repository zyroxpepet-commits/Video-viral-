"""Dunkle Chronik Nr. 08 - Die Rattenfolter. Writes one SVG per frame (JSON lines)."""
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
    return min(c, key=lambda w: abs(w["t"] - approx))["t"]


T = {}
for key, word, ap in [
    ("eimer0", "Eimer", 0.3), ("bauch0", "Bauch", 1.6), ("ratte0", "Ratte", 3.4), ("was", "Was", 4.2), ("erhitzt", "erhitzt", 5.9),
    ("das_ist", "Das", 6.7), ("rattenfolter", "Rattenfolter", 7.3), ("holland", "Holland", 8.4), ("sechzehntes", "Sechzehntes", 9.1),
    ("sie_binden", "Sie", 10.3), ("tisch", "Tisch", 11.5), ("fest", "Fest", 12.1), ("ruehren", "rühren", 13.4), ("dann", "Dann", 14.0),
    ("stuelpen", "stülpen", 14.2), ("bauch1", "Bauch", 15.7), ("du_spuerst", "Du", 16.2), ("krallen", "Krallen", 17.7), ("haut", "Haut", 18.9),
    ("jetzt", "Jetzt", 19.3), ("kohlen", "Kohlen", 20.6), ("metall0", "Metall", 22.0), ("heiss", "heiß", 22.6), ("heisser1", "Heißer", 23.1),
    ("immer", "Immer", 23.75), ("die_ratte", "Die", 24.6), ("panik", "Panik", 25.7), ("ausweg", "Ausweg", 26.8), ("nach_oben", "Nach", 27.3),
    ("feuer", "Feuer", 28.1), ("zur", "Zur", 28.6), ("metall1", "Metall", 29.3), ("es_gibt", "Es", 30.1), ("unten", "unten", 31.8),
    ("durch", "Durch", 32.4), ("und_sie", "Und", 33.7), ("graben", "graben", 35.1), ("schreist", "schreist", 35.9), ("aber", "Aber", 36.7),
    ("schlimmste", "Schlimmste", 38.3), ("legende", "Legende", 39.7), ("gouverneur", "Gouverneur", 40.4), ("sonoy", "Sonoy", 41.5),
    ("wirklich", "wirklich", 42.5), ("j1570", "1570", 43.4), ("und_george", "Und", 44.7), ("orwell", "Orwell", 45.2), ("albtraum", "Albtraum", 46.9),
    ("buch", "Buch", 48.0), ("j1984", "1984", 48.35), ("ein_end", "Ein", 49.95), ("ratte_end", "Ratte", 51.1), ("und_nur", "Und", 51.6), ("draussen", "draußen", 53.1)]:
    T[key] = wn(word, ap)

IMPACTS = [(0.02, 0.6), (T["ratte0"], 0.5), (T["erhitzt"], 0.6), (T["rattenfolter"], 0.5), (T["fest"], 0.6), (T["bauch1"], 0.4),
           (T["kohlen"], 0.4), (T["immer"], 0.5), (T["panik"], 0.5), (T["durch"], 0.8), (T["graben"], 0.7), (T["schreist"], 0.8),
           (T["legende"], 0.6), (T["j1570"], 0.5), (T["j1984"], 0.6)]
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









# ================= Rattenfolter shots (style v3) =================
KEY = {w.lower() for w in ["Eimer", "Bauch", "Ratte", "erhitzt", "Rattenfolter", "Holland", "Jahrhundert", "Tisch", "Fest", "rühren",
                           "Krallen", "Haut", "Kohlen", "heiß", "Heißer", "heißer", "Panik", "Ausweg", "Feuer", "Metall", "unten",
                           "Durch", "dich", "graben", "schreist", "niemand", "Schlimmste", "Legende", "Sonoy", "wirklich", "1570",
                           "Orwell", "Albtraum", "1984", "draußen"]}
CHUNKS = make_chunks()
TOP = 1000
FX, FY = 300, 958


def supine_pose(fx=FX, fy=FY):
    P = stand(fx, fy, -1)
    P["elbow"] = (fx - 18, fy - 275); P["hand"] = (fx - 22, fy - 205)
    P["elbow2"] = (fx - 6, fy - 280); P["hand2"] = (fx - 10, fy - 210)
    return P


def rot_pt(p, fx=FX, fy=FY):
    dx, dy = p[0] - fx, p[1] - fy
    return (fx - dy, fy + dx)


HEAD = rot_pt(supine_pose()["head"])
BELLY = (575, 922)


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





def heat_col(h):
    """iron grey -> dark red -> glowing orange"""
    stops = [(0.0, (70, 70, 80)), (0.45, (150, 30, 25)), (0.8, (255, 70, 20)), (1.0, (255, 170, 60))]
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if h <= b:
            k = (h - a) / (b - a)
            return "#%02x%02x%02x" % tuple(int(lerp(ca[i], cb[i], k)) for i in range(3))
    return "#ffaa3c"


def rat(x, y, s, t, mode="scratch", face=1, seed=0):
    """x-ray rat standing on y. mode: idle, scratch, panic, dig"""
    sp = {"idle": 4, "scratch": 14, "panic": 22, "dig": 30}[mode]
    jx = (6 * math.sin(t * sp * 0.7 + seed)) if mode in ("panic",) else 0
    ang = {"dig": 52, "panic": -8 * math.sin(t * 9 + seed)}.get(mode, 0) + (5 * math.sin(t * 30) if mode == "dig" else 0)
    if mode == "dig":   # nose down into the belly, body up, hind legs kicking
        o = ['<g transform="translate(%s %s) scale(%s %s) translate(-60 0) rotate(%s 88 -16)">' % (f(x + jx), f(y), f(s * face), f(s), f(ang))]
    else:
        o = ['<g transform="translate(%s %s) scale(%s %s) rotate(%s)">' % (f(x + jx), f(y), f(s * face), f(s), f(ang))]
    # tail
    tw = 10 * math.sin(t * 6 + seed)
    o.append('<path d="M -44 -20 Q -95 %s -150 %s" stroke="#ff9ab0" stroke-width="6" fill="none" stroke-linecap="round" opacity="0.9"></path>' % (f(10 + tw), f(-18 - tw)))
    # legs (scratching)
    for i, (lx, ph) in enumerate(((-30, 0), (-18, 1.6), (26, 3.1), (38, 4.7))):
        k = math.sin(t * sp + ph + seed)
        fx_ = lx + 10 * k
        fy_ = -4 - (6 * max(0, k) if mode != "idle" else 0)
        o.append('<path d="M %s -20 L %s %s" stroke="#d8c0c8" stroke-width="6" stroke-linecap="round"></path>' % (lx, f(fx_), f(fy_)))
        o.append('<path d="M %s %s l 6 3 M %s %s l 7 -1" stroke="#fff" stroke-width="2"></path>' % (f(fx_), f(fy_), f(fx_), f(fy_)))
    # body
    o.append('<ellipse cx="0" cy="-30" rx="50" ry="27" fill="#3a2e36" stroke="#ff4d6d" stroke-width="3"></ellipse>')
    o.append('<path d="M -40 -34 Q 0 -52 40 -34" stroke="#e8dce0" stroke-width="3" fill="none" opacity="0.45"></path>')  # spine
    for i in range(6):
        xx = -28 + i * 10
        o.append('<path d="M %s -44 q 4 12 0 22" stroke="#e8dce0" stroke-width="2" fill="none" opacity="0.3"></path>' % xx)
    # head
    o.append('<path d="M 32 -48 Q 70 -48 88 -24 Q 70 -10 34 -14 Z" fill="#3a2e36" stroke="#ff4d6d" stroke-width="3"></path>')
    o.append('<circle cx="44" cy="-50" r="12" fill="#5a3a48" stroke="#ff4d6d" stroke-width="2"></circle><circle cx="44" cy="-50" r="6" fill="#ff9ab0"></circle>')
    o.append('<circle cx="64" cy="-34" r="5" fill="#ff2a3d" filter="url(#glow)"></circle><circle cx="64" cy="-34" r="2.5" fill="#fff"></circle>')
    o.append('<circle cx="88" cy="-24" r="4" fill="#ff9ab0"></circle>')
    for dy_ in (-6, 0, 6):
        o.append('<line x1="84" y1="-24" x2="112" y2="%s" stroke="#fff" stroke-width="1.5" opacity="0.7"></line>' % (-24 + dy_ * 2 + 2 * math.sin(t * 20)))
    o.append('</g>')
    return "".join(o)


def bucket_inv(x, y, s, t, heat=0.0, xray=1.0, coals=0.0, rat_mode="scratch", rat_on=True):
    """upside-down iron bucket standing on (x,y) with a rat inside (x-ray)."""
    hc = heat_col(heat)
    o = ['<g transform="translate(%s %s) scale(%s)">' % (f(x), f(y), f(s))]
    o.append('<path d="M -125 0 L 125 0 L 92 -210 L -92 -210 Z" fill="#05060a" opacity="0.85"></path>')
    if rat_on:
        o.append(rat(0, -6, 1.15, t, rat_mode))
    # walls (translucent = x-ray)
    o.append('<path d="M -125 0 L 125 0 L 92 -210 L -92 -210 Z" fill="%s" opacity="%s" stroke="%s" stroke-width="6"></path>' % (hc, f(lerp(0.95, 0.28, xray) * (1 - 0.45 * heat)), hc))
    for yy in (-40, -170):
        w0 = 125 - (-yy) * 33 / 210
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#2a2a30" stroke-width="12" opacity="%s"></line>' % (f(-w0), yy, f(w0), yy, f(lerp(1, 0.6, xray))))
    if heat > 0.3:
        o.append('<path d="M -125 0 L 125 0 L 92 -210 L -92 -210 Z" fill="none" stroke="%s" stroke-width="14" opacity="%s" filter="url(#glowBig)"></path>' % (hc, f((heat - 0.3) * 0.9)))
    o.append('<rect x="-135" y="-8" width="270" height="14" rx="5" fill="#3a3a42" stroke="%s" stroke-width="3"></rect>' % hc)
    if coals > 0:
        r = random.Random(7)
        n = int(14 * coals)
        for i in range(n):
            cx = r.uniform(-85, 85); cy = -214 - r.uniform(0, 40) * (1 - abs(cx) / 110)
            gl = 0.6 + 0.4 * math.sin(t * 7 + i)
            o.append('<circle cx="%s" cy="%s" r="%s" fill="#3a0a06" stroke="#ff5a1a" stroke-width="3"></circle>' % (f(cx), f(cy), f(r.uniform(14, 22))))
            o.append('<circle cx="%s" cy="%s" r="%s" fill="#ffb040" opacity="%s" filter="url(#glow)"></circle>' % (f(cx), f(cy), f(r.uniform(5, 9)), f(gl)))
        o.append(flames(0, -230, 160 * coals, 110 * coals, t, 3))
    if heat > 0.5:   # heat shimmer
        for i in range(4):
            yy = -260 - ((t * 120 + i * 50) % 200)
            o.append('<path d="M %s %s q 10 -15 0 -30 q -10 -15 0 -30" stroke="#ffb060" stroke-width="3" fill="none" opacity="%s"></path>' % (
                f(-60 + i * 40), f(yy), f(0.35 * (heat - 0.5) * 2)))
    o.append('</g>')
    return "".join(o)


def scene(t, expr="fear", heat=0.0, coals=0.0, rat_mode="scratch", bucket=True, bucket_pos=None, ropes_k=(1, 1), xray=1.0, rat_on=True):
    s = dungeon(t) + table() + victim_supine(t, expr) + straps(t, ropes_k[0], ropes_k[1], 0)
    if bucket:
        bx, by = bucket_pos or BELLY
        s += bucket_inv(bx, by, 1.0, t, heat, xray, coals, rat_mode, rat_on)
    return s


def head_panel(t, expr, h=820, heat=0.0):
    """screen-space panel: big upright x-ray head (readable face)."""
    sh = 5 * math.sin(t * 40) if expr == "scream" else 0
    o = ['<rect width="1080" height="%s" fill="#0b0608"></rect>' % h]
    o.append('<rect width="1080" height="%s" fill="#ff2a3d" opacity="%s"></rect>' % (h, f(0.05 + 0.12 * heat * (0.5 + 0.5 * math.sin(t * 14)))))
    o.append(head_profile(540 + sh, 575, -4, 1, expr, 5.3, True, t=t))
    o.append('<line x1="0" y1="%s" x2="1080" y2="%s" stroke="#ff2a3d" stroke-width="8" filter="url(#glow)"></line>' % (h, h))
    return "".join(o)


def arrow(x, y, ang, col, k=1.0, size=1.0):
    return ('<g transform="translate(%s %s) rotate(%s) scale(%s)" opacity="%s"><path d="M -14 0 L -14 -70 L -40 -70 L 0 -120 L 40 -70 L 14 -70 L 14 0 Z" fill="%s" stroke="#000" stroke-width="4"></path></g>') % (
        f(x), f(y), f(ang), f(size * back_out(k)), f(clamp(k * 3)), col)


def xmark(x, y, k):
    if k <= 0:
        return ""
    return '<g transform="translate(%s %s) scale(%s)"><path d="M -40 -40 L 40 40 M 40 -40 L -40 40" stroke="#ff2a3d" stroke-width="18" stroke-linecap="round" filter="url(#glow)"></path></g>' % (f(x), f(y), f(back_out(clamp(k))))


def windmill(x, y, s, t):
    o = ['<g transform="translate(%s %s) scale(%s)">' % (f(x), f(y), f(s))]
    o.append('<path d="M -60 0 L -38 -300 L 38 -300 L 60 0 Z" fill="#0a0508" stroke="#ff2d55" stroke-width="3"></path>')
    o.append('<path d="M -46 -300 L 0 -350 L 46 -300 Z" fill="#120a0c" stroke="#ff2d55" stroke-width="3"></path>')
    o.append('<rect x="-12" y="-60" width="24" height="60" fill="#ffb060" opacity="0.5"></rect>')
    a = t * 40
    o.append('<g transform="translate(0 -300) rotate(%s)">' % f(a))
    for k in range(4):
        o.append('<g transform="rotate(%s)"><line x1="0" y1="0" x2="0" y2="-230" stroke="#2a1a14" stroke-width="10"></line>'
                 '<rect x="4" y="-230" width="44" height="190" fill="none" stroke="#ff2d55" stroke-width="2"></rect>'
                 '<line x1="26" y1="-230" x2="26" y2="-40" stroke="#ff2d55" stroke-width="1"></line></g>' % (k * 90))
    o.append('<circle r="12" fill="#5a5a64"></circle></g></g>')
    return "".join(o)


def holland_bg(t):
    r = random.Random(5)
    o = ['<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#xSky)"></rect>']
    for i in range(70):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-400, 1500)), f(r.uniform(-600, 500)), f(r.uniform(0.8, 2)), f(r.uniform(0.2, 0.7))))
    o.append('<circle cx="850" cy="80" r="140" fill="#ff2d55" opacity="0.08" filter="url(#xBlur14)"></circle><circle cx="850" cy="80" r="60" fill="#f2e6e6"></circle>')
    o.append('<rect x="-1500" y="900" width="4080" height="2000" fill="#070306"></rect>')
    o.append(windmill(250, 900, 1.25, t) + windmill(820, 900, 0.8, t + 3))
    # canal with moon reflection
    o.append('<rect x="-1500" y="930" width="4080" height="300" fill="#0a1424"></rect>')
    for i in range(10):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#f2e6e6" stroke-width="3" opacity="0.3"></line>' % (
            f(800 + 20 * math.sin(t * 2 + i)), 960 + i * 22, f(900 + 20 * math.sin(t * 2 + i)), 960 + i * 22))
    # gabled houses
    for x, h in ((-200, 260), (-60, 320), (80, 280), (520, 300), (660, 250)):
        o.append('<path d="M %s 930 L %s %s L %s %s L %s %s L %s %s L %s %s L %s 930 Z" fill="#0d070a" stroke="#ff2d55" stroke-width="2"></path>' % (
            x, x, 930 - h, x + 30, 930 - h, x + 30, 900 - h, x + 60, 870 - h, x + 90, 900 - h, x + 120))
        o.append('<rect x="%s" y="%s" width="20" height="30" fill="#ffb060" opacity="0.6"></rect>' % (x + 50, 930 - h + 60))
    return "".join(o)


def governor(x, y, t, expr="stern"):
    P = stand(x, y, 1)
    P["elbow"] = (x + 40, y - 280); P["hand"] = (x + 90, y - 300)
    o = character(P, 1, "judge", expr, hat="cap", t=t)
    hx, hy = P["neck"]
    # ruff collar
    for i in range(9):
        a = math.radians(-90 + i * 22.5)
        o += '<circle cx="%s" cy="%s" r="16" fill="#f2ece4" stroke="#b0a8a0" stroke-width="2"></circle>' % (f(hx + math.cos(a) * 30), f(hy + 4 + math.sin(a) * 10))
    return o


def parchment(x, y, w, h, rot_=0):
    return ('<g transform="translate(%s %s) rotate(%s)"><path d="M %s %s L %s %s Q %s %s %s %s L %s %s Q %s %s %s %s Z" fill="#d8c49a" stroke="#6a4a2a" stroke-width="5"></path>'
            '%s</g>') % (f(x), f(y), rot_, -w / 2, -h / 2, w / 2, -h / 2, w / 2 + 14, 0, w / 2, h / 2, -w / 2, h / 2, -w / 2 - 14, 0, -w / 2, -h / 2,
                         "".join('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#5a3a1a" stroke-width="4" opacity="0.5"></line>' % (
                             -w / 2 + 40, -h / 2 + 70 + i * 34, w / 2 - 40 - (i % 3) * 30, -h / 2 + 70 + i * 34) for i in range(int((h - 120) / 34))))


def book_1984(x, y, s, t, k=1.0):
    o = ['<g transform="translate(%s %s) scale(%s) rotate(-6)">' % (f(x), f(y), f(s * back_out(clamp(k))))]
    o.append('<rect x="-190" y="-270" width="380" height="540" rx="10" fill="#120a0c" stroke="#ff2a3d" stroke-width="6"></rect>')
    o.append('<rect x="-210" y="-270" width="30" height="540" fill="#2a0a10" stroke="#ff2a3d" stroke-width="4"></rect>')
    o.append('<circle cx="0" cy="-80" r="110" fill="none" stroke="#ff2a3d" stroke-width="5" opacity="0.7"></circle>')
    o.append('<ellipse cx="0" cy="-80" rx="70" ry="38" fill="#fff" opacity="0.9"></ellipse><circle cx="0" cy="-80" r="30" fill="#ff2a3d"></circle><circle cx="0" cy="-80" r="12" fill="#000"></circle>')
    o.append('<text x="0" y="140" font-family="Anton" font-size="150" text-anchor="middle" fill="#ff2a3d" filter="url(#glow)">1984</text>')
    o.append('<text x="0" y="210" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#f2e6e6">GEORGE ORWELL</text>')
    o.append('</g>')
    return "".join(o)


def dust(t, x, y, t0, n=14, seed=3):
    r = random.Random(seed)
    o = ['<ellipse cx="%s" cy="%s" rx="38" ry="10" fill="#ff2a3d" opacity="%s" filter="url(#glow)"></ellipse>' % (f(x), f(y + 2), f(0.35 + 0.2 * math.sin(t * 25)))]
    for i in range(n):
        ph = r.uniform(0, 1)
        a = ((t - t0) * 3.0 + ph) % 1
        ang = math.radians(r.uniform(205, 335)); v = r.uniform(70, 170)
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#d8c8b8" opacity="%s"></circle>' % (
            f(x + math.cos(ang) * v * a), f(y + math.sin(ang) * v * a + 90 * a * a), f(r.uniform(3, 6)), f(0.9 * (1 - a))))
    for i in range(4):   # claw strokes
        k = (t * 9 + i * 0.25) % 1
        o.append('<path d="M %s %s l %s -18" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity="%s"></path>' % (
            f(x - 24 + i * 16), f(y - 2), f(-10 + 20 * k), f(1 - k)))
    return "".join(o)


def stamp_red(word, t, t0, y=1300, size=130, w=600, rot_=-7, col="#ff2a3d"):
    if t < t0:
        return ""
    k = clamp((t - t0) / 0.18)
    return ('<g transform="translate(540 %s) rotate(%s) scale(%s)" opacity="%s"><rect x="%s" y="-100" width="%s" height="160" rx="10" fill="none" stroke="%s" stroke-width="12"></rect>'
            '<text x="0" y="30" font-family="Anton" font-size="%s" text-anchor="middle" fill="%s">%s</text></g>') % (
        y, rot_, f(2.2 - 1.2 * k), f(k), -w / 2, w, col, size, col, word)


# --------------------------- shots ---------------------------
CAM_B = (BELLY[0], BELLY[1] - 230)     # bucket close-up centre


def hook_core(t, t0, heat, coals, expr, mode="scratch"):
    s = scene(t, expr, heat, coals, mode)
    over = head_panel(t, expr, 820, heat)
    return s, over


def hook_scene(t):
    s = scene(t, "scream", 0.9, 1.0, "dig") + dust(t, BELLY[0] + 2, BELLY[1] - 8, 0.0, 22)
    over = '<rect width="1080" height="1920" fill="#ff0030" opacity="%s"></rect>' % f(0.14 * (0.5 + 0.5 * math.sin(t * 22)))
    return s, over


def shot_hook(t, t0, t1):
    s, over = hook_scene(t)
    over += pop_text("EINE RATTE!", 540, 1650, 130, t, T["ratte0"], "#ff9ab0", glow=True)
    sh = 8 * math.sin(t * 47)
    if t < T["bauch0"] - 0.05:          # wide: man + burning bucket + digging rat
        cam = (BELLY[0] + 80 + sh, BELLY[1] - 130, 2.35 + 0.15 * t)
        over += pop_text("WARUM GRÄBT DIE RATTE?", 540, 1650, 92, t, -0.3, "#fff", dur=T["bauch0"] + 0.2)
    elif t < T["ratte0"] - 0.05:        # screaming face + belly
        cam = (HEAD[0] - 60 + sh, BELLY[1] - 40, 3.1 + 0.2 * (t - T["bauch0"]))
        over += pop_text("AUF DEINEM BAUCH", 540, 1650, 100, t, T["bauch0"] - 0.05, "#fff")
    else:                               # tight on the rat
        cam = (BELLY[0] + 10 + sh, BELLY[1] - 90, 3.7 + 0.2 * (t - T["ratte0"]))
    return s, cam, over


def shot_heat(t, t0, t1):
    """flashback: cold bucket, calm rat -> coals -> heat"""
    hot = t >= T["erhitzt"] - 0.15
    k = ease(clamp((t - T["erhitzt"] + 0.15) / 0.4))
    heat = 0.85 * ease(clamp((t - T["erhitzt"]) / 0.6)) if hot else 0.0
    s = scene(t, "fear" if not hot else "scream", heat, k, "scratch" if not hot else "panic")
    if hot and k < 1:   # coals tumbling down
        r = random.Random(3)
        for i in range(8):
            cx = BELLY[0] + r.uniform(-80, 80); cy = lerp(BELLY[1] - 700, BELLY[1] - 230, k) - r.uniform(0, 80)
            s += '<circle cx="%s" cy="%s" r="16" fill="#3a0a06" stroke="#ff5a1a" stroke-width="3" filter="url(#glow)"></circle>' % (f(cx), f(cy))
    over = pop_text("WAS PASSIERT…", 540, 1650, 110, t, t0, "#fff", dur=T["erhitzt"] - t0 - 0.15)
    over += pop_text("ERHITZT?!", 540, 1650, 140, t, T["erhitzt"] - 0.05, "#ff7a1a", "Pirata One", glow=True)
    if hot:
        over += '<rect width="1080" height="1920" fill="#ff3010" opacity="%s"></rect>' % f(0.08 * heat * (0.5 + 0.5 * math.sin(t * 16)))
    z = 2.0 + 0.25 * ease(clamp((t - t0) / (t1 - t0)))
    return s, (BELLY[0] + 20, BELLY[1] - 200, z), over


def shot_calm(t, t0, t1):
    s = scene(t, "fear", 0.0, 0.0, "scratch")
    k = ease(clamp((t - t0) / (t1 - t0)))
    return s, (BELLY[0] + 40, BELLY[1] - 160, lerp(1.7, 2.1, k)), ""


def shot_title(t, t0, t1):
    u = t - t0
    s = scene(t, "fear", 0.0, 0.0, "idle", bucket=False)
    over = pop_text("DIE RATTENFOLTER", 540, 1560, 120, t, T["rattenfolter"] - 0.05, "#ff2a3d", "Pirata One", glow=True)
    return s, (560, 860, 1.35 + 0.05 * u), over


def shot_holland(t, t0, t1):
    u = t - t0
    s = holland_bg(t)
    over = pop_text("HOLLAND", 540, 1300, 150, t, T["holland"], "#fff", dur=T["sechzehntes"] - T["holland"] - 0.05)
    over += pop_text("16. JAHRHUNDERT", 540, 1300, 120, t, T["sechzehntes"], "#ff2a3d", glow=True)
    return s, (540, 640 + 20 * u, 1.05 + 0.03 * u), over


def shot_bind(t, t0, t1):
    u = t - t0
    ka = clamp((t - T["tisch"]) / 0.35); kb = clamp((t - T["fest"] + 0.15) / 0.3)
    expr = "scream" if T["fest"] < t < T["fest"] + 0.8 else "fear"
    s = scene(t, expr, bucket=False, ropes_k=(ka, kb))
    for ex, face, ph in ((160, 1, 0), (920, -1, 2)):
        E = stand(ex, 1320, face)
        E["elbow"] = (ex + 50 * face, 1090); E["hand"] = (ex + 95 * face, lerp(1040, 1010, (math.sin(t * 7 + ph) + 1) / 2))
        s += character(E, face, "exec", "stern", hat="hood", t=t)
    over = pop_text("FEST!", 540, 1600, 150, t, T["fest"], "#ff2a3d", glow=True)
    z = 1.25 if t < T["fest"] else 1.25 + 0.6 * ease(clamp((t - T["fest"]) / 0.3))
    cy = 880 if t < T["fest"] else 900
    return s, (540 if t < T["fest"] else HEAD[0] - 40, cy, z), over


def shot_place(t, t0, t1):
    u = t - t0
    k = ease(clamp((t - T["stuelpen"]) / (T["bauch1"] - T["stuelpen"] + 0.05)))
    bx, by = BELLY[0], lerp(BELLY[1] - 360, BELLY[1], k)
    s = scene(t, "fear" if k < 1 else "scream", 0.0, 0.0, "idle" if k < 1 else "scratch", True, (bx, by))
    # executioner holding the bucket
    E = stand(870, 1320, -1)
    E["elbow"] = (bx + 190, by - 150); E["hand"] = (bx + 120, by - 110)
    E["elbow2"] = (bx + 160, by - 120); E["hand2"] = (bx + 95, by - 60)
    s += character(E, -1, "exec", "stern", hat="hood", t=t)
    over = pop_text("ÜBER DEINEN BAUCH", 540, 1620, 96, t, T["bauch1"] - 0.15, "#fff", glow=False)
    return s, (BELLY[0] + 40, BELLY[1] - 200, 1.6 + 0.2 * u / (t1 - t0)), over


def shot_claws(t, t0, t1):
    u = t - t0
    s = scene(t, "pain", 0.0, 0.0, "scratch")
    # claw-tick sparks on the skin (no wounds)
    r = random.Random(int(t * 12))
    for i in range(3):
        x = BELLY[0] + r.uniform(-90, 90)
        s += '<path d="M %s %s l -10 -14 M %s %s l 0 -16 M %s %s l 10 -14" stroke="#fff" stroke-width="3" opacity="0.8"></path>' % (
            f(x), BELLY[1] - 4, f(x), BELLY[1] - 4, f(x), BELLY[1] - 4)
    over = pop_text("KRALLEN", 540, 1640, 140, t, T["krallen"] - 0.05, "#ff9ab0", glow=True, dur=T["haut"] - T["krallen"])
    over += pop_text("AUF DEINER HAUT", 540, 1640, 100, t, T["haut"] - 0.1, "#fff")
    z = 2.6 + 0.5 * ease(u / (t1 - t0))
    return s, (BELLY[0], BELLY[1] - 110, z), over


def thermometer(x, y, h, t):
    col = heat_col(h)
    return ('<g transform="translate(%s %s)"><rect x="-26" y="-420" width="52" height="420" rx="26" fill="#120a0c" stroke="#fff" stroke-width="5"></rect>'
            '<rect x="-14" y="%s" width="28" height="%s" rx="14" fill="%s" filter="url(#glow)"></rect><circle cx="0" cy="20" r="46" fill="%s" stroke="#fff" stroke-width="5"></circle>'
            '<text x="0" y="-440" font-family="Anton" font-size="56" text-anchor="middle" fill="%s">%d°</text></g>') % (
        f(x), f(y), f(-400 * h - 6), f(400 * h + 20), col, col, col, int(20 + 280 * h))


def shot_coals(t, t0, t1):
    u = t - t0
    coals = ease(clamp((t - T["kohlen"] + 0.3) / 0.5))
    heat = clamp((t - T["metall0"]) / (T["immer"] + 0.6 - T["metall0"])) * 0.95
    mode = "scratch" if heat < 0.4 else "panic"
    s = scene(t, "pain" if heat < 0.5 else "scream", heat, coals, mode)
    # shovel
    if t < T["kohlen"] + 0.9:
        k = ease(clamp((t - t0) / (T["kohlen"] - t0 + 0.2)))
        sx, sy = lerp(980, BELLY[0] + 40, k), lerp(500, BELLY[1] - 300, k)
        s += '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#4a3020" stroke-width="14"></line>' % (f(sx + 260), f(sy - 200), f(sx), f(sy))
        s += '<path d="M %s %s l -80 10 l 10 40 l 80 -10 Z" fill="#5a5a64" stroke="#2a2a30" stroke-width="4"></path>' % (f(sx), f(sy))
        if k < 1:
            s += ''.join('<circle cx="%s" cy="%s" r="12" fill="#ff5a1a" filter="url(#glow)"></circle>' % (f(sx - 30 - i * 16), f(sy + 10)) for i in range(3))
    over = thermometer(930, 1500, heat, t) if t > T["metall0"] - 0.2 else ""
    over += pop_text("GLÜHENDE KOHLEN", 540, 1700, 92, t, T["kohlen"] - 0.2, "#ff7a1a", glow=True, dur=T["metall0"] - T["kohlen"] + 0.1)
    over += pop_text("HEISS", 480, 1700, 120, t, T["heiss"], "#ff7a1a", glow=True, dur=T["heisser1"] - T["heiss"])
    over += pop_text("HEISSER", 480, 1700, 130, t, T["heisser1"], "#ff4a1a", glow=True, dur=T["immer"] - T["heisser1"])
    over += pop_text("IMMER HEISSER!", 470, 1700, 120, t, T["immer"], "#ff2a1a", "Pirata One", glow=True)
    z = 1.9 + 0.4 * ease(u / (t1 - t0))
    return s, (BELLY[0] + 20, BELLY[1] - 230, z), over


def shot_panic(t, t0, t1):
    u = t - t0
    s = scene(t, "scream", 0.95, 1.0, "panic")
    bx, by = BELLY
    ka = clamp((t - T["nach_oben"]) / 0.3); kx1 = clamp((t - T["feuer"]) / 0.2)
    kb = clamp((t - T["zur"]) / 0.3); kx2 = clamp((t - T["metall1"]) / 0.2)
    over = '<rect width="1080" height="1920" fill="#ff3010" opacity="%s"></rect>' % f(0.06 * (0.5 + 0.5 * math.sin(t * 16)))
    over += pop_text("PANIK!", 540, 1650, 150, t, T["panik"] - 0.05, "#ff2a3d", glow=True, dur=T["nach_oben"] - T["panik"])
    if ka > 0:
        over += arrow(540, 640, 0, "#ff7a1a", ka, 1.4) + xmark(540, 540, kx1)
        over += pop_text("FEUER", 800, 600, 90, t, T["feuer"], "#ff7a1a", glow=True)
    if kb > 0:
        over += arrow(260, 1000, -90, "#c0c0c8", kb, 1.2) + arrow(820, 1000, 90, "#c0c0c8", kb, 1.2)
        over += xmark(170, 1000, kx2) + xmark(910, 1000, kx2)
        over += pop_text("METALL", 540, 1650, 120, t, T["metall1"], "#c0c0c8", glow=True)
    return s, (bx, by - 150, 2.9), over


def shot_down(t, t0, t1):
    u = t - t0
    s = scene(t, "fear", 0.95, 1.0, "panic")
    over = '<rect width="1080" height="1920" fill="#000" opacity="%s"></rect>' % f(0.55 if t > T["durch"] - 0.05 else 0.2)
    k = clamp((t - T["unten"] + 0.2) / 0.3)
    pulse = 1 + 0.08 * math.sin(t * 14)
    over += arrow(540, 1080, 180, "#ff2a3d", k, 1.6 * pulse)
    over += pop_text("NUR EIN WEG…", 540, 1580, 110, t, T["es_gibt"], "#fff", dur=T["durch"] - T["es_gibt"] - 0.05)
    over += pop_text("DURCH DICH.", 540, 1580, 150, t, T["durch"] - 0.05, "#ff2a3d", "Pirata One", glow=True)
    return s, (BELLY[0], BELLY[1] - 130, 3.2 + 0.3 * u / (t1 - t0)), over


def shot_dig(t, t0, t1):
    u = t - t0
    dig = t >= T["graben"] - 0.2
    s = scene(t, "scream", 0.95, 1.0, "dig" if dig else "panic")
    if dig:
        s += dust(t, BELLY[0] + 40, BELLY[1] - 10, T["graben"])
    over = '<rect width="1080" height="1920" fill="#ff0030" opacity="%s"></rect>' % f((0.16 if dig else 0.06) * (0.5 + 0.5 * math.sin(t * 22)))
    over += pop_text("ES GRÄBT!", 540, 1650, 140, t, T["graben"] - 0.05, "#ff2a3d", "Pirata One", glow=True, dur=T["schreist"] - T["graben"] + 0.05)
    over += pop_text("DU SCHREIST!", 540, 1650, 130, t, T["schreist"], "#fff", glow=True, dur=T["aber"] - T["schreist"])
    over += pop_text("NIEMAND HILFT", 540, 1650, 120, t, T["aber"] + 0.1, "#ff2a3d", glow=True)
    sh = 9 * math.sin(t * 47) if dig else 0
    # camera between head and bucket
    return s, ((BELLY[0] + HEAD[0]) / 2 + sh, BELLY[1] - 140, 1.9), over


def shot_real(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#0a0406"></rect>'
    show_gov = t >= T["gouverneur"] - 0.1
    if show_gov:
        s += holland_bg(t) + '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#000" opacity="0.45"></rect>'
        s += parchment(780, 760, 360, 470, 5)
        s += governor(360, 1300, t, "grin" if t > T["wirklich"] else "stern")
        s += '<rect x="-1500" y="1300" width="4080" height="800" fill="url(#xStone)"></rect>'
    over = pop_text("DAS SCHLIMMSTE?", 540, 900, 120, t, T["schlimmste"] - 0.1, "#fff", glow=True, dur=T["legende"] - T["schlimmste"])
    if not show_gov:
        over += stamp_red("KEINE LEGENDE", t, T["legende"] - 0.05, 960, 110, 760)
    over += pop_text("DIEDERIK SONOY", 540, 1600, 100, t, T["sonoy"] - 0.2, "#e8b060", "Pirata One", glow=True, dur=T["j1570"] - T["sonoy"] + 0.1)
    if t >= T["j1570"] - 0.05:
        over += stamp_red("UM 1570", t, T["j1570"] - 0.05, 1600, 120, 520)
    return s, (540, 900, 1.0 + 0.03 * u), over


def shot_orwell(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#060204"></rect>'
    s += '<circle cx="540" cy="900" r="520" fill="#ff2a3d" opacity="0.07" filter="url(#xBlur14)"></circle>'
    kb = clamp((t - T["und_george"]) / 0.4)
    s += book_1984(540, 860, 1.25, t, kb)
    # rat silhouettes crawling around
    for i, (x0, y0, sp) in enumerate(((-200, 1330, 260), (1300, 1420, -230), (-300, 1500, 300))):
        x = x0 + sp * u
        s += rat(x, y0, 0.9, t, "panic", 1 if sp > 0 else -1, i)
    over = pop_text("GEORGE ORWELL", 540, 1640, 110, t, T["orwell"] - 0.1, "#fff", glow=True, dur=T["albtraum"] - T["orwell"])
    over += pop_text("DER GRÖSSTE ALBTRAUM", 540, 1640, 92, t, T["albtraum"] - 0.1, "#ff2a3d", glow=True, dur=T["j1984"] - T["albtraum"] - 0.1)
    over += pop_text("„1984“", 540, 1650, 150, t, T["j1984"], "#ff2a3d", "Anton", glow=True)
    return s, (540, 960, 1.0 + 0.06 * u), over


def shot_loop(t, t0, t1):
    k = clamp((t - t0) / (t1 - t0))
    s, over = hook_scene(t)
    over += pop_text("NUR EIN WEG…", 540, 1650, 120, t, t0 + 0.1, "#ff2a3d", glow=True)
    z = lerp(2.2, 2.35, ease(k))
    sh = 8 * math.sin(t * 47)
    return s, (BELLY[0] + 80 + sh, BELLY[1] - 130, z), over


SHOTS = [
    (0.0, shot_hook), (T["was"] - 0.1, shot_heat), (T["das_ist"] - 0.1, shot_title), (T["holland"] - 0.1, shot_holland), (T["sie_binden"] - 0.1, shot_bind),
    (T["dann"] - 0.1, shot_place), (T["du_spuerst"] - 0.1, shot_claws), (T["jetzt"] - 0.1, shot_coals), (T["die_ratte"] - 0.1, shot_panic),
    (T["es_gibt"] - 0.1, shot_down), (T["und_sie"] - 0.1, shot_dig), (T["schlimmste"] - 0.15, shot_real), (T["und_george"] - 0.1, shot_orwell),
    (T["ein_end"] - 0.1, shot_calm), (T["und_nur"] - 0.1, shot_loop),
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
