
# ================= Wasserprobe shots — x-ray style, close framing =================
KEY = {w.lower() for w in ["schwimmst", "Hexe", "SINKST", "STIRBST", "Wasser", "Deutschland", "1630", "Nachbarin", "Hexe!", "fesseln", "rechte",
                           "linken", "linke", "rechten", "Seil", "Bauch", "Fluss", "hinein", "Eiskaltes", "schwimmen", "atmen", "Dorf", "sinkst",
                           "Schlimmste", "Sinkst", "unschuldig", "ertrunken", "Schwimmst", "verbrannt", "Regel", "einfach"]}
CHUNKS = make_chunks()

SURF = 700          # water surface y
BANK_X = 260        # river bank edge (land at x < BANK_X)
DEFS14 = ('<defs><linearGradient id="wDeep" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b6a8a"></stop><stop offset="0.45" stop-color="#0b3346"></stop><stop offset="1" stop-color="#020a10"></stop></linearGradient>'
          '<linearGradient id="wSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0c22"></stop><stop offset="1" stop-color="#4a2a4a"></stop></linearGradient>'
          '<radialGradient id="wLight" cx="50%" cy="0%" r="80%"><stop offset="0" stop-color="#bfefff" stop-opacity="0.55"></stop><stop offset="1" stop-color="#bfefff" stop-opacity="0"></stop></radialGradient></defs>')


def curled(x, y, face=1, sway=0.0):
    """hog-tied crouch: right hand to left foot, left hand to right foot (crossed). hip at (x,y)."""
    s = sway
    P = {"hip": (x, y), "neck": (x + 40 * face, y - 160), "shoulder": (x + 38 * face, y - 145), "head": (x + 78 * face + 4 * s, y - 214),
         "knee": (x + 110 * face, y - 40 + 4 * s), "ankle": (x + 40 * face, y + 70), "knee2": (x + 96 * face, y - 30 - 4 * s), "ankle2": (x + 22 * face, y + 74),
         "elbow": (x + 64 * face, y - 60), "hand": (x + 30 * face, y + 64), "elbow2": (x + 30 * face, y - 64), "hand2": (x + 44 * face, y + 62)}
    return P


def victim(t, x, y, expr="scream", face=1, s=1.0, sway=1.0, glow_bind=0.0, belly=True, bub=True, tilt=0.0):
    P = curled(0, 0, face, math.sin(t * 6) * sway)
    body = character(P, face, "victim", expr, t=t, dress=True)
    # crossed ropes hand->foot
    ha, a2 = P["hand"], P["ankle2"]; hb, a1 = P["hand2"], P["ankle"]
    col = "#d8b070"
    for (p, q) in ((ha, a2), (hb, a1)):
        if glow_bind > 0:
            body += '<path d="M%s %s L %s %s" stroke="#ff2a3d" stroke-width="16" opacity="%s" filter="url(#glow)"></path>' % (f(p[0]), f(p[1]), f(q[0]), f(q[1]), f(glow_bind))
        body += '<path d="M%s %s L %s %s" stroke="%s" stroke-width="7" stroke-dasharray="10 4"></path>' % (f(p[0]), f(p[1]), f(q[0]), f(q[1]), col)
    if belly:
        hx, hy = P["hip"]; nx, ny = P["neck"]
        bx, by = (hx * 0.7 + nx * 0.3), (hy * 0.7 + ny * 0.3)
        body += '<ellipse cx="%s" cy="%s" rx="44" ry="14" fill="none" stroke="%s" stroke-width="8"></ellipse>' % (f(bx), f(by), col)
    o = '<g transform="translate(%s %s) rotate(%s) scale(%s)">%s</g>' % (f(x), f(y), f(tilt), f(s), body)
    hx, hy = P["head"]
    ar = math.radians(tilt)
    gx = x + s * (hx * math.cos(ar) - hy * math.sin(ar)); gy = y + s * (hx * math.sin(ar) + hy * math.cos(ar))
    bx = x + s * (0.7 * 0 + 0.3 * P["neck"][0]); by = y + s * (0.3 * P["neck"][1])
    if bub:
        o += bubbles(t, gx + 30 * face * s, gy + 10 * s, 16, 5, 30 * s, 220)
    return o, (gx, gy), (bx, by)


def underwater(t, light=1.0):
    r = random.Random(7)
    o = [DEFS14, '<rect x="-1500" y="-1500" width="4080" height="%s" fill="url(#wSky)"></rect>' % (1500 + SURF)]
    o.append('<rect x="-1500" y="%s" width="4080" height="4000" fill="url(#wDeep)"></rect>' % SURF)
    o.append('<ellipse cx="540" cy="%s" rx="1100" ry="900" fill="url(#wLight)" opacity="%s"></ellipse>' % (SURF, f(light)))
    for i in range(9):
        x = -200 + i * 180 + 50 * math.sin(t * 0.6 + i)
        o.append('<path d="M%s %s L %s %s L %s 2600 L %s 2600 Z" fill="#bfefff" opacity="%s"></path>' % (f(x), SURF, f(x + 60), SURF, f(x + 260), f(x + 120), f(0.05 * light)))
    for i in range(60):
        x = r.uniform(-400, 1500); y0 = r.uniform(SURF, 2400)
        y = SURF + (y0 - SURF - t * 30 * r.uniform(0.5, 1.5)) % (2400 - SURF)
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#bfefff" opacity="0.25"></circle>' % (f(x), f(y), f(r.uniform(1, 3.5))))
    # river bed weeds
    for i in range(16):
        x = -300 + i * 110
        sw = 25 * math.sin(t * 1.5 + i)
        o.append('<path d="M%s 2300 Q %s 2150 %s %s" stroke="#1d5a3a" stroke-width="10" fill="none" stroke-linecap="round"></path>' % (x, f(x + sw), f(x + sw * 1.6), 2000 + (i * 37) % 120))
    return "".join(o)


def surface(t, op=0.35):
    d = "M-1500 %s " % SURF + " ".join("L %s %s" % (x, f(SURF + 8 * math.sin(x / 50 + t * 3))) for x in range(-800, 1900, 30)) + " L 2600 4000 L -1500 4000 Z"
    line = "M-800 %s " % SURF + " ".join("L %s %s" % (x, f(SURF + 8 * math.sin(x / 50 + t * 3))) for x in range(-800, 1900, 30))
    return '<path d="%s" fill="#0a3a52" opacity="%s"></path><path d="%s" fill="none" stroke="#d8f4ff" stroke-width="5" opacity="0.85"></path>' % (d, f(op), line)


def rope_up(x, y, top_x=None, glow=0.0):
    tx = x - 40 if top_x is None else top_x
    o = ''
    if glow:
        o += '<path d="M%s %s Q %s %s %s %s" stroke="#ff2a3d" stroke-width="16" fill="none" opacity="%s" filter="url(#glow)"></path>' % (f(x), f(y), f(x - 30), f((y + SURF) / 2), f(tx), f(SURF - 400), f(glow))
    o += '<path d="M%s %s Q %s %s %s %s" stroke="#d8b070" stroke-width="7" fill="none" stroke-dasharray="14 5"></path>' % (f(x), f(y), f(x - 30), f((y + SURF) / 2), f(tx), f(SURF - 400))
    return o


def village(t):
    o = [DEFS14, '<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#wSky)"></rect>']
    o.append('<circle cx="820" cy="420" r="70" fill="#f2e6e6" opacity="0.9"></circle>')
    o.append(church_tower(560, 1180, 1.2))
    for i, x in enumerate((-260, 30, 820, 1100)):
        o.append(fachwerk_house(x, 1180, 300, 330, seed=i, lit=(0, 2)))
    o.append('<rect x="-1500" y="1180" width="4080" height="2000" fill="#241a20"></rect>')
    o.append(cobbles(1180, 2200, -600, 1700, 3))
    return "".join(o)


def bank_scene(t, crowd=True):
    """river cross-section: land on the left, water on the right."""
    o = underwater(t, 0.8)
    # land block
    o += '<path d="M -1500 %s L %s %s L %s 2600 L -1500 2600 Z" fill="#2a1e18" stroke="#ff2d55" stroke-width="3"></path>' % (SURF - 60, BANK_X, SURF - 60, BANK_X - 160)
    o += '<path d="M -1500 %s L %s %s" stroke="#3a6a2a" stroke-width="14"></path>' % (SURF - 62, BANK_X, SURF - 62)
    if crowd:
        o += crowd_bank(t, [-520, -400, -280, -160, -40, 80, 190], SURF - 60, 0.95, torches=True, point=True, shout=True, seed=6)
    return o


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    sink = ease(clamp((t - T["sinkst0"] + 0.2) / 1.4))
    x, y = 520, 1250 + 260 * sink
    w = underwater(t)
    vo, head, belly = victim(t, x, y, "scream", 1, 1.6, 1.4)
    w += rope_up(belly[0], belly[1], belly[0] - 60, glow=0.5 * sink)
    w += vo
    w += surface(t, 0.25)
    z = lerp(2.3, 1.25, ease(clamp((t - T["hexe0"] + 0.3) / 1.2)))
    cx = head[0] - 10; cy = head[1] + 120
    over = ""
    over += pop_text("DIE WASSERPROBE", 540, 1640, 110, t, T["wenn1"] - 0.05, "#9fdcff", glow=True, dur=T["stirbst"] - T["wenn1"])
    over += pop_text("SINKEN = TOD", 540, 1640, 130, t, T["stirbst"] - 0.05, RED, glow=True)
    sh = 6 * math.sin(t * 41)
    return w, (cx + sh, cy, z), over


def shot_question(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = bank_scene(t, crowd=False)
    vo, head, belly = victim(t, 620, 1150 + 40 * u, "fear", 1, 1.2, 0.6)
    w += rope_up(belly[0], belly[1], BANK_X - 60) + vo + surface(t, 0.25)
    over = pop_text("ALS HEXE INS WASSER", 540, 1640, 92, t, T["wie"] + 1.0, "#fff", glow=True)
    return w, (480, 1000, 0.85 + 0.08 * u), over


def shot_village(t, t0, t1):
    u = t - t0
    w = village(t)
    N = stand(300, 1500, 1)
    pt = ease(clamp((t - T["zeigt"] + 0.3) / 0.3))
    N["elbow"] = (lerp(316, 360, pt), lerp(1230, 1150, pt)); N["hand"] = (lerp(320, 430, pt), lerp(1300, 1120, pt))
    w += character(N, 1, "woman", "grin", hat="coif", t=t)
    V = stand(780, 1500, -1)
    w += character(V, -1, "victim", "fear", t=t, dress=True)
    over = pop_text("DEUTSCHLAND 1630", 540, 1640, 100, t, T["deutschland"] - 0.05, "#fff", glow=True, dur=T["nachbarin"] - T["deutschland"])
    over += pop_text("DIE NACHBARIN", 540, 1640, 100, t, T["nachbarin"] - 0.1, "#ffb21a", glow=True, dur=T["hexe2"] - T["nachbarin"])
    over += stamp_red("HEXE!", t, T["hexe2"] - 0.1, 1640, 150, 560)
    return w, (560, 1150, 1.05 + 0.03 * u), over


def shot_bind(t, t0, t1):
    w = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#0a0608"></rect><circle cx="540" cy="960" r="700" fill="#3a0a14" opacity="0.6" filter="url(#xBlur14)"></circle>'
    g = clamp((t - T["rechte"] + 0.2) / 0.4)
    vo, head, belly = victim(t, 470, 1060, "fear", 1, 2.1, 0.3, glow_bind=0.8 * g, belly=t >= T["seil"] - 0.1, bub=False)
    w += vo
    over = pop_text("RECHTE HAND → LINKER FUSS", 540, 1640, 76, t, T["rechte"] - 0.1, "#fff", glow=True, dur=T["linke"] - T["rechte"] - 0.1)
    over += pop_text("LINKE HAND → RECHTER FUSS", 540, 1640, 76, t, T["linke"] - 0.1, "#fff", glow=True, dur=T["seil"] - T["linke"] - 0.2)
    over += pop_text("SEIL UM DEN BAUCH", 540, 1640, 96, t, T["seil"] - 0.1, "#ffb21a", glow=True)
    return w, (540, 900, 1.0), over


def shot_river(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = [DEFS14, '<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#wSky)"></rect>',
         '<rect x="-1500" y="1180" width="4080" height="2000" fill="#2a1e18"></rect>']
    w.append('<path d="M 500 1180 L 2600 1180 L 2600 3000 L 300 3000 Z" fill="#0e4a66"></path>')
    for i in range(6):
        y = 1230 + i * 70
        w.append('<path d="M %s %s q 60 -12 120 0 t 120 0" stroke="#bfefff" stroke-width="4" fill="none" opacity="0.5"></path>' % (f(560 + i * 60 + 40 * math.sin(t * 2 + i)), y))
    w.append(crowd_bank(t, [-150, -20], 1480, 1.0, torches=True, seed=2))
    # two men carry the bound victim towards the water
    walk = lerp(-60, 260, u)
    for dx in (0, 260):
        P = stand(walk + dx, 1500, 1)
        P["elbow"] = (walk + dx + 30, 1240); P["hand"] = (walk + dx + 50, 1180)
        w.append(character(P, 1, "exec", "stern", hat="hood", t=t))
    vo, head, belly = victim(t, walk + 120, 1120, "scream", 1, 0.9, 1.0, bub=False, tilt=-10)
    w.append(vo)
    over = pop_text("ZUM FLUSS", 540, 1640, 120, t, T["dann"] - 0.05, "#9fdcff", glow=True)
    return "".join(w), (420, 1150, 1.0), over


def shot_throw(t, t0, t1):
    k = clamp((t - t0) / (T["hinein"] + 0.2 - t0))
    w = bank_scene(t, crowd=True)
    x = lerp(BANK_X - 80, 640, k); y = lerp(SURF - 380, SURF + 60, k * k) - 220 * math.sin(math.pi * k) * 0.6
    vo, head, belly = victim(t, x, y, "scream", 1, 1.0, 1.2, bub=k >= 1, tilt=lerp(0, 160, k))
    w += vo + surface(t, 0.3)
    w += splash(t, 650, SURF, T["hinein"] - 0.05)
    over = pop_text("HINEIN!", 540, 1640, 150, t, T["hinein"] - 0.1, RED, glow=True)
    return w, (380, SURF, 0.9), over


def shot_under(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = underwater(t, 0.9)
    vo, head, belly = victim(t, 540, 1150 + 120 * u, "scream", 1, 1.9, 1.8)
    w += rope_up(belly[0], belly[1], belly[0] - 80) + vo
    w += bubbles(t, head[0] + 40, head[1], 30, 9, 60, 420, T["atmen"] - 0.2, T["am"])
    air = 1 - clamp((t - T["eiskaltes"]) / (T["am"] - T["eiskaltes"]))
    over = '<rect width="1080" height="1920" fill="#4aa0ff" opacity="%s"></rect>' % f(0.22 * (1 - clamp((t - t0) / 1.0)))
    over += pop_text("EISKALT!", 540, 1580, 140, t, T["eiskaltes"] - 0.05, "#9fdcff", glow=True, dur=T["schwimmen"] - T["eiskaltes"] - 0.1)
    over += pop_text("KEINE LUFT", 540, 1580, 130, t, T["atmen"] - 0.1, RED, glow=True)
    over += bar("LUFT", 240, 1720, 600, air, "#5ab0ff")
    sh = 7 * math.sin(t * 47)
    return w, (head[0] + sh, head[1] + 140, 1.35), over


def shot_shore(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = bank_scene(t, crowd=True)
    vo, head, belly = victim(t, 640, 1050 + 300 * u, "fear", 1, 1.1, 0.5)
    w += rope_up(belly[0], belly[1], BANK_X - 40) + vo + surface(t, 0.3)
    over = pop_text("DAS GANZE DORF", 540, 1660, 100, t, T["dorf"] - 0.2, "#fff", glow=True, dur=T["warten"] - T["dorf"])
    over += pop_text("SINKT SIE?", 540, 1660, 130, t, T["warten"] - 0.1, "#ffb21a", glow=True)
    return w, (300, SURF + 200, 0.72), over


def shot_twist(t, t0, t1):
    u = t - t0
    w = underwater(t, 0.5)
    vo, head, belly = victim(t, 560, 1500 + 40 * u, "dead" if t >= T["ertrunken"] - 0.1 else "fear", 1, 1.3, 0.2, bub=t < T["ertrunken"])
    w += rope_up(belly[0], belly[1], belly[0] - 60) + vo
    over = pop_text("DAS SCHLIMMSTE?", 540, 420, 110, t, T["schlimmste"] - 0.1, "#fff", glow=True, dur=T["sinkst2"] - T["schlimmste"])
    over += pop_text("SINKEN = UNSCHULDIG", 540, 1560, 96, t, T["sinkst2"] - 0.05, "#7dff9a", glow=True)
    over += pop_text("…ABER ERTRUNKEN", 540, 1700, 100, t, T["aber"] - 0.05, RED, glow=True)
    return w, (560, 1300, 1.0), over


def shot_burn(t, t0, t1):
    w = village(t)
    k = clamp((t - T["verbrannt"] + 0.4) / 0.6)
    w += '<rect x="520" y="1000" width="40" height="520" fill="#4a2a14"></rect>'
    w += '<path d="M 380 1500 L 700 1500 L 660 1440 L 420 1440 Z" fill="#5a3a1a"></path>'
    V = stand(540, 1440, 1)
    V["elbow"] = (520, 1200); V["hand"] = (545, 1250); V["elbow2"] = (560, 1205); V["hand2"] = (535, 1255)
    w += character(V, 1, "victim", "scream", t=t, dress=True)
    if k > 0:
        w += flames(540, 1500, 240 * k, 300 * k, t, 3)
    over = pop_text("SCHWIMMEN = HEXE", 540, 1640, 110, t, T["schwimmst2"] - 0.05, "#ffb21a", glow=True, dur=T["verbrannt"] - T["schwimmst2"] - 0.1)
    over += pop_text("VERBRANNT!", 540, 1640, 150, t, T["verbrannt"] - 0.1, RED, glow=True)
    return w, (540, 1220, 1.45), over


def shot_loop(t, t0, t1):
    loop_t = T["einfach"] + 0.1
    if t >= loop_t:
        return shot_hook(t - loop_t, 0, 1)
    w = underwater(t)
    vo, head, belly = victim(t, 520, 1250, "scream", 1, 1.6, 1.4)
    w += rope_up(belly[0], belly[1], belly[0] - 60) + vo + surface(t, 0.25)
    k = ease(clamp((t - t0) / (loop_t - t0)))
    over = pop_text("DIE REGEL:", 540, 1640, 120, t, T["regel"] - 0.1, "#fff", glow=True)
    return w, (head[0] - 10, head[1] + 120, lerp(1.2, 2.3, k)), over


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["deutschland"] - 0.1, shot_village), (T["sie_fesseln"] - 0.1, shot_bind),
    (T["dann"] - 0.1, shot_river), (T["und_sie"] - 0.1, shot_throw), (T["eiskaltes"] - 0.1, shot_under), (T["am"] - 0.1, shot_shore),
    (T["und_das"] - 0.1, shot_twist), (T["schwimmst2"] - 0.1, shot_burn), (T["denn"] - 0.1, shot_loop),
]
