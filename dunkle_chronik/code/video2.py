"""Dunkle Chronik Nr. 02 - Die Streckbank. Writes one SVG per frame (JSON lines)."""
import json, math, sys, random
from lib import *

FPS = 30
W, H = 1080, 1920
WORDS = json.load(open(sys.argv[1]))
DUR = 64.0
OUT = sys.argv[2]
BADGE = "FOLTER NR. 02"


def wt(word, after=0.0, nth=1):
    n = 0
    for w in WORDS:
        if w["t"] >= after and w["w"].strip(",.!?").lower() == word.lower():
            n += 1
            if n == nth:
                return w["t"]
    raise KeyError(word)


T = {}
for key, word, after in [
    ("hexerei", "Hexerei", 0), ("diebstahl", "Diebstahl", 0), ("mord", "Mord", 0), ("ob", "Ob", 0), ("egal", "egal", 0),
    ("denn", "Denn", 0), ("gestaendnis1", "Geständnis", 0), ("zuerst", "Zuerst", 0), ("werkzeuge", "Werkzeuge", 0),
    ("das_nannte", "Das", 13), ("territion", "Territion", 0), ("viele", "Viele", 0), ("gestanden", "gestanden", 0),
    ("du_nicht", "Du", 17), ("dann_kommt", "Dann", 18), ("streckbank", "Streckbank", 0), ("deine1", "Deine", 20),
    ("haende", "Hände", 0), ("fest", "festgebunden", 0), ("fuesse", "Füße", 0), ("unten", "unten", 0), ("dann_dreht", "Dann", 24.5),
    ("walze", "Walze", 0), ("langsam", "Langsam", 0), ("umdr1", "Umdrehung", 0), ("umdr2", "Umdrehung", 29),
    ("deine_m", "Deine", 30), ("muskeln", "Muskeln", 0), ("reissen", "reißen", 0), ("schultern", "Schultern", 0),
    ("springen", "springen", 0), ("gelenken", "Gelenken", 0), ("dann_h", "Dann", 34.5), ("hueften", "Hüften", 0),
    ("und_neben", "Und", 35.5), ("schreiber", "Schreiber", 0), ("notiert", "notiert", 0), ("schreist", "schreist", 0),
    ("aber", "aber", 0), ("ein_g", "Ein", 43), ("folter1", "Folter", 44), ("reichte", "reichte", 0), ("am", "Am", 0),
    ("freiwillig", "freiwillig", 0), ("und_wenn", "und", 48.8), ("widerrufen", "widerrufen", 0), ("vorne", "vorne", 0),
    ("und_heute", "Und", 52.5), ("warten", "warten", 0), ("spann", "spann", 0), ("folter2", "Folter", 57), ("jetzt", "Jetzt", 0),
    ("folge", "Folge", 0), ("naechstes", "Nächstes", 0), ("pranger", "Pranger", 0)]:
    T[key] = wt(word, after)

# impacts (time, strength)
HIT_SCHULTER = T["springen"] + 0.1
HIT_HUEFTE = T["hueften"] + 0.05
IMPACTS = [(0.65, 0.8), (T["hexerei"], 0.35), (T["diebstahl"], 0.35), (T["mord"], 0.5), (T["streckbank"], 0.7),
           (HIT_SCHULTER, 1.0), (HIT_HUEFTE, 1.0), (T["reichte"], 0.4), (T["vorne"], 0.5), (T["folter2"], 0.5), (T["naechstes"], 0.5)]
json.dump({"T": T, "impacts": IMPACTS}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)

TD = dict(head=(540, 190), neck=(540, 235), shoulder=(540, 245), hip=(540, 430), elbow=(440, 215), hand=(350, 170),
          elbow2=(640, 215), hand2=(730, 170), knee=(480, 560), ankle=(430, 690), knee2=(600, 560), ankle2=(650, 690), foot=0)
# victim lying on the rack (side view), head left, arms over head to the left roller
V_RACK = dict(head=(470, 552), neck=(505, 560), shoulder=(505, 560), hip=(670, 566), knee=(752, 566), knee2=(755, 558),
              ankle=(820, 572), ankle2=(822, 562), elbow=(415, 540), elbow2=(418, 530), hand=(345, 560), hand2=(348, 550), foot=0)
E_CRANK = dict(head=(150, 410), neck=(162, 455), shoulder=(165, 462), hip=(150, 590), knee=(120, 670), knee2=(185, 672),
               ankle=(100, 750), ankle2=(205, 750), elbow=(200, 500), elbow2=(185, 492), hand=(230, 508), hand2=(225, 500), foot=0)
STAND = dict(head=(540, 330), neck=(540, 375), shoulder=(540, 385), hip=(540, 550), knee=(520, 650), knee2=(560, 650),
             ankle=(515, 745), ankle2=(565, 745), elbow=(505, 470), elbow2=(575, 470), hand=(525, 540), hand2=(555, 540), foot=0)

# ---------------- frame chrome ----------------
DEFS = ('<defs>'
        '<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"></feGaussianBlur>'
        '<feMerge><feMergeNode in="b"></feMergeNode><feMergeNode in="SourceGraphic"></feMergeNode></feMerge></filter>'
        '<filter id="glowBig" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14" result="b"></feGaussianBlur>'
        '<feMerge><feMergeNode in="b"></feMergeNode><feMergeNode in="SourceGraphic"></feMergeNode></feMerge></filter>'
        '<radialGradient id="bg" cx="50%" cy="45%" r="70%"><stop offset="0" stop-color="#5a0a10"></stop><stop offset="0.45" stop-color="#260407"></stop><stop offset="1" stop-color="#070303"></stop></radialGradient>'
        '<radialGradient id="bgBlue" cx="50%" cy="45%" r="70%"><stop offset="0" stop-color="#1c2a44"></stop><stop offset="0.5" stop-color="#0d1322"></stop><stop offset="1" stop-color="#05070c"></stop></radialGradient>'
        '<radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset="0.55" stop-color="#000" stop-opacity="0"></stop><stop offset="1" stop-color="#000" stop-opacity="0.85"></stop></radialGradient>'
        '<pattern id="scan" width="4" height="6" patternUnits="userSpaceOnUse"><rect width="4" height="2" fill="#000" opacity="0.22"></rect></pattern>'
        '<linearGradient id="fadeB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"></stop><stop offset="0.35" stop-color="#000" stop-opacity="0.45"></stop><stop offset="1" stop-color="#000" stop-opacity="0.6"></stop></linearGradient>'
        '<linearGradient id="parch" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8d9b5"></stop><stop offset="1" stop-color="#bfa678"></stop></linearGradient>'
        '<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"></feGaussianBlur></filter>'
        '<filter id="fogf" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"></feGaussianBlur></filter>'
        '__GRADS__</defs>')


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
            return ('<g transform="translate(500 1555) scale(%s)"><text x="0" y="0" font-family="Anton" font-size="96" text-anchor="middle" '
                    'stroke="#000" stroke-width="16" stroke-linejoin="round" paint-order="stroke">%s</text></g>') % (f(max(0.01, k)), body)
    return ""


# ---------------- shots ----------------
def sky_bg(blue=False):
    return '<rect x="-2000" y="-2000" width="5080" height="5000" fill="url(#%s)"></rect>' % ("bgBlue" if blue else "bg")



# ================= Streckbank shots =================
KEY = {w.lower() for w in ["beschuldigt", "Hexerei", "Diebstahl", "Mord", "egal", "Geständnis", "Henker", "Werkzeuge", "Territion",
                           "gestanden", "Streckbank", "Hände", "festgebunden", "Füße", "Walze", "Langsam", "Umdrehung", "Muskeln",
                           "reißen", "Schultern", "springen", "Gelenken", "Hüften", "Schreiber", "schreist", "Schlimmste", "Folter",
                           "freiwillig", "widerrufen", "vorne", "warten", "Dunkle", "Chronik", "Pranger"]}
CHUNKS = make_chunks()


def dungeon(t):
    s = '<rect x="-2000" y="-2000" width="5080" height="5000" fill="url(#bg)"></rect>'
    s += '<path d="M60 760 L 60 250 Q 60 30 540 30 Q 1020 30 1020 250 L 1020 760 Z" fill="#1a0a08"></path>'
    s += neon_path("M60 760 L 60 250 Q 60 30 540 30 Q 1020 30 1020 250 L 1020 760", 3)
    random.seed(9)
    for i in range(6):
        y = 150 + i * 105
        s += '<line x1="60" y1="%d" x2="1020" y2="%d" stroke="#120706" stroke-width="3"></line>' % (y, y)
        off = 0 if i % 2 else 80
        for x in range(60 + off, 1020, 170):
            s += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#120706" stroke-width="3"></line>' % (x, y - 105, x, y)
    s += torch(900, 250, t) + embers(900, 250, t, 6)
    s += neon_path("M330 120 Q 350 240 370 120 M680 120 Q 700 240 720 120", 3, 'opacity="0.7"')
    s += '<path d="M-600 760 L 1700 760 L 1700 1700 L -600 1700 Z" fill="#070404"></path>' + neon_path("M-600 760 L1700 760", 2, 'opacity="0.6"')
    s += fog(t, 720, 1400)
    return s


def rack_pose(stretch, jitter=0.0, t=0.0):
    P = dict(V_RACK)
    for k, dx in (("hand", -45), ("hand2", -45), ("elbow", -28), ("elbow2", -28), ("shoulder", -8), ("neck", -8), ("head", -10),
                  ("ankle", 35), ("ankle2", 35), ("knee", 18), ("knee2", 18), ("hip", 8)):
        P[k] = (P[k][0] + dx * stretch, P[k][1])
    if jitter:
        P = shift_pose(P, math.sin(t * 60) * jitter, math.cos(t * 47) * jitter)
    return P


def crank_end(a):
    return (285 + 95 * math.cos(a), 600 + 95 * math.sin(a))


def rack(t, stretch=0.0, a=-2.1, expr="fear", ropes=(1.0, 1.0), executioner=True, jitter=0.0):
    s = '<rect x="250" y="590" width="630" height="34" fill="%s" stroke="#1a0e08" stroke-width="3"></rect>' % g(WOOD)
    s += '<rect x="280" y="624" width="26" height="136" fill="#2a170c"></rect><rect x="830" y="624" width="26" height="136" fill="#2a170c"></rect>'
    for cx in (285, 860):
        s += '<g transform="translate(%d 600) rotate(%s)"><circle r="46" fill="#3a2214" stroke="#1a0e08" stroke-width="5"></circle>' % (cx, f(math.degrees(a)))
        s += '<line x1="0" y1="-44" x2="0" y2="44" stroke="#1a0e08" stroke-width="9"></line><line x1="-44" y1="0" x2="44" y2="0" stroke="#1a0e08" stroke-width="9"></line></g>'
    s += neon_path("M250 590 L 880 590", 3)
    P = rack_pose(stretch, jitter, t)
    s += person(P, "victim", face_rot=-90, expr=expr)
    rk, rf = ropes
    if rk > 0:
        for hk, oy in (("hand", -12), ("hand2", -22)):
            hx, hy = P[hk]
            s += '<path d="M285 %s L %s %s" stroke="#d8b878" stroke-width="5"></path>' % (f(600 + oy * 0.4), f(lerp(285, hx, rk)), f(lerp(600 + oy * 0.4, hy, rk)))
    if rf > 0:
        for ak, oy in (("ankle", 0), ("ankle2", -12)):
            ax, ay = P[ak]
            s += '<path d="M860 %s L %s %s" stroke="#d8b878" stroke-width="5"></path>' % (f(588 + oy), f(lerp(860, ax, rf)), f(lerp(588 + oy, ay, rf)))
    hx, hy = crank_end(a)
    s += '<line x1="285" y1="600" x2="%s" y2="%s" stroke="#6b6362" stroke-width="12" stroke-linecap="round"></line>' % (f(hx), f(hy))
    if executioner:
        E = dict(E_CRANK)
        E["hand"] = (hx, hy)
        E["hand2"] = (hx - 5, hy - 8)
        E["elbow"] = (lerp(165, hx, 0.5) + 10, lerp(462, hy, 0.5) + 25)
        E["elbow2"] = (lerp(165, hx, 0.5), lerp(462, hy, 0.5) + 15)
        s += person(E, "exec")
    return s


def shot_hook(t, t0, t1):
    u = t - t0
    a = -2.1 + u * 2.2
    st = 0.55 + 0.4 * ease(u / 1.4)
    s = dungeon(t) + rack(t, st, a, "scream" if u > 0.6 else "pain", jitter=3 if u > 0.6 else 0)
    s += bolt(440, 495, 1.4) + bolt(600, 505, 1.4) + bolt(770, 505, 1.4)
    s += impact_star(440, 540, (u - 0.62) / 0.45, 70)
    return s, (520, 540, 1.9 + 0.4 * ease(u / 1.6))


def village(t):
    return '<rect x="-2000" y="-2000" width="5080" height="5000" fill="url(#bg)"></rect>' + moon(820, 120, 50) + houses(620) + \
        '<rect x="-600" y="620" width="2300" height="900" fill="#0d0606"></rect>' + neon_path("M-600 620 L 1700 620", 2)


def pointing_arm(x0, y0, x1, y1, k):
    x = lerp(x0, x1, ease_out(k))
    y = lerp(y0, y1, ease_out(k))
    sh = capsule((x0, y0), (x, y), 16, 11, g("#4a1a16")) + [("circle", {"cx": f(x), "cy": f(y), "r": "12", "fill": g(SKIN)})]
    ux, uy = (x1 - x0), (y1 - y0)
    L = math.hypot(ux, uy)
    out = two_pass(sh)
    out += '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="7" stroke-linecap="round"></line>' % (f(x), f(y), f(x + ux / L * 26), f(y + uy / L * 26), SKIN_D)
    return out


def stamp_card(word, x, y, t, t_on, rot):
    if t < t_on:
        return ""
    k = clamp((t - t_on) / 0.14)
    sc = 2.0 - ease_out(k)
    return ('<g transform="translate(%s %s) rotate(%s) scale(%s)"><rect x="-210" y="-58" width="420" height="104" rx="10" fill="url(#parch)" stroke="#c8102e" stroke-width="8"></rect>'
            '<text x="0" y="28" font-family="Anton" font-size="80" text-anchor="middle" fill="#c8102e">%s</text></g>') % (f(x), f(y), f(rot), f(sc), word)


def shot_accuse(t, t0, t1):
    u = t - t0
    s = village(t)
    P = dict(STAND, head=(540 + 3 * math.sin(t * 30), 330))
    s += person(P, "victim", 0, "fear")
    s += pointing_arm(-80, 380, 330, 360, (t - T["hexerei"]) / 0.3)
    s += pointing_arm(1160, 420, 760, 380, (t - T["diebstahl"]) / 0.3)
    s += pointing_arm(-60, 620, 360, 470, (t - T["mord"]) / 0.3)
    over = stamp_card("HEXEREI", 300, 420, t, T["hexerei"], -8) + stamp_card("DIEBSTAHL", 760, 560, t, T["diebstahl"], 6) + stamp_card("MORD", 420, 1230, t, T["mord"], -4)
    return s, (540, 450, 1.25 + 0.05 * u), over


def shot_egal(t, t0, t1):
    u = t - t0
    s = village(t) + person(dict(STAND), "victim", 0, "fear")
    q = '<g transform="translate(700 240) rotate(%s)" filter="url(#glowBig)"><text font-family="Anton" font-size="170" fill="#ff2a3d" text-anchor="middle">?</text></g>' % f(8 * math.sin(t * 3))
    over = pop_text("EGAL.", 540, 1230, 150, t, T["egal"], "#ff2a3d", glow=True) if t >= T["egal"] else ""
    return s + q, (560, 320, 2.6 + 0.2 * u), over


def document(t, title, lines_k=1.0, sign=False, stamp=None, t_stamp=0.0):
    s = '<g transform="translate(540 430)">'
    s += '<path d="M-300 -380 L 300 -380 L 300 380 L -300 380 Z" fill="url(#parch)" stroke="#5a3a1a" stroke-width="6"></path>'
    s += '<path d="M-300 -380 L 300 -380 L 300 380 L -300 380 Z" fill="none" stroke="%s" stroke-width="4" filter="url(#glow)"></path>' % NEON
    s += '<text x="0" y="-270" font-family="Pirata One" font-size="82" text-anchor="middle" fill="#2a1208">%s</text>' % title
    n = int(9 * lines_k)
    for i in range(n):
        s += '<path d="M-230 %d q 40 -8 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 50 0" stroke="#6a5030" stroke-width="5" fill="none" opacity="0.75"></path>' % (-180 + i * 44)
    if sign:
        s += '<text x="-220" y="300" font-family="Anton" font-size="50" fill="#2a1208">X</text><line x1="-180" y1="302" x2="120" y2="302" stroke="#2a1208" stroke-width="4"></line>'
    if stamp and t >= t_stamp:
        k = clamp((t - t_stamp) / 0.15)
        sc = 2.2 - 1.2 * ease_out(k)
        s += ('<g transform="translate(0 120) rotate(-10) scale(%s)"><rect x="-250" y="-62" width="500" height="120" rx="10" fill="none" stroke="#c8102e" stroke-width="12"></rect>'
              '<text x="0" y="36" font-family="Anton" font-size="92" text-anchor="middle" fill="#c8102e">%s</text></g>') % (f(sc), stamp)
    s += "</g>"
    return s


def quill(x, y):
    return ('<g transform="translate(%s %s) rotate(-35)"><path d="M0 0 L 8 -20 Q 30 -150 10 -230 Q -30 -150 -8 -20 Z" fill="#efe6d4" stroke="#8a7a60" stroke-width="3"></path>'
            '<line x1="0" y1="0" x2="2" y2="-200" stroke="#8a7a60" stroke-width="2"></line></g>') % (f(x), f(y))


def shot_confess(t, t0, t1):
    u = t - t0
    s = '<rect x="-2000" y="-2000" width="5080" height="5000" fill="url(#bg)"></rect>' + document(t, "Geständnis", 0.6, True)
    s += quill(400 + 30 * math.sin(t * 5), 700 + 10 * math.sin(t * 9))
    over = pop_text("DEIN GESTÄNDNIS", 540, 1230, 110, t, T["gestaendnis1"], "#ff2a3d", glow=True) if t >= T["gestaendnis1"] else ""
    return s, (540, 470, 1.2 + 0.08 * u), over


def tools(hl=-1):
    items = [
        "M150 260 L 150 470 M150 470 l -24 40 M150 470 l 24 40 M126 280 L 174 280",                 # pincers / tongs (simplified)
        "M300 250 L 300 330 M270 330 L 330 330 L 330 400 L 270 400 Z M285 250 L 315 250",           # thumbscrew
        "M450 240 Q 470 330 440 420 Q 420 470 470 510 M450 240 l -10 -20",                          # whip
        "M600 250 L 600 500 M570 500 L 630 500 M585 270 L 615 270 M600 300 l -30 20 M600 340 l 30 20",  # spike / hook rod
        "M760 250 L 760 300 M730 300 Q 760 360 790 300 M745 330 L 775 330",                         # hook
    ]
    s = ""
    for i, d in enumerate(items):
        col = "#ffd0d0" if i == hl else NEON
        s += '<path d="%s" fill="none" stroke="#2a2222" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"></path>' % d
        s += neon_path(d, 5, color=col)
    return s


def shot_tools(t, t0, t1):
    u = t - t0
    s = dungeon(t) + '<rect x="100" y="210" width="760" height="20" fill="#3a2214"></rect>' + tools(int(u * 2) % 5 if t >= T["werkzeuge"] else -1)
    E = dict(STAND, head=(900, 330), neck=(900, 375), shoulder=(900, 385), hip=(900, 550), knee=(880, 650), knee2=(920, 650), ankle=(875, 745),
             ankle2=(925, 745), elbow=(840, 400), hand=(780, 390), elbow2=(930, 470), hand2=(915, 540))
    s += person(shift_pose(E, -170, 0), "exec")
    return s, (lerp(560, 640, ease(u / 3)), 420, 1.2)


def shot_territion(t, t0, t1):
    u = t - t0
    s = dungeon(t) + '<rect x="100" y="210" width="760" height="20" fill="#3a2214"></rect>' + tools(int(u * 3) % 5)
    over = pop_text("TERRITION", 540, 1230, 140, t, T["territion"], "#ff2a3d", glow=True) if t < T["gestanden"] else pop_text("VIELE GESTANDEN HIER", 540, 1230, 88, t, T["gestanden"], "#fff")
    return s, (lerp(300, 700, ease(u / 4)), 380, 1.7), over


def shot_refuse(t, t0, t1):
    u = t - t0
    if t < T["streckbank"] - 0.05:
        shake_r = 14 * math.sin(t * 18) if t < T["dann_kommt"] else 0
        P = dict(STAND)
        P["head"] = (540 + shake_r * 0.6, 330)
        s = dungeon(t) + person(P, "victim", shake_r, "stern")
        return s, (540, 340, 2.4)
    s = dungeon(t) + rack(t, 0, -2.1, "fear", ropes=(0, 0), executioner=False).replace(person(rack_pose(0), "victim", face_rot=-90, expr="fear"), "")
    over = pop_text("DIE STRECKBANK", 540, 1210, 170, t, T["streckbank"], "#ff2a3d", "Pirata One", glow=True)
    return s, (560, 560, 1.2 + 0.1 * (t - T["streckbank"])), over


def shot_tie(t, t0, t1):
    rk = ease((t - T["haende"]) / 1.0)
    rf = ease((t - T["fuesse"]) / 0.6)
    s = dungeon(t) + rack(t, 0, -2.1, "fear", (rk, rf), executioner=False)
    cam = (380, 560, 2.3) if t < T["fuesse"] - 0.3 else (800, 570, 2.3)
    return s, cam


def turns(t):
    n = 0
    for key, extra in (("umdr1", 0), ("umdr2", 0), ("umdr2", 0.8)):
        if t >= T[key] + extra:
            n += 1
    return n


def shot_crank(t, t0, t1):
    u = t - t0
    start = T["dann_dreht"] + 0.6
    a = -2.1 + max(0, t - start) * 2.4
    st = 0.55 * ease((t - start) / 5.0)
    s = dungeon(t) + rack(t, st, a, "pain" if st > 0.15 else "fear", jitter=1.5 * st)
    if st > 0.2:
        s += bolt(440, 495, 1.2) + bolt(770, 505, 1.2)
    over = ""
    n = turns(t)
    if n:
        last = max(T[k] + e for k, e in (("umdr1", 0), ("umdr2", 0), ("umdr2", 0.8)) if t >= T[k] + e)
        k = back_out((t - last) / 0.18)
        over = ('<g transform="translate(540 380)"><rect x="-260" y="-62" width="520" height="92" rx="12" fill="#000" opacity="0.6" stroke="#ff2a3d" stroke-width="4"></rect>'
                '<text x="-40" y="10" font-family="Anton" font-size="56" text-anchor="middle" fill="#E9DCC4">UMDREHUNG:</text>'
                '<g transform="translate(170 12) scale(%s)"><text x="0" y="0" font-family="Anton" font-size="76" text-anchor="middle" fill="#ff2a3d">%d</text></g></g>') % (f(max(0.01, k)), n)
    cam = (520, 540, 1.35) if t < T["langsam"] else (lerp(480, 560, ease((t - T["langsam"]) / 3)), 560, 1.8)
    return s, cam, over


XR = dict(head=(540, 200), neck=(540, 245), shoulder=(540, 255), hip=(540, 470), elbow=(500, 130), hand=(485, 40),
          elbow2=(580, 130), hand2=(595, 40), knee=(515, 600), ankle=(505, 740), knee2=(565, 600), ankle2=(575, 740), foot=0)


def shot_xray(t, t0, t1):
    u = t - t0
    P = dict(XR)
    ds = ease((t - HIT_SCHULTER) / 0.12) * 26
    dh = ease((t - HIT_HUEFTE) / 0.12) * 24
    for k in ("elbow", "hand"):
        P[k] = (P[k][0] - ds * 0.4, P[k][1] - ds)
    for k in ("elbow2", "hand2"):
        P[k] = (P[k][0] + ds * 0.4, P[k][1] - ds)
    for k in ("knee", "ankle"):
        P[k] = (P[k][0] - dh * 0.3, P[k][1] + dh)
    for k in ("knee2", "ankle2"):
        P[k] = (P[k][0] + dh * 0.3, P[k][1] + dh)
    s = '<rect x="-2000" y="-2000" width="5080" height="5000" fill="#0b0d14"></rect>'
    s += '<g opacity="0.45">' + person(P, "victim", 0, "scream" if t > HIT_SCHULTER else "pain", neon=False) + '</g>'
    # pull arrows
    for x, y, d in ((485, -10, -1), (595, -10, -1), (505, 800, 1), (575, 800, 1)):
        s += neon_path("M%d %d l 0 %d M%d %d l -14 %d M%d %d l 14 %d" % (x, y, 40 * d, x, y + 40 * d, -16 * d, x, y + 40 * d, -16 * d), 6)
    # bones
    shL = (512 - ds * 0.3, 262 - ds * 0.5) if ds else (512, 262)
    shR = (568 + ds * 0.3, 262 - ds * 0.5) if ds else (568, 262)
    hipL, hipR = (522, 470 + dh * 0.5), (558, 470 + dh * 0.5)
    bones = [(P["hand"], P["elbow"]), (P["elbow"], shL), (P["hand2"], P["elbow2"]), (P["elbow2"], shR),
             (P["ankle"], P["knee"]), (P["knee"], hipL), (P["ankle2"], P["knee2"]), (P["knee2"], hipR), ((540, 240), (540, 470))]
    for p, q in bones:
        s += '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="10" stroke-linecap="round" filter="url(#glow)"></line>' % (f(p[0]), f(p[1]), f(q[0]), f(q[1]), BONE)
    s += '<path d="M500 262 L 580 262 M515 470 L 565 470" stroke="%s" stroke-width="8" stroke-linecap="round" filter="url(#glow)"></path>' % BONE
    # joint sockets
    for (x, y), out, tt in (((512, 262), ds, HIT_SCHULTER), ((568, 262), ds, HIT_SCHULTER), ((522, 470), dh, HIT_HUEFTE), ((558, 470), dh, HIT_HUEFTE)):
        col = "#ff2a3d" if out else BONE
        s += '<circle cx="%d" cy="%d" r="13" fill="none" stroke="%s" stroke-width="5" filter="url(#glow)"></circle>' % (x, y, col)
        s += impact_star(x, y, (t - tt) / 0.4, 55)
    # muscle tears
    if t >= T["reissen"]:
        for (p, q) in bones[:8]:
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            s += bolt(mx - 10, my + 8, 0.8)
    over = ""
    if t >= T["reissen"] and t < T["schultern"]:
        over = pop_text("MUSKELN REISSEN", 540, 1230, 100, t, T["reissen"], "#ff2a3d")
    elif t >= HIT_SCHULTER and t < HIT_HUEFTE:
        over = pop_text("SCHULTERN", 540, 1230, 130, t, HIT_SCHULTER, "#ff2a3d", glow=True)
    elif t >= HIT_HUEFTE:
        over = pop_text("HÜFTEN", 540, 1230, 140, t, HIT_HUEFTE, "#ff2a3d", glow=True)
    return s, (540, 390, 1.15 + 0.03 * u), over


def scribe(t, x=720):
    P = dict(head=(x, 420), neck=(x - 5, 462), shoulder=(x - 5, 470), hip=(x + 15, 600), knee=(x - 70, 610), knee2=(x - 65, 600),
             ankle=(x - 70, 740), ankle2=(x - 60, 735), elbow=(x - 60, 540), elbow2=(x - 50, 530),
             hand=(x - 105 + 12 * math.sin(t * 9), 560 + 4 * math.sin(t * 17)), hand2=(x - 115, 548), foot=-12)
    s = '<rect x="%d" y="600" width="40" height="150" fill="#2a170c"></rect>' % (x - 10)
    s += person(P, "scribe", 0, "stern")
    return s


def desk(x0=480, x1=680, t=0.0):
    s = '<rect x="%d" y="565" width="%d" height="20" fill="%s"></rect>' % (x0, x1 - x0, g(WOOD))
    s += '<rect x="%d" y="585" width="16" height="165" fill="#2a170c"></rect><rect x="%d" y="585" width="16" height="165" fill="#2a170c"></rect>' % (x0 + 10, x1 - 26)
    s += '<path d="M%d 563 L %d 563 L %d 548 L %d 548 Z" fill="#e8d9b5"></path>' % (x0 + 40, x0 + 150, x0 + 140, x0 + 50)
    k = 1 + 0.1 * math.sin(t * 21)
    s += '<rect x="%d" y="520" width="14" height="45" fill="#efe6d4"></rect>' % (x1 - 50)
    s += '<g transform="translate(%d 518) scale(1 %s)"><path d="M0 -26 Q -9 -10 -5 0 L5 0 Q 9 -10 0 -26 Z" fill="#ffb347"></path></g>' % (x1 - 43, f(k))
    s += '<circle cx="%d" cy="505" r="60" fill="#ffb347" opacity="0.1"></circle>' % (x1 - 43)
    return s


def shot_scribe(t, t0, t1):
    u = t - t0
    s = dungeon(t) + '<g opacity="0.55">' + rack(t, 0.6, 0.3, "scream", executioner=False) + '</g>'
    s += desk(470, 690, t) + scribe(t, 760)
    over = ""
    cam = (620, 520, 1.5)
    if t >= T["notiert"]:
        cam = (560, 555, 3.4)
        n = int((t - T["notiert"]) * 5)
        words = ["...", "AAAH", "...", "NEIN", "...", "GNADE"]
        over = ""
        s += '<g transform="translate(560 556) scale(0.25)">' + "".join(
            '<text x="-180" y="%d" font-family="Pirata One" font-size="44" fill="#2a1208">%s</text>' % (-20 + 0 * i, "") for i in range(1)) + '</g>'
        txts = " ".join(words[:max(1, min(len(words), n))])
        over = ('<g transform="translate(540 1215)"><rect x="-360" y="-70" width="720" height="110" rx="10" fill="url(#parch)" stroke="#5a3a1a" stroke-width="5"></rect>'
                '<text x="0" y="12" font-family="Pirata One" font-size="64" text-anchor="middle" fill="#2a1208">%s</text></g>') % txts
    return s, cam, over


def shot_worst(t, t0, t1):
    u = t - t0
    s = dungeon(t) + rack(t, 0.6, 0.3, "pain", executioner=False, jitter=1.2)
    return s, (440, 545, 3.0 + 0.8 * ease(u / 2.3))


def shot_invalid(t, t0, t1):
    u = t - t0
    s = '<rect x="-2000" y="-2000" width="5080" height="5000" fill="url(#bg)"></rect>' + document(t, "Geständnis", 0.8, True, "REICHT NICHT", T["reichte"])
    return s, (540, 450, 1.2 + 0.06 * u)


def courtroom(t, morning=0.0):
    s = '<rect x="-2000" y="-2000" width="5080" height="5000" fill="url(#bg)"></rect>'
    if morning:
        s += '<rect x="-2000" y="-2000" width="5080" height="5000" fill="#ff9a50" opacity="%s"></rect>' % f(0.18 * morning)
    s += '<rect x="680" y="110" width="200" height="260" fill="#ffcf8a" opacity="%s" stroke="#1a0e08" stroke-width="14"></rect>' % f(0.25 + 0.5 * morning)
    s += '<rect x="-600" y="745" width="2300" height="900" fill="#070404"></rect>' + neon_path("M-600 745 L1700 745", 3)
    J = dict(head=(760, 360), neck=(760, 405), shoulder=(760, 415), hip=(760, 560), knee=(740, 650), knee2=(780, 650), ankle=(735, 745),
             ankle2=(785, 745), elbow=(700, 470), elbow2=(820, 470), hand=(690, 520), hand2=(830, 520), foot=0)
    s += person(J, "judge", 0, "stern")
    s += '<rect x="580" y="500" width="360" height="245" fill="%s" stroke="#1a0e08" stroke-width="5"></rect>' % g(WOOD) + neon_path("M580 500 L 940 500 L 940 745 M580 500 L580 745", 3)
    # beaten accused, slouched
    A = dict(STAND, head=(330, 360), neck=(335, 402), shoulder=(335, 410), hip=(320, 560), elbow=(300, 480), hand=(300, 560),
             elbow2=(365, 490), hand2=(372, 575), knee=(300, 650), knee2=(345, 650), ankle=(290, 745), ankle2=(355, 745))
    s += person(A, "victim", 0, "pain") + bruise(330, 470, 22) + bruise(300, 520, 18)
    return s


def shot_nextday(t, t0, t1):
    u = t - t0
    s = courtroom(t, ease(u / 1.5))
    over = pop_text("„FREIWILLIG“", 540, 1230, 130, t, T["freiwillig"], "#ff2a3d", glow=True) if t >= T["freiwillig"] else \
        pop_text("AM NÄCHSTEN TAG", 540, 1230, 100, t, t0 + 0.1, "#fff")
    return s, (540, 450, 1.25 + 0.04 * u), over


def shot_revoke(t, t0, t1):
    u = t - t0
    if t < T["vorne"] - 0.25:
        s = courtroom(t, 1.0)
        # accused shakes head (revokes)
        sh = 12 * math.sin(t * 16) if t >= T["widerrufen"] else 0
        s = s.replace(face(330, 360, 0, "pain"), face(330 + sh * 0.5, 360, sh, "fear"))
        return s, (380, 420, 1.9)
    a = 3.0 - (t - T["vorne"]) * 9
    s = dungeon(t) + rack(t, 0.5, a, "scream", jitter=2)
    s += '<path d="M180 260 A 120 120 0 1 1 300 380" fill="none" stroke="%s" stroke-width="12" filter="url(#glow)"></path>' % NEON
    s += '<path d="M280 360 L 300 380 L 320 352" fill="none" stroke="%s" stroke-width="12" stroke-linecap="round" filter="url(#glow)"></path>' % NEON
    over = pop_text("VON VORNE", 540, 1230, 140, t, T["vorne"], "#ff2a3d", glow=True)
    return s, (500, 500, 1.3), over


def livingroom(t, ghost=0.0):
    s = '<rect x="-2000" y="-2000" width="5080" height="5000" fill="url(#bgBlue)"></rect>'
    if ghost > 0:
        s += '<g opacity="%s">%s</g>' % (f(ghost), rack(t, 0.6, t * 2, "scream", executioner=True))
    s += '<rect x="160" y="520" width="560" height="160" rx="26" fill="#2a3346"></rect><rect x="150" y="430" width="90" height="250" rx="26" fill="#323c52"></rect>'
    s += '<rect x="640" y="430" width="90" height="250" rx="26" fill="#323c52"></rect><rect x="160" y="680" width="20" height="70" fill="#1a1d24"></rect><rect x="700" y="680" width="20" height="70" fill="#1a1d24"></rect>'
    tap = 10 * max(0, math.sin(t * 10))
    P = dict(head=(420, 360), neck=(420, 405), shoulder=(420, 412), hip=(440, 560), knee=(560, 560), knee2=(565, 550),
             ankle=(580, 745 - tap), ankle2=(600, 740), elbow=(470, 500), hand=(520, 455), elbow2=(480, 490), hand2=(525, 448), foot=14)
    s += person(P, "modern", 0, "stern", neon=False)
    s += ('<g transform="translate(560 420) rotate(-12)"><rect x="-34" y="-58" width="68" height="116" rx="10" fill="#0b0d12" stroke="#9fb6ff" stroke-width="3"></rect></g>')
    return s


def shot_today(t, t0, t1):
    u = t - t0
    ghost = 0.0 if t < T["folter2"] else 0.5 * ease((t - T["folter2"]) / 0.4)
    s = livingroom(t, ghost)
    dots = int(t * 4) % 4
    bubble = ('<g transform="translate(760 260)"><rect x="-130" y="-60" width="260" height="100" rx="40" fill="#e8ecf5"></rect>'
              '<path d="M-90 40 L -110 80 L -50 40 Z" fill="#e8ecf5"></path>%s</g>') % "".join(
        '<circle cx="%d" cy="-10" r="16" fill="%s"></circle>' % (-60 + i * 60, "#5a6478" if i < dots else "#b8c0d0") for i in range(3))
    over = pop_text("„SPANN MICH NICHT AUF DIE FOLTER“", 540, 1230, 66, t, T["folter2"], "#ff2a3d", glow=True) if t >= T["folter2"] else ""
    return s + bubble, (lerp(520, 560, ease(u / 5)), 450, 1.3 + 0.1 * ease(u / 5)), over


def shot_origin(t, t0, t1):
    u = t - t0
    k = ease(u / 1.4)
    s = '<g opacity="%s">%s</g><g opacity="%s">%s</g>' % (f(1 - k), livingroom(t, 0.5), f(k), dungeon(t) + rack(t, 0.6, t * 2, "scream"))
    return s, (lerp(500, 520, k), lerp(450, 540, k), lerp(1.3, 1.5, k))


def shot_end(t, t0, t1):
    s = '<rect x="-2000" y="-2000" width="5080" height="5000" fill="url(#bg)"></rect>' + wheel(540, 330, 170, t * 30)
    s += '<g transform="translate(540 650)">%s%s</g>' % (txt("Dunkle", 0, -90, 150, "#ff2a3d", "Pirata One", stroke=10), txt("Chronik", 0, 40, 150, "#ff2a3d", "Pirata One", stroke=10))
    if t >= T["naechstes"] - 0.1:
        k = back_out((t - T["naechstes"] + 0.1) / 0.3)
        out = ('<g transform="translate(540 1235) scale(%s)"><rect x="-380" y="-70" width="760" height="110" rx="14" fill="#000" opacity="0.7" stroke="#ff2a3d" stroke-width="5"></rect>'
               '<text x="0" y="12" font-family="Anton" font-size="62" text-anchor="middle" fill="#fff">TEIL 3: <tspan fill="#ff2a3d">DER PRANGER</tspan></text></g>') % f(max(0.01, k))
    else:
        out = pop_text("FOLGE @DUNKLE.CHRONIK", 540, 1230, 74, t, T["folge"], "#fff")
    return s, (540, 470, 1.1), out


SHOTS = [
    (0.0, shot_hook), (T["hexerei"] - 0.1, shot_accuse), (T["ob"] - 0.05, shot_egal), (T["denn"] - 0.05, shot_confess),
    (T["zuerst"] - 0.05, shot_tools), (T["das_nannte"] - 0.05, shot_territion), (T["du_nicht"] - 0.05, shot_refuse),
    (T["deine1"] - 0.05, shot_tie), (T["dann_dreht"] - 0.05, shot_crank), (T["deine_m"] - 0.05, shot_xray),
    (T["und_neben"] - 0.05, shot_scribe), (T["aber"] - 0.05, shot_worst), (T["ein_g"] - 0.05, shot_invalid),
    (T["am"] - 0.05, shot_nextday), (T["und_wenn"] - 0.05, shot_revoke), (T["und_heute"] - 0.05, shot_today),
    (T["jetzt"] - 0.05, shot_origin), (T["folge"] - 0.05, shot_end),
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
        if 0 <= t - ti < 0.2:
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
    out.append('<g transform="translate(%s %s) scale(%s) translate(%s %s)">%s</g>' % (f(540 + sx), f(900 + sy), f(z), f(-cx), f(-cy), world))
    out.append('<rect width="1080" height="1920" fill="url(#scan)"></rect><rect width="1080" height="1920" fill="url(#vig)"></rect>')
    # fade bottom for subtitle legibility
    out.append('<rect y="1300" width="1080" height="620" fill="url(#fadeB)"></rect>')
    fo = flash(t)
    if fo > 0:
        out.append('<rect width="1080" height="1920" fill="#ffe8e0" opacity="%s"></rect>' % f(fo))
    # chrome
    out.append('<rect x="0" y="0" width="%s" height="10" fill="#ff2a3d"></rect>' % f(1080 * t / DUR))
    out.append('<g transform="translate(60 170)"><rect x="0" y="-44" width="330" height="62" rx="8" fill="#c8102e"></rect>'
               '<text x="165" y="0" font-family="Inter" font-weight="800" font-size="30" letter-spacing="3" text-anchor="middle" fill="#fff">' + BADGE + '</text></g>')
    out.append(txt("@dunkle.chronik", 1020, 168, 30, "#E9DCC4", "Inter", "end", 6, 'font-weight="800"'))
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
