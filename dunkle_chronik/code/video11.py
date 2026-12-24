"""Dunkle Chronik Nr. 11 - Skaphismus. Writes one SVG per frame (JSON lines)."""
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
    ("zwei", "zwei", 0.98), ("booten", "Booten", 1.14), ("honig0", "Honig", 2.66), ("bis", "BIS", 3.22), ("insekten0", "INSEKTEN", 3.54), ("kommen", "KOMMEN", 4.02),
    ("wie", "Wie", 4.66), ("lebendigem", "lebendigem", 5.94), ("verfaulen", "verfaulen", 7.17),
    ("persien", "Persien", 7.97), ("vierhundert", "Vierhundert", 8.61), ("du_hast", "Du", 10.05), ("bruder", "Bruder", 10.53), ("koenigs", "Königs", 10.93), ("getoetet", "getötet", 11.33),
    ("sie_legen", "Sie", 11.81), ("boot1", "Boot", 12.61), ("zweites", "zweites", 13.09), ("drauf", "drauf", 14.1), ("kopf", "Kopf", 14.93), ("haende", "Hände", 15.57),
    ("fuesse", "Füße", 16.37), ("heraus", "heraus", 17.01),
    ("dann_zw", "Dann", 17.41), ("trinken", "trinken", 18.37), ("milch", "Milch", 18.85), ("honig1", "Honig", 19.33), ("immer0", "Immer", 19.89), ("immer1", "Immer", 20.38),
    ("schlecht", "schlecht", 21.58), ("sie_best", "Sie", 22.14), ("gesicht", "Gesicht", 23.02), ("honig2", "Honig", 23.42), ("lassen", "lassen", 24.06), ("sonne", "Sonne", 24.7),
    ("zuerst", "Zuerst", 25.34), ("fliege", "Fliege", 26.14), ("zehn", "zehn", 26.78), ("hundert", "hundert", 27.3), ("dann_w", "DANN", 27.82), ("wespen", "WESPEN", 28.22),
    ("du_kannst", "Du", 28.78), ("verjagen", "verjagen", 29.42), ("du_kannst2", "Du", 30.07), ("bewegen", "bewegen", 30.87),
    ("im_boot", "Im", 31.35), ("dreck", "Dreck", 32.71), ("faulen0", "faulen", 33.75), ("dann_f", "Dann", 34.15), ("dein", "DEIN", 34.63), ("faulen1", "faulen", 35.35),
    ("waehrend", "während", 35.83), ("lebst", "lebst", 36.39),
    ("jeden", "Jeden", 36.95), ("morgen0", "Morgen", 37.19), ("fuettern", "füttern", 38.39), ("nicht", "Nicht", 39.35), ("retten", "retten", 39.91), ("sondern", "sondern", 40.31),
    ("stirbst", "stirbst", 41.51), ("ein_tag", "Ein", 42.07), ("fuenf", "Fünf", 42.59), ("zehn_t", "Zehn", 43.47),
    ("nach", "Nach", 44.11), ("plutarch", "Plutarch", 44.27), ("mithridates", "Mithridates", 45.71), ("siebzehn", "siebzehn", 46.75), ("durch", "durch", 47.55),
    ("am", "Am", 47.87), ("siebzehnten", "siebzehnten", 48.03), ("endlich", "endlich", 49.23), ("atmen", "atmen", 49.87),
    ("als", "Als", 50.35), ("abnahmen", "abnahmen", 51.31), ("insekten1", "Insekten", 52.19), ("uebernommen", "übernommen", 53.15),
    ("und_am", "Und", 53.63), ("morgen1", "Morgen", 54.27), ("naechsten", "Nächsten", 55.31), ("und_w", "Und", 55.79), ("heisst", "heißt", 56.19)]:
    T[key] = wn(word, ap)
T["drauf"] = max(T["drauf"], T["zweites"] + 0.6)

IMPACTS = [(0.02, 0.6), (T["booten"], 0.4), (T["bis"], 0.7), (T["getoetet"], 0.5), (T["zweites"] + 0.6, 0.6), (T["schlecht"], 0.3),
           (T["wespen"], 0.8), (T["dein"], 0.6), (T["lebst"], 0.5), (T["siebzehn"], 0.5), (T["atmen"], 0.5), (T["abnahmen"], 0.7)]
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



# ================= Skaphismus shots — x-ray style =================
KEY = {w.lower() for w in ["Booten", "Honig", "INSEKTEN", "KOMMEN", "verfaulen", "Persien", "Vierhundert", "Bruder", "Königs", "getötet",
                           "Boot", "zweites", "Kopf", "Hände", "Füße", "trinken", "Milch", "mehr", "schlecht", "Gesicht", "Sonne",
                           "Fliege", "zehn", "hundert", "WESPEN", "verjagen", "bewegen", "Dreck", "faulen", "DEIN", "Körper", "lebst",
                           "füttern", "retten", "stirbst", "Tag", "Fünf", "Zehn", "Tage", "Plutarch", "Mithridates", "siebzehn",
                           "siebzehnten", "atmen", "Insekten", "übernommen", "Nächsten", "wieder"]}
CHUNKS = make_chunks()

BX, BY = 540, 1080          # boat centre / body axis
WLP = 1110                  # pond waterline
FEET_X = BX + 250           # body lies feet right, head left
HEAD = (FEET_X - 430, BY - 10)
B0, B1 = HEAD[0] + 40, FEET_X - 22   # boat ends (head + feet stick out)

DEFS11 = ('<defs><linearGradient id="sSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a0a1a"></stop><stop offset="0.55" stop-color="#c2401a"></stop>'
          '<stop offset="1" stop-color="#ffb347"></stop></linearGradient>'
          '<linearGradient id="sPond" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a4a3a"></stop><stop offset="1" stop-color="#071410"></stop></linearGradient>'
          '<linearGradient id="sRot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a5a1a"></stop><stop offset="1" stop-color="#101806"></stop></linearGradient>'
          '<radialGradient id="sHoney" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#fff1a8"></stop><stop offset="0.4" stop-color="#ffb21a"></stop><stop offset="1" stop-color="#a85a00"></stop></radialGradient>'
          '<linearGradient id="sWood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5a2a"></stop><stop offset="1" stop-color="#3a2010"></stop></linearGradient>'
          '<linearGradient id="sSand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0a860"></stop><stop offset="1" stop-color="#7a4a20"></stop></linearGradient></defs>')


# --------------------------- scenery ---------------------------
def pond_bg(t, sun=1.0, rot=0.0, night=0.0):
    r = random.Random(3)
    o = [DEFS11, '<rect x="-1500" y="-1500" width="4080" height="%s" fill="url(#sSky)"></rect>' % (1500 + WLP)]
    if night > 0:
        o.append('<rect x="-1500" y="-1500" width="4080" height="%s" fill="#05030c" opacity="%s"></rect>' % (1500 + WLP, f(night)))
        for i in range(60):
            o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-300, 1400)), f(r.uniform(-400, WLP - 200)), f(r.uniform(0.8, 2)), f(night * r.uniform(0.3, 0.8))))
    if sun > 0:
        sx, sy = 860, 260
        o.append('<circle cx="%s" cy="%s" r="260" fill="#ffd27a" opacity="%s" filter="url(#xBlur14)"></circle>' % (sx, sy, f(0.35 * sun)))
        o.append('<circle cx="%s" cy="%s" r="110" fill="#fff4c8" opacity="%s"></circle>' % (sx, sy, f(sun)))
        for i in range(12):
            a = i * math.pi / 6 + t * 0.2
            o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#ffe7a0" stroke-width="6" opacity="%s" stroke-linecap="round"></line>' % (
                f(sx + math.cos(a) * 140), f(sy + math.sin(a) * 140), f(sx + math.cos(a) * (190 + 20 * math.sin(t * 3 + i))), f(sy + math.sin(a) * (190 + 20 * math.sin(t * 3 + i))), f(0.7 * sun)))
    # far shore with palms
    d = "M-600 %s " % (WLP - 30) + " ".join("Q %s %s %s %s" % (x + 40, WLP - 70 - 25 * math.sin(x * 0.013), x + 80, WLP - 30) for x in range(-600, 1700, 80)) + " L 1700 %s L -600 %s Z" % (WLP, WLP)
    o.append('<path d="%s" fill="#1a0a08" stroke="#ff2d55" stroke-width="2"></path>' % d)
    for px in (-60, 160, 1010, 1180):
        o.append('<path d="M%s %s Q %s %s %s %s" stroke="#1a0a08" stroke-width="12" fill="none"></path>' % (px, WLP - 40, px + 15, WLP - 160, px + 5, WLP - 260))
        for a in range(6):
            aa = math.radians(-160 + a * 28) + 0.05 * math.sin(t * 2 + a)
            o.append('<path d="M%s %s q %s %s %s %s" stroke="#1a0a08" stroke-width="9" fill="none" stroke-linecap="round"></path>' % (
                px + 5, WLP - 260, f(math.cos(aa) * 50), f(math.sin(aa) * 50 - 30), f(math.cos(aa) * 110), f(math.sin(aa) * 110 + 30)))
    # pond
    o.append('<rect x="-1500" y="%s" width="4080" height="3000" fill="url(#sPond)"></rect>' % WLP)
    if rot > 0:
        o.append('<rect x="-1500" y="%s" width="4080" height="3000" fill="url(#sRot)" opacity="%s"></rect>' % (WLP, f(rot)))
    for i in range(22):
        y = WLP + 10 + i * i * 2.2
        x0 = r.uniform(-300, 1300); sh = 25 * math.sin(t * 1.2 + i)
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s" opacity="0.3" stroke-linecap="round"></line>' % (
            f(x0 + sh), f(y), f(x0 + sh + r.uniform(60, 200)), f(y), "#ffb347" if sun > 0.3 else "#5a7a6a", f(1.5 + i * 0.12)))
    # reeds
    for i in range(18):
        x = -200 + i * 85 + r.uniform(-20, 20)
        if 120 < x < 960:
            continue
        hgt = r.uniform(120, 240); sw = 8 * math.sin(t * 1.5 + i)
        o.append('<path d="M%s %s q %s %s %s %s" stroke="#0f1a0a" stroke-width="6" fill="none"></path>' % (f(x), WLP + 40, f(sw), f(-hgt / 2), f(sw * 2), f(-hgt)))
    return "".join(o)


def boat_half(x0, x1, y, depth, up=False, rot=0.0, cut=False):
    """dugout half-shell. up=False: lower boat (hull below y), up=True: inverted upper boat (hull above y)."""
    s = -1 if up else 1
    d = "M %s %s C %s %s %s %s %s %s C %s %s %s %s %s %s Z" % (
        f(x0 - 30), f(y), f(x0 - 10), f(y + s * depth * 0.9), f(x0 + 60), f(y + s * depth), f((x0 + x1) / 2), f(y + s * depth),
        f(x1 - 60), f(y + s * depth), f(x1 + 10), f(y + s * depth * 0.9), f(x1 + 30), f(y))
    o = ['<path d="%s" fill="url(#sWood)" stroke="#ff2d55" stroke-width="3" opacity="%s"></path>' % (d, "0.35" if cut else "1")]
    for k in (0.35, 0.65):
        yy = y + s * depth * k
        o.append('<path d="M %s %s Q %s %s %s %s" stroke="#2a1608" stroke-width="3" fill="none" opacity="0.7"></path>' % (
            f(x0 + 10), f(yy), f((x0 + x1) / 2), f(yy + s * depth * 0.18), f(x1 - 10), f(yy)))
    o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#c08a4a" stroke-width="5"></line>' % (f(x0 - 30), f(y), f(x1 + 30), f(y)))
    if rot > 0:   # mold + slime
        r = random.Random(7 if up else 8)
        for i in range(int(26 * rot)):
            u = r.uniform(0.05, 0.95)
            xx = lerp(x0, x1, u); yy = y + s * depth * r.uniform(0.1, 0.8) * math.sin(math.pi * u) ** 0.4
            o.append('<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="%s"></circle>' % (f(xx), f(yy), f(r.uniform(4, 12)), r.choice(("#6a8a2a", "#9ab03a", "#3a4a10")), f(0.8 * rot)))
        for i in range(int(8 * rot)):   # slime drips over the edge
            xx = lerp(x0 + 20, x1 - 20, r.random())
            o.append('<path d="M%s %s q 4 %s 0 %s" stroke="#8aa02a" stroke-width="6" fill="none" stroke-linecap="round" opacity="%s"></path>' % (
                f(xx), f(y), f(10 + 20 * rot), f(20 + 30 * rot), f(0.8 * rot)))
    return "".join(o)


def honey(t, k=1.0, x=None, y=None):
    """glossy honey layer on the face side of the head (face points up-right)."""
    if k <= 0:
        return ""
    x = HEAD[0] + 26 if x is None else x; y = HEAD[1] - 30 if y is None else y
    o = ['<g opacity="%s" transform="rotate(-50 %s %s)">' % (f(min(1, k * 1.4)), f(x), f(y))]
    o.append('<ellipse cx="%s" cy="%s" rx="40" ry="24" fill="url(#sHoney)" opacity="0.42"></ellipse>' % (f(x), f(y)))
    o.append('</g>')
    for i, dx in enumerate((-30, -8, 14)):
        ln = (12 + 8 * (i % 2)) * k + 4 * math.sin(t * 2 + i)
        o.append('<path d="M%s %s q 2 %s 0 %s" stroke="#ffb21a" stroke-width="4" fill="none" stroke-linecap="round" opacity="0.7"></path>' % (
            f(x + dx), f(y + 18), f(ln * 0.6), f(ln)))
        o.append('<circle cx="%s" cy="%s" r="3.5" fill="#ffb21a" opacity="0.8"></circle>' % (f(x + dx), f(y + 18 + ln)))
    o.append('<ellipse cx="%s" cy="%s" rx="9" ry="4" fill="#fff" opacity="0.6"></ellipse>' % (f(x - 4), f(y - 14)))
    return "".join(o)


def fly(x, y, t, seed, wasp=False, s=1.0):
    wing = 0.5 + 0.5 * math.sin(t * 90 + seed)
    if wasp:
        o = '<g transform="translate(%s %s) rotate(%s) scale(%s)">' % (f(x), f(y), f((seed * 47) % 360), f(s))
        o += '<ellipse cx="-4" cy="-7" rx="8" ry="%s" fill="#e8f4ff" opacity="0.55"></ellipse><ellipse cx="4" cy="-7" rx="8" ry="%s" fill="#e8f4ff" opacity="0.55"></ellipse>' % (f(3 + 3 * wing), f(3 + 3 * (1 - wing)))
        o += '<ellipse cx="0" cy="0" rx="13" ry="6.5" fill="#ffcc00" stroke="#000" stroke-width="1.5"></ellipse>'
        o += '<rect x="-6" y="-6.5" width="3.5" height="13" fill="#000"></rect><rect x="1" y="-6.5" width="3.5" height="13" fill="#000"></rect>'
        o += '<circle cx="12" cy="0" r="4.5" fill="#1a1000"></circle><path d="M-13 0 l -6 0" stroke="#000" stroke-width="2"></path></g>'
        return o
    o = '<g transform="translate(%s %s) scale(%s)">' % (f(x), f(y), f(s))
    o += '<ellipse cx="-3" cy="-4" rx="5" ry="%s" fill="#dfefff" opacity="0.5"></ellipse><ellipse cx="3" cy="-4" rx="5" ry="%s" fill="#dfefff" opacity="0.5"></ellipse>' % (f(2 + 2 * wing), f(2 + 2 * (1 - wing)))
    o += '<ellipse cx="0" cy="0" rx="6" ry="4" fill="#0a0a0a"></ellipse><circle cx="5" cy="-1" r="2.6" fill="#7a1010"></circle></g>'
    return o


def swarm(t, cx, cy, n, spread=90, seed=1, wasp=0, s=1.0, settle=0.35):
    """n flies buzzing around (cx,cy); a share 'settle' sits on the honey and crawls."""
    r = random.Random(seed)
    o = []
    for i in range(int(n)):
        a1, a2 = r.uniform(1.5, 4.5), r.uniform(1.5, 4.5); p1, p2 = r.uniform(0, 6.3), r.uniform(0, 6.3)
        rad = spread * r.uniform(0.25, 1.0)
        if r.random() < settle:
            x = cx + r.uniform(-40, 40) + 3 * math.sin(t * 2 + i); y = cy - r.uniform(0, 40) + 2 * math.cos(t * 3 + i)
        else:
            x = cx + rad * math.sin(t * a1 + p1) + 8 * math.sin(t * 17 + i)
            y = cy - 20 + rad * 0.7 * math.sin(t * a2 + p2) + 6 * math.cos(t * 19 + i)
        o.append(fly(x, y, t, i + seed * 31, False, s * r.uniform(0.8, 1.2)))
    for i in range(int(wasp)):
        a1, a2 = r.uniform(1, 3), r.uniform(1, 3); p1, p2 = r.uniform(0, 6.3), r.uniform(0, 6.3)
        rad = spread * r.uniform(0.4, 1.1)
        x = cx + rad * math.sin(t * a1 + p1) + 10 * math.sin(t * 13 + i)
        y = cy - 20 + rad * 0.7 * math.sin(t * a2 + p2)
        o.append(fly(x, y, t, i * 7 + seed, True, s * 1.3))
    return "".join(o)


def maggots(t, k, seed=2):
    if k <= 0:
        return ""
    r = random.Random(seed)
    o = []
    for i in range(int(30 * k)):
        x = lerp(B0 - 10, B1 + 10, r.random()); y = BY - 4 + r.uniform(-6, 6)
        w = 3 * math.sin(t * 8 + i)
        o.append('<path d="M%s %s q 5 %s 10 0 q 5 %s 10 0" stroke="#f2ead0" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.9"></path>' % (
            f(x), f(y), f(w), f(-w)))
    return "".join(o)


def stink(t, k, x0=B0, x1=B1, y=BY - 80):
    if k <= 0:
        return ""
    o = []
    for i in range(7):
        x = lerp(x0, x1, (i + 0.5) / 7)
        ph = (t * 0.5 + i * 0.37) % 1
        yy = y - ph * 260
        o.append('<path d="M%s %s q 25 -30 0 -60 q -25 -30 0 -60" stroke="#9ad02a" stroke-width="%s" fill="none" stroke-linecap="round" opacity="%s" filter="url(#glow)"></path>' % (
            f(x + 20 * math.sin(t * 2 + i)), f(yy), f(8 + 6 * ph), f(k * 0.7 * math.sin(math.pi * ph))))
    return "".join(o)


def supine(t, expr="scream", flail=0.0):
    """x-ray body lying in the boat (head left, face up)."""
    P = stand(0, 0, 1)
    kk = math.sin(t * 9) * flail
    P["hand"] = (P["hand"][0] + 10 * kk, P["hand"][1]); P["ankle"] = (P["ankle"][0] + 12 * kk, P["ankle"][1])
    body = character(P, 1, "victim", expr, t=t)
    return '<g transform="translate(%s %s) rotate(-90)">%s</g>' % (FEET_X, BY, body)


def head_only(t, expr="scream"):
    return head_profile(HEAD[0], HEAD[1], -50, 1, expr, 1.3, True, t=t)


def outside_parts(t, flail=0.0):
    """hands and feet poking out of the shell."""
    o = []
    kk = math.sin(t * 11) * flail
    for hx, hy, ex, ey in ((B0 + 80, BY - 44, B0 + 80, BY - 12), (B0 + 118, BY - 46, B0 + 118, BY - 12)):
        h = (hx + 6 * kk, hy - 6 * abs(kk)); e = (ex, ey)
        o.append(neon_shapes([limb(e, h, 8, 6, "url(#xSkin)", 1), hand_shape(h, e, 9, "url(#xSkin)")], wide=18, mid=8, cw=3))
        o.append(hand_bones(h, e, 0.9))
    for fy in (BY - 22, BY + 6):
        fx = B1 + 40
        o.append(neon_shapes([limb((B1 + 10, fy), (fx + 4 * kk, fy), 11, 9, "url(#xSkin)", 1),
                              ("ellipse", {"cx": f(fx + 10 + 4 * kk), "cy": f(fy - 10), "rx": "9", "ry": "18", "fill": "url(#xSkin)"})], wide=18, mid=8, cw=3))
    return "".join(o)


def boats_world(t, expr="scream", lid=1.0, lid_lift=0.0, honey_k=1.0, flies=0, wasps=0, rot=0.0, flail=0.6, sun=1.0, night=0.0,
                bg=True, float_y=0.0, cut=False, gas=0.0, mag=0.0, dead=False, dx=0.0, settle=0.3, fly_s=1.0):
    o = pond_bg(t, sun, rot, night) if bg else ""
    bob = 4 * math.sin(t * 1.4)
    g = []
    g.append(boat_half(B0, B1, BY, 70, False, rot))
    if cut or lid < 1:
        g.append(supine(t, expr, flail))
    else:
        g.append(head_only(t, expr))
    if lid > 0:
        ly = BY - 260 * lid_lift - 300 * (1 - lid)
        g.append(boat_half(B0, B1, ly, 75, True, rot, cut))
    if lid >= 1 and not cut:
        g.append(outside_parts(t, flail))
    g.append(honey(t, honey_k))
    g.append(maggots(t, mag))
    o += '<g transform="translate(%s %s)">%s</g>' % (f(dx), f(bob + float_y), "".join(g))
    o += water_cover(WLP + bob * 0.3, t, 0.55)
    o += stink(t, gas)
    if flies or wasps:
        o += swarm(t, HEAD[0] + dx, HEAD[1] + bob + float_y, flies, 70 + flies * 0.6, 1, wasps, s=fly_s, settle=settle)
    return o


def palace(t):
    o = [DEFS11, '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#1a0806"></rect>']
    o.append('<rect x="-600" y="1180" width="2300" height="900" fill="url(#sSand)"></rect>')
    for i in range(5):
        o.append('<rect x="-600" y="%s" width="2300" height="18" fill="#5a3010" opacity="0.6"></rect>' % (1180 + i * 22))
    for x in (60, 300, 780, 1020):
        o.append('<rect x="%s" y="420" width="70" height="760" fill="#c8945a" stroke="#ff2d55" stroke-width="2"></rect>' % (x - 35))
        for k in range(8):
            o.append('<line x1="%s" y1="430" x2="%s" y2="1170" stroke="#8a5a2a" stroke-width="3"></line>' % (x - 28 + k * 8, x - 28 + k * 8))
        o.append('<path d="M%s 420 q -40 -50 -10 -90 l 25 30 l 25 -30 q 30 40 -10 90 Z" fill="#c8945a" stroke="#ff2d55" stroke-width="2"></path>' % (x - 5))
    o.append('<rect x="-600" y="300" width="2300" height="40" fill="#8a5a2a"></rect>')
    # throne
    o.append('<rect x="440" y="860" width="200" height="320" rx="10" fill="#3a1a08" stroke="#ffb21a" stroke-width="4"></rect>')
    o.append('<circle cx="540" cy="820" r="60" fill="none" stroke="#ffb21a" stroke-width="6" opacity="0.8"></circle>')
    # brazier fire
    for bx in (200, 880):
        o.append('<rect x="%s" y="1100" width="60" height="80" fill="#3a2010"></rect>' % (bx - 30))
        o.append(flames(bx, 1100, 70, 120, t, bx))
    return "".join(o)


def king(t, point=0.0):
    P = stand(540, 1180, -1)
    P["hip"] = (540, 1010); P["knee"] = (500, 1020); P["knee2"] = (510, 1025); P["ankle"] = (500, 1170); P["ankle2"] = (520, 1170)
    P["neck"] = (544, 840); P["shoulder"] = (542, 858); P["head"] = (538, 780)
    P["elbow"] = (lerp(520, 470, point), lerp(930, 860, point)); P["hand"] = (lerp(510, 400, point), lerp(1000, 830, point))
    o = character(P, -1, "judge", "stern" if point < 0.5 else "scream", t=t)
    hx, hy = P["head"]
    o += '<path d="M%s %s l 0 -40 l 15 20 l 15 -30 l 15 30 l 15 -20 l 0 40 Z" fill="#ffb21a" stroke="#7a4a00" stroke-width="2"></path>' % (f(hx - 30), f(hy - 40))
    return o


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    """frame 0: face, honey, flies, scream. pull back to both boats at 'Booten'. swarm explodes at 'INSEKTEN'."""
    k = ease(clamp((t - T["booten"] + 0.25) / 0.6))
    ins = clamp((t - T["bis"] + 0.1) / 0.6)
    w = boats_world(t, "scream", flies=14 + 60 * ins, wasps=6 * ins, flail=1.2, rot=0.15, settle=0.1 + 0.3 * ins, fly_s=lerp(0.65, 1.0, k))
    z = lerp(3.6, 1.9, k)
    if ins > 0:
        z = lerp(1.9, 2.8, ease(ins))
    cx = lerp(HEAD[0] + 40, BX + 30, k) if ins <= 0 else lerp(BX + 30, HEAD[0] + 60, ease(ins))
    cy = lerp(HEAD[1] + 10, BY - 40, k) if ins <= 0 else lerp(BY - 40, HEAD[1] - 30, ease(ins))
    over = ""
    if t < T["bis"] - 0.1:
        over += txt("ZWEI BOOTE. HONIG.", 540, 1560, 104, "#fff", "Anton", stroke=14)
    over += pop_text("INSEKTEN!", 540, 1680, 150, t, T["bis"] - 0.1, "#ffcc00", glow=True)
    sh = 7 * math.sin(t * 41)
    return w, (cx + sh, cy, z), over


def shot_question(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = boats_world(t, "pain", flies=50, wasps=3, rot=0.3 + 0.6 * u, gas=u, mag=u * 0.6)
    over = pop_text("BEI LEBENDIGEM LEIB", 540, 1520, 92, t, T["lebendigem"] - 0.1, "#fff", glow=True)
    over += pop_text("VERFAULEN?", 540, 1660, 140, t, T["verfaulen"] - 0.1, "#9ad02a", glow=True)
    return w, (BX + 20, BY - 60, 1.9 + 0.3 * u), over


def shot_persia(t, t0, t1):
    u = t - t0
    w = palace(t) + king(t, clamp((t - T["bruder"]) / 0.4))
    over = pop_text("PERSIEN", 540, 1480, 130, t, T["persien"] - 0.05, "#ffb21a", glow=True)
    over += pop_text("400 v. CHR.", 540, 1620, 100, t, T["vierhundert"] - 0.05, "#fff", glow=True)
    if t >= T["du_hast"] - 0.1:
        over = pop_text("BRUDER DES KÖNIGS", 540, 1500, 96, t, T["bruder"] - 0.1, "#fff", glow=True)
        over += stamp_red("GETÖTET", t, T["getoetet"] - 0.05, 1660, 130, 620)
    return w, (540, 900 - 40 * u, 1.15 + 0.06 * u), over


def label(x, y, s, t, t0):
    if t < t0:
        return ""
    k = back_out(clamp((t - t0) / 0.25))
    return ('<g transform="translate(%s %s) scale(%s)"><circle cx="0" cy="0" r="70" fill="none" stroke="#ff2a3d" stroke-width="7" filter="url(#glow)"></circle>'
            '%s</g>') % (f(x), f(y), f(k), txt(s, 0, -95, 46, "#fff", "Anton", stroke=8))


def shot_build(t, t0, t1):
    kl = ease(clamp((t - T["zweites"] + 0.1) / (T["drauf"] - T["zweites"] + 0.3)))
    lid = kl if t >= T["zweites"] - 0.1 else 0.0
    w = boats_world(t, "fear", lid=max(lid, 0.0001) if lid > 0 else 0, honey_k=0, flail=0.4)
    over = ""
    if lid >= 1:
        w += label(HEAD[0] - 10, HEAD[1] - 20, "KOPF", t, T["kopf"] - 0.1)
        w += label(B0 + 95, BY - 70, "HÄNDE", t, T["haende"] - 0.1)
        w += label(B1 + 50, BY - 10, "FÜSSE", t, T["fuesse"] - 0.1)
    else:
        over = pop_text("ZWEI BOOTE", 540, 1600, 120, t, T["zweites"] - 0.1, "#fff", glow=True)
    return w, (BX + 40, BY - 80, 1.85), over


def guard(t, x, face=1, pose=None):
    P = pose or stand(x, BY - 60, face)
    return character(P, face, "exec", "stern", t=t)


def shot_feed(t, t0, t1):
    pour = t >= T["trinken"] - 0.2
    sick = clamp((t - T["schlecht"] + 0.1) / 0.4)
    E = stand(HEAD[0] - 120, WLP + 30, 1)
    E["elbow"] = (HEAD[0] - 80, BY - 330); E["hand"] = (HEAD[0] - 30, BY - 250 if pour else BY - 300)
    jug_x, jug_y = E["hand"]
    w = boats_world(t, "scream" if pour else "fear", honey_k=0, flail=1.0 if pour else 0.4, rot=0.1)
    w += character(E, 1, "exec", "stern", t=t)
    tilt = 60 if pour else 10
    w += '<g transform="translate(%s %s) rotate(%s)"><path d="M-22 -30 L 22 -30 L 30 30 Q 0 46 -30 30 Z" fill="#c07a3a" stroke="#ff2d55" stroke-width="3"></path><rect x="-14" y="-44" width="28" height="16" fill="#a0602a"></rect></g>' % (f(jug_x), f(jug_y), tilt)
    if pour:
        col = "#f4f0e6" if t < T["honig1"] - 0.1 else "#ffb21a"
        w += '<path d="M%s %s Q %s %s %s %s" stroke="%s" stroke-width="%s" fill="none" stroke-linecap="round" opacity="0.95"></path>' % (
            f(jug_x + 30), f(jug_y + 10), f(jug_x + 50), f(jug_y + 120), f(HEAD[0] + 20), f(HEAD[1] - 30), col, f(14 + 4 * math.sin(t * 20)))
    over = pop_text("MILCH", 330, 1520, 110, t, T["milch"] - 0.05, "#fff", glow=True)
    over += pop_text("+ HONIG", 730, 1520, 110, t, T["honig1"] - 0.05, "#ffb21a", glow=True)
    over += pop_text("IMMER MEHR!", 540, 1660, 120, t, T["immer0"] - 0.05, RED, glow=True, dur=T["schlecht"] - T["immer0"] - 0.2)
    if sick > 0:
        over += '<rect width="1080" height="1920" fill="#7aa020" opacity="%s"></rect>' % f(0.18 * sick * (0.7 + 0.3 * math.sin(t * 9)))
        over += pop_text("ÜBELKEIT", 540, 1660, 130, t, T["schlecht"] - 0.1, "#9ad02a", glow=True)
    return w, (HEAD[0] + 60, BY - 150, 1.9), over


def shot_smear(t, t0, t1):
    push = ease(clamp((t - T["lassen"] + 0.1) / 1.0))
    hk = clamp((t - T["gesicht"] + 0.3) / 0.8)
    w = boats_world(t, "pain", honey_k=hk, flail=0.5, dx=260 * push, rot=0.1)
    if push <= 0:
        # brush
        bx = HEAD[0] + 10 * math.sin(t * 9); by = HEAD[1] - 60
        w += '<g transform="translate(%s %s) rotate(30)"><rect x="-6" y="-120" width="12" height="110" fill="#6a3a1a"></rect><path d="M-14 -12 L 14 -12 L 10 20 L -10 20 Z" fill="#ffb21a"></path></g>' % (f(bx), f(by))
    over = pop_text("HONIG INS GESICHT", 540, 1600, 100, t, T["gesicht"] - 0.1, "#ffb21a", glow=True, dur=T["sonne"] - T["gesicht"] - 0.1)
    over += pop_text("IN DER SONNE", 540, 1600, 120, t, T["sonne"] - 0.1, "#ffe7a0", glow=True)
    over += '<rect width="1080" height="1920" fill="#ffb347" opacity="%s"></rect>' % f(0.12 * push)
    z = lerp(2.8, 1.5, push)
    return w, (lerp(HEAD[0] + 30, BX + 160, push), lerp(BY - 40, BY - 200, push), z), over


def shot_insects(t, t0, t1):
    n = 1
    if t >= T["zehn"] - 0.05:
        n = 10
    if t >= T["hundert"] - 0.05:
        n = 100
    wasp = t >= T["wespen"] - 0.1
    nf = min(n, 70)
    w = boats_world(t, "scream" if n > 1 else "fear", flies=nf, wasps=10 if wasp else 0, flail=1.2 if n > 1 else 0.3, rot=0.2)
    z = 3.4 if n == 1 else (2.8 if n == 10 else 2.3)
    if wasp:
        z = 3.0 + 0.4 * ease(clamp((t - T["wespen"]) / 0.4))
    over = ""
    if not wasp:
        over = '<g transform="translate(540 1590)"><rect x="-220" y="-90" width="440" height="130" rx="16" fill="#000" opacity="0.6" stroke="#fff" stroke-width="4"></rect>%s%s</g>' % (
            fly(-120, -20, t, 3, False, 3.0), txt("× %d" % n, 50, 10, 100, "#fff", "Anton", stroke=0))
    else:
        over = pop_text("WESPEN!", 540, 1620, 160, t, T["wespen"] - 0.1, "#ffcc00", glow=True)
    sh = (9 if wasp else 3) * math.sin(t * 45)
    return w, (HEAD[0] + 30 + sh, HEAD[1] - 40, z), over


def shot_helpless(t, t0, t1):
    w = boats_world(t, "scream", flies=70, wasps=8, flail=2.0, rot=0.3)
    over = pop_text("NICHT VERJAGEN", 540, 1560, 100, t, T["du_kannst"] - 0.05, "#fff", glow=True, dur=T["du_kannst2"] - T["du_kannst"] - 0.1)
    over += pop_text("NICHT BEWEGEN", 540, 1560, 110, t, T["du_kannst2"] - 0.05, RED, glow=True)
    # struggle strain lines at hands
    return w, (BX - 20, BY - 50, 2.2), over


def shot_rot(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    body_rot = clamp((t - T["dein"] + 0.1) / 0.6)
    w = boats_world(t, "pain", cut=True, flies=40, rot=0.6 + 0.4 * u, gas=0.5 + 0.5 * u, mag=u, flail=0.8, honey_k=0.8)
    # filthy liquid inside the lower boat, rising
    lvl = BY + 50 - 40 * clamp((t - T["dreck"] + 0.3) / 1.5)
    w += '<path d="M %s %s L %s %s L %s %s Q %s %s %s %s Z" fill="#4a3a10" opacity="0.75"></path>' % (
        f(B0 - 10), f(lvl), f(B1 + 10), f(lvl), f(B1 - 40), f(BY + 62), f(BX), f(BY + 80), f(B0 + 40), f(BY + 62))
    for i in range(6):
        bx = lerp(B0 + 30, B1 - 30, i / 5); ph = (t * 0.8 + i * 0.3) % 1
        w += '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="#9ad02a" stroke-width="2" opacity="%s"></circle>' % (f(bx), f(lvl - 4 - ph * 10), f(3 + 3 * ph), f(1 - ph))
    if body_rot > 0:
        w += '<g transform="translate(0 %s)"><rect x="%s" y="%s" width="%s" height="110" rx="40" fill="#7ac020" opacity="%s" filter="url(#glowBig)"></rect></g>' % (
            f(4 * math.sin(t * 1.4)), f(B0), f(BY - 60), f(B1 - B0), f(0.35 * body_rot * (0.7 + 0.3 * math.sin(t * 6))))
    over = bar("GESTANK", 240, 1720, 600, 0.3 + 0.7 * u, "#9ad02a")
    over += pop_text("DRECK", 540, 1560, 120, t, T["dreck"] - 0.1, "#c0a040", glow=True, dur=T["dein"] - T["dreck"] - 0.1)
    over += pop_text("DEIN KÖRPER FAULT", 540, 1560, 100, t, T["dein"] - 0.1, "#9ad02a", glow=True, dur=T["waehrend"] - T["dein"])
    over += pop_text("…WÄHREND DU LEBST!", 540, 1560, 100, t, T["waehrend"] - 0.05, RED, glow=True)
    return w, (BX + 10, BY - 10, 2.2 + 0.2 * u), over


def shot_morning(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    dawn = clamp((t - t0) / 0.8)
    E = stand(HEAD[0] - 120, WLP + 30, 1)
    E["elbow"] = (HEAD[0] - 90, BY - 300); E["hand"] = (HEAD[0] - 40, BY - 240)
    w = boats_world(t, "pain", flies=45, wasps=3, rot=0.7, gas=0.6, mag=0.6, sun=dawn, night=1 - dawn, flail=0.5)
    w += character(E, 1, "exec", "stern", t=t)
    pour = t >= T["fuettern"] - 0.1
    jx, jy = E["hand"]
    w += '<g transform="translate(%s %s) rotate(%s)"><path d="M-22 -30 L 22 -30 L 30 30 Q 0 46 -30 30 Z" fill="#c07a3a" stroke="#ff2d55" stroke-width="3"></path></g>' % (f(jx), f(jy), 60 if pour else 10)
    if pour:
        w += '<path d="M%s %s Q %s %s %s %s" stroke="#ffb21a" stroke-width="13" fill="none" stroke-linecap="round"></path>' % (f(jx + 30), f(jy + 10), f(jx + 50), f(jy + 110), f(HEAD[0] + 20), f(HEAD[1] - 30))
    over = pop_text("JEDEN MORGEN", 540, 1560, 110, t, T["jeden"] - 0.05, "#ffe7a0", glow=True, dur=T["nicht"] - T["jeden"] - 0.1)
    over += pop_text("NICHT ZUM RETTEN", 540, 1520, 96, t, T["nicht"] - 0.05, "#fff", glow=True)
    if t >= T["retten"]:
        over += xcross(540, 1520, 720, clamp((t - T["retten"]) / 0.3))
    over += pop_text("DAMIT DU LANGSAM STIRBST", 540, 1660, 78, t, T["sondern"] - 0.05, RED, glow=True)
    return w, (HEAD[0] + 80, BY - 140, 1.9 + 0.2 * u), over


def shot_days(t, t0, t1):
    # fast day/night cycle; counter 1 -> 5 -> 10
    cyc = (t - t0) * 2.2
    night = 0.5 - 0.5 * math.cos(cyc * 2 * math.pi)
    day = 1
    if t >= T["fuenf"] - 0.05:
        day = 5
    if t >= T["zehn_t"] - 0.05:
        day = 10
    w = boats_world(t, "pain", flies=50, wasps=4, rot=0.8, gas=0.7, mag=0.8, sun=1 - night, night=night, flail=0.3)
    over = '<g transform="translate(540 1600)"><rect x="-230" y="-100" width="460" height="140" rx="16" fill="#000" opacity="0.65" stroke="#ffe7a0" stroke-width="4"></rect>%s</g>' % txt("TAG %d" % day, 0, 12, 110, "#ffe7a0", "Anton", stroke=0)
    return w, (BX + 20, BY - 160, 1.55), over


def shot_plutarch(t, t0, t1):
    n = 0
    if t >= T["siebzehn"] - 0.3:
        n = int(lerp(10, 17, ease(clamp((t - T["siebzehn"] + 0.3) / 0.6))))
    inner = ('<text x="0" y="-330" font-family="Pirata One" font-size="62" text-anchor="middle" fill="#ffb21a">Plutarch</text>'
             '<text x="0" y="-270" font-family="RC" font-weight="700" font-size="30" text-anchor="middle" fill="#ff8a9a">um 100 n. Chr.</text>'
             '<g transform="translate(40 -40) scale(0.85)">%s</g>') % (boat_half(-300, 300, 0, 70) + boat_half(-300, 300, 0, 75, True) +
                                                                     head_profile(-340, -6, -90, 1, "pain", 1.0, True, t=t) + swarm(t, -340, -6, 20, 80, 4))
    if t >= T["mithridates"] - 0.1:
        inner += txt("MITHRIDATES", 0, 150, 80, "#fff", "Anton", stroke=0)
    if n:
        inner += '<text x="0" y="310" font-family="Anton" font-size="130" text-anchor="middle" fill="#ff2a3d" filter="url(#glowBig)">%d TAGE</text>' % n
    w = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#060204"></rect>'
    return w, (540, 960, 1.0), card(t, t0, inner, "nach antiken Berichten")


def shot_death(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    flat = clamp((t - T["atmen"]) / 0.3)
    w = boats_world(t, "pain" if flat <= 0 else "stern", flies=60, wasps=4, rot=0.9, gas=0.8, mag=0.9, flail=0.2 * (1 - flat), sun=0.4, night=0.4)
    amp = 30 * (1 - flat)
    over = '<g transform="translate(540 1600)"><rect x="-230" y="-100" width="460" height="140" rx="16" fill="#000" opacity="0.65" stroke="#ff2a3d" stroke-width="4"></rect>%s</g>' % txt("TAG 17", 0, 12, 110, RED, "Anton", stroke=0)
    over += wave("PULS", 200, 1780, 680, amp, t, RED, "sine" if flat < 1 else "flat")
    over += dark(0.45 * flat)
    return w, (HEAD[0] + 50, HEAD[1] - 30, 3.0 + 0.4 * u), over


def shot_lid(t, t0, t1):
    lift = ease(clamp((t - T["abnahmen"] + 0.4) / 0.8))
    burst = clamp((t - T["abnahmen"]) / 0.6)
    G1 = stand(B0 - 60, WLP + 30, 1); G1["elbow"] = (B0, BY - 280); G1["hand"] = (B0 + 30, BY - 120 - 260 * lift)
    G2 = stand(B1 + 80, WLP + 30, -1); G2["elbow"] = (B1 + 20, BY - 280); G2["hand"] = (B1 - 10, BY - 120 - 260 * lift)
    w = boats_world(t, "stern", lid=1, lid_lift=lift, flies=40, rot=1.0, gas=1.0, mag=1.0, flail=0, sun=0.6)
    w += character(G1, 1, "exec", "stern", t=t) + character(G2, -1, "exec", "stern", t=t)
    if burst > 0:   # the swarm pours out and hides the inside
        w += swarm(t, BX, BY - 40 - 120 * burst, 40 + 220 * burst, 120 + 420 * burst, 9, 20 * burst, 1.2, settle=0.0)
    over = pop_text("ALLES ÜBERNOMMEN", 540, 1620, 104, t, T["uebernommen"] - 0.1, "#9ad02a", glow=True)
    return w, (BX + 20, BY - 150 - 60 * burst, 1.55 - 0.1 * burst), over


def shot_next(t, t0, t1):
    loop_t = T["heisst"] - 0.25      # cut back to the opening frame
    if t >= loop_t:
        return shot_hook(t - loop_t, 0, 1)
    k = clamp((t - t0) / (T["naechsten"] + 0.4 - t0))
    dawn = clamp((t - t0) / 0.6)
    w = pond_bg(t, dawn, 0, 1 - dawn)
    w += '<g transform="translate(0 %s)">%s</g>' % (f(4 * math.sin(t * 1.4)), boat_half(B0, B1, BY, 70))
    w += water_cover(WLP, t, 0.55)
    # guards bring the next prisoner
    px = lerp(1100, 860, k)
    G = stand(px + 140, WLP + 30, -1); G["elbow"] = (px + 90, WLP - 230); G["hand"] = (px + 40, WLP - 200)
    V = stand(px, WLP + 30, -1); V["elbow"] = (px + 20, WLP - 230); V["hand"] = (px + 30, WLP - 300); V["elbow2"] = (px + 10, WLP - 220); V["hand2"] = (px + 24, WLP - 295)
    w += character(G, -1, "exec", "stern", t=t) + character(V, -1, "victim", "fear", t=t)
    w += '<circle cx="%s" cy="%s" r="13" fill="none" stroke="#d8b070" stroke-width="6"></circle>' % (f(px + 27), f(WLP - 298))
    over = pop_text("DER NÄCHSTE…", 540, 1620, 120, t, T["naechsten"] - 0.1, RED, glow=True)
    return w, (BX + 180, BY - 200, 1.6), over


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["persien"] - 0.1, shot_persia), (T["sie_legen"] - 0.1, shot_build),
    (T["dann_zw"] - 0.1, shot_feed), (T["sie_best"] - 0.1, shot_smear), (T["zuerst"] - 0.1, shot_insects), (T["du_kannst"] - 0.1, shot_helpless),
    (T["im_boot"] - 0.1, shot_rot), (T["jeden"] - 0.1, shot_morning), (T["ein_tag"] - 0.1, shot_days), (T["nach"] - 0.1, shot_plutarch),
    (T["am"] - 0.1, shot_death), (T["als"] - 0.1, shot_lid), (T["und_am"] - 0.1, shot_next),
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
