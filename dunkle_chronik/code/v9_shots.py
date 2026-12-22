
# ================= Lebendig begraben shots (skeleton format) =================
KEY = {w.lower() for w in ["begraben", "lebendig", "Priesterin", "Rom", "Schwur", "gebrochen", "Strafe", "Töten", "verschwinden",
                           "Kammer", "Erde", "Bett", "Lampe", "Brot", "Wasser", "Leiter", "hochgezogen", "Stein", "Öffnung",
                           "Schaufeln", "leiser", "Stille", "flackert", "Luft", "schwer", "brennt", "schreist", "Wand", "Niemand",
                           "weg", "Flamme", "aus", "Berichten", "Essen", "getötet", "Gerechtigkeit", "Grab", "atmest"]}
CHUNKS = make_chunks()

SURF = 520                 # ground surface
CX0, CX1, CY0, CY1 = 230, 850, 880, 1380   # chamber
SH0, SH1 = 640, 760        # shaft x
LAMP = (585, 1238)
BREAD = (515, 1318)
JUG = (640, 1312)
BED = (270, 480, 1300)     # x0, x1, top
CH_C = ((CX0 + CX1) / 2, (CY0 + CY1) / 2)


def earth(dark=0.0):
    r = random.Random(9)
    o = ['<rect x="-1500" y="%s" width="4080" height="3000" fill="#140906"></rect>' % SURF]
    for i in range(260):
        x = r.uniform(-500, 1600); y = r.uniform(SURF + 10, 2200)
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#3a2010" opacity="%s"></circle>' % (f(x), f(y), f(r.uniform(2, 6)), f(r.uniform(0.3, 0.8))))
    for k in range(5):
        y = SURF + 70 + k * 75
        o.append('<path d="M -500 %s Q 0 %s 540 %s T 1600 %s" stroke="#4a2a16" stroke-width="2" fill="none" opacity="0.7"></path>' % (y, y - 12, y + 8, y))
    for i in range(10):   # stones
        x = r.uniform(-300, 1400); y = r.uniform(SURF + 60, 2000)
        if CX0 - 40 < x < CX1 + 40 and CY0 - 40 < y < CY1 + 40:
            continue
        o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#241410" stroke="#5a3a28" stroke-width="2"></ellipse>' % (f(x), f(y), f(r.uniform(14, 30)), f(r.uniform(8, 16))))
    o.append('<line x1="-1500" y1="%s" x2="2580" y2="%s" stroke="%s" stroke-width="4" filter="url(#glow)"></line>' % (SURF, SURF, RED))
    return "".join(o)


def chamber(t, light=1.0, slab_k=1.0, earth_k=1.0, ladder_k=0.0, items=(1, 1, 1, 1), flame=1.0, jug_full=1.0):
    """light: lamp light amount. slab_k: 0 open .. 1 closed. ladder_k: 1 down in shaft, 0 pulled out."""
    o = []
    # shaft
    o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="#050203" stroke="%s" stroke-width="3"></rect>' % (SH0, SURF, SH1 - SH0, CY0 - SURF, STONE))
    # chamber interior
    o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="#050203"></rect>' % (CX0, CY0, CX1 - CX0, CY1 - CY0))
    if light > 0:
        rr = 330 * light * (0.92 + 0.08 * math.sin(t * 13) * math.sin(t * 7.3))
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#ff8a2a" opacity="%s" filter="url(#xBlur14)"></circle>' % (f(LAMP[0]), f(LAMP[1] - 20), f(rr), f(0.22 * light)))
    # stone walls
    r = random.Random(2)
    for (x0, y0, x1, y1) in ((CX0 - 50, CY0 - 50, CX1 + 50, CY0), (CX0 - 50, CY1, CX1 + 50, CY1 + 40), (CX0 - 50, CY0, CX0, CY1), (CX1, CY0, CX1 + 50, CY1)):
        o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="#1e1612" stroke="%s" stroke-width="3"></rect>' % (x0, y0, x1 - x0, y1 - y0, STONE))
    for i in range(14):
        x = CX0 - 50 + i * 54
        if SH0 - 10 < x < SH1:
            continue
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="2" opacity="0.6"></line>' % (x, CY0 - 50, x, CY0, STONE))
    for k in range(9):
        y = CY0 + k * 56
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="2" opacity="0.6"></line>' % (CX0 - 50, y, CX0, y, STONE))
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="2" opacity="0.6"></line>' % (CX1, y, CX1 + 50, y, STONE))
    # opening in ceiling
    o.append('<rect x="%s" y="%s" width="%s" height="54" fill="#050203"></rect>' % (SH0, CY0 - 52, SH1 - SH0))
    # bed
    bx0, bx1, by = BED
    if items[0]:
        o.append('<rect x="%s" y="%s" width="%s" height="26" fill="#2a1406" stroke="%s" stroke-width="4"></rect>' % (bx0, by, bx1 - bx0, WOOD))
        o.append('<rect x="%s" y="%s" width="%s" height="16" rx="6" fill="#d8c8b0" opacity="0.5" stroke="#fff" stroke-width="2"></rect>' % (bx0 + 8, by - 16, bx1 - bx0 - 16))
        for x in (bx0 + 10, bx1 - 22):
            o.append('<rect x="%s" y="%s" width="12" height="%s" fill="#2a1406" stroke="%s" stroke-width="3"></rect>' % (x, by + 26, CY1 - by - 26, WOOD))
    # niche + lamp
    o.append('<rect x="%s" y="%s" width="90" height="12" fill="#2a1e18" stroke="%s" stroke-width="2"></rect>' % (LAMP[0] - 45, LAMP[1] + 14, STONE))
    if items[1]:
        o.append(oil_lamp(LAMP[0], LAMP[1], t, flame))
    if items[2]:
        o.append('<ellipse cx="%s" cy="%s" rx="30" ry="16" fill="#c8843a" stroke="#ffd08a" stroke-width="3"></ellipse>'
                 '<path d="M %s %s q 10 -8 20 0 M %s %s q 10 -8 20 0" stroke="#7a4a1a" stroke-width="3" fill="none"></path>' % (
                     BREAD[0], BREAD[1], BREAD[0] - 18, BREAD[1] - 4, BREAD[0] - 2, BREAD[1] - 4))
    if items[3]:
        o.append(jug(JUG[0], JUG[1], jug_full))
    # ladder
    if ladder_k > 0:
        top = SURF - 140 - (1 - ladder_k) * 0
        bot = lerp(SURF + 20, CY1, ladder_k)
        L = bot - top
        for x in (SH0 + 22, SH1 - 22):
            o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="7"></line>' % (x, f(top - (CY1 - bot)), x, f(bot - (CY1 - bot) * 0), WOOD))
        n = int(L / 48)
        for i in range(n):
            y = bot - 20 - i * 48
            o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="5"></line>' % (SH0 + 22, f(y), SH1 - 22, f(y), WOOD))
    # slab on top
    sx = lerp(SH1 + 220, SH0 - 30, ease(clamp(slab_k)))
    o.append('<rect x="%s" y="%s" width="%s" height="42" fill="#3a3230" stroke="#d8ccc4" stroke-width="3"></rect>' % (f(sx), SURF - 42, SH1 - SH0 + 60))
    if earth_k > 0:
        k = ease(clamp(earth_k))
        o.append('<path d="M %s %s Q %s %s %s %s Z" fill="#2a160c" stroke="#6a4024" stroke-width="3"></path>' % (
            SH0 - 140, SURF, (SH0 + SH1) / 2, f(SURF - 42 - 150 * k), SH1 + 140, SURF))
    return "".join(o)


def oil_lamp(x, y, t, flame=1.0):
    o = ['<path d="M %s %s q 40 -26 80 0 l -12 14 l -56 0 Z" fill="#c87a3a" stroke="#ffcf8a" stroke-width="3"></path>' % (f(x - 40), f(y + 10))]
    o.append('<path d="M %s %s l 22 -10 l 0 12 Z" fill="#c87a3a" stroke="#ffcf8a" stroke-width="2"></path>' % (f(x + 34), f(y + 4)))
    if flame > 0.02:
        fl = flame * (1 + 0.15 * math.sin(t * 17) + 0.1 * math.sin(t * 29))
        fx, fy = x + 50 + 3 * math.sin(t * 11), y - 4
        o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#ff7a1a" opacity="0.5" filter="url(#glow)"></ellipse>' % (f(fx), f(fy - 14 * fl), f(14 * fl), f(24 * fl)))
        o.append('<path d="M %s %s q %s %s 0 %s q %s %s 0 %s Z" fill="#ffb040"></path>' % (
            f(fx), f(fy), f(-10 * fl), f(-14 * fl), f(-34 * fl), f(10 * fl), f(20 * fl), f(34 * fl)))
        o.append('<path d="M %s %s q %s %s 0 %s q %s %s 0 %s Z" fill="#fff2c0"></path>' % (
            f(fx), f(fy), f(-4 * fl), f(-6 * fl), f(-14 * fl), f(4 * fl), f(8 * fl), f(14 * fl)))
    return "".join(o)


def jug(x, y, full=1.0):
    o = ['<path d="M %s %s q -30 20 -22 50 q 22 16 44 0 q 8 -30 -22 -50 Z" fill="#a05a2a" stroke="#ffcf8a" stroke-width="3"></path>' % (f(x), f(y - 26))]
    o.append('<path d="M %s %s q 26 4 18 30" stroke="#ffcf8a" stroke-width="4" fill="none"></path>' % (f(x + 10), f(y - 20)))
    if full > 0:
        o.append('<rect x="%s" y="%s" width="24" height="%s" fill="#5ab0ff" opacity="0.6"></rect>' % (f(x - 12), f(y + 20 - 30 * full), f(30 * full)))
    return "".join(o)


def night_sky(t):
    r = random.Random(1)
    o = ['<rect x="-1500" y="-1500" width="4080" height="%s" fill="#030102"></rect>' % (1500 + SURF)]
    for i in range(80):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-500, 1600)), f(r.uniform(-900, SURF - 40)), f(r.uniform(0.8, 2.2)), f(r.uniform(0.2, 0.7) * (0.7 + 0.3 * math.sin(t * 2 + i)))))
    return "".join(o)


def column(x, y, h, s=1.0):
    return ('<g transform="translate(%s %s) scale(%s)"><rect x="-30" y="%s" width="60" height="%s" fill="#050505" stroke="#f2e6e6" stroke-width="3"></rect>'
            '%s<rect x="-44" y="%s" width="88" height="22" fill="#050505" stroke="#f2e6e6" stroke-width="3"></rect><rect x="-44" y="-22" width="88" height="22" fill="#050505" stroke="#f2e6e6" stroke-width="3"></rect></g>') % (
        f(x), f(y), f(s), -h, h, "".join('<line x1="%s" y1="%s" x2="%s" y2="-22" stroke="#f2e6e6" stroke-width="1.5" opacity="0.5"></line>' % (xx, -h, xx) for xx in (-15, 0, 15)), -h - 22)


def temple(x, y, t, fire=True):
    o = [column(x - 260 + i * 130, y, 380) for i in range(5)]
    o.append('<path d="M %s %s L %s %s L %s %s Z" fill="#050505" stroke="#f2e6e6" stroke-width="3"></path>' % (x - 330, y - 404, x, y - 560, x + 330, y - 404))
    o.append('<rect x="%s" y="%s" width="660" height="20" fill="#050505" stroke="#f2e6e6" stroke-width="3"></rect>' % (x - 330, y - 424))
    o.append('<rect x="%s" y="%s" width="720" height="22" fill="#050505" stroke="#f2e6e6" stroke-width="3"></rect>' % (x - 360, y))
    if fire:   # sacred fire of Vesta
        o.append('<rect x="%s" y="%s" width="80" height="60" fill="#050505" stroke="%s" stroke-width="3"></rect>' % (x - 40, y - 60, WOOD))
        o.append(flames(x, y - 60, 80, 90, t, 2))
    o.append('<line x1="-1500" y1="%s" x2="2580" y2="%s" stroke="%s" stroke-width="4" filter="url(#glow)"></line>' % (y + 22, y + 22, RED))
    return "".join(o)


# ---------- screen-space infographics (ref format) ----------
def wave(label, x, y, w, amp, t, col="#fff", kind="sine", seed=0, lab_col=None):
    pts = []
    r = random.Random(seed)
    for i in range(121):
        u = i / 120
        if kind == "sine":
            v = math.sin(u * 28 + t * 14) * amp
        elif kind == "noise":
            v = (math.sin(u * 61 + t * 23) * 0.5 + math.sin(u * 137 + t * 41) * 0.35 + math.sin(u * 17 + t * 9) * 0.3) * amp
        else:
            v = 0
        pts.append("%s,%s" % (f(x + u * w), f(y + v)))
    return ('<text x="%s" y="%s" font-family="RC" font-weight="700" font-size="26" fill="%s">%s</text>'
            '<polyline points="%s" fill="none" stroke="%s" stroke-width="4" filter="url(#glow)"></polyline><polyline points="%s" fill="none" stroke="#fff" stroke-width="2" opacity="0.8"></polyline>') % (
        f(x), f(y - 60), lab_col or col, label, " ".join(pts), col, " ".join(pts))


def bar(label, x, y, w, k, col=RED):
    return ('<text x="%s" y="%s" font-family="RC" font-weight="700" font-size="26" text-anchor="middle" fill="%s">%s</text>'
            '<rect x="%s" y="%s" width="%s" height="30" rx="15" fill="#1a0a0c" stroke="#fff" stroke-width="3"></rect>'
            '<rect x="%s" y="%s" width="%s" height="20" rx="10" fill="%s" filter="url(#glow)"></rect>') % (
        f(x + w / 2), f(y - 16), col, label, f(x), f(y), f(w), f(x + 5), f(y + 5), f(max(0, (w - 10) * clamp(k))), col)


def card(t, t0, inner, caption):
    k = back_out(clamp((t - t0) / 0.3))
    return ('<g transform="translate(540 1000) scale(%s)"><rect x="-380" y="-460" width="760" height="920" rx="24" fill="#070203" stroke="%s" stroke-width="4" filter="url(#glow)"></rect>'
            '<rect x="-380" y="-460" width="760" height="920" rx="24" fill="#070203" stroke="#ff8a9a" stroke-width="2"></rect>%s'
            '<text x="0" y="400" font-family="RC" font-weight="700" font-size="30" text-anchor="middle" fill="#ff8a9a">%s</text></g>') % (f(k), RED, inner, caption)


def xcross(x, y, w, k):
    if k <= 0:
        return ""
    k = clamp(k)
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="16" stroke-linecap="round" filter="url(#glow)"></line>' % (
        f(x - w / 2), f(y + 10), f(x - w / 2 + w * k), f(y + 10 - 40 * k), RED)


def crowd_icons(y, t, n=12):
    o = []
    for i in range(n):
        x = 60 + i * 88 + (i % 2) * 20
        yy = y + (i % 2) * 50 + 3 * math.sin(t * 6 + i)
        o.append('<circle cx="%s" cy="%s" r="24" fill="#050505" stroke="%s" stroke-width="3"></circle><path d="M %s %s q 32 -40 64 0" fill="#050505" stroke="%s" stroke-width="3"></path>' % (
            f(x), f(yy), RED, f(x - 32), f(yy + 64), RED))
        o.append('<circle cx="%s" cy="%s" r="3" fill="#fff"></circle><circle cx="%s" cy="%s" r="3" fill="#fff"></circle><path d="M %s %s q 8 6 16 0" stroke="#fff" stroke-width="2" fill="none"></path>' % (
            f(x - 8), f(yy - 4), f(x + 8), f(yy - 4), f(x - 8), f(yy + 8)))
    return "".join(o)


def dark(op):
    return '<rect width="1080" height="1920" fill="#000" opacity="%s"></rect>' % f(clamp(op))


# --------------------------- world assembly ---------------------------
VX = 470                    # victim x in chamber


def world(t, vic="", light=1.0, slab_k=1.0, earth_k=1.0, ladder_k=0.0, items=(1, 1, 1, 1), flame=1.0, jug_full=1.0, surface=""):
    s = night_sky(t) + earth() + chamber(t, light, slab_k, earth_k, ladder_k, items, flame, jug_full) + surface + vic
    return s


def vic_arms_up(t, expr="scream"):
    wob = 8 * math.sin(t * 16)
    P = P_arms_up(VX, CY1, 1, wob=wob)
    return skel(P, "victim", expr, 1, t, veil=True, robe=True) + dust_fall(t, VX + 30, CY0 + 4)


def dust_fall(t, x, y, n=10, seed=4):
    r = random.Random(seed)
    o = []
    for i in range(n):
        ph = r.uniform(0, 1); a = (t * 0.9 + ph) % 1
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#b89a80" opacity="%s"></circle>' % (f(x + r.uniform(-70, 70)), f(y + a * 260), f(r.uniform(2, 4)), f(0.8 * (1 - a))))
    return "".join(o)


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    s = world(t, vic_arms_up(t, "scream"), light=0.9)
    k = ease(clamp((t - T["begraben"] + 0.3) / 0.9))
    z = lerp(2.7, 0.92, k)
    cx = lerp(VX + 20, 540, k); cy = lerp(CY0 + 120, 900, k)
    over = ""
    if k > 0.6:
        over += '<g opacity="%s">' % f((k - 0.6) / 0.4)
        over += '<line x1="930" y1="%s" x2="930" y2="%s" stroke="#fff" stroke-width="3"></line>' % (f(960 + (SURF - cy) * z), f(960 + (CY0 - cy) * z))
        over += '<text x="950" y="%s" font-family="RC" font-weight="700" font-size="30" fill="#fff" transform="rotate(90 950 %s)" text-anchor="middle">ERDE</text>' % (
            f(960 + ((SURF + CY0) / 2 - cy) * z), f(960 + ((SURF + CY0) / 2 - cy) * z))
        over += '</g>'
    over += pop_text("LEBENDIG BEGRABEN", 540, 1660, 110, t, T["begraben"] - 0.1, RED, glow=True)
    return s, (cx + 6 * math.sin(t * 40) * (1 - k), cy, z), over


def shot_priest(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#030102"></rect>' + temple(540, 1250, t)
    P = P_stand(420, 1250, 1)
    s += skel(P, "victim", "calm", 1, t, veil=True, robe=True)
    over = pop_text("PRIESTERIN", 540, 1560, 110, t, T["priesterin"], "#fff", dur=T["rom"] - T["priesterin"])
    over += pop_text("ALTES ROM", 540, 1560, 120, t, T["rom"], RED, glow=True)
    return s, (470, 1040, 1.55 + 0.05 * u), over


def shot_accused(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#030102"></rect>' + temple(540, 1250, t)
    s += skel(P_stand(330, 1250, 1), "victim", "fear", 1, t, veil=True, robe=True)
    s += skel(P_point(760, 1250, -1), "priest", "stern", -1, t, robe=True)
    s += skel(P_stand(900, 1250, -1), "priest", "stern", -1, t, robe=True)
    over = stamp_red("SCHULDIG", t, T["gebrochen"] - 0.05, 1560, 120, 560)
    return s, (600, 1040, 1.4 + 0.04 * u), over


def shot_punish(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#030102"></rect>'
    fade = 1 - clamp((t - T["verschwinden"]) / 0.7)
    s += skel(P_stand(540, 1280, 1), "victim", "fear", 1, t, op=fade, veil=True, robe=True)
    over = pop_text("DIE STRAFE?", 540, 560, 120, t, T["strafe"] - 0.1, "#fff", glow=True)
    over += pop_text("TÖTEN", 540, 1520, 130, t, T["toeten"], "#fff")
    over += xcross(540, 1470, 380, (t - T["toeten"] - 0.35) / 0.25)
    over += pop_text("VERSCHWINDEN", 540, 1700, 100, t, T["verschwinden"], RED, glow=True)
    return s, (540, 1000, 1.0 + 0.04 * u), over


def shot_down(t, t0, t1):
    u = t - t0
    # victim climbs down the ladder, executioner waits above
    k = ease(clamp((t - t0) / (T["erde0"] - t0 + 0.3)))
    vx = SH0 + 60
    vy = lerp(SURF + 40, CY1, k)
    P = P_stand(vx, vy, 1)
    P["hand"] = (vx + 14, vy - 330); P["hand2"] = (vx - 14, vy - 300)
    vic = skel(P, "victim", "fear", 1, t, veil=True, robe=True)
    surf = skel(P_point(SH1 + 140, SURF, -1), "exec", "stern", -1, t) + skel(P_stand(SH0 - 150, SURF, 1), "exec", "stern", 1, t)
    s = world(t, vic, light=0.6, slab_k=0.0, earth_k=0.0, ladder_k=1.0, surface=surf)
    over = pop_text("WINZIGE KAMMER", 540, 1700, 100, t, T["kammer"] - 0.1, "#fff", glow=True)
    return s, (600, 790, 1.08), over


ITEMS = [("bett", "BETT", (375, 1300)), ("lampe0", "LAMPE", LAMP), ("brot0", "BROT", BREAD), ("wasser0", "WASSER", JUG)]


def shot_items(t, t0, t1):
    vic = skel(P_stand(VX - 20 + 280, CY1, -1), "victim", "fear", -1, t, veil=True, robe=True)
    items = tuple(1 if t >= T[k] - 0.15 else 0 for k, _, _ in ITEMS)
    s = world(t, vic, light=0.6 + 0.4 * items[1], slab_k=0.0, earth_k=0.0, ladder_k=1.0, items=items)
    cur = max([i for i, (k, _, _) in enumerate(ITEMS) if t >= T[k] - 0.15] or [0])
    tx, ty = ITEMS[cur][2]
    z = 2.3
    s += '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="4" opacity="0.8" filter="url(#glow)"></circle>' % (
        f(tx), f(ty - 10), f(60 + 8 * math.sin(t * 8)), RED)
    over = ""
    # checklist at the bottom (screen space)
    for i, (k, lab, _) in enumerate(ITEMS):
        on = t >= T[k] - 0.1
        x = 150 + i * 260
        over += '<g opacity="%s"><rect x="%s" y="1600" width="230" height="80" rx="12" fill="#0a0406" stroke="%s" stroke-width="3"></rect><text x="%s" y="1654" font-family="Anton" font-size="44" text-anchor="middle" fill="%s">%s</text></g>' % (
            f(1 if on else 0.25), x - 115, RED if on else "#555", x, "#fff" if on else "#777", lab)
    return s, (lerp(tx, CH_C[0], 0.35), ty - 80, z), over


def shot_ladder(t, t0, t1):
    k = 1 - ease(clamp((t - T["leiter"]) / (T["ueber"] - T["leiter"])))
    P = P_stand(VX + 150, CY1, 1)
    P["elbow"] = (VX + 190, CY1 - 400); P["hand"] = (VX + 200, CY1 - 480)
    vic = skel(P, "victim", "fear", 1, t, veil=True, robe=True)
    surf = skel(P_stand(SH1 + 90, SURF, -1), "exec", "stern", -1, t)
    s = world(t, vic, light=1.0, slab_k=0.0, earth_k=0.0, ladder_k=k, surface=surf)
    over = pop_text("HOCHGEZOGEN", 540, 1700, 100, t, T["hochgezogen"], "#fff", glow=True)
    return s, (SH0 + 20, 860, 1.35), over


def shot_bury(t, t0, t1):
    u = t - t0
    slab = ease(clamp((t - T["stein"] + 0.1) / 0.7))
    ek = clamp((t - T["erde1"] + 0.1) / 2.2)
    P, h1, h2 = P_dig(SH1 + 230, SURF, -1, t)
    surf = skel(P, "exec", "stern", -1, t) + shovel(h1, h2, t)
    P2, a1, a2 = P_dig(SH0 - 200, SURF, 1, t + 1.3)
    if t > T["erde1"] - 0.3:
        surf += skel(P2, "exec", "stern", 1, t) + shovel(a1, a2, t)
    vic = skel(P_arms_up(VX + 180, CY1, 1, wob=3 * math.sin(t * 9)), "victim", "fear", 1, t, veil=True, robe=True)
    s = world(t, vic, light=1.0, slab_k=slab, earth_k=ek, surface=surf)
    amp = 30 * (1 - clamp((t - T["schaufeln"]) / (T["und_dann"] - T["schaufeln"]))) if t > T["schaufeln"] - 0.3 else 0
    over = ""
    if t > T["schaufeln"] - 0.3:
        over += wave("SCHAUFELN", 160, 1660, 760, amp, t, "#fff", "noise", 3, lab_col="#fff")
    z = 1.08 if t < T["erde1"] else 1.08 + 0.1 * ease(clamp((t - T["erde1"]) / 2))
    return s, (600, 770, z), over


def shot_silence(t, t0, t1):
    vic = skel(P_sit(380, BED[2] - 8, 1), "victim", "fear", 1, t, veil=True, robe=True)
    s = world(t, vic, light=0.8)
    over = wave("STILLE", 160, 1660, 760, 0, t, "#888", "flat", lab_col="#aaa")
    return s, (480, 1150, 1.9), over


def shot_air(t, t0, t1):
    u = t - t0
    br = 10 * math.sin(t * 7)
    P = P_sit(380, BED[2] - 8, 1)
    P["neck"] = (P["neck"][0], P["neck"][1] + br * 0.5); P["head"] = (P["head"][0], P["head"][1] + br)
    P["hand"] = (P["neck"][0] + 30, P["neck"][1] + 10)
    vic = skel(P, "victim", "pain" if t > T["schwer"] else "fear", 1, t, veil=True, robe=True)
    flick = 0.65 + 0.35 * abs(math.sin(t * 9) * math.sin(t * 5.7)) if t > T["flackert"] - 0.3 else 1
    s = world(t, vic, light=0.8 * flick, flame=flick)
    air = 1 - clamp((t - T["luft"]) / (T["schreist"] - T["luft"] + 3))
    over = bar("LUFT", 240, 1640, 600, air, "#5ab0ff")
    over += pop_text("ES BRENNT", 540, 1560, 100, t, T["brennt"], RED, glow=True)
    z = 1.8 + 0.5 * ease(u / (t1 - t0))
    return s, (lerp(500, 420, ease(u / (t1 - t0))), lerp(1150, 1080, ease(u / (t1 - t0))), z), over


def shot_scream(t, t0, t1):
    u = t - t0
    P = P_hammer(CX0 + 140, CY1, -1, t, 9)
    vic = skel(P, "victim", "scream", -1, t, veil=True, robe=True)
    s = world(t, vic, light=0.7)
    # impact flashes on the wall
    if t > T["haemmerst"] - 0.1:
        k = (t * 4.5) % 1
        s += '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="#fff" stroke-width="3" opacity="%s"></circle>' % (CX0 + 2, f(CY1 - 330), f(10 + 50 * k), f(1 - k))
    over = wave("SCHREIE", 160, 1660, 760, 34, t, RED, "noise", 5)
    over += pop_text("NIEMAND", 540, 1520, 110, t, T["niemand"], "#fff", glow=True)
    sh = 6 * math.sin(t * 45)
    return s, (CX0 + 160 + sh, CY1 - 260, 2.1), over


def shot_out(t, t0, t1):
    u = t - t0
    items = (1, 1, 0 if t >= T["weg"] - 0.2 else 1, 1)
    jug_full = 0 if t >= T["wasser1"] + 0.3 else 1
    fl = 1 - ease(clamp((t - T["flamme"]) / (T["aus"] + 0.1 - T["flamme"])))
    vic = skel(P_curl(330, CY1, 1, 3 * math.sin(t * 3)), "victim", "tired", 1, t, veil=True, robe=True, glow=0.4 + 0.6 * fl)
    s = world(t, vic, light=fl, items=items, flame=fl, jug_full=jug_full)
    over = dark(0.85 * (1 - fl))
    over += bar("FLAMME", 240, 1640, 600, fl * 0.6 if t > T["die_flamme"] - 0.3 else 0.6, "#ff8a2a")
    if t < T["die_flamme"]:
        tx, ty = (BREAD if t < T["wasser1"] - 0.1 else JUG)
        cam = (tx, ty - 60, 2.6)
    else:
        cam = (LAMP[0] - 40, LAMP[1] - 40, lerp(2.6, 3.2, ease(clamp((t - T["die_flamme"]) / 1.2))))
    over += pop_text("WEG", 540, 1520, 120, t, T["weg"], RED, glow=True, dur=0.9)
    return s, cam, over


def mini_chamber(t):
    s = '<g transform="translate(-300 -330) scale(0.62)">%s</g>' % (chamber(t, 0.7, 1.0, 0.0, 0.0) .replace('x="-1500"', 'x="0"'))
    return ('<g transform="translate(0 -40)"><g transform="scale(0.85) translate(%s %s)">%s%s</g></g>' % (
        f(-CH_C[0]), f(-CH_C[1] + 60), chamber(t, 0.8, 1.0, 1.0, 0.0), skel(P_sit(380, BED[2] - 8, 1), "victim", "fear", 1, t, veil=True, robe=True)))


def shot_reports(t, t0, t1):
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#030102"></rect>'
    over = card(t, t0, mini_chamber(t), "nach antiken Berichten")
    over += pop_text("ESSEN MIT INS GRAB", 540, 1600, 90, t, T["essen"] - 0.1, "#fff", glow=True, dur=T["getoetet"] - T["essen"] - 0.1)
    over += pop_text("„ROM TÖTET NICHT“", 540, 1600, 90, t, T["getoetet"] - 0.2, RED, glow=True)
    return s, (540, 960, 1.0), over


def shot_city(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#030102"></rect>' + temple(540, 1150, t)
    over = crowd_icons(1450, t)
    over += pop_text("GERECHTIGKEIT", 540, 1700, 110, t, T["gerechtigkeit"] - 0.05, "#fff", glow=True)
    return s, (540, 950, 1.15 + 0.04 * u), over


def shot_end(t, t0, t1):
    u = t - t0
    k = ease(clamp(u / (t1 - t0)))
    br = 6 * math.sin(t * 5)
    vic = skel(P_curl(330, CY1, 1, br), "victim", "tired", 1, t, veil=True, robe=True, glow=0.5)
    city = crowd_icons(-1, t) if False else ""
    s = world(t, vic, light=0.0, flame=0.0)
    over = dark(0.45)
    over += pop_text("EIN GRAB…", 540, 1600, 110, t, T["grab"] - 0.1, RED, glow=True, dur=T["atmest"] - T["grab"] - 0.05)
    over += pop_text("IN DEM DU NOCH ATMEST", 540, 1600, 84, t, T["atmest"] - 0.1, "#fff", glow=True)
    # zoom from the city above down into the grave
    z = lerp(0.95, 2.2, k)
    return s, (lerp(540, 420, k), lerp(820, CY1 - 160, k), z), over


SHOTS = [
    (0.0, shot_hook), (T["du_bist"] - 0.1, shot_priest), (T["man_wirft"] - 0.1, shot_accused), (T["die_strafe"] - 0.1, shot_punish),
    (T["sie_fuehren"] - 0.1, shot_down), (T["bett"] - 0.25, shot_items), (T["dann1"] - 0.1, shot_ladder), (T["ueber"] - 0.1, shot_bury),
    (T["und_dann"] - 0.1, shot_silence), (T["die_lampe"] - 0.1, shot_air), (T["schreist"] - 0.15, shot_scream), (T["das_brot"] - 0.1, shot_out),
    (T["nach"] - 0.1, shot_reports), (T["fuer1"] - 0.1, shot_city), (T["fuer2"] - 0.1, shot_end),
]
