"""Dunkle Chronik Nr. 09 - Lebendig begraben. Writes one SVG per frame (JSON lines)."""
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
    ("begraben", "begraben", 2.26), ("du_bist", "Du", 3.2), ("priesterin", "Priesterin", 3.7), ("rom", "Rom", 4.66), ("man_wirft", "Man", 5.06),
    ("schwur", "Schwur", 6.58), ("gebrochen", "gebrochen", 6.98), ("die_strafe", "Die", 7.78), ("strafe", "Strafe", 8.02), ("toeten", "Töten", 8.66),
    ("also", "also", 10.1), ("verschwinden", "verschwinden", 10.9), ("sie_fuehren", "Sie", 11.54), ("kammer", "Kammer", 12.98), ("erde0", "Erde", 13.62),
    ("bett", "Bett", 14.26), ("lampe0", "Lampe", 14.97), ("brot0", "Brot", 16.18), ("wasser0", "Wasser", 17.21), ("dann1", "Dann", 17.61),
    ("leiter", "Leiter", 18.09), ("hochgezogen", "hochgezogen", 18.5), ("ueber", "Über", 19.21), ("stein", "Stein", 20.34), ("oeffnung", "Öffnung", 20.89),
    ("erde1", "Erde", 21.77), ("schaufeln", "Schaufeln", 22.89), ("leiser", "leiser", 23.86), ("und_dann", "Und", 24.5), ("stille", "Stille", 25.05),
    ("die_lampe", "Die", 25.7), ("flackert", "flackert", 26.25), ("luft", "Luft", 26.89), ("schwer", "schwer", 27.45), ("atemzug", "Atemzug", 28.34),
    ("brennt", "brennt", 29.05), ("schreist", "schreist", 29.86), ("haemmerst", "hämmerst", 30.73), ("wand", "Wand", 31.61), ("niemand", "Niemand", 32.17),
    ("das_brot", "Das", 33.3), ("weg", "weg", 34.09), ("wasser1", "Wasser", 34.53), ("die_flamme", "Die", 35.41), ("flamme", "Flamme", 35.57),
    ("aus", "aus", 36.53), ("nach", "Nach", 37.01), ("berichten", "Berichten", 37.65), ("essen", "Essen", 39.25), ("getoetet", "getötet", 41.89),
    ("fuer1", "Für", 42.45), ("gerechtigkeit", "Gerechtigkeit", 43.33), ("fuer2", "Für", 44.29), ("grab", "Grab", 45.41), ("atmest", "atmest", 46.45)]:
    T[key] = wn(word, ap)

IMPACTS = [(0.02, 0.5), (T["begraben"], 0.6), (T["gebrochen"], 0.6), (T["toeten"], 0.4), (T["kammer"], 0.3), (T["stein"] + 0.5, 0.6),
           (T["erde1"], 0.4), (T["brennt"], 0.4), (T["schreist"], 0.6), (T["wand"], 0.5), (T["aus"], 0.5), (T["gerechtigkeit"], 0.4), (T["grab"], 0.5)]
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










# ================= skeleton neon style (format "Wie fühlt es sich an") =================
RED = "#ff2a3d"
WOOD = "#e08a3a"
STONE = "#9a8a80"


def _seg(p, q):
    return 'M%s %s L%s %s' % (f(p[0]), f(p[1]), f(q[0]), f(q[1]))


def skel(P, kind="victim", expr="fear", face=1, t=0.0, op=1.0, veil=False, robe=False, glow=1.0):
    """white skeleton inside black tube body with thick red neon rim. Head is always front-facing (readable)."""
    far = [(P["shoulder"], P["elbow2"]), (P["elbow2"], P["hand2"]), (P["hip"], P["knee2"]), (P["knee2"], P["ankle2"])]
    near = [(P["shoulder"], P["elbow"]), (P["elbow"], P["hand"]), (P["hip"], P["knee"]), (P["knee"], P["ankle"])]
    o = ['<g opacity="%s">' % f(op)]

    def tubes(segs, alpha):
        d = " ".join(_seg(p, q) for p, q in segs)
        s = ''
        if glow > 0:
            s += '<path d="%s" stroke="%s" stroke-width="40" stroke-linecap="round" fill="none" opacity="%s" filter="url(#glow)"></path>' % (d, RED, f(0.55 * alpha * glow))
        s += '<path d="%s" stroke="#fff" stroke-width="27" stroke-linecap="round" fill="none" opacity="%s"></path>' % (d, f(alpha))
        s += '<path d="%s" stroke="#050505" stroke-width="21" stroke-linecap="round" fill="none"></path>' % d
        s += '<path d="%s" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none" opacity="%s"></path>' % (d, f(0.95 * alpha))
        for p, q in segs:
            for pt in (p, q):
                s += '<circle cx="%s" cy="%s" r="6.5" fill="#050505" stroke="#fff" stroke-width="3" opacity="%s"></circle>' % (f(pt[0]), f(pt[1]), f(alpha))
        # hands / feet
        return s

    o.append(tubes(far, 0.6))
    # torso
    n, h = P["neck"], P["hip"]
    d = _seg(n, h)
    if glow > 0:
        o.append('<path d="%s" stroke="%s" stroke-width="86" stroke-linecap="round" fill="none" opacity="%s" filter="url(#glow)"></path>' % (d, RED, f(0.55 * glow)))
    o.append('<path d="%s" stroke="#fff" stroke-width="66" stroke-linecap="round" fill="none"></path>' % d)
    o.append('<path d="%s" stroke="#050505" stroke-width="59" stroke-linecap="round" fill="none"></path>' % d)
    L = math.hypot(h[0] - n[0], h[1] - n[1]); ux, uy = (h[0] - n[0]) / L, (h[1] - n[1]) / L; px, py = -uy, ux
    for i in range(11):   # spine chain
        k = 0.05 + i * 0.09
        o.append('<circle cx="%s" cy="%s" r="5" fill="#050505" stroke="#fff" stroke-width="2.5"></circle>' % (f(n[0] + ux * L * k), f(n[1] + uy * L * k)))
    for i in range(6):    # ribs
        k = 0.12 + i * 0.075
        cx, cy = n[0] + ux * L * k, n[1] + uy * L * k
        for s_ in (-1, 1):
            o.append('<path d="M %s %s Q %s %s %s %s" stroke="#fff" stroke-width="3" fill="none" opacity="0.9"></path>' % (
                f(cx), f(cy), f(cx + px * 22 * s_ - ux * 4), f(cy + py * 22 * s_ - uy * 4), f(cx + px * 24 * s_ + ux * 10), f(cy + py * 24 * s_ + uy * 10)))
    o.append('<ellipse cx="%s" cy="%s" rx="22" ry="12" fill="none" stroke="#fff" stroke-width="3" transform="rotate(%s %s %s)"></ellipse>' % (
        f(h[0] - ux * 8), f(h[1] - uy * 8), f(math.degrees(math.atan2(py, px))), f(h[0] - ux * 8), f(h[1] - uy * 8)))  # pelvis
    if robe:
        sh = P["shoulder"]
        o.append('<path d="M %s %s L %s %s L %s %s L %s %s Z" fill="#f2e6e6" opacity="0.12" stroke="#fff" stroke-width="3" stroke-dasharray="none"></path>' % (
            f(sh[0] - 36), f(sh[1]), f(sh[0] + 36), f(sh[1]), f(h[0] + 58 + (P["knee"][0] - h[0]) * 0.5), f(P["knee"][1] + 40),
            f(h[0] - 58 + (P["knee"][0] - h[0]) * 0.5), f(P["knee"][1] + 40)))
    o.append(tubes(near, 1.0))
    # neck
    o.append('<path d="%s" stroke="#fff" stroke-width="20" stroke-linecap="round"></path><path d="%s" stroke="#050505" stroke-width="14" stroke-linecap="round"></path>' % (
        _seg(P["head"], n), _seg(P["head"], n)))
    o.append(skull(P["head"][0], P["head"][1], expr, kind, face, t, glow, veil))
    o.append('</g>')
    return "".join(o)


def skull(x, y, expr="fear", kind="victim", face=1, t=0.0, glow=1.0, veil=False, s=1.0):
    o = ['<g transform="translate(%s %s) scale(%s)">' % (f(x), f(y), f(s))]
    if kind == "exec":
        o.append('<path d="M -50 34 L 50 34 L %s -120 Z" fill="%s" opacity="%s" filter="url(#glow)"></path>' % (f(12 * face), RED, f(0.6 * glow)))
        o.append('<path d="M -50 34 L 50 34 L %s -120 Z" fill="#050505" stroke="#fff" stroke-width="3"></path>' % f(12 * face))
        o.append('<ellipse cx="%s" cy="-4" rx="7" ry="4" fill="#fff"></ellipse>' % f(18 * face))
        o.append('</g>')
        return "".join(o)
    if glow > 0:
        o.append('<circle r="50" fill="%s" opacity="%s" filter="url(#glow)"></circle>' % (RED, f(0.6 * glow)))
    if veil:
        o.append('<path d="M -54 -10 Q -56 -62 0 -66 Q 56 -62 54 -10 L 62 70 L -62 70 Z" fill="#f2e6e6" opacity="0.18" stroke="#fff" stroke-width="3"></path>')
    o.append('<circle r="42" fill="#050505" stroke="#fff" stroke-width="4"></circle>')
    o.append('<path d="M -28 -26 Q 0 -40 28 -26" stroke="#fff" stroke-width="2.5" fill="none" opacity="0.6"></path>')
    if kind in ("priest", "judge"):
        o.append('<path d="M -44 -6 Q -40 -50 0 -52 Q 40 -50 44 -6 Q 30 -30 0 -32 Q -30 -30 -44 -6 Z" fill="#e8e0d8" opacity="0.85"></path>')
    # eyes
    blink = 1.0
    ey = {"scream": 9, "fear": 8, "pain": 4, "stern": 5, "calm": 6, "tired": 3}.get(expr, 7)
    for sx in (-15, 15):
        o.append('<ellipse cx="%s" cy="-6" rx="11" ry="%s" fill="%s" stroke="#fff" stroke-width="2.5"></ellipse>' % (sx, f(ey * blink), RED))
        o.append('<circle cx="%s" cy="-6" r="2.6" fill="#fff"></circle>' % (sx + (1 if expr != "fear" else 0)))
    if expr in ("pain", "scream"):
        o.append('<path d="M -26 -22 L -6 -16 M 26 -22 L 6 -16" stroke="#fff" stroke-width="3"></path>')
    o.append('<path d="M -3 6 L 0 12 L 3 6" stroke="#fff" stroke-width="2" fill="none"></path>')
    # mouth with teeth
    mh = {"scream": 22, "fear": 10, "pain": 9, "stern": 5, "calm": 5, "tired": 6}.get(expr, 8)
    if expr == "scream":
        mh += 3 * math.sin(t * 30)
    o.append('<rect x="-16" y="17" width="32" height="%s" rx="4" fill="#050505" stroke="#fff" stroke-width="2.5"></rect>' % f(mh))
    for i in range(1, 6):
        xx = -16 + i * 32 / 6
        o.append('<line x1="%s" y1="17" x2="%s" y2="%s" stroke="#fff" stroke-width="1.8"></line>' % (f(xx), f(xx), f(17 + min(6, mh / 2))))
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#fff" stroke-width="1.8"></line>' % (f(xx), f(17 + mh), f(xx), f(17 + mh - min(6, mh / 2))))
    o.append('</g>')
    return "".join(o)


def pose(**kw):
    return kw


def P_stand(x, y, face=1):
    return stand(x, y, face)


def P_arms_up(x, y, face=1, k=0.0, wob=0.0):
    """standing, both hands pressed above the head (against the ceiling)"""
    P = stand(x, y, face)
    sx, sy = P["shoulder"]
    P["elbow"] = (sx + 50 * face, sy - 70 + wob); P["hand"] = (sx + 30 * face, sy - 150 + wob)
    P["elbow2"] = (sx - 40 * face, sy - 66 - wob); P["hand2"] = (sx - 20 * face, sy - 148 - wob)
    return P


def P_hammer(x, y, face=1, t=0.0, rate=7.0):
    """facing a wall, fists hammering"""
    P = stand(x, y, face)
    sx, sy = P["shoulder"]
    a = math.sin(t * rate); b = math.sin(t * rate + math.pi)
    P["elbow"] = (sx + 50 * face, sy + 20); P["hand"] = (sx + (95 + 15 * a) * face, sy - 40 - 30 * a)
    P["elbow2"] = (sx + 40 * face, sy + 26); P["hand2"] = (sx + (88 + 15 * b) * face, sy - 30 - 30 * b)
    P["head"] = (P["head"][0] + 10 * face, P["head"][1] + 4)
    return P


def P_sit(x, y, face=1):
    """sitting on a bed edge at height y (hip on y)"""
    return {"hip": (x, y), "neck": (x + 6 * face, y - 170), "shoulder": (x + 6 * face, y - 152), "head": (x + 12 * face, y - 230),
            "knee": (x + 90 * face, y + 6), "ankle": (x + 96 * face, y + 100), "knee2": (x + 80 * face, y + 10), "ankle2": (x + 70 * face, y + 102),
            "elbow": (x + 40 * face, y - 80), "hand": (x + 90 * face, y - 20), "elbow2": (x + 26 * face, y - 84), "hand2": (x + 70 * face, y - 10)}


def P_curl(x, y, face=1, br=0.0):
    """sitting on the floor, knees up, arms around knees (exhausted)"""
    return {"hip": (x, y - 20), "neck": (x + 30 * face, y - 180 + br), "shoulder": (x + 28 * face, y - 160 + br), "head": (x + 50 * face, y - 236 + br),
            "knee": (x + 100 * face, y - 110), "ankle": (x + 130 * face, y - 10), "knee2": (x + 90 * face, y - 100), "ankle2": (x + 120 * face, y - 12),
            "elbow": (x + 70 * face, y - 90), "hand": (x + 105 * face, y - 120), "elbow2": (x + 60 * face, y - 84), "hand2": (x + 96 * face, y - 112)}


def P_walk(x, y, face=1, t=0.0, sp=6.0):
    P = stand(x, y, face)
    a = math.sin(t * sp)
    P["knee"] = (x + 20 * a * face + 6 * face, y - 105); P["ankle"] = (x + 40 * a * face, y - 10)
    P["knee2"] = (x - 20 * a * face, y - 105); P["ankle2"] = (x - 40 * a * face, y - 10)
    P["hand"] = (x - 30 * a * face + 20 * face, y - 205); P["hand2"] = (x + 30 * a * face, y - 205)
    return P


def P_point(x, y, face=1):
    P = stand(x, y, face)
    sx, sy = P["shoulder"]
    P["elbow"] = (sx + 70 * face, sy + 10); P["hand"] = (sx + 150 * face, sy - 10)
    return P


def P_dig(x, y, face=1, t=0.0):
    P = stand(x, y, face)
    a = (math.sin(t * 4) + 1) / 2
    P["neck"] = (x + 30 * face, y - 350); P["shoulder"] = (x + 30 * face, y - 334); P["head"] = (x + 52 * face, y - 404)
    P["hand"] = (x + lerp(60, 120, a) * face, y - lerp(170, 110, a)); P["elbow"] = (x + 60 * face, y - 250)
    P["hand2"] = (x + lerp(10, 60, a) * face, y - lerp(250, 190, a)); P["elbow2"] = (x + 30 * face, y - 280)
    return P, P["hand"], P["hand2"]


def shovel(h1, h2, t):
    dx, dy = h1[0] - h2[0], h1[1] - h2[1]
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    tip = (h1[0] + ux * 120, h1[1] + uy * 120)
    st = (h2[0] - ux * 40, h2[1] - uy * 40)
    return ('<path d="%s" stroke="%s" stroke-width="9" stroke-linecap="round"></path>'
            '<path d="M %s %s l %s %s l %s %s l %s %s Z" fill="#c0c0c8" stroke="#fff" stroke-width="2"></path>') % (
        _seg(st, tip), WOOD, f(tip[0] - uy * 22), f(tip[1] + ux * 22), f(ux * 50 + uy * 4), f(uy * 50 - ux * 4), f(-uy * 44 - ux * 4), f(ux * 44 - uy * 4), f(-ux * 46), f(-uy * 46))

def stamp_red(word, t, t0, y=1300, size=130, w=600, rot_=-7, col="#ff2a3d"):
    if t < t0:
        return ""
    k = clamp((t - t0) / 0.18)
    return ('<g transform="translate(540 %s) rotate(%s) scale(%s)" opacity="%s"><rect x="%s" y="-100" width="%s" height="160" rx="10" fill="none" stroke="%s" stroke-width="12"></rect>'
            '<text x="0" y="30" font-family="Anton" font-size="%s" text-anchor="middle" fill="%s">%s</text></g>') % (
        y, rot_, f(2.2 - 1.2 * k), f(k), -w / 2, w, col, size, col, word)



# ================= Lebendig begraben shots (skeleton format) =================
KEY = {w.lower() for w in ["begraben", "lebendig", "Priesterin", "Rom", "Schwur", "gebrochen", "Strafe", "Töten", "verschwinden",
                           "Kammer", "Erde", "Bett", "Lampe", "Brot", "Wasser", "Leiter", "hochgezogen", "Stein", "Öffnung",
                           "Schaufeln", "leiser", "Stille", "flackert", "Luft", "schwer", "brennt", "schreist", "Wand", "Niemand",
                           "weg", "Flamme", "aus", "Berichten", "Essen", "getötet", "Gerechtigkeit", "Grab", "atmest"]}
CHUNKS = make_chunks()

SURF = 520                 # ground surface
CX0, CX1, CY0, CY1 = 230, 850, 880, 1380   # chamber
SH0, SH1 = 640, 760        # shaft x
LAMP = (585, 1238)
BREAD = (515, 1318)
JUG = (640, 1312)
BED = (270, 480, 1300)     # x0, x1, top
CH_C = ((CX0 + CX1) / 2, (CY0 + CY1) / 2)


def earth(dark=0.0):
    r = random.Random(9)
    o = ['<rect x="-1500" y="%s" width="4080" height="3000" fill="#140906"></rect>' % SURF]
    for i in range(260):
        x = r.uniform(-500, 1600); y = r.uniform(SURF + 10, 2200)
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#3a2010" opacity="%s"></circle>' % (f(x), f(y), f(r.uniform(2, 6)), f(r.uniform(0.3, 0.8))))
    for k in range(5):
        y = SURF + 70 + k * 75
        o.append('<path d="M -500 %s Q 0 %s 540 %s T 1600 %s" stroke="#4a2a16" stroke-width="2" fill="none" opacity="0.7"></path>' % (y, y - 12, y + 8, y))
    for i in range(10):   # stones
        x = r.uniform(-300, 1400); y = r.uniform(SURF + 60, 2000)
        if CX0 - 40 < x < CX1 + 40 and CY0 - 40 < y < CY1 + 40:
            continue
        o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#241410" stroke="#5a3a28" stroke-width="2"></ellipse>' % (f(x), f(y), f(r.uniform(14, 30)), f(r.uniform(8, 16))))
    o.append('<line x1="-1500" y1="%s" x2="2580" y2="%s" stroke="%s" stroke-width="4" filter="url(#glow)"></line>' % (SURF, SURF, RED))
    return "".join(o)


def chamber(t, light=1.0, slab_k=1.0, earth_k=1.0, ladder_k=0.0, items=(1, 1, 1, 1), flame=1.0, jug_full=1.0):
    """light: lamp light amount. slab_k: 0 open .. 1 closed. ladder_k: 1 down in shaft, 0 pulled out."""
    o = []
    # shaft
    o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="#050203" stroke="%s" stroke-width="3"></rect>' % (SH0, SURF, SH1 - SH0, CY0 - SURF, STONE))
    # chamber interior
    o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="#050203"></rect>' % (CX0, CY0, CX1 - CX0, CY1 - CY0))
    if light > 0:
        rr = 330 * light * (0.92 + 0.08 * math.sin(t * 13) * math.sin(t * 7.3))
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#ff8a2a" opacity="%s" filter="url(#xBlur14)"></circle>' % (f(LAMP[0]), f(LAMP[1] - 20), f(rr), f(0.22 * light)))
    # stone walls
    r = random.Random(2)
    for (x0, y0, x1, y1) in ((CX0 - 50, CY0 - 50, CX1 + 50, CY0), (CX0 - 50, CY1, CX1 + 50, CY1 + 40), (CX0 - 50, CY0, CX0, CY1), (CX1, CY0, CX1 + 50, CY1)):
        o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="#1e1612" stroke="%s" stroke-width="3"></rect>' % (x0, y0, x1 - x0, y1 - y0, STONE))
    for i in range(14):
        x = CX0 - 50 + i * 54
        if SH0 - 10 < x < SH1:
            continue
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="2" opacity="0.6"></line>' % (x, CY0 - 50, x, CY0, STONE))
    for k in range(9):
        y = CY0 + k * 56
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="2" opacity="0.6"></line>' % (CX0 - 50, y, CX0, y, STONE))
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="2" opacity="0.6"></line>' % (CX1, y, CX1 + 50, y, STONE))
    # opening in ceiling
    o.append('<rect x="%s" y="%s" width="%s" height="54" fill="#050203"></rect>' % (SH0, CY0 - 52, SH1 - SH0))
    # bed
    bx0, bx1, by = BED
    if items[0]:
        o.append('<rect x="%s" y="%s" width="%s" height="26" fill="#2a1406" stroke="%s" stroke-width="4"></rect>' % (bx0, by, bx1 - bx0, WOOD))
        o.append('<rect x="%s" y="%s" width="%s" height="16" rx="6" fill="#d8c8b0" opacity="0.5" stroke="#fff" stroke-width="2"></rect>' % (bx0 + 8, by - 16, bx1 - bx0 - 16))
        for x in (bx0 + 10, bx1 - 22):
            o.append('<rect x="%s" y="%s" width="12" height="%s" fill="#2a1406" stroke="%s" stroke-width="3"></rect>' % (x, by + 26, CY1 - by - 26, WOOD))
    # niche + lamp
    o.append('<rect x="%s" y="%s" width="90" height="12" fill="#2a1e18" stroke="%s" stroke-width="2"></rect>' % (LAMP[0] - 45, LAMP[1] + 14, STONE))
    if items[1]:
        o.append(oil_lamp(LAMP[0], LAMP[1], t, flame))
    if items[2]:
        o.append('<ellipse cx="%s" cy="%s" rx="30" ry="16" fill="#c8843a" stroke="#ffd08a" stroke-width="3"></ellipse>'
                 '<path d="M %s %s q 10 -8 20 0 M %s %s q 10 -8 20 0" stroke="#7a4a1a" stroke-width="3" fill="none"></path>' % (
                     BREAD[0], BREAD[1], BREAD[0] - 18, BREAD[1] - 4, BREAD[0] - 2, BREAD[1] - 4))
    if items[3]:
        o.append(jug(JUG[0], JUG[1], jug_full))
    # ladder
    if ladder_k > 0:
        top = SURF - 140 - (1 - ladder_k) * 0
        bot = lerp(SURF + 20, CY1, ladder_k)
        L = bot - top
        for x in (SH0 + 22, SH1 - 22):
            o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="7"></line>' % (x, f(top - (CY1 - bot)), x, f(bot - (CY1 - bot) * 0), WOOD))
        n = int(L / 48)
        for i in range(n):
            y = bot - 20 - i * 48
            o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="5"></line>' % (SH0 + 22, f(y), SH1 - 22, f(y), WOOD))
    # slab on top
    sx = lerp(SH1 + 220, SH0 - 30, ease(clamp(slab_k)))
    o.append('<rect x="%s" y="%s" width="%s" height="42" fill="#3a3230" stroke="#d8ccc4" stroke-width="3"></rect>' % (f(sx), SURF - 42, SH1 - SH0 + 60))
    if earth_k > 0:
        k = ease(clamp(earth_k))
        o.append('<path d="M %s %s Q %s %s %s %s Z" fill="#2a160c" stroke="#6a4024" stroke-width="3"></path>' % (
            SH0 - 140, SURF, (SH0 + SH1) / 2, f(SURF - 42 - 150 * k), SH1 + 140, SURF))
    return "".join(o)


def oil_lamp(x, y, t, flame=1.0):
    o = ['<path d="M %s %s q 40 -26 80 0 l -12 14 l -56 0 Z" fill="#c87a3a" stroke="#ffcf8a" stroke-width="3"></path>' % (f(x - 40), f(y + 10))]
    o.append('<path d="M %s %s l 22 -10 l 0 12 Z" fill="#c87a3a" stroke="#ffcf8a" stroke-width="2"></path>' % (f(x + 34), f(y + 4)))
    if flame > 0.02:
        fl = flame * (1 + 0.15 * math.sin(t * 17) + 0.1 * math.sin(t * 29))
        fx, fy = x + 50 + 3 * math.sin(t * 11), y - 4
        o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#ff7a1a" opacity="0.5" filter="url(#glow)"></ellipse>' % (f(fx), f(fy - 14 * fl), f(14 * fl), f(24 * fl)))
        o.append('<path d="M %s %s q %s %s 0 %s q %s %s 0 %s Z" fill="#ffb040"></path>' % (
            f(fx), f(fy), f(-10 * fl), f(-14 * fl), f(-34 * fl), f(10 * fl), f(20 * fl), f(34 * fl)))
        o.append('<path d="M %s %s q %s %s 0 %s q %s %s 0 %s Z" fill="#fff2c0"></path>' % (
            f(fx), f(fy), f(-4 * fl), f(-6 * fl), f(-14 * fl), f(4 * fl), f(8 * fl), f(14 * fl)))
    return "".join(o)


def jug(x, y, full=1.0):
    o = ['<path d="M %s %s q -30 20 -22 50 q 22 16 44 0 q 8 -30 -22 -50 Z" fill="#a05a2a" stroke="#ffcf8a" stroke-width="3"></path>' % (f(x), f(y - 26))]
    o.append('<path d="M %s %s q 26 4 18 30" stroke="#ffcf8a" stroke-width="4" fill="none"></path>' % (f(x + 10), f(y - 20)))
    if full > 0:
        o.append('<rect x="%s" y="%s" width="24" height="%s" fill="#5ab0ff" opacity="0.6"></rect>' % (f(x - 12), f(y + 20 - 30 * full), f(30 * full)))
    return "".join(o)


def night_sky(t):
    r = random.Random(1)
    o = ['<rect x="-1500" y="-1500" width="4080" height="%s" fill="#030102"></rect>' % (1500 + SURF)]
    for i in range(80):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-500, 1600)), f(r.uniform(-900, SURF - 40)), f(r.uniform(0.8, 2.2)), f(r.uniform(0.2, 0.7) * (0.7 + 0.3 * math.sin(t * 2 + i)))))
    return "".join(o)


def column(x, y, h, s=1.0):
    return ('<g transform="translate(%s %s) scale(%s)"><rect x="-30" y="%s" width="60" height="%s" fill="#050505" stroke="#f2e6e6" stroke-width="3"></rect>'
            '%s<rect x="-44" y="%s" width="88" height="22" fill="#050505" stroke="#f2e6e6" stroke-width="3"></rect><rect x="-44" y="-22" width="88" height="22" fill="#050505" stroke="#f2e6e6" stroke-width="3"></rect></g>') % (
        f(x), f(y), f(s), -h, h, "".join('<line x1="%s" y1="%s" x2="%s" y2="-22" stroke="#f2e6e6" stroke-width="1.5" opacity="0.5"></line>' % (xx, -h, xx) for xx in (-15, 0, 15)), -h - 22)


def temple(x, y, t, fire=True):
    o = [column(x - 260 + i * 130, y, 380) for i in range(5)]
    o.append('<path d="M %s %s L %s %s L %s %s Z" fill="#050505" stroke="#f2e6e6" stroke-width="3"></path>' % (x - 330, y - 404, x, y - 560, x + 330, y - 404))
    o.append('<rect x="%s" y="%s" width="660" height="20" fill="#050505" stroke="#f2e6e6" stroke-width="3"></rect>' % (x - 330, y - 424))
    o.append('<rect x="%s" y="%s" width="720" height="22" fill="#050505" stroke="#f2e6e6" stroke-width="3"></rect>' % (x - 360, y))
    if fire:   # sacred fire of Vesta
        o.append('<rect x="%s" y="%s" width="80" height="60" fill="#050505" stroke="%s" stroke-width="3"></rect>' % (x - 40, y - 60, WOOD))
        o.append(flames(x, y - 60, 80, 90, t, 2))
    o.append('<line x1="-1500" y1="%s" x2="2580" y2="%s" stroke="%s" stroke-width="4" filter="url(#glow)"></line>' % (y + 22, y + 22, RED))
    return "".join(o)


# ---------- screen-space infographics (ref format) ----------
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


def crowd_icons(y, t, n=12):
    o = []
    for i in range(n):
        x = 60 + i * 88 + (i % 2) * 20
        yy = y + (i % 2) * 50 + 3 * math.sin(t * 6 + i)
        o.append('<circle cx="%s" cy="%s" r="24" fill="#050505" stroke="%s" stroke-width="3"></circle><path d="M %s %s q 32 -40 64 0" fill="#050505" stroke="%s" stroke-width="3"></path>' % (
            f(x), f(yy), RED, f(x - 32), f(yy + 64), RED))
        o.append('<circle cx="%s" cy="%s" r="3" fill="#fff"></circle><circle cx="%s" cy="%s" r="3" fill="#fff"></circle><path d="M %s %s q 8 6 16 0" stroke="#fff" stroke-width="2" fill="none"></path>' % (
            f(x - 8), f(yy - 4), f(x + 8), f(yy - 4), f(x - 8), f(yy + 8)))
    return "".join(o)


def dark(op):
    return '<rect width="1080" height="1920" fill="#000" opacity="%s"></rect>' % f(clamp(op))


# --------------------------- world assembly ---------------------------
VX = 470                    # victim x in chamber


def world(t, vic="", light=1.0, slab_k=1.0, earth_k=1.0, ladder_k=0.0, items=(1, 1, 1, 1), flame=1.0, jug_full=1.0, surface=""):
    s = night_sky(t) + earth() + chamber(t, light, slab_k, earth_k, ladder_k, items, flame, jug_full) + surface + vic
    return s


def vic_arms_up(t, expr="scream"):
    wob = 8 * math.sin(t * 16)
    P = P_arms_up(VX, CY1, 1, wob=wob)
    return skel(P, "victim", expr, 1, t, veil=True, robe=True) + dust_fall(t, VX + 30, CY0 + 4)


def dust_fall(t, x, y, n=10, seed=4):
    r = random.Random(seed)
    o = []
    for i in range(n):
        ph = r.uniform(0, 1); a = (t * 0.9 + ph) % 1
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#b89a80" opacity="%s"></circle>' % (f(x + r.uniform(-70, 70)), f(y + a * 260), f(r.uniform(2, 4)), f(0.8 * (1 - a))))
    return "".join(o)


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    s = world(t, vic_arms_up(t, "scream"), light=0.9)
    k = ease(clamp((t - T["begraben"] + 0.3) / 0.9))
    z = lerp(2.7, 0.92, k)
    cx = lerp(VX + 20, 540, k); cy = lerp(CY0 + 120, 900, k)
    over = ""
    if k > 0.6:
        over += '<g opacity="%s">' % f((k - 0.6) / 0.4)
        over += '<line x1="930" y1="%s" x2="930" y2="%s" stroke="#fff" stroke-width="3"></line>' % (f(960 + (SURF - cy) * z), f(960 + (CY0 - cy) * z))
        over += '<text x="950" y="%s" font-family="RC" font-weight="700" font-size="30" fill="#fff" transform="rotate(90 950 %s)" text-anchor="middle">ERDE</text>' % (
            f(960 + ((SURF + CY0) / 2 - cy) * z), f(960 + ((SURF + CY0) / 2 - cy) * z))
        over += '</g>'
    over += pop_text("LEBENDIG BEGRABEN", 540, 1660, 110, t, T["begraben"] - 0.1, RED, glow=True)
    return s, (cx + 6 * math.sin(t * 40) * (1 - k), cy, z), over


def shot_priest(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#030102"></rect>' + temple(540, 1250, t)
    P = P_stand(420, 1250, 1)
    s += skel(P, "victim", "calm", 1, t, veil=True, robe=True)
    over = pop_text("PRIESTERIN", 540, 1560, 110, t, T["priesterin"], "#fff", dur=T["rom"] - T["priesterin"])
    over += pop_text("ALTES ROM", 540, 1560, 120, t, T["rom"], RED, glow=True)
    return s, (470, 1040, 1.55 + 0.05 * u), over


def shot_accused(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#030102"></rect>' + temple(540, 1250, t)
    s += skel(P_stand(330, 1250, 1), "victim", "fear", 1, t, veil=True, robe=True)
    s += skel(P_point(760, 1250, -1), "priest", "stern", -1, t, robe=True)
    s += skel(P_stand(900, 1250, -1), "priest", "stern", -1, t, robe=True)
    over = stamp_red("SCHULDIG", t, T["gebrochen"] - 0.05, 1560, 120, 560)
    return s, (600, 1040, 1.4 + 0.04 * u), over


def shot_punish(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#030102"></rect>'
    fade = 1 - clamp((t - T["verschwinden"]) / 0.7)
    s += skel(P_stand(540, 1280, 1), "victim", "fear", 1, t, op=fade, veil=True, robe=True)
    over = pop_text("DIE STRAFE?", 540, 560, 120, t, T["strafe"] - 0.1, "#fff", glow=True)
    over += pop_text("TÖTEN", 540, 1520, 130, t, T["toeten"], "#fff")
    over += xcross(540, 1470, 380, (t - T["toeten"] - 0.35) / 0.25)
    over += pop_text("VERSCHWINDEN", 540, 1700, 100, t, T["verschwinden"], RED, glow=True)
    return s, (540, 1000, 1.0 + 0.04 * u), over


def shot_down(t, t0, t1):
    u = t - t0
    # victim climbs down the ladder, executioner waits above
    k = ease(clamp((t - t0) / (T["erde0"] - t0 + 0.3)))
    vx = SH0 + 60
    vy = lerp(SURF + 40, CY1, k)
    P = P_stand(vx, vy, 1)
    P["hand"] = (vx + 14, vy - 330); P["hand2"] = (vx - 14, vy - 300)
    vic = skel(P, "victim", "fear", 1, t, veil=True, robe=True)
    surf = skel(P_point(SH1 + 140, SURF, -1), "exec", "stern", -1, t) + skel(P_stand(SH0 - 150, SURF, 1), "exec", "stern", 1, t)
    s = world(t, vic, light=0.6, slab_k=0.0, earth_k=0.0, ladder_k=1.0, surface=surf)
    over = pop_text("WINZIGE KAMMER", 540, 1700, 100, t, T["kammer"] - 0.1, "#fff", glow=True)
    return s, (600, 790, 1.08), over


ITEMS = [("bett", "BETT", (375, 1300)), ("lampe0", "LAMPE", LAMP), ("brot0", "BROT", BREAD), ("wasser0", "WASSER", JUG)]


def shot_items(t, t0, t1):
    vic = skel(P_stand(VX - 20 + 280, CY1, -1), "victim", "fear", -1, t, veil=True, robe=True)
    items = tuple(1 if t >= T[k] - 0.15 else 0 for k, _, _ in ITEMS)
    s = world(t, vic, light=0.6 + 0.4 * items[1], slab_k=0.0, earth_k=0.0, ladder_k=1.0, items=items)
    cur = max([i for i, (k, _, _) in enumerate(ITEMS) if t >= T[k] - 0.15] or [0])
    tx, ty = ITEMS[cur][2]
    z = 2.3
    s += '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="4" opacity="0.8" filter="url(#glow)"></circle>' % (
        f(tx), f(ty - 10), f(60 + 8 * math.sin(t * 8)), RED)
    over = ""
    # checklist at the bottom (screen space)
    for i, (k, lab, _) in enumerate(ITEMS):
        on = t >= T[k] - 0.1
        x = 150 + i * 260
        over += '<g opacity="%s"><rect x="%s" y="1600" width="230" height="80" rx="12" fill="#0a0406" stroke="%s" stroke-width="3"></rect><text x="%s" y="1654" font-family="Anton" font-size="44" text-anchor="middle" fill="%s">%s</text></g>' % (
            f(1 if on else 0.25), x - 115, RED if on else "#555", x, "#fff" if on else "#777", lab)
    return s, (lerp(tx, CH_C[0], 0.35), ty - 80, z), over


def shot_ladder(t, t0, t1):
    k = 1 - ease(clamp((t - T["leiter"]) / (T["ueber"] - T["leiter"])))
    P = P_stand(VX + 150, CY1, 1)
    P["elbow"] = (VX + 190, CY1 - 400); P["hand"] = (VX + 200, CY1 - 480)
    vic = skel(P, "victim", "fear", 1, t, veil=True, robe=True)
    surf = skel(P_stand(SH1 + 90, SURF, -1), "exec", "stern", -1, t)
    s = world(t, vic, light=1.0, slab_k=0.0, earth_k=0.0, ladder_k=k, surface=surf)
    over = pop_text("HOCHGEZOGEN", 540, 1700, 100, t, T["hochgezogen"], "#fff", glow=True)
    return s, (SH0 + 20, 860, 1.35), over


def shot_bury(t, t0, t1):
    u = t - t0
    slab = ease(clamp((t - T["stein"] + 0.1) / 0.7))
    ek = clamp((t - T["erde1"] + 0.1) / 2.2)
    P, h1, h2 = P_dig(SH1 + 230, SURF, -1, t)
    surf = skel(P, "exec", "stern", -1, t) + shovel(h1, h2, t)
    P2, a1, a2 = P_dig(SH0 - 200, SURF, 1, t + 1.3)
    if t > T["erde1"] - 0.3:
        surf += skel(P2, "exec", "stern", 1, t) + shovel(a1, a2, t)
    vic = skel(P_arms_up(VX + 180, CY1, 1, wob=3 * math.sin(t * 9)), "victim", "fear", 1, t, veil=True, robe=True)
    s = world(t, vic, light=1.0, slab_k=slab, earth_k=ek, surface=surf)
    amp = 30 * (1 - clamp((t - T["schaufeln"]) / (T["und_dann"] - T["schaufeln"]))) if t > T["schaufeln"] - 0.3 else 0
    over = ""
    if t > T["schaufeln"] - 0.3:
        over += wave("SCHAUFELN", 160, 1660, 760, amp, t, "#fff", "noise", 3, lab_col="#fff")
    z = 1.08 if t < T["erde1"] else 1.08 + 0.1 * ease(clamp((t - T["erde1"]) / 2))
    return s, (600, 770, z), over


def shot_silence(t, t0, t1):
    vic = skel(P_sit(380, BED[2] - 8, 1), "victim", "fear", 1, t, veil=True, robe=True)
    s = world(t, vic, light=0.8)
    over = wave("STILLE", 160, 1660, 760, 0, t, "#888", "flat", lab_col="#aaa")
    return s, (480, 1150, 1.9), over


def shot_air(t, t0, t1):
    u = t - t0
    br = 10 * math.sin(t * 7)
    P = P_sit(380, BED[2] - 8, 1)
    P["neck"] = (P["neck"][0], P["neck"][1] + br * 0.5); P["head"] = (P["head"][0], P["head"][1] + br)
    P["hand"] = (P["neck"][0] + 30, P["neck"][1] + 10)
    vic = skel(P, "victim", "pain" if t > T["schwer"] else "fear", 1, t, veil=True, robe=True)
    flick = 0.65 + 0.35 * abs(math.sin(t * 9) * math.sin(t * 5.7)) if t > T["flackert"] - 0.3 else 1
    s = world(t, vic, light=0.8 * flick, flame=flick)
    air = 1 - clamp((t - T["luft"]) / (T["schreist"] - T["luft"] + 3))
    over = bar("LUFT", 240, 1640, 600, air, "#5ab0ff")
    over += pop_text("ES BRENNT", 540, 1560, 100, t, T["brennt"], RED, glow=True)
    z = 1.8 + 0.5 * ease(u / (t1 - t0))
    return s, (lerp(500, 420, ease(u / (t1 - t0))), lerp(1150, 1080, ease(u / (t1 - t0))), z), over


def shot_scream(t, t0, t1):
    u = t - t0
    P = P_hammer(CX0 + 140, CY1, -1, t, 9)
    vic = skel(P, "victim", "scream", -1, t, veil=True, robe=True)
    s = world(t, vic, light=0.7)
    # impact flashes on the wall
    if t > T["haemmerst"] - 0.1:
        k = (t * 4.5) % 1
        s += '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="#fff" stroke-width="3" opacity="%s"></circle>' % (CX0 + 2, f(CY1 - 330), f(10 + 50 * k), f(1 - k))
    over = wave("SCHREIE", 160, 1660, 760, 34, t, RED, "noise", 5)
    over += pop_text("NIEMAND", 540, 1520, 110, t, T["niemand"], "#fff", glow=True)
    sh = 6 * math.sin(t * 45)
    return s, (CX0 + 160 + sh, CY1 - 260, 2.1), over


def shot_out(t, t0, t1):
    u = t - t0
    items = (1, 1, 0 if t >= T["weg"] - 0.2 else 1, 1)
    jug_full = 0 if t >= T["wasser1"] + 0.3 else 1
    fl = 1 - ease(clamp((t - T["flamme"]) / (T["aus"] + 0.1 - T["flamme"])))
    vic = skel(P_curl(330, CY1, 1, 3 * math.sin(t * 3)), "victim", "tired", 1, t, veil=True, robe=True, glow=0.4 + 0.6 * fl)
    s = world(t, vic, light=fl, items=items, flame=fl, jug_full=jug_full)
    over = dark(0.85 * (1 - fl))
    over += bar("FLAMME", 240, 1640, 600, fl * 0.6 if t > T["die_flamme"] - 0.3 else 0.6, "#ff8a2a")
    if t < T["die_flamme"]:
        tx, ty = (BREAD if t < T["wasser1"] - 0.1 else JUG)
        cam = (tx, ty - 60, 2.6)
    else:
        cam = (LAMP[0] - 40, LAMP[1] - 40, lerp(2.6, 3.2, ease(clamp((t - T["die_flamme"]) / 1.2))))
    over += pop_text("WEG", 540, 1520, 120, t, T["weg"], RED, glow=True, dur=0.9)
    return s, cam, over


def mini_chamber(t):
    s = '<g transform="translate(-300 -330) scale(0.62)">%s</g>' % (chamber(t, 0.7, 1.0, 0.0, 0.0) .replace('x="-1500"', 'x="0"'))
    return ('<g transform="translate(0 -40)"><g transform="scale(0.85) translate(%s %s)">%s%s</g></g>' % (
        f(-CH_C[0]), f(-CH_C[1] + 60), chamber(t, 0.8, 1.0, 1.0, 0.0), skel(P_sit(380, BED[2] - 8, 1), "victim", "fear", 1, t, veil=True, robe=True)))


def shot_reports(t, t0, t1):
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#030102"></rect>'
    over = card(t, t0, mini_chamber(t), "nach antiken Berichten")
    over += pop_text("ESSEN MIT INS GRAB", 540, 1600, 90, t, T["essen"] - 0.1, "#fff", glow=True, dur=T["getoetet"] - T["essen"] - 0.1)
    over += pop_text("„ROM TÖTET NICHT“", 540, 1600, 90, t, T["getoetet"] - 0.2, RED, glow=True)
    return s, (540, 960, 1.0), over


def shot_city(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#030102"></rect>' + temple(540, 1150, t)
    over = crowd_icons(1450, t)
    over += pop_text("GERECHTIGKEIT", 540, 1700, 110, t, T["gerechtigkeit"] - 0.05, "#fff", glow=True)
    return s, (540, 950, 1.15 + 0.04 * u), over


def shot_end(t, t0, t1):
    u = t - t0
    k = ease(clamp(u / (t1 - t0)))
    br = 6 * math.sin(t * 5)
    vic = skel(P_curl(330, CY1, 1, br), "victim", "tired", 1, t, veil=True, robe=True, glow=0.5)
    city = crowd_icons(-1, t) if False else ""
    s = world(t, vic, light=0.0, flame=0.0)
    over = dark(0.45)
    over += pop_text("EIN GRAB…", 540, 1600, 110, t, T["grab"] - 0.1, RED, glow=True, dur=T["atmest"] - T["grab"] - 0.05)
    over += pop_text("IN DEM DU NOCH ATMEST", 540, 1600, 84, t, T["atmest"] - 0.1, "#fff", glow=True)
    # zoom from the city above down into the grave
    z = lerp(0.95, 2.2, k)
    return s, (lerp(540, 420, k), lerp(820, CY1 - 160, k), z), over


SHOTS = [
    (0.0, shot_hook), (T["du_bist"] - 0.1, shot_priest), (T["man_wirft"] - 0.1, shot_accused), (T["die_strafe"] - 0.1, shot_punish),
    (T["sie_fuehren"] - 0.1, shot_down), (T["bett"] - 0.25, shot_items), (T["dann1"] - 0.1, shot_ladder), (T["ueber"] - 0.1, shot_bury),
    (T["und_dann"] - 0.1, shot_silence), (T["die_lampe"] - 0.1, shot_air), (T["schreist"] - 0.15, shot_scream), (T["das_brot"] - 0.1, shot_out),
    (T["nach"] - 0.1, shot_reports), (T["fuer1"] - 0.1, shot_city), (T["fuer2"] - 0.1, shot_end),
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
