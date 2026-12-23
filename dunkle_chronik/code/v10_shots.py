
# ================= Unter dem Schiff (keelhauling) shots — x-ray style =================
KEY = {w.lower() for w in ["Meer", "UNTER", "Schiff", "hindurch", "hindurchgezogen", "Marine", "Jahrhundert", "Offizier", "widersprochen",
                           "Hände", "links", "rechts", "Stoß", "Eiskaltes", "schwarz", "unten", "Tiefer", "tiefer", "Schiffsboden",
                           "Muscheln", "Messer", "Luft", "Zehn", "Zwanzig", "Dreißig", "Lunge", "brennt", "schreien", "Wasser", "oben",
                           "hustest", "lebst", "noch", "Befehl", "einmal", "Schlimmste", "Regeln", "dreihundert", "wieder", "spannt"]}
CHUNKS = make_chunks()

SEA = 620            # waterline
DECK = 400
HULL = [(40, DECK), (1010, 800), (820, 1000), (540, 1010)]   # right half bezier (mirrored)


def bez(p0, p1, p2, p3, k):
    a = (1 - k) ** 3; b = 3 * (1 - k) ** 2 * k; c = 3 * (1 - k) * k * k; d = k ** 3
    return (a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1])


def hull_pts(n=60):
    """outline from left deck corner down to keel and up to the right deck corner."""
    left = [bez((40, DECK), (70, 800), (260, 1000), (540, 1010), i / n) for i in range(n + 1)]
    right = [bez((540, 1010), (820, 1000), (1010, 800), (1040, DECK), i / n) for i in range(1, n + 1)]
    return left + right


HP = hull_pts()


def _off(pts, d):
    out = []
    for i, p in enumerate(pts):
        a = pts[max(0, i - 1)]; b = pts[min(len(pts) - 1, i + 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]
        L = math.hypot(tx, ty) or 1
        nx, ny = -ty / L, tx / L          # outward (left of travel = outside for this orientation)
        out.append((p[0] + nx * d, p[1] + ny * d))
    return out


ROPE = [p for p in _off(HP, 70)]
ROPE_UW = [p for p in ROPE if p[1] >= SEA]
# cumulative length for param
_cum = [0.0]
for a, b in zip(ROPE_UW, ROPE_UW[1:]):
    _cum.append(_cum[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
RLEN = _cum[-1]


def rope_at(s):
    """s 0..1 along the underwater part of the rope (left surface -> under keel -> right surface). returns point + tangent."""
    d = clamp(s) * RLEN
    for i in range(len(_cum) - 1):
        if _cum[i + 1] >= d:
            k = (d - _cum[i]) / max(1e-6, _cum[i + 1] - _cum[i])
            a, b = ROPE_UW[i], ROPE_UW[i + 1]
            return (lerp(a[0], b[0], k), lerp(a[1], b[1], k)), (b[0] - a[0], b[1] - a[1])
    a, b = ROPE_UW[-2], ROPE_UW[-1]
    return b, (b[0] - a[0], b[1] - a[1])


def hull(t, barn=1.0):
    d = "M %s %s " % HP[0] + " ".join("L %s %s" % (f(x), f(y)) for x, y in HP[1:]) + " Z"
    o = ['<path d="%s" fill="url(#xWood)" stroke="#ff2d55" stroke-width="3"></path>' % d]
    for k in range(1, 9):   # planks
        sub = [p for p in _off(HP, -k * 30) if p[1] > DECK + 10]
        o.append('<path d="M %s" stroke="#2a1608" stroke-width="3" fill="none" opacity="0.7"></path>' % " L ".join("%s %s" % (f(x), f(y)) for x, y in sub))
    o.append('<rect x="20" y="%s" width="1040" height="26" fill="#3a2010" stroke="#ff2d55" stroke-width="2"></rect>' % (DECK - 26))
    for x in range(40, 1060, 60):
        o.append('<rect x="%s" y="%s" width="10" height="40" fill="#3a2010"></rect>' % (x, DECK - 66))
    o.append('<rect x="20" y="%s" width="1040" height="10" fill="#4a2a14"></rect>' % (DECK - 70))
    # gun ports
    for x in range(140, 980, 120):
        o.append('<rect x="%s" y="%s" width="44" height="34" fill="#0a0406" stroke="#c0a060" stroke-width="2"></rect>' % (x, DECK + 70))
    # barnacles on the underwater part
    if barn > 0:
        r = random.Random(11)
        for i, (x, y) in enumerate(_off(HP, 6)):
            if y < SEA + 40:
                continue
            for j in range(2):
                bx = x + r.uniform(-14, 14); by = y + r.uniform(-6, 10)
                s = r.uniform(7, 15)
                o.append('<path d="M %s %s l %s %s l %s %s Z" fill="#cfd6d8" stroke="#6a7a80" stroke-width="1.5" opacity="%s"></path>' % (
                    f(bx - s), f(by), f(s), f(s * 1.4), f(s), f(-s * 1.4), f(barn)))
    return "".join(o)


def masts(t):
    o = []
    for x, h in ((300, 760), (620, 900), (880, 640)):
        o.append('<rect x="%s" y="%s" width="18" height="%s" fill="#3a2010" stroke="#ff2d55" stroke-width="2"></rect>' % (x - 9, DECK - 70 - h, h))
        for k, w in ((0.25, 300), (0.6, 340)):
            yy = DECK - 70 - h * (1 - k)
            o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#3a2010" stroke-width="10"></line>' % (x - w / 2, f(yy), x + w / 2, f(yy)))
            bill = 14 * math.sin(t * 1.5 + x)
            o.append('<path d="M %s %s Q %s %s %s %s L %s %s Q %s %s %s %s Z" fill="#d8ccb4" opacity="0.85" stroke="#8a7a60" stroke-width="2"></path>' % (
                x - w / 2 + 10, f(yy + 6), x, f(yy + 30 + bill), x + w / 2 - 10, f(yy + 6), x + w / 2 - 20, f(yy + h * 0.3), x, f(yy + h * 0.3 + 20 + bill), x - w / 2 + 20, f(yy + h * 0.3)))
    # Dutch flag
    fx, fy = 620, DECK - 70 - 900
    w = 10 * math.sin(t * 4)
    for i, c in enumerate(("#c8202d", "#f2f2f2", "#2a4a9a")):
        o.append('<path d="M %s %s q 40 %s 90 0 l 0 22 q -50 %s -90 0 Z" fill="%s"></path>' % (fx + 9, f(fy + i * 22), f(w), f(-w), c))
    return "".join(o)


def sea_bg(t, night=True):
    r = random.Random(5)
    o = ['<rect x="-1500" y="-2000" width="4080" height="%s" fill="url(#xSky)"></rect>' % (2000 + SEA)]
    for i in range(80):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-500, 1600)), f(r.uniform(-900, SEA - 80)), f(r.uniform(0.8, 2)), f(r.uniform(0.2, 0.7))))
    o.append('<circle cx="180" cy="-60" r="130" fill="#ff2d55" opacity="0.08" filter="url(#xBlur14)"></circle><circle cx="180" cy="-60" r="56" fill="#f2e6e6"></circle>')
    o.append('<rect x="-1500" y="%s" width="4080" height="3000" fill="url(#xDeep)"></rect>' % SEA)
    for i in range(8):   # light shafts
        x = -100 + i * 170 + 40 * math.sin(t * 0.5 + i)
        o.append('<path d="M%s %s L %s %s L %s 2200 L %s 2200 Z" fill="#7fd0ff" opacity="0.04"></path>' % (f(x), SEA, f(x + 50), SEA, f(x + 220), f(x + 100)))
    for i in range(50):
        x = r.uniform(-300, 1400); y0 = r.uniform(SEA, 2000)
        y = SEA + (y0 - SEA - t * 25 * r.uniform(0.5, 1.5)) % (2000 - SEA)
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#9fdcff" opacity="0.22"></circle>' % (f(x), f(y), f(r.uniform(1, 3))))
    return "".join(o)


def sea_top(t, op=0.3):
    d = "M-1500 %s " % SEA + " ".join("L %s %s" % (x, f(SEA + 7 * math.sin(x / 45 + t * 3))) for x in range(-600, 1700, 30)) + " L 2600 2600 L -1500 2600 Z"
    line = "M-600 %s " % SEA + " ".join("L %s %s" % (x, f(SEA + 7 * math.sin(x / 45 + t * 3))) for x in range(-600, 1700, 30))
    return '<path d="%s" fill="#06223a" opacity="%s"></path><path d="%s" fill="none" stroke="#bfe8ff" stroke-width="4" opacity="0.8"></path>' % (d, f(op), line)


def rope_line(k_left=1.0, k_right=1.0, glow=0.0):
    """the keel rope: left deck -> down -> under keel -> up -> right deck."""
    n = len(ROPE)
    pts = ROPE
    o = []
    mid = n // 2
    segL = pts[:mid + 1]; segR = pts[mid:][::-1]
    for seg, k in ((segL, k_left), (segR, k_right)):
        m = max(2, int(len(seg) * clamp(k)))
        if k <= 0:
            continue
        sub = seg[:m]
        d = "M %s" % " L ".join("%s %s" % (f(x), f(y)) for x, y in sub)
        if glow > 0:
            o.append('<path d="%s" stroke="#ff2a3d" stroke-width="14" fill="none" opacity="%s" filter="url(#glow)"></path>' % (d, f(glow)))
        o.append('<path d="%s" stroke="#d8b070" stroke-width="6" fill="none" stroke-dasharray="14 5"></path>' % d)
    # rope from deck corners down to the waterline start points
    return "".join(o)


def sailor_body(t, expr="scream", flail=1.0):
    """x-ray sailor with tied hands above the head; hands at (0,0)."""
    P = stand(0, 330 + 230, 1)
    P = {k: (v[0], v[1] - 330 - 230 + 330) for k, v in P.items()}   # hands area near 0
    P["hand"] = (6, 0); P["hand2"] = (-6, 4)
    P["elbow"] = (24, 70); P["elbow2"] = (-18, 74)
    kk = math.sin(t * 9) * flail
    P["knee"] = (P["knee"][0] + 18 * kk, P["knee"][1]); P["ankle"] = (P["ankle"][0] + 30 * kk, P["ankle"][1])
    P["knee2"] = (P["knee2"][0] - 18 * kk, P["knee2"][1]); P["ankle2"] = (P["ankle2"][0] - 30 * kk, P["ankle2"][1])
    body = character(P, 1, "victim", expr, hat="cap", t=t)
    body += '<circle cx="0" cy="2" r="12" fill="none" stroke="#d8b070" stroke-width="6"></circle>'
    return body, P


def sailor_at(t, s, expr="scream", flail=1.0, bub=True, lung=0.0):
    (x, y), (tx, ty) = rope_at(s)
    a = math.degrees(math.atan2(tx, -ty))
    body, P = sailor_body(t, expr, flail)
    o = '<g transform="translate(%s %s) rotate(%s)">%s' % (f(x), f(y), f(a), body)
    if lung > 0:
        nx, ny = P["neck"]; hx, hy = P["hip"]
        o += '<ellipse cx="%s" cy="%s" rx="38" ry="52" fill="#ff2a3d" opacity="%s" filter="url(#glowBig)"></ellipse>' % (
            f(nx + 4), f(ny + 70), f(lung * (0.55 + 0.35 * math.sin(t * 12))))
    o += '</g>'
    hx, hy = P["head"]
    ar = math.radians(a)
    gx = x + hx * math.cos(ar) - hy * math.sin(ar); gy = y + hx * math.sin(ar) + hy * math.cos(ar)
    if bub:
        o += bubbles(t, gx + 10, gy, 14, 5, 25, 260)
    return o, (gx, gy), (x, y)


def world(t, s=None, expr="scream", flail=1.0, lung=0.0, rope_k=(1, 1), rope_glow=0.0, deck="", bub=True, barn=1.0):
    o = sea_bg(t) + masts(t) + hull(t, barn) + rope_line(rope_k[0], rope_k[1], rope_glow) + deck
    head = None
    if s is not None:
        so, head, hands = sailor_at(t, s, expr, flail, bub, lung)
        o += so
    o += sea_top(t, 0.28)
    return o, head


def crew(t, x, face, kind="exec", expr="stern", hat="hood", pose_=None):
    P = pose_ or stand(x, DECK - 26, face)
    return character(P, face, kind, expr, hat=hat, t=t)


# --------------------------- shots ---------------------------
HOOK_S = 0.5     # under the keel


def shot_hook(t, t0, t1):
    s_ = HOOK_S - 0.03 + 0.06 * clamp(t / 3.8)
    w, head = world(t, s_, "scream")
    (x, y), _ = rope_at(s_)
    k = ease(clamp((t - T["unter0"] + 0.15) / 0.8))
    z = lerp(2.5, 1.0, k)
    cx = lerp(x, 540, k); cy = lerp(y - 60, 640, k)
    over = pop_text("UNTER DEM SCHIFF!", 540, 1650, 110, t, T["unter0"] - 0.05, "#ff2a3d", glow=True)
    sh = 6 * math.sin(t * 43) * (1 - k)
    return w, (cx + sh, cy, z), over


def path_arrow(t, k):
    """animated dotted travel path along the rope."""
    pts = ROPE_UW[:max(2, int(len(ROPE_UW) * clamp(k)))]
    d = "M %s" % " L ".join("%s %s" % (f(x), f(y + 0)) for x, y in pts)
    o = '<path d="%s" stroke="#ff2a3d" stroke-width="8" fill="none" stroke-dasharray="4 16" stroke-linecap="round" filter="url(#glow)"></path>' % d
    if k > 0.05:
        (x, y), (tx, ty) = rope_at(clamp(k))
        a = math.degrees(math.atan2(ty, tx))
        o += '<g transform="translate(%s %s) rotate(%s)"><path d="M 0 0 L -30 -18 L -30 18 Z" fill="#ff2a3d"></path></g>' % (f(x), f(y), f(a))
    return o


def shot_question(t, t0, t1):
    u = t - t0
    k = clamp((t - T["hindurchgezogen"] + 0.4) / 1.3)
    w, _ = world(t, None)
    w += path_arrow(t, k)
    return w, (540, 560, 0.98), ""


def shot_navy(t, t0, t1):
    u = t - t0
    w, _ = world(t, None, barn=0.0)
    w += sea_top(t, 0.75)
    over = pop_text("HOLLAND · MARINE", 540, 1500, 100, t, T["hollaendische"], "#fff", dur=T["siebzehntes"] - T["hollaendische"])
    over += pop_text("17. JAHRHUNDERT", 540, 1500, 120, t, T["siebzehntes"], "#ff2a3d", glow=True)
    return w, (560, 120 + 20 * u, 0.85), over


def shot_officer(t, t0, t1):
    u = t - t0
    deck = crew(t, 360, 1, "victim", "fear", "cap")
    O = stand(700, DECK - 26, -1)
    O["elbow"] = (640, DECK - 280); O["hand"] = (560, DECK - 300)
    deck += character(O, -1, "judge", "stern", hat="cap", t=t)
    w, _ = world(t, None, deck=deck)
    over = stamp_red("WIDERSPROCHEN", t, T["widersprochen"] - 0.05, 1520, 100, 720)
    return w, (540, DECK - 250, 2.0), over


def shot_bind(t, t0, t1):
    u = t - t0
    kl = clamp((t - T["links"] + 0.3) / 0.6); kr = clamp((t - T["rechts"] + 0.3) / 0.6)
    glow = 0.6 + 0.4 * math.sin(t * 8)
    if t < T["links"] - 0.3:
        # hands being tied on deck
        P = stand(540, DECK - 26, 1)
        P["elbow"] = (566, DECK - 250); P["hand"] = (548, DECK - 340); P["elbow2"] = (520, DECK - 250); P["hand2"] = (536, DECK - 336)
        deck = character(P, 1, "victim", "fear", hat="cap", t=t)
        deck += '<circle cx="542" cy="%s" r="14" fill="none" stroke="#d8b070" stroke-width="7"></circle>' % (DECK - 338)
        E = stand(650, DECK - 26, -1); E["hand"] = (575, DECK - 330 + 8 * math.sin(t * 10)); E["elbow"] = (620, DECK - 260)
        deck += character(E, -1, "exec", "stern", hat="hood", t=t)
        w, _ = world(t, None, deck=deck, rope_k=(0, 0))
        return w, (580, DECK - 230, 2.1), pop_text("GEFESSELT", 540, 1560, 120, t, T["haende"] - 0.1, "#ff2a3d", glow=True)
    w, _ = world(t, None, rope_k=(kl, kr), rope_glow=glow * 0.8)
    over = pop_text("LINKS", 300, 1500, 100, t, T["links"] - 0.05, "#fff", glow=True)
    over += pop_text("RECHTS", 780, 1500, 100, t, T["rechts"] - 0.05, "#fff", glow=True)
    over += pop_text("UNTER DEM SCHIFF", 540, 1640, 96, t, T["unter1"], "#ff2a3d", glow=True)
    return w, (540, 600, 0.95), over


def shot_push(t, t0, t1):
    k = clamp((t - T["stoss"] + 0.05) / 0.45)
    vx = lerp(130, 40, k); vy = lerp(DECK - 26, SEA + 60, k * k)
    P = stand(vx, vy, -1)
    P["elbow"] = (vx - 10, vy - 260); P["hand"] = (vx - 4, vy - 340); P["elbow2"] = (vx + 10, vy - 255); P["hand2"] = (vx + 2, vy - 335)
    vic = rot(character(P, -1, "victim", "scream" if k > 0 else "fear", hat="cap", t=t), vx, vy - 200, -70 * k)
    E = stand(270, DECK - 26, -1)
    E["elbow"] = (220, DECK - 260); E["hand"] = (lerp(200, 150, clamp((t - T["stoss"] + 0.2) / 0.2)), DECK - 250)
    deck = character(E, -1, "exec", "stern", hat="hood", t=t)
    w, _ = world(t, None, deck=deck + (vic if k < 0.85 else ""))
    w += splash(t, 40, SEA, T["stoss"] + 0.35)
    over = pop_text("DER STOSS!", 540, 1560, 130, t, T["stoss"] - 0.05, "#ff2a3d", glow=True)
    return w, (200, 420, 1.6), over


def shot_cold(t, t0, t1):
    u = t - t0
    s_ = 0.03 + 0.05 * u / (t1 - t0)
    w, head = world(t, s_, "scream")
    (x, y), _ = rope_at(s_)
    over = '<rect width="1080" height="1920" fill="#4aa0ff" opacity="%s"></rect>' % f(0.18 * (1 - clamp((t - t0) / 1.2)))
    over += pop_text("EISKALT", 540, 1580, 140, t, T["eiskaltes"] - 0.05, "#9fdcff", glow=True, dur=T["schwarz"] - T["eiskaltes"] - 0.1)
    over += dark(0.8 * clamp((t - T["schwarz"]) / 0.4))
    return w, (x + 40, y - 40, 2.3), over


def shot_down(t, t0, t1):
    u = t - t0
    s_ = 0.08 + 0.24 * ease(u / (t1 - t0))
    w, head = world(t, s_, "fear")
    (x, y), _ = rope_at(s_)
    depth = 2 + 10 * ease(u / (t1 - t0))
    over = ('<g transform="translate(940 1100)"><rect x="-14" y="-360" width="28" height="720" rx="14" fill="#0a1424" stroke="#9fdcff" stroke-width="3"></rect>'
            '<circle cx="0" cy="%s" r="20" fill="#ff2a3d" filter="url(#glow)"></circle><text x="-40" y="%s" font-family="Anton" font-size="52" text-anchor="end" fill="#9fdcff">%dm</text></g>') % (
        f(-340 + 680 * (depth - 2) / 10), f(-320 + 680 * (depth - 2) / 10), int(depth))
    over += pop_text("TIEFER", 470, 1600, 120, t, T["tiefer0"], "#fff", glow=True, dur=T["tiefer1"] - T["tiefer0"] - 0.6)
    over += pop_text("IMMER TIEFER", 470, 1600, 110, t, T["tiefer1"] - 0.3, "#ff2a3d", glow=True)
    return w, (x + 20, y - 80, 1.7), over


def shot_hull(t, t0, t1):
    u = t - t0
    s_ = 0.36 + 0.1 * u / (t1 - t0)
    w, head = world(t, s_, "fear")
    (x, y), _ = rope_at(s_)
    gl = clamp((t - T["scharf"]) / 0.3)
    if gl > 0:   # sharp glints on the barnacles
        r = random.Random(int(t * 6))
        for i in range(8):
            px, py = HP[r.randint(30, 90)]
            if py > SEA:
                w += impact_star(px, py + 8, 0.6 * gl, 26)
    over = pop_text("MUSCHELN", 540, 1600, 130, t, T["muscheln"] - 0.05, "#cfd6d8", glow=True, dur=T["scharf"] - T["muscheln"])
    over += pop_text("SCHARF WIE MESSER", 540, 1600, 100, t, T["scharf"] - 0.05, "#ff2a3d", glow=True)
    z = 2.4 + 0.3 * ease(u / (t1 - t0))
    return w, (x - 30, y - 150, z), over


def shot_breath(t, t0, t1):
    u = t - t0
    s_ = 0.46 + 0.05 * u / (t1 - t0)
    w, head = world(t, s_, "fear", flail=0.3, bub=False)
    (x, y), _ = rope_at(s_)
    air = 1 - clamp((t - T["du_haeltst"]) / (T["deine"] + 0.6 - T["du_haeltst"]))
    sec = 0
    for key, v in (("zehn", 10), ("zwanzig", 20), ("dreissig", 30)):
        if t >= T[key] - 0.05:
            sec = v
    over = bar("LUFT", 240, 1700, 600, air, "#5ab0ff")
    if sec:
        over += '<g transform="translate(540 1520)"><rect x="-150" y="-78" width="300" height="110" rx="14" fill="#000" opacity="0.6" stroke="#9fdcff" stroke-width="4"></rect><text x="0" y="14" font-family="Anton" font-size="84" text-anchor="middle" fill="#9fdcff">0:%02d</text></g>' % sec
    return w, (x + 10, y - 120, 2.6), over


def shot_lung(t, t0, t1):
    u = t - t0
    s_ = 0.51 + 0.06 * u / (t1 - t0)
    scream = t >= T["schreien"] - 0.1
    w, head = world(t, s_, "scream", flail=1.4, lung=clamp((t - T["deine"]) / 0.4), bub=False)
    (x, y), _ = rope_at(s_)
    if scream:
        w += bubbles(t, head[0], head[1] + 20, 30, 9, 50, 420, T["schreien"] - 0.1, T["wasser1"] + 1.0)
    over = '<rect width="1080" height="1920" fill="#ff0030" opacity="%s"></rect>' % f(0.10 * (0.5 + 0.5 * math.sin(t * 20)))
    over += bar("LUFT", 240, 1700, 600, 0.06 * (1 - u / (t1 - t0)), "#5ab0ff")
    over += pop_text("DIE LUNGE BRENNT", 540, 1560, 110, t, T["brennt"] - 0.1, "#ff2a3d", glow=True, dur=T["schreien"] - T["brennt"])
    over += pop_text("NUR WASSER", 540, 1560, 120, t, T["wasser1"] - 0.1, "#9fdcff", glow=True)
    sh = 8 * math.sin(t * 47)
    return w, (x + sh, y - 120, 2.4), over


def shot_up(t, t0, t1):
    u = t - t0
    k = ease(clamp((t - T["reisst"]) / (T["oben"] - T["reisst"] + 0.05)))
    s_ = lerp(0.6, 1.0, k)
    w, head = world(t, s_, "scream", flail=1.6)
    (x, y), _ = rope_at(s_)
    w += splash(t, x, SEA, T["oben"])
    if t >= T["oben"]:   # out of the water, hanging at the surface
        pass
    over = pop_text("NACH OBEN!", 540, 1600, 120, t, T["reisst"], "#fff", glow=True)
    return w, (lerp(x, 900, k * 0.5), lerp(y - 80, 600, k * 0.6), lerp(1.9, 1.4, k)), over


def shot_cough(t, t0, t1):
    u = t - t0
    # hanging on the rope at the surface, right side of the ship
    hx, hy = 1105, SEA + 40
    body, P = sailor_body(t, "pain" if int(t * 3) % 2 else "scream", 0.3)
    w, _ = world(t, None, deck="")
    w += '<g transform="translate(%s %s) rotate(%s)">%s</g>' % (f(hx), f(hy - 330), f(-8 + 4 * math.sin(t * 2)), body)
    w += '<path d="M %s %s L %s %s" stroke="#d8b070" stroke-width="6"></path>' % (f(hx), f(hy - 330), 1040, DECK)
    w += sea_top(t, 0.6)
    # cough spray
    for c in (T["hustest"], T["hustest"] + 0.45):
        k = t - c
        if 0 <= k < 0.5:
            r = random.Random(int(c * 10))
            hxx, hyy = hx + 20, hy - 330 + P["head"][1] + 10
            for i in range(10):
                a = math.radians(r.uniform(-40, 30)); v = r.uniform(150, 320)
                w += '<circle cx="%s" cy="%s" r="5" fill="#bfe8ff" opacity="%s"></circle>' % (f(hxx + math.cos(a) * v * k), f(hyy + math.sin(a) * v * k + 300 * k * k), f(1 - k / 0.5))
    over = pop_text("DU LEBST…", 540, 1580, 120, t, T["lebst"] - 0.05, "#fff", glow=True, dur=T["noch0"] - T["lebst"] + 0.05)
    over += pop_text("NOCH.", 540, 1580, 150, t, T["noch0"], "#ff2a3d", glow=True)
    return w, (1060, SEA - 160, 2.0), over


def shot_again(t, t0, t1):
    u = t - t0
    O = stand(560, DECK - 26, -1)
    shout = t >= T["noch1"] - 0.1
    O["elbow"] = (500, DECK - 300); O["hand"] = (430 if shout else 470, DECK - 380 if shout else DECK - 300)
    deck = character(O, -1, "judge", "scream" if shout else "stern", hat="cap", t=t)
    w, _ = world(t, None, deck=deck)
    over = pop_text("„NOCH EINMAL!“", 540, 1560, 140, t, T["noch1"] - 0.05, "#ff2a3d", "Pirata One", glow=True)
    z = 2.4 if not shout else 2.4 + 0.5 * ease(clamp((t - T["noch1"]) / 0.3))
    return w, (560, DECK - 250, z), over


def shot_rules(t, t0, t1):
    u = t - t0
    w = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#060204"></rect>'
    over = pop_text("DAS SCHLIMMSTE?", 540, 560, 120, t, T["schlimmste"] - 0.1, "#fff", glow=True)
    if t >= T["regeln"] - 0.3:
        k = back_out(clamp((t - T["regeln"] + 0.3) / 0.3))
        over += ('<g transform="translate(540 1000) scale(%s) rotate(-3)"><rect x="-300" y="-240" width="600" height="480" fill="#d8c49a" stroke="#6a4a2a" stroke-width="6"></rect>'
                 '<text x="0" y="-160" font-family="Pirata One" font-size="64" text-anchor="middle" fill="#3a1a0a">Artikelbrief</text>'
                 '<text x="0" y="-100" font-family="Pirata One" font-size="40" text-anchor="middle" fill="#3a1a0a">der Marine</text>%s</g>') % (
            f(k), "".join('<line x1="-240" y1="%s" x2="%s" y2="%s" stroke="#5a3a1a" stroke-width="5" opacity="0.5"></line>' % (-40 + i * 40, 240 - (i % 3) * 60, -40 + i * 40) for i in range(6)))
        over += '<g transform="translate(540 1000) rotate(-3)"><rect x="-260" y="30" width="520" height="56" fill="none" stroke="#ff2a3d" stroke-width="6" opacity="%s"></rect></g>' % f(clamp((t - T["regeln"]) / 0.3))
    if t >= T["dreihundert"] - 0.2:
        n = int(300 * ease(clamp((t - T["dreihundert"] + 0.2) / 1.0)))
        over += '<g transform="translate(540 1600)"><text x="0" y="0" font-family="Anton" font-size="150" text-anchor="middle" fill="#ff2a3d" filter="url(#glowBig)">%d JAHRE</text></g>' % n
    return w, (540, 960, 1.0), over


def shot_loop(t, t0, t1):
    # thrown in again, then back to the opening picture under the keel
    if t < T["meer_end"] + 0.4:
        k = clamp((t - t0) / (T["meer_end"] + 0.4 - t0))
        vx = lerp(110, 40, k); vy = lerp(DECK - 26, SEA + 60, k * k)
        P = stand(vx, vy, -1)
        P["elbow"] = (vx - 10, vy - 260); P["hand"] = (vx - 4, vy - 340); P["elbow2"] = (vx + 10, vy - 255); P["hand2"] = (vx + 2, vy - 335)
        vic = rot(character(P, -1, "victim", "scream", hat="cap", t=t), vx, vy - 200, -70 * k)
        w, _ = world(t, None, deck=vic if k < 0.85 else "")
        w += splash(t, 40, SEA, T["meer_end"])
        return w, (200, 440, 1.5), ""
    k = clamp((t - T["meer_end"] - 0.4) / (t1 - T["meer_end"] - 0.4))
    s_ = HOOK_S - 0.08 + 0.05 * k
    w, head = world(t, s_, "scream", rope_glow=0.7 if t > T["spannt"] else 0.0)
    (x, y), _ = rope_at(s_)
    return w, (x, y - 60, lerp(2.2, 2.5, ease(k))), pop_text("UND WIEDER…", 540, 1650, 110, t, T["spannt"], "#ff2a3d", glow=True)


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["hollaendische"] - 0.1, shot_navy), (T["du_hast"] - 0.1, shot_officer),
    (T["sie_fesseln"] - 0.1, shot_bind), (T["dann0"] - 0.1, shot_push), (T["eiskaltes"] - 0.1, shot_cold), (T["das_seil"] - 0.1, shot_down),
    (T["ueber"] - 0.1, shot_hull), (T["du_haeltst"] - 0.1, shot_breath), (T["deine"] - 0.1, shot_lung), (T["dann1"] - 0.1, shot_up),
    (T["hustest"] - 0.3, shot_cough), (T["und_dann"] - 0.1, shot_again), (T["schlimmste"] - 0.15, shot_rules), (T["sie_end"] - 0.1, shot_loop),
]
