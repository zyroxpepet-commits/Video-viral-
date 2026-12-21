"""Dunkle Chronik Nr. 05 - Der eherne Stier. Writes one SVG per frame (JSON lines)."""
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
    ("und_genau", "Und", 1), ("gebaut", "gebaut", 1), ("das_ist", "Das", 1), ("eherne", "eherne", 1), ("sizilien", "Sizilien", 1),
    ("sechstes", "Sechstes", 1), ("tyrann", "Tyrann", 1), ("phalaris", "Phalaris", 1), ("hinrichtung", "Hinrichtung", 1), ("vergisst", "vergisst", 1),
    ("also", "Also", 1), ("perilaos", "Perilaos", 1), ("stier3", "Stier", 3), ("bronze", "Bronze", 1), ("innen", "Innen", 1), ("tuer", "Tür", 1),
    ("sie_oeffnen", "Sie", 1), ("stossen", "stoßen", 1), ("und_dann", "Und", 2), ("ab", "ab", 1), ("darunter", "Darunter", 1), ("feuer", "Feuer", 1),
    ("warm", "warm", 1), ("heiss", "heiß", 1), ("gluehend", "glühend", 1), ("du_schreist", "Du", 1), ("haemmerst", "hämmerst", 1),
    ("doch", "Doch", 1), ("roehren", "Röhren", 1), ("verwandeln", "verwandeln", 1), ("schrei", "Schrei", 1), ("bruellen", "Brüllen", 1),
    ("zuschauer", "Zuschauer", 1), ("musik", "Musik", 1), ("erfinder", "Erfinder", 1), ("phalaris2", "Phalaris", 2), ("ersten", "Ersten", 1),
    ("denn", "Denn", 1), ("stier_end", "Stier", 4)]:
    T[key] = wt(word, nth)

IMPACTS = [(0.02, 0.9), (T["eherne"], 0.5), (T["hinrichtung"], 0.4), (T["bronze"], 0.4), (T["ab"], 0.9), (T["feuer"], 0.6),
           (T["gluehend"], 0.7), (T["haemmerst"], 0.6), (T["bruellen"], 0.8), (T["ersten"], 0.6)]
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




# ================= Eherner Stier shots (style v3) =================
KEY = {w.lower() for w in ["Schreie", "Stier", "gebaut", "eherne", "Sizilien", "Jahrhundert", "Tyrann", "Phalaris", "Hinrichtung", "Perilaos",
                           "Bronze", "hohl", "Tür", "hinein", "ab", "Feuer", "warm", "heiß", "glühend", "schreist", "Wände", "Röhren",
                           "Schrei", "Brüllen", "Musik", "Erfinder", "Ersten", "hineinsteigen"]}
CHUNKS = make_chunks()
GY = 300  # ground under the bull (bull-local)


def heat_col(h):
    """bronze -> orange -> glowing red"""
    if h < 0.5:
        k = h / 0.5
        a, b = (138, 92, 46), (214, 110, 40)
    else:
        k = (h - 0.5) / 0.5
        a, b = (214, 110, 40), (255, 60, 30)
    return "#%02x%02x%02x" % tuple(int(lerp(a[i], b[i], k)) for i in range(3))


BODY = ("M -230 -130 C -170 -205, 150 -205, 255 -150 C 315 -118, 325 -20, 295 40 C 272 92, 205 112, 150 112 "
        "L -170 112 C -235 112, -268 62, -268 0 C -268 -60, -258 -105, -230 -130 Z")
HEAD = ("M -228 -128 C -270 -150, -330 -140, -360 -110 C -385 -85, -400 -40, -425 0 C -440 25, -425 50, -395 50 "
        "L -350 48 C -318 44, -295 25, -280 5 C -262 -20, -250 -60, -246 -95 Z")
HORNS = ("M -322 -128 C -338 -175, -385 -195, -410 -178 C -390 -178, -360 -160, -345 -120 Z "
         "M -276 -138 C -268 -185, -235 -200, -212 -192 C -232 -186, -250 -165, -258 -130 Z")
TAIL = "M 300 -110 C 345 -85, 345 30, 325 95"


def bull(t, heat=0.0, xray=0.0, door=0.0, smoke=0.0, pipes=0.0, wave=0.0, inside=None, fire=0.0, uid="b"):
    """bronze bull facing left, bull-local coords (belly centre 0,0; ground y=GY)."""
    c1 = heat_col(heat)
    c2 = heat_col(max(0, heat - 0.35))
    o = ['<defs><linearGradient id="%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="0.55" stop-color="%s"/>'
         '<stop offset="1" stop-color="%s"/></linearGradient></defs>' % (uid, "#d9a066" if heat < 0.4 else heat_col(min(1, heat + 0.2)), c1, c2)]
    if fire > 0:
        o.append('<ellipse cx="0" cy="%s" rx="420" ry="160" fill="#ff5a1a" opacity="%s" filter="url(#xBlur14)"></ellipse>' % (GY - 40, f(0.25 * fire)))
    # stone base
    o.append('<rect x="-330" y="%s" width="680" height="40" rx="4" fill="url(#xStone)" stroke="#ff2d55" stroke-width="2"></rect>' % (GY))
    # legs
    for lx in (-205, -140, 165, 225):
        o.append('<path d="M %s 70 L %s %s L %s %s L %s 70 Z" fill="url(#%s)" stroke="#3a1a08" stroke-width="4"></path>' % (
            lx - 24, lx - 18, GY - 18, lx + 18, GY - 18, lx + 24, uid))
        o.append('<rect x="%s" y="%s" width="44" height="20" rx="4" fill="#2a1408"></rect>' % (lx - 22, GY - 20))
    # fire between legs
    if fire > 0:
        o.append('<g opacity="%s">%s</g>' % (f(min(1, fire * 1.3)), flames(10, GY, 170, 230 * fire, t, 3)))
        for i in range(4):
            o.append('<rect x="%s" y="%s" width="120" height="18" rx="8" fill="#2a170c" transform="rotate(%s %s %s)"></rect>' % (
                -90 + i * 40, GY - 6, (i * 13) % 20 - 10, -30 + i * 40, GY + 3))
    op = 1 - 0.55 * xray
    # tail
    o.append('<path d="%s" stroke="url(#%s)" stroke-width="16" fill="none" stroke-linecap="round" opacity="%s"></path>' % (TAIL, uid, f(op)))
    o.append('<ellipse cx="325" cy="105" rx="14" ry="22" fill="%s" opacity="%s"></ellipse>' % (c2, f(op)))
    # neon glow outline
    for d_ in (BODY, HEAD):
        o.append('<path d="%s" fill="none" stroke="#ff2d55" stroke-width="18" opacity="0.35" filter="url(#xBlur6)"></path>' % d_)
    if heat > 0.55:
        o.append('<path d="%s" fill="#ff3a10" opacity="%s" filter="url(#xBlur14)"></path>' % (BODY, f((heat - 0.55) * 1.2)))
    o.append('<path d="%s" fill="url(#%s)" opacity="%s" stroke="#3a1a08" stroke-width="5"></path>' % (BODY, uid, f(op)))
    # inside (x-ray victim)
    if inside:
        o.append('<g opacity="%s">%s</g>' % (f(max(xray, 0.0)), inside))
    # door
    dk = ease(clamp(door))
    op_d = op * (1 - 0.85 * xray)
    o.append('<rect x="-60" y="-70" width="125" height="120" rx="14" fill="#120604" opacity="%s"></rect>' % f(max(dk, 0.0) * op_d))
    o.append('<g transform="translate(-60 0) scale(%s 1) translate(60 0)" opacity="%s">'
             '<rect x="-60" y="-70" width="125" height="120" rx="14" fill="url(#%s)" stroke="#2a1006" stroke-width="5"></rect>'
             '<circle cx="45" cy="-10" r="11" fill="none" stroke="#2a1006" stroke-width="5"></circle>'
             '<rect x="-66" y="-55" width="14" height="22" fill="#2a1006"></rect><rect x="-66" y="15" width="14" height="22" fill="#2a1006"></rect></g>' % (
                 f(1 - 1.9 * dk if dk < 0.5 else -0.9 * (dk - 0.5) * 2 - 0.0), f(op_d), uid))
    # panel seams + rivets + muscle highlights
    o.append('<g opacity="%s" stroke="#4a2410" stroke-width="3" fill="none">'
             '<path d="M -120 -180 C -110 -60, -110 40, -120 112"></path><path d="M 130 -185 C 140 -60, 140 40, 130 112"></path>'
             '<path d="M -268 0 C -100 25, 100 25, 300 0"></path></g>' % f(op * 0.8))
    for rx_ in range(-250, 300, 38):
        o.append('<circle cx="%s" cy="%s" r="4" fill="#f0c080" opacity="%s"></circle>' % (rx_, 8 + 0.0004 * rx_ * rx_ * 0 + 14, f(op * 0.6)))
    o.append('<path d="M -200 -150 C -120 -185, 60 -190, 200 -160" stroke="#ffe0a0" stroke-width="6" fill="none" opacity="%s" stroke-linecap="round"></path>' % f(op * 0.45))
    # head
    o.append('<path d="%s" fill="#f0d090" stroke="#3a1a08" stroke-width="4"></path>' % HORNS)
    o.append('<path d="%s" fill="url(#%s)" opacity="%s" stroke="#3a1a08" stroke-width="5"></path>' % (HEAD, uid, f(op)))
    o.append('<path d="M -300 -132 C -310 -150, -330 -155, -340 -140" fill="%s" stroke="#3a1a08" stroke-width="3"></path>' % c1)  # ear
    o.append('<ellipse cx="-338" cy="-72" rx="14" ry="9" fill="#1a0804"></ellipse><circle cx="-342" cy="-74" r="4" fill="%s"></circle>' % (
        "#ff2a3d" if heat > 0.3 else "#5a2a10"))
    o.append('<ellipse cx="-410" cy="22" rx="9" ry="6" fill="#0a0402"></ellipse>')
    o.append('<path d="M -425 30 C -440 50, -410 62, -395 48" stroke="#e8b060" stroke-width="5" fill="none"></path>')  # nose ring
    o.append('<path d="M -360 40 L -335 44" stroke="#1a0804" stroke-width="4"></path>')  # mouth slit
    # pipes inside head
    if pipes > 0:
        pd = "M 0 -20 C -120 -120, -230 -110, -300 -70 C -340 -45, -380 -5, -405 20"
        o.append('<path d="%s" stroke="#ffcc66" stroke-width="12" fill="none" opacity="%s" filter="url(#xBlur3)"></path>' % (pd, f(pipes * 0.6)))
        o.append('<path d="%s" stroke="#ffe7b0" stroke-width="5" fill="none" opacity="%s"></path>' % (pd, f(pipes)))
        o.append('<path d="M -300 -70 C -330 -80, -370 -40, -380 -10" stroke="#ffe7b0" stroke-width="4" fill="none" opacity="%s"></path>' % f(pipes))
        if wave > 0:
            pts = [(0, -20), (-60, -75), (-120, -100), (-180, -100), (-240, -88), (-300, -70), (-350, -35), (-405, 20)]
            for i in range(6):
                k = ((t * 1.6 + i / 6) % 1) * (len(pts) - 1)
                a = int(k)
                p = lerp_pt(pts[a], pts[min(a + 1, len(pts) - 1)], k - a)
                o.append('<circle cx="%s" cy="%s" r="10" fill="#ff2a3d" opacity="%s" filter="url(#glow)"></circle>' % (f(p[0]), f(p[1]), f(wave)))
    # sound rings from the mouth
    if wave > 0:
        for i in range(4):
            k = (t * 1.4 + i * 0.25) % 1
            o.append('<path d="M %s %s A %s %s 0 0 0 %s %s" stroke="#ff2a3d" stroke-width="%s" fill="none" opacity="%s"></path>' % (
                f(-440 - 20), f(20 - 40 - k * 160), f(40 + k * 160), f(40 + k * 160), f(-440 - 20), f(20 + 40 + k * 160), f(8 - 5 * k), f(wave * (1 - k))))
    # smoke from nostrils
    if smoke > 0:
        for i in range(10):
            k = (t * 0.6 + i * 0.1) % 1
            o.append('<circle cx="%s" cy="%s" r="%s" fill="#6a6a72" opacity="%s" filter="url(#xBlur6)"></circle>' % (
                f(-415 - k * 120 + 15 * math.sin(t * 2 + i)), f(10 - k * 300), f(14 + k * 50), f(smoke * 0.5 * (1 - k))))
    if heat > 0.7:
        for i in range(5):  # heat shimmer
            yy = -230 - i * 30 - (t * 60 % 30)
            o.append('<path d="M -200 %s q 40 -12 80 0 t 80 0 t 80 0 t 80 0" stroke="#ff8a4a" stroke-width="3" fill="none" opacity="0.25"></path>' % f(yy))
    return "".join(o)


def inner_victim(t, pound=True, expr="scream", s=0.64, dx=30):
    """x-ray victim crouched inside the belly, fists against the wall."""
    P = kneel(0, 0, -1) if "kneel" in globals() else stand(0, 0, -1)
    ph = math.sin(t * 14)
    if pound:
        P["elbow"] = (-80, -220); P["hand"] = (-150 + 14 * ph, -290)
        P["elbow2"] = (-40, -200); P["hand2"] = (-130 - 14 * ph, -230)
    g_ = character(P, -1, "victim", expr, t=t)
    return '<g transform="translate(%s 105) scale(%s)">%s</g>' % (f(dx), f(s), g_)


def bull_at(svg, x, y, s):
    return '<g transform="translate(%s %s) scale(%s)">%s</g>' % (f(x), f(y), f(s), svg)


# ---------------- scenery ----------------
def greek_bg(t, moon=True, fireglow=0.0):
    r = random.Random(11)
    o = ['<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#xSky)"></rect>']
    for i in range(70):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-400, 1500)), f(r.uniform(-500, 500)), f(r.uniform(0.8, 2)), f(r.uniform(0.2, 0.7))))
    if moon:
        o.append('<circle cx="820" cy="60" r="130" fill="#ff2d55" opacity="0.08" filter="url(#xBlur14)"></circle><circle cx="820" cy="60" r="58" fill="#f2e6e6"></circle>')
    # sea
    o.append('<rect x="-1500" y="600" width="4080" height="200" fill="#07101e"></rect>')
    for i in range(10):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#f2e6e6" stroke-width="3" opacity="0.3"></line>' % (
            f(790 + 10 * math.sin(t * 2 + i)), f(610 + i * 16), f(850 + 10 * math.sin(t * 2 + i)), f(610 + i * 16)))
    # hill + temple
    o.append('<path d="M -600 640 Q -100 480 300 560 Q 600 620 1700 600 L 1700 2000 L -600 2000 Z" fill="#0c0608" stroke="#ff2d55" stroke-width="2"></path>')
    o.append(temple(-20, 520, 0.7))
    # cypress trees
    for x, h in ((380, 220), (430, 170), (1150, 240)):
        o.append('<path d="M %s %s Q %s %s %s %s Q %s %s %s %s Z" fill="#06030a" stroke="#ff2d55" stroke-width="2"></path>' % (
            x - 22, 600, x - 30, 600 - h * 0.6, x, 600 - h, x + 30, 600 - h * 0.6, x + 22, 600))
    # stone floor
    o.append('<rect x="-1500" y="900" width="4080" height="2000" fill="url(#xStone)" opacity="0.5"></rect>')
    for i in range(14):
        o.append('<line x1="-1500" y1="%s" x2="2600" y2="%s" stroke="#000" stroke-width="2" opacity="0.4"></line>' % (900 + i * i * 6, 900 + i * i * 6))
    if fireglow > 0:
        o.append('<rect x="-1500" y="-1500" width="4080" height="4000" fill="#ff5a1a" opacity="%s"></rect>' % f(0.08 * fireglow))
    return "".join(o)


def temple(x, y, s):
    o = ['<g transform="translate(%s %s) scale(%s)">' % (f(x), f(y), f(s))]
    o.append('<path d="M -40 -330 L 240 -420 L 520 -330 Z" fill="#1a1012" stroke="#ff2d55" stroke-width="3"></path>')
    o.append('<rect x="-40" y="-330" width="560" height="30" fill="#1a1012" stroke="#ff2d55" stroke-width="3"></rect>')
    for i in range(7):
        cx = -10 + i * 83
        o.append('<rect x="%s" y="-300" width="34" height="270" fill="#20161a" stroke="#ff2d55" stroke-width="2"></rect>' % f(cx))
        for k in range(3):
            o.append('<line x1="%s" y1="-295" x2="%s" y2="-35" stroke="#000" stroke-width="2" opacity="0.5"></line>' % (f(cx + 9 + k * 8), f(cx + 9 + k * 8)))
    for k in range(3):
        o.append('<rect x="%s" y="%s" width="%s" height="14" fill="#1a1012" stroke="#ff2d55" stroke-width="2"></rect>' % (-50 - k * 12, -30 + k * 14, 580 + k * 24))
    o.append('</g>')
    return "".join(o)


def throne(x, y):
    return ('<g><rect x="%s" y="%s" width="200" height="420" rx="16" fill="#2a1418" stroke="#e8b060" stroke-width="5"></rect>'
            '<rect x="%s" y="%s" width="240" height="40" rx="8" fill="#3a1c20" stroke="#e8b060" stroke-width="4"></rect>'
            '<circle cx="%s" cy="%s" r="22" fill="#e8b060"></circle><circle cx="%s" cy="%s" r="22" fill="#e8b060"></circle></g>') % (
        f(x - 100), f(y - 420), f(x - 120), f(y - 160), f(x - 100), f(y - 420), f(x + 100), f(y - 420))


def wreath(hx, hy, s=1.0):
    o = []
    for i in range(9):
        a = math.radians(200 + i * 18)
        px, py = hx + math.cos(a) * 46 * s, hy - 18 * s + math.sin(a) * 34 * s
        o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#e8b060" transform="rotate(%s %s %s)"></ellipse>' % (
            f(px), f(py), f(12 * s), f(5 * s), f(math.degrees(a) + 90), f(px), f(py)))
    return "".join(o)


def tyrant(t, x, y, face=1, expr="grin", gesture=0.0):
    P = stand(x, y, face)
    k = ease(clamp(gesture))
    P["elbow"] = (x + 50 * face, lerp(y - 270, y - 330, k)); P["hand"] = (x + lerp(60, 120, k) * face, lerp(y - 200, y - 400, k))
    o = character(P, face, "judge", expr, t=t)
    hx, hy = P["head"]
    o += wreath(hx + 4 * face, hy + 38, 0.9)
    return o


def note(x, y, s=1.0, col="#ff2a3d"):
    return ('<g transform="translate(%s %s) scale(%s)"><ellipse cx="0" cy="0" rx="16" ry="12" fill="%s" transform="rotate(-20)"></ellipse>'
            '<rect x="12" y="-70" width="6" height="70" fill="%s"></rect><path d="M 18 -70 q 30 10 20 40" stroke="%s" stroke-width="6" fill="none"></path></g>') % (
        f(x), f(y), f(s), col, col, col)


def sparks(t, x, y, t0, n=14, seed=2):
    k = (t - t0) % 0.6
    r = random.Random(seed + int((t - t0) / 0.6))
    o = []
    for i in range(n):
        a = math.radians(r.uniform(200, 340)); v = r.uniform(200, 500)
        px = x + math.cos(a) * v * k; py = y + math.sin(a) * v * k + 600 * k * k
        o.append('<circle cx="%s" cy="%s" r="3" fill="#ffd27a" opacity="%s"></circle>' % (f(px), f(py), f(clamp(1 - k / 0.6))))
    return "".join(o)


def stamp(word, t, t0, col="#ff2a3d", y=1300, size=130, w=600, rot_=-7):
    if t < t0:
        return ""
    k = clamp((t - t0) / 0.18)
    return ('<g transform="translate(540 %s) rotate(%s) scale(%s)" opacity="%s"><rect x="%s" y="-100" width="%s" height="160" rx="10" fill="none" stroke="%s" stroke-width="12"></rect>'
            '<text x="0" y="30" font-family="Anton" font-size="%s" text-anchor="middle" fill="%s">%s</text></g>') % (
        y, rot_, f(2.2 - 1.2 * k), f(k), -w / 2, w, col, size, col, word)


# --------------------------- shots ---------------------------
def hook_frame(t, heat=0.85):
    """the loop frame: bull on fire, x-ray victim pounding inside, smoke + roar rings."""
    s = greek_bg(t, fireglow=1.0)
    b = bull(t, heat=heat, xray=0.75, smoke=1.0, pipes=0.6, wave=0.9, inside=inner_victim(t), fire=1.0, uid="bh")
    return s + bull_at(b, 560, 900, 1.25)


def shot_hook(t, t0, t1):
    s = hook_frame(t)
    z = 1.9 - 0.35 * ease(clamp(t / 1.2))
    over = '<rect width="1080" height="1920" fill="#ff0030" opacity="%s"></rect>' % f(0.07 * (0.5 + 0.5 * math.sin(t * 20)))
    over += pop_text("HÖR GENAU HIN…", 540, 1560, 110, t, -0.3, "#fff", dur=T["und_genau"] + 0.3)
    return s, (440, 840, z), over


def shot_built(t, t0, t1):
    u = t - t0
    s = greek_bg(t, fireglow=0.8)
    b = bull(t, heat=0.75, xray=0.6, smoke=0.8, pipes=1.0, wave=0.0, inside=inner_victim(t, True, "pain"), fire=0.8, uid="b1")
    s += bull_at(b, 560, 900, 1.25)
    over = pop_text("GEBAUT, UM SCHREIE", 540, 1500, 90, t, T["gebaut"] - 0.2, "#fff")
    over += pop_text("ZU VERWANDELN", 540, 1610, 90, t, T["gebaut"] - 0.05, "#ff2a3d", glow=True)
    return s, (400 - 30 * u, 800, 1.7 - 0.12 * u), over


def shot_title(t, t0, t1):
    u = t - t0
    s = greek_bg(t)
    s += bull_at(bull(t, heat=0.0, uid="b2"), 540, 980, 1.2)
    over = pop_text("DER EHERNE STIER", 540, 1500, 128, t, T["eherne"] - 0.1, "#ff2a3d", "Pirata One", glow=True)
    return s, (540, 820, 1.0 + 0.04 * u), over


def shot_sicily(t, t0, t1):
    u = t - t0
    s = greek_bg(t)
    over = pop_text("SIZILIEN", 540, 1250, 130, t, T["sizilien"], "#fff", dur=T["sechstes"] - T["sizilien"] - 0.1)
    over += pop_text("6. JH. V. CHR.", 540, 1250, 120, t, T["sechstes"], "#ff2a3d", glow=True)
    return s, (lerp(300, 620, ease(u / (t1 - t0))), 430, 1.15), over


def shot_tyrant(t, t0, t1):
    u = t - t0
    s = greek_bg(t, moon=False) + throne(540, 1000)
    s += tyrant(t, 540, 1000, 1, "grin" if t > T["hinrichtung"] else "stern", (t - T["hinrichtung"]) / 0.4)
    for i, x in enumerate((250, 830)):
        G = stand(x, 1020, 1 if i == 0 else -1)
        G["elbow"] = (x + (30 if i == 0 else -30), 800); G["hand"] = (x + (40 if i == 0 else -40), 720)
        s += character(G, 1 if i == 0 else -1, "exec", "stern", hat="cap", t=t)
        s += '<line x1="%s" y1="560" x2="%s" y2="1020" stroke="#8a6a50" stroke-width="7"></line><path d="M %s 560 l -12 -40 l 24 0 Z" fill="#c0c0c8"></path>' % (
            x + (40 if i == 0 else -40), x + (40 if i == 0 else -40), x + (40 if i == 0 else -40))
    over = pop_text("PHALARIS", 540, 1380, 140, t, T["phalaris"], "#ff2a3d", "Pirata One", glow=True, dur=T["hinrichtung"] - T["phalaris"] - 0.1)
    over += stamp("TYRANN", t, T["tyrann"], "#fff", 1560, 90, 400, -5) if t < T["phalaris"] else ""
    over += pop_text("EINE HINRICHTUNG,", 540, 1380, 90, t, T["hinrichtung"], "#fff")
    over += pop_text("DIE MAN NIE VERGISST", 540, 1490, 90, t, T["vergisst"] - 0.4, "#ff2a3d", glow=True)
    cam = (540, 700, 1.35 + 0.05 * u) if t < T["hinrichtung"] else (560, 640, 1.9)
    return s, cam, over


def shot_workshop(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#bg)"></rect>'
    s += '<rect x="-1500" y="1200" width="4080" height="2000" fill="url(#xStone)" opacity="0.6"></rect>'
    s += bull_at(bull(t, heat=0.05, uid="b3"), 620, 900, 1.0)
    P = stand(160, 1200, 1)
    sw = 0.5 + 0.5 * math.sin(t * 9)
    P["elbow"] = (220, 900 - 40 * sw); P["hand"] = (290, lerp(820, 960, sw))
    s += character(P, 1, "crowd", "grin", hat="cap", t=t)
    hx, hy = P["hand"]
    s += '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#6a4a30" stroke-width="10" stroke-linecap="round"></line>' % (f(hx - 10), f(hy + 10), f(hx + 40), f(hy - 50))
    s += '<rect x="%s" y="%s" width="50" height="30" rx="4" fill="#5a5a64" transform="rotate(-40 %s %s)"></rect>' % (f(hx + 20), f(hy - 70), f(hx + 45), f(hy - 55))
    if sw > 0.8:
        s += sparks(t, 330, 900, 0, 16, 4)
    over = pop_text("PERILAOS", 540, 1500, 120, t, T["perilaos"], "#fff", glow=True, dur=T["stier3"] - T["perilaos"] + 0.4)
    over += pop_text("BRONZE", 540, 1500, 140, t, T["bronze"] - 0.05, "#e8a050", glow=True)
    return s, (440, 860, 1.15 + 0.05 * u), over


def shot_hollow(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#bg)"></rect>'
    x_ = ease(clamp((t - T["innen"] + 0.1) / 0.5))
    door = 0.0
    s += bull_at(bull(t, heat=0.05, xray=x_, uid="b4"), 560, 900, 1.25)
    # highlight the door outline
    if t >= T["tuer"] - 0.2:
        k = clamp((t - T["tuer"] + 0.2) / 0.3)
        s += '<rect x="%s" y="%s" width="%s" height="%s" rx="18" fill="none" stroke="#ff2a3d" stroke-width="8" opacity="%s" filter="url(#glow)"></rect>' % (
            f(560 - 60 * 1.25 - 8), f(900 - 70 * 1.25 - 8), f(125 * 1.25 + 16), f(120 * 1.25 + 16), f(k * (0.6 + 0.4 * math.sin(t * 10))))
    over = pop_text("INNEN HOHL", 540, 1500, 120, t, T["innen"], "#fff", dur=T["tuer"] - T["innen"] - 0.5)
    over += pop_text("EINE TÜR", 540, 1500, 120, t, T["tuer"] - 0.3, "#ff2a3d", glow=True)
    cam = (560, 880, 1.35) if t < T["tuer"] - 0.4 else (560, 880, 2.2)
    return s, cam, over


def shot_inside(t, t0, t1):
    """they open the door and push you in; door slams at 'ab'."""
    s = greek_bg(t, moon=False)
    op = ease(clamp((t - T["sie_oeffnen"]) / 0.5))
    shut = ease(clamp((t - T["ab"] + 0.15) / 0.15))
    door = op * (1 - shut)
    push = ease(clamp((t - T["stossen"]) / 0.9))
    inside = None
    b = bull(t, heat=0.05, door=door, uid="b5", xray=0.0)
    s += bull_at(b, 560, 900, 1.25)
    # victim + guards (world coords; door centre ~ (563, 888))
    if push < 1:
        vx = lerp(820, 600, push); vy = lerp(1270, 1000, push)
        V = stand(vx, vy, -1)
        V["elbow"] = (vx - 50, vy - 300); V["hand"] = (vx - 90, vy - 380)
        sc = lerp(1.0, 0.45, push)
        s += '<g transform="translate(%s %s) scale(%s) translate(%s %s)">%s</g>' % (f(vx), f(vy), f(sc), f(-vx), f(-vy), character(V, -1, "victim", "scream", t=t))
    for i, gx in enumerate((900, 1000)):
        G = stand(gx - 100 * push, 1280, -1)
        G["elbow"] = (gx - 100 * push - 60, 1000); G["hand"] = (gx - 100 * push - 130, 980)
        s += character(G, -1, "exec", "stern", hat="hood" if i == 0 else "cap", t=t)
    over = ""
    if t >= T["ab"] - 0.05:
        over = stamp("VERRIEGELT", t, T["ab"] - 0.05, "#ff2a3d", 1500, 110, 620, -6)
    cam = (640, 950, 1.25) if t < T["ab"] - 0.2 else (560, 880, 2.0)
    return s, cam, over


def shot_fire(t, t0, t1):
    u = t - t0
    fire = ease(clamp((t - T["feuer"] + 0.3) / 0.8))
    heat = 0.0
    for key, val in (("warm", 0.33), ("heiss", 0.66), ("gluehend", 1.0)):
        heat = max(heat, val * ease(clamp((t - T[key] + 0.1) / 0.4)))
    s = greek_bg(t, moon=False, fireglow=fire)
    s += bull_at(bull(t, heat=heat, fire=fire, smoke=heat, uid="b6"), 560, 900, 1.25)
    # thermometer
    over = ('<g transform="translate(930 1050)"><rect x="-22" y="-300" width="44" height="320" rx="22" fill="#000" stroke="#fff" stroke-width="4" opacity="0.8"></rect>'
            '<rect x="-12" y="%s" width="24" height="%s" rx="12" fill="%s"></rect><circle cx="0" cy="30" r="34" fill="%s" stroke="#fff" stroke-width="4"></circle></g>') % (
        f(10 - 300 * heat), f(300 * heat + 5), heat_col(heat), heat_col(max(heat, 0.2)))
    over += pop_text("FEUER", 540, 1520, 130, t, T["feuer"], "#ff7a1a", glow=True, dur=T["warm"] - T["feuer"] - 0.1)
    over += pop_text("WARM", 540, 1520, 130, t, T["warm"], "#e8a050", dur=T["heiss"] - T["warm"] - 0.05)
    over += pop_text("HEISS", 540, 1520, 140, t, T["heiss"], "#ff7a1a", glow=True, dur=T["gluehend"] - T["heiss"] - 0.05)
    over += pop_text("GLÜHEND!", 540, 1520, 160, t, T["gluehend"], "#ff2a3d", glow=True)
    cam = (520, 980, 1.25 + 0.05 * u) if t < T["gluehend"] else (520, 900, 1.6)
    return s, cam, over


def shot_pound(t, t0, t1):
    """inside the belly: red-hot walls, x-ray victim screaming and pounding."""
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#2a0604"></rect>'
    s += '<ellipse cx="540" cy="880" rx="560" ry="420" fill="#ff3a10" opacity="0.35" filter="url(#xBlur14)"></ellipse>'
    s += '<path d="M -200 1250 Q 540 1420 1280 1250 L 1280 1800 L -200 1800 Z" fill="#ff5a1a" opacity="0.5"></path>'
    s += '<path d="M -200 450 Q 540 250 1280 450" stroke="#ffb060" stroke-width="10" fill="none" opacity="0.6"></path>'
    for i in range(6):
        s += '<circle cx="%s" cy="%s" r="6" fill="#ffd27a" opacity="0.6"></circle>' % (f(60 + i * 190), f(400 - 30 * math.sin(i)))
    P = kneel(540, 1240, -1) if "kneel" in globals() else stand(540, 1240, -1)
    ph = math.sin(t * 14)
    P["elbow"] = (420, 1010); P["hand"] = (330 + 20 * ph, 930)
    P["elbow2"] = (470, 1040); P["hand2"] = (350 - 20 * ph, 1000)
    s += character(P, -1, "victim", "scream", t=t)
    # impact marks where fists hit
    if ph > 0.8:
        s += impact_star(320, 930, 1.0, 50) if "impact_star" in globals() else ""
    over = pop_text("DU HÄMMERST", 540, 1560, 110, t, T["haemmerst"] - 0.1, "#fff", glow=True)
    return s, (480 + 10 * math.sin(t * 30), 1020, 1.9), over


def shot_pipes(t, t0, t1):
    u = t - t0
    w = ease(clamp((t - T["verwandeln"]) / 0.4))
    s = greek_bg(t, moon=False, fireglow=1.0)
    b = bull(t, heat=0.9, xray=0.85, pipes=ease(clamp((t - T["roehren"] + 0.2) / 0.4)), wave=w, smoke=0.5,
             inside=inner_victim(t), fire=1.0, uid="b7")
    s += bull_at(b, 560, 900, 1.25)
    over = pop_text("RÖHREN", 540, 1520, 130, t, T["roehren"] - 0.1, "#ffcc66", glow=True, dur=T["verwandeln"] - T["roehren"] + 0.05)
    over += pop_text("SCHREI ➜ BRÜLLEN", 540, 1520, 110, t, T["schrei"] - 0.1, "#ff2a3d", glow=True)
    cam = (330, 820, 1.5) if t < T["bruellen"] else (260 - 20 * (t - T["bruellen"]), 820, 1.7)
    return s, cam, over


def shot_audience(t, t0, t1):
    u = t - t0
    s = greek_bg(t, moon=False, fireglow=0.8)
    s += bull_at(bull(t, heat=0.9, fire=1.0, smoke=0.8, wave=0.8, uid="b8"), 900, 700, 0.6)
    s += throne(300, 1150) + tyrant(t, 300, 1150, 1, "grin", 0.6)
    for i, x in enumerate((-40, 560, 720)):
        P = stand(x, 1320, 1 if x < 300 else -1)
        bob = 4 * math.sin(t * 8 + i)
        P = shift_pose(P, 0, bob)
        P["elbow"] = (x + 40, 1060); P["hand"] = (x + 70, 990)
        s += character(P, 1, "crowd" if i != 1 else "woman", "grin", hat="cap" if i != 1 else "coif", t=t)
        hx, hy = P["hand"]
        s += '<path d="M %s %s l 30 0 l -6 40 l -18 0 Z" fill="#e8b060"></path>' % (f(hx - 15), f(hy - 30))  # cup
    for i in range(5):
        k = (t * 0.7 + i * 0.2) % 1
        s += note(560 + i * 80 - k * 200, 600 - k * 300, 1.0, "#ff2a3d" if i % 2 else "#ffcc66").replace('<g ', '<g opacity="%s" ' % f(1 - k), 1)
    over = pop_text("WIE MUSIK", 540, 1560, 130, t, T["musik"] - 0.05, "#ff2a3d", "Pirata One", glow=True)
    return s, (520, 900, 1.05 + 0.05 * u), over


def shot_inventor(t, t0, t1):
    u = t - t0
    s = greek_bg(t, moon=False)
    push = ease(clamp((t - T["ersten"] + 0.2) / 0.9))
    s += bull_at(bull(t, heat=0.05, door=1.0 - ease(clamp((t - T["ersten"] + 0.3) / 0.2)), uid="b9"), 560, 900, 1.25)
    vx = lerp(820, 620, push); vy = lerp(1270, 1000, push)
    V = stand(vx, vy, -1)
    V["elbow"] = (vx + 50, vy - 300); V["hand"] = (vx + 100, vy - 370)
    sc = lerp(1.0, 0.5, push)
    if push < 0.98:
        s += '<g transform="translate(%s %s) scale(%s) translate(%s %s)">%s</g>' % (
            f(vx), f(vy), f(sc), f(-vx), f(-vy), character(V, -1, "crowd", "fear", hat="cap", t=t))
    s += tyrant(t, 180, 1290, 1, "grin", (t - T["phalaris2"]) / 0.4)
    over = pop_text("DER ERFINDER?", 540, 1560, 110, t, T["erfinder"] - 0.1, "#fff", dur=T["ersten"] - T["erfinder"])
    over += pop_text("ALS ERSTER", 540, 1560, 140, t, T["ersten"] - 0.05, "#ff2a3d", "Pirata One", glow=True)
    cam = (520, 900, 1.15) if t < T["ersten"] else (620, 960, 1.5 + 0.1 * (t - T["ersten"]))
    return s, cam, over


def shot_loop(t, t0, t1):
    """ends on the same picture as the hook -> seamless loop."""
    s = hook_frame(t)
    k = ease(clamp((t - t0) / (t1 - t0)))
    over = pop_text("FOLGE FÜR TEIL 6", 540, 1700, 64, t, T["denn"] + 0.3, "#fff")
    return s, (lerp(520, 440, k), lerp(880, 840, k), lerp(1.4, 1.9, k)), over


SHOTS = [
    (0.0, shot_hook), (T["und_genau"] - 0.1, shot_built), (T["das_ist"] - 0.1, shot_title), (T["sizilien"] - 0.1, shot_sicily),
    (T["tyrann"] - 0.25, shot_tyrant), (T["also"] - 0.1, shot_workshop), (T["innen"] - 0.15, shot_hollow),
    (T["sie_oeffnen"] - 0.1, shot_inside), (T["darunter"] - 0.1, shot_fire), (T["du_schreist"] - 0.1, shot_pound),
    (T["doch"] - 0.1, shot_pipes), (T["zuschauer"] - 0.1, shot_audience), (T["erfinder"] - 0.4, shot_inventor),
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
