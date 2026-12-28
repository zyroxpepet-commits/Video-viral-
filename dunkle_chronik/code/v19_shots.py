
# ================= Spanischer Stiefel shots (x-ray) =================
KEY = {w.lower() for w in ["SCHLAGEN", "KEILE", "BEIN", "KNOCHEN", "BRECHEN", "Spanischen", "Stiefel", "1600", "Hexe", "unschuldig", "Henker",
                           "Eisenplatten", "schraubt", "Langsam", "Richter", "Gestehe", "Hammer", "Keil", "zweite", "knackt", "taub",
                           "einer", "gestehst", "laufen", "Schlimmste", "wirklich", "Gesetz"]}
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
    o = [DEFS19, stone_blocks(-900, -500, 2900, FLOOR + 500, 26, 5, base="#5a5466")]
    o.append('<rect x="-900" y="%s" width="2900" height="1400" fill="#1c1820"></rect>' % FLOOR)
    for i in range(18):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#2c2630" stroke-width="3"></line>' % (-900 + i * 180, FLOOR, -1100 + i * 240, FLOOR + 1300))
    for tx in (-80, 540, 1160):
        fl = 0.85 + 0.15 * math.sin(t * 13 + tx)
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
    return len([s for s in STRIKES if T["keil1"] - 0.05 <= s <= t and s < T["taub_dein"]])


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


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    nw = 2
    w, head = chamber(t, "scream", 1.2, 1.0, nw, 0.0, 0.0)
    k = ease(clamp((t - 2.3) / 0.8))
    z = lerp(2.2, 1.15, k)
    cx = lerp(head[0] + 70, 560, k); cy = lerp(head[1] + 90, 1060, k)
    over = impact_over(t, 0.3)
    over += pop_text("KEILE INS BEIN!", 540, 1640, 110, t, 2.9, RED, glow=True)
    return w, (cx + hshake(t, 18), cy, z), over


def shot_question(t, t0, t1):
    w, head = chamber(t, "fear", 0.3, 1.0, 0, 0.6 + 0.3 * math.sin(t * 7), 0.0, exec_on=True, idle=True)
    over = pop_text("SPANISCHER STIEFEL?", 540, 1640, 104, t, T["spanischen"] - 0.05, "#ffb21a", glow=True)
    u = (t - t0) / (t1 - t0)
    return w, (600, 1150, lerp(1.6, 1.8, u)), over


def shot_city(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = village(t)
    over = pop_text("DEUTSCHLAND", 540, 1600, 120, t, T["deutschland"] - 0.05, "#fff", glow=True)
    over += pop_text("UM 1600", 540, 1740, 130, t, T["jahr"] - 0.05, "#ffb21a", glow=True)
    return w, (540, lerp(900, 980, u), lerp(1.0, 1.08, u)), over


def shot_accuse(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = village(t)
    w += crowd_bank(t, [620, 740, 860, 980, 1100], 1180, 1.0, torches=True, point=True, shout=True, seed=11)
    Wm = stand(300, 1180, 1)
    Wm["elbow"] = (330, 950); Wm["hand"] = (330, 860); Wm["elbow2"] = (270, 950); Wm["hand2"] = (300, 870)
    inn = t > T["und_du"]
    w += character(shift_pose(Wm, 3 * math.sin(t * 30), 0), 1, "victim", "scream" if inn else "fear", hat="longhair", t=t)
    G = stand(130, 1180, 1); G["hand"] = (250, 960); G["elbow"] = (200, 1000)
    w += character(G, 1, "exec", "stern", hat="cap", t=t)
    over = stamp_red("HEXE!", t, T["hexe"] - 0.1, 1620, 150, 460)
    over += pop_text("„ICH BIN UNSCHULDIG!“", 540, 1780, 80, t, T["unschuldig"] - 0.3, "#fff", glow=True)
    return w, (lerp(520, 480, u), 920, lerp(1.0, 1.15, u)), over


def shot_plates(t, t0, t1):
    k = clamp((t - T["schraubt"]) / (T["langsam"] + 0.6 - T["schraubt"]))
    nwx = 0
    w, head = chamber(t, "fear" if k < 0.5 else "pain", 0.3 + k, k, nwx, 0.5 * (t > T["eisenplatten"] - 0.1), 0.0, exec_on=False)
    # henchman screwing (hands on screw)
    H = kneel(820, FLOOR, -1)
    H["hand"] = (700 + 16 * math.cos(t * 8), 1105 + 10 * math.sin(t * 8)); H["elbow"] = (760, 1250)
    H["hand2"] = (712 - 16 * math.cos(t * 8), 1112 - 10 * math.sin(t * 8)); H["elbow2"] = (770, 1270)
    w += '<g transform="translate(820 %s) scale(1.45) translate(-820 %s)">%s</g>' % (FLOOR, -FLOOR, character(H, -1, "exec", "stern", hat="hood", t=t))
    over = pop_text("ZWEI EISENPLATTEN", 540, 1600, 100, t, T["eisenplatten"] - 0.1, "#fff", glow=True, dur=T["schraubt"] - T["eisenplatten"])
    over += pop_text("ZUGESCHRAUBT", 540, 1600, 110, t, T["schraubt"] - 0.05, RED, glow=True, dur=T["langsam"] - T["schraubt"])
    over += pop_text("LANGSAM…", 540, 1600, 130, t, T["langsam"] - 0.05, RED, glow=True)
    z = lerp(1.5, 2.0, ease(clamp((t - t0) / (t1 - t0))))
    cx = lerp(560, 600, k); cy = lerp(1080, 1150, k)
    if t < T["eisenplatten"] - 0.3:
        z, cx, cy = 1.15, 560, 1060
    return w, (cx, cy, z), over


def shot_judges(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    if t < T["schweigst"] - 0.25:
        pt = ease(clamp((t - T["gestehe"] + 0.3) / 0.25))
        w = judges_table(t, pt, shout=t > T["gestehe"] - 0.1)
        over = pop_text("DIE RICHTER", 540, 1600, 110, t, T["richter"] - 0.1, "#fff", glow=True, dur=T["gestehe"] - T["richter"] - 0.1)
        over += stamp_red("GESTEHE!", t, T["gestehe"] - 0.05, 1640, 140, 640)
        z = 1.1 if t < T["gestehe"] - 0.1 else lerp(1.1, 1.6, ease(clamp((t - T["gestehe"]) / 0.3)))
        return w, (540, lerp(1000, 960, u), z), over
    w, head = chamber(t, "fear", 0.15, 1.0, 0, 0.0, 0.0, exec_on=True, idle=True)
    over = pop_text("DU SCHWEIGST.", 540, 1640, 110, t, T["schweigst"] - 0.1, "#fff", glow=True)
    return w, (head[0] + 30, head[1] + 80, 2.4), over


def shot_hammer(t, t0, t1):
    nw = wedges_in(t)
    cr = 1.0 if t > T["knackt"] else 0.0
    idle = t < T["keil1"] - 0.4
    w, head = chamber(t, "scream" if not idle else "fear", 0.4 + 0.8 * (not idle), 1.0, nw, 0.0, cr, idle=idle)
    over = impact_over(t, 0.35 if t > T["knackt"] - 0.05 else 0.22)
    if t > T["knackt"]:
        over += '<rect width="1080" height="1920" fill="#ff0020" opacity="%s"></rect>' % f(0.22 * (1 - clamp((t - T["knackt"]) / 0.4)))
    over += pop_text("DER HAMMER", 540, 1600, 120, t, T["hammer"] - 0.1, "#fff", glow=True, dur=T["keil1"] - T["hammer"] - 0.1)
    over += stamp_red("1. KEIL", t, T["keil1"] - 0.05, 1640, 140, 460)
    over += stamp_red("2. KEIL", t, T["zweite"], 1640, 140, 460)
    over += stamp_red("KNACK!", t, T["knackt"] - 0.02, 1640, 160, 520)
    z = 1.2
    cx, cy = 600, 1060
    if t > T["knochen1"] - 0.1:   # punch-in on the bone
        z = lerp(1.2, 2.3, ease(clamp((t - T["knochen1"] + 0.1) / 0.35))); cx, cy = 600, 1140
    return w, (cx + hshake(t, 22), cy, z), over


def shot_numb(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w, head = chamber(t, "pain", 0.15, 1.0, 3, 0.0, 1.0, exec_on=True)
    d = last_strike(t)
    over = '<rect width="1080" height="1920" fill="#06070c" opacity="%s"></rect>' % f(0.45 + 0.1 * u)
    if d < 0.2:
        over += '<rect width="1080" height="1920" fill="#fff" opacity="%s"></rect>' % f(0.12 * (1 - d / 0.2))
    over += pop_text("TAUB…", 540, 1600, 130, t, T["taub"] - 0.1, "#9fb0c8", glow=True, dur=T["hammer2"] - T["taub"] - 0.4)
    over += pop_text("NUR DER HAMMER", 540, 1600, 100, t, T["hammer2"] - 0.4, RED, glow=True)
    return w, (head[0] + 30 + hshake(t, 6), head[1] + 70, lerp(2.2, 2.6, u)), over


def shot_more(t, t0, t1):
    if t >= T["gestehst"] - 0.15:
        w = judges_table(t, 0.0, shout=False)
        k = clamp((t - T["gestehst"]) / 0.4)
        S = stand(900, 1500, -1)
        S["hand"] = (560 + 20 * math.sin(t * 14), 1170); S["elbow"] = (700, 1150)
        over = stamp_red("GESTANDEN.", t, T["gestehst"] - 0.05, 1640, 140, 700)
        over += pop_text("WAS SIE HÖREN WOLLEN", 540, 1780, 76, t, T["gestehst"] + 0.8, "#fff", glow=True)
        return w, (540, 1100, lerp(1.2, 1.7, k)), over
    nw = 3 + len([s for s in STRIKES if T["keil3"] - 0.05 <= s <= t])
    w, head = chamber(t, "scream", 1.2, 1.0, min(4, nw), 0.0, 1.0)
    over = impact_over(t, 0.28)
    over += stamp_red("3. KEIL", t, T["keil3"] - 0.05, 1640, 140, 460)
    over += stamp_red("NOCH EINER!", t, T["einer"] - 0.05, 1640, 120, 720)
    alt = int((t - t0) / 0.6) % 2
    if alt:
        return w, (head[0] + 30 + hshake(t), head[1] + 80, 2.3), over
    return w, (600 + hshake(t, 20), 1100, 1.5), over


def shot_after(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = room(t, 0.6)
    P = {'hip': (0, -60), 'knee': (130, -50), 'ankle': (260, -30), 'knee2': (110, -80), 'ankle2': (200, -20),
         'neck': (-60, -220), 'shoulder': (-58, -205), 'head': (-50 + 4 * math.sin(t * 2), -280),
         'elbow': (-10, -130), 'hand': (40, -70), 'elbow2': (-90, -120), 'hand2': (-80, -40)}
    w += '<g transform="translate(380 %s) scale(1.5)">%s</g>' % (FLOOR, character(P, 1, "victim", "pain", hat="longhair", t=t))
    kx, ky = 380 + 130 * 1.5, FLOOR - 50 * 1.5; ax, ay = 380 + 260 * 1.5, FLOOR - 30 * 1.5
    g = 0.6 + 0.4 * math.sin(t * 6)
    w += '<path d="M %s %s L %s %s" stroke="#ff2a3d" stroke-width="40" opacity="%s" filter="url(#glowBig)"></path>' % (f(kx), f(ky), f(ax), f(ay), f(g))
    w += '<path d="M 820 1500 L 760 1080 M 740 1090 L 800 1080" stroke="#7a5030" stroke-width="16" stroke-linecap="round"></path>'
    over = '<rect width="1080" height="1920" fill="#000" opacity="0.25"></rect>'
    over += pop_text("NIE WIEDER LAUFEN", 540, 1640, 110, t, T["viele"] + 0.5, RED, glow=True)
    return w, (560, 1300, lerp(1.3, 1.45, u)), over


def law_page(t):
    o = '<rect x="-900" y="-500" width="2900" height="3000" fill="#1a1410"></rect>'
    o += '<rect x="130" y="560" width="820" height="1020" rx="10" fill="#e6d6b2" stroke="#8a6a3a" stroke-width="6"></rect>'
    o += '<text x="540" y="660" text-anchor="middle" font-family="Pirata One" font-size="54" fill="#3a2410">Constitutio Criminalis</text>'
    o += '<text x="540" y="725" text-anchor="middle" font-family="Pirata One" font-size="62" fill="#3a2410">Theresiana · 1768</text>'
    o += '<line x1="200" y1="760" x2="880" y2="760" stroke="#3a2410" stroke-width="3"></line>'
    # engraving of the boot
    o += '<g transform="translate(540 1020)" stroke="#3a2410" stroke-width="5" fill="none">'
    o += '<path d="M -260 -50 L 200 -50 L 200 -10 L -260 -10 Z M -260 30 L 200 30 L 200 70 L -260 70 Z"></path>'
    for x in (-200, -20, 160):
        o += '<path d="M %s -110 L %s 130 M %s -110 L %s -110 M %s 130 L %s 130"></path>' % (x, x, x - 30, x + 30, x - 30, x + 30)
    o += '<path d="M 200 -10 Q 260 10 230 120 L 300 160 L 300 200 L 180 200 L 160 30"></path>'
    o += '<path d="M -100 -50 L -80 -130 L -60 -50 M 60 -50 L 80 -130 L 100 -50"></path></g>'
    for i in range(7):
        o += '<line x1="200" y1="%s" x2="%s" y2="%s" stroke="#6a5030" stroke-width="4" opacity="0.6"></line>' % (1300 + i * 36, 880 - (i % 3) * 60, 1300 + i * 36)
    return o


def shot_twist(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    if t < T["wirklich"] - 0.3:
        w, head = chamber(t, "pain", 0.2, 1.0, 4, 0.5, 1.0, exec_on=True, idle=True, light=0.7)
        over = '<rect width="1080" height="1920" fill="#000" opacity="0.3"></rect>'
        over += pop_text("DAS SCHLIMMSTE?", 540, 1620, 116, t, T["schlimmste"] - 0.15, RED, glow=True)
        return w, (560, 1060, 1.2), over
    w = law_page(t)
    over = pop_text("ES GAB ES WIRKLICH", 540, 1570, 96, t, T["wirklich"] - 0.3, "#fff", glow=True)
    over += pop_text("NOCH IM 18. JH.", 540, 1700, 100, t, T["jh"] - 0.2, "#ffb21a", glow=True)
    over += pop_text("IM GESETZ!", 540, 1830, 110, t, T["gesetz"] - 0.1, RED, glow=True)
    return w, (540, 1060, lerp(0.95, 1.05, u)), over


def shot_end(t, t0, t1):
    if t >= T["loop"]:
        return shot_hook(t - T["loop"], 0, 1)
    u = (t - t0) / (t1 - t0)
    w, head = chamber(t, "pain", 0.3, 1.0, 4, 0.7 + 0.3 * math.sin(t * 8), 1.0, exec_on=True, idle=True)
    over = pop_text("MAN NANNTE ES:", 540, 1480, 90, t, T["man2"] - 0.05, "#fff", glow=True)
    over += stamp_red("SPANISCHER STIEFEL", t, T["stiefel"] - 0.3, 1660, 104, 900)
    return w, (580, 1080, lerp(1.1, 1.3, u)), over


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["deutschland"] - 0.15, shot_city), (T["man"] - 0.1, shot_accuse),
    (T["der"] - 0.1, shot_plates), (T["die"] - 0.1, shot_judges), (T["dann2"] - 0.1, shot_hammer), (T["taub_dein"] - 0.1, shot_numb),
    (T["noch1"] - 0.1, shot_more), (T["viele"] - 0.1, shot_after), (T["und_das"] - 0.1, shot_twist), (T["man2"] - 0.1, shot_end),
]
