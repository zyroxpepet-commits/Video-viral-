

# ================= Käfige von Münster props =================
GT = 2400          # ground under the tower
TX = 540           # tower axis
CAGE_Y = 700       # where the cages hang (top of cage)
CAGE_X = (360, 540, 720)
GM = 1300          # market ground


def gable_house(x, y, w, h, seed=0, lit=(1,)):
    """Münster style stepped gable house (Prinzipalmarkt)."""
    r = random.Random(seed)
    o = ['<path d="M %s %s L %s %s L %s %s L %s %s Z" fill="#241620" stroke="#5a1a2a" stroke-width="2"></path>' % (x, y, x, y - h, x + w, y - h, x + w, y)]
    steps = 4
    pts = []
    for i in range(steps + 1):
        sx_ = x + i * (w / 2) / steps; sy_ = y - h - i * 50
        pts += ["%s %s" % (f(sx_), f(sy_ + 50 if i else sy_)), "%s %s" % (f(sx_), f(sy_))] if i else ["%s %s" % (f(sx_), f(sy_))]
    o.append('<path d="M %s %s ' % (x, y - h) + ' '.join('L %s %s' % (f(x + i * w / 2 / steps), f(y - h - (i) * 50)) + ' L %s %s' % (f(x + (i + 1) * w / 2 / steps), f(y - h - i * 50)) for i in range(steps))
             + ' L %s %s ' % (f(x + w / 2), f(y - h - steps * 50))
             + ' '.join('L %s %s L %s %s' % (f(x + w - (steps - 1 - i) * w / 2 / steps - w / 2 / steps), f(y - h - (steps - 1 - i) * 50 - 50), f(x + w - (steps - 1 - i) * w / 2 / steps - w / 2 / steps), f(y - h - (steps - 1 - i) * 50)) for i in range(steps))
             + ' L %s %s Z" fill="#1c1018" stroke="#ff2d55" stroke-width="2.5"></path>' % (x + w, y - h))
    for j in range(3):
        for i in range(3):
            wx = x + 18 + i * (w - 36) / 3 + 6; wy = y - h + 30 + j * (h - 120) / 3
            on = (i + j + seed) % 4 in lit
            o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="%s" opacity="0.9"></rect>' % (f(wx), f(wy), f((w - 36) / 3 - 14), f((h - 120) / 3 - 20), "#ffb35a" if on else "#120a10"))
    # arcade at the bottom
    for i in range(2):
        ax = x + 12 + i * (w - 24) / 2
        o.append('<path d="M %s %s L %s %s Q %s %s %s %s L %s %s Z" fill="#0a0608"></path>' % (
            f(ax), f(y), f(ax), f(y - 70), f(ax + (w - 24) / 4), f(y - 110), f(ax + (w - 24) / 2 - 8), f(y - 70), f(ax + (w - 24) / 2 - 8), f(y)))
    return "".join(o)


def lamberti(t, x=TX, y=GT, modern=False):
    """tall gothic church tower with openwork spire, clock."""
    o = ['<g>']
    o.append('<path d="M %s %s L %s %s L %s %s L %s %s Z" fill="#1d1420" stroke="#5a1a2a" stroke-width="3"></path>' % (x - 150, y, x - 130, 520, x + 130, 520, x + 150, y))
    for yy in range(600, y, 140):
        o.append('<path d="M %s %s L %s %s" stroke="#2e2030" stroke-width="4"></path>' % (x - 140, yy, x + 140, yy))
    for yy in (900, 1250, 1650):
        o.append('<path d="M %s %s L %s %s Q %s %s %s %s L %s %s Z" fill="#0c080e" stroke="#ff2d55" stroke-width="2"></path>' % (
            x - 40, yy + 200, x - 40, yy, x, yy - 70, x + 40, yy, x + 40, yy + 200))
    # clock
    o.append('<circle cx="%s" cy="620" r="52" fill="#0c0608" stroke="#ffb35a" stroke-width="5"></circle>' % x)
    a = t * 0.2
    o.append('<path d="M %s 620 L %s %s M %s 620 L %s %s" stroke="#ffb35a" stroke-width="5" stroke-linecap="round"></path>' % (
        x, f(x + 30 * math.sin(a)), f(620 - 30 * math.cos(a)), x, f(x + 40 * math.sin(a * 12)), f(620 - 40 * math.cos(a * 12))))
    # gallery + openwork spire
    o.append('<rect x="%s" y="500" width="320" height="26" fill="#2a1c2a" stroke="#ff2d55" stroke-width="2.5"></rect>' % (x - 160))
    o.append('<path d="M %s 500 L %s -650 L %s 500 Z" fill="#160e18" stroke="#ff2d55" stroke-width="3.5" filter="url(#glow)"></path>' % (x - 120, x, x + 120))
    for i in range(1, 9):
        yy = 500 - i * 128; hw = 120 * (1 - i * 128 / 1150)
        o.append('<path d="M %s %s L %s %s" stroke="#ff2d55" stroke-width="2" opacity="0.7"></path>' % (f(x - hw), yy, f(x + hw), yy))
        o.append('<path d="M %s %s Q %s %s %s %s" stroke="#5a1a2a" stroke-width="2" fill="none"></path>' % (f(x - hw * 0.6), yy + 100, x, yy + 20, f(x + hw * 0.6), yy + 100))
    o.append('<path d="M %s -650 L %s -720 M %s -700 L %s -700" stroke="#ff2d55" stroke-width="6" filter="url(#glow)"></path>' % (x, x, x - 18, x + 18))
    o.append('</g>')
    return "".join(o)


def cage(cx, top, t, who=None, s=1.0, sway=1.0, empty=False, alive=False, rope_to=None):
    """iron cage hanging from a chain. who: 'alive' gripping bars / 'dead' slumped / None."""
    a = 3.0 * math.sin(t * 1.3 + cx * 0.01) * sway
    o = []
    if rope_to is not None:
        o.append('<path d="M %s %s L %s %s" stroke="#8a7a6a" stroke-width="%s"></path>' % (f(cx), f(top - 10 * s), f(cx), f(rope_to), f(5 * s)))
    else:
        o.append(chain_links((cx, top - 90 * s), (cx, top), 6, 2, 0.6 * s))
    o.append('<g transform="rotate(%s %s %s)">' % (f(a), f(cx), f(top - 90 * s)))
    w, h = 70 * s, 260 * s
    # inside
    if not empty:
        P = stand(0, 0, 1)
        if who == "alive":
            P["elbow"] = (40, -300); P["hand"] = (60, -380); P["elbow2"] = (-30, -300); P["hand2"] = (-58, -380)
            expr = "scream"
        else:
            P = shift_pose(P, 0, 0)
            P["head"] = (P["head"][0] + 20, P["head"][1] + 40); P["neck"] = (P["neck"][0] + 8, P["neck"][1] + 20)
            P["knee"] = (30, -110); P["knee2"] = (24, -100)
            expr = "tired"
        sc = 0.5 * s
        o.append('<g transform="translate(%s %s) scale(%s)">%s</g>' % (f(cx), f(top + h - 12 * s), f(sc), character(P, 1, "victim", expr, t=t)))
    # bars
    o.append('<path d="M %s %s Q %s %s %s %s" fill="none" stroke="#6a6a74" stroke-width="%s"></path>' % (
        f(cx - w), f(top + 40 * s), f(cx), f(top - 40 * s), f(cx + w), f(top + 40 * s), f(7 * s)))
    for i in range(7):
        bx = cx - w + i * 2 * w / 6
        o.append('<path d="M %s %s L %s %s" stroke="#7a7a86" stroke-width="%s" stroke-linecap="round"></path>' % (
            f(bx), f(top + 40 * s - (1 - ((i - 3) / 3) ** 2) * 30 * s), f(bx), f(top + h), f(5 * s)))
    for yy in (top + 40 * s, top + h * 0.55, top + h):
        o.append('<path d="M %s %s L %s %s" stroke="#5a5a64" stroke-width="%s"></path>' % (f(cx - w - 4 * s), f(yy), f(cx + w + 4 * s), f(yy), f(8 * s)))
    o.append('<path d="M %s %s Q %s %s %s %s" stroke="#ff2d55" stroke-width="%s" fill="none" opacity="0.5" filter="url(#glow)"></path>' % (
        f(cx - w), f(top + h), f(cx), f(top + h + 30 * s), f(cx + w), f(top + h), f(3 * s)))
    o.append('</g>')
    return "".join(o)


def city_bg(t, y=GT, modern=False):
    o = ['<rect x="-4000" y="-3000" width="12000" height="8000" fill="url(#xSky)"></rect>']
    o.append('<circle cx="900" cy="-200" r="70" fill="#f2e6e6" opacity="0.85"></circle>')
    xs = [-700, -470, -240, 760, 990, 1220]
    for i, x in enumerate(xs):
        o.append(gable_house(x, y, 220, 420 + 40 * (i % 2), seed=i))
    o.append('<rect x="-4000" y="%s" width="12000" height="3000" fill="#1a1418"></rect>' % y)
    if modern:
        for i, x in enumerate((-300, 300, 800, 1400)):
            o.append('<rect x="%s" y="%s" width="10" height="300" fill="#3a3a44"></rect><ellipse cx="%s" cy="%s" rx="40" ry="16" fill="#fff4d0" opacity="0.9" filter="url(#glow)"></ellipse>' % (x, y - 300, x + 5, y - 300))
    return "".join(o)


def tower_world(t, who="dead", modern=False, sway=1.0, crows=0, hook_alive=False):
    o = [city_bg(t, GT, modern), lamberti(t)]
    for i, cx in enumerate(CAGE_X):
        w_ = "alive" if (hook_alive and i == 1) else ("dead" if who == "dead" else None)
        o.append(cage(cx, CAGE_Y, t + i, w_, 0.8, sway, empty=(who is None) or modern))
    for i in range(crows):
        ph = (t * 0.25 + i / max(1, crows)) % 1.0
        x = -200 + 1400 * ph; y = CAGE_Y - 200 + 120 * math.sin(ph * 9 + i)
        o.append(crow(x, y, 1.4, t * 12 + i))
    return "".join(o)


def market(t, glow_k=0.0):
    o = [city_bg(t, GM)]
    # scaffold stage
    o.append('<rect x="300" y="%s" width="480" height="40" fill="#5a3a20" stroke="#ff2d55" stroke-width="3"></rect>' % (GM - 200))
    for x in (320, 540, 740):
        o.append('<rect x="%s" y="%s" width="24" height="200" fill="#3a2414"></rect>' % (x, GM - 200))
    o.append('<rect x="430" y="%s" width="24" height="440" fill="#4a2e18"></rect>' % (GM - 640))   # post
    # brazier with coals
    o.append('<path d="M 640 %s L 720 %s L 700 %s L 660 %s Z" fill="#2a2228" stroke="#ff2d55" stroke-width="2"></path>' % (GM - 300, GM - 300, GM - 220, GM - 220))
    o.append('<ellipse cx="680" cy="%s" rx="42" ry="12" fill="#ff5a1a" filter="url(#glow)"></ellipse>' % (GM - 300))
    o.append(flames(680, GM - 300, 40, 50 + 10 * math.sin(t * 7), t, 3))
    return "".join(o)


def tongs(hx, hy, tx, ty, t, hot=1.0):
    o = '<path d="M %s %s L %s %s" stroke="#4a4a54" stroke-width="10" stroke-linecap="round"></path>' % (f(hx), f(hy), f(tx), f(ty))
    o += '<path d="M %s %s L %s %s" stroke="#4a4a54" stroke-width="10" stroke-linecap="round"></path>' % (f(hx), f(hy + 10), f(tx + 4), f(ty + 18))
    o += '<circle cx="%s" cy="%s" r="16" fill="#ff7a2a" opacity="%s" filter="url(#glowBig)"></circle>' % (f(tx), f(ty + 8), f(0.9 * hot))
    o += '<path d="M %s %s L %s %s" stroke="#ffcf6a" stroke-width="8" stroke-linecap="round" opacity="%s"></path>' % (f(tx - 14), f(ty), f(tx + 4), f(ty + 18), f(hot))
    return o


def mitre(head, face=1):
    hx, hy = head
    return ('<path d="M %s %s L %s %s L %s %s L %s %s Z" fill="#e8e0d0" stroke="#c09030" stroke-width="3"></path>'
            '<path d="M %s %s L %s %s" stroke="#c09030" stroke-width="6"></path>') % (
        f(hx - 34), f(hy - 30), f(hx - 20), f(hy - 120), f(hx + 20), f(hy - 120), f(hx + 34), f(hy - 30), f(hx), f(hy - 30), f(hx), f(hy - 118))


def cta(t, t0):
    return pop_text("FOLGE FÜR NR. 24", 540, 1500, 64, t, t0, "#ffb21a", glow=True)


# --------------------------- shots ---------------------------
def hook_view(t, zoom_out=True, title=True):
    w = tower_world(t, "dead", hook_alive=True, crows=3, sway=1.6)
    k = ease(clamp((t - T["kirchturm"] + 0.25) / 0.9)) if zoom_out else 0.0
    z = lerp(3.4, 0.5, k)
    cx = lerp(CAGE_X[1] + 10, TX, k); cy = lerp(CAGE_Y + 150, 1050, k)
    over = ''
    if title:
        over += pop_text("EINGESPERRT IM EISENKÄFIG…", 540, 1650, 84, t, -1, "#fff", glow=True, dur=T["kirchturm"] - 0.15 + 1)
        over += pop_text("AM KIRCHTURM!", 540, 1650, 120, t, T["kirchturm"] - 0.1, "#ff2a3d", glow=True)
    sh = 4 * math.sin(t * 37) * (1 - k)
    return w, (cx + sh, cy, z), over


def shot_hook(t, t0, t1):
    return hook_view(t)


def shot_rebel(t, t0, t1):
    w = city_bg(t, GM)
    w += church_tower(540, GM - 60, 1.0)
    V = stand(420, GM + 40, 1)
    V = shift_pose(V, 3 * math.sin(t * 12), 0)
    V["elbow"] = (470, GM - 300); V["hand"] = (510, GM - 380)          # fist raised
    w += character(V, 1, "victim", "scream", t=t)
    w += label(V["head"][0], V["head"][1] - 110, "DU", t, t0 + 0.2, "#ff2a3d")
    if t > T["bischof"] - 0.3:
        B = stand(780, GM + 40, -1)
        B["elbow"] = (730, GM - 320); B["hand"] = (660, GM - 360)
        w += character(B, -1, "judge", "stern", t=t) + mitre(B["head"], -1)
        w += label(B["head"][0], B["head"][1] - 150, "BISCHOF", t, T["bischof"] - 0.2)
    over = '<text x="1000" y="1520" text-anchor="end" font-family="Anton" font-size="44" fill="#ffb21a" opacity="0.9">MÜNSTER · 1536</text>'
    over += pop_text("GEGEN DEN BISCHOF", 540, 1650, 100, t, T["bischof"] - 0.1, "#fff", glow=True)
    u = (t - t0) / (t1 - t0)
    return w, (600, GM - 330, lerp(1.0, 1.2, u)), over


def shot_market(t, t0, t1):
    w = market(t)
    V = stand(470, GM - 160, 1)
    V = shift_pose(V, 7 * math.sin(t * 20), 0)
    V["elbow"] = (440, GM - 470); V["hand"] = (450, GM - 560); V["elbow2"] = (450, GM - 460); V["hand2"] = (446, GM - 560)
    w += character(V, 1, "victim", "scream" if int(t * 4) % 2 else "pain", t=t)
    w += '<rect x="420" y="%s" width="50" height="16" fill="#8a6a3a"></rect>' % (GM - 570)
    E = stand(720, GM - 160, -1)
    reach = 0.5 + 0.5 * math.sin(t * 3.2)
    hx, hy = lerp(690, 600, reach), GM - 400
    E["elbow"] = (700, GM - 450); E["hand"] = (hx, hy)
    w += character(E, -1, "exec", "stern", t=t)
    tx, ty = hx - 110, hy - 10
    w += tongs(hx, hy, tx, ty, t)
    if reach > 0.95:
        w += impact_star(V["elbow"][0] + 20, V["elbow"][1] + 30, (reach - 0.95) / 0.05 * 0.6, 40)
    w += crowd_bank(t, [-60, 120, 860, 1040], GM + 260, 1.1, torches=True, point=True, shout=True, seed=31)
    over = pop_text("GLÜHENDE ZANGEN", 540, 1650, 110, t, T["zangen"] - 0.1, "#ff7a2a", glow=True, dur=T["ganze"] - T["zangen"] - 0.1)
    over += pop_text("DIE GANZE STADT SIEHT ZU", 540, 1650, 86, t, T["ganze"] - 0.1, "#fff", glow=True)
    u = (t - t0) / (t1 - t0)
    return w, (560, GM - 380, lerp(1.25, 1.05, u)), over


def shot_hoist(t, t0, t1):
    th = T["ziehen"] - 0.2
    k = ease(clamp((t - th) / (t1 - th - 0.2)))
    w = city_bg(t, GT) + lamberti(t)
    w += cage(CAGE_X[0], CAGE_Y, t, "dead", 0.8)
    w += cage(CAGE_X[2], CAGE_Y, t + 2, "dead", 0.8)
    top = lerp(GT - 220, CAGE_Y, k)
    w += cage(CAGE_X[1], top, t, "dead", 0.8, sway=0.5 + k, rope_to=320)
    over = pop_text("IN DEN KÄFIG", 540, 1650, 120, t, T["koerper"] - 0.2, "#fff", glow=True, dur=T["ziehen"] - T["koerper"])
    over += pop_text("HOCH ÜBER DIE STADT", 540, 1650, 96, t, T["ziehen"] - 0.1, "#ff2a3d", glow=True)
    z = lerp(2.3, 1.3, k)
    return w, (CAGE_X[1], lerp(GT - 120, CAGE_Y + 220, k), z), over


def shot_years(t, t0, t1):
    w = tower_world(t, "dead", crows=6 if t > T["kraehen"] - 0.3 else 1, sway=1.2)
    # crows landing on the cages
    if t > T["kraehen"] - 0.1:
        for i, cx in enumerate(CAGE_X):
            w += crow(cx + 10, CAGE_Y + 10 + 4 * math.sin(t * 5 + i), 1.2, t * 4 + i)
    cyc = 0.5 + 0.5 * math.sin((t - t0) * 5)
    over = '<rect width="1080" height="1920" fill="#7aa0d0" opacity="%s"></rect>' % f(0.18 * cyc)
    yrs = 1 + int(49 * clamp((t - t0) / (t1 - t0)))
    over += '<text x="540" y="1560" text-anchor="middle" font-family="Anton" font-size="150" fill="#ff2a3d" stroke="#000" stroke-width="10" paint-order="stroke" filter="url(#glowBig)">JAHRELANG</text>' if t > T["jahrelang"] - 0.1 else ''
    over += pop_text("DIE KRÄHEN KOMMEN", 540, 1690, 80, t, T["kraehen"] - 0.1, "#fff", glow=True)
    u = (t - t0) / (t1 - t0)
    return w, (TX, CAGE_Y + 140, lerp(1.4, 1.7, u)), over


def shot_today(t, t0, t1):
    if t < T["kaefige"] - 0.2:
        w = '<rect x="-900" y="-500" width="2900" height="3000" fill="#050407"></rect>'
        over = pop_text("DAS SCHLIMMSTE?", 540, 960, 110, t, T["schlimmste"] - 0.15, "#fff", glow=True)
        return w, (540, 960, 1.0), over
    w = tower_world(t, None, modern=True, sway=0.3)
    # tourists with phones at the foot of the tower
    for i, x in enumerate((180, 330, 760, 900)):
        P = stand(x, GT, 1 if x < TX else -1)
        P["elbow"] = (x + 30 * (1 if x < TX else -1), GT - 300); P["hand"] = (x + 50 * (1 if x < TX else -1), GT - 380)
        w += character(P, 1 if x < TX else -1, "crowd", "stern", t=t)
        w += '<rect x="%s" y="%s" width="26" height="44" rx="5" fill="#cfe6ff" filter="url(#glow)"></rect>' % (f(P["hand"][0] - 13), f(P["hand"][1] - 30))
    w += label(CAGE_X[1], CAGE_Y - 120, "ORIGINAL-KÄFIGE", t, T["kaefige"])
    over = '<rect width="1080" height="1920" fill="#3a6090" opacity="0.12"></rect>'
    over += stamp_red("BIS HEUTE", t, T["heute"] - 0.05, 1650, 130, 560)
    over += '<text x="540" y="1500" text-anchor="middle" font-family="Anton" font-size="50" fill="#ffb21a">ST. LAMBERTI · MÜNSTER</text>' if t > T["heute"] else ''
    k = ease(clamp((t - T["kaefige"] + 0.2) / 1.4))
    return w, (TX, lerp(CAGE_Y + 100, 1500, k), lerp(1.6, 0.62, k)), over


def shot_end(t, t0, t1):
    tt = t - T["sie_end"]
    w, cam, over = hook_view(tt, zoom_out=False, title=False)
    over += pop_text("UND WIEDER…", 540, 1650, 110, t, T["wieder"] - 0.1, "#ff2a3d", glow=True)
    over += cta(t, t0 + 0.3)
    return w, cam, over


SHOTS = [
    (0.0, shot_hook), (T["muenster"] - 0.15, shot_rebel), (T["auf"] - 0.15, shot_market), (T["dann"] - 0.1, shot_hoist),
    (T["dort"] - 0.1, shot_years), (T["und_das"] - 0.1, shot_today), (T["sie_end"] - 0.05, shot_end),
]
