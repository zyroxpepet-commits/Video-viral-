"""Dunkle Chronik Nr. 04 - Die Wasserprobe. Writes one SVG per frame (JSON lines)."""
import os
os.environ.setdefault('DC_STYLE', 'xray')
import json, math, sys, random
from lib import *
from xr2 import *

FPS = 30
W, H = 1080, 1920
WORDS = json.load(open(sys.argv[1]))
DUR = round(WORDS[-1]["e"] + 1.6, 2)
OUT = sys.argv[2]
BADGE = "FOLTER NR. 04"


def norm_w(s):
    return s.strip(",.!?:").lower()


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
    ("ertrinkst", "ertrinkst", 1), ("unschuldig", "unschuldig", 1), ("wenn2", "Wenn", 2), ("ueberlebst", "überlebst", 1), ("hexe", "Hexe", 1),
    ("das_ist", "Das", 1), ("wasserprobe", "Wasserprobe", 1), ("deutschland", "Deutschland", 1), ("jahrhundert", "Jahrhundert", 1),
    ("nachbarin", "Nachbarin", 1), ("beschuldigt", "beschuldigt", 1), ("hexerei", "Hexerei", 1), ("sie_fesseln", "Sie", 1), ("kreuz", "Kreuz", 1),
    ("rechter", "Rechter", 1), ("zeh1", "Zeh", 1), ("linker", "Linker", 1), ("zeh2", "Zeh", 2), ("dann1", "Dann", 1), ("werfen", "werfen", 1),
    ("fluss", "Fluss", 1), ("wasser", "Wasser", 1), ("rein", "rein", 1), ("es_nimmt", "Es", 1), ("unschuldige", "Unschuldige", 1),
    ("gehst", "Gehst", 1), ("unter", "unter", 1), ("ziehen", "ziehen", 1), ("rechtzeitig", "rechtzeitig", 1), ("vielleicht2", "Vielleicht", 2),
    ("nicht", "nicht", 1), ("treibst", "Treibst", 1), ("oben", "oben", 1), ("schuldig", "schuldig", 1), ("dann2", "Dann", 2),
    ("folter", "Folter", 1), ("scheiterhaufen", "Scheiterhaufen", 1), ("du_konntest", "Du", 8), ("verlieren", "verlieren", 1),
    ("folge", "Folge", 1), ("naechstes", "Nächstes", 1), ("stiefel", "Stiefel", 1)]:
    T[key] = wt(word, nth)

IMPACTS = [(0.02, 0.9), (T["hexe"], 0.6), (T["wasserprobe"], 0.5), (T["hexerei"], 0.5), (T["fluss"], 1.0),
           (T["vielleicht2"] + 0.4, 0.4), (T["schuldig"], 0.6), (T["scheiterhaufen"], 0.6), (T["verlieren"], 0.5), (T["naechstes"], 0.5)]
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
        end_punct = w["w"][-1] in ",.?!:"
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
                bare = w["w"].strip(",.?!:").lower()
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

# ================= Wasserprobe shots (style v3) =================
KEY = {w.lower() for w in ["ertrinkst", "unschuldig", "überlebst", "Hexe", "Wasserprobe", "Deutschland", "Jahrhundert", "Nachbarin",
                           "Hexerei", "Kreuz", "Daumen", "Zeh", "Fluss", "rein", "Unschuldige", "unter", "rechtzeitig", "nicht",
                           "oben", "schuldig", "Folter", "Scheiterhaufen", "verlieren", "Dunkle", "Chronik", "Stiefel"]}
CHUNKS = make_chunks()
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


def woman(P, face=1, expr="fear", t=0.0, tied=False, kind="victim", dress=None):
    if dress is None:
        dress = not tied and kind == "victim"
    o = character(P, face, kind, expr, hat="longhair" if kind == "victim" else "coif", t=t, dress=dress)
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


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    """cold open: head bursts out of the water screaming, gets pulled back under."""
    up = (0.75 + 0.25 * ease(clamp(t / 0.15))) * (1 - ease(clamp((t - 0.8) / 0.3)))
    s = river(t)
    P = stand(560, 1200 - 260 * up, -1)
    P["elbow"] = (510, 840 - 200 * up); P["hand"] = (470, 760 - 220 * up)
    P["elbow2"] = (620, 850 - 200 * up); P["hand2"] = (650, 770 - 220 * up)
    s += woman(P, -1, "scream", t)
    s += water_cover(WL + 80, t, 0.8)
    s += splash(t, 560, WL + 80, 0.8)
    hx, hy = P["head"]
    over = '<rect width="1080" height="1920" fill="#ff0030" opacity="%s"></rect>' % f(0.08 * (0.5 + 0.5 * math.sin(t * 22)))
    over += pop_text("UNSCHULDIG =", 540, 1520, 110, t, -0.3, "#fff")
    over += pop_text("TOT", 540, 1680, 190, t, -0.3, "#ff2a3d", "Pirata One", glow=True)
    return s, (hx, hy + 40, 5.2 - 0.8 * ease(clamp(t / 1.0))), over


def shot_sink(t, t0, t1):
    u = t - t0
    s = underwater(t, 0.2 + 0.1 * u)
    P = bound(540, 520 + 60 * u, 1)
    body = woman(P, 1, "scream" if u < 0.8 else "fear", t, tied=True)
    s += rot(body, 540, 520 + 60 * u, -20 + 8 * u)
    hx, hy = P["head"]
    s += bubbles(t, hx + 20, hy, 14, 2, 30, 220)
    over = pop_text("UNSCHULDIG", 540, 1300, 120, t, T["unschuldig"], "#fff", glow=True)
    return s, (560, 520 + 50 * u, 1.9), over


def floating_body(t, x, y, a=-78, expr="tired", face=1):
    P = bound(x, y, face)
    return rot(woman(P, face, expr, t, tied=True), x, y, a)


def shot_float(t, t0, t1):
    u = t - t0
    s = river(t) + bank(-700, 120)
    s += floating_body(t, 600, WL + 40 + 4 * math.sin(t * 2), -80, "fear")
    s += water_cover(WL + 48, t, 0.7) + ripples(t, 620, WL + 48, t0, 2)
    s += crowd_bank(t, [-120, 0], WL + 330, 1.0, torches=True, point=t >= T["hexe"] - 0.2, shout=t >= T["hexe"])
    over = ""
    if t >= T["hexe"]:
        k = clamp((t - T["hexe"]) / 0.18)
        over = ('<g transform="translate(540 1280) rotate(-8) scale(%s)" opacity="%s"><rect x="-250" y="-110" width="500" height="170" rx="10" fill="none" stroke="#ff2a3d" stroke-width="12"></rect>'
                '<text x="0" y="30" font-family="Pirata One" font-size="170" text-anchor="middle" fill="#ff2a3d">Hexe</text></g>') % (f(2.2 - 1.2 * k), f(k))
    return s, (420 + 40 * u, WL - 10, 1.35), over


def shot_title(t, t0, t1):
    u = t - t0
    s = river(t) + jetty() + bank(-900, -260)
    s += crowd_bank(t, [-520, -400, -280, -160, -40], WL + 30, 0.8, torches=True)
    over = pop_text("DIE WASSERPROBE", 540, 1300, 140, t, T["wasserprobe"], "#ff2a3d", "Pirata One", glow=True)
    return s, (360 + 60 * u, WL - 120, 1.0 + 0.05 * u), over


def shot_village(t, t0, t1):
    u = t - t0
    s = market(t) + '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#000" opacity="0.15"></rect>'
    over = pop_text("DEUTSCHLAND", 540, 1240, 120, t, T["deutschland"], "#fff", dur=T["jahrhundert"] - T["deutschland"] - 0.25)
    over += pop_text("16. JAHRHUNDERT", 540, 1240, 120, t, T["jahrhundert"] - 0.2, "#ff2a3d", glow=True)
    return s, (lerp(380, 640, ease(u / (t1 - t0))), 480, 1.1), over


def shot_accuse(t, t0, t1):
    u = t - t0
    s = market(t)
    V = stand(700, 1000, -1)
    s += woman(V, -1, "fear", t)
    N_ = stand(330, 1000, 1)
    k = ease(clamp((t - T["nachbarin"] - 0.2) / 0.35))
    N_["elbow"] = (lerp(350, 400, k), lerp(730, 640, k)); N_["hand"] = (lerp(360, 470, k), lerp(800, 630, k))
    s += character(N_, 1, "woman", "stern", hat="coif", t=t)
    over = ""
    if t >= T["hexerei"]:
        kk = clamp((t - T["hexerei"]) / 0.18)
        over = ('<g transform="translate(540 1300) rotate(-6) scale(%s)" opacity="%s"><rect x="-300" y="-100" width="600" height="160" rx="10" fill="none" stroke="#ff2a3d" stroke-width="12"></rect>'
                '<text x="0" y="30" font-family="Anton" font-size="130" text-anchor="middle" fill="#ff2a3d">HEXEREI</text></g>') % (f(2.2 - 1.2 * kk), f(kk))
    return s, (520, 700, 1.35 + 0.05 * u), over


def shot_bind(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#bg)"></rect>' + jetty(-600, 1400, 760)
    P = bound(480, 730, 1)
    s += woman(P, 1, "fear" if t < T["rechter"] else "pain", t, dress=False)
    k1 = ease(clamp((t - T["rechter"]) / 0.9)); k2 = ease(clamp((t - T["linker"]) / 0.9))
    s += ropes(P, 1, k1, k2)
    if k1 > 0.95 and k2 > 0.95:
        mx, my = (P["hand"][0] + P["ankle"][0]) / 2 + 6, (P["hand"][1] + P["ankle"][1]) / 2 + 6
        s += '<path d="M%s %s l 24 24 M%s %s l -24 24" stroke="#ff2d55" stroke-width="5" filter="url(#glow)"></path>' % (f(mx - 12), f(my - 12), f(mx + 12), f(my - 12))
    # executioner hands tying
    E = stand(680, 900, -1)
    E["elbow"] = (640, 700); E["hand"] = (lerp(600, 590, k1), lerp(760, 748, k1) + 6 * math.sin(t * 9))
    s += character(E, -1, "exec", "stern", t=t)
    cam = (470, 650, 2.0) if t < T["rechter"] else (560, 690, 2.6)
    over = pop_text("ÜBER KREUZ", 540, 1300, 120, t, T["kreuz"], "#ff2a3d", glow=True, dur=T["rechter"] - T["kreuz"])
    over += pop_text("DAUMEN ➜ ZEH", 540, 1330, 96, t, T["zeh1"], "#fff", dur=1.2)
    return s, cam, over


def shot_throw(t, t0, t1):
    s = river(t) + jetty() + bank(-900, -260)
    th = T["fluss"] - 0.55
    if t < th:
        sw = math.sin((t - t0) * 7) * 0.5
        P = bound(400, WL - 30, 1)
        s += rot(woman(P, 1, "scream", t, tied=True), 400, WL - 30, -30 * sw)
        for i, x in enumerate((290, 520)):
            E = stand(x, WL + 30, 1 if i == 0 else -1)
            E["hand"] = (400 + (-40 if i == 0 else 40), WL - 60); E["elbow"] = (x + (50 if i == 0 else -50), WL - 140)
            s += character(E, 1 if i == 0 else -1, "exec" if i == 0 else "crowd", "stern", hat="gugel", t=t)
        cam = (420, WL - 120, 1.6)
    else:
        k = clamp((t - th) / 0.55)
        x = lerp(420, 700, k); y = WL - 60 - 260 * 4 * k * (1 - k) + 80 * k
        P = bound(x, y, 1)
        if t < T["fluss"]:
            s += rot(woman(P, 1, "scream", t, tied=True), x, y, -40 + 160 * k)
        for i, ex in enumerate((290, 520)):
            s += character(stand(ex, WL + 30, 1), 1, "exec" if i == 0 else "crowd", "stern", hat="gugel", t=t)
        s += splash(t, 720, WL + 90, T["fluss"]) + ripples(t, 720, WL + 90, T["fluss"], 3)
        s += bubbles(t, 720, WL + 120, 8, 4, 30, 60, T["fluss"], T["fluss"] + 2)
        cam = (600, WL - 40, 1.4)
    return s, cam, ""


def shot_pure(t, t0, t1):
    u = t - t0
    s = river(t) + ripples(t, 720, WL + 90, t0 - 0.5, 3)
    over = pop_text("REIN", 540, 1240, 150, t, T["rein"], "#9fdcff", "Pirata One", glow=True, dur=T["es_nimmt"] - T["rein"])
    over += pop_text("NUR UNSCHULDIGE", 540, 1260, 110, t, T["unschuldige"], "#fff", glow=True)
    return s, (760, WL + 40 - 30 * u, 1.3 + 0.06 * u), over


def shot_under(t, t0, t1):
    u = t - t0
    slack = clamp((t - T["vielleicht2"] - 0.3) / 0.6)
    pull = clamp((t - T["ziehen"]) / 1.4) * (1 - slack)
    y = 540 + 200 * u * (1 - pull) - 120 * pull * (1 - slack)
    s = underwater(t, 0.3 + 0.05 * u)
    P = bound(540, y, 1)
    alive = t < T["vielleicht2"] + 0.4
    body = woman(P, 1, "scream" if alive and int(t * 2) % 2 == 0 else ("fear" if alive else "tired"), t, tied=True)
    s += rot(body, 540, y, -15 + 10 * math.sin(t * 0.8))
    # rope from the surface tied around the waist
    wx, wy = P["hip"]
    s += '<path d="M%s %s Q %s %s %s -200" stroke="#c8a060" stroke-width="5" fill="none"></path>' % (f(wx), f(wy - 30), f(wx + 80 * slack + 20), f((wy - 200) / 2), f(wx + 160 * slack))
    hx, hy = P["head"]
    if alive:
        s += bubbles(t, hx + 30, hy, 16, 6, 25, 240)
    else:
        s += bubbles(t, hx + 30, hy, 3, 6, 10, 120, T["vielleicht2"], T["vielleicht2"] + 1.0)
    over = ""
    if T["rechtzeitig"] - 0.1 <= t < T["vielleicht2"] + 0.2:
        sec = int((t - T["rechtzeitig"] + 0.1) * 8) + 30
        over = ('<g transform="translate(540 1520)"><rect x="-200" y="-62" width="400" height="92" rx="12" fill="#000" opacity="0.6" stroke="#9fdcff" stroke-width="4"></rect>'
                '<text x="0" y="12" font-family="Anton" font-size="64" text-anchor="middle" fill="#9fdcff">0:%02d</text></g>') % min(59, sec)
    if t >= T["nicht"]:
        over += '<rect width="1080" height="1920" fill="#000" opacity="%s"></rect>' % f(0.5 * clamp((t - T["nicht"]) / 0.5))
    return s, (560, y - 40, 2.2 + 0.1 * u), over


def shot_float2(t, t0, t1):
    u = t - t0
    fire = clamp((t - T["scheiterhaufen"] + 0.2) / 0.5)
    s = river(t, fire=fire) + bank(-700, 120)
    s += floating_body(t, 600, WL + 40 + 4 * math.sin(t * 2), -80, "fear")
    s += water_cover(WL + 48, t, 0.7)
    s += crowd_bank(t, [-120, 0], WL + 330, 1.0, torches=True, point=True, shout=True)
    over = ""
    if t >= T["schuldig"]:
        k = clamp((t - T["schuldig"]) / 0.18)
        over = ('<g transform="translate(540 1280) rotate(-8) scale(%s)" opacity="%s"><rect x="-300" y="-100" width="600" height="160" rx="10" fill="none" stroke="#ff2a3d" stroke-width="12"></rect>'
                '<text x="0" y="30" font-family="Anton" font-size="130" text-anchor="middle" fill="#ff2a3d">SCHULDIG</text></g>') % (f(2.2 - 1.2 * k), f(k))
    if t >= T["folter"] - 0.1:
        over = ""
    return s, (440 + 30 * u, WL - 10, 1.35), over


def shot_pyre(t, t0, t1):
    u = t - t0
    s = market(t) + '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#000" opacity="0.35"></rect>'
    s += pyre(540, 980, t, ease(clamp(u / 0.6)))
    s += crowd_bank(t, [60, 900], 1250, 1.3, torches=True)
    over = pop_text("FOLTER", 540, 1300, 120, t, T["folter"], "#fff", dur=T["scheiterhaufen"] - T["folter"])
    over += pop_text("SCHEITERHAUFEN", 540, 1320, 120, t, T["scheiterhaufen"], "#ff7a1a", glow=True)
    return s, (540, 720, 1.25 + 0.06 * u), over


def shot_lose(t, t0, t1):
    u = t - t0
    left = underwater(t, 0.6) + rot(woman(bound(540, 700, 1), 1, "tired", t, tied=True), 540, 700, -40)
    right = river(t, fire=0.6) + floating_body(t, 540, WL + 40, -80, "fear") + water_cover(WL + 48, t, 0.7)
    o = ('<clipPath id="cL"><rect x="-2000" y="-2000" width="2540" height="5000"></rect></clipPath>'
         '<clipPath id="cR"><rect x="540" y="-2000" width="2540" height="5000"></rect></clipPath>')
    o += '<g clip-path="url(#cL)"><g transform="translate(-270 -30)">%s</g></g>' % left
    o += '<g clip-path="url(#cR)"><g transform="translate(270 40)">%s</g></g>' % right
    o += '<line x1="540" y1="-2000" x2="540" y2="3000" stroke="#ff2d55" stroke-width="6" filter="url(#glow)"></line>'
    over = pop_text("UNTER = TOT", 290, 1250, 70, t, t0, "#9fdcff") + pop_text("OBEN = HEXE", 800, 1250, 70, t, t0 + 0.25, "#ff2a3d")
    over += pop_text("VERLOREN", 540, 1420, 150, t, T["verlieren"], "#ff2a3d", "Pirata One", glow=True)
    return o, (540, 640, 1.12 + 0.04 * u), over


def shot_end(t, t0, t1):
    u = t - t0
    s = river(t) + '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#000" opacity="0.5"></rect>' + ripples(t, 540, WL + 120, t0, 3)
    over = '<g filter="url(#glowBig)">' + txt("Dunkle", 540, 820, 190, "#ff2a3d", "Pirata One", stroke=14) + txt("Chronik", 540, 1000, 190, "#ff2a3d", "Pirata One", stroke=14) + "</g>"
    if t >= T["naechstes"]:
        k = back_out(clamp((t - T["naechstes"]) / 0.3))
        over += ('<g transform="translate(540 1180) scale(%s)"><rect x="-360" y="-56" width="720" height="88" rx="10" fill="#000" stroke="#ff2a3d" stroke-width="4"></rect>'
                 '<text x="0" y="12" font-family="Anton" font-size="52" text-anchor="middle" fill="#fff">TEIL 5: <tspan fill="#ff2a3d">DER SPANISCHE STIEFEL</tspan></text></g>') % f(max(0.01, k))
    return s, (540, 500, 1.0 + 0.03 * u), over


SHOTS = [
    (0.0, shot_hook), (T["ertrinkst"] - 0.1, shot_sink), (T["wenn2"] - 0.1, shot_float), (T["das_ist"] - 0.1, shot_title),
    (T["deutschland"] - 0.1, shot_village), (T["nachbarin"] - 0.3, shot_accuse), (T["sie_fesseln"] - 0.1, shot_bind),
    (T["dann1"] - 0.1, shot_throw), (T["wasser"] - 0.1, shot_pure), (T["gehst"] - 0.1, shot_under),
    (T["treibst"] - 0.1, shot_float2), (T["folter"] - 0.15, shot_pyre), (T["du_konntest"] - 0.1, shot_lose),
    (T["folge"] - 0.1, shot_end),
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
