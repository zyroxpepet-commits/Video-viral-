
# ================= Pranger shots (style v3) =================
KEY = {w.lower() for w in ["Brot", "Stadt", "Mittelalter", "Deutschland", "Marktplatz", "Henker", "Halseisen", "Säule", "Pranger",
                           "Schild", "Dieb", "Leute", "lachen", "werfen", "Eier", "Schlamm", "Mist", "wegdrehen", "schützen",
                           "Stundenlang", "Tage", "Steine", "überlebt", "Schlimmste", "ehrlos", "Arbeit", "Zunft", "heiraten",
                           "tot", "gelebt", "heute", "Kommentare", "Dunkle", "Chronik", "Wasserprobe"]}
CHUNKS = make_chunks()

PX, PY = 540, 930            # pillory base
VX, VY = 560, 812            # victim feet on the platform


def scaled(svg, x, y, s):
    return '<g transform="translate(%s %s) scale(%s)">%s</g>' % (f(x), f(y), f(s), svg)


def victim_pose(t=0.0, slump=0.0, jitter=0.0):
    P = stand(VX, VY, -1)
    P["hand"] = (VX - 22, VY - 205); P["hand2"] = (VX - 8, VY - 202)
    P["elbow"] = (VX - 34, VY - 275); P["elbow2"] = (VX + 10, VY - 278)
    if slump:
        P["hip"] = (VX + 6 * slump, VY - 200 + 14 * slump)
        P["knee"] = (VX - 4 + 16 * slump, VY - 102); P["knee2"] = (VX - 18 + 16 * slump, VY - 104)
        P["head"] = (P["head"][0] - 6 * slump, P["head"][1] + 10 * slump)
    if jitter:
        dx = jitter * 7 * math.sin(t * 31)
        P["head"] = (P["head"][0] + dx, P["head"][1] + jitter * 2 * math.sin(t * 23))
    return P


def stains(t, hx, hy):
    o = []
    for ti, kind, dx, dy in THROWS:
        if t >= ti:
            k = t - ti
            if kind == "egg":
                o.append(egg(hx + dx, hy + dy, 0.9, 0, min(1.6, 0.4 + k)))
            else:
                o.append('<path d="M%s %s q 10 -12 22 -3 q 13 -6 15 8 q -5 12 -20 9 q -12 6 -17 -14 Z" fill="#3a2a1a" opacity="0.95"></path>'
                         '<path d="M%s %s l -2 %s" stroke="#3a2a1a" stroke-width="5" stroke-linecap="round"></path>' % (
                             f(hx + dx - 18), f(hy + dy), f(hx + dx), f(hy + dy + 8), f(min(30, 8 + k * 30))))
    return "".join(o)


def victim(t, expr="pain", collar_k=1.0, chain_k=1.0, sign=True, sign_y=0.0, slump=0.0, jitter=0.0, released=False):
    P = victim_pose(t, slump, jitter)
    o = character(P, -1, "victim", expr, t=t)
    nx, ny = P["neck"]
    # rope around wrists
    o += '<path d="M%s %s q 12 8 26 0 M%s %s q 12 8 26 0" stroke="#a08050" stroke-width="5" fill="none"></path>' % (
        f(VX - 30), f(VY - 210), f(VX - 30), f(VY - 200))
    if not released:
        o += collar_detail(nx - 2, ny + 6, collar_k, 0.9)
        if chain_k > 0:
            p0 = (nx - 32, ny + 8)
            p1 = (PX - 30, PY - 706 + 150 + 12)
            q = (lerp(p0[0], p1[0], chain_k), lerp(p0[1], p1[1], chain_k))
            o += chain_links(p0, q, max(2, int(9 * chain_k)), 8)
        o += padlock(nx + 28, ny + 14, 0.75)
    hx, hy = P["head"]
    o += stains(t, hx, hy)
    if sign:
        o += sign_board(VX - 4, 300 + sign_y, "DIEB", -4 + 3 * math.sin(t * 2.1), 1.0)
    return o


def stage(t, moon=True):
    return market(t, moon) + pillory2(PX, PY, t)


def flying(t, t_hit, p0, p1, kind="egg", dur=0.45, arc=160):
    if not (t_hit - dur <= t < t_hit):
        return ""
    k = (t - (t_hit - dur)) / dur
    x = lerp(p0[0], p1[0], k); y = lerp(p0[1], p1[1], k) - arc * 4 * k * (1 - k)
    if kind == "egg":
        return egg(x, y, 1.0, k * 400)
    if kind == "stone":
        return '<g transform="translate(%s %s) rotate(%s)"><path d="M-16 -6 L -6 -16 L 12 -13 L 17 3 L 6 15 L -12 12 Z" fill="#6a6470" stroke="#2a2630" stroke-width="3"></path>' \
               '<path d="M-6 -8 L 6 -6" stroke="#9a94a0" stroke-width="2"></path></g>' % (f(x), f(y), f(k * 300))
    return '<circle cx="%s" cy="%s" r="13" fill="#3a2a1a"></circle><circle cx="%s" cy="%s" r="7" fill="#3a2a1a"></circle>' % (f(x), f(y), f(x - 12), f(y + 5))


def fg_crowd(t, n=5, throw_times=(), seed=3, laugh=False, y=1430, s=1.55):
    """foreground silhouettes (back/side view) at the bottom of the frame, facing the pillory."""
    r = random.Random(seed)
    o = []
    xs = [-60, 170, 420, 700, 930, 1150][:n]
    for i, x in enumerate(xs):
        face = 1 if x < PX else -1
        k = 0.0
        for tt in throw_times:
            if tt - 0.6 <= t < tt + 0.3 and i == (int(tt * 10) % n):
                k = clamp((t - (tt - 0.6)) / 0.55)
        bob = 4 * math.sin(t * 9 + i) if laugh else 0
        P = throw_pose(0, 0, face, k) if k > 0 else stand(0, 0, face)
        if k == 0:
            P["hand"] = (P["hand"][0] + 10 * face, P["hand"][1] - 10)
        P = shift_pose(P, 0, bob)
        kind = "woman" if i % 3 == 1 else "crowd"
        hat = "coif" if kind == "woman" else ("gugel" if i % 2 == 0 else "cap")
        expr = "grin" if (laugh or k > 0) else "stern"
        o.append(scaled(character(P, face, kind, expr, hat=hat, t=t), x, y + r.uniform(-20, 30), s * r.uniform(0.92, 1.08)))
    return "".join(o)


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    s = stage(t) + victim(t, "scream" if t > 0.45 else "fear", jitter=1.0 if t > 0.5 else 0)
    s += flying(t, 0.5, (140, 760), (548, 380), "egg", 0.4, 60)
    return s, (548, 420, 3.4 - 0.4 * ease(t / 0.9))


def bakery_stall(x, y, t, taken=False):
    o = ['<rect x="%s" y="%s" width="300" height="20" fill="url(#xWood)" stroke="#1a0e06" stroke-width="3"></rect>' % (f(x), f(y))]
    o.append('<rect x="%s" y="%s" width="20" height="170" fill="#2a170c"></rect><rect x="%s" y="%s" width="20" height="170" fill="#2a170c"></rect>' % (
        f(x + 10), f(y + 20), f(x + 270), f(y + 20)))
    o.append('<path d="M%s %s L %s %s L %s %s L %s %s Z" fill="#5a1020" stroke="#ff2d55" stroke-width="2" filter="url(#glow)"></path>' % (
        f(x - 20), f(y - 160), f(x + 320), f(y - 160), f(x + 300), f(y - 120), f(x), f(y - 120)))
    for i in range(6):
        o.append('<path d="M%s %s l 28 0 l -14 22 Z" fill="%s"></path>' % (f(x - 20 + i * 57), f(y - 120), "#5a1020" if i % 2 else "#e9dcc4"))
    o.append('<rect x="%s" y="%s" width="8" height="140" fill="#2a170c"></rect><rect x="%s" y="%s" width="8" height="140" fill="#2a170c"></rect>' % (
        f(x - 10), f(y - 125), f(x + 302), f(y - 125)))
    for i, (bx, by) in enumerate(((40, -18), (110, -20), (190, -18), (250, -16), (75, -38), (220, -36))):
        if taken and i == 2:
            continue
        o.append(bread(x + bx, y + by))
    return "".join(o)


def bread(x, y, s=1.0):
    return ('<g transform="translate(%s %s) scale(%s)"><ellipse cx="0" cy="0" rx="34" ry="18" fill="#c8843a" stroke="#6a3a14" stroke-width="3"></ellipse>'
            '<path d="M-18 -8 q 6 8 0 14 M-2 -12 q 6 9 0 18 M14 -9 q 6 8 0 14" stroke="#8a4a1a" stroke-width="3" fill="none"></path>'
            '<ellipse cx="-8" cy="-8" rx="14" ry="4" fill="#f0b870" opacity="0.6"></ellipse></g>') % (f(x), f(y), f(s))


def shot_bread(t, t0, t1):
    s = market(t) + bakery_stall(560, 760, t, taken=t >= T["brot1"] + 0.3)
    k = clamp((t - T["brot1"]) / 0.4)
    P = stand(440, 960, 1)
    P["hand"] = (lerp(500, 750, ease(min(1, k * 2))) if k < 0.5 else lerp(750, 520, ease((k - 0.5) * 2)), lerp(780, 740, k))
    P["elbow"] = (lerp(470, 640, min(1, k * 2)) if k < 0.5 else lerp(640, 480, (k - 0.5) * 2), 700)
    s += character(P, 1, "victim", "fear", t=t)
    if t >= T["brot1"] + 0.3:
        s += bread(P["hand"][0] + 10, P["hand"][1], 0.9)
    over = ""
    if t >= T["nur"]:
        over = pop_text("1 BROT", 540, 1250, 150, t, T["nur"], "#ff2a3d", glow=True)
    cam = (560, 700, 1.5) if t < T["nur"] else (lerp(560, 540, ease((t - T["nur"]) / 0.5)), 720, lerp(1.5, 2.3, ease((t - T["nur"]) / 0.6)))
    return s, cam, over


def shot_city(t, t0, t1):
    u = t - t0
    s = stage(t) + victim(t, "fear", sign=False)
    s += fg_crowd(t, 6, seed=5, y=1380, s=1.35)
    return s, (540, 760 - 40 * ease(u / 2), 0.95 + 0.08 * u), ""


def shot_establish(t, t0, t1):
    u = t - t0
    s = market(t) + pillory2(PX, PY, t)
    over = pop_text("MITTELALTER", 540, 1240, 110, t, T["mittelalter"], "#fff", dur=T["deutschland"] - T["mittelalter"])
    over += pop_text("DEUTSCHLAND", 540, 1240, 110, t, T["deutschland"], "#ff2a3d", glow=True, dur=T["marktplatz"] - T["deutschland"])
    return s, (lerp(380, 620, ease(u / (t1 - t0))), 520, 1.05 + 0.1 * u / (t1 - t0)), over


def shot_collar(t, t0, t1):
    ck = ease(clamp((t - T["eisen"]) / max(0.3, T["hals"] - T["eisen"] + 0.2)))
    s = stage(t) + victim(t, "fear" if ck < 1 else "pain", collar_k=ck, chain_k=0, sign=False)
    E = stand(720, 812, -1)
    E["hand"] = (610, 450 + 6 * math.sin(t * 6)); E["elbow"] = (670, 520)
    E["hand2"] = (600, 468); E["elbow2"] = (680, 540)
    s += character(E, -1, "exec", "stern", t=t)
    over = pop_text("HALSEISEN", 540, 1280, 130, t, T["halseisen"], "#ff2a3d", glow=True)
    return s, (600, 470, 2.4 + 0.15 * (t - t0)), over


def shot_column(t, t0, t1):
    chk = ease(clamp((t - T["kettet"]) / 1.0))
    s = stage(t) + victim(t, "pain", chain_k=chk, sign=False)
    if t < T["pranger1"]:
        k = ease(clamp((t - t0) / (T["pranger1"] - t0)))
        cam = (lerp(540, 520, k), lerp(470, 300, k), lerp(2.2, 1.6, k))
        over = ""
    else:
        k = ease(clamp((t - T["pranger1"]) / 0.5))
        cam = (540, lerp(300, 560, k), lerp(1.6, 1.0, k))
        over = pop_text("DER PRANGER", 540, 1290, 150, t, T["pranger1"], "#ff2a3d", "Pirata One", glow=True)
    return s, cam, over


def shot_sign(t, t0, t1):
    k = clamp((t - T["schild"] + 0.2) / 0.5)
    drop = -500 * (1 - back_out(k)) if k < 1 else 0
    s = stage(t) + victim(t, "pain", sign=t >= T["schild"] - 0.2, sign_y=drop)
    if t >= T["dieb"]:
        kk = clamp((t - T["dieb"]) / 0.25)
        s += '<g transform="translate(%s 292) rotate(-4) scale(%s)" opacity="%s"><rect x="-110" y="-70" width="220" height="94" fill="none" stroke="#ff2d55" stroke-width="6" filter="url(#glow)"></rect></g>' % (
            f(VX - 4), f(1.4 - 0.4 * kk), f(kk))
    return s, (552, 360, 2.0 + 0.1 * (t - t0)), ""


def shot_crowd(t, t0, t1):
    u = t - t0
    s = stage(t) + victim(t, "fear")
    s += fg_crowd(t, 5, seed=7, laugh=t >= T["lachen"], y=1420 - 60 * ease(min(1, u / 0.8)) + 60, s=1.5)
    over = ""
    if t >= T["lachen"]:
        for i, (x, y) in enumerate(((240, 1100), (820, 1060), (560, 1180))):
            if t >= T["lachen"] + i * 0.15:
                over += pop_text("HA", x, y, 70, t, T["lachen"] + i * 0.15, "#fff")
    return s, (540, 640, 1.05), over


def shot_throw(t, t0, t1):
    s = stage(t)
    hit_recent = any(0 <= t - ti < 0.35 for ti, *_ in THROWS)
    s += victim(t, "scream" if hit_recent else "pain", jitter=0.8 if hit_recent else 0.2)
    P = victim_pose(t)
    hx, hy = P["head"]
    srcs = [(150, 1000), (930, 980), (300, 1100), (820, 1080), (200, 1050), (880, 1020)]
    for i, (ti, kind, dx, dy) in enumerate(THROWS):
        s += flying(t, ti, srcs[i % len(srcs)], (hx + dx, hy + dy), "egg" if kind == "egg" else "mud", 0.5, 170)
    s += fg_crowd(t, 5, throw_times=[ti for ti, *_ in THROWS], seed=9, y=1450, s=1.5)
    over = ""
    for key, word in (("eier", "FAULE EIER"), ("schlamm", "SCHLAMM"), ("mist", "MIST")):
        nxt = {"eier": T["schlamm"], "schlamm": T["mist"], "mist": T["mist"] + 0.9}[key]
        over += pop_text(word, 540, 1300, 120, t, T[key], "#ff2a3d", glow=True, dur=nxt - T[key])
    return s, (550, 560, 1.35), over


def shot_struggle(t, t0, t1):
    hit_recent = any(0 <= t - ti < 0.35 for ti, *_ in THROWS)
    s = stage(t) + victim(t, "scream" if hit_recent else "pain", jitter=1.3)
    P = victim_pose(t)
    hx, hy = P["head"]
    for i, (ti, kind, dx, dy) in enumerate(THROWS[3:]):
        s += flying(t, ti, (120 + 700 * (i % 2), 700), (hx + dx, hy + dy), "egg" if kind == "egg" else "mud", 0.35, 40)
    return s, (548, 430, 3.1 + 0.2 * math.sin((t - t0) * 1.5)), ""


def shot_time(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    cyc = (t - t0) * 1.6
    day = 0.5 - 0.5 * math.cos(cyc * 2 * math.pi)
    s = market(t, moon=False) + pillory2(PX, PY, t)
    # sun / moon arc
    ang = (cyc % 1) * math.pi
    sx, sy = 540 - 700 * math.cos(ang), 300 - 420 * math.sin(ang)
    s += '<circle cx="%s" cy="%s" r="60" fill="%s"></circle>' % (f(sx), f(sy), "#ffd27a" if day > 0.5 else "#f2e6e6")
    s += '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#ff6a3a" opacity="%s"></rect>' % f(0.18 * day)
    s += victim(t, "tired", slump=ease(u))
    n = int((t - t0) * 9) + 1
    over = ""
    if t < T["tage"]:
        lab = "STUNDE %d" % min(n, 24)
    else:
        lab = "TAG %d" % min(3, 2 + int((t - T["tage"]) * 1.5))
    over += ('<g transform="translate(540 1500)"><rect x="-230" y="-62" width="460" height="92" rx="12" fill="#000" opacity="0.6" stroke="#ff2a3d" stroke-width="4"></rect>'
             '<text x="0" y="12" font-family="Anton" font-size="64" text-anchor="middle" fill="#ff2a3d">%s</text></g>') % lab
    return s, (548, 520, 1.5), over


def shot_stone(t, t0, t1):
    s = stage(t)
    hit = t >= HIT_STONE
    P = victim_pose(t, slump=0.3 if not hit else 0.3 + 0.7 * ease(clamp((t - HIT_STONE) / 0.6)))
    hx, hy = P["head"]
    s += victim(t, "fear" if not hit else ("scream" if t < HIT_STONE + 0.7 else "tired"), slump=0.3 if not hit else 0.3 + 0.7 * ease(clamp((t - HIT_STONE) / 0.6)),
                jitter=1.5 if hit and t < HIT_STONE + 0.5 else 0)
    s += flying(t, HIT_STONE, (160, 1150), (hx - 20, hy - 10), "stone", 0.9, 220)
    if hit:
        s += impact_star(hx - 24, hy - 14, clamp((t - HIT_STONE) / 0.3), 50)
    k = clamp((t - T["und_manche"]) / 0.9)
    s += fg_crowd(t, 1, throw_times=[HIT_STONE - 0.3], seed=11, y=1460, s=1.7)
    over = ""
    if t >= T["nicht_jeder"]:
        over += '<rect width="1080" height="1920" fill="#000" opacity="%s"></rect>' % f(0.55 * clamp((t - T["nicht_jeder"]) / 0.5))
        over += pop_text("NICHT JEDER", 540, 1180, 120, t, T["nicht_jeder"], "#fff")
        over += pop_text("ÜBERLEBTE", 540, 1310, 140, t, T["ueberlebt"], "#ff2a3d", glow=True)
    z = 1.5 if t < HIT_STONE - 0.6 else lerp(1.5, 2.6, ease(clamp((t - HIT_STONE + 0.6) / 0.6)))
    return s, (lerp(500, 548, clamp((t - t0) / 1.2)), lerp(620, 430, ease(clamp((t - HIT_STONE + 0.6) / 0.6))), z), over


def shot_after(t, t0, t1):
    u = t - t0
    k = ease(clamp(u / (t1 - t0)))
    s = market(t) + pillory2(PX, PY, t)
    s += '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#6a7090" opacity="0.12"></rect>'
    s += collar_detail(PX - 2, 456, 0.0, 0.9) + chain_links((PX - 34, 458), (PX - 30, 386), 4, 4)
    x = lerp(560, 300, k)
    P = stand(x, lerp(812, 980, clamp(k * 1.6)), -1)
    sw = math.sin(u * 7) * 14
    P["ankle"] = (P["ankle"][0] + sw, P["ankle"][1]); P["ankle2"] = (P["ankle2"][0] - sw, P["ankle2"][1])
    P["head"] = (P["head"][0] - 6, P["head"][1] + 12)
    s += character(P, -1, "victim", "tired", t=t)
    return s, (460, 650, 1.25), ""


def shot_ehrlos(t, t0, t1):
    s = market(t) + '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#000" opacity="0.25"></rect>'
    P = stand(540, 1000, -1)
    P["head"] = (P["head"][0] - 4, P["head"][1] + 10)
    s += character(P, -1, "victim", "tired", t=t)
    over = ""
    if t >= T["ehrlos"]:
        k = clamp((t - T["ehrlos"]) / 0.18)
        over = ('<g transform="translate(540 1230) rotate(-8) scale(%s)" opacity="%s"><rect x="-300" y="-100" width="600" height="160" rx="10" fill="none" stroke="#ff2a3d" stroke-width="12"></rect>'
                '<text x="0" y="30" font-family="Anton" font-size="140" text-anchor="middle" fill="#ff2a3d">EHRLOS</text></g>') % (f(2.2 - 1.2 * k), f(k))
    return s, (540, 720, 1.4), over


def guild_sign(x, y, sym="hammer", crossed=0.0):
    o = ['<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#2a1a10" stroke-width="6"></line>' % (f(x - 50), f(y - 60), f(x + 10), f(y - 60))]
    o.append('<circle cx="%s" cy="%s" r="42" fill="#2a1a10" stroke="#c8a050" stroke-width="4"></circle>' % (f(x), f(y)))
    if sym == "hammer":
        o.append('<path d="M%s %s l 30 30 M%s %s l 20 -12 l 8 8 l -20 12 Z" stroke="#c8a050" stroke-width="7" fill="#c8a050"></path>' % (f(x - 14), f(y - 6), f(x - 22), f(y - 10)))
    else:
        o.append(bread(x, y, 0.8))
    if crossed > 0:
        L = 56 * crossed
        o.append('<path d="M%s %s L %s %s M%s %s L %s %s" stroke="#ff2a3d" stroke-width="10" stroke-linecap="round" filter="url(#glow)"></path>' % (
            f(x - 40), f(y - 40), f(x - 40 + L * 1.4), f(y - 40 + L * 1.4), f(x + 40), f(y - 40), f(x + 40 - L * 1.4), f(y - 40 + L * 1.4)))
    return "".join(o)


def shot_rejected(t, t0, t1):
    u = t - t0
    s = market(t) + '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#000" opacity="0.2"></rect>'
    s += guild_sign(230, 520, "hammer", clamp((t - T["arbeit"]) / 0.3)) + guild_sign(830, 520, "bread", clamp((t - T["zunft"]) / 0.3))
    P = stand(lerp(700, 420, ease(clamp(u / (t1 - t0)))), 1000, -1)
    s += character(P, -1, "victim", "tired", t=t)
    if t >= T["niemand"]:
        k = ease(clamp((t - T["niemand"]) / 0.6))
        W_ = stand(220, 1000, 1)
        W_ = shift_pose(W_, 0, 0)
        face = 1 if k < 0.5 else -1
        s += character(stand(220 - 120 * k, 1000, face), face, "woman", "stern", hat="coif", t=t)
    over = pop_text("KEINE ARBEIT", 540, 1250, 100, t, T["arbeit"], "#fff", dur=T["zunft"] - T["arbeit"])
    over += pop_text("KEINE ZUNFT", 540, 1250, 100, t, T["zunft"], "#ff2a3d", dur=T["niemand"] - T["zunft"])
    over += pop_text("KEINE EHE", 540, 1250, 100, t, T["heiraten"], "#fff", dur=T["fuer"] - T["heiraten"])
    return s, (520, 700, 1.25), over


def shot_dead(t, t0, t1):
    u = t - t0
    s = market(t, moon=True)
    dark = clamp((t - T["fuer"]) / 1.2)
    s += '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#000" opacity="%s"></rect>' % f(0.5 * dark)
    ghost = 1 - 0.55 * clamp((t - T["tot"]) / 0.5) + 0.45 * clamp((t - T["gelebt"]) / 0.4)
    P = stand(540, 1000, -1)
    s += '<g opacity="%s">%s</g>' % (f(ghost), character(P, -1, "victim", "tired", t=t))
    if t >= T["gelebt"] - 0.2:
        beat = 0.5 + 0.5 * math.sin((t - T["gelebt"]) * 9)
        s += '<circle cx="%s" cy="%s" r="%s" fill="#ff2d55" opacity="0.7" filter="url(#glow)"></circle>' % (f(P["neck"][0] + 6), f(P["neck"][1] + 60), f(10 + 6 * beat))
    over = pop_text("TOT", 540, 1260, 200, t, T["tot"], "#ff2a3d", "Pirata One", glow=True, dur=T["obwohl"] - T["tot"] + 0.1)
    return s, (540, 720, 1.4 + 0.08 * u), over


def phone(x, y, s=1.0, rot=0, screen=""):
    return ('<g transform="translate(%s %s) rotate(%s) scale(%s)"><rect x="-60" y="-110" width="120" height="220" rx="16" fill="#0a0a10" stroke="#3a3a4a" stroke-width="4"></rect>'
            '<rect x="-52" y="-98" width="104" height="196" rx="8" fill="#16223a"></rect>%s</g>') % (f(x), f(y), f(rot), f(s), screen)


def sofa(x, y):
    return ('<rect x="%s" y="%s" width="460" height="120" rx="30" fill="#24304a" stroke="#ff2d55" stroke-width="2"></rect>'
            '<rect x="%s" y="%s" width="460" height="70" rx="20" fill="#2c3a58"></rect>'
            '<rect x="%s" y="%s" width="60" height="150" rx="24" fill="#2c3a58"></rect><rect x="%s" y="%s" width="60" height="150" rx="24" fill="#2c3a58"></rect>') % (
        f(x - 230), f(y - 200), f(x - 230), f(y - 90), f(x - 250), f(y - 160), f(x + 190), f(y - 160))


def modern_room(t):
    o = ['<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#bgBlue)"></rect>']
    o.append('<rect x="660" y="240" width="220" height="280" fill="#0a1020" stroke="#3a4a6a" stroke-width="8"></rect><line x1="770" y1="240" x2="770" y2="520" stroke="#3a4a6a" stroke-width="6"></line>')
    o.append('<circle cx="740" cy="320" r="26" fill="#f2e6e6" opacity="0.8"></circle>')
    o.append('<rect x="-1500" y="900" width="4080" height="900" fill="#0a0e18"></rect>')
    o.append(sofa(520, 900))
    return "".join(o)


def shot_today(t, t0, t1):
    s = modern_room(t)
    P = {"hip": (500, 760), "knee": (600, 770), "knee2": (604, 762), "ankle": (610, 890), "ankle2": (630, 888), "neck": (480, 590), "shoulder": (482, 606),
         "head": (492, 530), "elbow": (520, 690), "hand": (580, 640), "elbow2": (540, 700), "hand2": (590, 650)}
    s += character(P, 1, "modern", "stern", t=t)
    glow = 0.5 + 0.2 * math.sin(t * 5)
    s += '<circle cx="600" cy="610" r="70" fill="#6aa0ff" opacity="%s" filter="url(#xBlur14)"></circle>' % f(glow * 0.5)
    s += phone(600, 615, 0.4, -12)
    over = ""
    if t >= T["jemanden"]:
        over = pop_text("„JEMANDEN AN DEN", 540, 1220, 76, t, T["jemanden"], "#fff") + pop_text("PRANGER STELLEN“", 540, 1310, 86, t, T["jemanden"] + 0.25, "#ff2a3d", glow=True)
    return s, (540, 660, 1.35), over


COMMENTS = ["Schäm dich!", "DIEB 🤮", "Ekelhaft.", "Lösch dich!", "Jeder weiß es jetzt", "Peinlich 😂", "Ab in den Knast"]


def shot_comments(t, t0, t1):
    u = t - t0
    o = ['<rect x="-1500" y="-1500" width="4080" height="4000" fill="#05070c"></rect>']
    o.append('<rect x="250" y="140" width="580" height="1080" rx="60" fill="#0a0a10" stroke="#3a3a4a" stroke-width="8"></rect>')
    o.append('<rect x="272" y="170" width="536" height="1020" rx="40" fill="#101828"></rect>')
    # profile pic with x-ray head
    o.append('<circle cx="540" cy="330" r="90" fill="#1a1426" stroke="#ff2d55" stroke-width="4"></circle>')
    o.append(scaled(head_profile(0, 0, 0, -1, "pain" if u < 1 else "scream", 1.0, True), 540, 335, 1.5))
    o.append('<text x="540" y="460" font-family="RC" font-weight="700" font-size="34" text-anchor="middle" fill="#fff">@du</text>')
    n = int(u / 0.32) + 1
    for i in range(min(n, len(COMMENTS))):
        ti = t0 + i * 0.32
        k = back_out(clamp((t - ti) / 0.25))
        y = 520 + i * 92
        x0 = -400 if i % 2 else 1500
        x = lerp(x0, 290, k)
        o.append('<g transform="translate(%s %s)"><rect x="0" y="0" width="500" height="74" rx="20" fill="#1e2a44" stroke="#ff2d55" stroke-width="2"></rect>'
                 '<circle cx="38" cy="37" r="22" fill="#3a4a6a"></circle><text x="76" y="48" font-family="RC" font-weight="700" font-size="34" fill="#fff">%s</text></g>' % (
                     f(x), f(y), COMMENTS[i].replace("🤮", "").replace("😂", "")))
    over = pop_text("KOMMENTARE", 540, 1380, 130, t, T["kommentare"], "#ff2a3d", glow=True)
    return "".join(o), (540, 680, 1.0 + 0.04 * u), over


def shot_back(t, t0, t1):
    u = t - t0
    s = stage(t)
    sw = 6 * math.sin(u * 3)
    s += collar_detail(PX - 2 + sw, 456, 0.0, 0.9) + chain_links((PX - 34, 386), (PX - 34 + sw, 458), 4, 3)
    s += sign_board(PX, 560, "DIEB", 20 + sw, 0.9)
    return s, (540, 560 - 40 * ease(u / 2), 1.3 - 0.1 * u), ""


def shot_end(t, t0, t1):
    u = t - t0
    s = market(t) + pillory2(PX, PY, t) + '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#000" opacity="0.55"></rect>'
    over = '<g filter="url(#glowBig)">' + txt("Dunkle", 540, 820, 190, "#ff2a3d", "Pirata One", stroke=14) + txt("Chronik", 540, 1000, 190, "#ff2a3d", "Pirata One", stroke=14) + "</g>"
    if t >= T["naechstes"]:
        k = back_out(clamp((t - T["naechstes"]) / 0.3))
        over += ('<g transform="translate(540 1180) scale(%s)"><rect x="-330" y="-56" width="660" height="88" rx="10" fill="#000" stroke="#ff2a3d" stroke-width="4"></rect>'
                 '<text x="0" y="12" font-family="Anton" font-size="56" text-anchor="middle" fill="#fff">TEIL 4: <tspan fill="#ff2a3d">DIE WASSERPROBE</tspan></text></g>') % f(max(0.01, k))
        for i in range(3):
            r = ((t - T["naechstes"]) * 120 + i * 60) % 180
            over += '<ellipse cx="540" cy="1420" rx="%s" ry="%s" fill="none" stroke="#4aa0ff" stroke-width="3" opacity="%s"></ellipse>' % (f(r * 2), f(r * 0.45), f(clamp(1 - r / 180)))
    return s, (540, 500, 1.0 + 0.03 * u), over


SHOTS = [
    (0.0, shot_hook), (0.95, shot_bread), (T["und_dafuer"], shot_city), (T["mittelalter"], shot_establish),
    (T["henker"] - 0.1, shot_collar), (T["kettet"] - 0.1, shot_column), (T["ueber"] - 0.1, shot_sign),
    (T["dann1"] - 0.1, shot_crowd), (T["dann2"] - 0.1, shot_throw), (T["wegdrehen"] - 0.3, shot_struggle),
    (T["stundenlang"] - 0.1, shot_time), (T["und_manche"] - 0.1, shot_stone), (T["aber"] - 0.1, shot_after),
    (T["wer"] - 0.1, shot_ehrlos), (T["arbeit"] - 0.1, shot_rejected), (T["fuer"] - 0.1, shot_dead),
    (T["und_heute"] - 0.1, shot_today), (T["nur_dass"] - 0.1, shot_comments), (T["jetzt"] - 0.1, shot_back),
    (T["folge"] - 0.1, shot_end),
]
