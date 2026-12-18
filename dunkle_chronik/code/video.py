"""Dunkle Chronik Nr. 01 - Das Rad. Writes one SVG per frame (JSON lines)."""
import json, math, sys, random
from lib import *

FPS = 30
W, H = 1080, 1920
WORDS = json.load(open(sys.argv[1]))
DUR = 69.33
OUT = sys.argv[2]


def wt(word, after=0.0, nth=1):
    """time of a word (first occurrence after `after`)."""
    n = 0
    for w in WORDS:
        if w["t"] >= after and w["w"].strip(",.").lower() == word.lower():
            n += 1
            if n == nth:
                return w["t"]
    raise KeyError(word)


T = {}
T["hast"] = 0.0
T["und1"] = wt("und")
T["dann1"] = wt("dann")
T["rad"] = wt("Rad", 6)
T["1532"] = wt("1532")
T["moerder"] = wt("Mörder")
T["geraedert1"] = wt("gerädert", 11)
T["henker"] = wt("Der", 13)
T["arme1"] = wt("Arme", 15)
T["unter"] = wt("Unter")
T["holz"] = wt("Holzklötze")
T["brechen"] = wt("brechen")
T["dann_hebt"] = wt("Dann", 22.5)
T["eisen"] = wt("Eisen")
T["und_laesst"] = wt("Und", 26.5)
T["fallen"] = wt("fallen")
T["schien"] = wt("Schienbeine")
T["dann_ober"] = wt("dann", 29.5)
T["ober"] = wt("Oberschenkel")
T["arme2"] = wt("Arme", 31)
T["ein_kn"] = wt("ein", 32.5)
T["das_nannte"] = wt("Das", 34.3)
T["von"] = wt("von", 35)
T["oben"] = wt("oben")
T["grausam"] = wt("grausamste")
T["war"] = wt("War")
T["traf"] = wt("traf")
T["hals"] = wt("Hals")
T["gnaden"] = wt("Gnadenstoß")
T["aber"] = wt("aber")
T["deine"] = wt("Deine", 45.5)
T["speichen"] = wt("Speichen")
T["das_rad2"] = wt("das", 49.5)
T["pfahl"] = wt("Pfahl")
T["fuer_alle"] = wt("für", 51.8)
T["kraehen"] = wt("Krähen")
T["manche"] = wt("Manche")
T["stunden"] = wt("stundenlang")
T["und_heute"] = wt("Und", 57)
T["geraedert2"] = wt("gerädert", 61)
T["jetzt"] = wt("Jetzt")
T["folge"] = wt("Folge")
T["naechstes"] = wt("Nächstes")

# impacts (time, strength) - used for shake / flash / sound
HIT_SCHIEN = T["fallen"] + 0.30
HIT_OBER = T["ober"] + 0.15
HIT_ARME = T["arme2"] + 0.10
RAPID = [T["ein_kn"] + 0.15 + i * 0.36 for i in range(5)]
HIT_HALS = T["hals"] + 0.05
IMPACTS = [(HIT_SCHIEN, 1.0), (HIT_OBER, 0.8), (HIT_ARME, 0.8)] + [(x, 0.45) for x in RAPID] + [(HIT_HALS, 1.0), (T["rad"] + 0.05, 0.7),
           (T["geraedert1"] + 0.1, 0.5), (T["gnaden"], 0.6)]
json.dump({"T": T, "impacts": IMPACTS}, open(OUT.replace(".jsonl", "_cues.json"), "w"), indent=1)

# ---------------- poses ----------------
V_LY = dict(head=(268, 672), neck=(300, 682), shoulder=(305, 684), hip=(470, 690), knee=(585, 690), knee2=(590, 680),
            ankle=(735, 700), ankle2=(738, 690), elbow=(230, 698), elbow2=(232, 688), hand=(150, 704), hand2=(152, 694), foot=0)
E_OVER = dict(head=(820, 395), neck=(812, 440), shoulder=(810, 448), hip=(800, 575), knee=(770, 655), knee2=(835, 660),
              ankle=(760, 738), ankle2=(850, 738), elbow=(745, 395), elbow2=(790, 378), hand=(690, 330), hand2=(760, 318), foot=-10, wx=715, wy=215)
E_LOW = dict(E_OVER, elbow=(780, 520), elbow2=(800, 515), hand=(735, 575), hand2=(760, 570), head=(822, 398), wx=700, wy=560)
E_STRIKE = dict(E_OVER, head=(765, 445), neck=(762, 485), shoulder=(762, 492), hip=(800, 590), knee=(765, 660), knee2=(840, 662),
                elbow=(700, 540), elbow2=(720, 530), hand=(665, 600), hand2=(690, 590), wx=650, wy=585)
E_WALK = dict(E_OVER, elbow=(790, 520), elbow2=(830, 520), hand=(780, 590), hand2=(840, 590))
TD = dict(head=(540, 190), neck=(540, 235), shoulder=(540, 245), hip=(540, 430), elbow=(440, 215), hand=(350, 170),
          elbow2=(640, 215), hand2=(730, 170), knee=(480, 560), ankle=(430, 690), knee2=(600, 560), ankle2=(650, 690), foot=0)
J = dict(head=(540, 300), neck=(540, 345), shoulder=(540, 355), hip=(540, 520), knee=(520, 640), knee2=(560, 640), ankle=(515, 745),
         ankle2=(565, 745), elbow=(470, 430), elbow2=(610, 430), hand=(500, 470), hand2=(580, 470), foot=0)
WOV0 = dict(head=(540, 250), neck=(540, 290), shoulder=(540, 298), hip=(540, 470), elbow=(450, 300), hand=(370, 300),
            elbow2=(630, 300), hand2=(710, 300), knee=(500, 590), ankle=(470, 690), knee2=(580, 590), ankle2=(610, 690), foot=0)
WOV1 = dict(WOV0, elbow=(440, 250), hand=(500, 180), elbow2=(640, 250), hand2=(580, 180), knee=(460, 560), ankle=(570, 640),
            knee2=(620, 560), ankle2=(510, 640))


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


def rad_set(t, extra_bg=True):
    s = [moon(560, 130)]
    if extra_bg:
        s.append(tree(960, 740, 1.0))
        s.append('<rect x="174" y="170" width="14" height="580" fill="#1f120a"></rect>')
        s.append(wheel(181, 170, 95, 0, sq=0.25, neon=True))
    s.append(ground(745))
    s.append(grass(748))
    s.append(torch(490, 560, t))
    s.append(embers(490, 560, t))
    s.append(fog(t, 700))
    s.append('<rect x="118" y="680" width="14" height="70" fill="#3a2214"></rect><rect x="752" y="680" width="14" height="70" fill="#3a2214"></rect>')
    s.append('<rect x="560" y="712" width="56" height="30" fill="#4a2c18" stroke="#1a0e08" stroke-width="3"></rect>'
             '<rect x="350" y="712" width="56" height="30" fill="#4a2c18" stroke="#1a0e08" stroke-width="3"></rect>')
    return "".join(s)


def victim_lying(expr="pain", jitter=0.0, t=0.0):
    P = dict(V_LY)
    for ti, st in IMPACTS:
        d = t - ti
        if 0 <= d < 0.5 and ti > 0.3:
            k = st * math.exp(-d * 7) * 22
            P["head"] = (P["head"][0], P["head"][1] - k)
            P["neck"] = (P["neck"][0], P["neck"][1] - k * 0.7)
            P["hand"] = (P["hand"][0], P["hand"][1] - k * 0.6)
            P["knee"] = (P["knee"][0], P["knee"][1] - k * 0.8)
            expr = "scream"
    if jitter:
        P = shift_pose(P, math.sin(t * 60) * jitter, math.cos(t * 47) * jitter)
    return (person(P, "victim", face_rot=-90, expr=expr)
            + '<path d="M128 700 L 148 704 M 755 696 L 740 698" stroke="#c9a46a" stroke-width="5"></path>')


def exec_with_wheel(P, rot=0.0):
    return wheel(P["wx"], P["wy"], 110, rot) + person(P, "exec")


def shot_hook(t, t0, t1):
    # flash-forward: the wheel crashes down
    u = t - t0
    k = ease_in(u / 0.55)
    P = lerp_pose(E_OVER, E_STRIKE, k)
    s = sky_bg() + rad_set(t) + victim_lying("scream" if u > 0.55 else "fear", 3 if u > 0.55 else 0, t) + exec_with_wheel(P, u * 40)
    s += impact_star(660, 690, (u - 0.55) / 0.5, 90)
    if u > 0.55:
        s += crack(650, 690, 1.4) + crack(600, 690, 1.0, 40)
    z = 1.25 + 0.5 * ease(u / 1.8)
    return s, (600, 560, z)


def shot_reich(t, t0, t1):
    u = t - t0
    s = sky_bg() + moon(820, 120, 50) + houses(620) + '<rect x="-600" y="620" width="2300" height="800" fill="#0d0606"></rect>'
    s += neon_path("M-600 620 L 1700 620", 2)
    # banner
    k = back_out(u / 0.4)
    s += ('<g transform="translate(540 800) scale(%s)"><rect x="-330" y="-70" width="660" height="140" rx="10" fill="url(#parch)" stroke="#5a3a1a" stroke-width="6"></rect>'
          '<text x="0" y="-12" font-family="Pirata One" font-size="58" text-anchor="middle" fill="#2a1208">Heiliges Römisches</text>'
          '<text x="0" y="48" font-family="Pirata One" font-size="58" text-anchor="middle" fill="#7a0d16">Reich</text></g>') % f(max(0.01, k))
    # crown
    s += '<g transform="translate(540 655)">%s</g>' % neon_path("M-50 20 L-50 -20 L-25 0 L0 -35 L25 0 L50 -20 L50 20 Z", 5, color="#ffcc55")
    return s, (540 + 40 * u, 560, 1.05 + 0.05 * u)


def shot_rad_reveal(t, t0, t1):
    u = t - t0
    rot = 0 if t < T["rad"] else (t - T["rad"]) * 160 * math.exp(-(t - T["rad"]) * 1.3)
    s = sky_bg() + rad_set(t, extra_bg=False) + wheel(560, 520, 200, rot) + person(dict(E_WALK, head=(820, 395)), "exec")
    z = 1.1 + 0.25 * ease(u / 2.5)
    out = ""
    if t >= T["rad"]:
        out = pop_text("DAS RAD", 540, 1200, 230, t, T["rad"], "#ff2a3d", "Pirata One", glow=True)
    return s, (600, 480, z), out


def book(t, left_inner, right_inner, k=1.0):
    return ('<g transform="translate(540 430) scale(%s)">'
            '<path d="M-420 -250 Q -210 -290 0 -250 L 0 260 Q -210 220 -420 260 Z" fill="url(#parch)" stroke="#5a3a1a" stroke-width="6"></path>'
            '<path d="M420 -250 Q 210 -290 0 -250 L 0 260 Q 210 220 420 260 Z" fill="url(#parch)" stroke="#5a3a1a" stroke-width="6"></path>'
            '<path d="M-420 -250 Q -210 -290 0 -250 L 0 260 Q -210 220 -420 260 Z M420 -250 Q 210 -290 0 -250 L 0 260 Q 210 220 420 260 Z" fill="none" stroke="%s" stroke-width="4" filter="url(#glow)"></path>'
            '<line x1="0" y1="-250" x2="0" y2="260" stroke="#5a3a1a" stroke-width="6"></line>'
            '<g transform="translate(-210 0)">%s</g><g transform="translate(210 0)">%s</g></g>') % (f(k), NEON, left_inner, right_inner)


def lines_block(n=7, y0=-60, w=300):
    return "".join('<path d="M%s %s q 40 -8 80 0 t 80 0 t 80 0" stroke="#6a5030" stroke-width="5" fill="none" opacity="0.7"></path>' % (f(-w / 2), f(y0 + i * 34)) for i in range(n))


def shot_law(t, t0, t1):
    u = t - t0
    left = ('<text x="0" y="-110" font-family="Pirata One" font-size="46" text-anchor="middle" fill="#2a1208">Anno</text>'
            '<text x="0" y="40" font-family="Anton" font-size="170" text-anchor="middle" fill="#7a0d16">1532</text>' + lines_block(3, 110, 260))
    right = ('<text x="0" y="-170" font-family="Pirata One" font-size="40" text-anchor="middle" fill="#2a1208">Constitutio</text>'
             '<text x="0" y="-125" font-family="Pirata One" font-size="40" text-anchor="middle" fill="#2a1208">Criminalis Carolina</text>'
             + lines_block(6, -70, 300))
    stamp = ""
    if t >= T["moerder"]:
        right = right.replace(lines_block(6, -70, 300), lines_block(2, -70, 300))
        right += '<text x="0" y="40" font-family="Pirata One" font-size="64" text-anchor="middle" fill="#2a1208">Mörder</text>'
        right += '<text x="0" y="90" font-family="Anton" font-size="44" text-anchor="middle" fill="#2a1208">↓</text>'
    if t >= T["geraedert1"]:
        k = clamp((t - T["geraedert1"]) / 0.15)
        sc = 2.2 - 1.2 * ease_out(k)
        stamp = ('<g transform="translate(0 165) rotate(-8) scale(%s)" opacity="%s"><rect x="-150" y="-50" width="300" height="100" rx="8" fill="none" stroke="#c8102e" stroke-width="10"></rect>'
                 '<text x="0" y="30" font-family="Anton" font-size="80" text-anchor="middle" fill="#c8102e">GERÄDERT</text></g>') % (f(sc), f(0.3 + 0.7 * k))
        right += stamp
    s = sky_bg() + book(t, left, right, back_out(u / 0.35))
    focus = (420, 430, 1.25 + 0.06 * u) if t < T["moerder"] else (700, 470, 1.45 + 0.05 * (t - T["moerder"]))
    return s, focus


def shot_bind(t, t0, t1):
    u = t - t0
    # executioner walks in from the right, ropes tighten
    k = ease(u / 1.6)
    P = shift_pose(E_WALK, 260 * (1 - k), 0)
    P["ankle"] = (P["ankle"][0] + 20 * math.sin(u * 9) * (1 - k), P["ankle"][1])
    s = sky_bg() + rad_set(t) + victim_lying("fear") + person(P, "exec")
    rope = ease(u / 1.2)
    s += '<path d="M125 690 L %s %s" stroke="#d8b878" stroke-width="6"></path>' % (f(lerp(125, 150, rope)), f(lerp(690, 704, rope)))
    return s, (lerp(700, 420, ease(u / 2.4)), 600, 1.5)


def topdown(t, bones=None, arrow=None):
    s = '<rect x="-2000" y="-2000" width="5080" height="5000" fill="#1a0d07"></rect>'
    random.seed(4)
    for i in range(60):
        s += '<circle cx="%d" cy="%d" r="%d" fill="#26140a"></circle>' % (random.randint(-200, 1280), random.randint(-300, 1100), random.randint(4, 14))
    for (x, y) in [(330, 160), (750, 160), (420, 720), (660, 720)]:
        s += '<circle cx="%d" cy="%d" r="16" fill="#4a2c18" stroke="#1a0e08" stroke-width="4"></circle>' % (x, y)
    s += ('<path d="M330 160 L350 170 M750 160 L730 170 M420 720 L430 690 M660 720 L650 690" stroke="#d8b878" stroke-width="6"></path>')
    s += person(TD, "victim", 0, "pain")
    return s


BONES = [("ankle", "knee"), ("ankle2", "knee2"), ("knee", "hip"), ("knee2", "hip"), ("hand", "elbow"), ("hand2", "elbow2"), ("elbow", "shoulder"), ("elbow2", "shoulder")]


def bone_overlay(t, t_start, step, P=TD):
    s = ""
    for i, (a, b) in enumerate(BONES):
        p, q = P[a], P[b]
        if b == "hip":
            q = (P["hip"][0] + (-22 if a == "knee" else 22), P["hip"][1] + 10)
        if b == "shoulder":
            q = (P["shoulder"][0] + (-28 if a == "elbow" else 28), P["shoulder"][1])
        tb = t_start + i * step
        broken = t >= tb
        col = "#ff2a3d" if broken else BONE
        s += '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="9" stroke-linecap="round" filter="url(#glow)" opacity="0.95"></line>' % (
            f(p[0]), f(p[1]), f(q[0]), f(q[1]), col)
        if broken:
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            s += crack(mx, my, 0.9)
            s += impact_star(mx, my, (t - tb) / 0.35, 45)
    return s


def shot_spread(t, t0, t1):
    u = t - t0
    s = topdown(t)
    for i, (x, y, tx, ty) in enumerate([(330, 160, 350, 170), (750, 160, 730, 170), (420, 720, 430, 690), (660, 720, 650, 690)]):
        k = ease((u - 0.25 * i) / 0.4)
        s += '<path d="M%d %d L %s %s" stroke="%s" stroke-width="5" filter="url(#glow)" opacity="%s"></path>' % (x, y, f(tx), f(ty), NEON, f(k))
    return s, (540, 430, 1.25 - 0.1 * ease(u / 2.4))


def shot_blocks(t, t0, t1):
    u = t - t0
    s = sky_bg() + moon(560, 130) + ground(745) + torch(490, 560, t)
    k1 = ease(u / 0.8)
    k2 = ease((u - 0.9) / 0.8)
    s += victim_lying("fear")
    s += '<rect x="%s" y="712" width="56" height="30" fill="#4a2c18" stroke="%s" stroke-width="4" filter="url(#glow)"></rect>' % (f(lerp(1000, 560, k1)), NEON)
    s += '<rect x="%s" y="712" width="56" height="30" fill="#4a2c18" stroke="%s" stroke-width="4" filter="url(#glow)"></rect>' % (f(lerp(-200, 350, k2)), NEON)
    out = ""
    if t >= T["brechen"]:
        s += bolt(560, 650, 1.4) + bolt(380, 650, 1.4)
        out = pop_text("DAMIT SIE BRECHEN", 540, 1220, 84, t, T["brechen"], "#ff2a3d")
    cam = (lerp(620, 470, ease(u / 3.5)), 680, 2.0)
    return s, cam, out


def shot_lift(t, t0, t1):
    u = t - t0
    k = ease((u - 0.3) / 1.6)
    P = lerp_pose(E_LOW, E_OVER, k)
    s = sky_bg() + rad_set(t) + victim_lying("fear") + exec_with_wheel(P, 0)
    out = ""
    if t >= T["eisen"]:
        s += '<circle cx="%s" cy="%s" r="122" fill="none" stroke="#fff" stroke-width="3" opacity="%s" stroke-dasharray="40 700" stroke-dashoffset="%s"></circle>' % (
            f(P["wx"]), f(P["wy"]), f(0.9), f(-(t - T["eisen"]) * 900))
        out = pop_text("EISEN", 540, 1220, 150, t, T["eisen"], "#d0d0d0", glow=True)
        return s, (715, 260, 2.1), out
    return s, (lerp(760, 720, k), lerp(560, 380, k), 1.35), out


def shot_drop(t, t0, t1):
    u = t - t0
    hit = HIT_SCHIEN
    k = ease_in((t - (hit - 0.3)) / 0.3)
    P = lerp_pose(E_OVER, E_STRIKE, k)
    after = t >= hit
    s = sky_bg() + rad_set(t) + victim_lying("scream" if after else "fear", 3 if after else 0, t) + exec_with_wheel(P, 0)
    if after:
        s += crack(650, 690, 1.4) + crack(610, 693, 1.0, 40)
    s += impact_star(660, 690, (t - hit) / 0.5, 100)
    cam = (640, 540, 1.3) if t < T["schien"] else (650, 690, 2.6)
    return s, cam


def falling_wheel_closeup(t, hit, tx, ty, label):
    k = ease_in((t - (hit - 0.28)) / 0.28)
    wy = lerp(ty - 600, ty - 110, k) if t < hit else ty - 110 + 6 * math.sin((t - hit) * 40) * math.exp(-(t - hit) * 6)
    s = wheel(tx - 10, wy, 110, 0)
    s += impact_star(tx, ty, (t - hit) / 0.45, 90)
    return s


def shot_ober(t, t0, t1):
    s = sky_bg() + rad_set(t) + victim_lying("scream", 2, t)
    s += crack(650, 690, 1.4)
    if t >= HIT_OBER:
        s += crack(525, 688, 1.3)
    s += falling_wheel_closeup(t, HIT_OBER, 527, 690, "")
    return s, (530, 640, 2.2)


def shot_arme(t, t0, t1):
    s = sky_bg() + rad_set(t) + victim_lying("scream", 2, t)
    s += crack(650, 690, 1.4) + crack(525, 688, 1.3)
    if t >= HIT_ARME:
        s += crack(195, 700, 1.2)
    s += falling_wheel_closeup(t, HIT_ARME, 195, 700, "")
    return s, (240, 640, 2.2)


def counter(t):
    n = sum(1 for x in [HIT_SCHIEN, HIT_OBER, HIT_ARME] + RAPID if t >= x)
    if n == 0 or t > T["das_nannte"] + 0.1:
        return ""
    last = max(x for x in [HIT_SCHIEN, HIT_OBER, HIT_ARME] + RAPID if t >= x)
    k = back_out((t - last) / 0.18)
    return ('<g transform="translate(540 380)"><rect x="-230" y="-62" width="460" height="92" rx="12" fill="#000" opacity="0.6" stroke="#ff2a3d" stroke-width="4"></rect>'
            '<text x="-30" y="10" font-family="Anton" font-size="56" text-anchor="middle" fill="#E9DCC4">KNOCHEN:</text>'
            '<g transform="translate(150 12) scale(%s)"><text x="0" y="0" font-family="Anton" font-size="76" text-anchor="middle" fill="#ff2a3d">%d</text></g></g>') % (f(max(0.01, k)), n)


def shot_bones(t, t0, t1):
    u = t - t0
    s = topdown(t) + bone_overlay(t, RAPID[0] - 1.0, 0.18)
    return s, (540, 430, 1.2)


def shot_vonunten(t, t0, t1):
    u = t - t0
    s = topdown(t) + bone_overlay(t, -10, 0)
    # arrow from feet to head
    kk = ease((t - T["von"]) / 1.4)
    y = lerp(760, 160, kk)
    s += neon_path("M 790 760 L 790 %s" % f(y), 12)
    s += '<path d="M 760 %s L 790 %s L 820 %s" fill="none" stroke="%s" stroke-width="12" stroke-linecap="round" filter="url(#glow)"></path>' % (f(y + 30), f(y), f(y + 30), NEON)
    out = pop_text("VON UNTEN", 540, 1230, 110, t, T["von"], "#fff") if t < T["oben"] else pop_text("NACH OBEN", 540, 1230, 110, t, T["oben"], "#fff")
    if t >= T["grausam"]:
        out = pop_text("DIE GRAUSAMSTE FORM", 540, 1230, 92, t, T["grausam"], "#ff2a3d", glow=True)
    return s, (560, 440, 1.15), out


def shot_judge(t, t0, t1):
    u = t - t0
    s = sky_bg() + '<rect x="-600" y="745" width="2300" height="900" fill="#070404"></rect>' + neon_path("M-600 745 L1700 745", 3)
    # court: two pillars
    for x in (220, 860):
        s += '<rect x="%d" y="140" width="70" height="605" fill="#160a08"></rect>' % (x - 35) + neon_path("M%d 745 L%d 140 M%d 745 L%d 140" % (x - 35, x - 35, x + 35, x + 35), 3, 'opacity="0.6"')
    P = dict(J)
    s += person(P, "judge", 0, "stern")
    # white staff (breaks at "gnädig")
    tb = wt("gnädig")
    if t < tb:
        s += '<line x1="440" y1="470" x2="640" y2="470" stroke="#f4efe6" stroke-width="12" stroke-linecap="round"></line>'
    else:
        a = 25 * ease((t - tb) / 0.25)
        s += '<g transform="rotate(%s 500 470)"><line x1="430" y1="470" x2="540" y2="470" stroke="#f4efe6" stroke-width="12" stroke-linecap="round"></line></g>' % f(-a)
        s += '<g transform="rotate(%s 580 470)"><line x1="540" y1="470" x2="650" y2="470" stroke="#f4efe6" stroke-width="12" stroke-linecap="round"></line></g>' % f(a)
        s += impact_star(540, 470, (t - tb) / 0.4, 40)
    return s, (540, 380, 1.55 + 0.1 * u)


def shot_hals(t, t0, t1):
    u = t - t0
    s = topdown(t)
    kk = ease(u / 0.8)
    y = lerp(-60, 215, kk)
    s += neon_path("M 790 -60 L 790 %s" % f(y), 12)
    s += '<path d="M 760 %s L 790 %s L 820 %s" fill="none" stroke="%s" stroke-width="12" stroke-linecap="round" filter="url(#glow)"></path>' % (f(y - 30), f(y), f(y - 30), NEON)
    s += falling_wheel_closeup(t, HIT_HALS, 540, 240, "")
    out = ""
    if t >= T["gnaden"]:
        out = pop_text("GNADENSTOSS", 540, 1230, 120, t, T["gnaden"], "#ff2a3d", glow=True)
    blackout = ""
    if HIT_HALS <= t < T["gnaden"]:
        blackout = '<rect x="-2000" y="-2000" width="5080" height="5000" fill="#000" opacity="%s"></rect>' % f(0.75 * (1 - (t - HIT_HALS) / (T["gnaden"] - HIT_HALS)))
    return s + blackout, (540, 330, 1.35), out


def shot_worst(t, t0, t1):
    u = t - t0
    s = sky_bg() + rad_set(t) + victim_lying("pain", 1.5, t)
    s += crack(650, 690, 1.4) + crack(525, 688, 1.3) + crack(195, 700, 1.2)
    z = 2.4 + 0.9 * ease(u / 2.0)
    return s, (290, 660, z)


def wheel_front(t, k_weave):
    P = lerp_pose(WOV0, WOV1, k_weave)
    s = wheel(540, 440, 270, 0)
    s += person(P, "victim", 0, "pain")
    # spokes over the limbs (woven look)
    for a in (35, 145, 215, 325):
        r = math.radians(a)
        s += '<line x1="540" y1="440" x2="%s" y2="%s" stroke="#3a2214" stroke-width="12" opacity="%s"></line>' % (
            f(540 + 270 * math.cos(r)), f(440 + 270 * math.sin(r)), f(k_weave))
    return s


def shot_weave(t, t0, t1):
    u = t - t0
    k = ease((t - T["speichen"] + 0.4) / 1.4)
    s = sky_bg() + moon(860, 120, 46) + wheel_front(t, k)
    return s, (540, 440, 1.35 + 0.08 * u)


def pole_scene(t, top_y, crows=0, crowd=False):
    s = sky_bg() + moon(700, 160, 70) + houses(860)
    s += '<rect x="-600" y="860" width="2300" height="900" fill="#0d0606"></rect>'
    s += '<rect x="533" y="%s" width="14" height="%s" fill="#1f120a"></rect>' % (f(top_y), f(900 - top_y))
    s += wheel(540, top_y, 130, 0, sq=0.28)
    # body on top of the wheel, limbs hanging over the rim
    s += ('<g transform="translate(540 %s)">' % f(top_y - 22)) + two_pass(
        capsule((-80, 0), (70, 0), 30, 26, SHIRT) + capsule((-110, 4), (-80, 0), 26, 26, SKIN)
        + capsule((70, 0), (140, 30), 16, 11, PANTS) + capsule((60, 6), (135, 50), 16, 11, PANTS_D)
        + capsule((-40, 8), (-120, 50), 12, 9, SKIN) + capsule((-20, 4), (-95, 60), 12, 9, SKIN_D)) + "</g>"
    for i in range(crows):
        a = t * 1.6 + i * 2 * math.pi / max(1, crows)
        s += crow(540 + 190 * math.cos(a), top_y - 120 + 50 * math.sin(a), 1.1, t * 9 + i)
    if crowd:
        for x, y in [(330, 800), (760, 790), (180, 830), (900, 830)]:
            C = dict(head=(x, y), neck=(x, y + 40), shoulder=(x, y + 50), hip=(x, y + 180), knee=(x - 10, y + 240), knee2=(x + 10, y + 240),
                     ankle=(x - 10, y + 300), ankle2=(x + 10, y + 300), elbow=(x - 50, y + 110), elbow2=(x + 50, y + 110), hand=(x - 50, y + 170), hand2=(x + 50, y + 170))
            s += person(C, "crowd")
    return s


def shot_pole(t, t0, t1):
    u = t - t0
    top = lerp(860, 330, ease(u / 1.8))
    return pole_scene(t, top), (540, lerp(700, 480, ease(u / 1.8)), 1.05)


def shot_crows(t, t0, t1):
    u = t - t0
    n = 0 if t < T["kraehen"] - 0.4 else 5
    s = pole_scene(t, 330, n, crowd=True)
    return s, (540, 560 - 40 * ease(u / 2.5), 0.95 + 0.08 * u)


def hourglass(x, y, k):
    top = 1 - k
    s = ('<g transform="translate(%s %s)">' % (f(x), f(y)))
    s += '<rect x="-110" y="-200" width="220" height="24" rx="6" fill="#4a2c18"></rect><rect x="-110" y="176" width="220" height="24" rx="6" fill="#4a2c18"></rect>'
    s += '<path d="M-90 -176 L90 -176 L10 0 L90 176 L-90 176 L-10 0 Z" fill="#ffffff10" stroke="%s" stroke-width="5" filter="url(#glow)"></path>' % NEON
    s += '<path d="M%s %s L%s %s L0 -4 Z" fill="#d9b46a"></path>' % (f(-90 * top), f(-176 + 176 * (1 - top)), f(90 * top), f(-176 + 176 * (1 - top)))
    hb = 176 * k
    s += '<path d="M-90 176 L90 176 L%s %s L%s %s Z" fill="#d9b46a"></path>' % (f(90 - 80 * k * 0.9), f(176 - hb * 0.9), f(-90 + 80 * k * 0.9), f(176 - hb * 0.9))
    s += '<line x1="0" y1="0" x2="0" y2="176" stroke="#d9b46a" stroke-width="3"></line></g>'
    return s


def shot_hours(t, t0, t1):
    u = t - t0
    s = sky_bg() + moon(lerp(200, 900, u / 3), lerp(200, 120, u / 3), 50) + houses(860) + '<rect x="-600" y="860" width="2300" height="900" fill="#0d0606"></rect>'
    s += '<rect x="833" y="330" width="14" height="570" fill="#1f120a"></rect>' + wheel(840, 330, 100, 0, sq=0.28)
    s += hourglass(400, 520, clamp(u / 2.6))
    out = pop_text("STUNDENLANG", 540, 1230, 120, t, T["stunden"], "#ff2a3d", glow=True) if t >= T["stunden"] else ""
    return s, (540, 520, 1.15), out


def bedroom(t, ghost=0.0):
    s = sky_bg(True)
    # window with dawn
    s += '<rect x="640" y="120" width="260" height="300" fill="#2b3e66" stroke="#0b0f18" stroke-width="16"></rect><line x1="770" y1="120" x2="770" y2="420" stroke="#0b0f18" stroke-width="10"></line>'
    if ghost > 0:
        s += '<g opacity="%s">%s</g>' % (f(ghost), wheel(420, 380, 300, t * 40))
    s += '<rect x="80" y="560" width="900" height="120" rx="20" fill="#2a2f3a"></rect><rect x="80" y="680" width="30" height="80" fill="#1a1d24"></rect><rect x="950" y="680" width="30" height="80" fill="#1a1d24"></rect>'
    s += '<rect x="100" y="510" width="200" height="70" rx="30" fill="#d8dde8"></rect>'
    P = dict(head=(200, 500), neck=(240, 520), shoulder=(245, 522), hip=(470, 540), knee=(640, 545), knee2=(645, 535), ankle=(860, 550), ankle2=(865, 540),
             elbow=(330, 560), elbow2=(335, 550), hand=(420, 540), hand2=(425, 530), foot=0)
    s += person(P, "modern", -90, "tired", neon=False)
    s += '<path d="M330 500 Q 600 470 960 520 L 980 600 L 320 600 Z" fill="#5a7aa0" stroke="#3b5578" stroke-width="4"></path>'
    # phone alarm
    s += ('<g transform="translate(860 440) rotate(-8) scale(0.8)"><rect x="-60" y="-100" width="120" height="200" rx="16" fill="#0b0d12" stroke="#9fb6ff" stroke-width="4"></rect>'
          '<text x="0" y="10" font-family="Anton" font-size="44" text-anchor="middle" fill="#cfe0ff">07:00</text></g>')
    return s


def shot_today(t, t0, t1):
    u = t - t0
    ghost = 0.0 if t < T["geraedert2"] else 0.55 * ease((t - T["geraedert2"]) / 0.4)
    s = bedroom(t, ghost)
    out = ""
    if t >= T["geraedert2"]:
        out = pop_text("„WIE GERÄDERT“", 540, 1230, 110, t, T["geraedert2"], "#ff2a3d", glow=True)
    return s, (lerp(420, 380, ease(u / 5)), 500, 1.35 + 0.15 * ease(u / 5)), out


def shot_origin(t, t0, t1):
    u = t - t0
    k = ease(u / 1.6)
    s = '<g opacity="%s">%s</g><g opacity="%s">%s</g>' % (f(1 - k), bedroom(t, 0.55), f(k), sky_bg() + rad_set(t) + victim_lying("pain") + exec_with_wheel(E_OVER))
    return s, (lerp(400, 560, k), lerp(500, 480, k), 1.3)


def shot_end(t, t0, t1):
    u = t - t0
    s = sky_bg() + wheel(540, 330, 170, t * 30)
    s += '<g transform="translate(540 650)">%s%s</g>' % (txt("Dunkle", 0, -90, 150, "#ff2a3d", "Pirata One", stroke=10), txt("Chronik", 0, 40, 150, "#ff2a3d", "Pirata One", stroke=10))
    out = ""
    if t >= T["naechstes"] - 0.1:
        k = back_out((t - T["naechstes"] + 0.1) / 0.3)
        out = ('<g transform="translate(540 1235) scale(%s)"><rect x="-380" y="-70" width="760" height="110" rx="14" fill="#000" opacity="0.7" stroke="#ff2a3d" stroke-width="5"></rect>'
               '<text x="0" y="12" font-family="Anton" font-size="62" text-anchor="middle" fill="#fff">TEIL 2: <tspan fill="#ff2a3d">DIE STRECKBANK</tspan></text></g>') % f(max(0.01, k))
    else:
        out = pop_text("FOLGE @DUNKLE.CHRONIK", 540, 1230, 74, t, T["folge"], "#fff")
    return s, (540, 470, 1.1), out


SHOTS = [
    (0.0, shot_hook), (T["und1"] - 0.05, shot_reich), (T["dann1"] - 0.05, shot_rad_reveal), (T["1532"] - 0.15, shot_law),
    (T["henker"] - 0.05, shot_bind), (T["arme1"] - 0.1, shot_spread), (T["unter"] - 0.1, shot_blocks), (T["dann_hebt"] - 0.05, shot_lift),
    (T["und_laesst"] - 0.05, shot_drop), (T["dann_ober"] - 0.05, shot_ober), (T["dann_ober"] + (T["arme2"] - T["dann_ober"]) * 0.55, shot_arme),
    (T["ein_kn"] - 0.05, shot_bones), (T["das_nannte"] - 0.05, shot_vonunten), (T["war"] - 0.05, shot_judge), (T["traf"] - 0.05, shot_hals),
    (T["aber"] - 0.05, shot_worst), (T["deine"] - 0.05, shot_weave), (T["das_rad2"] - 0.05, shot_pole), (T["fuer_alle"] - 0.05, shot_crows),
    (T["manche"] - 0.05, shot_hours), (T["und_heute"] - 0.05, shot_today), (T["jetzt"] - 0.05, shot_origin), (T["folge"] - 0.05, shot_end),
]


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
               '<text x="165" y="0" font-family="Inter" font-weight="800" font-size="30" letter-spacing="3" text-anchor="middle" fill="#fff">FOLTER NR. 01</text></g>')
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
