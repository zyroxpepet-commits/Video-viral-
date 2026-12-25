
# ================= Vierteilung shots — x-ray style =================
KEY = {w.lower() for w in ["Pferde", "Seile", "MITTE", "gevierteilt", "Paris", "1757", "König", "töten", "Seil", "Arm", "Bein",
                           "Pferd", "Norden", "Süden", "Osten", "Westen", "Peitsche", "ziehen", "Arme", "Beine", "gestreckt",
                           "Menge", "schreit", "weiter", "Schlimmste", "Damiens", "Stunde", "schafften", "nicht", "frische", "wieder"]}
CHUNKS = make_chunks()

GY = 1400                 # ground
BY = 1300                 # body axis (lying)
FX = 800
VSC = 1.15
HZ = GY - 450          # horizon                  # feet anchor (body lies head left)
HL = [(-96, GY + 330), (-10, GY - 300)]      # near (big, low), far (small, high)      # left horses (pull arms)
HR = [(1056, GY + 330), (970, GY - 300)]      # right horses (pull legs)
DEFS13 = ('<defs><linearGradient id="vNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#04061a"></stop><stop offset="1" stop-color="#26306a"></stop></linearGradient>'
          '<radialGradient id="vTorch" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ff7a2a" stop-opacity="0.4"></stop><stop offset="1" stop-color="#ff7a2a" stop-opacity="0"></stop></radialGradient></defs>')


def to_world(p):
    return (FX + p[1] * VSC, BY - p[0] * VSC)


def victim_pose(t, k=0.0, flail=0.0):
    """local (standing) pose, arms overhead; k = stretch 0..1."""
    P = stand(0, 0, 1)
    w = math.sin(t * 9) * flail
    P["elbow"] = (14 + 4 * w, -470 - 40 * k); P["hand"] = (18, -560 - 80 * k)
    P["elbow2"] = (-6, -466 - 40 * k); P["hand2"] = (-4, -552 - 80 * k)
    P["knee"] = (6 + 4 * w, -100 + 20 * k); P["ankle"] = (10, -6 + 70 * k)
    P["knee2"] = (-10, -100 + 20 * k); P["ankle2"] = (-16, -6 + 70 * k)
    P["neck"] = (4, -370 - 10 * k); P["shoulder"] = (2, -352 - 10 * k); P["head"] = (10 + 2 * w, -430 - 14 * k)
    return P


def victim(t, k=0.0, expr="scream", flail=0.6):
    P = victim_pose(t, k, flail)
    return '<g transform="translate(%s %s) scale(%s) rotate(-90)">%s</g>' % (FX, BY, VSC, character(P, 1, "victim", expr, t=t)), P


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
    g.append('<path d="M 128 -268 C 150 -240 150 -200 140 -180" stroke="#8a5a2a" stroke-width="12" fill="none" stroke-linecap="round"></path>')
    g.append('<path d="M 140 -200 L -125 -205" stroke="#c8903a" stroke-width="6" fill="none"></path>')
    if run > 0.3:   # steam breath
        k = (t * 2) % 1
        g.append('<circle cx="%s" cy="%s" r="%s" fill="#cfd6ff" opacity="%s"></circle>' % (f(280 + 40 * k), f(-290 - 10 * k), f(8 + 14 * k), f(0.35 * (1 - k))))
    rot = -18 * rear
    inner = "".join(g)
    o = '<g transform="translate(%s %s) scale(%s %s) rotate(%s -60 0)">%s</g>' % (f(x), f(y), f(face * s), f(s), f(rot), inner)
    if dark > 0:
        o = '<g opacity="%s">%s</g>' % (f(1 - dark * 0.4), o)
    return o


def harness_pt(x, y, face, s=1.0, rear=0.0):
    return (x - face * 125 * s, y - 205 * s + 10 * rear * s)


def rope(p, q, taut=1.0, glow=0.0, t=0.0):
    sag = 40 * (1 - taut) + 3 * math.sin(t * 30) * taut
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + sag
    o = ''
    if glow > 0:
        o += '<path d="M%s %s Q %s %s %s %s" stroke="#ff2a3d" stroke-width="16" fill="none" opacity="%s" filter="url(#glow)"></path>' % (f(p[0]), f(p[1]), f(mx), f(my), f(q[0]), f(q[1]), f(glow))
    o += '<path d="M%s %s Q %s %s %s %s" stroke="#d8b070" stroke-width="7" fill="none" stroke-dasharray="16 5"></path>' % (f(p[0]), f(p[1]), f(mx), f(my), f(q[0]), f(q[1]))
    return o


def square(t, torch=1.0):
    r = random.Random(5)
    o = [DEFS13, '<rect x="-1500" y="-1500" width="4080" height="%s" fill="url(#vNight)"></rect>' % (1500 + HZ)]
    for i in range(60):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-800, 1900)), f(r.uniform(-600, 700)), f(r.uniform(0.8, 2)), f(r.uniform(0.2, 0.7))))
    # Paris houses (tall, narrow, mansard roofs)
    for i, x in enumerate(range(-900, 2000, 150)):
        hgt = 420 + (i * 53) % 160
        y0 = HZ
        o.append('<path d="M%s %s L %s %s L %s %s L %s %s L %s %s Z" fill="#0e0a14" stroke="#ff2d55" stroke-width="1.5"></path>' % (
            x, y0, x, y0 - hgt, x + 20, y0 - hgt - 50, x + 120, y0 - hgt - 50, x + 140, y0 - hgt))
        o.append('<rect x="%s" y="%s" width="140" height="%s" fill="#0e0a14"></rect>' % (x, y0 - hgt, hgt))
        for wy in range(int(y0 - hgt + 30), int(y0 - 40), 80):
            for wx in (x + 25, x + 85):
                lit = r.random() < 0.3
                o.append('<rect x="%s" y="%s" width="28" height="42" fill="%s"></rect>' % (wx, wy, "#ffb347" if lit else "#1a1424"))
    o.append('<rect x="-1500" y="%s" width="4080" height="2000" fill="#2a2030"></rect>' % (HZ))
    o.append(cobbles(HZ, GY + 900, -1000, 2100, 4))
    o.append('<rect x="-1500" y="%s" width="4080" height="2000" fill="#06081a" opacity="0.25"></rect>' % (HZ))
    for tx in (-500, 540, 1580):
        o.append('<circle cx="%s" cy="%s" r="380" fill="url(#vTorch)" opacity="%s"></circle>' % (tx, HZ - 40, f(torch * (0.85 + 0.15 * math.sin(t * 11 + tx)))))
        o.append('<rect x="%s" y="%s" width="16" height="200" fill="#3a2010"></rect>' % (tx - 8, HZ - 220))
        o.append(flames(tx, HZ - 220, 44, 90, t, tx))
    # low scaffold the victim lies on
    o.append('<rect x="%s" y="%s" width="900" height="46" fill="#5a3a1a" stroke="#ff2d55" stroke-width="2"></rect>' % (FX - 760, BY + 40))
    return "".join(o)


def scene(t, k=0.0, pull=0.0, taut=1.0, rear=0.0, expr="scream", flail=0.8, glow=0.0, horses=True, rope_on=(1, 1, 1, 1), torch=1.0):
    o = square(t, torch)
    vic, P = victim(t, k, expr, flail)
    ends = [to_world(P["hand"]), to_world(P["hand2"]), to_world(P["ankle"]), to_world(P["ankle2"])]
    hs = []
    for i, (hx, hy) in enumerate(HL):
        s = 1.25 if i == 0 else 0.8
        hs.append((hx, hy, -1, s, i))
    for i, (hx, hy) in enumerate(HR):
        s = 1.25 if i == 0 else 0.8
        hs.append((hx, hy, 1, s, i))
    def H(idx):
        hx, hy, face, s_, i = hs[idx]
        return horse(hx + 30 * pull * face, hy, face, t + idx * 0.37, pull, rear * (1 if i == 0 else 0.6), s_, dark=0.2 if i else 0) if horses else ""
    def R(n, idx):
        hx, hy, face, s_, i = hs[idx]
        return rope(harness_pt(hx + 30 * pull * face, hy, face, s_, rear), ends[n], taut, glow, t + n) if rope_on[n] else ""
    # ends: 0 hand (far side), 1 hand2, 2 ankle, 3 ankle2 ; hs: 0 L near, 1 L far, 2 R near, 3 R far
    o += H(1) + H(3) + R(0, 1) + R(2, 3)
    o += vic
    o += R(1, 0) + R(3, 2) + H(0) + H(2)
    return o, P


def limb_world(P, key):
    return to_world(P[key])


def head_world(P):
    return to_world(P["head"])


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    pull = 0.5 + 0.5 * clamp(t / 2)
    w, P = scene(t, 0.25 + 0.15 * math.sin(t * 3) ** 2, pull, 1.0, rear=0.6 + 0.4 * math.sin(t * 4), expr="scream", flail=1.4, glow=0.5)
    hx, hy = head_world(P)
    k = ease(clamp((t - T["vier1"] + 0.2) / 0.7))
    m = clamp((t - T["mitte"] + 0.1) / 0.3)
    z = lerp(0.95, 0.62, k)
    cx = lerp(hx - 40, 470, k); cy = lerp(hy + 140, BY + 60, k)
    if m > 0:
        z = lerp(0.62, 1.5, ease(m)); cx = lerp(470, hx + 160, ease(m)); cy = lerp(BY + 60, hy - 30, ease(m))
    over = ""
    if t < T["und0"] - 0.1:
        over += txt("VIER PFERDE", 540, 1600, 130, "#fff", "Anton", stroke=14)
    over += pop_text("DU IN DER MITTE!", 540, 1640, 120, t, T["und0"] - 0.1, RED, glow=True)
    sh = 7 * math.sin(t * 43)
    return w, (cx + sh, cy, z), over


def shot_question(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w, P = scene(t, 0.2, 0.25, 0.85, rear=0.2, expr="fear", flail=0.5)
    over = pop_text("GEVIERTEILT?", 540, 1640, 130, t, T["gevierteilt"] - 0.1, RED, glow=True)
    return w, (470, BY + 60, 0.62 + 0.05 * u), over


def shot_paris(t, t0, t1):
    u = t - t0
    w = square(t)
    # Notre-Dame silhouette
    nx, ny = 540, GY - 260
    nd = ('<g fill="#0a0812" stroke="#ff2d55" stroke-width="2.5">'
          '<rect x="%s" y="%s" width="120" height="520"></rect><rect x="%s" y="%s" width="120" height="520"></rect>'
          '<rect x="%s" y="%s" width="140" height="380"></rect></g>'
          '<circle cx="%s" cy="%s" r="46" fill="#1a1424" stroke="#ff2d55" stroke-width="3"></circle>') % (
        nx - 200, ny - 520, nx + 80, ny - 520, nx - 70, ny - 380, nx, ny - 260)
    for dx in (-200, 80):
        for i in range(3):
            nd += '<rect x="%s" y="%s" width="26" height="70" rx="13" fill="#ffb347" opacity="0.6"></rect>' % (nx + dx + 20 + i * 32, ny - 460)
    w += nd
    over = pop_text("PARIS", 540, 1560, 150, t, T["paris"] - 0.05, "#fff", glow=True)
    over += pop_text("1757", 540, 1700, 120, t, T["jahr"] - 0.05, RED, glow=True)
    return w, (540, ny - 260 - 20 * u, 0.95 + 0.04 * u), over


def shot_king(t, t0, t1):
    u = t - t0
    w = square(t)
    P = stand(640, GY - 200, -1)
    w += character(P, -1, "judge", "fear", t=t)
    hx, hy = P["head"]
    w += '<path d="M%s %s l 0 -40 l 15 20 l 15 -30 l 15 30 l 15 -20 l 0 40 Z" fill="#ffb21a" stroke="#7a4a00" stroke-width="2"></path>' % (f(hx - 30), f(hy - 40))
    V = stand(330, GY - 200, 1)
    lunge = ease(clamp((t - T["koenig"] + 0.4) / 0.5))
    V["elbow"] = (380 + 40 * lunge, GY - 500); V["hand"] = (430 + 80 * lunge, GY - 560 + 40 * lunge)
    w += character(V, 1, "victim", "stern", t=t)
    kx, ky = V["hand"]
    w += '<path d="M%s %s l 60 -10 l -6 12 Z" fill="#d8dde8" stroke="#6a6e7c" stroke-width="2"></path>' % (f(kx), f(ky))
    over = stamp_red("KÖNIGSMORD", t, T["toeten"] - 0.1, 1640, 120, 720)
    return w, (490, GY - 470, 1.25), over


def ring(x, y, r_, s, t, t0):
    if t < t0:
        return ""
    k = back_out(clamp((t - t0) / 0.25))
    return ('<g transform="translate(%s %s) scale(%s)"><circle cx="0" cy="0" r="%s" fill="none" stroke="#ff2a3d" stroke-width="8" filter="url(#glow)"></circle>%s</g>') % (
        f(x), f(y), f(k), r_, txt(s, 0, -r_ - 24, 60, "#fff", "Anton", stroke=8))


def shot_tie(t, t0, t1):
    ra = clamp((t - T["arm"] + 0.5) / 0.4); rl = clamp((t - T["bein"] + 0.5) / 0.4)
    w, P = scene(t, 0.0, 0.0, 0.3, expr="fear", flail=0.3, rope_on=(ra > 0, ra > 0, rl > 0, rl > 0), horses=False)
    ha = to_world(P["hand"]); an = to_world(P["ankle"])
    w += ring(ha[0], ha[1], 70, "ARM", t, T["arm"] - 0.1)
    w += ring(an[0], an[1], 70, "BEIN", t, T["bein"] - 0.1)
    return w, (470, BY - 40, 1.1), pop_text("EIN SEIL AN JEDES GLIED", 540, 1660, 86, t, T["sie_binden"], "#fff", glow=True)


def compass(t, t0s):
    o = '<g transform="translate(540 1560)"><circle cx="0" cy="0" r="120" fill="#000" opacity="0.55" stroke="#fff" stroke-width="3"></circle>'
    for (lab, ang, key) in (("N", -90, "norden"), ("S", 90, "sueden"), ("O", 0, "osten"), ("W", 180, "westen")):
        if t >= T[key] - 0.1:
            k = back_out(clamp((t - T[key] + 0.1) / 0.25))
            a = math.radians(ang)
            o += '<g transform="scale(%s)"><line x1="0" y1="0" x2="%s" y2="%s" stroke="#ff2a3d" stroke-width="10" filter="url(#glow)"></line>%s</g>' % (
                f(k), f(math.cos(a) * 95), f(math.sin(a) * 95), txt(lab, math.cos(a) * 150, math.sin(a) * 150 + 22, 64, "#fff", "Anton", stroke=6))
    return o + '</g>'


def shot_dirs(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w, P = scene(t, 0.05, 0.15, 0.7, rear=0.3 * math.sin(t * 3) ** 2, expr="fear", flail=0.5)
    over = pop_text("4 PFERDE", 540, 1330, 100, t, T["pferd"] - 0.1, "#fff", glow=True)
    over += compass(t, t0)
    return w, (470, BY + 60, 0.62 + 0.03 * u), over


def shot_whip(t, t0, t1):
    crack = clamp((t - T["peitsche"] + 0.15) / 0.2)
    w, P = scene(t, 0.08, 0.2, 0.75, rear=0.8 * crack, expr="fear", flail=0.6)
    E = stand(560, GY + 520, 1)
    E["elbow"] = (600, GY + 160); E["hand"] = (lerp(540, 650, crack), lerp(GY + 30, GY + 210, crack))
    w += character(E, -1, "exec", "stern", t=t)
    hx, hy = E["hand"]
    tipx, tipy = lerp(hx - 120, hx + 380, crack), lerp(hy - 380, hy - 200, crack)
    w += '<path d="M%s %s Q %s %s %s %s" stroke="#ffd27a" stroke-width="9" fill="none" filter="url(#glow)" stroke-linecap="round"></path>' % (f(hx), f(hy), f((hx + tipx) / 2 + 80), f(min(hy, tipy) - 120), f(tipx), f(tipy))
    if 0 < crack < 1 or abs(t - T["peitsche"]) < 0.15:
        w += impact_star(tipx, tipy, 1.0, 50)
    over = pop_text("PEITSCHE!", 540, 1640, 150, t, T["peitsche"] - 0.1, RED, glow=True)
    return w, (640, GY + 160, 0.78), over


def shot_pull(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    k = 0.25 + 0.75 * ease(u)
    w, P = scene(t, k, 1.0, 1.0, rear=0.15, expr="scream", flail=1.6, glow=0.4 + 0.4 * math.sin(t * 10) ** 2)
    hx, hy = head_world(P)
    cam = (470, BY + 60, 0.62)
    if t >= T["arme"] - 0.15:
        ha = to_world(P["hand"])
        cam = (ha[0] + 120, ha[1] - 60, 1.3)
    if t >= T["beine"] - 0.15:
        an = to_world(P["ankle"])
        cam = (an[0] - 100, an[1] - 60, 1.3)
    if t >= T["gestreckt"] - 0.2:
        cam = (470, BY + 40, 0.8)
    over = pop_text("SIE ZIEHEN!", 540, 1640, 130, t, T["ziehen0"] - 0.1, RED, glow=True, dur=T["arme"] - T["ziehen0"] - 0.2)
    over += pop_text("GESTRECKT!", 540, 1640, 150, t, T["gestreckt"] - 0.1, RED, glow=True)
    over += bar("ZUG", 240, 1760, 600, k, RED)
    sh = 8 * math.sin(t * 45)
    return w, (cam[0] + sh, cam[1], cam[2]), over


def shot_crowd(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w, P = scene(t, 1.0, 1.0, 1.0, expr="scream", flail=1.2, glow=0.5)
    w += crowd_bank(t, [x for x in range(-700, 1900, 160)], GY + 760, 1.1, True, True, True, 7)
    elapsed = int(lerp(5, 40, ease(u)))
    over = pop_text("DIE MENGE SCHREIT", 540, 1560, 100, t, T["menge"] - 0.1, "#fff", glow=True, dur=T["ziehen1"] - T["menge"])
    over += pop_text("UND WEITER…", 540, 1560, 120, t, T["weiter0"] - 0.2, RED, glow=True)
    over += '<g transform="translate(540 1720)"><rect x="-170" y="-80" width="340" height="110" rx="14" fill="#000" opacity="0.6" stroke="#fff" stroke-width="3"></rect>%s</g>' % txt("0:%02d MIN" % elapsed, 0, 8, 80, "#fff", "Anton", stroke=0)
    return w, (470, BY + 260, 0.6 + 0.04 * u), over


def shot_twist(t, t0, t1):
    u = t - t0
    inner = ('<text x="0" y="-330" font-family="Pirata One" font-size="60" text-anchor="middle" fill="#ffb21a">Paris, 28. März 1757</text>')
    if t >= T["damiens"] - 0.3:
        inner += txt("ROBERT-FRANÇOIS", 0, -200, 64, "#fff", "Anton", stroke=0) + txt("DAMIENS", 0, -110, 110, RED, "Anton", stroke=0)
    if t >= T["stunde"] - 0.2:
        mins = int(lerp(0, 60, ease(clamp((t - T["stunde"] + 0.2) / 0.8))))
        inner += '<g transform="translate(0 60)"><circle cx="0" cy="0" r="90" fill="none" stroke="#fff" stroke-width="6"></circle>'
        a = math.radians(-90 + mins * 6)
        inner += '<line x1="0" y1="0" x2="%s" y2="%s" stroke="#ff2a3d" stroke-width="8" stroke-linecap="round"></line><line x1="0" y1="0" x2="0" y2="-50" stroke="#fff" stroke-width="6"></line></g>' % (f(math.cos(a) * 75), f(math.sin(a) * 75))
        inner += txt("ÜBER 1 STUNDE", 0, 230, 76, "#fff", "Anton", stroke=0)
    if t >= T["schafften"] - 0.1:
        inner += txt("ES KLAPPTE NICHT", 0, 330, 64, "#ffb21a", "Anton", stroke=0)
    w = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#060204"></rect>'
    over = pop_text("DAS SCHLIMMSTE?", 540, 420, 110, t, T["schlimmste"] - 0.1, "#fff", glow=True) if t < T["damiens"] - 0.3 else ""
    return w, (540, 960, 1.0), over + (card(t, T["damiens"] - 0.4, inner, "historischer Bericht") if t >= T["damiens"] - 0.4 else "")


def shot_loop(t, t0, t1):
    loop_t = T["wieder"] - 0.05
    if t >= loop_t:
        return shot_hook(t - loop_t, 0, 1)
    k = clamp((t - t0) / (T["und_w"] - t0))
    w = square(t)
    vic, P = victim(t, 0.6, "pain", 0.3)
    w += vic
    # fresh horses being led in
    for i, (hx, hy) in enumerate(HL):
        w += horse(hx - 500 * (1 - k), hy, -1, t + i, 0.6 * (1 - k), 0, 1.0 if i == 0 else 0.86, 0.5 if i else 0)
    for i, (hx, hy) in enumerate(HR):
        w += horse(hx + 500 * (1 - k), hy, 1, t + i, 0.6 * (1 - k), 0, 1.0 if i == 0 else 0.86, 0.5 if i else 0)
    over = pop_text("FRISCHE PFERDE", 540, 1640, 120, t, T["frische"] - 0.1, RED, glow=True)
    return w, (470, BY + 60, 0.62), over


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["paris"] - 0.1, shot_paris), (T["du_hast"] - 0.1, shot_king),
    (T["sie_binden"] - 0.1, shot_tie), (T["jedes"] - 0.1, shot_dirs), (T["dann"] - 0.1, shot_whip), (T["die_pferde"] - 0.1, shot_pull),
    (T["menge"] - 0.1, shot_crowd), (T["und_das"] - 0.1, shot_twist), (T["sie_holten"] - 0.1, shot_loop),
]
