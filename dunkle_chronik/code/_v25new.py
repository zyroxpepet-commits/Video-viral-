

def horse(x, y, face=1, t=0.0, run=0.0, rear=0.0, s=1.0, dark=0.0):
    """side-view horse, hooves at (x,y). run: gallop amount; rear: 0..1 front up."""
    ph = t * 9
    g = []
    def L(px, py, ang1, ang2, l1=70, l2=72, w1=15, w2=9):
        a1, a2 = math.radians(ang1), math.radians(ang1 + ang2)
        k = (px + math.sin(a1) * l1, py + math.cos(a1) * l1)
        h = (k[0] + math.sin(a2) * l2, k[1] + math.cos(a2) * l2)
        return ('<path d="M%s %s L %s %s L %s %s" stroke="#4a2a1a" stroke-width="%s" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>'
                '<path d="M%s %s L %s %s L %s %s" stroke="#ff4d6d" stroke-width="2.5" fill="none" opacity="0.9"></path>'
                '<rect x="%s" y="%s" width="22" height="12" rx="3" fill="#1e1010"></rect>') % (
            f(px), f(py), f(k[0]), f(k[1]), f(h[0]), f(h[1]), w1, f(px), f(py), f(k[0]), f(k[1]), f(h[0]), f(h[1]), f(h[0] - 11), f(h[1] - 6))
    # legs (local coords: facing right, hooves at y=0)
    sw = run
    hind = [L(-92, -160, -20 * sw * math.sin(ph) - 20 * sw, 30 * sw * max(0, math.sin(ph)), 82, 82, 30, 14),
            L(-66, -160, 20 * sw * math.sin(ph) - 12 * sw, 25 * sw * max(0, -math.sin(ph)), 82, 82, 30, 14)]
    fa = -40 * rear
    front = [L(78, -160, 25 * sw * math.sin(ph + 1) + fa + 10 * sw, -60 * rear - 30 * sw * max(0, math.sin(ph + 1)), 82, 82, 28, 14),
             L(102, -160, -25 * sw * math.sin(ph + 1) + fa - 5 * sw, -60 * rear - 20 * sw * max(0, -math.sin(ph + 1)), 82, 82, 28, 14)]
    g.append(hind[1]); g.append(front[1])
    body = ("M -125 -200 C -130 -250 -90 -265 -40 -262 C 20 -258 70 -262 100 -270 C 130 -300 160 -345 190 -362 "
            "C 205 -370 215 -365 222 -352 L 268 -300 C 274 -290 266 -278 252 -280 L 205 -300 C 185 -290 165 -255 150 -220 "
            "C 140 -180 120 -150 90 -148 L -90 -148 C -120 -150 -128 -170 -125 -200 Z")
    tl = 12 * math.sin(t * 5)
    g.append('<path d="M -124 -215 C -165 -210 -170 -150 %s %s" stroke="#1e1010" stroke-width="22" fill="none" stroke-linecap="round"></path>' % (f(-160 + tl), f(-90)))
    g.append('<path d="%s" fill="#ff2d55" opacity="0.4" filter="url(#glow)"></path>' % body)
    g.append('<path d="%s" fill="#5a3420" stroke="#ff4d6d" stroke-width="4" stroke-linejoin="round"></path>' % body)
    g.append('<path d="M -95 -235 C -40 -250 40 -248 95 -255" stroke="#9a6440" stroke-width="12" fill="none" opacity="0.8" stroke-linecap="round"></path>')
    g.append('<path d="M 108 -272 C 138 -305 168 -350 196 -368" stroke="#1e1010" stroke-width="20" fill="none" stroke-linecap="round"></path>')   # mane
    g.append('<path d="M 200 -360 l -2 -30 l 16 24 Z" fill="#5a3420" stroke="#ff4d6d" stroke-width="3"></path>')     # ear
    g.append('<circle cx="216" cy="-338" r="7" fill="#fff"></circle><circle cx="218" cy="-338" r="3.5" fill="#000"></circle>')
    g.append('<circle cx="258" cy="-292" r="3" fill="#1e1010"></circle>')
    g.append(hind[0]); g.append(front[0])
    # harness: collar + trace to the rear
    if run > 0.3:   # steam breath
        k = (t * 2) % 1
        g.append('<circle cx="%s" cy="%s" r="%s" fill="#cfd6ff" opacity="%s"></circle>' % (f(280 + 40 * k), f(-290 - 10 * k), f(8 + 14 * k), f(0.35 * (1 - k))))
    rot = -18 * rear
    inner = "".join(g)
    o = '<g transform="translate(%s %s) scale(%s %s) rotate(%s -60 0)">%s</g>' % (f(x), f(y), f(face * s), f(s), f(rot), inner)
    if dark > 0:
        o = '<g opacity="%s">%s</g>' % (f(1 - dark * 0.4), o)
    return o



# ================= Dracula props =================
GD = 1400   # ground


def stake(x, y, h=620, s=1.0, who=True, t=0.0, seed=0):
    """tall sharpened wooden stake with a bound prisoner near the top (no wounds)."""
    o = ['<path d="M %s %s L %s %s L %s %s L %s %s Z" fill="#4a2e18" stroke="#ff2d55" stroke-width="%s"></path>' % (
        f(x - 9 * s), f(y), f(x - 6 * s), f(y - h * s), f(x + 6 * s), f(y - h * s), f(x + 9 * s), f(y), f(2 * s))]
    o.append('<path d="M %s %s L %s %s L %s %s Z" fill="#6a4228"></path>' % (f(x - 6 * s), f(y - h * s), f(x), f(y - h * s - 40 * s), f(x + 6 * s), f(y - h * s)))
    if who:
        sw = 3 * math.sin(t * 1.2 + seed)
        P = stand(0, 0, 1 if seed % 2 else -1)
        P["head"] = (P["head"][0] + 14, P["head"][1] + 34); P["neck"] = (P["neck"][0] + 4, P["neck"][1] + 16)
        P["elbow"] = (-20, -270); P["hand"] = (-12, -220); P["elbow2"] = (24, -268); P["hand2"] = (10, -222)
        P["ankle"] = (6, -8); P["ankle2"] = (-6, -6); P["knee"] = (10, -100); P["knee2"] = (-4, -102)
        fc = 1 if seed % 2 else -1
        body = character(P, fc, "victim", "tired", t=t)
        o.append('<g transform="translate(%s %s) rotate(%s) scale(%s)">%s</g>' % (f(x), f(y - h * s * 0.42), f(sw), f(0.55 * s), body))
        for yy in (-250, -120):
            o.append('<path d="M %s %s L %s %s" stroke="#c8a060" stroke-width="%s"></path>' % (f(x - 22 * s), f(y - h * s * 0.42 + yy * 0.55 * s), f(x + 22 * s), f(y - h * s * 0.42 + yy * 0.55 * s), f(4 * s)))
    return "".join(o)


def stake_forest(t, y0=GD, rows=5, x0=-900, x1=2000, near_s=1.0, seed=3, dense=1.0):
    r = random.Random(seed); o = []
    for row in range(rows, 0, -1):
        k = row / rows                 # 1 = far
        s = near_s * (1.0 - 0.8 * k)
        yy = y0 - 420 * k
        step = int(140 * s / dense) + 18
        op = 1.0 - 0.7 * k
        g = []
        x = x0 + r.randint(0, step)
        while x < x1:
            g.append(stake(x, yy, r.randint(560, 700), s, True, t, r.randint(0, 99)))
            x += step + r.randint(-10, 20)
        o.append('<g opacity="%s">%s</g>' % (f(op), "".join(g)))
    return "".join(o)


def sky(t, red=0.0):
    o = ['<rect x="-6000" y="-6000" width="14000" height="14000" fill="url(#xSky)"></rect>']
    o.append('<circle cx="860" cy="260" r="110" fill="#ffdcc8" opacity="0.9" filter="url(#glow)"></circle>')
    if red:
        o.append('<rect x="-6000" y="-6000" width="14000" height="14000" fill="#ff2a1a" opacity="%s"></rect>' % f(0.18 * red))
    return "".join(o)


def land(y=GD, col="#1a1216"):
    return ('<path d="M -6000 %s L 8000 %s L 8000 6000 L -6000 6000 Z" fill="%s"></path>'
            '<path d="M -6000 %s L 8000 %s" stroke="#ff2d55" stroke-width="2" opacity="0.4"></path>') % (y, y, col, y, y)


def drac_hat(head, face=1, s=1.0):
    hx, hy = head
    return ('<path d="M %s %s L %s %s L %s %s L %s %s Z" fill="#a0102a" stroke="#ffcf6a" stroke-width="3"></path>'
            '<path d="M %s %s L %s %s" stroke="#ffcf6a" stroke-width="7"></path>'
            '<circle cx="%s" cy="%s" r="9" fill="#ff3a5a" stroke="#ffcf6a" stroke-width="3" filter="url(#glow)"></circle>'
            '<path d="M %s %s Q %s %s %s %s" stroke="#f0e6d8" stroke-width="7" fill="none" stroke-linecap="round"></path>') % (
        f(hx - 40 * s), f(hy - 22 * s), f(hx - 34 * s), f(hy - 72 * s), f(hx + 38 * s), f(hy - 68 * s), f(hx + 42 * s), f(hy - 22 * s),
        f(hx - 42 * s), f(hy - 26 * s), f(hx + 44 * s), f(hy - 26 * s),
        f(hx + 8 * face), f(hy - 48 * s),
        f(hx + 8 * face), f(hy - 56 * s), f(hx + 30 * face), f(hy - 110 * s), f(hx + 62 * face), f(hy - 104 * s))


def drac_hair(head, face=1):
    hx, hy = head
    return ('<path d="M %s %s Q %s %s %s %s L %s %s Q %s %s %s %s Z" fill="#0c0608" stroke="#5a1a2a" stroke-width="2"></path>') % (
        f(hx - 30 * face), f(hy - 40), f(hx - 70 * face), f(hy + 20), f(hx - 50 * face), f(hy + 95),
        f(hx - 10 * face), f(hy + 70), f(hx - 20 * face), f(hy + 10), f(hx - 30 * face), f(hy - 40))


def mustache(head, face=1):
    hx, hy = head
    return '<path d="M %s %s Q %s %s %s %s Q %s %s %s %s" stroke="#0c0608" stroke-width="9" fill="none" stroke-linecap="round"></path>' % (
        f(hx + 8 * face), f(hy + 20), f(hx + 24 * face), f(hy + 10), f(hx + 38 * face), f(hy + 16), f(hx + 44 * face), f(hy + 36), f(hx + 30 * face), f(hy + 50))


def cape(P, face=1, spread=0.0, t=0.0):
    n = P["neck"]; hp = P["hip"]
    w = 90 + 260 * spread
    fl = 10 * math.sin(t * 4)
    return '<path d="M %s %s Q %s %s %s %s L %s %s Q %s %s %s %s Z" fill="#2a0810" stroke="#ff2d55" stroke-width="3"></path>' % (
        f(n[0] - 30), f(n[1] + 5), f(n[0] - w * face), f(n[1] + 80 - 120 * spread), f(n[0] - (w * 0.8 + fl) * face), f(hp[1] + 190 - 150 * spread),
        f(n[0] + (w * 0.5) * face), f(hp[1] + 190 - 120 * spread), f(n[0] + w * 0.6 * face), f(n[1] + 60 - 100 * spread), f(n[0] + 30), f(n[1] + 5))


def dracula(P, face, t, expr="stern", spread=0.0, vampire=0.0):
    o = cape(P, face, spread, t) + drac_hair(P["head"], face)
    o += character(P, face, "official", expr, t=t)
    o += drac_hat(P["head"], face) + mustache(P["head"], face)
    hx, hy = P["head"]
    eye_op = 0.4 + 0.6 * vampire
    o += '<circle cx="%s" cy="%s" r="%s" fill="#ff1a2a" opacity="%s" filter="url(#glowBig)"></circle>' % (f(hx + 22 * face), f(hy - 8), f(6 + 4 * vampire), f(eye_op))
    if vampire > 0.3:
        o += '<path d="M %s %s l 4 16 l 4 -16 M %s %s l 4 16 l 4 -16" stroke="#fff" stroke-width="3" fill="#fff"></path>' % (
            f(hx + 26 * face), f(hy + 38), f(hx + 38 * face), f(hy + 38))
    return o


def turban(head, face=1, s=1.0, big=False):
    hx, hy = head
    k = 1.5 if big else 1.0
    o = '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#f0e8dc" stroke="#c8b8a0" stroke-width="3"></ellipse>' % (f(hx), f(hy - 40 * k), f(52 * k), f(38 * k))
    o += '<path d="M %s %s Q %s %s %s %s" stroke="#c8b8a0" stroke-width="3" fill="none"></path>' % (f(hx - 46 * k), f(hy - 40 * k), f(hx), f(hy - 20 * k), f(hx + 46 * k), f(hy - 48 * k))
    o += '<path d="M %s %s L %s %s" stroke="#c01830" stroke-width="%s" stroke-linecap="round"></path>' % (f(hx), f(hy - 70 * k), f(hx), f(hy - 95 * k), f(12 * k))
    if big:
        o += '<path d="M %s %s q 20 -60 50 -70" stroke="#f0e8dc" stroke-width="6" fill="none"></path><circle cx="%s" cy="%s" r="9" fill="#2aff8a" filter="url(#glow)"></circle>' % (f(hx + 10), f(hy - 110), f(hx), f(hy - 60))
    return o


def spear(hand, ang, L=320):
    x, y = hand; dx, dy = math.sin(math.radians(ang)), -math.cos(math.radians(ang))
    return ('<path d="M %s %s L %s %s" stroke="#6a4a2a" stroke-width="7"></path>'
            '<path d="M %s %s l %s %s l %s %s Z" fill="#c8c8d0"></path>') % (
        f(x - dx * 90), f(y - dy * 90), f(x + dx * L), f(y + dy * L), f(x + dx * L - 8 * dy), f(y + dy * L + 8 * dx), f(dx * 40 + 8 * dy), f(dy * 40 - 8 * dx), f(-16 * dy), f(16 * dx))


def crescent_flag(x, y, t, s=1.0, col="#c01830"):
    w = 6 * math.sin(t * 5 + x * 0.01)
    return ('<path d="M %s %s L %s %s" stroke="#5a3a20" stroke-width="%s"></path>'
            '<path d="M %s %s Q %s %s %s %s L %s %s Q %s %s %s %s Z" fill="%s"></path>'
            '<circle cx="%s" cy="%s" r="%s" fill="#fff"></circle><circle cx="%s" cy="%s" r="%s" fill="%s"></circle>') % (
        f(x), f(y), f(x), f(y - 360 * s), f(6 * s),
        f(x), f(y - 360 * s), f(x + 60 * s), f(y - 360 * s + w), f(x + 130 * s), f(y - 350 * s), f(x + 130 * s), f(y - 260 * s), f(x + 60 * s), f(y - 270 * s + w), f(x), f(y - 270 * s), col,
        f(x + 62 * s), f(y - 312 * s), f(22 * s), f(x + 70 * s), f(y - 312 * s), f(18 * s), col)


def turk(x, y, t, face=1, s=1.0, walk=True, expr="stern", fear=0.0, sp=4.0, spear_on=True):
    P = walk_pose(x, y, face, t, sp=sp, guard=False) if walk else stand(x, y, face)
    if fear:
        P["elbow"] = (x + 10 * face, y - 300); P["hand"] = (x + 30 * face, y - 380 + 40 * math.sin(t * 20) * 0)
        P = shift_pose(P, 4 * math.sin(t * 30) * fear, 0)
    else:
        P["elbow"] = (x + 20 * face, y - 270); P["hand"] = (x + 40 * face, y - 250)
    o = character(P, face, "guard", expr, t=t) + turban(P["head"], face)
    if spear_on:
        o += spear(P["hand"], 10 * face if not fear else 60 * face)
    if s != 1.0:
        o = '<g transform="translate(%s %s) scale(%s) translate(%s %s)">%s</g>' % (f(x), f(y), f(s), f(-x), f(-y), o)
    return o


def army(t, y, x0, x1, rows=4, face=1, march=True, fear=0.0, seed=5, s0=1.0, vx=60.0, back=False):
    r = random.Random(seed); o = []
    for row in range(rows, 0, -1):
        k = (row - 1) / max(1, rows)
        s = s0 * (1 - 0.55 * k); yy = y - 300 * k
        step = int(150 * s); off = (t * vx * face) % step if march else 0
        op = 1 - 0.55 * k
        g = []
        x = x0 - step + off
        i = 0
        while x < x1:
            g.append(turk(x + r.randint(-15, 15), yy, t + i * 0.37, face, s, walk=march, fear=fear, sp=4.0 if not back else 8.0))
            if i % 5 == 2:
                g.append(crescent_flag(x + 40, yy - 200 * s, t, s))
            x += step; i += 1
        o.append('<g opacity="%s">%s</g>' % (f(op), "".join(g)))
    return "".join(o)


def table(x, y, t):
    o = '<rect x="%s" y="%s" width="300" height="24" fill="#5a3a20" stroke="#ff2d55" stroke-width="3"></rect>' % (x - 150, y - 170)
    o += '<rect x="%s" y="%s" width="16" height="150" fill="#3a2414"></rect><rect x="%s" y="%s" width="16" height="150" fill="#3a2414"></rect>' % (x - 130, y - 150, x + 114, y - 150)
    o += '<ellipse cx="%s" cy="%s" rx="60" ry="14" fill="#d8d0c0"></ellipse><ellipse cx="%s" cy="%s" rx="36" ry="20" fill="#b8602a"></ellipse>' % (x + 30, y - 176, x + 30, y - 190)
    o += '<path d="M %s %s l 0 -50 l 24 0 l 0 50 Z" fill="#ffcf6a" stroke="#a07020" stroke-width="3"></path>' % (x - 80, y - 172)
    o += '<path d="M %s %s l 10 -60 l 10 60 Z" fill="#fff8d0" opacity="0.9"></path><circle cx="%s" cy="%s" r="14" fill="#ffcf6a" filter="url(#glowBig)" opacity="0.8"></circle>' % (x + 100, y - 172, x + 110, y - 240)
    return o


def castle(x, y, s=1.0):
    o = '<path d="M %s %s L %s %s L %s %s Z" fill="#140c12"></path>' % (f(x - 700 * s), f(y), f(x), f(y - 500 * s), f(x + 700 * s), f(y))
    for i, (dx, h) in enumerate(((-140, 260), (-40, 360), (80, 300), (170, 220))):
        bx = x + dx * s; top = y - 500 * s - h * s
        o += '<rect x="%s" y="%s" width="%s" height="%s" fill="#1e1420" stroke="#ff2d55" stroke-width="2"></rect>' % (f(bx - 35 * s), f(top), f(70 * s), f(h * s + 20))
        o += '<path d="M %s %s L %s %s L %s %s Z" fill="#2a1828" stroke="#ff2d55" stroke-width="2"></path>' % (f(bx - 45 * s), f(top), f(bx), f(top - 90 * s), f(bx + 45 * s), f(top))
        o += '<rect x="%s" y="%s" width="%s" height="%s" fill="#ffb35a"></rect>' % (f(bx - 8 * s), f(top + 60 * s), f(16 * s), f(28 * s))
    return o


def bats(t, cx, cy, n=12, spread=1.0, t0=0.0):
    o = []
    for i in range(n):
        k = clamp((t - t0) * 0.8 + 0.2)
        a = i * 2.4; rr = 80 + 500 * k * spread * (0.5 + (i % 4) / 4)
        x = cx + math.cos(a + t) * rr; y = cy - 100 * k + math.sin(a * 1.3 + t) * rr * 0.6
        fl = math.sin(t * 20 + i) * 14
        o.append('<path d="M %s %s q 14 %s 28 0 q 6 -10 12 0 q 14 %s 28 0 q -20 20 -34 8 q -14 12 -34 -8 Z" fill="#0a0408" stroke="#ff2d55" stroke-width="1.5"></path>' % (
            f(x - 34), f(y), f(-12 - fl), f(-12 - fl)))
    return "".join(o)


def dracula_feast(t, eat=0.0):
    o = sky(t, 0.6) + land()
    o += stake_forest(t, GD + 60, rows=4, near_s=1.0, seed=11)
    o += table(560, GD + 120, t)
    P = stand(420, GD + 120, 1)
    # seated: lower hips
    P = shift_pose(P, 0, 60)
    P["knee"] = (480, GD - 10); P["ankle"] = (470, GD + 110); P["knee2"] = (470, GD - 5); P["ankle2"] = (455, GD + 110)
    bite = 0.5 + 0.5 * math.sin(t * 5) if eat else 0.0
    P["elbow"] = (480, GD - 160); P["hand"] = (lerp(540, P["head"][0] + 40, bite), lerp(GD - 80, P["head"][1] + 30, bite))
    P["elbow2"] = (470, GD - 150); P["hand2"] = (560, GD - 60)
    o += '<rect x="360" y="%s" width="120" height="16" fill="#3a2414"></rect><rect x="365" y="%s" width="12" height="100" fill="#3a2414"></rect>' % (GD + 0, GD + 10)
    o += dracula(P, 1, t, "stern")
    # chicken leg
    hx, hy = P["hand"]
    o += '<ellipse cx="%s" cy="%s" rx="22" ry="14" fill="#b8602a"></ellipse><path d="M %s %s l 18 -14" stroke="#f0e6d8" stroke-width="7" stroke-linecap="round"></path>' % (f(hx + 14), f(hy - 8), f(hx - 4), f(hy + 2))
    o += stake(180, GD + 200, 900, 1.2, True, t, 7) + stake(900, GD + 220, 950, 1.25, True, t, 8)
    for i in range(3):
        ph = (t * 0.2 + i / 3) % 1
        o += crow(-100 + 1300 * ph, 520 + 60 * math.sin(ph * 8 + i), 1.3, t * 12 + i)
    return o, P


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    w, P = dracula_feast(t, eat=1.0 if t > T["dieser"] else 0.0)
    k = ease(clamp((t - T["dieser"] + 0.3) / 1.6))
    cx = lerp(560, P["head"][0] + 80, k); cy = lerp(GD - 280, P["head"][1] + 120, k); z = lerp(1.05, 1.9, k)
    z *= 1 + 0.05 * (t / 2.5) * (1 - k)
    return w, (cx, cy, z), ''


def shot_portrait(t, t0, t1):
    if t < T["walachei"] - 0.1:
        w = sky(t, 0.3) + land()
        P = stand(540, GD, 1)
        P["elbow"] = (580, GD - 270); P["hand"] = (600, GD - 200)
        w += dracula(P, 1, t, "stern")
        u = (t - t0) / (T["walachei"] - t0)
        return w, (P["head"][0] + 20, P["head"][1] + 160, lerp(2.2, 1.9, u)), ''
    w = sky(t) + castle(540, GD + 100, 1.0) + land(GD + 100)
    w += horse(420, GD + 80, 1, t, 0.0, 0.0, 0.7)
    P = stand(0, 0, 1)
    w += '<g transform="translate(400 %s) scale(0.55)">%s</g>' % (GD - 150, dracula(shift_pose(P, 0, 0), 1, t))
    u = (t - T["walachei"]) / (t1 - T["walachei"])
    return w, (540, GD - 400, lerp(0.9, 1.05, u)), ''


def shot_army(t, t0, t1):
    tz = T["zehnmal"]
    w = sky(t) + land()
    if t < tz - 0.1:
        w += army(t, GD, -300, 1500, rows=4, face=1, seed=5)
        u = (t - t0) / (tz - t0)
        return w, (540, GD - 330, lerp(1.2, 1.0, u)), ''
    # few Wallachians (left) vs endless Turks (right)
    u = ease(clamp((t - tz) / 1.4))
    for i in range(5):
        x = 80 + i * 60
        P = stand(x, GD, 1); P["elbow"] = (x + 20, GD - 270); P["hand"] = (x + 30, GD - 240)
        w += character(P, 1, "victim", "fear", t=t) + spear(P["hand"], 20)
    w += army(t, GD, 600, 4000, rows=7, face=-1, march=True, seed=9, s0=1.0, vx=30)
    return w, (lerp(500, 1400, u), lerp(GD - 330, GD - 700, u), lerp(1.1, 0.35, u)), ''


def shot_forest(t, t0, t1):
    w = sky(t, 0.4) + land()
    w += stake_forest(t, GD - 20, rows=6, x0=400, x1=4000, near_s=1.2, seed=21)
    stop = clamp((t - t0) / (T["wald"] - t0 + 0.3))
    ax = lerp(-300, 80, stop)
    w += army(t, GD + 120, -1500, ax + 300, rows=3, face=1, march=stop < 1, seed=3, s0=1.1)
    k = ease(clamp((t - T["einen"] + 0.2) / 1.4))
    return w, (lerp(350, 900, k), lerp(GD - 320, GD - 600, k), lerp(1.05, 0.55, k)), ''


def shot_prisoners(t, t0, t1):
    tk = T["kilometer"]
    w = sky(t, 0.5) + land()
    k = ease(clamp((t - tk + 0.2) / 1.6))
    w += stake_forest(t, GD - 200, rows=9, x0=-4000, x1=6000, near_s=0.8, seed=31, dense=1.6)
    for i, x in enumerate((260, 540, 820)):
        w += stake(x, GD + 40, 800, 1.5, True, t, 40 + i)
    for i in range(4):
        ph = (t * 0.25 + i / 4) % 1
        w += crow(100 + 900 * ph, 300 + 50 * math.sin(ph * 7 + i), 1.4, t * 12 + i)
    w += crow(545, GD + 40 - 800 * 1.5 - 60, 1.3, t * 3)
    return w, (540, lerp(GD - 500, GD - 700, k), lerp(1.25, 0.28, k)), ''


def shot_fear(t, t0, t1):
    tp, ts = T["pferde"], T["sultan"]
    w = sky(t, 0.4) + land()
    w += stake_forest(t, GD - 200, rows=5, x0=500, x1=3000, near_s=0.9, seed=21)
    if t < tp - 0.1:
        for i, x in enumerate((220, 420, 620)):
            P = stand(x, GD, 1); P = shift_pose(P, 5 * math.sin(t * 40 + i), 0)
            P["elbow"] = (x + 30, GD - 260); P["hand"] = (x + 10 + 40 * clamp((t - t0) * 2), GD - 180)
            w += character(P, 1, "guard", "scream", t=t) + turban(P["head"], 1)
            # dropped spear falling
            a = lerp(10, 80, clamp((t - t0 - 0.2) * 2))
            w += spear((x + 60, GD - 200 + 150 * clamp((t - t0 - 0.2) * 2)), a)
        return w, (450, GD - 380, 1.35), ''
    if t < ts - 0.1:
        rear = clamp((t - tp) / 0.4)
        w += horse(420, GD, 1, t, 0.0, rear * (0.8 + 0.2 * math.sin(t * 8)), 1.0)
        P = stand(0, 0, 1)
        w += '<g transform="translate(%s %s) rotate(%s 0 0) scale(0.8)">%s</g>' % (f(380), f(GD - 250), f(-14 * rear), character(shift_pose(P, 0, 0), 1, "guard", "scream", t=t) + turban(P["head"], 1))
        return w, (480, GD - 380, 1.3), ''
    # sultan turns back
    u = clamp((t - ts) / (t1 - ts))
    face = 1 if u < 0.25 else -1
    x = 540 - 300 * clamp((u - 0.25) / 0.75)
    w += army(t, GD + 80, -1200, 2000, rows=3, face=-1, march=u > 0.3, seed=4, s0=0.8, vx=120, back=True)
    w += horse(x, GD + 160, face, t, 0.7 if u > 0.25 else 0.0, 0.0, 1.0)
    P = stand(0, 0, face)
    w += '<g transform="translate(%s %s) scale(0.85)">%s</g>' % (f(x - 40 * face), f(GD - 100), character(P, face, "judge", "fear", t=t) + turban(P["head"], face, big=True))
    return w, (lerp(560, 420, u), GD - 330, 1.15), ''


def shot_win(t, t0, t1):
    w = sky(t, 0.8) + castle(540, GD + 150, 1.2) + land(GD + 150)
    w += stake_forest(t, GD + 150, rows=3, near_s=0.7, seed=51)
    P = stand(540, GD - 450, 1)
    up = ease(clamp((t - t0) / 0.6))
    P["elbow"] = (580, GD - 450 - 330); P["hand"] = (610, GD - 450 - 400 - 40 * up)
    w += dracula(P, 1, t, "stern", spread=0.3)
    w += '<path d="M %s %s L %s %s" stroke="#d8d8e0" stroke-width="10" filter="url(#glow)"></path>' % (f(P["hand"][0]), f(P["hand"][1]), f(P["hand"][0] + 40), f(P["hand"][1] - 240))
    u = (t - t0) / (t1 - t0)
    return w, (570, GD - 650, lerp(1.4, 1.7, u)), ''


def shot_vampire(t, t0, t1):
    w = '<rect x="-6000" y="-6000" width="14000" height="14000" fill="#06030a"></rect>'
    w += '<circle cx="540" cy="700" r="300" fill="#ffdcc8" opacity="0.55" filter="url(#glowBig)"></circle>'
    tv = T["vampir"]
    v = ease(clamp((t - tv + 0.4) / 0.8))
    P = stand(540, 1400, 1)
    P["elbow"] = (lerp(560, 700, v), lerp(1130, 1000, v)); P["hand"] = (lerp(580, 820, v), lerp(1200, 940, v))
    P["elbow2"] = (lerp(526, 380, v), lerp(1130, 1000, v)); P["hand2"] = (lerp(532, 260, v), lerp(1195, 940, v))
    w += dracula(P, 1, t, "scream" if v > 0.5 else "stern", spread=v, vampire=v)
    if t > tv - 0.4:
        w += bats(t, 540, 900, 16, 1.0, tv - 0.4)
    u = (t - t0) / (t1 - t0)
    return w, (540, lerp(1000, 1050, u), lerp(1.55, 1.0, v)), ''


def big_num(n, x, y, t, t0):
    if t < t0:
        return ''
    k = back_out(clamp((t - t0) / 0.3))
    return '<text x="%s" y="%s" text-anchor="middle" font-family="Anton" font-size="%s" fill="#fff" stroke="#ff2a3d" stroke-width="10" paint-order="stroke" filter="url(#glowBig)">%s</text>' % (
        x, y, f(260 * k), n)


def shot_choice(t, t0, t1):
    # split screen: 1 = fight on (left), 2 = turn around (right)
    w = sky(t, 0.5) + land()
    w += stake_forest(t, GD - 250, rows=4, x0=-600, x1=1800, near_s=0.7, seed=61)
    e, z2 = T["eins"], T["zwei"]
    # left: soldier charging right toward the stakes
    P = walk_pose(250 + 30 * math.sin(t), GD, 1, t, sp=9, hunch=0.3, guard=False)
    P["elbow"] = (300, GD - 300); P["hand"] = (340, GD - 330)
    w += character(P, 1, "guard", "scream", t=t) + turban(P["head"], 1) + spear(P["hand"], 70)
    # right: rider fleeing right
    w += horse(790, GD, 1, t, 0.9, 0.0, 0.8)
    Q = stand(0, 0, -1)
    w += '<g transform="translate(%s %s) scale(0.7)">%s</g>' % (f(770), f(GD - 190), character(Q, -1, "guard", "fear", t=t) + turban(Q["head"], -1))
    w += '<path d="M 540 -2000 L 540 4000" stroke="#ff2a3d" stroke-width="8" filter="url(#glow)"></path>'
    over = big_num("1", 270, 700, t, e - 0.05) + big_num("2", 810, 700, t, z2 - 0.05)
    hl = 0
    if e - 0.05 < t < z2 - 0.05:
        over += '<rect x="0" y="0" width="540" height="1920" fill="#ff2a3d" opacity="0.08"></rect>'
    elif t >= z2 - 0.05 and t < T["schreib"] - 0.1:
        over += '<rect x="540" y="0" width="540" height="1920" fill="#ff2a3d" opacity="0.08"></rect>'
    return w, (540, GD - 330, 1.0), over


SHOTS = [
    (0.0, shot_hook), (T["das"] - 0.05, shot_portrait), (T["ein"] - 0.05, shot_army), (T["doch"] - 0.05, shot_forest),
    (T["auf"] - 0.05, shot_prisoners), (T["die"] - 0.05, shot_fear), (T["dracula2"] - 0.05, shot_win),
    (T["und_sein"] - 0.05, shot_vampire), (T["und_du"] - 0.05, shot_choice),
]
