
# ================= Bäckerschupfen shots (x-ray) =================
KEY = {w.lower() for w in ["Brot", "klein", "JETZT", "EISKALTE", "WASSER", "Bäcker", "getauft", "Süddeutschland", "1600", "wenig", "Stadtwache",
                           "Markt", "Eisenkorb", "Fluss", "los", "Eiskaltes", "Luft", "lacht", "runter", "Einmal", "Zweimal", "Dreimal",
                           "Gedemütigt", "lebendig", "Schlimmste", "wirklich", "Bäckerschupfen"]}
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




# ---------------- props ----------------
TIP = (660, -80)       # crane beam tip (cage hangs below)
POST = (110, 640)      # crane post foot on the bank


def cage_bars(x, yb, w=270, h=390, front=True, glow=0.0):
    """iron basket, bottom-center (x, yb). back = thin dark bars, front = thick rusty bars."""
    col, wd, op = ("#8a5a3a", 11, 1.0) if front else ("#3a2a24", 7, 0.9)
    o = []
    xs = [x - w / 2 + i * w / 5 for i in range(6)]
    if not front:
        xs = [xx + w / 10 for xx in xs[:-1]]
    for xx in xs:
        o.append('<path d="M%s %s L %s %s" stroke="%s" stroke-width="%s" stroke-linecap="round" opacity="%s"></path>' % (f(xx), f(yb), f(xx), f(yb - h), col, wd, op))
        if front:
            o.append('<path d="M%s %s L %s %s" stroke="#d89a6a" stroke-width="3" opacity="0.6"></path>' % (f(xx - 3), f(yb - 6), f(xx - 3), f(yb - h + 6)))
    for yy in (yb, yb - h * 0.5, yb - h):
        o.append('<path d="M%s %s L %s %s" stroke="%s" stroke-width="%s" stroke-linecap="round"></path>' % (f(x - w / 2 - 6), f(yy), f(x + w / 2 + 6), f(yy), col, wd + 3))
    if front:
        # top dome + hook ring
        o.append('<path d="M%s %s Q %s %s %s %s" stroke="%s" stroke-width="%s" fill="none"></path>' % (f(x - w / 2), f(yb - h), f(x), f(yb - h - 120), f(x + w / 2), f(yb - h), col, wd))
        o.append('<circle cx="%s" cy="%s" r="16" fill="none" stroke="%s" stroke-width="8"></circle>' % (f(x), f(yb - h - 70), col))
        if glow > 0:
            o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="#ff2a3d" stroke-width="14" opacity="%s" filter="url(#glow)"></rect>' % (f(x - w / 2), f(yb - h), w, h, f(glow)))
    return "".join(o)


def baker(t, expr="fear", grip=True, shiver=0.0, s=0.78):
    """x-ray baker (victim) at origin, feet at (0,0); apron + baker cap."""
    P = stand(0, 0, 1)
    if grip:
        P["elbow"] = (52, -300); P["hand"] = (118, -380); P["elbow2"] = (-40, -300); P["hand2"] = (-104, -380)
    if shiver:
        P = shift_pose(P, shiver * 4 * math.sin(t * 40), 0)
    body = character(P, 1, "victim", expr, t=t)
    # apron
    body += '<path d="M -26 -330 L 34 -330 L 48 -110 L -36 -110 Z" fill="#e8e0d0" opacity="0.55" stroke="#fff" stroke-width="3"></path>'
    # baker cap
    hx, hy = P["head"]
    body += '<ellipse cx="%s" cy="%s" rx="44" ry="20" fill="#f0eadc" opacity="0.85"></ellipse>' % (f(hx - 4), f(hy - 46))
    return body


def caged(t, x, yb, expr="fear", sway=0.0, glow=0.0, rope_to=TIP, empty=False, s=0.78, shiver=0.0):
    """cage hanging from rope_to with baker inside. returns svg, head pos"""
    a = sway
    o = []
    top = (x, yb - 390 - 70)
    if rope_to:
        o.append('<path d="M%s %s L %s %s" stroke="#c8a070" stroke-width="7" stroke-dasharray="14 5"></path>' % (f(rope_to[0]), f(rope_to[1]), f(top[0]), f(top[1])))
    g = [cage_bars(x, yb, front=False)]
    head = (x + 8 * s, yb - 460 * s)
    if not empty:
        g.append(scaled(baker(t, expr, True, shiver, s), x, yb - 8, s))
    g.append(cage_bars(x, yb, front=True, glow=glow))
    o.append('<g transform="rotate(%s %s %s)">%s</g>' % (f(a), f(top[0]), f(top[1]), "".join(g)))
    ar = math.radians(a)
    dx, dy = head[0] - top[0], head[1] - top[1]
    hx = top[0] + dx * math.cos(ar) - dy * math.sin(ar); hy = top[1] + dx * math.sin(ar) + dy * math.cos(ar)
    return "".join(o), (hx, hy)


def crane(t, winch_ang=0.0, exec_on=True):
    o = []
    px, py = POST
    o.append('<rect x="%s" y="-60" width="46" height="%s" fill="#5a3a20" stroke="#ff2d55" stroke-width="3"></rect>' % (f(px - 23), f(py + 60)))
    o.append('<path d="M %s -40 L %s %s" stroke="#5a3a20" stroke-width="40" stroke-linecap="round"></path>' % (f(px - 200), f(TIP[0] + 20), f(TIP[1] - 10)))
    o.append('<path d="M %s -40 L %s %s" stroke="#ff2d55" stroke-width="3" opacity="0.7"></path>' % (f(px - 200), f(TIP[0] + 20), f(TIP[1] - 30)))
    o.append('<path d="M %s 200 L %s -30" stroke="#5a3a20" stroke-width="22"></path>' % (f(px), f(px + 220)))  # brace
    # pulley at tip
    o.append('<circle cx="%s" cy="%s" r="22" fill="#2a2a30" stroke="#aaa" stroke-width="4"></circle>' % TIP)
    # winch on the bank
    wx, wy = px - 150, py - 70
    o.append('<path d="M%s %s L %s %s L %s %s" stroke="#c8a070" stroke-width="6" fill="none" stroke-dasharray="12 5"></path>' % (f(wx), f(wy), f(px - 200), f(-40), f(TIP[0]), f(TIP[1])))
    o.append('<circle cx="%s" cy="%s" r="62" fill="none" stroke="#6a4a2a" stroke-width="12"></circle>' % (f(wx), f(wy)))
    for k in range(4):
        a = winch_ang + k * math.pi / 2
        o.append('<path d="M%s %s L %s %s" stroke="#6a4a2a" stroke-width="10"></path>' % (f(wx), f(wy), f(wx + 62 * math.cos(a)), f(wy + 62 * math.sin(a))))
    o.append('<path d="M%s %s L %s %s L %s %s" stroke="#4a3018" stroke-width="16" fill="none"></path>' % (f(wx - 50), f(py - 2), f(wx), f(wy), f(wx + 50), f(py - 2)))
    if exec_on:
        hx, hy = wx + 62 * math.cos(winch_ang), wy + 62 * math.sin(winch_ang)
        E = stand(wx - 150, py - 6, 1)
        E["elbow"] = ((E["shoulder"][0] + hx) / 2, (E["shoulder"][1] + hy) / 2 + 30); E["hand"] = (hx, hy)
        E["elbow2"] = (E["elbow"][0] - 10, E["elbow"][1] + 10); E["hand2"] = (hx - 8, hy + 6)
        o.append(character(E, 1, "exec", "stern", t=t))
    return "".join(o)


def river_scene(t, crowd=True, winch_ang=0.0, shout=True, exec_on=True):
    o = bank_scene(t, crowd=False)
    o += crane(t, winch_ang, exec_on)
    if crowd:
        o += crowd_bank(t, [-760, -640, -520, -400], SURF - 60, 0.95, torches=True, point=True, shout=shout, seed=6)
    return o


def drips(t, x, y, n=14, seed=3, w=240):
    r = random.Random(seed)
    o = []
    for i in range(n):
        xx = x + r.uniform(-w / 2, w / 2); sp = r.uniform(500, 900); ph = r.uniform(0, 1)
        yy = y + ((t * sp / 400 + ph) % 1) * 380
        o.append('<path d="M%s %s l 0 18" stroke="#bfe8ff" stroke-width="5" stroke-linecap="round" opacity="0.8"></path>' % (f(xx), f(yy)))
    return "".join(o)


def scale_balance(x, y, tilt=-12):
    o = ['<rect x="%s" y="%s" width="24" height="300" fill="#b08a40"></rect>' % (f(x - 12), f(y - 300))]
    o.append('<path d="M%s %s L %s %s L %s %s Z" fill="#8a6a30"></path>' % (f(x - 70), f(y), f(x + 70), f(y), f(x), f(y - 30)))
    a = math.radians(tilt)
    L = 220
    lx, ly = x - L * math.cos(a), y - 300 - L * math.sin(a) * -1
    rx, ry = x + L * math.cos(a), y - 300 + L * math.sin(a) * -1
    lx, ly = x - L * math.cos(a), y - 300 + L * math.sin(a)
    rx, ry = x + L * math.cos(a), y - 300 - L * math.sin(a)
    o.append('<path d="M%s %s L %s %s" stroke="#d8b060" stroke-width="12" stroke-linecap="round"></path>' % (f(lx), f(ly), f(rx), f(ry)))
    for (px, py, item) in ((lx, ly, "bread"), (rx, ry, "weight")):
        o.append('<path d="M%s %s L %s %s M%s %s L %s %s" stroke="#d8b060" stroke-width="3"></path>' % (f(px), f(py), f(px - 70), f(py + 130), f(px), f(py), f(px + 70), f(py + 130)))
        o.append('<path d="M%s %s Q %s %s %s %s Z" fill="#c09040" stroke="#ffd070" stroke-width="3"></path>' % (f(px - 85), f(py + 130), f(px), f(py + 180), f(px + 85), f(py + 130)))
        if item == "bread":
            o.append('<ellipse cx="%s" cy="%s" rx="36" ry="24" fill="#a0602a" stroke="#ffb060" stroke-width="3"></ellipse>' % (f(px), f(py + 112)))
            o.append('<path d="M%s %s q 10 -8 20 0 M%s %s q 10 -8 20 0" stroke="#e0a060" stroke-width="3" fill="none"></path>' % (f(px - 18), f(py + 108), f(px - 2), f(py + 104)))
        else:
            o.append('<path d="M%s %s L %s %s L %s %s L %s %s Z" fill="#3a3a44" stroke="#9a9aa8" stroke-width="3"></path>' % (f(px - 44), f(py + 132), f(px + 44), f(py + 132), f(px + 30), f(py + 70), f(px - 30), f(py + 70)))
    return "".join(o)


def bakery(t):
    o = ['<rect x="-1500" y="-1500" width="4080" height="4000" fill="#120806"></rect>']
    o.append(stone_blocks(-400, 600, 1900, 900, 9, 3, "#3a2a24"))
    o.append('<rect x="-1500" y="1500" width="4080" height="1500" fill="#2a1a12"></rect>')
    # oven
    o.append('<path d="M 600 1500 L 600 1200 Q 780 1000 960 1200 L 960 1500 Z" fill="#6a2a1a" stroke="#ff2d55" stroke-width="3"></path>')
    o.append('<path d="M 690 1500 L 690 1330 Q 780 1240 870 1330 L 870 1500 Z" fill="#ff8a2a"></path>')
    o.append('<ellipse cx="780" cy="1400" rx="200" ry="160" fill="#ff7a1a" opacity="0.25" filter="url(#xBlur14)"></ellipse>')
    o.append(flames(780, 1500, 70, 110, t, 5))
    # loaves on shelf
    o.append('<rect x="120" y="1180" width="300" height="14" fill="#5a3a20"></rect>')
    for i in range(4):
        o.append('<ellipse cx="%s" cy="1166" rx="30" ry="18" fill="#a0602a" stroke="#ffb060" stroke-width="2"></ellipse>' % (150 + i * 75))
    return "".join(o)


def guard(t, x, y, face=1, step=0.0):
    P = stand(x, y, face)
    P["elbow"] = (x + 30 * face, y - 280); P["hand"] = (x + 50 * face, y - 230)
    o = character(P, face, "crowd", "stern", hat="cap", t=t)
    hx, hy = P["head"]
    o += '<path d="M%s %s Q %s %s %s %s Z" fill="#7a7a88" stroke="#ccc" stroke-width="3"></path>' % (f(hx - 52), f(hy - 26), f(hx), f(hy - 96), f(hx + 52), f(hy - 26))  # kettle helmet
    px = x + 56 * face
    o += '<path d="M%s %s L %s %s" stroke="#6a4a2a" stroke-width="10"></path>' % (f(px), f(y), f(px), f(y - 640))
    o += '<path d="M%s %s L %s %s L %s %s Z" fill="#b0b0bc" stroke="#fff" stroke-width="2"></path>' % (f(px), f(y - 640), f(px + 70 * face), f(y - 590), f(px), f(y - 560))
    return o


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    x, yb = 540, 1450
    w = underwater(t)
    so, head = caged(t, x, yb, "scream", 4 * math.sin(t * 5), glow=0.0, rope_to=(x - 30, SURF - 600))
    w += so + bubbles(t, head[0] + 40, head[1], 26, 7, 50, 380) + surface(t, 0.2)
    w += splash(t, x, SURF, -0.15)
    z = lerp(3.6, 1.5, ease(clamp((t - T["wasser0"] + 0.1) / 0.9)))
    cx, cy = head[0] + 10, head[1] + lerp(-30, 160, ease(clamp((t - T["wasser0"] + 0.1) / 0.9)))
    over = pop_text("INS EISKALTE WASSER", 540, 1640, 92, t, T["eiskalte"] - 0.1, "#9fdcff", glow=True)
    sh = 6 * math.sin(t * 41)
    return w, (cx + sh, cy, z), over


def shot_question(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = river_scene(t, crowd=False, exec_on=False)
    so, head = caged(t, TIP[0], SURF - 70, "fear", 3 * math.sin(t * 1.5), shiver=0.6)
    w += so + drips(t, TIP[0], SURF - 70) + surface(t, 0.3)
    over = pop_text("ALS BÄCKER", 540, 1560, 100, t, T["baecker0"] - 0.1, "#fff", glow=True)
    over += pop_text("GETAUFT?", 540, 1700, 140, t, T["getauft"] - 0.1, RED, glow=True)
    return w, (TIP[0] - 20, 330, lerp(1.6, 1.85, u)), over


def shot_town(t, t0, t1):
    u = t - t0
    w = village(t)
    w += '<rect x="380" y="1300" width="320" height="20" fill="#5a3a20"></rect><path d="M 360 1300 L 540 1180 L 720 1300 Z" fill="#7a2a2a" stroke="#ff2d55" stroke-width="3"></path>'
    for i in range(3):
        w += '<ellipse cx="%s" cy="1288" rx="28" ry="16" fill="#a0602a" stroke="#ffb060" stroke-width="2"></ellipse>' % (450 + i * 90)
    w += crowd_bank(t, [-120, 80, 900, 1100], 1520, 0.9, torches=False, seed=3)
    over = pop_text("SÜDDEUTSCHLAND", 540, 1600, 100, t, T["sued"] - 0.05, "#fff", glow=True)
    over += pop_text("UM 1600", 540, 1740, 120, t, T["jahr"] - 0.1, "#ffb21a", glow=True)
    return w, (540, 1180, 0.95 + 0.03 * u), over


def shot_bread(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = bakery(t)
    tilt = lerp(0, -14, ease(clamp((t - T["brot1"]) / 0.8)))
    w += scale_balance(700, 1500, tilt)
    B = stand(330, 1500, 1)
    w += scaled(baker(t, "fear" if t > T["wenig"] else "stern", False), 330, 1500, 1.0).replace("translate(330 1500) scale(1)", "translate(330 1500) scale(1)") if False else ""
    w += '<g transform="translate(330 1500)">%s</g>' % baker(t, "fear" if t > T["wenig"] - 0.1 else "stern", False)
    over = stamp_red("ZU LEICHT!", t, T["wenig"] - 0.1, 1640, 120, 640)
    return w, (560, 1250, lerp(1.05, 1.3, u)), over


def shot_guards(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = bakery(t)
    w += '<g transform="translate(560 1500)">%s</g>' % baker(t, "scream", False)
    gx = lerp(-260, 120, ease(clamp((t - t0) / 0.6)))
    w += guard(t, gx, 1500, 1) + guard(t, gx - 220, 1500, 1)
    over = pop_text("DIE STADTWACHE", 540, 1640, 110, t, T["stadtwache"] - 0.05, "#ffb21a", glow=True)
    return w, (420, 1180, lerp(1.0, 1.15, u)), over


def shot_market(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = village(t)
    V = stand(540, 1500, 1)
    w += '<g transform="translate(540 1500)">%s</g>' % baker(t, "fear", False, 0.4)
    w += guard(t, 300, 1500, 1) + guard(t, 790, 1500, -1)
    w += crowd_bank(t, [-200, -60, 1020, 1160], 1520, 1.0, torches=True, point=True, shout=True, seed=4)
    over = pop_text("DER GANZE MARKT", 540, 1640, 104, t, T["der"] - 0.05, "#fff", glow=True)
    over += pop_text("SCHAUT ZU", 540, 1770, 110, t, T["markt"], RED, glow=True)
    return w, (540, 1150, lerp(0.85, 0.95, u)), over


def shot_cage(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = river_scene(t, crowd=True)
    g = clamp((t - T["eisenkorb"] + 0.1) / 0.3) * (0.5 + 0.5 * math.sin(t * 10)) * (1 - clamp((t - T["eisenkorb"] - 1.2) / 0.3))
    so, head = caged(t, TIP[0], SURF - 70, "fear", 4 * math.sin(t * 1.4), glow=g)
    w += so + surface(t, 0.3)
    over = pop_text("EISENKORB", 540, 1600, 120, t, T["eisenkorb"] - 0.05, "#fff", glow=True)
    over += pop_text("ÜBER DEM FLUSS", 540, 1740, 100, t, T["fluss"] - 0.1, "#9fdcff", glow=True)
    z = lerp(1.6, 0.66, ease(clamp((t - T["holzarm"] + 0.3) / 1.6)))
    cx = lerp(TIP[0] - 20, 120, ease(clamp((t - T["holzarm"] + 0.3) / 1.6)))
    cy = lerp(240, 300, u)
    return w, (cx, cy, z), over


def shot_drop(t, t0, t1):
    k = clamp((t - T["los"] - 0.05) / 0.32)
    yb = lerp(SURF - 70, SURF + 520, k * k)
    w = river_scene(t, crowd=True, winch_ang=t * 30 * (k > 0))
    so, head = caged(t, TIP[0], yb, "scream", 2 * math.sin(t * 9))
    w += so + surface(t, 0.35)
    w += splash(t, TIP[0], SURF, T["los"] + 0.3)
    over = stamp_red("LOS!", t, T["los"] - 0.05, 1640, 170, 420)
    z = lerp(1.9, 1.3, ease(clamp((t - T["los"]) / 0.4)))
    return w, (TIP[0] - 30, lerp(260, 560, k), z), over


def shot_under(t, t0, t1, label=True):
    u = (t - t0) / max(0.1, t1 - t0)
    w = underwater(t, 0.9)
    so, head = caged(t, 540, 1500, "scream", 8 * math.sin(t * 7), rope_to=(510, SURF - 500))
    w += so + bubbles(t, head[0] + 40, head[1], 34, 9, 60, 420)
    w += surface(t, 0.2)
    over = ""
    if label:
        air = 1 - clamp((t - T["eiskaltes"]) / (T["ziehen"] - T["eiskaltes"]))
        over = '<rect width="1080" height="1920" fill="#4aa0ff" opacity="%s"></rect>' % f(0.25 * (1 - clamp((t - t0) / 0.8)))
        over += pop_text("EISKALT!", 540, 1580, 140, t, T["eiskaltes"] - 0.05, "#9fdcff", glow=True, dur=T["luft"] - T["eiskaltes"] - 0.15)
        over += pop_text("KEINE LUFT!", 540, 1580, 130, t, T["luft"] - 0.1, RED, glow=True)
        over += bar("LUFT", 240, 1720, 600, air, "#5ab0ff")
    sh = 7 * math.sin(t * 47)
    return w, (head[0] + sh, head[1] + 120, lerp(1.9, 2.1, u)), over


def shot_up(t, t0, t1):
    k = clamp((t - t0) / 0.9)
    yb = lerp(SURF + 520, SURF - 70, ease(k))
    w = river_scene(t, crowd=True, winch_ang=-t * 6)
    so, head = caged(t, TIP[0], yb, "scream" if k < 1 else "pain", 3 * math.sin(t * 4))
    w += so + surface(t, 0.35)
    if yb < SURF:
        w += drips(t, TIP[0], yb - 20, 20, 4, 280)
    w += splash(t, TIP[0], SURF, t0 + 0.45)
    over = pop_text("LUFT!", 540, 1640, 150, t, T["hoch"] - 0.05, "#9fdcff", glow=True)
    return w, (TIP[0] - 120, 420, 1.15), over


def shot_laugh(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = river_scene(t, crowd=False, exec_on=False)
    w += crowd_bank(t, [-160, 0, 160, 320, 480], SURF + 380, 1.25, torches=True, point=True, shout=True, seed=8)
    over = pop_text("DIE MENGE LACHT", 540, 1640, 104, t, T["lacht"] - 0.1, "#ffb21a", glow=True)
    return w, (180, 520, lerp(1.0, 1.12, u)), over


def shot_down(t, t0, t1):
    k = clamp((t - T["runter"] + 0.25) / 0.35)
    yb = lerp(SURF - 70, SURF + 520, k * k)
    w = river_scene(t, crowd=True, winch_ang=t * 20)
    so, head = caged(t, TIP[0], yb, "scream", 2 * math.sin(t * 8))
    w += so + surface(t, 0.35) + splash(t, TIP[0], SURF, T["runter"] + 0.1)
    over = pop_text("WIEDER RUNTER!", 540, 1640, 110, t, T["runter"] - 0.1, "#9fdcff", glow=True)
    return w, (TIP[0] - 30, 480, 1.35), over


def shot_count(t, t0, t1):
    w = river_scene(t, crowd=True, winch_ang=t * 25)
    ks = [T["einmal"], T["zweimal"], T["dreimal"]]
    i = max([0] + [j for j in range(3) if t >= ks[j] - 0.05])
    ph = clamp((t - ks[i] + 0.05) / 0.85)
    dip = math.sin(ph * math.pi)
    yb = lerp(SURF - 70, SURF + 450, dip)
    so, head = caged(t, TIP[0], yb, "scream", 3 * math.sin(t * 9))
    w += so + surface(t, 0.35) + splash(t, TIP[0], SURF, ks[i] + 0.1)
    if yb < SURF and ph > 0.5:
        w += drips(t, TIP[0], yb - 20, 16, 5 + i, 280)
    over = ""
    for j, (lab, col) in enumerate((("1×", "#fff"), ("2×", "#ffb21a"), ("3×", RED))):
        if i == j:
            over += pop_text(lab, 540, 1700, 260, t, ks[j] - 0.05, col, glow=True)
    return w, (TIP[0] - 30, 520, 1.3 + 0.08 * i), over


def shot_shore(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = river_scene(t, crowd=False, exec_on=False)
    so, head = caged(t, TIP[0], SURF - 70, "fear", 6 * math.sin(t * 2.0), empty=True)
    w += so + drips(t, TIP[0], SURF - 80, 10, 9) + surface(t, 0.3)
    K = kneel(0, 0, 1)
    body = character(shift_pose(K, 3 * math.sin(t * 38), 0), 1, "victim", "pain", t=t)
    body += '<path d="M -70 -260 L -10 -260 L 10 -110 L -70 -110 Z" fill="#e8e0d0" opacity="0.45" stroke="#fff" stroke-width="3"></path>'
    w += '<g transform="translate(0 %s)">%s</g>' % (SURF - 62, body)
    w += drips(t, -30, SURF - 400, 12, 11, 160)
    E = stand(-260, SURF - 62, 1)
    w += character(E, 1, "exec", "stern", t=t)
    w += crowd_bank(t, [-760, -640], SURF - 60, 0.95, torches=True, seed=12)
    over = pop_text("NASS.", 540, 1520, 110, t, T["nass"] - 0.05, "#9fdcff", glow=True)
    over += pop_text("GEDEMÜTIGT.", 540, 1650, 110, t, T["gedemuetigt"] - 0.05, "#fff", glow=True)
    over += pop_text("ABER LEBENDIG", 540, 1780, 100, t, T["lebendig"] - 0.05, "#7dff9a", glow=True)
    return w, (-40, 430, lerp(1.45, 1.6, u)), over


def shot_twist(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = river_scene(t, crowd=False, exec_on=False)
    so, head = caged(t, TIP[0], SURF - 70, "fear", 9 * math.sin(t * 1.8), empty=True)
    w += so + drips(t, TIP[0], SURF - 80, 8, 13) + surface(t, 0.3)
    over = '<rect width="1080" height="1920" fill="#000" opacity="0.25"></rect>'
    over += pop_text("DAS SCHLIMMSTE?", 540, 1600, 116, t, T["schlimmste"] - 0.15, RED, glow=True, dur=T["wirklich"] - T["schlimmste"] - 0.2)
    over += pop_text("ES GAB ES WIRKLICH", 540, 1600, 100, t, T["wirklich"] - 0.1, "#fff", glow=True)
    over += pop_text("IN VIELEN DEUTSCHEN STÄDTEN", 540, 1730, 70, t, T["staedten"] - 0.5, "#ffb21a", glow=True)
    return w, (TIP[0] - 60, 250, lerp(1.0, 1.25, u)), over


def shot_end(t, t0, t1):
    if t >= T["loop"]:
        return shot_hook(t - T["loop"], 0, 1)
    u = (t - t0) / (t1 - t0)
    w = village(t)
    w += '<g transform="translate(-140 600) scale(1.2)">%s</g>' % river_scene(t, crowd=False, exec_on=False)
    so, head = caged(t, 540, 1350, "fear", 0, rope_to=(540, 600))
    w2 = underwater(t, 0.8) + so + surface(t, 0.25)
    over = pop_text("MAN NANNTE ES:", 540, 1480, 90, t, T["man"] - 0.05, "#fff", glow=True)
    over += stamp_red("BÄCKERSCHUPFEN", t, T["schupfen"] - 0.05, 1660, 104, 860)
    return w2, (540, 1100, lerp(0.9, 1.15, u)), over


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["sued"] - 0.1, shot_town), (T["du"] - 0.1, shot_bread),
    (T["stadtwache"] - 0.15, shot_guards), (T["der"] - 0.1, shot_market), (T["sperren"] - 0.1, shot_cage),
    (T["dann"] - 0.1, shot_drop), (T["eiskaltes"] - 0.1, shot_under), (T["ziehen"] - 0.1, shot_up),
    (T["menge"] - 0.1, shot_laugh), (T["und_dann"] - 0.15, shot_down), (T["einmal"] - 0.1, shot_count),
    (T["am"] - 0.1, shot_shore), (T["und_das"] - 0.1, shot_twist), (T["man"] - 0.1, shot_end),
]
