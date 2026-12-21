
# ================= Eherner Stier shots (style v3) =================
KEY = {w.lower() for w in ["Schreie", "Stier", "gebaut", "eherne", "Sizilien", "Jahrhundert", "Tyrann", "Phalaris", "Hinrichtung", "Perilaos",
                           "Bronze", "hohl", "Tür", "hinein", "ab", "Feuer", "warm", "heiß", "glühend", "schreist", "Wände", "Röhren",
                           "Schrei", "Brüllen", "Musik", "Erfinder", "Ersten", "hineinsteigen"]}
CHUNKS = make_chunks()
GY = 300  # ground under the bull (bull-local)


def heat_col(h):
    """bronze -> orange -> glowing red"""
    if h < 0.5:
        k = h / 0.5
        a, b = (138, 92, 46), (214, 110, 40)
    else:
        k = (h - 0.5) / 0.5
        a, b = (214, 110, 40), (255, 60, 30)
    return "#%02x%02x%02x" % tuple(int(lerp(a[i], b[i], k)) for i in range(3))


BODY = ("M -230 -130 C -170 -205, 150 -205, 255 -150 C 315 -118, 325 -20, 295 40 C 272 92, 205 112, 150 112 "
        "L -170 112 C -235 112, -268 62, -268 0 C -268 -60, -258 -105, -230 -130 Z")
HEAD = ("M -228 -128 C -270 -150, -330 -140, -360 -110 C -385 -85, -400 -40, -425 0 C -440 25, -425 50, -395 50 "
        "L -350 48 C -318 44, -295 25, -280 5 C -262 -20, -250 -60, -246 -95 Z")
HORNS = ("M -322 -128 C -338 -175, -385 -195, -410 -178 C -390 -178, -360 -160, -345 -120 Z "
         "M -276 -138 C -268 -185, -235 -200, -212 -192 C -232 -186, -250 -165, -258 -130 Z")
TAIL = "M 300 -110 C 345 -85, 345 30, 325 95"


def bull(t, heat=0.0, xray=0.0, door=0.0, smoke=0.0, pipes=0.0, wave=0.0, inside=None, fire=0.0, uid="b"):
    """bronze bull facing left, bull-local coords (belly centre 0,0; ground y=GY)."""
    c1 = heat_col(heat)
    c2 = heat_col(max(0, heat - 0.35))
    o = ['<defs><linearGradient id="%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="0.55" stop-color="%s"/>'
         '<stop offset="1" stop-color="%s"/></linearGradient></defs>' % (uid, "#d9a066" if heat < 0.4 else heat_col(min(1, heat + 0.2)), c1, c2)]
    if fire > 0:
        o.append('<ellipse cx="0" cy="%s" rx="420" ry="160" fill="#ff5a1a" opacity="%s" filter="url(#xBlur14)"></ellipse>' % (GY - 40, f(0.25 * fire)))
    # stone base
    o.append('<rect x="-330" y="%s" width="680" height="40" rx="4" fill="url(#xStone)" stroke="#ff2d55" stroke-width="2"></rect>' % (GY))
    # legs
    for lx in (-205, -140, 165, 225):
        o.append('<path d="M %s 70 L %s %s L %s %s L %s 70 Z" fill="url(#%s)" stroke="#3a1a08" stroke-width="4"></path>' % (
            lx - 24, lx - 18, GY - 18, lx + 18, GY - 18, lx + 24, uid))
        o.append('<rect x="%s" y="%s" width="44" height="20" rx="4" fill="#2a1408"></rect>' % (lx - 22, GY - 20))
    # fire between legs
    if fire > 0:
        o.append('<g opacity="%s">%s</g>' % (f(min(1, fire * 1.3)), flames(10, GY, 170, 230 * fire, t, 3)))
        for i in range(4):
            o.append('<rect x="%s" y="%s" width="120" height="18" rx="8" fill="#2a170c" transform="rotate(%s %s %s)"></rect>' % (
                -90 + i * 40, GY - 6, (i * 13) % 20 - 10, -30 + i * 40, GY + 3))
    op = 1 - 0.55 * xray
    # tail
    o.append('<path d="%s" stroke="url(#%s)" stroke-width="16" fill="none" stroke-linecap="round" opacity="%s"></path>' % (TAIL, uid, f(op)))
    o.append('<ellipse cx="325" cy="105" rx="14" ry="22" fill="%s" opacity="%s"></ellipse>' % (c2, f(op)))
    # neon glow outline
    for d_ in (BODY, HEAD):
        o.append('<path d="%s" fill="none" stroke="#ff2d55" stroke-width="18" opacity="0.35" filter="url(#xBlur6)"></path>' % d_)
    if heat > 0.55:
        o.append('<path d="%s" fill="#ff3a10" opacity="%s" filter="url(#xBlur14)"></path>' % (BODY, f((heat - 0.55) * 1.2)))
    o.append('<path d="%s" fill="url(#%s)" opacity="%s" stroke="#3a1a08" stroke-width="5"></path>' % (BODY, uid, f(op)))
    # inside (x-ray victim)
    if inside:
        o.append('<g opacity="%s">%s</g>' % (f(max(xray, 0.0)), inside))
    # door
    dk = ease(clamp(door))
    op_d = op * (1 - 0.85 * xray)
    o.append('<rect x="-60" y="-70" width="125" height="120" rx="14" fill="#120604" opacity="%s"></rect>' % f(max(dk, 0.0) * op_d))
    o.append('<g transform="translate(-60 0) scale(%s 1) translate(60 0)" opacity="%s">'
             '<rect x="-60" y="-70" width="125" height="120" rx="14" fill="url(#%s)" stroke="#2a1006" stroke-width="5"></rect>'
             '<circle cx="45" cy="-10" r="11" fill="none" stroke="#2a1006" stroke-width="5"></circle>'
             '<rect x="-66" y="-55" width="14" height="22" fill="#2a1006"></rect><rect x="-66" y="15" width="14" height="22" fill="#2a1006"></rect></g>' % (
                 f(1 - 1.9 * dk if dk < 0.5 else -0.9 * (dk - 0.5) * 2 - 0.0), f(op_d), uid))
    # panel seams + rivets + muscle highlights
    o.append('<g opacity="%s" stroke="#4a2410" stroke-width="3" fill="none">'
             '<path d="M -120 -180 C -110 -60, -110 40, -120 112"></path><path d="M 130 -185 C 140 -60, 140 40, 130 112"></path>'
             '<path d="M -268 0 C -100 25, 100 25, 300 0"></path></g>' % f(op * 0.8))
    for rx_ in range(-250, 300, 38):
        o.append('<circle cx="%s" cy="%s" r="4" fill="#f0c080" opacity="%s"></circle>' % (rx_, 8 + 0.0004 * rx_ * rx_ * 0 + 14, f(op * 0.6)))
    o.append('<path d="M -200 -150 C -120 -185, 60 -190, 200 -160" stroke="#ffe0a0" stroke-width="6" fill="none" opacity="%s" stroke-linecap="round"></path>' % f(op * 0.45))
    # head
    o.append('<path d="%s" fill="#f0d090" stroke="#3a1a08" stroke-width="4"></path>' % HORNS)
    o.append('<path d="%s" fill="url(#%s)" opacity="%s" stroke="#3a1a08" stroke-width="5"></path>' % (HEAD, uid, f(op)))
    o.append('<path d="M -300 -132 C -310 -150, -330 -155, -340 -140" fill="%s" stroke="#3a1a08" stroke-width="3"></path>' % c1)  # ear
    o.append('<ellipse cx="-338" cy="-72" rx="14" ry="9" fill="#1a0804"></ellipse><circle cx="-342" cy="-74" r="4" fill="%s"></circle>' % (
        "#ff2a3d" if heat > 0.3 else "#5a2a10"))
    o.append('<ellipse cx="-410" cy="22" rx="9" ry="6" fill="#0a0402"></ellipse>')
    o.append('<path d="M -425 30 C -440 50, -410 62, -395 48" stroke="#e8b060" stroke-width="5" fill="none"></path>')  # nose ring
    o.append('<path d="M -360 40 L -335 44" stroke="#1a0804" stroke-width="4"></path>')  # mouth slit
    # pipes inside head
    if pipes > 0:
        pd = "M 0 -20 C -120 -120, -230 -110, -300 -70 C -340 -45, -380 -5, -405 20"
        o.append('<path d="%s" stroke="#ffcc66" stroke-width="12" fill="none" opacity="%s" filter="url(#xBlur3)"></path>' % (pd, f(pipes * 0.6)))
        o.append('<path d="%s" stroke="#ffe7b0" stroke-width="5" fill="none" opacity="%s"></path>' % (pd, f(pipes)))
        o.append('<path d="M -300 -70 C -330 -80, -370 -40, -380 -10" stroke="#ffe7b0" stroke-width="4" fill="none" opacity="%s"></path>' % f(pipes))
        if wave > 0:
            pts = [(0, -20), (-60, -75), (-120, -100), (-180, -100), (-240, -88), (-300, -70), (-350, -35), (-405, 20)]
            for i in range(6):
                k = ((t * 1.6 + i / 6) % 1) * (len(pts) - 1)
                a = int(k)
                p = lerp_pt(pts[a], pts[min(a + 1, len(pts) - 1)], k - a)
                o.append('<circle cx="%s" cy="%s" r="10" fill="#ff2a3d" opacity="%s" filter="url(#glow)"></circle>' % (f(p[0]), f(p[1]), f(wave)))
    # sound rings from the mouth
    if wave > 0:
        for i in range(4):
            k = (t * 1.4 + i * 0.25) % 1
            o.append('<path d="M %s %s A %s %s 0 0 0 %s %s" stroke="#ff2a3d" stroke-width="%s" fill="none" opacity="%s"></path>' % (
                f(-440 - 20), f(20 - 40 - k * 160), f(40 + k * 160), f(40 + k * 160), f(-440 - 20), f(20 + 40 + k * 160), f(8 - 5 * k), f(wave * (1 - k))))
    # smoke from nostrils
    if smoke > 0:
        for i in range(10):
            k = (t * 0.6 + i * 0.1) % 1
            o.append('<circle cx="%s" cy="%s" r="%s" fill="#6a6a72" opacity="%s" filter="url(#xBlur6)"></circle>' % (
                f(-415 - k * 120 + 15 * math.sin(t * 2 + i)), f(10 - k * 300), f(14 + k * 50), f(smoke * 0.5 * (1 - k))))
    if heat > 0.7:
        for i in range(5):  # heat shimmer
            yy = -230 - i * 30 - (t * 60 % 30)
            o.append('<path d="M -200 %s q 40 -12 80 0 t 80 0 t 80 0 t 80 0" stroke="#ff8a4a" stroke-width="3" fill="none" opacity="0.25"></path>' % f(yy))
    return "".join(o)


def inner_victim(t, pound=True, expr="scream", s=0.64, dx=30):
    """x-ray victim crouched inside the belly, fists against the wall."""
    P = kneel(0, 0, -1) if "kneel" in globals() else stand(0, 0, -1)
    ph = math.sin(t * 14)
    if pound:
        P["elbow"] = (-80, -220); P["hand"] = (-150 + 14 * ph, -290)
        P["elbow2"] = (-40, -200); P["hand2"] = (-130 - 14 * ph, -230)
    g_ = character(P, -1, "victim", expr, t=t)
    return '<g transform="translate(%s 105) scale(%s)">%s</g>' % (f(dx), f(s), g_)


def bull_at(svg, x, y, s):
    return '<g transform="translate(%s %s) scale(%s)">%s</g>' % (f(x), f(y), f(s), svg)


# ---------------- scenery ----------------
def greek_bg(t, moon=True, fireglow=0.0):
    r = random.Random(11)
    o = ['<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#xSky)"></rect>']
    for i in range(70):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-400, 1500)), f(r.uniform(-500, 500)), f(r.uniform(0.8, 2)), f(r.uniform(0.2, 0.7))))
    if moon:
        o.append('<circle cx="820" cy="60" r="130" fill="#ff2d55" opacity="0.08" filter="url(#xBlur14)"></circle><circle cx="820" cy="60" r="58" fill="#f2e6e6"></circle>')
    # sea
    o.append('<rect x="-1500" y="600" width="4080" height="200" fill="#07101e"></rect>')
    for i in range(10):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#f2e6e6" stroke-width="3" opacity="0.3"></line>' % (
            f(790 + 10 * math.sin(t * 2 + i)), f(610 + i * 16), f(850 + 10 * math.sin(t * 2 + i)), f(610 + i * 16)))
    # hill + temple
    o.append('<path d="M -600 640 Q -100 480 300 560 Q 600 620 1700 600 L 1700 2000 L -600 2000 Z" fill="#0c0608" stroke="#ff2d55" stroke-width="2"></path>')
    o.append(temple(-20, 520, 0.7))
    # cypress trees
    for x, h in ((380, 220), (430, 170), (1150, 240)):
        o.append('<path d="M %s %s Q %s %s %s %s Q %s %s %s %s Z" fill="#06030a" stroke="#ff2d55" stroke-width="2"></path>' % (
            x - 22, 600, x - 30, 600 - h * 0.6, x, 600 - h, x + 30, 600 - h * 0.6, x + 22, 600))
    # stone floor
    o.append('<rect x="-1500" y="900" width="4080" height="2000" fill="url(#xStone)" opacity="0.5"></rect>')
    for i in range(14):
        o.append('<line x1="-1500" y1="%s" x2="2600" y2="%s" stroke="#000" stroke-width="2" opacity="0.4"></line>' % (900 + i * i * 6, 900 + i * i * 6))
    if fireglow > 0:
        o.append('<rect x="-1500" y="-1500" width="4080" height="4000" fill="#ff5a1a" opacity="%s"></rect>' % f(0.08 * fireglow))
    return "".join(o)


def temple(x, y, s):
    o = ['<g transform="translate(%s %s) scale(%s)">' % (f(x), f(y), f(s))]
    o.append('<path d="M -40 -330 L 240 -420 L 520 -330 Z" fill="#1a1012" stroke="#ff2d55" stroke-width="3"></path>')
    o.append('<rect x="-40" y="-330" width="560" height="30" fill="#1a1012" stroke="#ff2d55" stroke-width="3"></rect>')
    for i in range(7):
        cx = -10 + i * 83
        o.append('<rect x="%s" y="-300" width="34" height="270" fill="#20161a" stroke="#ff2d55" stroke-width="2"></rect>' % f(cx))
        for k in range(3):
            o.append('<line x1="%s" y1="-295" x2="%s" y2="-35" stroke="#000" stroke-width="2" opacity="0.5"></line>' % (f(cx + 9 + k * 8), f(cx + 9 + k * 8)))
    for k in range(3):
        o.append('<rect x="%s" y="%s" width="%s" height="14" fill="#1a1012" stroke="#ff2d55" stroke-width="2"></rect>' % (-50 - k * 12, -30 + k * 14, 580 + k * 24))
    o.append('</g>')
    return "".join(o)


def throne(x, y):
    return ('<g><rect x="%s" y="%s" width="200" height="420" rx="16" fill="#2a1418" stroke="#e8b060" stroke-width="5"></rect>'
            '<rect x="%s" y="%s" width="240" height="40" rx="8" fill="#3a1c20" stroke="#e8b060" stroke-width="4"></rect>'
            '<circle cx="%s" cy="%s" r="22" fill="#e8b060"></circle><circle cx="%s" cy="%s" r="22" fill="#e8b060"></circle></g>') % (
        f(x - 100), f(y - 420), f(x - 120), f(y - 160), f(x - 100), f(y - 420), f(x + 100), f(y - 420))


def wreath(hx, hy, s=1.0):
    o = []
    for i in range(9):
        a = math.radians(200 + i * 18)
        px, py = hx + math.cos(a) * 46 * s, hy - 18 * s + math.sin(a) * 34 * s
        o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#e8b060" transform="rotate(%s %s %s)"></ellipse>' % (
            f(px), f(py), f(12 * s), f(5 * s), f(math.degrees(a) + 90), f(px), f(py)))
    return "".join(o)


def tyrant(t, x, y, face=1, expr="grin", gesture=0.0):
    P = stand(x, y, face)
    k = ease(clamp(gesture))
    P["elbow"] = (x + 50 * face, lerp(y - 270, y - 330, k)); P["hand"] = (x + lerp(60, 120, k) * face, lerp(y - 200, y - 400, k))
    o = character(P, face, "judge", expr, t=t)
    hx, hy = P["head"]
    o += wreath(hx + 4 * face, hy + 38, 0.9)
    return o


def note(x, y, s=1.0, col="#ff2a3d"):
    return ('<g transform="translate(%s %s) scale(%s)"><ellipse cx="0" cy="0" rx="16" ry="12" fill="%s" transform="rotate(-20)"></ellipse>'
            '<rect x="12" y="-70" width="6" height="70" fill="%s"></rect><path d="M 18 -70 q 30 10 20 40" stroke="%s" stroke-width="6" fill="none"></path></g>') % (
        f(x), f(y), f(s), col, col, col)


def sparks(t, x, y, t0, n=14, seed=2):
    k = (t - t0) % 0.6
    r = random.Random(seed + int((t - t0) / 0.6))
    o = []
    for i in range(n):
        a = math.radians(r.uniform(200, 340)); v = r.uniform(200, 500)
        px = x + math.cos(a) * v * k; py = y + math.sin(a) * v * k + 600 * k * k
        o.append('<circle cx="%s" cy="%s" r="3" fill="#ffd27a" opacity="%s"></circle>' % (f(px), f(py), f(clamp(1 - k / 0.6))))
    return "".join(o)


def stamp(word, t, t0, col="#ff2a3d", y=1300, size=130, w=600, rot_=-7):
    if t < t0:
        return ""
    k = clamp((t - t0) / 0.18)
    return ('<g transform="translate(540 %s) rotate(%s) scale(%s)" opacity="%s"><rect x="%s" y="-100" width="%s" height="160" rx="10" fill="none" stroke="%s" stroke-width="12"></rect>'
            '<text x="0" y="30" font-family="Anton" font-size="%s" text-anchor="middle" fill="%s">%s</text></g>') % (
        y, rot_, f(2.2 - 1.2 * k), f(k), -w / 2, w, col, size, col, word)


# --------------------------- shots ---------------------------
def hook_frame(t, heat=0.85):
    """the loop frame: bull on fire, x-ray victim pounding inside, smoke + roar rings."""
    s = greek_bg(t, fireglow=1.0)
    b = bull(t, heat=heat, xray=0.75, smoke=1.0, pipes=0.6, wave=0.9, inside=inner_victim(t), fire=1.0, uid="bh")
    return s + bull_at(b, 560, 900, 1.25)


def shot_hook(t, t0, t1):
    s = hook_frame(t)
    z = 1.9 - 0.35 * ease(clamp(t / 1.2))
    over = '<rect width="1080" height="1920" fill="#ff0030" opacity="%s"></rect>' % f(0.07 * (0.5 + 0.5 * math.sin(t * 20)))
    over += pop_text("HÖR GENAU HIN…", 540, 1560, 110, t, -0.3, "#fff", dur=T["und_genau"] + 0.3)
    return s, (440, 840, z), over


def shot_built(t, t0, t1):
    u = t - t0
    s = greek_bg(t, fireglow=0.8)
    b = bull(t, heat=0.75, xray=0.6, smoke=0.8, pipes=1.0, wave=0.0, inside=inner_victim(t, True, "pain"), fire=0.8, uid="b1")
    s += bull_at(b, 560, 900, 1.25)
    over = pop_text("GEBAUT, UM SCHREIE", 540, 1500, 90, t, T["gebaut"] - 0.2, "#fff")
    over += pop_text("ZU VERWANDELN", 540, 1610, 90, t, T["gebaut"] - 0.05, "#ff2a3d", glow=True)
    return s, (400 - 30 * u, 800, 1.7 - 0.12 * u), over


def shot_title(t, t0, t1):
    u = t - t0
    s = greek_bg(t)
    s += bull_at(bull(t, heat=0.0, uid="b2"), 540, 980, 1.2)
    over = pop_text("DER EHERNE STIER", 540, 1500, 128, t, T["eherne"] - 0.1, "#ff2a3d", "Pirata One", glow=True)
    return s, (540, 820, 1.0 + 0.04 * u), over


def shot_sicily(t, t0, t1):
    u = t - t0
    s = greek_bg(t)
    over = pop_text("SIZILIEN", 540, 1250, 130, t, T["sizilien"], "#fff", dur=T["sechstes"] - T["sizilien"] - 0.1)
    over += pop_text("6. JH. V. CHR.", 540, 1250, 120, t, T["sechstes"], "#ff2a3d", glow=True)
    return s, (lerp(300, 620, ease(u / (t1 - t0))), 430, 1.15), over


def shot_tyrant(t, t0, t1):
    u = t - t0
    s = greek_bg(t, moon=False) + throne(540, 1000)
    s += tyrant(t, 540, 1000, 1, "grin" if t > T["hinrichtung"] else "stern", (t - T["hinrichtung"]) / 0.4)
    for i, x in enumerate((250, 830)):
        G = stand(x, 1020, 1 if i == 0 else -1)
        G["elbow"] = (x + (30 if i == 0 else -30), 800); G["hand"] = (x + (40 if i == 0 else -40), 720)
        s += character(G, 1 if i == 0 else -1, "exec", "stern", hat="cap", t=t)
        s += '<line x1="%s" y1="560" x2="%s" y2="1020" stroke="#8a6a50" stroke-width="7"></line><path d="M %s 560 l -12 -40 l 24 0 Z" fill="#c0c0c8"></path>' % (
            x + (40 if i == 0 else -40), x + (40 if i == 0 else -40), x + (40 if i == 0 else -40))
    over = pop_text("PHALARIS", 540, 1380, 140, t, T["phalaris"], "#ff2a3d", "Pirata One", glow=True, dur=T["hinrichtung"] - T["phalaris"] - 0.1)
    over += stamp("TYRANN", t, T["tyrann"], "#fff", 1560, 90, 400, -5) if t < T["phalaris"] else ""
    over += pop_text("EINE HINRICHTUNG,", 540, 1380, 90, t, T["hinrichtung"], "#fff")
    over += pop_text("DIE MAN NIE VERGISST", 540, 1490, 90, t, T["vergisst"] - 0.4, "#ff2a3d", glow=True)
    cam = (540, 700, 1.35 + 0.05 * u) if t < T["hinrichtung"] else (560, 640, 1.9)
    return s, cam, over


def shot_workshop(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#bg)"></rect>'
    s += '<rect x="-1500" y="1200" width="4080" height="2000" fill="url(#xStone)" opacity="0.6"></rect>'
    s += bull_at(bull(t, heat=0.05, uid="b3"), 620, 900, 1.0)
    P = stand(160, 1200, 1)
    sw = 0.5 + 0.5 * math.sin(t * 9)
    P["elbow"] = (220, 900 - 40 * sw); P["hand"] = (290, lerp(820, 960, sw))
    s += character(P, 1, "crowd", "grin", hat="cap", t=t)
    hx, hy = P["hand"]
    s += '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#6a4a30" stroke-width="10" stroke-linecap="round"></line>' % (f(hx - 10), f(hy + 10), f(hx + 40), f(hy - 50))
    s += '<rect x="%s" y="%s" width="50" height="30" rx="4" fill="#5a5a64" transform="rotate(-40 %s %s)"></rect>' % (f(hx + 20), f(hy - 70), f(hx + 45), f(hy - 55))
    if sw > 0.8:
        s += sparks(t, 330, 900, 0, 16, 4)
    over = pop_text("PERILAOS", 540, 1500, 120, t, T["perilaos"], "#fff", glow=True, dur=T["stier3"] - T["perilaos"] + 0.4)
    over += pop_text("BRONZE", 540, 1500, 140, t, T["bronze"] - 0.05, "#e8a050", glow=True)
    return s, (440, 860, 1.15 + 0.05 * u), over


def shot_hollow(t, t0, t1):
    u = t - t0
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#bg)"></rect>'
    x_ = ease(clamp((t - T["innen"] + 0.1) / 0.5))
    door = 0.0
    s += bull_at(bull(t, heat=0.05, xray=x_, uid="b4"), 560, 900, 1.25)
    # highlight the door outline
    if t >= T["tuer"] - 0.2:
        k = clamp((t - T["tuer"] + 0.2) / 0.3)
        s += '<rect x="%s" y="%s" width="%s" height="%s" rx="18" fill="none" stroke="#ff2a3d" stroke-width="8" opacity="%s" filter="url(#glow)"></rect>' % (
            f(560 - 60 * 1.25 - 8), f(900 - 70 * 1.25 - 8), f(125 * 1.25 + 16), f(120 * 1.25 + 16), f(k * (0.6 + 0.4 * math.sin(t * 10))))
    over = pop_text("INNEN HOHL", 540, 1500, 120, t, T["innen"], "#fff", dur=T["tuer"] - T["innen"] - 0.5)
    over += pop_text("EINE TÜR", 540, 1500, 120, t, T["tuer"] - 0.3, "#ff2a3d", glow=True)
    cam = (560, 880, 1.35) if t < T["tuer"] - 0.4 else (560, 880, 2.2)
    return s, cam, over


def shot_inside(t, t0, t1):
    """they open the door and push you in; door slams at 'ab'."""
    s = greek_bg(t, moon=False)
    op = ease(clamp((t - T["sie_oeffnen"]) / 0.5))
    shut = ease(clamp((t - T["ab"] + 0.15) / 0.15))
    door = op * (1 - shut)
    push = ease(clamp((t - T["stossen"]) / 0.9))
    inside = None
    b = bull(t, heat=0.05, door=door, uid="b5", xray=0.0)
    s += bull_at(b, 560, 900, 1.25)
    # victim + guards (world coords; door centre ~ (563, 888))
    if push < 1:
        vx = lerp(820, 600, push); vy = lerp(1270, 1000, push)
        V = stand(vx, vy, -1)
        V["elbow"] = (vx - 50, vy - 300); V["hand"] = (vx - 90, vy - 380)
        sc = lerp(1.0, 0.45, push)
        s += '<g transform="translate(%s %s) scale(%s) translate(%s %s)">%s</g>' % (f(vx), f(vy), f(sc), f(-vx), f(-vy), character(V, -1, "victim", "scream", t=t))
    for i, gx in enumerate((900, 1000)):
        G = stand(gx - 100 * push, 1280, -1)
        G["elbow"] = (gx - 100 * push - 60, 1000); G["hand"] = (gx - 100 * push - 130, 980)
        s += character(G, -1, "exec", "stern", hat="hood" if i == 0 else "cap", t=t)
    over = ""
    if t >= T["ab"] - 0.05:
        over = stamp("VERRIEGELT", t, T["ab"] - 0.05, "#ff2a3d", 1500, 110, 620, -6)
    cam = (640, 950, 1.25) if t < T["ab"] - 0.2 else (560, 880, 2.0)
    return s, cam, over


def shot_fire(t, t0, t1):
    u = t - t0
    fire = ease(clamp((t - T["feuer"] + 0.3) / 0.8))
    heat = 0.0
    for key, val in (("warm", 0.33), ("heiss", 0.66), ("gluehend", 1.0)):
        heat = max(heat, val * ease(clamp((t - T[key] + 0.1) / 0.4)))
    s = greek_bg(t, moon=False, fireglow=fire)
    s += bull_at(bull(t, heat=heat, fire=fire, smoke=heat, uid="b6"), 560, 900, 1.25)
    # thermometer
    over = ('<g transform="translate(930 1050)"><rect x="-22" y="-300" width="44" height="320" rx="22" fill="#000" stroke="#fff" stroke-width="4" opacity="0.8"></rect>'
            '<rect x="-12" y="%s" width="24" height="%s" rx="12" fill="%s"></rect><circle cx="0" cy="30" r="34" fill="%s" stroke="#fff" stroke-width="4"></circle></g>') % (
        f(10 - 300 * heat), f(300 * heat + 5), heat_col(heat), heat_col(max(heat, 0.2)))
    over += pop_text("FEUER", 540, 1520, 130, t, T["feuer"], "#ff7a1a", glow=True, dur=T["warm"] - T["feuer"] - 0.1)
    over += pop_text("WARM", 540, 1520, 130, t, T["warm"], "#e8a050", dur=T["heiss"] - T["warm"] - 0.05)
    over += pop_text("HEISS", 540, 1520, 140, t, T["heiss"], "#ff7a1a", glow=True, dur=T["gluehend"] - T["heiss"] - 0.05)
    over += pop_text("GLÜHEND!", 540, 1520, 160, t, T["gluehend"], "#ff2a3d", glow=True)
    cam = (520, 980, 1.25 + 0.05 * u) if t < T["gluehend"] else (520, 900, 1.6)
    return s, cam, over


def shot_pound(t, t0, t1):
    """inside the belly: red-hot walls, x-ray victim screaming and pounding."""
    s = '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#2a0604"></rect>'
    s += '<ellipse cx="540" cy="880" rx="560" ry="420" fill="#ff3a10" opacity="0.35" filter="url(#xBlur14)"></ellipse>'
    s += '<path d="M -200 1250 Q 540 1420 1280 1250 L 1280 1800 L -200 1800 Z" fill="#ff5a1a" opacity="0.5"></path>'
    s += '<path d="M -200 450 Q 540 250 1280 450" stroke="#ffb060" stroke-width="10" fill="none" opacity="0.6"></path>'
    for i in range(6):
        s += '<circle cx="%s" cy="%s" r="6" fill="#ffd27a" opacity="0.6"></circle>' % (f(60 + i * 190), f(400 - 30 * math.sin(i)))
    P = kneel(540, 1240, -1) if "kneel" in globals() else stand(540, 1240, -1)
    ph = math.sin(t * 14)
    P["elbow"] = (420, 1010); P["hand"] = (330 + 20 * ph, 930)
    P["elbow2"] = (470, 1040); P["hand2"] = (350 - 20 * ph, 1000)
    s += character(P, -1, "victim", "scream", t=t)
    # impact marks where fists hit
    if ph > 0.8:
        s += impact_star(320, 930, 1.0, 50) if "impact_star" in globals() else ""
    over = pop_text("DU HÄMMERST", 540, 1560, 110, t, T["haemmerst"] - 0.1, "#fff", glow=True)
    return s, (480 + 10 * math.sin(t * 30), 1020, 1.9), over


def shot_pipes(t, t0, t1):
    u = t - t0
    w = ease(clamp((t - T["verwandeln"]) / 0.4))
    s = greek_bg(t, moon=False, fireglow=1.0)
    b = bull(t, heat=0.9, xray=0.85, pipes=ease(clamp((t - T["roehren"] + 0.2) / 0.4)), wave=w, smoke=0.5,
             inside=inner_victim(t), fire=1.0, uid="b7")
    s += bull_at(b, 560, 900, 1.25)
    over = pop_text("RÖHREN", 540, 1520, 130, t, T["roehren"] - 0.1, "#ffcc66", glow=True, dur=T["verwandeln"] - T["roehren"] + 0.05)
    over += pop_text("SCHREI ➜ BRÜLLEN", 540, 1520, 110, t, T["schrei"] - 0.1, "#ff2a3d", glow=True)
    cam = (330, 820, 1.5) if t < T["bruellen"] else (260 - 20 * (t - T["bruellen"]), 820, 1.7)
    return s, cam, over


def shot_audience(t, t0, t1):
    u = t - t0
    s = greek_bg(t, moon=False, fireglow=0.8)
    s += bull_at(bull(t, heat=0.9, fire=1.0, smoke=0.8, wave=0.8, uid="b8"), 900, 700, 0.6)
    s += throne(300, 1150) + tyrant(t, 300, 1150, 1, "grin", 0.6)
    for i, x in enumerate((-40, 560, 720)):
        P = stand(x, 1320, 1 if x < 300 else -1)
        bob = 4 * math.sin(t * 8 + i)
        P = shift_pose(P, 0, bob)
        P["elbow"] = (x + 40, 1060); P["hand"] = (x + 70, 990)
        s += character(P, 1, "crowd" if i != 1 else "woman", "grin", hat="cap" if i != 1 else "coif", t=t)
        hx, hy = P["hand"]
        s += '<path d="M %s %s l 30 0 l -6 40 l -18 0 Z" fill="#e8b060"></path>' % (f(hx - 15), f(hy - 30))  # cup
    for i in range(5):
        k = (t * 0.7 + i * 0.2) % 1
        s += note(560 + i * 80 - k * 200, 600 - k * 300, 1.0, "#ff2a3d" if i % 2 else "#ffcc66").replace('<g ', '<g opacity="%s" ' % f(1 - k), 1)
    over = pop_text("WIE MUSIK", 540, 1560, 130, t, T["musik"] - 0.05, "#ff2a3d", "Pirata One", glow=True)
    return s, (520, 900, 1.05 + 0.05 * u), over


def shot_inventor(t, t0, t1):
    u = t - t0
    s = greek_bg(t, moon=False)
    push = ease(clamp((t - T["ersten"] + 0.2) / 0.9))
    s += bull_at(bull(t, heat=0.05, door=1.0 - ease(clamp((t - T["ersten"] + 0.3) / 0.2)), uid="b9"), 560, 900, 1.25)
    vx = lerp(820, 620, push); vy = lerp(1270, 1000, push)
    V = stand(vx, vy, -1)
    V["elbow"] = (vx + 50, vy - 300); V["hand"] = (vx + 100, vy - 370)
    sc = lerp(1.0, 0.5, push)
    if push < 0.98:
        s += '<g transform="translate(%s %s) scale(%s) translate(%s %s)">%s</g>' % (
            f(vx), f(vy), f(sc), f(-vx), f(-vy), character(V, -1, "crowd", "fear", hat="cap", t=t))
    s += tyrant(t, 180, 1290, 1, "grin", (t - T["phalaris2"]) / 0.4)
    over = pop_text("DER ERFINDER?", 540, 1560, 110, t, T["erfinder"] - 0.1, "#fff", dur=T["ersten"] - T["erfinder"])
    over += pop_text("ALS ERSTER", 540, 1560, 140, t, T["ersten"] - 0.05, "#ff2a3d", "Pirata One", glow=True)
    cam = (520, 900, 1.15) if t < T["ersten"] else (620, 960, 1.5 + 0.1 * (t - T["ersten"]))
    return s, cam, over


def shot_loop(t, t0, t1):
    """ends on the same picture as the hook -> seamless loop."""
    s = hook_frame(t)
    k = ease(clamp((t - t0) / (t1 - t0)))
    over = pop_text("FOLGE FÜR TEIL 6", 540, 1700, 64, t, T["denn"] + 0.3, "#fff")
    return s, (lerp(520, 440, k), lerp(880, 840, k), lerp(1.4, 1.9, k)), over


SHOTS = [
    (0.0, shot_hook), (T["und_genau"] - 0.1, shot_built), (T["das_ist"] - 0.1, shot_title), (T["sizilien"] - 0.1, shot_sicily),
    (T["tyrann"] - 0.25, shot_tyrant), (T["also"] - 0.1, shot_workshop), (T["innen"] - 0.15, shot_hollow),
    (T["sie_oeffnen"] - 0.1, shot_inside), (T["darunter"] - 0.1, shot_fire), (T["du_schreist"] - 0.1, shot_pound),
    (T["doch"] - 0.1, shot_pipes), (T["zuschauer"] - 0.1, shot_audience), (T["erfinder"] - 0.4, shot_inventor),
    (T["denn"] - 0.1, shot_loop),
]
