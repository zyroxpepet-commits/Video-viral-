"""Dunkle Chronik Nr. 12 - Eiserne Jungfrau. Writes one SVG per frame (JSON lines)."""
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
    ("eiserne0", "eiserne", 1.3), ("frau0", "Frau", 1.86), ("voller", "VOLLER", 2.42), ("stacheln0", "STACHELN", 2.9),
    ("wie", "Wie", 3.7), ("jungfrau0", "Jungfrau", 5.94), ("nuernberg", "Nürnberg", 7.22), ("legende", "Legende", 8.95),
    ("du_wirst", "Du", 9.59), ("sarg", "Sarg", 10.38), ("eisen", "Eisen", 10.95), ("gestellt", "gestellt", 11.35), ("er_sieht", "Er", 11.82), ("frau1", "Frau", 12.79),
    ("innen", "Innen", 13.27), ("eisenstacheln", "Eisenstacheln", 14.3), ("tuer0", "Tür", 15.59), ("ruecken", "Rücken", 16.3), ("augen", "Augen", 17.53),
    ("dann", "Dann", 18.01), ("schliessen", "schließen", 18.25), ("langsam0", "langsam", 19.53), ("ganz", "Ganz", 20.25), ("langsam1", "langsam", 20.57),
    ("die_spitzen", "Die", 21.13), ("naeher", "näher", 22.17), ("du_kannst", "Du", 23.05), ("ausweichen", "ausweichen", 23.77),
    ("die_stacheln", "Die", 24.57), ("gesetzt", "gesetzt", 25.61), ("sofort", "sofort", 26.89), ("toeten", "töten", 27.29),
    ("du_stehst", "Du", 27.68), ("dunkeln", "Dunkeln", 28.55), ("stunde", "Stunde", 29.52), ("zwei", "Zwei", 30.07), ("tage", "Tage", 30.39),
    ("und", "Und", 30.95), ("schlimmste", "Schlimmste", 31.27), ("historiker", "Historiker", 32.0), ("berühmte", "berühmte", 33.67), ("jahr", "1800", 35.76),
    ("zusammengebaut", "zusammengebaut", 36.63), ("vielleicht", "Vielleicht", 37.52), ("nie", "nie", 38.31), ("benutzt", "benutzt", 38.95),
    ("aber", "Aber", 39.52), ("gebaut", "gebaut", 40.55), ("wussten", "wussten", 41.35), ("anfuehlt", "anfühlt", 42.63), ("wenn", "wenn", 43.2), ("einsperren", "einsperren", 43.67)]:
    T[key] = wn(word, ap)

IMPACTS = [(0.02, 0.6), (T["stacheln0"], 0.8), (T["eisen"], 0.4), (T["frau1"], 0.4), (T["tuer0"], 0.3), (T["ruecken"], 0.3), (T["augen"], 0.5),
           (T["naeher"], 0.5), (T["ausweichen"], 0.5), (T["toeten"], 0.4), (T["jahr"], 0.6), (T["benutzt"], 0.4)]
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



# ================= Eiserne Jungfrau shots — x-ray style =================
KEY = {w.lower() for w in ["eiserne", "Frau", "STACHELN", "Eisernen", "Jungfrau", "Nürnberg", "Legende", "Sarg", "Eisen", "Innen",
                           "Eisenstacheln", "Tür", "Rücken", "Augen", "langsam", "Spitzen", "näher", "ausweichen", "Stacheln",
                           "sofort", "töten", "Dunkeln", "Stunde", "Tage", "Schlimmste", "Historiker", "1800", "zusammengebaut",
                           "nie", "benutzt", "gebaut", "genau", "einsperren"]}
CHUNKS = make_chunks()

MX, MY = 540, 1500          # maiden centre-bottom
MW, MH = 330, 860           # body width / height (without head)
TOP = MY - MH
VS = 1.55                   # victim scale
DEFS12 = ('<defs><linearGradient id="mIron" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1a1c24"></stop><stop offset="0.5" stop-color="#4a4e5c"></stop>'
          '<stop offset="1" stop-color="#16181e"></stop></linearGradient>'
          '<linearGradient id="mIn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0a0b10"></stop><stop offset="0.5" stop-color="#1e2028"></stop><stop offset="1" stop-color="#0a0b10"></stop></linearGradient>'
          '<radialGradient id="mTorch" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ff7a2a" stop-opacity="0.45"></stop><stop offset="1" stop-color="#ff7a2a" stop-opacity="0"></stop></radialGradient>'
          '<linearGradient id="mNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050818"></stop><stop offset="1" stop-color="#1a2a5a"></stop></linearGradient></defs>')


def body_path(inset=0):
    """sarcophagus outline (shoulders, waist, hem) — front view."""
    w = MW / 2 - inset
    return ("M %s %s C %s %s %s %s %s %s L %s %s L %s %s L %s %s C %s %s %s %s %s %s Z" % (
        f(MX - w * 0.55), f(TOP + inset), f(MX - w * 0.9), f(TOP + 20 + inset), f(MX - w), f(TOP + 90), f(MX - w), f(TOP + 170),
        f(MX - w * 0.88), f(MY - inset), f(MX + w * 0.88), f(MY - inset), f(MX + w), f(TOP + 170),
        f(MX + w), f(TOP + 90), f(MX + w * 0.9), f(TOP + 20 + inset), f(MX + w * 0.55), f(TOP + inset)))


def spike_cone(x, y, r, glow=0.0, s=1.0, dirx=None, diry=0.55):
    """metal spike seen in 3/4 view: base ring + long pointed cone (no round dots)."""
    if dirx is None:
        dirx = 0.6 if x < MX else (-0.6 if x > MX else 0.25)
    L = r * 2.6 * s
    n = math.hypot(dirx, diry)
    ux, uy = dirx / n, diry / n
    px, py = -uy, ux
    bw = r * 0.62 * s
    tip = (x + ux * L, y + uy * L)
    o = '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#15161c" stroke="#5a5e6c" stroke-width="1.5"></ellipse>' % (f(x), f(y), f(bw * 1.15), f(bw * 0.8))
    o += '<path d="M%s %s L %s %s L %s %s Z" fill="#8a8e9c" stroke="#24262e" stroke-width="1.5" stroke-linejoin="round"></path>' % (
        f(x + px * bw), f(y + py * bw), f(tip[0]), f(tip[1]), f(x - px * bw), f(y - py * bw))
    o += '<path d="M%s %s L %s %s L %s %s Z" fill="#e4e8f2" opacity="0.85"></path>' % (
        f(x + px * bw * 0.7), f(y + py * bw * 0.7), f(tip[0]), f(tip[1]), f(x + px * bw * 0.1), f(y + py * bw * 0.1))
    if glow > 0:
        o += '<path d="M%s %s L %s %s" stroke="#ff6a7a" stroke-width="2.5" opacity="%s" stroke-linecap="round"></path>' % (
            f(x + ux * L * 0.65), f(y + uy * L * 0.65), f(tip[0]), f(tip[1]), f(glow))
    return o


def spike_side(x, y, ln, ang, glow=0.0):
    """spike in profile: triangle from (x,y) pointing at angle ang (deg)."""
    a = math.radians(ang); c, s_ = math.cos(a), math.sin(a)
    px, py = -s_, c
    tip = (x + c * ln, y + s_ * ln)
    o = '<path d="M%s %s L %s %s L %s %s Z" fill="#b8bcc8" stroke="#2a2c34" stroke-width="1.5"></path>' % (
        f(x + px * 7), f(y + py * 7), f(tip[0]), f(tip[1]), f(x - px * 7), f(y - py * 7))
    if glow > 0:
        o += '<path d="M%s %s L %s %s" stroke="#ff6a7a" stroke-width="2.5" opacity="%s"></path>' % (f(x + c * ln * 0.6), f(y + s_ * ln * 0.6), f(tip[0]), f(tip[1]), f(glow))
    return o


BACK_SPIKES = [(MX + dx, TOP + dy) for dy in (140, 260, 380, 520, 660, 780) for dx in (-95, 0, 95)]


def maiden_face(glow=0.0):
    hx, hy = MX, TOP - 70
    o = ['<ellipse cx="%s" cy="%s" rx="95" ry="105" fill="url(#mIron)" stroke="#ff2d55" stroke-width="3"></ellipse>' % (hx, hy)]
    o.append('<path d="M%s %s Q %s %s %s %s Q %s %s %s %s Z" fill="#20222a" stroke="#6a6e7c" stroke-width="3"></path>' % (
        hx - 110, hy + 10, hx - 100, hy - 140, hx, hy - 150, hx + 100, hy - 140, hx + 110, hy + 10))   # hood
    o.append('<ellipse cx="%s" cy="%s" rx="62" ry="78" fill="#5a5e6c"></ellipse>' % (hx, hy + 6))
    for ex in (-24, 24):
        o.append('<path d="M%s %s q 12 -8 24 0" stroke="#111" stroke-width="5" fill="none"></path>' % (hx + ex - 12, hy - 8))
        if glow > 0:
            o.append('<circle cx="%s" cy="%s" r="7" fill="#ff2a3d" opacity="%s" filter="url(#glow)"></circle>' % (hx + ex, hy - 6, f(glow)))
    o.append('<path d="M%s %s q 12 6 24 0" stroke="#111" stroke-width="4" fill="none"></path>' % (hx - 12, hy + 40))
    o.append('<path d="M%s %s l -6 24 l 12 0 Z" fill="#3a3e4a"></path>' % (hx, hy + 2))
    return "".join(o)


def door(side, k, glow=0.0, t=0.0):
    """side -1 left / 1 right. k = open amount 0 (closed) .. 1 (open ~110 deg)."""
    th = math.radians(150 * k)
    cw = math.cos(th)
    hinge = MX + side * MW / 2
    w = MW / 2 * abs(cw)
    o = []
    if cw >= 0:   # outer face covers the front
        x0 = hinge - side * w
        xs = sorted((x0, hinge))
        o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="url(#mIron)" stroke="#ff2d55" stroke-width="3"></rect>' % (f(xs[0]), f(TOP + 110), f(max(1, xs[1] - xs[0])), f(MH - 110)))
        for yy in (TOP + 240, TOP + 520, TOP + 760):
            o.append('<rect x="%s" y="%s" width="%s" height="16" fill="#2a2c34"></rect>' % (f(xs[0]), f(yy), f(max(1, xs[1] - xs[0]))))
            o.append('<circle cx="%s" cy="%s" r="6" fill="#8a8e9c"></circle>' % (f(hinge - side * 8), f(yy + 8)))
    else:         # inner face with spikes, hanging outside the hinge
        x0 = hinge + side * w
        xs = sorted((x0, hinge))
        o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="url(#mIn)" stroke="#ff2d55" stroke-width="3"></rect>' % (f(xs[0]), f(TOP + 110), f(max(1, xs[1] - xs[0])), f(MH - 110)))
        for row in range(6):
            yy = TOP + 190 + row * 120
            for col in range(2):
                u = (col + 0.5) / 2
                sx = hinge + side * w * u
                o.append(spike_cone(sx, yy, 23, glow, max(0.45, abs(cw)), dirx=-side * 0.9, diry=0.35))
    return "".join(o)


def maiden(t, k_open=1.0, glow=0.0, face_glow=0.0, inner="", xray=False, spikes_in=0.0):
    """inner: svg of the victim drawn inside (between back wall and doors)."""
    o = [DEFS12]
    o.append('<path d="%s" fill="url(#mIron)" stroke="#ff2d55" stroke-width="4"></path>' % body_path())
    o.append('<path d="%s" fill="url(#mIn)"></path>' % body_path(18))
    for (x, y) in BACK_SPIKES:
        o.append(spike_cone(x, y, 19, glow * 0.8))
    if not xray:
        for row in range(7):
            yy = TOP + 170 + row * 100
            o.append(spike_side(MX - MW / 2 + 20, yy, 66, 8, glow))
            o.append(spike_side(MX + MW / 2 - 20, yy, 66, 172, glow))
    o.append(maiden_face(face_glow))
    o.append(inner)
    if xray:
        # closed: translucent iron, spikes from front and back aimed at the body (stopping short)
        o.append('<path d="%s" fill="#16181e" opacity="0.55" stroke="#ff2d55" stroke-width="4"></path>' % body_path())
        for row in range(7):
            yy = TOP + 160 + row * 105
            ln = 50 + 24 * spikes_in
            o.append(spike_side(MX - MW / 2 + 22, yy, ln, 0, glow))
            o.append(spike_side(MX + MW / 2 - 22, yy, ln, 180, glow))
    else:
        o.append(door(-1, k_open, glow, t))
        o.append(door(1, k_open, glow, t))
    # base + chains
    o.append('<rect x="%s" y="%s" width="%s" height="30" fill="#2a2c34" stroke="#ff2d55" stroke-width="2"></rect>' % (f(MX - MW / 2 - 40), MY, f(MW + 80)))
    return "".join(o)


def victim_in(t, expr="scream", flail=0.0, x=MX - 20):
    P = stand(0, 0, 1)
    kk = math.sin(t * 10) * flail
    P["hand"] = (P["hand"][0] + 14 * kk, P["hand"][1] - 30 * abs(kk)); P["hand2"] = (P["hand2"][0] - 10 * kk, P["hand2"][1] - 20 * abs(kk))
    return scaled(character(P, 1, "victim", expr, t=t), x, MY - 14, VS)


def victim_head(x=MX - 20):
    P = stand(0, 0, 1)
    hx, hy = P["head"]
    return (x + hx * VS, MY - 14 + hy * VS)


def dungeon(t, light=1.0):
    o = [DEFS12, stone_blocks(-700, -300, 2500, MY + 330, 24, 3)]
    o.append('<rect x="-700" y="%s" width="2500" height="900" fill="#0c0a10"></rect>' % (MY + 30))
    for i in range(14):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#1e1a24" stroke-width="3"></line>' % (-700 + i * 200, MY + 30, -900 + i * 260, MY + 900))
    o.append('<rect x="-700" y="-300" width="2500" height="%s" fill="#0a1030" opacity="0.55"></rect>' % (MY + 330))   # cold blue
    for tx in (150, 930):
        fl = 0.85 + 0.15 * math.sin(t * 13 + tx)
        o.append('<circle cx="%s" cy="%s" r="320" fill="url(#mTorch)" opacity="%s"></circle>' % (tx, 820, f(light * fl)))
        o.append('<rect x="%s" y="840" width="20" height="90" fill="#3a2010"></rect>' % (tx - 10))
        if light > 0.05:
            o.append(flames(tx, 845, 46, 90, t, tx))
    # chains on the wall
    for cx in (300, 780):
        o.append(chain_links((cx, 520), (cx + 40, 760), 9, 20) if 'chain_links' in globals() else "")
    return "".join(o)


def scene(t, k_open=1.0, expr="scream", flail=0.8, glow=0.0, face_glow=0.0, light=1.0, xray=False, spikes_in=0.0, show_victim=True):
    inner = victim_in(t, expr, flail) if show_victim else ""
    return dungeon(t, light) + maiden(t, k_open, glow, face_glow, inner, xray, spikes_in)


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    k = 0.85 - 0.12 * clamp(t / 3.5)        # doors already swinging shut
    st = clamp((t - T["stacheln0"] + 0.1) / 0.3)
    w = scene(t, k, "scream", 1.4, glow=0.3 + 0.7 * st * (0.6 + 0.4 * math.sin(t * 18)), face_glow=0.6)
    hx, hy = victim_head()
    z = lerp(2.4, 1.15, ease(clamp((t - T["eiserne0"] + 0.2) / 0.8)))
    if st > 0:
        z = lerp(1.15, 1.6, ease(st))
    cx = lerp(hx + 40, MX, ease(clamp((t - T["eiserne0"] + 0.2) / 0.8)))
    cy = lerp(hy + 40, (TOP + MY) / 2 - 40, ease(clamp((t - T["eiserne0"] + 0.2) / 0.8)))
    if st > 0:
        cy = lerp(cy, hy + 160, ease(st))
    over = ""
    if t < T["voller"] - 0.1:
        over += txt("EISERNE JUNGFRAU", 540, 1600, 110, "#fff", "Anton", stroke=14)
    over += pop_text("VOLLER STACHELN!", 540, 1640, 124, t, T["voller"] - 0.1, RED, glow=True)
    sh = 6 * math.sin(t * 41)
    return w, (cx + sh, cy, z), over


def shot_question(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = scene(t, 0.7 - 0.1 * u, "fear", 0.6, glow=0.4, face_glow=0.8)
    over = pop_text("WIE FÜHLT ES SICH AN?", 540, 1640, 96, t, T["wie"], "#fff", glow=True)
    return w, (MX, (TOP + MY) / 2 - 80 - 60 * u, 1.05 + 0.15 * u), over


def shot_nuremberg(t, t0, t1):
    u = t - t0
    o = [DEFS12, '<rect x="-800" y="-800" width="2700" height="3000" fill="url(#mNight)"></rect>']
    r = random.Random(4)
    for i in range(70):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-300, 1400)), f(r.uniform(-300, 800)), f(r.uniform(0.8, 2)), f(r.uniform(0.3, 0.8))))
    o.append('<circle cx="820" cy="260" r="70" fill="#f2e6e6"></circle>')
    # castle on the hill
    o.append('<path d="M-300 1050 Q 300 820 1400 1000 L 1400 2000 L -300 2000 Z" fill="#0a0812"></path>')
    o.append('<rect x="380" y="720" width="320" height="200" fill="#0a0812" stroke="#ff2d55" stroke-width="2"></rect>')
    for x in (380, 470, 560, 650):
        o.append('<rect x="%s" y="700" width="40" height="30" fill="#0a0812" stroke="#ff2d55" stroke-width="2"></rect>' % x)
    o.append('<rect x="610" y="560" width="80" height="200" fill="#0a0812" stroke="#ff2d55" stroke-width="2"></rect><path d="M600 560 L 650 470 L 700 560 Z" fill="#0a0812" stroke="#ff2d55" stroke-width="2"></path>')
    for i, x in enumerate(range(-200, 1300, 170)):
        o.append(fachwerk_house(x, 1260, 150, 200 + (i % 3) * 40, i))
    o.append(church_tower(240, 1060, 0.9))
    w = "".join(o)
    over = pop_text("NÜRNBERG", 540, 1560, 140, t, T["nuernberg"] - 0.05, "#fff", glow=True)
    over += pop_text("…SO SAGT DIE LEGENDE", 540, 1690, 80, t, T["legende"] - 0.3, "#ffb21a", glow=True)
    return w, (540, 960 - 30 * u, 1.0 + 0.03 * u), over


def shot_placed(t, t0, t1):
    k = ease(clamp((t - t0) / (T["gestellt"] + 0.2 - t0)))
    vx = lerp(MX + 420, MX - 20, k)
    G = stand(vx + 220, MY - 14, -1)
    G["elbow"] = (vx + 170, MY - 380); G["hand"] = (vx + 110, MY - 400)
    w = dungeon(t) + maiden(t, 1.0, 0.2, clamp((t - T["frau1"] + 0.1) / 0.3), victim_in(t, "fear", 0.3, vx))
    w += scaled(character(G, -1, "exec", "stern", t=t), 0, 0, 1.0) if False else ""
    w += character({kk: (vv[0], vv[1]) for kk, vv in G.items()}, -1, "exec", "stern", t=t)
    over = pop_text("EIN SARG AUS EISEN", 540, 1620, 100, t, T["sarg"] - 0.1, "#fff", glow=True, dur=T["er_sieht"] - T["sarg"])
    over += pop_text("IN FORM EINER FRAU", 540, 1620, 100, t, T["er_sieht"] - 0.05, RED, glow=True)
    return w, (MX + 120, (TOP + MY) / 2 - 60, 0.95), over


def ring(x, y, r_, s, t, t0):
    if t < t0:
        return ""
    k = back_out(clamp((t - t0) / 0.25))
    return ('<g transform="translate(%s %s) scale(%s)"><circle cx="0" cy="0" r="%s" fill="none" stroke="#ff2a3d" stroke-width="8" filter="url(#glow)"></circle>%s</g>') % (
        f(x), f(y), f(k), r_, txt(s, 0, -r_ - 24, 56, "#fff", "Anton", stroke=8))


def shot_spikes(t, t0, t1):
    w = scene(t, 1.0, "fear", 0.4, glow=0.5 + 0.5 * math.sin(t * 7))
    hx, hy = victim_head()
    # door spikes left, back spikes, eye spikes
    w += ring(MX - MW / 2 - 90, TOP + 430, 90, "TÜR", t, T["tuer0"] - 0.1)
    w += ring(MX + 60, TOP + 450, 90, "RÜCKEN", t, T["ruecken"] - 0.1)
    w += ring(hx + 30, hy - 10, 70, "AUGEN", t, T["augen"] - 0.1)
    cam = (MX, (TOP + MY) / 2 - 60, 1.0)
    if t >= T["augen"] - 0.1:
        k = ease(clamp((t - T["augen"] + 0.1) / 0.4))
        cam = (lerp(MX, hx + 20, k), lerp((TOP + MY) / 2 - 60, hy + 20, k), lerp(1.0, 2.0, k))
    over = pop_text("EISENSTACHELN", 540, 1640, 110, t, T["eisenstacheln"] - 0.1, RED, glow=True, dur=T["tuer0"] - T["eisenstacheln"] - 0.1)
    return w, cam, over


def shot_close(t, t0, t1):
    k = 1.0 - 0.75 * ease(clamp((t - T["schliessen"]) / (t1 - T["schliessen"])))
    w = scene(t, k, "fear", 0.6, glow=0.6)
    bar_ = bar("TÜR", 240, 1720, 600, 1 - k, RED)
    over = pop_text("LANGSAM…", 540, 1600, 120, t, T["langsam0"] - 0.05, "#fff", glow=True, dur=T["ganz"] - T["langsam0"] - 0.05)
    over += pop_text("GANZ LANGSAM", 540, 1600, 120, t, T["ganz"] - 0.05, RED, glow=True)
    return w, (MX, (TOP + MY) / 2 - 40, 1.05), over + bar_


def shot_near(t, t0, t1):
    k = 0.25 - 0.17 * ease(clamp((t - t0) / (t1 - t0)))
    w = scene(t, k, "scream", 1.8, glow=0.9)
    hx, hy = victim_head()
    over = pop_text("NÄHER!", 540, 1600, 140, t, T["naeher"] - 0.1, RED, glow=True, dur=T["du_kannst"] - T["naeher"])
    over += pop_text("KEIN AUSWEG!", 540, 1600, 130, t, T["du_kannst"] - 0.05, RED, glow=True)
    over += bar("TÜR", 240, 1720, 600, 1 - k, RED)
    sh = 9 * math.sin(t * 47)
    return w, (hx + 60 + sh, hy + 80, 1.9), over


def shot_xray(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = scene(t, 0.0, "pain", 0.5, glow=0.8, xray=True, spikes_in=ease(u))
    over = pop_text("NICHT SOFORT", 540, 1600, 120, t, T["sofort"] - 0.15, "#fff", glow=True)
    over += pop_text("TÖDLICH", 540, 1730, 120, t, T["toeten"] - 0.1, RED, glow=True)
    return w, (MX, (TOP + MY) / 2 - 40, 1.05 + 0.1 * u), over


def shot_dark(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = scene(t, 0.0, "pain", 0.3, glow=0.4, light=0.15, xray=True, spikes_in=1.0)
    label_ = ""
    if t >= T["stunde"] - 0.1:
        label_ = "1 STUNDE"
    if t >= T["zwei"] - 0.05:
        label_ = "2 TAGE"
    over = dark(0.55)
    if label_:
        over += '<g transform="translate(540 1600)"><rect x="-260" y="-100" width="520" height="140" rx="16" fill="#000" opacity="0.7" stroke="#fff" stroke-width="4"></rect>%s</g>' % txt(label_, 0, 12, 110, "#fff", "Anton", stroke=0)
    over += pop_text("IM DUNKELN", 540, 1400, 100, t, T["dunkeln"] - 0.1, "#9fb0ff", glow=True)
    return w, (MX, (TOP + MY) / 2 - 40, 1.2 + 0.2 * u), over


def shot_twist(t, t0, t1):
    u = t - t0
    w = ('<rect x="-1500" y="-1500" width="4080" height="4000" fill="#060204"></rect>'
         '<g transform="translate(540 960) scale(0.62) translate(-540 -1080)">' + maiden(t, 0.9, 0.0, 0.0, "") + '</g>')
    w += '<rect x="230" y="1340" width="620" height="18" fill="#3a2a1a"></rect>'   # museum plinth
    over = pop_text("DAS SCHLIMMSTE?", 540, 560, 120, t, T["schlimmste"] - 0.1, "#fff", glow=True)
    if t >= T["jahr"] - 0.1:
        over += stamp_red("UM 1800 GEBAUT", t, T["jahr"] - 0.1, 1560, 96, 760)
    if t >= T["vielleicht"] - 0.1:
        over += pop_text("NIE BENUTZT?", 540, 1720, 120, t, T["vielleicht"] - 0.1, "#ffb21a", glow=True)
    return w, (540, 960, 1.0 + 0.03 * u), over


def shot_loop(t, t0, t1):
    loop_t = T["wenn"] - 0.05
    if t >= loop_t:
        return shot_hook(t - loop_t, 0, 1)
    u = t - t0
    # the builders: hooded smiths hammering spikes into the door
    w = dungeon(t) + maiden(t, 1.0, 0.3, 0.6, "")
    for gx, face in ((MX - 330, 1), (MX + 330, -1)):
        G = stand(gx, MY - 14, face)
        hit = abs(math.sin(t * 5 + gx))
        G["elbow"] = (gx + 50 * face, MY - 380); G["hand"] = (gx + 90 * face, MY - 470 + 90 * hit)
        w += character(G, face, "exec", "stern", t=t)
        hx, hy = G["hand"]
        w += '<g transform="rotate(%s %s %s)"><rect x="%s" y="%s" width="10" height="90" fill="#5a3a1a"></rect><rect x="%s" y="%s" width="50" height="26" fill="#6a6e7c"></rect></g>' % (
            f(-40 * face + 60 * hit * face), f(hx), f(hy), f(hx - 5), f(hy - 80), f(hx - 25), f(hy - 96))
    over = pop_text("SIE WUSSTEN GENAU…", 540, 1620, 100, t, T["wussten"] - 0.1, RED, glow=True)
    return w, (MX, (TOP + MY) / 2 - 20, 0.92), over


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["nuernberg"] - 0.1, shot_nuremberg), (T["du_wirst"] - 0.1, shot_placed),
    (T["innen"] - 0.1, shot_spikes), (T["dann"] - 0.1, shot_close), (T["die_spitzen"] - 0.1, shot_near), (T["die_stacheln"] - 0.1, shot_xray),
    (T["du_stehst"] - 0.1, shot_dark), (T["und"] - 0.1, shot_twist), (T["aber"] - 0.1, shot_loop),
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
