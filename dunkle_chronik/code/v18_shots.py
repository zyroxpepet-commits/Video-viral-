
# ================= Kielholen shots (x-ray) =================
KEY = {w.lower() for w in ["SCHIFF", "WASSER", "SEIL", "kielgeholt", "1650", "Kapitän", "gehorcht", "fesseln", "Seil", "Mannschaft", "Meer",
                           "Eiskaltes", "Rumpf", "Muscheln", "Messer", "Luft", "Zehn", "Zwanzig", "Dreißig", "Herz", "brennt", "einmal",
                           "überlebt", "ertranken", "Schlimmste", "wirklich", "Kielholen"]}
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




# ---------------- ship props ----------------
DECK = 520           # deck height
KEEL = 1060          # keel depth
HULL_L, HULL_R = 60, 1020


def hull_path():
    return ("M %s %s L %s %s C %s %s %s %s %s %s L %s %s C %s %s %s %s %s %s Z" % (
        HULL_L - 40, DECK - 60, HULL_R + 60, DECK - 90, HULL_R + 20, DECK + 200, HULL_R - 80, KEEL - 40, 780, KEEL,
        300, KEEL, 180, KEEL - 40, HULL_L - 20, DECK + 220, HULL_L - 40, DECK - 60))


def hull_y(x):
    """bottom of hull at x (approx)"""
    if x < 300:
        return lerp(DECK + 100, KEEL - 30, clamp((x - HULL_L) / 240))
    if x > 780:
        return lerp(KEEL - 30, DECK + 100, clamp((x - 780) / 240))
    return KEEL


def ship(t, flag=False, glow_rope=0.0, rope=True, barn_glow=0.0, tilt=0.0):
    o = ['<g transform="rotate(%s 540 %s)">' % (f(tilt + 1.2 * math.sin(t * 0.9)), DECK)]
    # mast + sails
    o.append('<rect x="520" y="-700" width="30" height="%s" fill="#4a2e18"></rect>' % (DECK + 700))
    o.append('<path d="M 300 -560 Q 540 -470 780 -560 L 760 -60 Q 540 0 320 -60 Z" fill="#d8ccb0" opacity="0.9" stroke="#ff2d55" stroke-width="3"></path>')
    o.append('<path d="M 280 -580 L 800 -580 M 300 -60 L 780 -60" stroke="#4a2e18" stroke-width="14"></path>')
    if flag:
        for i, c in enumerate(("#c8102e", "#ffffff", "#21468b")):
            o.append('<path d="M 550 %s q 60 %s 130 0 l 0 40 q -70 %s -130 0 Z" fill="%s"></path>' % (-760 + i * 40, f(10 * math.sin(t * 4)), f(10 * math.sin(t * 4 + 1)), c))
    else:
        o.append('<path d="M 550 -760 q 60 %s 130 0 l 0 70 q -70 %s -130 0 Z" fill="#1a1a1a" stroke="#ff2d55" stroke-width="2"></path>' % (f(10 * math.sin(t * 4)), f(10 * math.sin(t * 4 + 1))))
    # hull
    o.append('<path d="%s" fill="#5a3a20" stroke="#ff2d55" stroke-width="4"></path>' % hull_path())
    for i in range(5):
        y = DECK - 30 + i * 70
        o.append('<path d="M %s %s L %s %s" stroke="#3a2410" stroke-width="5" opacity="0.8"></path>' % (HULL_L, y, HULL_R, y - 20))
    for i in range(6):
        o.append('<rect x="%s" y="%s" width="44" height="34" fill="#1a1008" stroke="#c8a070" stroke-width="3"></rect>' % (170 + i * 120, DECK + 30))
    o.append('<path d="M %s %s L %s %s" stroke="#7a5a30" stroke-width="16"></path>' % (HULL_L - 40, DECK - 62, HULL_R + 60, DECK - 92))  # rail
    # barnacles under the hull
    r = random.Random(5)
    for i in range(46):
        x = r.uniform(230, 850); y = hull_y(x) - 4
        s = r.uniform(8, 16)
        o.append('<path d="M %s %s L %s %s L %s %s Z" fill="#cfc8b8" stroke="#6a6458" stroke-width="2"></path>' % (f(x - s), f(y), f(x), f(y + s * 1.3), f(x + s), f(y)))
    if barn_glow > 0:
        o.append('<path d="M 230 %s L 850 %s" stroke="#ff2a3d" stroke-width="30" opacity="%s" filter="url(#glow)"></path>' % (KEEL + 10, KEEL + 10, f(barn_glow)))
    o.append('</g>')
    if rope:
        o.append(keel_rope(glow_rope))
    return "".join(o)


ROPE_PTS = [(-40, DECK - 70), (HULL_L - 60, DECK + 120), (200, KEEL + 40), (540, KEEL + 50), (880, KEEL + 40), (HULL_R + 70, DECK + 120), (HULL_R + 110, DECK - 90)]


def rope_at(p):
    """point on keel rope, p 0..1"""
    n = len(ROPE_PTS) - 1
    k = min(n - 1e-6, max(0, p * n)); i = int(k); u = k - i
    a, b = ROPE_PTS[i], ROPE_PTS[i + 1]
    return (lerp(a[0], b[0], u), lerp(a[1], b[1], u)), math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))


def keel_rope(glow=0.0, upto=1.0):
    pts = [rope_at(i / 60 * upto)[0] for i in range(61)]
    d = "M " + " L ".join("%s %s" % (f(x), f(y)) for x, y in pts)
    o = ''
    if glow > 0:
        o += '<path d="%s" stroke="#ff2a3d" stroke-width="18" fill="none" opacity="%s" filter="url(#glow)"></path>' % (d, f(glow))
    o += '<path d="%s" stroke="#d8b070" stroke-width="7" fill="none" stroke-dasharray="14 5"></path>' % d
    return o


def sea(t, light=1.0):
    o = underwater(t, light)
    return o


def sailor(t, expr="scream", tied=True, limp=0.0):
    """x-ray sailor, origin at hands (tied above head)."""
    P = stand(0, 470, 1)
    if tied:
        P["elbow"] = (24, 120); P["hand"] = (6, 10); P["elbow2"] = (-18, 124); P["hand2"] = (-4, 14)
    kick = (1 - limp) * 30 * math.sin(t * 9)
    P["knee"] = (P["knee"][0] + kick * 0.5, P["knee"][1]); P["ankle"] = (P["ankle"][0] + kick, P["ankle"][1])
    P["knee2"] = (P["knee2"][0] - kick * 0.5, P["knee2"][1]); P["ankle2"] = (P["ankle2"][0] - kick, P["ankle2"][1])
    o = character(P, 1, "victim", expr, t=t)
    o += '<path d="M -6 0 L 10 26" stroke="#d8b070" stroke-width="9"></path>'
    return o, P["head"]


def sailor_on_rope(t, p, expr="scream", s=1.0, limp=0.0, upright=0.0):
    (x, y), ang = rope_at(p)
    body, head = sailor(t, expr, True, limp)
    rot = lerp(ang + 90 if abs(ang) < 90 else ang - 90, -12 + 6 * math.sin(t * 3), upright)
    rot = lerp(-70 + 10 * math.sin(t * 4), -12 + 6 * math.sin(t * 3), upright) if True else rot
    g = '<g transform="translate(%s %s) rotate(%s) scale(%s)">%s</g>' % (f(x), f(y), f(rot), f(s), body)
    a = math.radians(rot)
    hx = x + s * (head[0] * math.cos(a) - head[1] * math.sin(a)); hy = y + s * (head[0] * math.sin(a) + head[1] * math.cos(a))
    return g, (hx, hy)


def crew(t, xs, shout=True, captain_x=None, cap_point=0.0, cap_expr="stern"):
    o = crowd_bank(t, xs, DECK - 64, 0.72, torches=False, point=True, shout=shout, seed=9)
    if captain_x is not None:
        C = stand(captain_x, DECK - 64, -1)
        C["elbow"] = (lerp(captain_x - 14, captain_x - 70, cap_point), lerp(DECK - 334, DECK - 380, cap_point))
        C["hand"] = (lerp(captain_x - 20, captain_x - 150, cap_point), lerp(DECK - 264, DECK - 420, cap_point))
        g = character(C, -1, "judge", cap_expr, t=t)
        hx, hy = C["head"]
        g += '<path d="M %s %s L %s %s L %s %s Q %s %s %s %s Z" fill="#1a1a22" stroke="#ffb21a" stroke-width="3"></path>' % (
            f(hx - 70), f(hy - 40), f(hx + 70), f(hy - 40), f(hx + 40), f(hy - 90), f(hx), f(hy - 120), f(hx - 40), f(hy - 90))
        o += '<g transform="translate(%s %s) scale(0.9) translate(%s %s)">%s</g>' % (f(captain_x), DECK - 64, f(-captain_x), -(DECK - 64), g)
    return o


def waves_top(t, op=0.3):
    return surface(t, op)


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    w = sea(t) + ship(t)
    p = 0.46 + 0.015 * t
    so, head = sailor_on_rope(t, p, "scream", 1.35, upright=1.0)
    w += so + bubbles(t, head[0] + 40, head[1], 28, 7, 50, 400) + waves_top(t, 0.2)
    k = ease(clamp((t - T["seil0"] + 0.2) / 0.9))
    z = lerp(3.3, 1.2, k)
    cx, cy = head[0] + 10, head[1] + lerp(30, 120, k)
    over = pop_text("UNTER DEM SCHIFF", 540, 1640, 104, t, T["seil0"] - 0.6, RED, glow=True)
    sh = 6 * math.sin(t * 41)
    return w, (cx + sh, cy, z), over


def shot_question(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = sea(t, 0.9) + ship(t, glow_rope=0.6 + 0.3 * math.sin(t * 8))
    so, head = sailor_on_rope(t, 0.4 + 0.1 * u, "scream", 0.9)
    w += so + waves_top(t, 0.25)
    over = pop_text("KIELGEHOLT?", 540, 1640, 140, t, T["kiel"] - 0.1, "#9fdcff", glow=True)
    return w, (540, 500, 0.62), over


def shot_sea(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = [DEFS14, '<rect x="-1500" y="-1500" width="4080" height="%s" fill="url(#wSky)"></rect>' % (1500 + SURF)]
    w.append('<circle cx="860" cy="-420" r="90" fill="#f2e6e6" opacity="0.9"></circle>')
    w.append('<rect x="-1500" y="%s" width="4080" height="3000" fill="url(#wDeep)"></rect>' % SURF)
    w.append(ship(t, rope=False))
    w.append(waves_top(t, 0.5))
    over = pop_text("AUF HOHER SEE", 540, 1600, 110, t, T["auf"] - 0.05, "#fff", glow=True)
    over += pop_text("UM 1650", 540, 1740, 120, t, T["jahr"] - 0.1, "#ffb21a", glow=True)
    return "".join(w), (540, lerp(150, 250, u), 0.55), over


def deck_bg(t):
    o = [DEFS14, '<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#wSky)"></rect>']
    o.append('<rect x="520" y="-700" width="30" height="1300" fill="#4a2e18"></rect>')
    o.append('<path d="M 280 -60 L 800 -60" stroke="#4a2e18" stroke-width="14"></path><path d="M 300 -560 Q 540 -470 780 -560 L 760 -60 Q 540 0 320 -60 Z" fill="#d8ccb0" opacity="0.6"></path>')
    o.append('<rect x="-1500" y="%s" width="4080" height="2000" fill="#4a3018"></rect>' % (DECK - 60))
    for i in range(-12, 30):
        o.append('<path d="M %s %s L %s 2000" stroke="#2a1a0a" stroke-width="4"></path>' % (i * 80, DECK - 60, i * 80 - 300))
    o.append('<path d="M -1500 %s L 2600 %s" stroke="#7a5a30" stroke-width="18"></path>' % (DECK - 230, DECK - 230))
    for i in range(-10, 26):
        o.append('<rect x="%s" y="%s" width="12" height="170" fill="#6a4a28"></rect>' % (i * 110, DECK - 230))
    return "".join(o)


def shot_deck(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = deck_bg(t)
    w += crew(t, [-200, -60], shout=False)
    V = stand(420, DECK - 64, 1)
    w += character(V, 1, "victim", "fear", t=t)
    pt = ease(clamp((t - T["kapitaen0"] + 0.2) / 0.3))
    w += crew(t, [], captain_x=720, cap_point=pt, cap_expr="stern")
    over = stamp_red("UNGEHORSAM!", t, T["gehorcht"] - 0.1, 1640, 110, 700)
    return w, (540, 220, lerp(1.15, 1.25, u)), over


def shot_bind(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    if t < T["seil1"] - 0.15:
        w = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#0a0608"></rect><circle cx="540" cy="960" r="700" fill="#14304a" opacity="0.7" filter="url(#xBlur14)"></circle>'
        body, head = sailor(t, "fear", True, 1.0)
        g = clamp((t - T["haende"] + 0.2) / 0.3)
        w += '<g transform="translate(540 700) scale(1.9)">%s</g>' % body
        if g > 0:
            w += '<circle cx="545" cy="725" r="60" fill="none" stroke="#ff2a3d" stroke-width="10" opacity="%s" filter="url(#glow)"></circle>' % f(g)
        over = pop_text("HÄNDE GEFESSELT", 540, 1640, 110, t, T["haende"] - 0.1, "#fff", glow=True)
        return w, (540, 1000, 1.0), over
    k = clamp((t - T["seil1"] + 0.1) / (T["seite0"] + 0.6 - T["seil1"]))
    w = sea(t, 0.9) + ship(t, rope=False)
    w += keel_rope(0.8, ease(k))
    (x, y), _ = rope_at(ease(k))
    w += '<circle cx="%s" cy="%s" r="18" fill="#ff2a3d" filter="url(#glow)"></circle>' % (f(x), f(y))
    w += waves_top(t, 0.25)
    over = pop_text("VON SEITE ZU SEITE", 540, 1640, 96, t, T["seite0"] - 0.3, "#ffb21a", glow=True)
    return w, (540, 450, 0.6), over


def shot_push(t, t0, t1):
    k = clamp((t - T["stossen"] - 0.1) / 0.9)
    w = sea(t, 0.8) + ship(t)
    w += crew(t, [100, 230, 820, 950], shout=True, captain_x=680, cap_point=1.0 if t > T["stossen"] else 0.0, cap_expr="stern")
    x = lerp(-10, -140, k); y = lerp(DECK - 64, SURF + 200, k * k)
    if k <= 0:
        V = stand(-10, DECK - 64, -1)
        w += character(V, -1, "victim", "fear", t=t)
    else:
        body, head = sailor(t, "scream", True, 0.0)
        w += '<g transform="translate(%s %s) rotate(%s) scale(0.8)">%s</g>' % (f(x), f(y - 380), f(lerp(0, -140, k)), body)
    w += waves_top(t, 0.3) + splash(t, -130, SURF, T["meer"] - 0.05)
    over = pop_text("DIE GANZE MANNSCHAFT", 540, 1600, 90, t, T["mannschaft"] - 0.2, "#fff", glow=True, dur=T["stossen"] - T["mannschaft"])
    over += stamp_red("INS MEER!", t, T["meer"] - 0.1, 1660, 130, 620)
    return w, (300, 320, 0.7), over


def shot_under(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    p = lerp(0.2, 0.47, u)
    bg = clamp((t - T["muscheln"] + 0.1) / 0.3) * (0.5 + 0.5 * math.sin(t * 9))
    w = sea(t, 0.9) + ship(t, barn_glow=bg)
    so, head = sailor_on_rope(t, p, "scream", 1.2, upright=0.0)
    w += so + bubbles(t, head[0] + 30, head[1], 30, 8, 60, 420) + waves_top(t, 0.2)
    air = 1 - clamp((t - T["eiskaltes"]) / (T["zehn"] + 3 - T["eiskaltes"]))
    over = '<rect width="1080" height="1920" fill="#4aa0ff" opacity="%s"></rect>' % f(0.25 * (1 - clamp((t - t0) / 0.8)))
    over += pop_text("EISKALT!", 540, 1580, 140, t, T["eiskaltes"] - 0.05, "#9fdcff", glow=True, dur=T["rumpf"] - T["eiskaltes"] - 0.15)
    over += pop_text("UNTER DEN RUMPF!", 540, 1580, 110, t, T["rumpf"] - 0.1, "#fff", glow=True, dur=T["muscheln"] - T["rumpf"] - 0.1)
    over += pop_text("SCHARF WIE MESSER", 540, 1580, 100, t, T["muscheln"] - 0.05, RED, glow=True, dur=T["luft"] - T["muscheln"] - 0.1)
    over += pop_text("KEINE LUFT!", 540, 1580, 130, t, T["luft"] - 0.1, RED, glow=True)
    over += bar("LUFT", 240, 1720, 600, air, "#5ab0ff")
    sh = 6 * math.sin(t * 47)
    return w, (head[0] + sh, head[1] + 60, lerp(1.4, 1.7, u)), over


def shot_count(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    p = lerp(0.47, 0.6, u)
    w = sea(t, lerp(0.8, 0.4, u)) + ship(t)
    so, head = sailor_on_rope(t, p, "scream" if t < T["dreissig"] else "pain", 1.2, limp=u * 0.6)
    w += so + bubbles(t, head[0] + 30, head[1], 16, 9, 40, 300) + waves_top(t, 0.2)
    beat = max(0, math.sin(t * 2 * math.pi * 1.6)) ** 8
    air = 1 - clamp((t - T["eiskaltes"]) / (T["zehn"] + 3 - T["eiskaltes"]))
    over = '<rect width="1080" height="1920" fill="#ff0020" opacity="%s"></rect>' % f(0.18 * beat * u + 0.1 * u)
    for key, lab, col in (("zehn", "10 SEK.", "#fff"), ("zwanzig", "20 SEK.", "#ffb21a"), ("dreissig", "30 SEK.", RED)):
        nxt = {"zehn": T["zwanzig"], "zwanzig": T["dreissig"], "dreissig": T["herz"] - 0.2}[key]
        over += pop_text(lab, 540, 1640, 190, t, T[key] - 0.05, col, glow=True, dur=nxt - T[key])
    over += pop_text("NUR DEIN HERZ", 540, 1640, 110, t, T["herz"] - 0.2, RED, glow=True)
    over += bar("LUFT", 240, 1780, 600, air, "#5ab0ff")
    return w, (head[0], head[1] + 60, lerp(1.7, 2.0, u)), over


def shot_up(t, t0, t1):
    k = clamp((t - t0) / 1.3)
    w = sea(t, 0.9) + ship(t)
    w += crew(t, [820, 950], shout=True)
    p = lerp(0.8, 0.985, ease(k))
    so, head = sailor_on_rope(t, p, "pain" if k >= 1 else "scream", 1.0, upright=1.0, limp=0.5)
    w += so + waves_top(t, 0.3) + splash(t, 1080, SURF, t0 + 0.6)
    over = pop_text("LUFT!", 540, 1600, 150, t, T["hoch"] - 0.1, "#9fdcff", glow=True)
    over += pop_text("DEINE HAUT BRENNT", 540, 1740, 90, t, T["brennt"] - 0.1, RED, glow=True)
    return w, (900, 380, 0.95), over


def shot_again(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = deck_bg(t)
    w += crew(t, [-260, -120, 1180, 1320], shout=True)
    K = kneel(330, DECK - 64, 1)
    w += character(shift_pose(K, 3 * math.sin(t * 38), 0), 1, "victim", "pain", t=t)
    pt = ease(clamp((t - T["ruft"] + 0.2) / 0.25))
    w += crew(t, [], captain_x=720, cap_point=pt, cap_expr="scream" if t > T["noch"] - 0.1 else "stern")
    over = stamp_red("NOCH EINMAL!", t, T["noch"] - 0.1, 1640, 120, 760)
    return w, (520, 240, lerp(1.1, 1.3, u)), over


def shot_death(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = sea(t, 0.5) + ship(t)
    so, head = sailor_on_rope(t, 0.5, "dead" if t > T["ertranken"] - 0.1 else "pain", 1.1, limp=1.0)
    w += so + waves_top(t, 0.2)
    over = '<rect width="1080" height="1920" fill="#000" opacity="%s"></rect>' % f(0.2 + 0.2 * u)
    over += pop_text("VIELE STARBEN", 540, 1600, 120, t, T["viele"] + 0.2, "#fff", glow=True)
    over += pop_text("ERTRUNKEN", 540, 1740, 130, t, T["ertranken"] - 0.05, RED, glow=True)
    return w, (head[0], head[1] + 40, lerp(1.2, 1.5, u)), over


def shot_twist(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = [DEFS14, '<rect x="-1500" y="-1500" width="4080" height="%s" fill="url(#wSky)"></rect>' % (1500 + SURF)]
    w.append('<rect x="-1500" y="%s" width="4080" height="3000" fill="url(#wDeep)"></rect>' % SURF)
    w.append(ship(t, flag=True, rope=True))
    w.append(waves_top(t, 0.5))
    over = '<rect width="1080" height="1920" fill="#000" opacity="0.2"></rect>'
    over += pop_text("DAS SCHLIMMSTE?", 540, 1600, 116, t, T["schlimmste"] - 0.15, RED, glow=True, dur=T["wirklich"] - T["schlimmste"])
    over += pop_text("ES GAB ES WIRKLICH", 540, 1600, 100, t, T["wirklich"] - 0.3, "#fff", glow=True)
    over += pop_text("HOLLÄNDISCHE MARINE", 540, 1730, 84, t, T["marine"] - 0.3, "#ffb21a", glow=True)
    over += pop_text("17. JAHRHUNDERT", 540, 1840, 70, t, T["jh"] - 0.2, "#ffb21a", glow=True)
    return "".join(w), (540, lerp(-200, -60, u), lerp(0.62, 0.7, u)), over


def shot_end(t, t0, t1):
    if t >= T["loop"]:
        return shot_hook(t - T["loop"], 0, 1)
    u = (t - t0) / (t1 - t0)
    w = sea(t) + ship(t, glow_rope=0.6)
    so, head = sailor_on_rope(t, 0.47, "scream", 1.2)
    w += so + waves_top(t, 0.2)
    over = pop_text("MAN NANNTE ES:", 540, 1480, 90, t, T["man"] - 0.05, "#fff", glow=True)
    over += stamp_red("DAS KIELHOLEN", t, T["kielholen"] - 0.05, 1660, 120, 820)
    return w, (540, 900, lerp(0.75, 0.95, u)), over


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["auf"] - 0.1, shot_sea), (T["du"] - 0.1, shot_deck),
    (T["fesseln"] - 0.15, shot_bind), (T["die"] - 0.1, shot_push), (T["eiskaltes"] - 0.1, shot_under),
    (T["zehn"] - 0.1, shot_count), (T["auf2"] - 0.1, shot_up), (T["und_der"] - 0.1, shot_again),
    (T["viele"] - 0.1, shot_death), (T["und_das"] - 0.1, shot_twist), (T["man"] - 0.1, shot_end),
]
