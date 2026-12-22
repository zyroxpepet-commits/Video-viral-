# ================= Rattenfolter shots (style v3) =================
KEY = {w.lower() for w in ["Eimer", "Bauch", "Ratte", "erhitzt", "Rattenfolter", "Holland", "Jahrhundert", "Tisch", "Fest", "rühren",
                           "Krallen", "Haut", "Kohlen", "heiß", "Heißer", "heißer", "Panik", "Ausweg", "Feuer", "Metall", "unten",
                           "Durch", "dich", "graben", "schreist", "niemand", "Schlimmste", "Legende", "Sonoy", "wirklich", "1570",
                           "Orwell", "Albtraum", "1984", "draußen"]}
CHUNKS = make_chunks()
TOP = 1000
FX, FY = 300, 958


def supine_pose(fx=FX, fy=FY):
    P = stand(fx, fy, -1)
    P["elbow"] = (fx - 18, fy - 275); P["hand"] = (fx - 22, fy - 205)
    P["elbow2"] = (fx - 6, fy - 280); P["hand2"] = (fx - 10, fy - 210)
    return P


def rot_pt(p, fx=FX, fy=FY):
    dx, dy = p[0] - fx, p[1] - fy
    return (fx - dy, fy + dx)


HEAD = rot_pt(supine_pose()["head"])
BELLY = (575, 922)


def victim_supine(t, expr="fear"):
    g_ = character(supine_pose(), -1, "victim", expr, t=t)
    return '<g transform="rotate(90 %s %s)">%s</g>' % (FX, FY, g_)


def table(x0=40, x1=1000):
    o = ['<rect x="%s" y="%s" width="%s" height="44" fill="url(#xWood)" stroke="#ff2d55" stroke-width="2"></rect>' % (x0, TOP, x1 - x0)]
    for x in (x0 + 30, x1 - 60):
        o.append('<rect x="%s" y="%s" width="30" height="330" fill="#2a170c" stroke="#120804" stroke-width="2"></rect>' % (x, TOP + 44))
    for i in range(int((x1 - x0) / 60)):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#1a0e06" stroke-width="2"></line>' % (x0 + i * 60, TOP + 4, x0 + i * 60 + 20, TOP + 40))
    return "".join(o)


STRAPS = {"arme": (FX + 205, 34), "beine": (FX + 70, 34), "kopf": (HEAD[0] + 5, 70)}


def straps(t, k_arme=1.0, k_beine=1.0, k_kopf=1.0, glow=0.0):
    o = []
    for key, kk in (("beine", k_beine), ("arme", k_arme)):
        if kk <= 0:
            continue
        x, w = STRAPS[key]
        y0 = TOP - 95 if key != "kopf" else HEAD[1] - 20
        h = (TOP - y0 + 10) * ease(clamp(kk))
        o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="#3a1a10" stroke="#1a0804" stroke-width="3"></rect>' % (f(x - w / 2), f(TOP + 10 - h), f(w), f(h)))
        o.append('<rect x="%s" y="%s" width="%s" height="16" fill="#c0a060"></rect>' % (f(x - w / 2 + 4), f(TOP - 50), f(w - 8)) if kk >= 1 and key != "kopf" else "")
        if glow > 0 and kk >= 1:
            o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="#ff2a3d" stroke-width="6" opacity="%s" filter="url(#glow)"></rect>' % (
                f(x - w / 2 - 6), f(TOP + 4 - h), f(w + 12), f(h + 12), f(glow)))
    if k_kopf > 0:  # head clamp boards
        hk = ease(clamp(k_kopf))
        for sgn in (-1, 1):
            o.append('<rect x="%s" y="%s" width="26" height="130" fill="url(#xWood)" stroke="#1a0e06" stroke-width="3"></rect>' % (
                f(HEAD[0] + sgn * lerp(170, 92, hk) - 13), f(TOP - 110)))
    return "".join(o)


def dungeon(t, light=1.0):
    o = ['<rect x="-1500" y="-1500" width="4080" height="4000" fill="#0b0608"></rect>']
    r = random.Random(4)
    for row in range(-8, 16):
        off = 60 if row % 2 else 0
        for col in range(-6, 16):
            x = col * 130 + off - 300; y = row * 70
            o.append('<rect x="%s" y="%s" width="124" height="64" rx="6" fill="#1a1216" stroke="#05030a" stroke-width="3" opacity="%s"></rect>' % (
                x, y, f(r.uniform(0.6, 1.0))))
    o.append('<rect x="-1500" y="%s" width="4080" height="2000" fill="url(#xStone)" opacity="0.7"></rect>' % (TOP + 380))
    o.append(torch(-60, 620, t) if light else "")
    o.append('<ellipse cx="300" cy="700" rx="900" ry="700" fill="#ff7a1a" opacity="%s" filter="url(#xBlur14)"></ellipse>' % f(0.05 * light))
    return "".join(o)





def heat_col(h):
    """iron grey -> dark red -> glowing orange"""
    stops = [(0.0, (70, 70, 80)), (0.45, (150, 30, 25)), (0.8, (255, 70, 20)), (1.0, (255, 170, 60))]
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if h <= b:
            k = (h - a) / (b - a)
            return "#%02x%02x%02x" % tuple(int(lerp(ca[i], cb[i], k)) for i in range(3))
    return "#ffaa3c"


def rat(x, y, s, t, mode="scratch", face=1, seed=0):
    """x-ray rat standing on y. mode: idle, scratch, panic, dig"""
    sp = {"idle": 4, "scratch": 14, "panic": 22, "dig": 30}[mode]
    jx = (6 * math.sin(t * sp * 0.7 + seed)) if mode in ("panic",) else 0
    ang = {"dig": 52, "panic": -8 * math.sin(t * 9 + seed)}.get(mode, 0) + (5 * math.sin(t * 30) if mode == "dig" else 0)
    if mode == "dig":   # nose down into the belly, body up, hind legs kicking
        o = ['<g transform="translate(%s %s) scale(%s %s) translate(-60 0) rotate(%s 88 -16)">' % (f(x + jx), f(y), f(s * face), f(s), f(ang))]
    else:
        o = ['<g transform="translate(%s %s) scale(%s %s) rotate(%s)">' % (f(x + jx), f(y), f(s * face), f(s), f(ang))]
    # tail
    tw = 10 * math.sin(t * 6 + seed)
    o.append('<path d="M -44 -20 Q -95 %s -150 %s" stroke="#ff9ab0" stroke-width="6" fill="none" stroke-linecap="round" opacity="0.9"></path>' % (f(10 + tw), f(-18 - tw)))
    # legs (scratching)
    for i, (lx, ph) in enumerate(((-30, 0), (-18, 1.6), (26, 3.1), (38, 4.7))):
        k = math.sin(t * sp + ph + seed)
        fx_ = lx + 10 * k
        fy_ = -4 - (6 * max(0, k) if mode != "idle" else 0)
        o.append('<path d="M %s -20 L %s %s" stroke="#d8c0c8" stroke-width="6" stroke-linecap="round"></path>' % (lx, f(fx_), f(fy_)))
        o.append('<path d="M %s %s l 6 3 M %s %s l 7 -1" stroke="#fff" stroke-width="2"></path>' % (f(fx_), f(fy_), f(fx_), f(fy_)))
    # body
    o.append('<ellipse cx="0" cy="-30" rx="50" ry="27" fill="#3a2e36" stroke="#ff4d6d" stroke-width="3"></ellipse>')
    o.append('<path d="M -40 -34 Q 0 -52 40 -34" stroke="#e8dce0" stroke-width="3" fill="none" opacity="0.45"></path>')  # spine
    for i in range(6):
        xx = -28 + i * 10
        o.append('<path d="M %s -44 q 4 12 0 22" stroke="#e8dce0" stroke-width="2" fill="none" opacity="0.3"></path>' % xx)
    # head
    o.append('<path d="M 32 -48 Q 70 -48 88 -24 Q 70 -10 34 -14 Z" fill="#3a2e36" stroke="#ff4d6d" stroke-width="3"></path>')
    o.append('<circle cx="44" cy="-50" r="12" fill="#5a3a48" stroke="#ff4d6d" stroke-width="2"></circle><circle cx="44" cy="-50" r="6" fill="#ff9ab0"></circle>')
    o.append('<circle cx="64" cy="-34" r="5" fill="#ff2a3d" filter="url(#glow)"></circle><circle cx="64" cy="-34" r="2.5" fill="#fff"></circle>')
    o.append('<circle cx="88" cy="-24" r="4" fill="#ff9ab0"></circle>')
    for dy_ in (-6, 0, 6):
        o.append('<line x1="84" y1="-24" x2="112" y2="%s" stroke="#fff" stroke-width="1.5" opacity="0.7"></line>' % (-24 + dy_ * 2 + 2 * math.sin(t * 20)))
    o.append('</g>')
    return "".join(o)


def bucket_inv(x, y, s, t, heat=0.0, xray=1.0, coals=0.0, rat_mode="scratch", rat_on=True):
    """upside-down iron bucket standing on (x,y) with a rat inside (x-ray)."""
    hc = heat_col(heat)
    o = ['<g transform="translate(%s %s) scale(%s)">' % (f(x), f(y), f(s))]
    o.append('<path d="M -125 0 L 125 0 L 92 -210 L -92 -210 Z" fill="#05060a" opacity="0.85"></path>')
    if rat_on:
        o.append(rat(0, -6, 1.15, t, rat_mode))
    # walls (translucent = x-ray)
    o.append('<path d="M -125 0 L 125 0 L 92 -210 L -92 -210 Z" fill="%s" opacity="%s" stroke="%s" stroke-width="6"></path>' % (hc, f(lerp(0.95, 0.28, xray) * (1 - 0.45 * heat)), hc))
    for yy in (-40, -170):
        w0 = 125 - (-yy) * 33 / 210
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#2a2a30" stroke-width="12" opacity="%s"></line>' % (f(-w0), yy, f(w0), yy, f(lerp(1, 0.6, xray))))
    if heat > 0.3:
        o.append('<path d="M -125 0 L 125 0 L 92 -210 L -92 -210 Z" fill="none" stroke="%s" stroke-width="14" opacity="%s" filter="url(#glowBig)"></path>' % (hc, f((heat - 0.3) * 0.9)))
    o.append('<rect x="-135" y="-8" width="270" height="14" rx="5" fill="#3a3a42" stroke="%s" stroke-width="3"></rect>' % hc)
    if coals > 0:
        r = random.Random(7)
        n = int(14 * coals)
        for i in range(n):
            cx = r.uniform(-85, 85); cy = -214 - r.uniform(0, 40) * (1 - abs(cx) / 110)
            gl = 0.6 + 0.4 * math.sin(t * 7 + i)
            o.append('<circle cx="%s" cy="%s" r="%s" fill="#3a0a06" stroke="#ff5a1a" stroke-width="3"></circle>' % (f(cx), f(cy), f(r.uniform(14, 22))))
            o.append('<circle cx="%s" cy="%s" r="%s" fill="#ffb040" opacity="%s" filter="url(#glow)"></circle>' % (f(cx), f(cy), f(r.uniform(5, 9)), f(gl)))
        o.append(flames(0, -230, 160 * coals, 110 * coals, t, 3))
    if heat > 0.5:   # heat shimmer
        for i in range(4):
            yy = -260 - ((t * 120 + i * 50) % 200)
            o.append('<path d="M %s %s q 10 -15 0 -30 q -10 -15 0 -30" stroke="#ffb060" stroke-width="3" fill="none" opacity="%s"></path>' % (
                f(-60 + i * 40), f(yy), f(0.35 * (heat - 0.5) * 2)))
    o.append('</g>')
    return "".join(o)


def scene(t, expr="fear", heat=0.0, coals=0.0, rat_mode="scratch", bucket=True, bucket_pos=None, ropes_k=(1, 1), xray=1.0, rat_on=True):
    s = dungeon(t) + table() + victim_supine(t, expr) + straps(t, ropes_k[0], ropes_k[1], 0)
    if bucket:
        bx, by = bucket_pos or BELLY
        s += bucket_inv(bx, by, 1.0, t, heat, xray, coals, rat_mode, rat_on)
    return s


def head_panel(t, expr, h=820, heat=0.0):
    """screen-space panel: big upright x-ray head (readable face)."""
    sh = 5 * math.sin(t * 40) if expr == "scream" else 0
    o = ['<rect width="1080" height="%s" fill="#0b0608"></rect>' % h]
    o.append('<rect width="1080" height="%s" fill="#ff2a3d" opacity="%s"></rect>' % (h, f(0.05 + 0.12 * heat * (0.5 + 0.5 * math.sin(t * 14)))))
    o.append(head_profile(540 + sh, 575, -4, 1, expr, 5.3, True, t=t))
    o.append('<line x1="0" y1="%s" x2="1080" y2="%s" stroke="#ff2a3d" stroke-width="8" filter="url(#glow)"></line>' % (h, h))
    return "".join(o)


def arrow(x, y, ang, col, k=1.0, size=1.0):
    return ('<g transform="translate(%s %s) rotate(%s) scale(%s)" opacity="%s"><path d="M -14 0 L -14 -70 L -40 -70 L 0 -120 L 40 -70 L 14 -70 L 14 0 Z" fill="%s" stroke="#000" stroke-width="4"></path></g>') % (
        f(x), f(y), f(ang), f(size * back_out(k)), f(clamp(k * 3)), col)


def xmark(x, y, k):
    if k <= 0:
        return ""
    return '<g transform="translate(%s %s) scale(%s)"><path d="M -40 -40 L 40 40 M 40 -40 L -40 40" stroke="#ff2a3d" stroke-width="18" stroke-linecap="round" filter="url(#glow)"></path></g>' % (f(x), f(y), f(back_out(clamp(k))))


def windmill(x, y, s, t):
    o = ['<g transform="translate(%s %s) scale(%s)">' % (f(x), f(y), f(s))]
    o.append('<path d="M -60 0 L -38 -300 L 38 -300 L 60 0 Z" fill="#0a0508" stroke="#ff2d55" stroke-width="3"></path>')
    o.append('<path d="M -46 -300 L 0 -350 L 46 -300 Z" fill="#120a0c" stroke="#ff2d55" stroke-width="3"></path>')
    o.append('<rect x="-12" y="-60" width="24" height="60" fill="#ffb060" opacity="0.5"></rect>')
    a = t * 40
    o.append('<g transform="translate(0 -300) rotate(%s)">' % f(a))
    for k in range(4):
        o.append('<g transform="rotate(%s)"><line x1="0" y1="0" x2="0" y2="-230" stroke="#2a1a14" stroke-width="10"></line>'
                 '<rect x="4" y="-230" width="44" height="190" fill="none" stroke="#ff2d55" stroke-width="2"></rect>'
                 '<line x1="26" y1="-230" x2="26" y2="-40" stroke="#ff2d55" stroke-width="1"></line></g>' % (k * 90))
    o.append('<circle r="12" fill="#5a5a64"></circle></g></g>')
    return "".join(o)


def holland_bg(t):
    r = random.Random(5)
    o = ['<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#xSky)"></rect>']
    for i in range(70):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-400, 1500)), f(r.uniform(-600, 500)), f(r.uniform(0.8, 2)), f(r.uniform(0.2, 0.7))))
    o.append('<circle cx="850" cy="80" r="140" fill="#ff2d55" opacity="0.08" filter="url(#xBlur14)"></circle><circle cx="850" cy="80" r="60" fill="#f2e6e6"></circle>')
    o.append('<rect x="-1500" y="900" width="4080" height="2000" fill="#070306"></rect>')
    o.append(windmill(250, 900, 1.25, t) + windmill(820, 900, 0.8, t + 3))
    # canal with moon reflection
    o.append('<rect x="-1500" y="930" width="4080" height="300" fill="#0a1424"></rect>')
    for i in range(10):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#f2e6e6" stroke-width="3" opacity="0.3"></line>' % (
            f(800 + 20 * math.sin(t * 2 + i)), 960 + i * 22, f(900 + 20 * math.sin(t * 2 + i)), 960 + i * 22))
    # gabled houses
    for x, h in ((-200, 260), (-60, 320), (80, 280), (520, 300), (660, 250)):
        o.append('<path d="M %s 930 L %s %s L %s %s L %s %s L %s %s L %s %s L %s 930 Z" fill="#0d070a" stroke="#ff2d55" stroke-width="2"></path>' % (
            x, x, 930 - h, x + 30, 930 - h, x + 30, 900 - h, x + 60, 870 - h, x + 90, 900 - h, x + 120))
        o.append('<rect x="%s" y="%s" width="20" height="30" fill="#ffb060" opacity="0.6"></rect>' % (x + 50, 930 - h + 60))
    return "".join(o)


def governor(x, y, t, expr="stern"):
    P = stand(x, y, 1)
    P["elbow"] = (x + 40, y - 280); P["hand"] = (x + 90, y - 300)
    o = character(P, 1, "judge", expr, hat="cap", t=t)
    hx, hy = P["neck"]
    # ruff collar
    for i in range(9):
        a = math.radians(-90 + i * 22.5)
        o += '<circle cx="%s" cy="%s" r="16" fill="#f2ece4" stroke="#b0a8a0" stroke-width="2"></circle>' % (f(hx + math.cos(a) * 30), f(hy + 4 + math.sin(a) * 10))
    return o


def parchment(x, y, w, h, rot_=0):
    return ('<g transform="translate(%s %s) rotate(%s)"><path d="M %s %s L %s %s Q %s %s %s %s L %s %s Q %s %s %s %s Z" fill="#d8c49a" stroke="#6a4a2a" stroke-width="5"></path>'
            '%s</g>') % (f(x), f(y), rot_, -w / 2, -h / 2, w / 2, -h / 2, w / 2 + 14, 0, w / 2, h / 2, -w / 2, h / 2, -w / 2 - 14, 0, -w / 2, -h / 2,
                         "".join('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#5a3a1a" stroke-width="4" opacity="0.5"></line>' % (
                             -w / 2 + 40, -h / 2 + 70 + i * 34, w / 2 - 40 - (i % 3) * 30, -h / 2 + 70 + i * 34) for i in range(int((h - 120) / 34))))


def book_1984(x, y, s, t, k=1.0):
    o = ['<g transform="translate(%s %s) scale(%s) rotate(-6)">' % (f(x), f(y), f(s * back_out(clamp(k))))]
    o.append('<rect x="-190" y="-270" width="380" height="540" rx="10" fill="#120a0c" stroke="#ff2a3d" stroke-width="6"></rect>')
    o.append('<rect x="-210" y="-270" width="30" height="540" fill="#2a0a10" stroke="#ff2a3d" stroke-width="4"></rect>')
    o.append('<circle cx="0" cy="-80" r="110" fill="none" stroke="#ff2a3d" stroke-width="5" opacity="0.7"></circle>')
    o.append('<ellipse cx="0" cy="-80" rx="70" ry="38" fill="#fff" opacity="0.9"></ellipse><circle cx="0" cy="-80" r="30" fill="#ff2a3d"></circle><circle cx="0" cy="-80" r="12" fill="#000"></circle>')
    o.append('<text x="0" y="140" font-family="Anton" font-size="150" text-anchor="middle" fill="#ff2a3d" filter="url(#glow)">1984</text>')
    o.append('<text x="0" y="210" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#f2e6e6">GEORGE ORWELL</text>')
    o.append('</g>')
    return "".join(o)


def dust(t, x, y, t0, n=14, seed=3):
    r = random.Random(seed)
    o = ['<ellipse cx="%s" cy="%s" rx="38" ry="10" fill="#ff2a3d" opacity="%s" filter="url(#glow)"></ellipse>' % (f(x), f(y + 2), f(0.35 + 0.2 * math.sin(t * 25)))]
    for i in range(n):
        ph = r.uniform(0, 1)
        a = ((t - t0) * 3.0 + ph) % 1
        ang = math.radians(r.uniform(205, 335)); v = r.uniform(70, 170)
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#d8c8b8" opacity="%s"></circle>' % (
            f(x + math.cos(ang) * v * a), f(y + math.sin(ang) * v * a + 90 * a * a), f(r.uniform(3, 6)), f(0.9 * (1 - a))))
    for i in range(4):   # claw strokes
        k = (t * 9 + i * 0.25) % 1
        o.append('<path d="M %s %s l %s -18" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity="%s"></path>' % (
            f(x - 24 + i * 16), f(y - 2), f(-10 + 20 * k), f(1 - k)))
    return "".join(o)


def stamp_red(word, t, t0, y=1300, size=130, w=600, rot_=-7, col="#ff2a3d"):
    if t < t0:
        return ""
    k = clamp((t - t0) / 0.18)
    return ('<g transform="translate(540 %s) rotate(%s) scale(%s)" opacity="%s"><rect x="%s" y="-100" width="%s" height="160" rx="10" fill="none" stroke="%s" stroke-width="12"></rect>'
            '<text x="0" y="30" font-family="Anton" font-size="%s" text-anchor="middle" fill="%s">%s</text></g>') % (
        y, rot_, f(2.2 - 1.2 * k), f(k), -w / 2, w, col, size, col, word)


# --------------------------- shots ---------------------------
CAM_B = (BELLY[0], BELLY[1] - 230)     # bucket close-up centre


def hook_core(t, t0, heat, coals, expr, mode="scratch"):
    s = scene(t, expr, heat, coals, mode)
    over = head_panel(t, expr, 820, heat)
    return s, over


def hook_scene(t):
    s = scene(t, "scream", 0.9, 1.0, "dig") + dust(t, BELLY[0] + 2, BELLY[1] - 8, 0.0, 22)
    over = '<rect width="1080" height="1920" fill="#ff0030" opacity="%s"></rect>' % f(0.14 * (0.5 + 0.5 * math.sin(t * 22)))
    return s, over


def shot_hook(t, t0, t1):
    s, over = hook_scene(t)
    over += pop_text("EINE RATTE!", 540, 1650, 130, t, T["ratte0"], "#ff9ab0", glow=True)
    sh = 8 * math.sin(t * 47)
    if t < T["bauch0"] - 0.05:          # wide: man + burning bucket + digging rat
        cam = (BELLY[0] + 80 + sh, BELLY[1] - 130, 2.35 + 0.15 * t)
        over += pop_text("WARUM GRÄBT DIE RATTE?", 540, 1650, 92, t, -0.3, "#fff", dur=T["bauch0"] + 0.2)
    elif t < T["ratte0"] - 0.05:        # screaming face + belly
        cam = (HEAD[0] - 60 + sh, BELLY[1] - 40, 3.1 + 0.2 * (t - T["bauch0"]))
        over += pop_text("AUF DEINEM BAUCH", 540, 1650, 100, t, T["bauch0"] - 0.05, "#fff")
    else:                               # tight on the rat
        cam = (BELLY[0] + 10 + sh, BELLY[1] - 90, 3.7 + 0.2 * (t - T["ratte0"]))
    return s, cam, over


def shot_heat(t, t0, t1):
    """flashback: cold bucket, calm rat -> coals -> heat"""
    hot = t >= T["erhitzt"] - 0.15
    k = ease(clamp((t - T["erhitzt"] + 0.15) / 0.4))
    heat = 0.85 * ease(clamp((t - T["erhitzt"]) / 0.6)) if hot else 0.0
    s = scene(t, "fear" if not hot else "scream", heat, k, "scratch" if not hot else "panic")
    if hot and k < 1:   # coals tumbling down
        r = random.Random(3)
        for i in range(8):
            cx = BELLY[0] + r.uniform(-80, 80); cy = lerp(BELLY[1] - 700, BELLY[1] - 230, k) - r.uniform(0, 80)
            s += '<circle cx="%s" cy="%s" r="16" fill="#3a0a06" stroke="#ff5a1a" stroke-width="3" filter="url(#glow)"></circle>' % (f(cx), f(cy))
    over = pop_text("WAS PASSIERT…", 540, 1650, 110, t, t0, "#fff", dur=T["erhitzt"] - t0 - 0.15)
    over += pop_text("ERHITZT?!", 540, 1650, 140, t, T["erhitzt"] - 0.05, "#ff7a1a", "Pirata One", glow=True)
    if hot:
        over += '<rect width="1080" height="1920" fill="#ff3010" opacity="%s"></rect>' % f(0.08 * heat * (0.5 + 0.5 * math.sin(t * 16)))
    z = 2.0 + 0.25 * ease(clamp((t - t0) / (t1 - t0)))
    return s, (BELLY[0] + 20, BELLY[1] - 200, z), over


def shot_calm(t, t0, t1):
    s = scene(t, "fear", 0.0, 0.0, "scratch")
    k = ease(clamp((t - t0) / (t1 - t0)))
    return s, (BELLY[0] + 40, BELLY[1] - 160, lerp(1.7, 2.1, k)), ""


def shot_title(t, t0, t1):
    u = t - t0
    s = scene(t, "fear", 0.0, 0.0, "idle", bucket=False)
    over = pop_text("DIE RATTENFOLTER", 540, 1560, 120, t, T["rattenfolter"] - 0.05, "#ff2a3d", "Pirata One", glow=True)
    return s, (560, 860, 1.35 + 0.05 * u), over


def shot_holland(t, t0, t1):
    u = t - t0
    s = holland_bg(t)
    over = pop_text("HOLLAND", 540, 1300, 150, t, T["holland"], "#fff", dur=T["sechzehntes"] - T["holland"] - 0.05)
    over += pop_text("16. JAHRHUNDERT", 540, 1300, 120, t, T["sechzehntes"], "#ff2a3d", glow=True)
    return s, (540, 640 + 20 * u, 1.05 + 0.03 * u), over


def shot_bind(t, t0, t1):
    u = t - t0
    ka = clamp((t - T["tisch"]) / 0.35); kb = clamp((t - T["fest"] + 0.15) / 0.3)
    expr = "scream" if T["fest"] < t < T["fest"] + 0.8 else "fear"
    s = scene(t, expr, bucket=False, ropes_k=(ka, kb))
    for ex, face, ph in ((160, 1, 0), (920, -1, 2)):
        E = stand(ex, 1320, face)
        E["elbow"] = (ex + 50 * face, 1090); E["hand"] = (ex + 95 * face, lerp(1040, 1010, (math.sin(t * 7 + ph) + 1) / 2))
        s += character(E, face, "exec", "stern", hat="hood", t=t)
    over = pop_text("FEST!", 540, 1600, 150, t, T["fest"], "#ff2a3d", glow=True)
    z = 1.25 if t < T["fest"] else 1.25 + 0.6 * ease(clamp((t - T["fest"]) / 0.3))
    cy = 880 if t < T["fest"] else 900
    return s, (540 if t < T["fest"] else HEAD[0] - 40, cy, z), over


def shot_place(t, t0, t1):
    u = t - t0
    k = ease(clamp((t - T["stuelpen"]) / (T["bauch1"] - T["stuelpen"] + 0.05)))
    bx, by = BELLY[0], lerp(BELLY[1] - 360, BELLY[1], k)
    s = scene(t, "fear" if k < 1 else "scream", 0.0, 0.0, "idle" if k < 1 else "scratch", True, (bx, by))
    # executioner holding the bucket
    E = stand(870, 1320, -1)
    E["elbow"] = (bx + 190, by - 150); E["hand"] = (bx + 120, by - 110)
    E["elbow2"] = (bx + 160, by - 120); E["hand2"] = (bx + 95, by - 60)
    s += character(E, -1, "exec", "stern", hat="hood", t=t)
    over = pop_text("ÜBER DEINEN BAUCH", 540, 1620, 96, t, T["bauch1"] - 0.15, "#fff", glow=False)
    return s, (BELLY[0] + 40, BELLY[1] - 200, 1.6 + 0.2 * u / (t1 - t0)), over


def shot_claws(t, t0, t1):
    u = t - t0
    s = scene(t, "pain", 0.0, 0.0, "scratch")
    # claw-tick sparks on the skin (no wounds)
    r = random.Random(int(t * 12))
    for i in range(3):
        x = BELLY[0] + r.uniform(-90, 90)
        s += '<path d="M %s %s l -10 -14 M %s %s l 0 -16 M %s %s l 10 -14" stroke="#fff" stroke-width="3" opacity="0.8"></path>' % (
            f(x), BELLY[1] - 4, f(x), BELLY[1] - 4, f(x), BELLY[1] - 4)
    over = pop_text("KRALLEN", 540, 1640, 140, t, T["krallen"] - 0.05, "#ff9ab0", glow=True, dur=T["haut"] - T["krallen"])
    over += pop_text("AUF DEINER HAUT", 540, 1640, 100, t, T["haut"] - 0.1, "#fff")
    z = 2.6 + 0.5 * ease(u / (t1 - t0))
    return s, (BELLY[0], BELLY[1] - 110, z), over


def thermometer(x, y, h, t):
    col = heat_col(h)
    return ('<g transform="translate(%s %s)"><rect x="-26" y="-420" width="52" height="420" rx="26" fill="#120a0c" stroke="#fff" stroke-width="5"></rect>'
            '<rect x="-14" y="%s" width="28" height="%s" rx="14" fill="%s" filter="url(#glow)"></rect><circle cx="0" cy="20" r="46" fill="%s" stroke="#fff" stroke-width="5"></circle>'
            '<text x="0" y="-440" font-family="Anton" font-size="56" text-anchor="middle" fill="%s">%d°</text></g>') % (
        f(x), f(y), f(-400 * h - 6), f(400 * h + 20), col, col, col, int(20 + 280 * h))


def shot_coals(t, t0, t1):
    u = t - t0
    coals = ease(clamp((t - T["kohlen"] + 0.3) / 0.5))
    heat = clamp((t - T["metall0"]) / (T["immer"] + 0.6 - T["metall0"])) * 0.95
    mode = "scratch" if heat < 0.4 else "panic"
    s = scene(t, "pain" if heat < 0.5 else "scream", heat, coals, mode)
    # shovel
    if t < T["kohlen"] + 0.9:
        k = ease(clamp((t - t0) / (T["kohlen"] - t0 + 0.2)))
        sx, sy = lerp(980, BELLY[0] + 40, k), lerp(500, BELLY[1] - 300, k)
        s += '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#4a3020" stroke-width="14"></line>' % (f(sx + 260), f(sy - 200), f(sx), f(sy))
        s += '<path d="M %s %s l -80 10 l 10 40 l 80 -10 Z" fill="#5a5a64" stroke="#2a2a30" stroke-width="4"></path>' % (f(sx), f(sy))
        if k < 1:
            s += ''.join('<circle cx="%s" cy="%s" r="12" fill="#ff5a1a" filter="url(#glow)"></circle>' % (f(sx - 30 - i * 16), f(sy + 10)) for i in range(3))
    over = thermometer(930, 1500, heat, t) if t > T["metall0"] - 0.2 else ""
    over += pop_text("GLÜHENDE KOHLEN", 540, 1700, 92, t, T["kohlen"] - 0.2, "#ff7a1a", glow=True, dur=T["metall0"] - T["kohlen"] + 0.1)
    over += pop_text("HEISS", 480, 1700, 120, t, T["heiss"], "#ff7a1a", glow=True, dur=T["heisser1"] - T["heiss"])
    over += pop_text("HEISSER", 480, 1700, 130, t, T["heisser1"], "#ff4a1a", glow=True, dur=T["immer"] - T["heisser1"])
    over += pop_text("IMMER HEISSER!", 470, 1700, 120, t, T["immer"], "#ff2a1a", "Pirata One", glow=True)
    z = 1.9 + 0.4 * ease(u / (t1 - t0))
    return s, (BELLY[0] + 20, BELLY[1] - 230, z), over


def shot_panic(t, t0, t1):
    u = t - t0
    s = scene(t, "scream", 0.95, 1.0, "panic")
    bx, by = BELLY
    ka = clamp((t - T["nach_oben"]) / 0.3); kx1 = clamp((t - T["feuer"]) / 0.2)
    kb = clamp((t - T["zur"]) / 0.3); kx2 = clamp((t - T["metall1"]) / 0.2)
    over = '<rect width="1080" height="1920" fill="#ff3010" opacity="%s"></rect>' % f(0.06 * (0.5 + 0.5 * math.sin(t * 16)))
    over += pop_text("PANIK!", 540, 1650, 150, t, T["panik"] - 0.05, "#ff2a3d", glow=True, dur=T["nach_oben"] - T["panik"])
    if ka > 0:
        over += arrow(540, 640, 0, "#ff7a1a", ka, 1.4) + xmark(540, 540, kx1)
        over += pop_text("FEUER", 800, 600, 90, t, T["feuer"], "#ff7a1a", glow=True)
    if kb > 0:
        over += arrow(260, 1000, -90, "#c0c0c8", kb, 1.2) + arrow(820, 1000, 90, "#c0c0c8", kb, 1.2)
        over += xmark(170, 1000, kx2) + xmark(910, 1000, kx2)
        over += pop_text("METALL", 540, 1650, 120, t, T["metall1"], "#c0c0c8", glow=True)
    return s, (bx, by - 150, 2.9), over


def shot_down(t, t0, t1):
    u = t - t0
    s = scene(t, "fear", 0.95, 1.0, "panic")
    over = '<rect width="1080" height="1920" fill="#000" opacity="%s"></rect>' % f(0.55 if t > T["durch"] - 0.05 else 0.2)
    k = clamp((t - T["unten"] + 0.2) / 0.3)
    pulse = 1 + 0.08 * math.sin(t * 14)
    over += arrow(540, 1080, 180, "#ff2a3d", k, 1.6 * pulse)
    over += pop_text("NUR EIN WEG…", 540, 1580, 110, t, T["es_gibt"], "#fff", dur=T["durch"] - T["es_gibt"] - 0.05)
    over += pop_text("DURCH DICH.", 540, 1580, 150, t, T["durch"] - 0.05, "#ff2a3d", "Pirata One", glow=True)
    return s, (BELLY[0], BELLY[1] - 130, 3.2 + 0.3 * u / (t1 - t0)), over


def shot_dig(t, t0, t1):
    u = t - t0
    dig = t >= T["graben"] - 0.2
    s = scene(t, "scream", 0.95, 1.0, "dig" if dig else "panic")
    if dig:
        s += dust(t, BELLY[0] + 40, BELLY[1] - 10, T["graben"])
    over = '<rect width="1080" height="1920" fill="#ff0030" opacity="%s"></rect>' % f((0.16 if dig else 0.06) * (0.5 + 0.5 * math.sin(t * 22)))
    over += pop_text("ES GRÄBT!", 540, 1650, 140, t, T["graben"] - 0.05, "#ff2a3d", "Pirata One", glow=True, dur=T["schreist"] - T["graben"] + 0.05)
    over += pop_text("DU SCHREIST!", 540, 1650, 130, t, T["schreist"], "#fff", glow=True, dur=T["aber"] - T["schreist"])
    over += pop_text("NIEMAND HILFT", 540, 1650, 120, t, T["aber"] + 0.1, "#ff2a3d", glow=True)
    sh = 9 * math.sin(t * 47) if dig else 0
    # camera between head and bucket
    return s, ((BELLY[0] + HEAD[0]) / 2 + sh, BELLY[1] - 140, 1.9), over


def shot_real(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#0a0406"></rect>'
    show_gov = t >= T["gouverneur"] - 0.1
    if show_gov:
        s += holland_bg(t) + '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#000" opacity="0.45"></rect>'
        s += parchment(780, 760, 360, 470, 5)
        s += governor(360, 1300, t, "grin" if t > T["wirklich"] else "stern")
        s += '<rect x="-1500" y="1300" width="4080" height="800" fill="url(#xStone)"></rect>'
    over = pop_text("DAS SCHLIMMSTE?", 540, 900, 120, t, T["schlimmste"] - 0.1, "#fff", glow=True, dur=T["legende"] - T["schlimmste"])
    if not show_gov:
        over += stamp_red("KEINE LEGENDE", t, T["legende"] - 0.05, 960, 110, 760)
    over += pop_text("DIEDERIK SONOY", 540, 1600, 100, t, T["sonoy"] - 0.2, "#e8b060", "Pirata One", glow=True, dur=T["j1570"] - T["sonoy"] + 0.1)
    if t >= T["j1570"] - 0.05:
        over += stamp_red("UM 1570", t, T["j1570"] - 0.05, 1600, 120, 520)
    return s, (540, 900, 1.0 + 0.03 * u), over


def shot_orwell(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#060204"></rect>'
    s += '<circle cx="540" cy="900" r="520" fill="#ff2a3d" opacity="0.07" filter="url(#xBlur14)"></circle>'
    kb = clamp((t - T["und_george"]) / 0.4)
    s += book_1984(540, 860, 1.25, t, kb)
    # rat silhouettes crawling around
    for i, (x0, y0, sp) in enumerate(((-200, 1330, 260), (1300, 1420, -230), (-300, 1500, 300))):
        x = x0 + sp * u
        s += rat(x, y0, 0.9, t, "panic", 1 if sp > 0 else -1, i)
    over = pop_text("GEORGE ORWELL", 540, 1640, 110, t, T["orwell"] - 0.1, "#fff", glow=True, dur=T["albtraum"] - T["orwell"])
    over += pop_text("DER GRÖSSTE ALBTRAUM", 540, 1640, 92, t, T["albtraum"] - 0.1, "#ff2a3d", glow=True, dur=T["j1984"] - T["albtraum"] - 0.1)
    over += pop_text("„1984“", 540, 1650, 150, t, T["j1984"], "#ff2a3d", "Anton", glow=True)
    return s, (540, 960, 1.0 + 0.06 * u), over


def shot_loop(t, t0, t1):
    k = clamp((t - t0) / (t1 - t0))
    s, over = hook_scene(t)
    over += pop_text("NUR EIN WEG…", 540, 1650, 120, t, t0 + 0.1, "#ff2a3d", glow=True)
    z = lerp(2.2, 2.35, ease(k))
    sh = 8 * math.sin(t * 47)
    return s, (BELLY[0] + 80 + sh, BELLY[1] - 130, z), over


SHOTS = [
    (0.0, shot_hook), (T["was"] - 0.1, shot_heat), (T["das_ist"] - 0.1, shot_title), (T["holland"] - 0.1, shot_holland), (T["sie_binden"] - 0.1, shot_bind),
    (T["dann"] - 0.1, shot_place), (T["du_spuerst"] - 0.1, shot_claws), (T["jetzt"] - 0.1, shot_coals), (T["die_ratte"] - 0.1, shot_panic),
    (T["es_gibt"] - 0.1, shot_down), (T["und_sie"] - 0.1, shot_dig), (T["schlimmste"] - 0.15, shot_real), (T["und_george"] - 0.1, shot_orwell),
    (T["ein_end"] - 0.1, shot_calm), (T["und_nur"] - 0.1, shot_loop),
]
