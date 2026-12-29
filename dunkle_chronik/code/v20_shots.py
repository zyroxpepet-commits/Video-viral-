
# ================= Spanischer Stiefel shots (x-ray) =================
KEY = {w.lower() for w in ["Pfahl", "zünden", "Holz", "Füßen", "Hexe", "verbrannt", "1630", "Nachbarin", "Kuh", "foltern", "gestehst", "Urteil",
                           "Scheiterhaufen", "Dorf", "Brenn", "Fackel", "Rauch", "hustest", "brennen", "Hitze", "Flammen", "schreist", "jubelt",
                           "Schlimmste", "25.000", "keiner", "Feuer"]}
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




# ================= Spanischer Stiefel props =================
FLOOR = 1500
VX, VS = 330, 1.5            # victim chair position / scale
EX = 800                     # executioner x
DEFS19 = ('<defs><radialGradient id="sTorch" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ff9a4a" stop-opacity="0.6"></stop>'
          '<stop offset="1" stop-color="#ff9a4a" stop-opacity="0"></stop></radialGradient>'
          '<linearGradient id="iron" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9aa0ac"></stop><stop offset="1" stop-color="#4a4e58"></stop></linearGradient></defs>')


def room(t, light=1.0):
    o = [DEFS19, '<rect x="-900" y="-500" width="2900" height="%s" fill="url(#xSky)"></rect>' % (FLOOR + 500)]
    o.append('<g opacity="0.55">' + stone_blocks(-900, -500, 2900, FLOOR + 500, 26, 5, base="#3a3044") + '</g>')
    o.append('<rect x="-900" y="%s" width="2900" height="1400" fill="#100c14"></rect>' % FLOOR)
    for i in range(18):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#2c2630" stroke-width="3"></line>' % (-900 + i * 180, FLOOR, -1100 + i * 240, FLOOR + 1300))
    for tx in (-80, 540, 1160):
        fl = 0.6 + 0.12 * math.sin(t * 13 + tx)
        o.append('<circle cx="%s" cy="760" r="430" fill="url(#sTorch)" opacity="%s"></circle>' % (tx, f(light * fl)))
        o.append('<rect x="%s" y="780" width="20" height="90" fill="#3a2010"></rect>' % (tx - 10))
        o.append(flames(tx, 785, 46, 90, t, tx))
    for cx in (130, 960):
        o.append(chain_links((cx, 380), (cx + 40, 640), 9, 18))
    return "".join(o)


def seated_pose(t, flail=0.6):
    w = math.sin(t * 11) * flail
    P = {'hip': (0, -210), 'knee': (110, -215), 'ankle': (240, -200), 'knee2': (95, -205), 'ankle2': (100 + 10 * w, -10),
         'neck': (-6 + 6 * w, -380), 'shoulder': (-8 + 5 * w, -362), 'head': (2 + 12 * w, -440 + 4 * abs(w)),
         'elbow': (30, -282), 'hand': (80, -226), 'elbow2': (12, -286), 'hand2': (66, -230)}
    return P


def to_w(p, X=VX, Y=FLOOR, S=VS):
    return (X + p[0] * S, Y + p[1] * S)


def chair():
    o = '<rect x="%s" y="1180" width="210" height="34" fill="#6a4424" stroke="#ff2d55" stroke-width="2.5"></rect>' % (VX - 130)
    o += '<rect x="%s" y="760" width="30" height="740" fill="#5a3418" stroke="#ff2d55" stroke-width="2"></rect>' % (VX - 140)
    o += '<rect x="%s" y="1214" width="24" height="286" fill="#5a3418"></rect><rect x="%s" y="1214" width="24" height="286" fill="#5a3418"></rect>' % (VX - 120, VX + 50)
    o += '<rect x="%s" y="1150" width="190" height="20" fill="#7a5030" stroke="#ff2d55" stroke-width="2"></rect>' % (VX - 110)   # armrest
    # stool under the leg
    o += '<rect x="640" y="1225" width="110" height="26" fill="#6a4424" stroke="#ff2d55" stroke-width="2"></rect>'
    o += '<rect x="652" y="1251" width="18" height="249" fill="#5a3418"></rect><rect x="720" y="1251" width="18" height="249" fill="#5a3418"></rect>'
    return o


def wedges_in(t):
    return len([s for s in STRIKES if T["keil1"] - 0.05 <= s <= t])


def boot(t, P, clamp_k=1.0, nw=0, glow=0.0, crack=0.0):
    """iron plates around the shin, screws and wedges, in world coords."""
    k = to_w(P["knee"]); a = to_w(P["ankle"])
    ang = math.degrees(math.atan2(a[1] - k[1], a[0] - k[0]))
    L = math.hypot(a[0] - k[0], a[1] - k[1])
    gap = lerp(40, 22, clamp_k)
    o = ['<g transform="translate(%s %s) rotate(%s)">' % (f(k[0]), f(k[1]), f(ang))]
    o.append('<rect x="20" y="%s" width="%s" height="28" rx="4" fill="url(#iron)" stroke="#ff2d55" stroke-width="2.5"></rect>' % (f(-gap - 28), f(L - 30)))
    o.append('<rect x="20" y="%s" width="%s" height="28" rx="4" fill="url(#iron)" stroke="#ff2d55" stroke-width="2.5"></rect>' % (f(gap), f(L - 30)))
    for i, sx in enumerate((50, L / 2, L - 40)):
        rot = clamp_k * 720 + i * 40
        o.append('<rect x="%s" y="%s" width="10" height="%s" fill="#c8c8d0"></rect>' % (f(sx - 5), f(-gap - 50), f(2 * gap + 100)))
        for yy in (-gap - 56, gap + 50):
            w_ = 26 * abs(math.cos(math.radians(rot)))
            o.append('<rect x="%s" y="%s" width="%s" height="10" fill="#e0e0e8" stroke="#555" stroke-width="1"></rect>' % (f(sx - w_ - 4), f(yy), f(2 * w_ + 8)))
    # wedges hammered between top plate and shin
    for i in range(nw):
        wx = 70 + i * (L - 120) / 4.0
        depth = 28
        o.append('<path d="M %s %s L %s %s L %s %s Z" fill="#8a5a30" stroke="#ff2d55" stroke-width="2"></path>' % (
            f(wx - 14), f(-gap - 22 - 46 + depth * 0.3), f(wx + 14), f(-gap - 22 - 46 + depth * 0.3), f(wx), f(-gap + 10)))
    if glow > 0:
        o.append('<rect x="10" y="%s" width="%s" height="%s" fill="none" stroke="#ff2a3d" stroke-width="12" opacity="%s" filter="url(#glow)"></rect>' % (
            f(-gap - 30), f(L - 10), f(2 * gap + 60), f(glow)))
    if crack > 0:
        r = random.Random(7)
        for c in range(int(1 + 3 * crack)):
            cx = L * (0.35 + 0.12 * c)
            d = "M %s %s" % (f(cx), f(-gap + 4))
            yy = -gap + 4
            while yy < gap - 4:
                yy += 9; d += " L %s %s" % (f(cx + r.uniform(-10, 10)), f(yy))
            o.append('<path d="%s" stroke="#ff2a3d" stroke-width="7" fill="none" filter="url(#glow)" opacity="%s"></path>' % (d, f(min(1, crack * 1.5))))
            o.append('<path d="%s" stroke="#fff" stroke-width="2.5" fill="none"></path>' % d)
    o.append('</g>')
    return "".join(o)


def swing_angle(t):
    """hammer angle (deg, world): -70 raised, -222 hit."""
    up, hit = -70.0, -197.0
    best = up
    for s in STRIKES:
        d = t - s
        if -0.32 <= d <= 0:
            return lerp(up, hit, ((d + 0.32) / 0.32) ** 2)
        if 0 < d <= 0.3:
            return lerp(hit, up, ease(d / 0.3))
    return best + 6 * math.sin(t * 3)


def executioner(t, idle=False):
    E = stand(0, 0, -1)
    X, Y, S = EX, FLOOR, 1.45
    sh = to_w(E["shoulder"], X, Y, S)
    th = math.radians(-70 + 6 * math.sin(t * 3) if idle else swing_angle(t))
    R = 245
    hand = (sh[0] + 0.55 * R * math.cos(th), sh[1] + 0.55 * R * math.sin(th))
    head = (sh[0] + R * math.cos(th), sh[1] + R * math.sin(th))
    loc = lambda p: ((p[0] - X) / S, (p[1] - Y) / S)
    perp = (-math.sin(th), math.cos(th))
    el = ((sh[0] + hand[0]) / 2 + 30 * perp[0], (sh[1] + hand[1]) / 2 + 30 * perp[1])
    E["hand"] = loc(hand); E["elbow"] = loc(el); E["hand2"] = loc((hand[0] + 8, hand[1] + 6)); E["elbow2"] = loc((el[0] + 10, el[1] + 8))
    o = '<g transform="translate(%s %s) scale(%s)">%s</g>' % (X, Y, S, character(E, -1, "exec", "stern", hat="hood", t=t))
    o += '<path d="M %s %s L %s %s" stroke="#5a3418" stroke-width="16" stroke-linecap="round"></path>' % (f(hand[0]), f(hand[1]), f(head[0]), f(head[1]))
    hd = math.degrees(th)
    o += '<g transform="translate(%s %s) rotate(%s)"><rect x="-26" y="-34" width="52" height="68" rx="6" fill="url(#iron)" stroke="#ff2d55" stroke-width="3"></rect></g>' % (f(head[0]), f(head[1]), f(hd))
    return o


def last_strike(t):
    p = [s for s in STRIKES if s <= t]
    return (t - p[-1]) if p else 9.0


def victim_seated(t, expr="scream", flail=0.6, clamp_k=1.0, nw=0, glow=0.0, crack=0.0, kind="victim"):
    P = seated_pose(t, flail)
    o = chair()
    o += '<g transform="translate(%s %s) scale(%s)">%s</g>' % (VX, FLOOR, VS, character(P, 1, kind, expr, hat="longhair", t=t))
    for hp in (P["hand"], P["hand2"]):
        x, y = to_w(hp)
        o += '<ellipse cx="%s" cy="%s" rx="20" ry="9" fill="none" stroke="#d8b070" stroke-width="6"></ellipse>' % (f(x), f(y + 6))
    o += boot(t, P, clamp_k, nw, glow, crack)
    return o, to_w(P["head"])


def chamber(t, expr="scream", flail=0.6, clamp_k=1.0, nw=0, glow=0.0, crack=0.0, exec_on=True, idle=False, light=1.0):
    o = room(t, light)
    vo, head = victim_seated(t, expr, flail, clamp_k, nw, glow, crack)
    o += vo
    if exec_on:
        o += executioner(t, idle)
    # impact sparks
    d = last_strike(t)
    if d < 0.18 and exec_on and not idle:
        r = random.Random(int(t * 7))
        for i in range(10):
            a = r.uniform(0, 2 * math.pi); v = r.uniform(30, 110) * (d / 0.18 + 0.3)
            o += '<circle cx="%s" cy="%s" r="4" fill="#ffd27a"></circle>' % (f(585 + math.cos(a) * v), f(1120 + math.sin(a) * v))
    return o, head


def impact_over(t, k=0.25):
    d = last_strike(t)
    if d < 0.12:
        return '<rect width="1080" height="1920" fill="#fff" opacity="%s"></rect>' % f(k * (1 - d / 0.12))
    return ''


def hshake(t, amp=14):
    d = last_strike(t)
    if d < 0.25:
        return amp * (1 - d / 0.25) * math.sin(t * 90)
    return 0


def judges_table(t, point=0.0, shout=False, scribe=True):
    o = room(t, 0.9)
    xs = (300, 540, 780)
    for i, x in enumerate(xs):
        J = stand(x, 1240, 1 if i == 0 else -1)
        if i == 1:
            J["elbow"] = (x - 50, lerp(1000, 900, point)); J["hand"] = (x - lerp(60, 170, point), lerp(1060, 820, point))
        o += character(J, -1 if i else 1, "judge", "scream" if (shout and i == 1) else "stern", hat="coif", t=t)
    o += '<rect x="120" y="1180" width="840" height="60" fill="#5a3418" stroke="#ff2d55" stroke-width="3"></rect>'
    o += '<rect x="140" y="1240" width="800" height="260" fill="#3a2010" stroke="#ff2d55" stroke-width="2"></rect>'
    for cx in (200, 880):
        o += '<rect x="%s" y="1120" width="16" height="60" fill="#eee"></rect>' % (cx - 8) + flames(cx, 1120, 18, 34, t, cx)
    o += '<path d="M 420 1176 l 120 0 l 8 -6 l -120 0 Z" fill="#e8dcc0"></path>'
    return o




# ================= Hexenverbrennung props =================
G = 1180            # village ground
PY = G - 170        # pyre platform top
SX = 540            # stake x


def fire_level(t):
    """0..1 how big the fire is at time t"""
    if t < T["wie"]:                       # hook: fire already licking
        return 0.3 + 0.1 * clamp(t / 4)
    if t < T["haelt"] - 0.2:
        return 0.0
    if t < T["flammen"]:
        return lerp(0.12, 0.4, clamp((t - T["haelt"]) / (T["flammen"] - T["haelt"])))
    if t < T["das"]:
        return lerp(0.4, 0.85, clamp((t - T["flammen"]) / 2.0))
    if t >= T["sie_end"]:
        return 0.3 + 0.1 * clamp((t - T["sie_end"]) / 4)
    return 0.5


def smoke_level(t):
    if t < T["wie"]:
        return 0.5
    if t < T["rauch"] - 0.2:
        return 0.0 if t > T["haelt"] - 0.2 or t < T["wie"] else 0.0
    if t < T["das"]:
        return clamp((t - T["rauch"] + 0.2) / 2.0) * 0.9
    if t >= T["sie_end"]:
        return 0.5
    return 0.6


def pyre(t, fire=0.0, smoke=0.0):
    o = []
    # log pile
    r = random.Random(4)
    for row in range(5):
        y = G - 30 - row * 34
        w = 380 - row * 40
        for i in range(int(w / 46)):
            x = SX - w / 2 + 23 + i * 46 + r.uniform(-6, 6)
            o.append('<g transform="rotate(%s %s %s)"><rect x="%s" y="%s" width="120" height="30" rx="14" fill="#6a4424" stroke="#ff2d55" stroke-width="1.5"></rect>'
                     '<circle cx="%s" cy="%s" r="11" fill="#a07040" stroke="#4a2e18" stroke-width="3"></circle></g>' % (
                         f(r.uniform(-25, 25)), f(x), f(y), f(x - 60), f(y - 15), f(x + 56), f(y)))
    o.append('<rect x="%s" y="%s" width="260" height="22" fill="#5a3418" stroke="#ff2d55" stroke-width="2"></rect>' % (SX - 130, PY))
    # stake
    o.append('<rect x="%s" y="%s" width="30" height="%s" fill="#4a2e18" stroke="#ff2d55" stroke-width="2"></rect>' % (SX - 15, PY - 560, G - PY + 560))
    return "".join(o)


def fire_fx(t, fire, smoke):
    o = []
    if fire > 0:
        o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#ff7a2a" opacity="%s" filter="url(#glowBig)"></ellipse>' % (
            SX, G - 80, f(200 + 120 * fire), f(80 + 140 * fire), f(0.25 + 0.4 * fire)))
        n = int(5 + 9 * fire)
        for i in range(n):
            x = SX - 190 + i * 380 / max(1, n - 1)
            h = (60 + 360 * fire) * (0.6 + 0.4 * math.sin(i * 2.3 + t * 3)) * (1 - 0.35 * abs(x - SX) / 200)
            o.append(flames(x, G - 60 - 40 * fire, 46 + 40 * fire, h, t, i * 7 + 1))
        # sparks
        r = random.Random(int(t * 10))
        for i in range(int(10 + 25 * fire)):
            sx = SX + r.uniform(-200, 200); sy = G - 100 - r.uniform(0, 600) * fire - (t * 200 % 300)
            o.append('<circle cx="%s" cy="%s" r="%s" fill="#ffcf6a" opacity="%s"></circle>' % (f(sx), f(sy), f(r.uniform(2, 5)), f(r.uniform(0.4, 1))))
    if smoke > 0:
        for i in range(14):
            ph = (t * 0.35 + i / 14.0) % 1.0
            x = SX + 60 * math.sin(i * 1.7 + t) + 120 * ph * (1 if i % 2 else -1)
            y = PY - 50 - ph * 900
            o.append('<circle cx="%s" cy="%s" r="%s" fill="#6a6470" opacity="%s" filter="url(#xBlur14)"></circle>' % (
                f(x), f(y), f(60 + 160 * ph), f(smoke * 0.3 * (1 - ph))))
    return "".join(o)


def witch_hat(head, s=1.0, t=0.0):
    hx, hy = head
    tip_x = hx + (60 + 8 * math.sin(t * 3)) * s
    o = '<g>'
    o += '<path d="M %s %s Q %s %s %s %s Q %s %s %s %s Z" fill="#141018" stroke="#ff2d55" stroke-width="3"></path>' % (
        f(hx - 46 * s), f(hy - 40 * s), f(hx - 10 * s), f(hy - 140 * s), f(tip_x), f(hy - 215 * s), f(hx + 20 * s), f(hy - 120 * s), f(hx + 52 * s), f(hy - 40 * s))
    o += '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#141018" stroke="#ff2d55" stroke-width="3"></ellipse>' % (f(hx + 2 * s), f(hy - 40 * s), f(88 * s), f(16 * s))
    o += '<path d="M %s %s L %s %s" stroke="#7a2a8a" stroke-width="%s"></path>' % (f(hx - 42 * s), f(hy - 54 * s), f(hx + 48 * s), f(hy - 54 * s), f(12 * s))
    return o + '</g>'


def witch(t, expr="scream", flail=1.0):
    P = stand(SX + 6, PY, 1)
    w = math.sin(t * 10) * flail
    P["elbow"] = (SX - 40, PY - 300); P["hand"] = (SX - 30, PY - 220)
    P["elbow2"] = (SX - 34, PY - 296); P["hand2"] = (SX - 26, PY - 216)
    P["head"] = (P["head"][0] + 12 * w, P["head"][1]); P["neck"] = (P["neck"][0] + 5 * w, P["neck"][1])
    P["knee"] = (P["knee"][0] + 6 * w, P["knee"][1]); P["knee2"] = (P["knee2"][0] - 6 * w, P["knee2"][1])
    o = character(P, 1, "victim", expr, hat="longhair", t=t, dress=True)
    o += witch_hat(P["head"], 1.0, t)
    for yy in (PY - 330, PY - 200, PY - 60):
        o += '<ellipse cx="%s" cy="%s" rx="44" ry="10" fill="none" stroke="#d8b070" stroke-width="7"></ellipse>' % (SX, yy)
    return o, P["head"]


def torch_exec(x, t, reach=0.0, face=-1):
    E = stand(x, G + 40, face)
    hx = lerp(x - 40 * face * -1, SX + 170 * (1 if x > SX else -1), reach)
    hy = lerp(G - 260, G - 70, reach)
    E["hand"] = (hx, hy); E["elbow"] = ((E["shoulder"][0] + hx) / 2, (E["shoulder"][1] + hy) / 2 + 30)
    o = character(E, face, "exec", "stern", hat="hood", t=t)
    o += '<path d="M %s %s L %s %s" stroke="#4a2e18" stroke-width="12" stroke-linecap="round"></path>' % (f(hx), f(hy + 30), f(hx), f(hy - 60))
    o += flames(hx, hy - 60, 30, 60, t, 99)
    return o


def square(t, fire=None, smoke=None, crowd=True, cheer=0.0, exec_reach=None, expr="scream", flail=1.0):
    fire = fire_level(t) if fire is None else fire
    smoke = smoke_level(t) if smoke is None else smoke
    o = village(t)
    o += '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#ff5a1a" opacity="%s"></rect>' % f(0.08 * fire)
    o += pyre(t, fire, smoke)
    wo, head = witch(t, expr, flail)
    o += wo
    if exec_reach is not None:
        o += torch_exec(780, t, exec_reach)
    o += fire_fx(t, fire, smoke)
    if crowd:
        o += crowd_bank(t, [-60, 90, 240], G + 230, 1.15, torches=True, point=cheer < 0.5, shout=True, seed=21)
        o += crowd_bank(t, [840, 990, 1140], G + 230, 1.15, torches=True, point=cheer < 0.5, shout=True, seed=22)
    return o, head


def cow(x, y):
    o = '<g transform="translate(%s %s)">' % (x, y)
    o += '<ellipse cx="0" cy="-40" rx="110" ry="46" fill="#e8e0d0" stroke="#ff2d55" stroke-width="3"></ellipse>'
    o += '<ellipse cx="-30" cy="-50" rx="30" ry="18" fill="#3a2a24"></ellipse><ellipse cx="40" cy="-30" rx="24" ry="14" fill="#3a2a24"></ellipse>'
    for lx in (-60, -30, 40, 70):
        o += '<path d="M %s -70 L %s -140" stroke="#e8e0d0" stroke-width="16" stroke-linecap="round"></path>' % (lx, lx + 8)
    o += '<ellipse cx="130" cy="-24" rx="40" ry="28" fill="#e8e0d0" stroke="#ff2d55" stroke-width="3"></ellipse>'
    o += '<path d="M 140 -36 l 10 -6 M 150 -36 l -10 -6" stroke="#222" stroke-width="4"></path>'
    o += '</g>'
    return o


def label(x, y, text, t, t0, col="#fff"):
    """world-space name tag with arrow pointing down at a character"""
    if t < t0:
        return ''
    k = ease(clamp((t - t0) / 0.25))
    w_ = 26 * len(text) + 40
    o = '<g opacity="%s" transform="translate(%s %s) scale(%s)">' % (f(k), f(x), f(y - 20 * (1 - k)), f(0.8 + 0.2 * k))
    o += '<rect x="%s" y="-64" width="%s" height="54" rx="10" fill="#0a0a10" stroke="#ff2d55" stroke-width="3" opacity="0.9"></rect>' % (f(-w_ / 2), f(w_))
    o += '<path d="M -14 -10 L 14 -10 L 0 12 Z" fill="#ff2d55"></path>'
    o += '<text x="0" y="-25" text-anchor="middle" font-family="Anton" font-size="38" fill="%s">%s</text>' % (col, text)
    return o + '</g>'


# --------------------------- shots ---------------------------
def hook_view(t, zoom_out=True, title=True, tt=None):
    tt = t if tt is None else tt
    w, head = square(tt, fire=0.3 + 0.1 * clamp(t / 4), smoke=0.5, exec_reach=0.6)
    k = ease(clamp((t - T["zuenden"] + 0.2) / 0.8)) if zoom_out else 0.0
    z = lerp(2.5, 1.0, k)
    cx = lerp(head[0] + 10, 540, k); cy = lerp(head[1] + 150, 930, k)
    over = '<rect width="1080" height="1920" fill="#ff3a00" opacity="%s"></rect>' % f(0.06 + 0.03 * math.sin(t * 9))
    if title:
        over += pop_text("SCHEITERHAUFEN!", 540, 1650, 116, t, T["zuenden"] - 0.05, "#ff2a3d", glow=True)
    sh = 6 * math.sin(t * 43) * (1 - k)
    return w, (cx + sh, cy, z), over


def shot_hook(t, t0, t1):
    return hook_view(t)


def shot_question(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w, head = square(t, fire=0.0, smoke=0.0, expr="fear", flail=0.2)
    w += label(head[0], head[1] - 230, "DU", t, t0 + 0.2, "#ff2a3d")
    over = pop_text("ALS HEXE VERBRANNT", 540, 1650, 100, t, T["hexe0"] - 0.1, "#ff2a3d", glow=True)
    return w, (540, lerp(900, 820, u), lerp(1.0, 1.35, u)), over


def shot_village(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = village(t)
    if t < T["nachbarin"] - 0.15:
        over = pop_text("DEUTSCHLAND · 1630", 540, 1650, 100, t, T["deutschland"] - 0.05, "#fff", glow=True)
        return w, (540, lerp(900, 960, u), lerp(1.0, 1.08, u)), over
    V = stand(300, G, 1)
    Vp = shift_pose(V, 2 * math.sin(t * 20), 0)
    w += character(Vp, 1, "victim", "fear", hat="longhair", t=t, dress=True) + witch_hat(Vp["head"], 1.0, t)
    N = stand(720, G, -1)
    pt = ease(clamp((t - T["nachbarin"]) / 0.3))
    N["elbow"] = (lerp(706, 650, pt), lerp(G - 270, G - 320, pt)); N["hand"] = (lerp(700, 560, pt), lerp(G - 200, G - 340, pt))
    w += character(N, -1, "crowd", "grin", hat="coif", t=t)
    w += label(Vp["head"][0], Vp["head"][1] - 230, "DU", t, T["nachbarin"] - 0.1, "#ff2a3d")
    w += label(N["head"][0], N["head"][1] - 80, "NACHBARIN", t, T["nachbarin"] + 0.1)
    if t > T["kuh"] - 0.4:
        w += cow(520, G + 60)
    over = pop_text("DIE NACHBARIN", 540, 1650, 110, t, T["nachbarin"] - 0.05, "#fff", glow=True, dur=T["kuh"] - T["nachbarin"] - 0.1)
    over += pop_text("EINE TOTE KUH", 540, 1650, 110, t, T["kuh"] - 0.2, "#ff2a3d", glow=True)
    return w, (520, 980, 1.15), over


def shot_torture(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    if t < T["urteil"] - 0.15:
        w, head = chamber(t, "scream", 1.0, 1.0, 3, 0.4, 1.0, exec_on=False)
        over = pop_text("GEFOLTERT", 540, 1650, 120, t, T["foltern"] - 0.05, "#ff2a3d", glow=True, dur=T["gestehst"] - T["foltern"])
        over += stamp_red("GESTANDEN", t, T["gestehst"] - 0.05, 1650, 130, 620)
        return w, (head[0] + 40, head[1] + 200, lerp(1.6, 1.9, u)), over
    pt = ease(clamp((t - T["scheiter"] + 0.3) / 0.25))
    w = judges_table(t, pt, shout=t > T["scheiter"] - 0.1)
    over = pop_text("DAS URTEIL:", 540, 1520, 90, t, T["urteil"] - 0.05, "#fff", glow=True)
    over += stamp_red("SCHEITERHAUFEN", t, T["scheiter"] - 0.05, 1660, 110, 820)
    return w, (540, 1000, lerp(1.05, 1.3, clamp((t - T["urteil"]) / 1.5))), over


def shot_crowd(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w, head = square(t, fire=0.0, smoke=0.0, cheer=0.0, expr="fear", flail=0.5)
    w += label(90, G - 120, "DORF", t, T["dorf"] - 0.1) + label(990, G - 120, "DORF", t, T["dorf"])
    w += label(head[0], head[1] - 230, "DU", t, t0 + 0.2, "#ff2a3d")
    over = pop_text("DAS GANZE DORF", 540, 1650, 110, t, T["dorf"] - 0.1, "#fff", glow=True, dur=T["brenn"] - T["dorf"] - 0.1)
    over += stamp_red("„BRENN, HEXE, BRENN!“", t, T["brenn"] - 0.05, 1650, 96, 900)
    return w, (540, lerp(980, 1060, u), lerp(1.0, 1.2, u)), over


def shot_torch(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    reach = ease(clamp((t - T["haelt"]) / 0.7))
    w, head = square(t, exec_reach=reach, expr="scream", flail=0.8)
    w += label(800, G - 330, "HENKER", t, T["der_henker"] + 0.1)
    ig = t - (T["haelt"] + 0.7)
    if 0 <= ig < 0.4:
        w += '<circle cx="%s" cy="%s" r="%s" fill="#ffd27a" opacity="%s" filter="url(#glowBig)"></circle>' % (SX + 170, G - 70, f(60 + 200 * ig), f(0.9 * (1 - ig / 0.4)))
    over = pop_text("DIE FACKEL", 540, 1650, 110, t, T["fackel"] - 0.1, "#ffb21a", glow=True, dur=T["rauch"] - T["fackel"] - 0.1)
    over += pop_text("DER RAUCH", 540, 1650, 110, t, T["rauch"] - 0.1, "#cfc8d8", glow=True)
    if t < T["rauch"] - 0.2:
        return w, (700, 1000, lerp(1.5, 1.8, clamp((t - t0) / 1.5))), over
    k = ease(clamp((t - T["rauch"] + 0.2) / 0.8))
    return w, (lerp(700, 560, k), lerp(1000, 760, k), lerp(1.8, 1.1, k)), over


def shot_smoke(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    cough = t > T["hustest"] - 0.1 and t < T["augen"]
    w, head = square(t, expr="pain" if int(t * 4) % 2 else "scream", flail=0.4 + 0.6 * cough)
    sm = 0.06 + 0.12 * u
    over = '<rect width="1080" height="1920" fill="#5a5060" opacity="%s"></rect>' % f(sm)
    over += '<rect width="1080" height="1920" fill="#ff4a10" opacity="%s"></rect>' % f(0.06 + 0.08 * u + 0.04 * math.sin(t * 7))
    over += pop_text("DU HUSTEST", 540, 1650, 110, t, T["hustest"] - 0.1, "#fff", glow=True, dur=T["hitze"] - T["hustest"] - 0.2)
    over += pop_text("DIE HITZE", 540, 1650, 130, t, T["hitze"] - 0.1, "#ff2a3d", glow=True)
    return w, (head[0] + 10 + 4 * math.sin(t * 31), head[1] + 120, lerp(2.2, 2.6, u)), over


def shot_flames(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    cheer = 1.0 if t > T["jubelt"] - 0.4 else 0.0
    w, head = square(t, cheer=cheer, expr="scream", flail=1.4)
    over = '<rect width="1080" height="1920" fill="#ff3a00" opacity="%s"></rect>' % f(0.08 + 0.06 * math.sin(t * 11))
    over += pop_text("DIE FLAMMEN", 540, 1650, 120, t, T["flammen"] - 0.1, "#ff2a3d", glow=True, dur=T["jubelt"] - T["flammen"] - 0.3)
    over += pop_text("DAS DORF JUBELT", 540, 1650, 110, t, T["jubelt"] - 0.3, "#ffb21a", glow=True)
    z = lerp(1.6, 1.0, ease(clamp((t - t0) / (t1 - t0))))
    return w, (540, lerp(880, 930, u), z), over


def shot_twist(t, t0, t1):
    w = '<rect x="-900" y="-500" width="2900" height="3000" fill="#050407"></rect>'
    if t < T["allein"] - 0.15:
        over = pop_text("DAS SCHLIMMSTE?", 540, 960, 110, t, T["schlimmste"] - 0.15, "#fff", glow=True)
        return w, (540, 960, 1.0), over
    k = clamp((t - T["allein"]) / (T["menschen"] + 0.3 - T["allein"]))
    n = int(25000 * ease(k))
    # rows of tiny stakes with flames
    shown = int(120 * k)
    for i in range(shown):
        x = 120 + (i % 12) * 76; y = 640 + (i // 12) * 70
        w += '<rect x="%s" y="%s" width="6" height="40" fill="#7a5030"></rect>' % (x - 3, y - 40)
        w += '<circle cx="%s" cy="%s" r="9" fill="#ff7a2a" opacity="0.9" filter="url(#glow)"></circle>' % (x, y - 4)
    over = '<text x="540" y="520" text-anchor="middle" font-family="Anton" font-size="190" fill="#ff2a3d" stroke="#000" stroke-width="10" paint-order="stroke">%s</text>' % (
        "{:,}".format(n).replace(",", "."))
    over += pop_text("MENSCHEN", 540, 1500, 100, t, T["allein"] + 0.3, "#fff", glow=True)
    over += pop_text("KEINE EINZIGE HEXE", 540, 1650, 100, t, T["keiner"] - 0.1, "#ff2a3d", glow=True)
    return w, (540, 960, 1.0), over


def shot_end(t, t0, t1):
    tt = t - T["sie_end"]
    w, cam, over = hook_view(tt, zoom_out=False, title=False, tt=t)
    over += pop_text("UND WIEDER…", 540, 1650, 110, t, T["feuer_end"] - 0.1, "#ff2a3d", glow=True)
    return w, cam, over


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["deutschland"] - 0.15, shot_village), (T["foltern"] - 0.25, shot_torture),
    (T["das_ganze"] - 0.1, shot_crowd), (T["der_henker"] - 0.1, shot_torch), (T["du_h"] - 0.1, shot_smoke), (T["die_fl"] - 0.1, shot_flames),
    (T["das"] - 0.1, shot_twist), (T["sie_end"] - 0.05, shot_end),
]
