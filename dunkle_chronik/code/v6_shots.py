
# ================= Guillotine shots (style v3) =================
KEY = {w.lower() for w in ["Bauch", "Letzte", "Korb", "Guillotine", "Paris", "1793", "Revolution", "Kinder", "Wort", "Prozess", "Minuten",
                           "Urteil", "Tod", "Karren", "Menge", "spucken", "lachen", "Trommeln", "Stufen", "Brett", "kippt", "Hals",
                           "Holzring", "Kilo", "Stahl", "Henker", "Seil", "Fallbeil", "Sekunde", "zehntausend", "Königin", "Terror",
                           "Robespierre", "hier"]}
CHUNKS = make_chunks()
PLAT = 1000          # scaffold floor
LX, LY = 390, 890    # lunette centre (neck)
UP1, UP2 = 335, 445  # uprights
TOPY = -260
BLADE_REST = -40     # y of blade edge (lowest point) at rest


def wood_rect(x, y, w, h, extra=""):
    return '<rect x="%s" y="%s" width="%s" height="%s" fill="url(#xWood)" stroke="#1a0e06" stroke-width="3" %s></rect>' % (f(x), f(y), f(w), f(h), extra)


def guillotine_frame(t):
    """uprights, crossbeam, lower lunette, platform (drawn behind the victim)."""
    o = ['<rect x="-400" y="%s" width="1800" height="60" fill="url(#xWood)" stroke="#ff2d55" stroke-width="2"></rect>' % PLAT]
    for i in range(18):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#1a0e06" stroke-width="2"></line>' % (-400 + i * 100, PLAT, -400 + i * 100, PLAT + 60))
    # neon glow behind uprights
    o.append('<path d="M %s %s L %s %s L %s %s L %s %s" stroke="#ff2d55" stroke-width="22" fill="none" opacity="0.3" filter="url(#xBlur6)"></path>' % (
        UP1, PLAT, UP1, TOPY, UP2 + 26, TOPY, UP2 + 26, PLAT))
    for x in (UP1 - 13, UP2):
        o.append(wood_rect(x, TOPY, 26, PLAT - TOPY))
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#5a5a64" stroke-width="4"></line>' % (x + (24 if x < LX else 2), TOPY + 40, x + (24 if x < LX else 2), PLAT - 120))
    o.append(wood_rect(UP1 - 40, TOPY - 40, UP2 - UP1 + 106, 44))
    # diagonal braces
    for sgn, x in ((-1, UP1 - 13), (1, UP2 + 26)):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#3a2214" stroke-width="18"></line>' % (x, PLAT - 260, x + sgn * 150, PLAT))
    # pulley + rope
    o.append('<circle cx="%s" cy="%s" r="14" fill="#5a5a64" stroke="#222" stroke-width="3"></circle>' % (LX, TOPY - 18))
    # lower lunette board
    o.append('<path d="M %s %s L %s %s A 34 34 0 0 0 %s %s L %s %s L %s %s L %s %s Z" fill="url(#xWood)" stroke="#1a0e06" stroke-width="3"></path>' % (
        UP1, LY, LX - 34, LY, LX + 34, LY, UP2, LY, UP2, LY + 100, UP1, LY + 100))
    return "".join(o)


def lunette_top(k=1.0):
    """upper lunette board; k=1 closed (down), 0 raised."""
    y = LY - 120 * (1 - ease(clamp(k)))
    return '<path d="M %s %s L %s %s L %s %s A 34 34 0 0 1 %s %s L %s %s Z" fill="url(#xWood)" stroke="#1a0e06" stroke-width="3" opacity="0.55"></path>' % (
        UP1, y - 100, UP2, y - 100, UP2, y, LX - 34, y, UP1, y)


def blade(y_edge, glint=0.0, t=0.0):
    """oblique blade + weight; y_edge = lowest point of the edge."""
    x0, x1 = UP1 + 2, UP2 - 2
    hi = y_edge - 70   # top of the diagonal
    o = ['<rect x="%s" y="%s" width="%s" height="120" fill="#3a3a44" stroke="#111" stroke-width="3"></rect>' % (f(x0 - 4), f(hi - 150), f(x1 - x0 + 8))]
    for k in range(3):
        o.append('<circle cx="%s" cy="%s" r="5" fill="#8a8a94"></circle>' % (f(x0 + 18 + k * 36), f(hi - 90)))
    o.append('<path d="M %s %s L %s %s L %s %s L %s %s Z" fill="#b8c0cc" stroke="#222" stroke-width="3"></path>' % (
        f(x0), f(hi - 30), f(x1), f(hi - 30), f(x1), f(hi), f(x0), f(y_edge)))
    o.append('<path d="M %s %s L %s %s" stroke="#ffffff" stroke-width="4" opacity="0.9"></path>' % (f(x0), f(y_edge - 4), f(x1), f(hi - 4)))
    if glint > 0:
        gx = lerp(x0, x1, (t * 0.8) % 1)
        gy = lerp(y_edge, hi, (t * 0.8) % 1)
        o.append('<g opacity="%s"><path d="M %s %s l 0 -40 l 6 34 l 34 6 l -34 6 l -6 34 l -6 -34 l -34 -6 l 34 -6 Z" fill="#fff" filter="url(#glow)"></path></g>' % (
            f(glint), f(gx), f(gy - 6)))
    # rope from weight to pulley
    o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#c8a060" stroke-width="4"></line>' % (LX, f(hi - 150), LX, TOPY - 18))
    return "".join(o)


def basket(x=270, y=PLAT, s=1.0):
    o = ['<g transform="translate(%s %s) scale(%s)">' % (f(x), f(y), f(s))]
    o.append('<path d="M -90 -95 L 90 -95 L 75 0 L -75 0 Z" fill="#6a4a24" stroke="#2a1a08" stroke-width="3"></path>')
    for i in range(6):
        o.append('<line x1="-88" y1="%s" x2="88" y2="%s" stroke="#3a2410" stroke-width="3"></line>' % (-85 + i * 16, -85 + i * 16))
    for i in range(9):
        o.append('<line x1="%s" y1="-95" x2="%s" y2="0" stroke="#8a6a3a" stroke-width="2"></line>' % (-80 + i * 20, -67 + i * 16.7))
    o.append('<ellipse cx="0" cy="-95" rx="92" ry="16" fill="#1a0e06" stroke="#8a6a3a" stroke-width="4"></ellipse>')
    o.append('</g>')
    return "".join(o)


def prone(fx, fy, t, kind="victim", expr="fear", hat=None, plank=True):
    """lying face-down, head to the left through the lunette. feet at (fx, fy)."""
    P = stand(fx, fy, -1)
    P["elbow"] = (fx + 40, fy - 280); P["hand"] = (fx + 60, fy - 210)
    P["elbow2"] = (fx + 30, fy - 285); P["hand2"] = (fx + 50, fy - 215)
    body = character(P, -1, kind, expr, hat=hat, t=t)
    if plank:
        body = '<rect x="%s" y="%s" width="70" height="420" fill="url(#xWood)" stroke="#1a0e06" stroke-width="3"></rect>' % (f(fx + 20), f(fy - 400)) + body
        body += '<rect x="%s" y="%s" width="110" height="16" fill="#3a2410"></rect><rect x="%s" y="%s" width="110" height="16" fill="#3a2410"></rect>' % (
            f(fx - 40), f(fy - 300), f(fx - 40), f(fy - 120))
    return body


def scaffold_scene(t, victim="", lun=1.0, blade_y=BLADE_REST, glint=0.0, crowd=True, top_extra=""):
    s = paris_bg(t)
    if crowd:
        s += crowd_row(t, 1360, 1.0)
    s += guillotine_frame(t) + basket()
    s += victim
    s += lunette_top(lun)
    s += blade(blade_y, glint, t)
    return s + top_extra


def victim_on_plank(t, kind="victim", expr="fear", hat=None, angle=-90.0):
    """bascule: angle 0 = standing on the plank, -90 = lying in the lunette."""
    fx, fy = LX + 345, LY - 6
    body = prone(fx, fy, t, kind, expr, hat)
    return '<g transform="rotate(%s %s %s)">%s</g>' % (f(angle), f(fx), f(fy), body)


# ---------------- Paris ----------------
def paris_bg(t, moon=True, dim=0.0):
    r = random.Random(17)
    o = ['<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#xSky)"></rect>']
    for i in range(60):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-400, 1500)), f(r.uniform(-700, 300)), f(r.uniform(0.8, 2)), f(r.uniform(0.2, 0.7))))
    if moon:
        o.append('<circle cx="860" cy="-60" r="130" fill="#ff2d55" opacity="0.08" filter="url(#xBlur14)"></circle><circle cx="860" cy="-60" r="58" fill="#f2e6e6"></circle>')
    # Notre-Dame towers
    o.append('<g fill="#0a0508" stroke="#ff2d55" stroke-width="2">'
             '<rect x="600" y="80" width="110" height="520"></rect><rect x="760" y="80" width="110" height="520"></rect><rect x="700" y="230" width="70" height="370"></rect>'
             '<circle cx="735" cy="330" r="32" fill="none"></circle></g>')
    for x in (615, 640, 665, 775, 800, 825):
        o.append('<rect x="%s" y="130" width="12" height="70" rx="6" fill="#2a1418"></rect>' % x)
    # mansard rooftops
    xs = -500
    while xs < 1600:
        w = r.uniform(140, 220); h = r.uniform(160, 300)
        o.append('<path d="M %s 640 L %s %s L %s %s L %s %s L %s %s L %s 640 Z" fill="#0e070a" stroke="#ff2d55" stroke-width="1.5"></path>' % (
            f(xs), f(xs), f(640 - h), f(xs + 25), f(640 - h - 60), f(xs + w - 25), f(640 - h - 60), f(xs + w), f(640 - h), f(xs + w)))
        for k in range(2):
            o.append('<rect x="%s" y="%s" width="18" height="26" fill="#ffb060" opacity="%s"></rect>' % (f(xs + 30 + k * 60), f(640 - h + 40), f(0.7 if r.random() > 0.4 else 0.1)))
        o.append('<rect x="%s" y="%s" width="16" height="40" fill="#0e070a" stroke="#ff2d55" stroke-width="1"></rect>' % (f(xs + w * 0.7), f(640 - h - 90)))
        xs += w + 10
    o.append('<rect x="-1500" y="640" width="4080" height="2500" fill="url(#xStone)" opacity="0.55"></rect>')
    for i in range(16):
        o.append('<line x1="-1500" y1="%s" x2="2600" y2="%s" stroke="#000" stroke-width="2" opacity="0.4"></line>' % (640 + i * i * 6, 640 + i * i * 6))
    if dim:
        o.append('<rect x="-1500" y="-1500" width="4080" height="4000" fill="#000" opacity="%s"></rect>' % f(dim))
    return "".join(o)


def flag(x, y, t, s=1.0):
    w = 6 * math.sin(t * 5 + x)
    return ('<g transform="translate(%s %s) scale(%s)"><line x1="0" y1="0" x2="0" y2="-420" stroke="#6a4a30" stroke-width="8"></line>'
            '<path d="M 0 -420 q 40 %s 80 0 l 0 110 q -40 %s -80 0 Z" fill="#2a4a8a"></path>'
            '<path d="M 80 -420 q 40 %s 80 0 l 0 110 q -40 %s -80 0 Z" fill="#e8e0e0"></path>'
            '<path d="M 160 -420 q 40 %s 80 0 l 0 110 q -40 %s -80 0 Z" fill="#c8202d"></path></g>') % (f(x), f(y), f(s), f(w), f(-w), f(-w), f(w), f(w), f(-w))


def pike(x, y, s=1.0):
    return '<g transform="translate(%s %s) scale(%s)"><line x1="0" y1="0" x2="0" y2="-520" stroke="#6a4a30" stroke-width="7"></line><path d="M 0 -580 l 14 50 l -28 0 Z" fill="#c0c0c8"></path></g>' % (f(x), f(y), f(s))


def phrygian(hx, hy, face=1, s=1.0):
    return '<path d="M %s %s q %s -70 %s -50 q %s -10 %s 20 Z" fill="#c8202d" stroke="#5a0a10" stroke-width="3"></path>' % (
        f(hx - 40 * s), f(hy - 30 * s), f(30 * s * face), f(80 * s * face), f(-10 * s * face), f(0))


def crowd_row(t, y, s=1.0, shout=True, seed=3, xs=None, items=True):
    o = []
    xs = xs or [-200, -60, 80, 760, 900, 1040, 1180]
    for i, x in enumerate(xs):
        face = 1 if x < 540 else -1
        P = stand(0, 0, face)
        up = (i % 3 == 0)
        if up:
            P["elbow"] = (40 * face, -330); P["hand"] = (60 * face, -400 - 20 * math.sin(t * 7 + i))
        P = shift_pose(P, 0, 4 * math.sin(t * 7 + i) if shout else 0)
        kind = "woman" if i % 3 == 1 else "crowd"
        g_ = character(P, face, kind, "grin" if shout else "stern", hat="coif" if kind == "woman" else None, t=t)
        if kind == "crowd":
            hx, hy = P["head"]
            g_ += phrygian(hx, hy - 20, face)
        if items and i % 3 == 2:
            g_ += pike(30 * face, 0)
        o.append('<g transform="translate(%s %s) scale(%s)">%s</g>' % (f(x), f(y), f(s), g_))
    return "".join(o)


def drum(x, y, s, t, hit=0.0):
    o = ['<g transform="translate(%s %s) scale(%s)">' % (f(x), f(y), f(s))]
    o.append('<rect x="-110" y="-90" width="220" height="180" fill="#5a1a20" stroke="#e8b060" stroke-width="5"></rect>')
    for i in range(5):
        o.append('<path d="M %s -90 L %s 90" stroke="#e8b060" stroke-width="3"></path>' % (-110 + i * 55, -55 + i * 55 if i < 4 else 110))
    o.append('<ellipse cx="0" cy="-90" rx="110" ry="30" fill="#e8dcc8" stroke="#e8b060" stroke-width="5"></ellipse>')
    o.append('<ellipse cx="0" cy="90" rx="110" ry="30" fill="none" stroke="#e8b060" stroke-width="5"></ellipse>')
    if hit > 0:
        o.append('<ellipse cx="0" cy="-90" rx="%s" ry="%s" fill="none" stroke="#fff" stroke-width="4" opacity="%s"></ellipse>' % (f(110 + 60 * hit), f(30 + 20 * hit), f(1 - hit)))
    o.append('</g>')
    return "".join(o)


def cart(x, y, t):
    wob = 3 * math.sin(t * 6)
    o = ['<g transform="translate(%s %s)">' % (f(x), f(y + wob))]
    o.append('<rect x="-230" y="-160" width="460" height="110" fill="url(#xWood)" stroke="#1a0e06" stroke-width="4"></rect>')
    for i in range(7):
        o.append('<line x1="%s" y1="-200" x2="%s" y2="-50" stroke="#3a2214" stroke-width="10"></line>' % (-210 + i * 70, -210 + i * 70))
    o.append('<line x1="-230" y1="-200" x2="230" y2="-200" stroke="#3a2214" stroke-width="10"></line>')
    o.append('<line x1="230" y1="-90" x2="420" y2="-70" stroke="#3a2214" stroke-width="12"></line>')
    for wx in (-150, 150):
        rotw = t * 120
        o.append('<g transform="rotate(%s %s 0)"><circle cx="%s" cy="0" r="72" fill="none" stroke="#3a2214" stroke-width="12"></circle>%s</g>' % (
            f(rotw), wx, wx, "".join('<line x1="%s" y1="0" x2="%s" y2="%s" stroke="#3a2214" stroke-width="6"></line>' % (
                wx, f(wx + 70 * math.cos(math.radians(a))), f(70 * math.sin(math.radians(a)))) for a in range(0, 360, 45))))
    o.append('</g>')
    return "".join(o)


def spit(t, x0, y0, x1, y1, t0, period=0.7, seed=1):
    k = ((t - t0) % period) / period
    if t < t0:
        return ""
    o = []
    for i in range(4):
        kk = clamp(k * 1.4 - i * 0.08)
        if 0 < kk < 1:
            px = lerp(x0, x1, kk); py = lerp(y0, y1, kk) - 80 * math.sin(math.pi * kk)
            o.append('<circle cx="%s" cy="%s" r="%s" fill="#cfe6d0" opacity="0.8"></circle>' % (f(px), f(py), f(5 - i)))
    return "".join(o)


# --------------------------- shots ---------------------------
def hook_world(t, kind="victim", hat=None):
    return scaffold_scene(t, victim_on_plank(t, kind, "fear", hat), 1.0, BLADE_REST, glint=1.0)


def shot_hook(t, t0, t1):
    s = hook_world(t)
    k = ease(clamp((t - T["korb1"] + 0.1) / 0.6))
    over = '<rect width="1080" height="1920" fill="#ff0030" opacity="%s"></rect>' % f(0.06 * (0.5 + 0.5 * math.sin(t * 18)))
    over += pop_text("DU BIST DRAN.", 540, 1580, 110, t, -0.3, "#fff", dur=T["korb1"] - 0.2)
    # start on face + basket, tilt up to the blade at "Korb"
    if t < T["korb1"] - 0.1:
        cam = (320, 900, 2.7 - 0.3 * ease(clamp(t / T["korb1"])))
    else:
        cam = (lerp(360, 390, k), lerp(900, 120, k), lerp(2.2, 1.7, k))
    return s, cam, over


def shot_title(t, t0, t1):
    u = t - t0
    s = scaffold_scene(t, "", 0.0, BLADE_REST, 0.6)
    over = pop_text("DIE GUILLOTINE", 540, 1560, 130, t, T["guillotine"] - 0.1, "#ff2a3d", "Pirata One", glow=True)
    return s, (420, 520, 0.85 + 0.04 * u), over


def shot_paris(t, t0, t1):
    u = t - t0
    s = paris_bg(t)
    over = pop_text("PARIS", 540, 1250, 150, t, T["paris"], "#fff", dur=T["j1793"] - T["paris"] - 0.1)
    over += pop_text("1793", 540, 1260, 190, t, T["j1793"], "#ff2a3d", "Anton", glow=True)
    return s, (lerp(560, 760, ease(u / (t1 - t0))), 300, 1.2), over


def shot_revolution(t, t0, t1):
    u = t - t0
    s = paris_bg(t, moon=False)
    s += flag(80, 1100, t) + flag(760, 1050, t, 0.9)
    s += crowd_row(t, 1280, 1.15, xs=[-80, 120, 320, 520, 720, 920, 1120])
    over = pop_text("REVOLUTION", 540, 1560, 130, t, T["revolution"] - 0.05, "#fff", glow=True)
    return s, (540, 820, 1.0 + 0.05 * u), over


def shot_neighbor(t, t0, t1):
    u = t - t0
    s = paris_bg(t, moon=True, dim=0.2)
    V = stand(720, 1150, -1)
    s += character(V, -1, "victim", "stern" if t < T["prozess"] else "fear", t=t)
    N_ = stand(300, 1150, 1)
    k = ease(clamp((t - T["nachbarn"]) / 0.35))
    N_["elbow"] = (lerp(320, 370, k), lerp(880, 790, k)); N_["hand"] = (lerp(330, 450, k), lerp(950, 780, k))
    s += character(N_, 1, "woman", "grin", hat="coif", t=t)
    # soldier listening
    G = stand(80, 1180, 1)
    s += character(G, 1, "crowd", "stern", t=t) + phrygian(G["head"][0], G["head"][1] - 20, 1) + pike(130, 1180)
    over = pop_text("EIN WORT", 540, 1560, 130, t, T["wort"], "#ff2a3d", glow=True)
    return s, (480, 860, 1.25 + 0.04 * u), over


def hourglass(x, y, k, s=1.0):
    top = 1 - k
    return ('<g transform="translate(%s %s) scale(%s)"><path d="M -50 -90 L 50 -90 L 6 0 L 50 90 L -50 90 L -6 0 Z" fill="#ffffff" opacity="0.12" stroke="#e8b060" stroke-width="5"></path>'
            '<path d="M %s %s L %s %s L 0 -4 Z" fill="#e8c080"></path><path d="M -46 86 L 46 86 L %s %s L %s %s Z" fill="#e8c080"></path>'
            '<rect x="-60" y="-100" width="120" height="12" fill="#5a3a20"></rect><rect x="-60" y="88" width="120" height="12" fill="#5a3a20"></rect></g>') % (
        f(x), f(y), f(s), f(-44 * top), f(-86 * top), f(44 * top), f(-86 * top), f(30 * k), f(86 - 60 * k), f(-30 * k), f(86 - 60 * k))


def shot_tribunal(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#bg)"></rect>'
    s += '<rect x="-1500" y="1150" width="4080" height="2000" fill="url(#xStone)" opacity="0.6"></rect>'
    s += flag(820, 900, t, 0.8)
    J = stand(330, 1150, 1)
    J["elbow"] = (380, 860); J["hand"] = (430, 800 if t < T["tod"] else 760)
    s += character(J, 1, "judge", "stern", t=t)
    s += '<rect x="80" y="880" width="520" height="270" fill="url(#xWood)" stroke="#ff2d55" stroke-width="3"></rect>'
    s += hourglass(520, 800, clamp((t - T["prozess"]) / (T["tod"] - T["prozess"])), 0.8)
    V = stand(800, 1250, -1)
    s += character(V, -1, "victim", "fear", t=t)
    over = stamp_red("URTEIL: TOD", t, T["tod"] - 0.05, 1560, 110, 720)
    over += pop_text("EIN PAAR MINUTEN", 540, 1560, 100, t, T["minuten"] - 0.2, "#fff", dur=T["urteil"] - T["minuten"])
    return s, (480, 900, 1.15 + 0.05 * u), over


def stamp_red(word, t, t0, y=1300, size=130, w=600, rot_=-7, col="#ff2a3d"):
    if t < t0:
        return ""
    k = clamp((t - t0) / 0.18)
    return ('<g transform="translate(540 %s) rotate(%s) scale(%s)" opacity="%s"><rect x="%s" y="-100" width="%s" height="160" rx="10" fill="none" stroke="%s" stroke-width="12"></rect>'
            '<text x="0" y="30" font-family="Anton" font-size="%s" text-anchor="middle" fill="%s">%s</text></g>') % (
        y, rot_, f(2.2 - 1.2 * k), f(k), -w / 2, w, col, size, col, word)


def shot_cart(t, t0, t1):
    u = t - t0
    s = paris_bg(t, moon=False, dim=0.1)
    cx = 760 - 90 * u
    s += crowd_row(t, 1150, 0.85, xs=[-300, -120, 60, 1150, 1330], items=True)
    s += cart(cx, 1330, t)
    V = stand(cx - 20, 1140, -1)
    V["elbow"] = (cx + 10, 870); V["hand"] = (cx + 20, 940)
    s += character(V, -1, "victim", "fear" if t < T["spucken"] else "pain", t=t)
    # front crowd (big), spitting / laughing
    for i, (x, face) in enumerate(((60, 1), (1060, -1))):
        P = stand(x, 1700, face)
        P = shift_pose(P, 0, 5 * math.sin(t * 9 + i))
        s += '<g transform="translate(%s 1700) scale(1.3) translate(%s -1700)">%s</g>' % (f(x), f(-x), character(P, face, "crowd", "grin", t=t))
    hv = V["head"]
    s += spit(t, 180, 1050, hv[0], hv[1] + 20, T["spucken"], 0.6, 1)
    over = pop_text("SIE LACHEN", 540, 1560, 110, t, T["lachen"], "#ff2a3d", glow=True)
    return s, (cx - 40, 1050, 1.1 + 0.04 * u), over


def shot_drums(t, t0, t1):
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#bg)"></rect>'
    beat = (t * 6) % 1
    P = stand(540, 1500, 1)
    a = math.sin(t * 6 * 2 * math.pi)
    P["elbow"] = (500, 1170); P["hand"] = (470, 1080 - 50 * a)
    P["elbow2"] = (600, 1170); P["hand2"] = (640, 1080 + 50 * a)
    s += character(P, 1, "exec", "stern", hat="cap", t=t)
    s += drum(540, 1200, 1.1, t, beat)
    for hx, hy in (P["hand"], P["hand2"]):
        s += '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#e8dcc8" stroke-width="8" stroke-linecap="round"></line>' % (f(hx), f(hy), f(hx + (540 - hx) * 0.8), f(1100))
    over = pop_text("TROMMELN", 540, 1600, 120, t, T["trommeln"], "#fff", glow=True)
    return s, (540, 1150, 1.3 + 0.2 * math.sin(t * 12) * 0.05), over


def stairs(x, y):
    o = []
    for i in range(8):
        o.append('<rect x="%s" y="%s" width="%s" height="40" fill="url(#xWood)" stroke="#1a0e06" stroke-width="2"></rect>' % (f(x + i * 50), f(y - i * 40 - 40), f(400 - i * 50)))
    return "".join(o)


def shot_steps(t, t0, t1):
    u = t - t0
    s = paris_bg(t)
    s += crowd_row(t, 1450, 1.0, xs=[-200, 0, 200])
    s += '<rect x="560" y="1000" width="900" height="500" fill="url(#xWood)" stroke="#ff2d55" stroke-width="2"></rect>'
    s += stairs(160, 1320)
    k = clamp((t - T["du_steigst"]) / (T["binden"] - T["du_steigst"]))
    x = lerp(200, 560, k); y = lerp(1320, 1000, k)
    P = stand(x, y, 1)
    P = shift_pose(P, 0, -10 * abs(math.sin(t * 8)))
    s += character(P, 1, "victim", "fear", t=t)
    G = stand(x - 120, y + 50, 1)
    s += character(G, 1, "exec", "stern", hat="hood", t=t)
    # the guillotine waiting on the platform
    s += '<g transform="translate(560 0) scale(0.75) translate(0 333)">%s</g>' % (guillotine_frame(t).split('</rect>', 1)[1] + lunette_top(0) + blade(BLADE_REST, 0.5, t))
    over = pop_text("DIE STUFEN", 540, 1600, 110, t, T["stufen"], "#fff")
    return s, (x + 120, y - 250, 1.0), over


def shot_bascule(t, t0, t1):
    k = ease(clamp((t - T["kippt"] + 0.25) / 0.45))
    ang = lerp(0, -90, k)
    s = scaffold_scene(t, victim_on_plank(t, "victim", "fear", angle=ang), 0.0, BLADE_REST, 0.3)
    # executioner strapping
    E = stand(980, PLAT, -1)
    E["elbow"] = (930, PLAT - 280); E["hand"] = (870, PLAT - 260)
    s += character(E, -1, "exec", "stern", hat="hood", t=t)
    over = pop_text("DAS BRETT KIPPT", 540, 1600, 110, t, T["kippt"] - 0.1, "#ff2a3d", glow=True)
    return s, (640, 700, 1.0), over


def shot_lunette(t, t0, t1):
    u = t - t0
    lk = clamp((t - T["holzring"] + 0.1) / 0.3)
    s = scaffold_scene(t, victim_on_plank(t, "victim", "fear"), lk, BLADE_REST, 0.0)
    over = pop_text("HOLZRING", 540, 1600, 120, t, T["holzring"], "#fff", glow=True)
    return s, (380, 900, 2.6 + 0.1 * u), over


def shot_blade_look(t, t0, t1):
    u = t - t0
    s = scaffold_scene(t, victim_on_plank(t, "victim", "fear"), 1.0, BLADE_REST, 1.0)
    over = pop_text("40 KG STAHL", 540, 1600, 130, t, T["kilo"] - 0.2, "#c8d0dc", glow=True)
    return s, (390, lerp(700, -40, ease(clamp(u / 0.8))), 2.0), over


def shot_rope(t, t0, t1):
    u = t - t0
    s = scaffold_scene(t, victim_on_plank(t, "victim", "fear"), 1.0, BLADE_REST, 0.8)
    E = stand(560, PLAT, -1)
    k = ease(clamp((t - T["seil"]) / 0.4))
    E["elbow"] = (520, PLAT - 330); E["hand"] = (lerp(500, 470, k), lerp(PLAT - 360, PLAT - 420, k))
    s += character(E, -1, "exec", "stern", hat="hood", t=t)
    s += '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#c8a060" stroke-width="5"></line>' % (UP2 + 13, PLAT - 520, f(E["hand"][0]), f(E["hand"][1]))
    cam = (470, 560, 1.4) if t < T["das_fallbeil"] else (470, 200 - 60 * (t - T["das_fallbeil"]), 1.6)
    return s, cam, ""


def shot_drop(t, t0, t1):
    if t >= T["hit"]:
        # never show the result: black + flash + text
        k = t - T["hit"]
        s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#000"></rect>'
        over = '<rect width="1080" height="1920" fill="#fff" opacity="%s"></rect>' % f(clamp(1 - k / 0.12))
        over += pop_text("< 1 SEKUNDE", 540, 960, 150, t, T["hit"] + 0.15, "#ff2a3d", "Anton", glow=True)
        return s, (540, 960, 1.0), over
    fall = clamp((t - T["drop"]) / (T["hit"] - T["drop"]))
    y = lerp(BLADE_REST, LY - 40, fall * fall)
    s = scaffold_scene(t, victim_on_plank(t, "victim", "scream"), 1.0, y, 0.0)
    if fall > 0:
        s += '<rect x="%s" y="%s" width="%s" height="%s" fill="#fff" opacity="0.25"></rect>' % (UP1, f(BLADE_REST - 200), UP2 - UP1, f(y - BLADE_REST + 120))
    return s, (390, lerp(380, 640, fall), 1.5), ""


def shot_counter(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#050203"></rect>'
    k = ease(clamp((t - T["zehntausend"] + 0.3) / 1.4))
    n = int(k * 100)
    for i in range(n):
        x = 90 + (i % 10) * 100; y = 300 + (i // 10) * 120
        s += '<g opacity="0.85"><circle cx="%s" cy="%s" r="18" fill="#ff2d55"></circle><path d="M %s %s q 32 -50 64 0 Z" fill="#ff2d55"></path></g>' % (
            x, y, x - 32, y + 58)
    num = int(k * 10000)
    over = ('<g filter="url(#glowBig)">%s</g>' % txt("{:,}".format(num).replace(",", ".") + ("+" if k >= 1 else ""), 540, 1600, 200, "#fff", "Anton", stroke=14))
    return s, (540, 900, 1.0), over


def queen(t, x, y, face=1):
    P = stand(x, y, face)
    o = character(P, face, "woman", "stern", t=t, dress=True)
    hx, hy = P["head"]
    o = ('<ellipse cx="%s" cy="%s" rx="62" ry="88" fill="#8a7a8a" stroke="#ff2d55" stroke-width="3"></ellipse>' % (f(hx - 14 * face), f(hy - 50))) + o
    o += '<path d="M %s %s l 12 -40 l 14 26 l 14 -34 l 14 34 l 14 -26 l 12 40 Z" fill="#e8b060"></path>' % (f(hx - 45), f(hy - 150))
    return o


def shot_queen(t, t0, t1):
    u = t - t0
    s = paris_bg(t, dim=0.3)
    s += queen(t, 540, 1200, -1)
    over = pop_text("MARIE ANTOINETTE", 540, 1580, 100, t, T["koenigin"] - 0.1, "#fff", "Anton", glow=True)
    return s, (540, 820, 1.25 + 0.05 * u), over


def shot_robespierre(t, t0, t1):
    u = t - t0
    s = paris_bg(t, moon=False)
    s += flag(700, 1050, t, 0.9)
    R = stand(480, 1200, 1)
    k = 0.5 + 0.5 * math.sin(t * 4)
    R["elbow"] = (540, 880); R["hand"] = (lerp(600, 640, k), lerp(760, 700, k))
    s += character(R, 1, "judge", "stern", t=t)
    hx, hy = R["head"]
    s += '<path d="M %s %s q 30 30 0 70" stroke="#e8e0e0" stroke-width="16" fill="none" stroke-linecap="round"></path>' % (f(hx - 46), f(hy - 30))  # queue
    s += '<path d="M %s %s l 150 0 l -20 -30 l -110 0 Z" fill="#2a4a8a"></path>' % (f(hx - 70), f(hy - 60))
    s += '<rect x="280" y="980" width="300" height="220" fill="url(#xWood)" stroke="#ff2d55" stroke-width="3"></rect>'
    s += '<path d="M 300 1000 L 560 1180" stroke="#c8202d" stroke-width="18"></path>'
    s += crowd_row(t, 1500, 1.0, xs=[-100, 120, 900, 1100])
    over = pop_text("ROBESPIERRE", 540, 1600, 120, t, T["robespierre"] - 0.05, "#ff2a3d", "Pirata One", glow=True)
    return s, (520, 900, 1.15 + 0.04 * u), over


def shot_end(t, t0, t1):
    """'Am Ende liegt er genau hier' -> same picture as the hook (loop)."""
    u = t - t0
    s = hook_world(t, "victim")
    over = pop_text("GENAU HIER.", 540, 1580, 110, t, T["hier"], "#ff2a3d", glow=True, dur=T["auf2"] - T["hier"] + 0.2)
    k = ease(clamp(u / 1.2))
    if t < T["auf2"]:
        cam = (lerp(560, 380, k), lerp(600, 880, k), lerp(1.0, 2.2, k))
    else:
        cam = (320, 900, 2.4 + 0.3 * clamp((t - T["auf2"]) / (t1 - T["auf2"])))
    over += pop_text("FOLGE FÜR TEIL 7", 540, 1760, 54, t, T["korb2"] - 0.6, "#fff")
    return s, cam, over


SHOTS = [
    (0.0, shot_hook), (T["das_ist"] - 0.1, shot_title), (T["paris"] - 0.1, shot_paris), (T["revolution"] - 0.25, shot_revolution),
    (T["wort"] - 0.25, shot_neighbor), (T["prozess"] - 0.15, shot_tribunal), (T["morgen"] - 0.2, shot_cart),
    (T["trommeln"] - 0.1, shot_drums), (T["du_steigst"] - 0.1, shot_steps), (T["das_brett"] - 0.1, shot_bascule),
    (T["hals"] - 0.15, shot_lunette), (T["ueber"] - 0.1, shot_blade_look), (T["henker"] - 0.15, shot_rope),
    (T["drop"] - 0.5, shot_drop), (T["ueber2"] - 0.1, shot_counter), (T["sogar"] - 0.1, shot_queen),
    (T["und_der"] - 0.05, shot_robespierre), (T["am_ende"] - 0.1, shot_end),
]
