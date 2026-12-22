
# ================= Wasserfolter shots (style v3) =================
KEY = {w.lower() for w in ["Tropfen", "einziger", "Stirn", "wahnsinnig", "Wasserfolter", "Italien", "Jahrhundert", "Richter", "Stein",
                           "Idee", "fest", "Arme", "Beine", "Kopf", "fixiert", "bewegen", "Eimer", "Tropf", "lachst", "Stunde", "Tag",
                           "nächsten", "nie", "schläfst", "schreist", "brennt", "chinesisch", "Zauberkünstler", "Houdini", "1912",
                           "Berlin"]}
CHUNKS = make_chunks()
TOP = 1000            # table top
FX, FY = 300, 958     # victim feet (supine, head to the right)
FALL = 0.38           # drop fall time


def supine_pose(fx=FX, fy=FY):
    P = stand(fx, fy, -1)
    P["elbow"] = (fx - 18, fy - 275); P["hand"] = (fx - 22, fy - 205)
    P["elbow2"] = (fx - 6, fy - 280); P["hand2"] = (fx - 10, fy - 210)
    return P


def rot_pt(p, fx=FX, fy=FY):
    dx, dy = p[0] - fx, p[1] - fy
    return (fx - dy, fy + dx)


HEAD = rot_pt(supine_pose()["head"])
FORE = (HEAD[0] + 18, HEAD[1] - 52)   # spot where the drops hit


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


def bucket(x, y, s=1.0, form=0.0):
    o = ['<g transform="translate(%s %s) scale(%s)">' % (f(x), f(y), f(s))]
    o.append('<line x1="-110" y1="-170" x2="-110" y2="-900" stroke="#5a5a64" stroke-width="5"></line><line x1="110" y1="-170" x2="110" y2="-900" stroke="#5a5a64" stroke-width="5"></line>')
    o.append('<path d="M -100 -170 L 100 -170 L 80 0 L -80 0 Z" fill="url(#xWood)" stroke="#1a0e06" stroke-width="4"></path>')
    for yy in (-140, -40):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#5a5a64" stroke-width="10"></line>' % (-98 + (yy + 170) * 0.1, yy, 98 - (yy + 170) * 0.1, yy))
    o.append('<ellipse cx="0" cy="-170" rx="100" ry="18" fill="#0a2a44" stroke="#1a0e06" stroke-width="3"></ellipse>')
    if form > 0:
        r = 4 + 9 * form
        o.append('<path d="M 0 0 C %s %s %s %s 0 %s C %s %s %s %s 0 0 Z" fill="#9fdcff" stroke="#e8f6ff" stroke-width="2"></path>' % (
            f(-r), f(r), f(-r), f(r * 2.2), f(r * 2.4), f(r), f(r * 2.2), f(r), f(r)))
    o.append('</g>')
    return "".join(o)


def drop_shape(x, y, r=12, stretch=1.0):
    return ('<path d="M %s %s C %s %s %s %s %s %s C %s %s %s %s %s %s Z" fill="#9fdcff" stroke="#e8f6ff" stroke-width="2" opacity="0.95"></path>'
            '<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="0.8"></circle>') % (
        f(x), f(y - r * 2.4 * stretch), f(x - r), f(y - r * stretch), f(x - r), f(y + r * 0.9), f(x), f(y + r * 0.9),
        f(x + r), f(y + r * 0.9), f(x + r), f(y - r * stretch), f(x), f(y - r * 2.4 * stretch), f(x - r * 0.35), f(y - r * 0.1), f(r * 0.28))


def drop_layer(t, hits, src_y, big=1.0):
    """falling drop + splash for every hit time in `hits` (hit = drop reaches the forehead)."""
    o = []
    x, y = FORE
    for h in hits:
        k = (t - (h - FALL)) / FALL
        if 0 <= k < 1:
            yy = lerp(src_y, y, k * k)
            o.append(drop_shape(x, yy, 9 * big, 1.0 + 0.6 * k))
        a = t - h
        if 0 <= a < 0.45:
            r = random.Random(int(h * 100))
            for i in range(9):
                ang = math.radians(r.uniform(195, 345)); v = r.uniform(60, 150) * big
                px = x + math.cos(ang) * v * a * 2.2; py = y + math.sin(ang) * v * a * 2.2 + 260 * a * a
                o.append('<circle cx="%s" cy="%s" r="%s" fill="#bfe8ff" opacity="%s"></circle>' % (f(px), f(py), f(3.2 * big), f(clamp(1 - a / 0.45))))
            o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="none" stroke="#bfe8ff" stroke-width="2.5" opacity="%s"></ellipse>' % (
                f(x), f(y + 4), f(10 + 70 * a * big), f(3 + 14 * a * big), f(clamp(1 - a / 0.45))))
    return "".join(o)


def flinch(t, hits, base="fear", w=0.28):
    for h in hits:
        if 0 <= t - h < w:
            return "pain"
    return base


def wet_spot(op=0.5, burn=0.0, t=0.0):
    x, y = FORE
    o = '<ellipse cx="%s" cy="%s" rx="16" ry="6" fill="#9fdcff" opacity="%s"></ellipse>' % (f(x), f(y + 3), f(op))
    if burn > 0:
        o += '<ellipse cx="%s" cy="%s" rx="22" ry="9" fill="#ff2a3d" opacity="%s" filter="url(#glow)"></ellipse>' % (f(x), f(y + 4), f(burn * (0.55 + 0.45 * math.sin(t * 9))))
    return o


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


def table_scene(t, expr="fear", hits=(), straps_k=(1, 1, 1), strap_glow=0.0, bucket_form=0.0, burn=0.0, wet=0.5):
    s = dungeon(t) + table() + victim_supine(t, flinch(t, hits, expr))
    s += straps(t, *straps_k, glow=strap_glow)
    s += wet_spot(wet, burn, t)
    s += bucket(FORE[0], FORE[1] - 560, 1.0, bucket_form)
    s += drop_layer(t, hits, FORE[1] - 560)
    return s


def italy_bg(t):
    r = random.Random(21)
    o = ['<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#xSky)"></rect>']
    for i in range(60):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-400, 1500)), f(r.uniform(-600, 300)), f(r.uniform(0.8, 2)), f(r.uniform(0.2, 0.7))))
    o.append('<circle cx="200" cy="-40" r="130" fill="#ff2d55" opacity="0.08" filter="url(#xBlur14)"></circle><circle cx="200" cy="-40" r="58" fill="#f2e6e6"></circle>')
    o.append('<path d="M -600 700 Q 0 520 540 600 Q 1000 660 1700 560 L 1700 2000 L -600 2000 Z" fill="#0c0608" stroke="#ff2d55" stroke-width="2"></path>')
    for x, h, w in ((180, 520, 70), (300, 640, 80), (430, 470, 64), (560, 700, 86), (700, 540, 70), (820, 610, 76), (960, 450, 64)):
        o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="#0a0508" stroke="#ff2d55" stroke-width="2"></rect>' % (x, 640 - h, w, h))
        for k in range(3):
            o.append('<rect x="%s" y="%s" width="10" height="18" fill="#ffb060" opacity="%s"></rect>' % (x + w / 2 - 5, 640 - h + 40 + k * 120, f(0.7 if (x + k) % 3 else 0.15)))
        o.append('<path d="M %s %s l %s 0 l 0 -14 l -10 0 l 0 8 l -10 0 l 0 -8 l -10 0 l 0 8 l -10 0 l 0 -8 l -10 0 l 0 8 Z" fill="#0a0508" stroke="#ff2d55" stroke-width="1.5"></path>' % (
            x, 640 - h, w))
    o.append('<path d="M -200 640 L 1300 640 L 1300 700 L -200 700 Z" fill="#120a0c"></path>')
    for i in range(16):
        x = -150 + i * 95
        o.append('<path d="M %s 640 l 40 -50 l 40 50 Z" fill="#160c10" stroke="#ff2d55" stroke-width="1"></path>' % x)
    return "".join(o)


def clock(x, y, r, ang_m, ang_h, glow=True):
    o = ['<circle cx="%s" cy="%s" r="%s" fill="#120a0c" stroke="#e8b060" stroke-width="8"></circle>' % (f(x), f(y), f(r))]
    for i in range(12):
        a = math.radians(i * 30)
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#e8b060" stroke-width="5"></line>' % (
            f(x + math.sin(a) * r * 0.82), f(y - math.cos(a) * r * 0.82), f(x + math.sin(a) * r * 0.95), f(y - math.cos(a) * r * 0.95)))
    for ang, ln, w in ((ang_h, 0.5, 10), (ang_m, 0.8, 6)):
        a = math.radians(ang)
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#ff2a3d" stroke-width="%s" stroke-linecap="round"></line>' % (
            f(x), f(y), f(x + math.sin(a) * r * ln), f(y - math.cos(a) * r * ln), w))
    o.append('<circle cx="%s" cy="%s" r="10" fill="#e8b060"></circle>' % (f(x), f(y)))
    return "".join(o)


def counter_box(label, val, y=1560, col="#9fdcff"):
    return ('<g transform="translate(540 %s)"><rect x="-300" y="-80" width="600" height="120" rx="14" fill="#000" opacity="0.65" stroke="%s" stroke-width="4"></rect>'
            '<text x="0" y="10" font-family="Anton" font-size="72" text-anchor="middle" fill="%s">%s %s</text></g>') % (y, col, col, label, val)


# hit schedules
HOOK_HITS = [0.22, T["tropfen2"] + 0.25, T["stirn"] + 0.1, T["wahnsinnig"] + 0.15]
LOOP_HITS = [T["ein_end"] + 0.25, T["tropfen_end"] + 0.15]
TROPF_HITS = [T["tropf1"] + 0.05, T["tropf2"] + 0.05]
IRREG = [T["mal1"] + 0.1, T["mal1"] + 0.45, T["mal2"] + 0.5, T["weisst"] + 0.3, T["weisst"] + 0.55, T["kommt"] + 0.15]


def regular_hits(a, b, period=1.1, phase=0.3):
    out = []
    h = a + phase
    while h < b:
        out.append(h); h += period
    return out


# --------------------------- shots ---------------------------
def hook_world(t, hits, expr="fear", burn=0.0):
    s = dungeon(t) + table() + victim_supine(t, flinch(t, hits, expr)) + straps(t)
    s += wet_spot(0.5, burn, t) + drop_layer(t, hits, FORE[1] - 330, 1.0)
    return s


def shot_hook(t, t0, t1):
    mad = t >= T["wahnsinnig"]
    s = hook_world(t, HOOK_HITS, "scream" if mad else "fear", 0.6 if mad else 0.0)
    over = '<rect width="1080" height="1920" fill="#ff0030" opacity="%s"></rect>' % f((0.12 if mad else 0.04) * (0.5 + 0.5 * math.sin(t * 18)))
    over += pop_text("1 TROPFEN", 540, 1600, 130, t, -0.3, "#9fdcff", glow=True, dur=T["wahnsinnig"] - 0.1)
    over += pop_text("WAHNSINNIG", 540, 1600, 140, t, T["wahnsinnig"], "#ff2a3d", "Pirata One", glow=True)
    z = 4.2 - 0.6 * ease(clamp(t / 4.0))
    sx = 6 * math.sin(t * 40) if mad else 0
    return s, (FORE[0] - 20 + sx, FORE[1] + 30, z), over


def shot_title(t, t0, t1):
    u = t - t0
    hits = regular_hits(t0, t1, 0.9, 0.2)
    s = table_scene(t, "fear", hits)
    over = pop_text("DIE CHINESISCHE", 540, 1500, 100, t, T["chinesische"] - 0.1, "#fff", glow=True)
    over += pop_text("WASSERFOLTER", 540, 1630, 130, t, T["wasserfolter"] - 0.1, "#9fdcff", "Pirata One", glow=True)
    return s, (620, 820, 1.45 + 0.04 * u), over


def shot_italy(t, t0, t1):
    u = t - t0
    s = italy_bg(t)
    over = pop_text("ITALIEN", 540, 1250, 140, t, T["italien"], "#fff", dur=T["fuenfzehntes"] - T["italien"] - 0.1)
    over += pop_text("15. JAHRHUNDERT", 540, 1260, 120, t, T["fuenfzehntes"], "#ff2a3d", glow=True)
    return s, (lerp(400, 640, ease(u / (t1 - t0))), 380, 1.15), over


def shot_judge(t, t0, t1):
    u = t - t0
    s = italy_bg(t) + '<rect x="-1500" y="900" width="4080" height="2000" fill="url(#xStone)" opacity="0.7"></rect>'
    # gutter + stone
    s += '<rect x="560" y="300" width="460" height="40" fill="#2a1418" stroke="#ff2d55" stroke-width="2"></rect><path d="M 760 340 l 0 40" stroke="#5a5a64" stroke-width="12"></path>'
    s += '<path d="M 680 1180 Q 690 1080 790 1070 Q 900 1080 900 1180 Z" fill="url(#xStone)" stroke="#ff2d55" stroke-width="3"></path>'
    s += '<ellipse cx="790" cy="1078" rx="22" ry="8" fill="#5a7a9a"></ellipse>'
    for h in regular_hits(t0 - 1, t1, 0.75, 0.1):
        k = (t - (h - 0.45)) / 0.45
        if 0 <= k < 1:
            s += drop_shape(790, lerp(390, 1072, k * k), 10, 1 + 0.5 * k)
        a = t - h
        if 0 <= a < 0.4:
            s += '<ellipse cx="790" cy="1078" rx="%s" ry="%s" fill="none" stroke="#bfe8ff" stroke-width="3" opacity="%s"></ellipse>' % (f(20 + 90 * a), f(6 + 20 * a), f(1 - a / 0.4))
    J = stand(330, 1250, 1)
    J["elbow"] = (380, 980); J["hand"] = (lerp(400, 420, clamp((t - T["idee"]) / 0.3)), lerp(1040, 880, clamp((t - T["idee"]) / 0.3)))
    s += character(J, 1, "judge", "grin" if t > T["idee"] else "stern", t=t)
    over = pop_text("EIN RICHTER", 540, 1560, 110, t, T["richter"], "#fff", dur=T["idee"] - T["richter"] - 0.2)
    over += pop_text("EINE IDEE", 540, 1560, 130, t, T["idee"] - 0.1, "#ff2a3d", "Pirata One", glow=True)
    if t > T["idee"]:
        hx, hy = J["head"]
        over_eye = '<circle cx="%s" cy="%s" r="%s" fill="#ff2a3d" opacity="0.5" filter="url(#glow)"></circle>' % (f(hx + 22), f(hy - 12), f(14))
        s += over_eye
    return s, (560, 820, 1.05 + 0.04 * u), over


def shot_strap(t, t0, t1):
    u = t - t0
    ka = clamp((t - T["arme"] + 0.1) / 0.3); kb = clamp((t - T["beine"] + 0.1) / 0.3); kk = clamp((t - T["kopf"] + 0.1) / 0.35)
    glow = 0.6 + 0.4 * math.sin(t * 10)
    s = dungeon(t) + table() + victim_supine(t, "fear") + straps(t, ka, kb, kk, glow if t > T["fixiert"] else 0.0) + wet_spot(0.0)
    E = stand(980, 1300, -1)
    E["elbow"] = (920, 1080); E["hand"] = (lerp(840, 880, (math.sin(t * 6) + 1) / 2), 1010)
    s += character(E, -1, "exec", "stern", hat="hood", t=t)
    over = pop_text("FIXIERT", 540, 1600, 140, t, T["fixiert"] - 0.05, "#ff2a3d", glow=True)
    if t < T["kopf"] - 0.2:
        cam = (420, 900, 1.6)
    else:
        cam = (HEAD[0], 930, 2.6)
    return s, cam, over


def shot_bucket(t, t0, t1):
    u = t - t0
    form = clamp((t - t0) / max(0.3, T["tropf1"] - t0))
    s = table_scene(t, "fear", TROPF_HITS, bucket_form=form if t < T["tropf1"] - FALL + 0.05 else 0.0, wet=0.0)
    over = ""
    for w, key in (("TROPF.", "tropf1"), ("…TROPF.", "tropf2")):
        over += pop_text(w, 540, 1600, 90, t, T[key], "#9fdcff", glow=True, dur=0.55)
    if t < T["tropf1"] - 0.5:
        cam = (FORE[0], FORE[1] - 600, 2.2)
    else:
        k = ease(clamp((t - (T["tropf1"] - 0.5)) / 0.45))
        cam = (FORE[0], lerp(FORE[1] - 600, FORE[1] - 200, k), lerp(2.2, 1.9, k))
    return s, cam, over


def shot_laugh(t, t0, t1):
    hits = regular_hits(t0, t1, 0.9, 0.3)
    s = table_scene(t, "grin", hits)
    over = clock(880, 380, 110, (t - t0) * 30, 0)
    return s, (FORE[0] - 60, FORE[1] + 30, 3.0), over


def shot_hour(t, t0, t1):
    u = t - t0
    hits = regular_hits(t0, t1, 0.7, 0.1)
    s = table_scene(t, "stern", hits)
    over = clock(880, 380, 110, u * 720, u * 60)
    over += counter_box("TROPFEN:", "{:,}".format(int(300 + u * 400)).replace(",", "."))
    return s, (FORE[0] - 60, FORE[1] + 30, 2.6), over


def window(x, y, k):
    """k 0..1 : day -> night -> day"""
    sky = "#20345a" if math.sin(k * math.pi * 2) > 0 else "#05060e"
    a = k * 2 * math.pi
    return ('<g><rect x="%s" y="%s" width="200" height="260" fill="%s" stroke="#3a2a20" stroke-width="12"></rect>'
            '<circle cx="%s" cy="%s" r="26" fill="%s"></circle>'
            '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#3a2a20" stroke-width="8"></line><line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#3a2a20" stroke-width="8"></line></g>') % (
        f(x), f(y), sky, f(x + 100 + 70 * math.cos(a)), f(y + 150 - 90 * math.sin(a)), "#ffd27a" if math.sin(a) > 0 else "#f2e6e6",
        f(x + 100), f(y), f(x + 100), f(y + 260), f(x), f(y + 130), f(x + 200), f(y + 130))


def shot_day(t, t0, t1):
    u = t - t0
    hits = regular_hits(t0, t1, 0.8, 0.2)
    s = table_scene(t, "tired", hits)
    s += window(820, 300, clamp(u / (t1 - t0)) * 1.0)
    over = counter_box("", "1 TAG", 1560, "#ff2a3d")
    return s, (720, 760, 1.6), over


def shot_irregular(t, t0, t1):
    u = t - t0
    s = table_scene(t, "fear", IRREG)
    # timeline of hits: irregular ticks
    bar = '<g transform="translate(140 1560)"><line x1="0" y1="0" x2="800" y2="0" stroke="#fff" stroke-width="4" opacity="0.5"></line>'
    for h in IRREG:
        x = (h - t0) / (t1 - t0) * 800
        on = t >= h
        bar += '<circle cx="%s" cy="0" r="%s" fill="%s"></circle>' % (f(x), 14 if on else 8, "#9fdcff" if on else "#444")
    bar += '<line x1="%s" y1="-30" x2="%s" y2="30" stroke="#ff2a3d" stroke-width="5"></line></g>' % (f(u / (t1 - t0) * 800), f(u / (t1 - t0) * 800))
    over = bar + pop_text("WANN?", 540, 1420, 120, t, T["weisst"], "#ff2a3d", glow=True)
    return s, (FORE[0] - 40, FORE[1] + 30, 2.8 + 0.4 * u / (t1 - t0)), over


def shot_scream(t, t0, t1):
    u = t - t0
    hits = regular_hits(t0, t1, 0.6, 0.15)
    burn = clamp((t - T["stelle"]) / 0.6)
    s = table_scene(t, "scream" if t > T["schreist"] - 0.1 else "tired", hits, burn=burn, wet=0.6)
    over = '<rect width="1080" height="1920" fill="#ff0030" opacity="%s"></rect>' % f(0.10 * (0.5 + 0.5 * math.sin(t * 20)))
    over += pop_text("KEIN SCHLAF", 540, 1600, 110, t, T["schlaefst"], "#fff", dur=T["schreist"] - T["schlaefst"])
    over += pop_text("ES BRENNT", 540, 1600, 130, t, T["brennt"] - 0.1, "#ff2a3d", glow=True)
    sh = 8 * math.sin(t * 45) if t > T["schreist"] else 0
    return s, (FORE[0] - 30 + sh, FORE[1] + 30, 3.4 + 0.3 * u / (t1 - t0)), over


def shot_why(t, t0, t1):
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#050203"></rect>'
    over = pop_text("CHINESISCH?", 540, 960, 150, t, T["chinesisch"] - 0.1, "#fff", "Anton", glow=True)
    return s, (540, 960, 1.0), over


def curtains(t):
    o = []
    for side in (-1, 1):
        for i in range(7):
            x = 540 + side * (560 - i * 40)
            o.append('<path d="M %s -400 Q %s 600 %s 1700" stroke="#7a0a1a" stroke-width="44" fill="none"></path>' % (
                f(x), f(x + side * 20 * math.sin(t + i)), f(x)))
            o.append('<path d="M %s -400 Q %s 600 %s 1700" stroke="#c8202d" stroke-width="10" fill="none" opacity="0.6"></path>' % (
                f(x + 12), f(x + 12 + side * 20 * math.sin(t + i)), f(x + 12)))
    o.append('<path d="M -100 -420 Q 540 -280 1180 -420 L 1180 -300 Q 540 -160 -100 -300 Z" fill="#7a0a1a" stroke="#e8b060" stroke-width="5"></path>')
    return "".join(o)


def water_cell(t, x, y):
    o = ['<rect x="%s" y="%s" width="300" height="560" fill="#0e3a5a" opacity="0.6" stroke="#bfe8ff" stroke-width="6"></rect>' % (f(x - 150), f(y - 560))]
    P = stand(x, y - 520, 1)
    P["elbow"] = (x + 40, y - 300); P["hand"] = (x + 50, y - 230)
    body = character(P, 1, "crowd", "stern", t=t)
    o.append('<g transform="rotate(180 %s %s)">%s</g>' % (f(x), f(y - 300), body))
    o.append(bubbles(t, x + 20, y - 120, 10, 7, 40, 140))
    o.append('<rect x="%s" y="%s" width="340" height="40" fill="url(#xWood)" stroke="#e8b060" stroke-width="4"></rect>' % (f(x - 170), f(y - 600)))
    for k in range(4):
        o.append('<circle cx="%s" cy="%s" r="9" fill="#c0c0c8"></circle>' % (f(x - 120 + k * 80), f(y - 580)))
    o.append('<rect x="%s" y="%s" width="380" height="40" fill="#2a1418" stroke="#e8b060" stroke-width="4"></rect>' % (f(x - 190), f(y)))
    return "".join(o)


def shot_houdini(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#0a0406"></rect>'
    s += '<path d="M 400 -600 L 680 -600 L 900 1300 L 180 1300 Z" fill="#fff2c0" opacity="0.08"></path>'
    s += water_cell(t, 540, 1250)
    s += '<rect x="-1500" y="1290" width="4080" height="800" fill="url(#xWood)" opacity="0.8"></rect>'
    s += curtains(t)
    over = pop_text("ZAUBERKÜNSTLER", 540, 1560, 100, t, T["zauberkuenstler"] - 0.1, "#fff", dur=T["harry"] - T["zauberkuenstler"])
    over += pop_text("HARRY HOUDINI", 540, 1560, 120, t, T["harry"], "#e8b060", "Pirata One", glow=True, dur=T["j1912"] - T["harry"] + 0.4)
    over += pop_text("1912 · BERLIN", 540, 1560, 120, t, T["j1912"] + 0.4, "#ff2a3d", "Anton", glow=True)
    return s, (540, 760, 1.0 + 0.05 * u), over


def shot_loop(t, t0, t1):
    s = hook_world(t, LOOP_HITS + [h + (t1 - t0) for h in []], "fear")
    k = ease(clamp((t - t0) / (t1 - t0)))
    return s, (FORE[0] - 20, FORE[1] + 30, lerp(3.2, 4.2, k)), ""


SHOTS = [
    (0.0, shot_hook), (T["das_ist"] - 0.1, shot_title), (T["italien"] - 0.1, shot_italy), (T["ein_richter"] - 0.1, shot_judge),
    (T["sie"] - 0.1, shot_strap), (T["ueber"] - 0.1, shot_bucket), (T["am"] - 0.1, shot_laugh), (T["nach1"] - 0.1, shot_hour),
    (T["nach2"] - 0.1, shot_day), (T["mal1"] - 0.1, shot_irregular), (T["du_schlaefst"] - 0.1, shot_scream),
    (T["und_warum"] - 0.1, shot_why), (T["den"] - 0.1, shot_houdini), (T["ein_end"] - 0.1, shot_loop),
]
