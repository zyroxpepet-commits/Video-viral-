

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
