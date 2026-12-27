
# ================= Säcken shots =================
KEY = {w.lower() for w in ["Sack", "Schlange", "SACK", "SINKT", "WASSER", "gesäckt", "Deutschland", "1700", "Vater", "getötet", "Strafe", "Ledersack", "Tiere", "Hund", "Hahn", "zugenäht", "dunkel", "Luft", "Fluss", "hinein", "Wasser", "bellt", "flattert", "kriecht", "Bein", "trittst", "schreist", "niemand", "still", "Fischer", "Niemand", "überlebt", "Schlimmste", "wirklich", "Säcken"]}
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



# ---------------- animals ----------------
def snake(t, x, y, s=1.0, glow=0.0, ph=0.0, L=260):
    pts = []
    for i in range(24):
        u = i / 23
        pts.append((x + (u - 0.5) * L, y + 26 * math.sin(u * 9 + t * 5 + ph)))
    d = "M %s" % " L ".join("%s %s" % (f(px), f(py)) for px, py in pts)
    o = '<g transform="translate(%s %s) scale(%s) translate(%s %s)">' % (f(x), f(y), f(s), f(-x), f(-y))
    if glow > 0:
        o += '<path d="%s" stroke="#ff2a3d" stroke-width="40" fill="none" opacity="%s" filter="url(#glow)" stroke-linecap="round"></path>' % (d, f(glow))
    o += '<path d="%s" stroke="#2f7a2a" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>' % d
    o += '<path d="%s" stroke="#a8e070" stroke-width="5" fill="none" stroke-dasharray="6 12" stroke-linecap="round"></path>' % d
    hx, hy = pts[-1]
    o += '<ellipse cx="%s" cy="%s" rx="22" ry="15" fill="#2f7a2a" stroke="#a8e070" stroke-width="2"></ellipse>' % (f(hx + 10), f(hy))
    o += '<circle cx="%s" cy="%s" r="4.5" fill="#ffd21a"></circle>' % (f(hx + 16), f(hy - 6))
    if math.sin(t * 9 + ph) > 0:
        o += '<path d="M%s %s l 22 0 l 6 -6 M %s %s l 6 6" stroke="#ff2a3d" stroke-width="3" fill="none"></path>' % (f(hx + 30), f(hy + 3), f(hx + 52), f(hy + 3))
    return o + '</g>'


def dog(t, x, y, s=1.0, bark=0.0, face=1):
    m = 6 * bark * max(0, math.sin(t * 22))
    g = ('<ellipse cx="0" cy="0" rx="62" ry="34" fill="#8a5a32" stroke="#ff4d6d" stroke-width="3"></ellipse>'
         '<path d="M -50 20 l -8 40 M -25 25 l -2 38 M 30 25 l 2 38 M 50 20 l 8 40" stroke="#6a4224" stroke-width="12" stroke-linecap="round"></path>'
         '<path d="M -58 -10 q -30 -30 -24 -50" stroke="#8a5a32" stroke-width="10" fill="none" stroke-linecap="round"></path>'
         '<ellipse cx="70" cy="-28" rx="30" ry="24" fill="#8a5a32" stroke="#ff4d6d" stroke-width="3"></ellipse>'
         '<path d="M 92 -26 l 26 4 l -2 %s l -24 0 Z" fill="#8a5a32" stroke="#ff4d6d" stroke-width="2"></path>'
         '<path d="M 58 -48 q -10 20 4 32" fill="#5a3418"></path>'
         '<circle cx="80" cy="-34" r="5" fill="#fff"></circle><circle cx="81" cy="-34" r="2.5" fill="#000"></circle>'
         '<circle cx="118" cy="-22" r="5" fill="#1a0a0a"></circle>') % f(12 + m)
    return '<g transform="translate(%s %s) scale(%s %s)">%s</g>' % (f(x), f(y), f(s * face), f(s), g)


def rooster(t, x, y, s=1.0, flap=0.0, face=1):
    a = 30 * flap * math.sin(t * 25)
    g = ('<path d="M -40 -10 q -60 -40 -50 -90 q 20 30 40 40 q -10 -40 10 -70 q 10 40 30 70 Z" fill="#2a3a8a" stroke="#ff4d6d" stroke-width="2"></path>'
         '<ellipse cx="0" cy="0" rx="46" ry="36" fill="#c86a2a" stroke="#ff4d6d" stroke-width="3"></ellipse>'
         '<g transform="rotate(%s -5 -10)"><path d="M -5 -10 q -40 -10 -50 30 q 30 -5 50 -10 Z" fill="#a84a1a" stroke="#ff4d6d" stroke-width="2"></path></g>'
         '<path d="M 30 -20 q 10 -40 28 -46 q 14 6 10 30 Z" fill="#c86a2a" stroke="#ff4d6d" stroke-width="2"></path>'
         '<path d="M 46 -66 q 4 -16 10 -4 q 4 -14 10 0 q 6 -10 8 6 Z" fill="#ff2a3d"></path>'
         '<path d="M 68 -50 l 16 6 l -16 6 Z" fill="#ffb21a"></path><path d="M 62 -38 q 4 14 -4 16" fill="#ff2a3d"></path>'
         '<circle cx="60" cy="-52" r="4" fill="#fff"></circle><circle cx="61" cy="-52" r="2" fill="#000"></circle>'
         '<path d="M -10 34 l -4 30 l -10 6 M 14 34 l 2 30 l 10 6" stroke="#ffb21a" stroke-width="5" fill="none"></path>') % f(a)
    return '<g transform="translate(%s %s) scale(%s %s)">%s</g>' % (f(x), f(y), f(s * face), f(s), g)


# ---------------- sack ----------------
SACK_D = "M -230 -300 C -250 -100 -260 120 -210 260 C -150 330 150 330 210 260 C 260 120 250 -100 230 -300 C 120 -330 -120 -330 -230 -300 Z"


def sack(t, x, y, s=1.0, animals=("snake", "dog", "hahn"), sewn=1.0, snake_glow=0.0, expr="scream", chaos=0.0, alpha=0.32, sway=0.0, rot=0.0,
         snake_up=0.0, bub=True, dead=False):
    """translucent (x-ray) leather sack with the victim and animals inside; centre (x,y)."""
    o = ['<g transform="translate(%s %s) rotate(%s) scale(%s)">' % (f(x), f(y), f(rot + 4 * math.sin(t * 3) * sway), f(s))]
    o.append('<path d="%s" fill="#ff2d55" opacity="0.35" filter="url(#glow)"></path>' % SACK_D)
    o.append('<path d="%s" fill="#6a4426" opacity="0.55"></path>' % SACK_D)
    # victim (curled, facing right)
    P = curled(-40, 90, 1, math.sin(t * 7) * (1.2 * chaos + 0.3))
    o.append(character(P, 1, "victim", "dead" if dead else expr, t=t))
    if "dog" in animals:
        o.append(dog(t, -120, 210, 0.95, chaos, 1))
    if "hahn" in animals:
        o.append(rooster(t, 140, 200, 0.95, chaos, -1))
    if "snake" in animals:
        sy = lerp(-170, 120, 1 - snake_up)
        o.append(snake(t, 235, -70, 1.1, snake_glow, 0.0, -230))
    o.append('<path d="%s" fill="#a87a4a" opacity="%s"></path>' % (SACK_D, f(alpha)))
    o.append('<path d="%s" fill="none" stroke="#e0a860" stroke-width="10"></path>' % SACK_D)
    o.append('<path d="%s" fill="none" stroke="#ff4d6d" stroke-width="3"></path>' % SACK_D)
    if sewn > 0:
        n = int(18 * clamp(sewn))
        for i in range(n):
            xx = -220 + i * 25
            o.append('<path d="M %s -322 l 12 26" stroke="#f2e6c8" stroke-width="5" stroke-linecap="round"></path>' % xx)
    o.append('</g>')
    out = "".join(o)
    hx, hy = P["head"]
    ar = math.radians(rot)
    gx = x + s * (hx * math.cos(ar) - hy * math.sin(ar)); gy = y + s * (hx * math.sin(ar) + hy * math.cos(ar))
    if bub:
        out += bubbles(t, x + 60 * s, y - 300 * s, 18, 3, 120 * s, 260)
    return out, (gx, gy)


def ring(x, y, r_, label, t, t0, col="#ff2a3d"):
    if t < t0:
        return ""
    k = back_out(clamp((t - t0) / 0.25))
    return ('<g transform="translate(%s %s) scale(%s)"><circle cx="0" cy="0" r="%s" fill="none" stroke="%s" stroke-width="8" filter="url(#glow)"></circle>%s</g>') % (
        f(x), f(y), f(k), r_, col, txt(label, 0, -r_ - 22, 54, "#fff", "Anton", stroke=8))


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    sink = ease(clamp((t - T["sinkt"] + 0.15) / 1.2))
    x, y = 540, 1150 + 420 * sink
    w = underwater(t)
    sg = clamp((t - T["schlange0"] + 0.15) / 0.25) * (0.6 + 0.4 * math.sin(t * 16))
    so, head = sack(t, x, y, 1.35, snake_glow=sg, chaos=1.0, sway=1.0)
    w += so + surface(t, 0.2)
    z = lerp(1.5, 1.05, ease(clamp((t - T["sack0"]) / 1.4)))
    cx, cy = head[0] + 60, head[1] + 120
    if sink > 0:
        cx = lerp(cx, x, sink * 0.5)
    sh = 6 * math.sin(t * 41)
    over = ""
    return w, (cx + sh, cy, z), over


def shot_question(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = underwater(t, 0.8)
    so, head = sack(t, 540, 1300 + 200 * u, 1.0, chaos=0.6, sway=0.6)
    w += so + surface(t, 0.25)
    over = pop_text("GESÄCKT?", 540, 1660, 130, t, T["gesaeckt"] - 0.1, "#9fdcff", glow=True)
    return w, (540, 1150, 0.85 + 0.05 * u), over


def shot_village(t, t0, t1):
    u = t - t0
    w = village(t)
    J = stand(300, 1500, 1)
    pt = ease(clamp((t - T["getoetet"] + 0.3) / 0.3))
    J["elbow"] = (lerp(316, 360, pt), lerp(1230, 1150, pt)); J["hand"] = (lerp(320, 430, pt), lerp(1300, 1120, pt))
    w += character(J, 1, "judge", "stern", t=t)
    V = stand(780, 1500, -1)
    w += character(V, -1, "victim", "fear", t=t)
    over = pop_text("DEUTSCHLAND UM 1700", 540, 1640, 96, t, T["deutschland"] - 0.05, "#fff", glow=True, dur=T["du_hast"] - T["deutschland"])
    over += stamp_red("VATERMORD", t, T["getoetet"] - 0.15, 1640, 130, 680)
    over += pop_text("NUR EINE STRAFE", 540, 560, 100, t, T["strafe"] - 0.3, "#ffb21a", glow=True)
    return w, (560, 1150, 1.05 + 0.03 * u), over


def shot_pack(t, t0, t1):
    w = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#0a0608"></rect><circle cx="540" cy="960" r="760" fill="#3a1a10" opacity="0.7" filter="url(#xBlur14)"></circle>'
    an = []
    if t >= T["hund0"] - 0.15: an.append("dog")
    if t >= T["hahn0"] - 0.15: an.append("hahn")
    if t >= T["schlange1"] - 0.15: an.append("snake")
    so, head = sack(t, 540, 1020, 1.4, animals=tuple(an), sewn=0, chaos=0.3, alpha=0.2, bub=False, expr="fear",
                    snake_glow=0.6 * clamp((t - T["schlange1"] + 0.15) / 0.2))
    w += so
    w += ring(540 - 120 * 1.4, 1020 + 210 * 1.4, 110, "HUND", t, T["hund0"] - 0.1, "#ffb21a")
    w += ring(540 + 140 * 1.4, 1020 + 200 * 1.4, 110, "HAHN", t, T["hahn0"] - 0.1, "#ffb21a")
    w += ring(540 + 190 * 1.4, 1020 - 40 * 1.4, 130, "SCHLANGE", t, T["schlange1"] - 0.1)
    over = pop_text("IN EINEN LEDERSACK", 540, 1700, 96, t, T["ledersack0"] - 0.2, "#fff", glow=True, dur=T["tiere"] - T["ledersack0"])
    over += pop_text("DANN DIE TIERE…", 540, 1700, 100, t, T["tiere"] - 0.15, "#ffb21a", glow=True, dur=T["hund0"] - T["tiere"])
    return w, (540, 980, 1.0), over


def shot_sew(t, t0, t1):
    sew = clamp((t - T["zugenaeht"] + 0.4) / 0.8)
    w = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#0a0608"></rect>'
    so, head = sack(t, 540, 1150, 1.4, sewn=sew, chaos=0.4, alpha=0.32 + 0.5 * clamp((t - T["dunkel"] + 0.2) / 0.6), bub=False, expr="fear")
    w += so
    nx = 540 + 1.4 * (-220 + 25 * 18 * sew)
    if sew < 1:
        w += '<path d="M%s %s l 50 -70" stroke="#e0e4ee" stroke-width="6" stroke-linecap="round"></path>' % (f(nx), f(1150 - 322 * 1.4))
    dk = clamp((t - T["dunkel"] + 0.2) / 0.6)
    over = '<rect width="1080" height="1920" fill="#000" opacity="%s"></rect>' % f(0.55 * dk)
    over += pop_text("ZUGENÄHT", 540, 1640, 130, t, T["zugenaeht"] - 0.1, "#fff", glow=True, dur=T["luft"] - T["zugenaeht"] - 0.2)
    over += pop_text("KAUM LUFT", 540, 1640, 130, t, T["luft"] - 0.15, RED, glow=True)
    z = lerp(1.0, 1.4, ease(clamp((t - t0) / (t1 - t0))))
    return w, (540, lerp(900, 1050, dk), z), over


def shot_throw(t, t0, t1):
    w = bank_scene(t, crowd=True)
    k = clamp((t - T["hinein"] + 0.6) / 0.6)
    if t < T["hinein"] - 0.6:
        walk = clamp((t - t0) / (T["hinein"] - 0.6 - t0))
        x, y = lerp(-300, BANK_X - 120, walk), SURF - 330
        rot = 0
    else:
        x = lerp(BANK_X - 120, 660, k); y = lerp(SURF - 330, SURF + 120, k * k) - 160 * math.sin(math.pi * k)
        rot = lerp(0, 70, k)
    so, head = sack(t, x, y, 0.55, chaos=0.8, sway=1.0, rot=rot, bub=t > T["hinein"])
    w += so + surface(t, 0.3)
    w += splash(t, 660, SURF, T["hinein"] - 0.05)
    over = pop_text("ZUM FLUSS", 540, 1660, 120, t, T["fluss0"] - 0.1, "#9fdcff", glow=True, dur=T["hinein"] - T["fluss0"] - 0.2)
    over += pop_text("HINEIN!", 540, 1660, 150, t, T["hinein"] - 0.1, RED, glow=True)
    return w, (360, SURF - 60, 0.9), over


def shot_chaos(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = underwater(t, 0.9)
    su = clamp((t - T["schlange2"] + 0.2) / (T["bein"] + 0.3 - T["schlange2"]))
    so, head = sack(t, 540, 1150 + 120 * u, 1.55, chaos=1.6, sway=1.5, snake_glow=0.8 * su, snake_up=0.0, expr="scream")
    w += so
    wt = clamp((t - t0) / 1.0)
    w += bubbles(t, 540, 1150 - 380, 40, 8, 200, 380)
    cam = (540, 1150 + 120 * u, 1.0)
    if t >= T["hund1"] - 0.15:
        cam = (540 - 160 * 1.55, 1150 + 120 * u + 200 * 1.55, 1.6)
    if t >= T["hahn1"] - 0.15:
        cam = (540 + 150 * 1.55, 1150 + 120 * u + 190 * 1.55, 1.6)
    if t >= T["schlange2"] - 0.15:
        cam = (540 + 40 * 1.55, 1150 + 120 * u - 60 * 1.55, 1.25)
    over = '<rect width="1080" height="1920" fill="#4aa0ff" opacity="%s"></rect>' % f(0.2 * (1 - wt))
    over += pop_text("WASSER DRINGT EIN!", 540, 1660, 100, t, t0 + 0.1, "#9fdcff", glow=True, dur=T["hund1"] - t0 - 0.3)
    over += pop_text("DIE SCHLANGE!", 540, 1660, 130, t, T["schlange2"] - 0.1, RED, glow=True)
    sh = 8 * math.sin(t * 47)
    return w, (cam[0] + sh, cam[1], cam[2]), over


def shot_scream(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = underwater(t, 0.8)
    so, head = sack(t, 540, 1300, 1.8, chaos=1.4, sway=1.2)
    w += so
    w += bubbles(t, head[0] + 40, head[1], 30, 9, 60, 420)
    over = pop_text("NIEMAND HÖRT DICH", 540, 1660, 110, t, T["niemand0"] - 0.1, "#fff", glow=True)
    return w, (head[0] + 40, head[1] + 160, 1.5 + 0.2 * u), over


def shot_still(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = underwater(t, 0.6 * (1 - u) + 0.15)
    so, head = sack(t, 540, lerp(1500, 1780, ease(u)), 1.1, chaos=lerp(0.6, 0, u), sway=lerp(0.6, 0, u), bub=u < 0.5, dead=t >= T["still"])
    w += so
    over = '<rect width="1080" height="1920" fill="#000" opacity="%s"></rect>' % f(0.4 * u)
    over += pop_text("STILL.", 540, 1660, 140, t, T["still"] - 0.1, "#fff", glow=False)
    return w, (540, 1550, 0.95), over


def shot_morning(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    o = ['<defs><linearGradient id="mSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a5a9a"></stop><stop offset="1" stop-color="#ffb08a"></stop></linearGradient></defs>',
         '<rect x="-1500" y="-1500" width="4080" height="%s" fill="url(#mSky)"></rect>' % (1500 + SURF)]
    o.append('<circle cx="860" cy="%s" r="90" fill="#ffd8a0" opacity="0.9"></circle>' % (SURF - 40))
    o.append('<rect x="-1500" y="%s" width="4080" height="3000" fill="#2a5a7a"></rect>' % SURF)
    for i in range(8):
        o.append('<path d="M %s %s q 60 -10 120 0" stroke="#ffd8b0" stroke-width="4" fill="none" opacity="0.6"></path>' % (f(300 + i * 90 + 30 * math.sin(t + i)), SURF + 30 + i * 40))
    o.append('<path d="M -1500 %s L %s %s L %s 2600 L -1500 2600 Z" fill="#3a2a1a"></path>' % (SURF - 60, BANK_X, SURF - 60, BANK_X - 160))
    o.append('<path d="M -1500 %s L %s %s" stroke="#4a8a3a" stroke-width="14"></path>' % (SURF - 62, BANK_X, SURF - 62))
    pull = ease(clamp((t - T["fischer"] + 0.3) / 1.6))
    sx, sy = lerp(560, BANK_X - 40, pull), lerp(SURF + 60, SURF - 140, pull)
    so, head = sack(t, sx, sy, 0.5, chaos=0, sway=0, bub=False, alpha=0.85, rot=-80, dead=True)
    o.append(so)
    for i, fx in enumerate((BANK_X - 220, BANK_X - 360)):
        P = stand(fx, SURF - 60, 1)
        P["elbow"] = (fx + 40, SURF - 280); P["hand"] = (fx + 80, SURF - 250)
        o.append(character(P, 1, "crowd", "fear", hat="cap", t=t))
        o.append('<path d="M%s %s L %s %s" stroke="#d8b070" stroke-width="6" stroke-dasharray="12 4"></path>' % (fx + 80, SURF - 250, f(sx - 40), f(sy - 100)))
    over = pop_text("AM NÄCHSTEN MORGEN…", 540, 560, 96, t, T["am"] - 0.05, "#fff", glow=True, dur=T["niemand1"] - T["am"])
    over += pop_text("NIEMAND ÜBERLEBT", 540, 1660, 120, t, T["niemand1"] - 0.1, RED, glow=True)
    return "".join(o), (380, SURF - 100, 1.0 + 0.08 * u), over


def shot_twist(t, t0, t1):
    loop_t = T["saecken"] + 0.45
    if t >= loop_t:
        return shot_hook(t - loop_t, 0, 1)
    w = underwater(t, 0.35)
    so, head = sack(t, 540, 1700, 1.0, chaos=0, sway=0, bub=False, dead=True)
    w += so + '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#000" opacity="0.55"></rect>'
    over = pop_text("DAS SCHLIMMSTE?", 540, 560, 110, t, T["schlimmste"] - 0.1, "#fff", glow=True, dur=T["wirklich"] - T["schlimmste"] - 0.2)
    over += pop_text("ES GAB ES WIRKLICH", 540, 560, 100, t, T["wirklich"] - 0.15, "#ffb21a", glow=True)
    over += pop_text("NOCH IM 18. JAHRHUNDERT", 540, 690, 76, t, T["jh"] - 0.1, "#fff", glow=True)
    over += stamp_red("DAS SÄCKEN", t, T["saecken"] - 0.1, 1100, 150, 760)
    return w, (540, 1450, 1.0), over


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["deutschland"] - 0.1, shot_village), (T["sie_stecken"] - 0.1, shot_pack),
    (T["der_sack"] - 0.1, shot_sew), (T["sie_tragen"] - 0.1, shot_throw), (T["das_wasser"] - 0.1, shot_chaos), (T["trittst"] - 0.15, shot_scream),
    (T["nach"] - 0.1, shot_still), (T["am"] - 0.1, shot_morning), (T["und_das"] - 0.1, shot_twist),
]
