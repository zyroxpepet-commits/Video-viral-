
# ================= Eiserne Jungfrau shots — x-ray style =================
KEY = {w.lower() for w in ["eiserne", "Frau", "STACHELN", "Eisernen", "Jungfrau", "Nürnberg", "Legende", "Sarg", "Eisen", "Innen",
                           "Eisenstacheln", "Tür", "Rücken", "Augen", "langsam", "Spitzen", "näher", "ausweichen", "Stacheln",
                           "sofort", "töten", "Dunkeln", "Stunde", "Tage", "Schlimmste", "Historiker", "1800", "zusammengebaut",
                           "nie", "benutzt", "gebaut", "genau", "einsperren"]}
CHUNKS = make_chunks()

MX, MY = 540, 1500          # maiden centre-bottom
MW, MH = 330, 860           # body width / height (without head)
TOP = MY - MH
VS = 1.55                   # victim scale
DEFS12 = ('<defs><linearGradient id="mIron" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1a1c24"></stop><stop offset="0.5" stop-color="#4a4e5c"></stop>'
          '<stop offset="1" stop-color="#16181e"></stop></linearGradient>'
          '<linearGradient id="mIn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0a0b10"></stop><stop offset="0.5" stop-color="#1e2028"></stop><stop offset="1" stop-color="#0a0b10"></stop></linearGradient>'
          '<radialGradient id="mTorch" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ff7a2a" stop-opacity="0.45"></stop><stop offset="1" stop-color="#ff7a2a" stop-opacity="0"></stop></radialGradient>'
          '<linearGradient id="mNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050818"></stop><stop offset="1" stop-color="#1a2a5a"></stop></linearGradient></defs>')


def body_path(inset=0):
    """sarcophagus outline (shoulders, waist, hem) — front view."""
    w = MW / 2 - inset
    return ("M %s %s C %s %s %s %s %s %s L %s %s L %s %s L %s %s C %s %s %s %s %s %s Z" % (
        f(MX - w * 0.55), f(TOP + inset), f(MX - w * 0.9), f(TOP + 20 + inset), f(MX - w), f(TOP + 90), f(MX - w), f(TOP + 170),
        f(MX - w * 0.88), f(MY - inset), f(MX + w * 0.88), f(MY - inset), f(MX + w), f(TOP + 170),
        f(MX + w), f(TOP + 90), f(MX + w * 0.9), f(TOP + 20 + inset), f(MX + w * 0.55), f(TOP + inset)))


def spike_cone(x, y, r, glow=0.0, s=1.0, dirx=None, diry=0.55):
    """metal spike seen in 3/4 view: base ring + long pointed cone (no round dots)."""
    if dirx is None:
        dirx = 0.6 if x < MX else (-0.6 if x > MX else 0.25)
    L = r * 2.6 * s
    n = math.hypot(dirx, diry)
    ux, uy = dirx / n, diry / n
    px, py = -uy, ux
    bw = r * 0.62 * s
    tip = (x + ux * L, y + uy * L)
    o = '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#15161c" stroke="#5a5e6c" stroke-width="1.5"></ellipse>' % (f(x), f(y), f(bw * 1.15), f(bw * 0.8))
    o += '<path d="M%s %s L %s %s L %s %s Z" fill="#8a8e9c" stroke="#24262e" stroke-width="1.5" stroke-linejoin="round"></path>' % (
        f(x + px * bw), f(y + py * bw), f(tip[0]), f(tip[1]), f(x - px * bw), f(y - py * bw))
    o += '<path d="M%s %s L %s %s L %s %s Z" fill="#e4e8f2" opacity="0.85"></path>' % (
        f(x + px * bw * 0.7), f(y + py * bw * 0.7), f(tip[0]), f(tip[1]), f(x + px * bw * 0.1), f(y + py * bw * 0.1))
    if glow > 0:
        o += '<path d="M%s %s L %s %s" stroke="#ff6a7a" stroke-width="2.5" opacity="%s" stroke-linecap="round"></path>' % (
            f(x + ux * L * 0.65), f(y + uy * L * 0.65), f(tip[0]), f(tip[1]), f(glow))
    return o


def spike_side(x, y, ln, ang, glow=0.0):
    """spike in profile: triangle from (x,y) pointing at angle ang (deg)."""
    a = math.radians(ang); c, s_ = math.cos(a), math.sin(a)
    px, py = -s_, c
    tip = (x + c * ln, y + s_ * ln)
    o = '<path d="M%s %s L %s %s L %s %s Z" fill="#b8bcc8" stroke="#2a2c34" stroke-width="1.5"></path>' % (
        f(x + px * 7), f(y + py * 7), f(tip[0]), f(tip[1]), f(x - px * 7), f(y - py * 7))
    if glow > 0:
        o += '<path d="M%s %s L %s %s" stroke="#ff6a7a" stroke-width="2.5" opacity="%s"></path>' % (f(x + c * ln * 0.6), f(y + s_ * ln * 0.6), f(tip[0]), f(tip[1]), f(glow))
    return o


BACK_SPIKES = [(MX + dx, TOP + dy) for dy in (140, 260, 380, 520, 660, 780) for dx in (-95, 0, 95)]


def maiden_face(glow=0.0):
    hx, hy = MX, TOP - 70
    o = ['<ellipse cx="%s" cy="%s" rx="95" ry="105" fill="url(#mIron)" stroke="#ff2d55" stroke-width="3"></ellipse>' % (hx, hy)]
    o.append('<path d="M%s %s Q %s %s %s %s Q %s %s %s %s Z" fill="#20222a" stroke="#6a6e7c" stroke-width="3"></path>' % (
        hx - 110, hy + 10, hx - 100, hy - 140, hx, hy - 150, hx + 100, hy - 140, hx + 110, hy + 10))   # hood
    o.append('<ellipse cx="%s" cy="%s" rx="62" ry="78" fill="#5a5e6c"></ellipse>' % (hx, hy + 6))
    for ex in (-24, 24):
        o.append('<path d="M%s %s q 12 -8 24 0" stroke="#111" stroke-width="5" fill="none"></path>' % (hx + ex - 12, hy - 8))
        if glow > 0:
            o.append('<circle cx="%s" cy="%s" r="7" fill="#ff2a3d" opacity="%s" filter="url(#glow)"></circle>' % (hx + ex, hy - 6, f(glow)))
    o.append('<path d="M%s %s q 12 6 24 0" stroke="#111" stroke-width="4" fill="none"></path>' % (hx - 12, hy + 40))
    o.append('<path d="M%s %s l -6 24 l 12 0 Z" fill="#3a3e4a"></path>' % (hx, hy + 2))
    return "".join(o)


def door(side, k, glow=0.0, t=0.0):
    """side -1 left / 1 right. k = open amount 0 (closed) .. 1 (open ~110 deg)."""
    th = math.radians(150 * k)
    cw = math.cos(th)
    hinge = MX + side * MW / 2
    w = MW / 2 * abs(cw)
    o = []
    if cw >= 0:   # outer face covers the front
        x0 = hinge - side * w
        xs = sorted((x0, hinge))
        o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="url(#mIron)" stroke="#ff2d55" stroke-width="3"></rect>' % (f(xs[0]), f(TOP + 110), f(max(1, xs[1] - xs[0])), f(MH - 110)))
        for yy in (TOP + 240, TOP + 520, TOP + 760):
            o.append('<rect x="%s" y="%s" width="%s" height="16" fill="#2a2c34"></rect>' % (f(xs[0]), f(yy), f(max(1, xs[1] - xs[0]))))
            o.append('<circle cx="%s" cy="%s" r="6" fill="#8a8e9c"></circle>' % (f(hinge - side * 8), f(yy + 8)))
    else:         # inner face with spikes, hanging outside the hinge
        x0 = hinge + side * w
        xs = sorted((x0, hinge))
        o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="url(#mIn)" stroke="#ff2d55" stroke-width="3"></rect>' % (f(xs[0]), f(TOP + 110), f(max(1, xs[1] - xs[0])), f(MH - 110)))
        for row in range(6):
            yy = TOP + 190 + row * 120
            for col in range(2):
                u = (col + 0.5) / 2
                sx = hinge + side * w * u
                o.append(spike_cone(sx, yy, 23, glow, max(0.45, abs(cw)), dirx=-side * 0.9, diry=0.35))
    return "".join(o)


def maiden(t, k_open=1.0, glow=0.0, face_glow=0.0, inner="", xray=False, spikes_in=0.0):
    """inner: svg of the victim drawn inside (between back wall and doors)."""
    o = [DEFS12]
    o.append('<path d="%s" fill="url(#mIron)" stroke="#ff2d55" stroke-width="4"></path>' % body_path())
    o.append('<path d="%s" fill="url(#mIn)"></path>' % body_path(18))
    for (x, y) in BACK_SPIKES:
        o.append(spike_cone(x, y, 19, glow * 0.8))
    if not xray:
        for row in range(7):
            yy = TOP + 170 + row * 100
            o.append(spike_side(MX - MW / 2 + 20, yy, 66, 8, glow))
            o.append(spike_side(MX + MW / 2 - 20, yy, 66, 172, glow))
    o.append(maiden_face(face_glow))
    o.append(inner)
    if xray:
        # closed: translucent iron, spikes from front and back aimed at the body (stopping short)
        o.append('<path d="%s" fill="#16181e" opacity="0.55" stroke="#ff2d55" stroke-width="4"></path>' % body_path())
        for row in range(7):
            yy = TOP + 160 + row * 105
            ln = 50 + 24 * spikes_in
            o.append(spike_side(MX - MW / 2 + 22, yy, ln, 0, glow))
            o.append(spike_side(MX + MW / 2 - 22, yy, ln, 180, glow))
    else:
        o.append(door(-1, k_open, glow, t))
        o.append(door(1, k_open, glow, t))
    # base + chains
    o.append('<rect x="%s" y="%s" width="%s" height="30" fill="#2a2c34" stroke="#ff2d55" stroke-width="2"></rect>' % (f(MX - MW / 2 - 40), MY, f(MW + 80)))
    return "".join(o)


def victim_in(t, expr="scream", flail=0.0, x=MX - 20):
    P = stand(0, 0, 1)
    kk = math.sin(t * 10) * flail
    P["hand"] = (P["hand"][0] + 14 * kk, P["hand"][1] - 30 * abs(kk)); P["hand2"] = (P["hand2"][0] - 10 * kk, P["hand2"][1] - 20 * abs(kk))
    return scaled(character(P, 1, "victim", expr, t=t), x, MY - 14, VS)


def victim_head(x=MX - 20):
    P = stand(0, 0, 1)
    hx, hy = P["head"]
    return (x + hx * VS, MY - 14 + hy * VS)


def dungeon(t, light=1.0):
    o = [DEFS12, stone_blocks(-700, -300, 2500, MY + 330, 24, 3)]
    o.append('<rect x="-700" y="%s" width="2500" height="900" fill="#0c0a10"></rect>' % (MY + 30))
    for i in range(14):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#1e1a24" stroke-width="3"></line>' % (-700 + i * 200, MY + 30, -900 + i * 260, MY + 900))
    o.append('<rect x="-700" y="-300" width="2500" height="%s" fill="#0a1030" opacity="0.55"></rect>' % (MY + 330))   # cold blue
    for tx in (150, 930):
        fl = 0.85 + 0.15 * math.sin(t * 13 + tx)
        o.append('<circle cx="%s" cy="%s" r="320" fill="url(#mTorch)" opacity="%s"></circle>' % (tx, 820, f(light * fl)))
        o.append('<rect x="%s" y="840" width="20" height="90" fill="#3a2010"></rect>' % (tx - 10))
        if light > 0.05:
            o.append(flames(tx, 845, 46, 90, t, tx))
    # chains on the wall
    for cx in (300, 780):
        o.append(chain_links((cx, 520), (cx + 40, 760), 9, 20) if 'chain_links' in globals() else "")
    return "".join(o)


def scene(t, k_open=1.0, expr="scream", flail=0.8, glow=0.0, face_glow=0.0, light=1.0, xray=False, spikes_in=0.0, show_victim=True):
    inner = victim_in(t, expr, flail) if show_victim else ""
    return dungeon(t, light) + maiden(t, k_open, glow, face_glow, inner, xray, spikes_in)


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    k = 0.85 - 0.12 * clamp(t / 3.5)        # doors already swinging shut
    st = clamp((t - T["stacheln0"] + 0.1) / 0.3)
    w = scene(t, k, "scream", 1.4, glow=0.3 + 0.7 * st * (0.6 + 0.4 * math.sin(t * 18)), face_glow=0.6)
    hx, hy = victim_head()
    z = lerp(2.4, 1.15, ease(clamp((t - T["eiserne0"] + 0.2) / 0.8)))
    if st > 0:
        z = lerp(1.15, 1.6, ease(st))
    cx = lerp(hx + 40, MX, ease(clamp((t - T["eiserne0"] + 0.2) / 0.8)))
    cy = lerp(hy + 40, (TOP + MY) / 2 - 40, ease(clamp((t - T["eiserne0"] + 0.2) / 0.8)))
    if st > 0:
        cy = lerp(cy, hy + 160, ease(st))
    over = ""
    if t < T["voller"] - 0.1:
        over += txt("EISERNE JUNGFRAU", 540, 1600, 110, "#fff", "Anton", stroke=14)
    over += pop_text("VOLLER STACHELN!", 540, 1640, 124, t, T["voller"] - 0.1, RED, glow=True)
    sh = 6 * math.sin(t * 41)
    return w, (cx + sh, cy, z), over


def shot_question(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = scene(t, 0.7 - 0.1 * u, "fear", 0.6, glow=0.4, face_glow=0.8)
    over = pop_text("WIE FÜHLT ES SICH AN?", 540, 1640, 96, t, T["wie"], "#fff", glow=True)
    return w, (MX, (TOP + MY) / 2 - 80 - 60 * u, 1.05 + 0.15 * u), over


def shot_nuremberg(t, t0, t1):
    u = t - t0
    o = [DEFS12, '<rect x="-800" y="-800" width="2700" height="3000" fill="url(#mNight)"></rect>']
    r = random.Random(4)
    for i in range(70):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-300, 1400)), f(r.uniform(-300, 800)), f(r.uniform(0.8, 2)), f(r.uniform(0.3, 0.8))))
    o.append('<circle cx="820" cy="260" r="70" fill="#f2e6e6"></circle>')
    # castle on the hill
    o.append('<path d="M-300 1050 Q 300 820 1400 1000 L 1400 2000 L -300 2000 Z" fill="#0a0812"></path>')
    o.append('<rect x="380" y="720" width="320" height="200" fill="#0a0812" stroke="#ff2d55" stroke-width="2"></rect>')
    for x in (380, 470, 560, 650):
        o.append('<rect x="%s" y="700" width="40" height="30" fill="#0a0812" stroke="#ff2d55" stroke-width="2"></rect>' % x)
    o.append('<rect x="610" y="560" width="80" height="200" fill="#0a0812" stroke="#ff2d55" stroke-width="2"></rect><path d="M600 560 L 650 470 L 700 560 Z" fill="#0a0812" stroke="#ff2d55" stroke-width="2"></path>')
    for i, x in enumerate(range(-200, 1300, 170)):
        o.append(fachwerk_house(x, 1260, 150, 200 + (i % 3) * 40, i))
    o.append(church_tower(240, 1060, 0.9))
    w = "".join(o)
    over = pop_text("NÜRNBERG", 540, 1560, 140, t, T["nuernberg"] - 0.05, "#fff", glow=True)
    over += pop_text("…SO SAGT DIE LEGENDE", 540, 1690, 80, t, T["legende"] - 0.3, "#ffb21a", glow=True)
    return w, (540, 960 - 30 * u, 1.0 + 0.03 * u), over


def shot_placed(t, t0, t1):
    k = ease(clamp((t - t0) / (T["gestellt"] + 0.2 - t0)))
    vx = lerp(MX + 420, MX - 20, k)
    G = stand(vx + 220, MY - 14, -1)
    G["elbow"] = (vx + 170, MY - 380); G["hand"] = (vx + 110, MY - 400)
    w = dungeon(t) + maiden(t, 1.0, 0.2, clamp((t - T["frau1"] + 0.1) / 0.3), victim_in(t, "fear", 0.3, vx))
    w += scaled(character(G, -1, "exec", "stern", t=t), 0, 0, 1.0) if False else ""
    w += character({kk: (vv[0], vv[1]) for kk, vv in G.items()}, -1, "exec", "stern", t=t)
    over = pop_text("EIN SARG AUS EISEN", 540, 1620, 100, t, T["sarg"] - 0.1, "#fff", glow=True, dur=T["er_sieht"] - T["sarg"])
    over += pop_text("IN FORM EINER FRAU", 540, 1620, 100, t, T["er_sieht"] - 0.05, RED, glow=True)
    return w, (MX + 120, (TOP + MY) / 2 - 60, 0.95), over


def ring(x, y, r_, s, t, t0):
    if t < t0:
        return ""
    k = back_out(clamp((t - t0) / 0.25))
    return ('<g transform="translate(%s %s) scale(%s)"><circle cx="0" cy="0" r="%s" fill="none" stroke="#ff2a3d" stroke-width="8" filter="url(#glow)"></circle>%s</g>') % (
        f(x), f(y), f(k), r_, txt(s, 0, -r_ - 24, 56, "#fff", "Anton", stroke=8))


def shot_spikes(t, t0, t1):
    w = scene(t, 1.0, "fear", 0.4, glow=0.5 + 0.5 * math.sin(t * 7))
    hx, hy = victim_head()
    # door spikes left, back spikes, eye spikes
    w += ring(MX - MW / 2 - 90, TOP + 430, 90, "TÜR", t, T["tuer0"] - 0.1)
    w += ring(MX + 60, TOP + 450, 90, "RÜCKEN", t, T["ruecken"] - 0.1)
    w += ring(hx + 30, hy - 10, 70, "AUGEN", t, T["augen"] - 0.1)
    cam = (MX, (TOP + MY) / 2 - 60, 1.0)
    if t >= T["augen"] - 0.1:
        k = ease(clamp((t - T["augen"] + 0.1) / 0.4))
        cam = (lerp(MX, hx + 20, k), lerp((TOP + MY) / 2 - 60, hy + 20, k), lerp(1.0, 2.0, k))
    over = pop_text("EISENSTACHELN", 540, 1640, 110, t, T["eisenstacheln"] - 0.1, RED, glow=True, dur=T["tuer0"] - T["eisenstacheln"] - 0.1)
    return w, cam, over


def shot_close(t, t0, t1):
    k = 1.0 - 0.75 * ease(clamp((t - T["schliessen"]) / (t1 - T["schliessen"])))
    w = scene(t, k, "fear", 0.6, glow=0.6)
    bar_ = bar("TÜR", 240, 1720, 600, 1 - k, RED)
    over = pop_text("LANGSAM…", 540, 1600, 120, t, T["langsam0"] - 0.05, "#fff", glow=True, dur=T["ganz"] - T["langsam0"] - 0.05)
    over += pop_text("GANZ LANGSAM", 540, 1600, 120, t, T["ganz"] - 0.05, RED, glow=True)
    return w, (MX, (TOP + MY) / 2 - 40, 1.05), over + bar_


def shot_near(t, t0, t1):
    k = 0.25 - 0.17 * ease(clamp((t - t0) / (t1 - t0)))
    w = scene(t, k, "scream", 1.8, glow=0.9)
    hx, hy = victim_head()
    over = pop_text("NÄHER!", 540, 1600, 140, t, T["naeher"] - 0.1, RED, glow=True, dur=T["du_kannst"] - T["naeher"])
    over += pop_text("KEIN AUSWEG!", 540, 1600, 130, t, T["du_kannst"] - 0.05, RED, glow=True)
    over += bar("TÜR", 240, 1720, 600, 1 - k, RED)
    sh = 9 * math.sin(t * 47)
    return w, (hx + 60 + sh, hy + 80, 1.9), over


def shot_xray(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = scene(t, 0.0, "pain", 0.5, glow=0.8, xray=True, spikes_in=ease(u))
    over = pop_text("NICHT SOFORT", 540, 1600, 120, t, T["sofort"] - 0.15, "#fff", glow=True)
    over += pop_text("TÖDLICH", 540, 1730, 120, t, T["toeten"] - 0.1, RED, glow=True)
    return w, (MX, (TOP + MY) / 2 - 40, 1.05 + 0.1 * u), over


def shot_dark(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w = scene(t, 0.0, "pain", 0.3, glow=0.4, light=0.15, xray=True, spikes_in=1.0)
    label_ = ""
    if t >= T["stunde"] - 0.1:
        label_ = "1 STUNDE"
    if t >= T["zwei"] - 0.05:
        label_ = "2 TAGE"
    over = dark(0.55)
    if label_:
        over += '<g transform="translate(540 1600)"><rect x="-260" y="-100" width="520" height="140" rx="16" fill="#000" opacity="0.7" stroke="#fff" stroke-width="4"></rect>%s</g>' % txt(label_, 0, 12, 110, "#fff", "Anton", stroke=0)
    over += pop_text("IM DUNKELN", 540, 1400, 100, t, T["dunkeln"] - 0.1, "#9fb0ff", glow=True)
    return w, (MX, (TOP + MY) / 2 - 40, 1.2 + 0.2 * u), over


def shot_twist(t, t0, t1):
    u = t - t0
    w = ('<rect x="-1500" y="-1500" width="4080" height="4000" fill="#060204"></rect>'
         '<g transform="translate(540 960) scale(0.62) translate(-540 -1080)">' + maiden(t, 0.9, 0.0, 0.0, "") + '</g>')
    w += '<rect x="230" y="1340" width="620" height="18" fill="#3a2a1a"></rect>'   # museum plinth
    over = pop_text("DAS SCHLIMMSTE?", 540, 560, 120, t, T["schlimmste"] - 0.1, "#fff", glow=True)
    if t >= T["jahr"] - 0.1:
        over += stamp_red("UM 1800 GEBAUT", t, T["jahr"] - 0.1, 1560, 96, 760)
    if t >= T["vielleicht"] - 0.1:
        over += pop_text("NIE BENUTZT?", 540, 1720, 120, t, T["vielleicht"] - 0.1, "#ffb21a", glow=True)
    return w, (540, 960, 1.0 + 0.03 * u), over


def shot_loop(t, t0, t1):
    loop_t = T["wenn"] - 0.05
    if t >= loop_t:
        return shot_hook(t - loop_t, 0, 1)
    u = t - t0
    # the builders: hooded smiths hammering spikes into the door
    w = dungeon(t) + maiden(t, 1.0, 0.3, 0.6, "")
    for gx, face in ((MX - 330, 1), (MX + 330, -1)):
        G = stand(gx, MY - 14, face)
        hit = abs(math.sin(t * 5 + gx))
        G["elbow"] = (gx + 50 * face, MY - 380); G["hand"] = (gx + 90 * face, MY - 470 + 90 * hit)
        w += character(G, face, "exec", "stern", t=t)
        hx, hy = G["hand"]
        w += '<g transform="rotate(%s %s %s)"><rect x="%s" y="%s" width="10" height="90" fill="#5a3a1a"></rect><rect x="%s" y="%s" width="50" height="26" fill="#6a6e7c"></rect></g>' % (
            f(-40 * face + 60 * hit * face), f(hx), f(hy), f(hx - 5), f(hy - 80), f(hx - 25), f(hy - 96))
    over = pop_text("SIE WUSSTEN GENAU…", 540, 1620, 100, t, T["wussten"] - 0.1, RED, glow=True)
    return w, (MX, (TOP + MY) / 2 - 20, 0.92), over


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["nuernberg"] - 0.1, shot_nuremberg), (T["du_wirst"] - 0.1, shot_placed),
    (T["innen"] - 0.1, shot_spikes), (T["dann"] - 0.1, shot_close), (T["die_spitzen"] - 0.1, shot_near), (T["die_stacheln"] - 0.1, shot_xray),
    (T["du_stehst"] - 0.1, shot_dark), (T["und"] - 0.1, shot_twist), (T["aber"] - 0.1, shot_loop),
]
