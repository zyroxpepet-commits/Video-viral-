

# ================= Brandmarken props =================
GH = 1400          # ground


def heat_col(h):
    """0 grey -> 1 red -> 1.5 white-yellow"""
    if h < 1.0:
        r = int(lerp(90, 255, h)); g = int(lerp(90, 60, h)); b = int(lerp(100, 30, h))
    else:
        k = clamp(h - 1.0, 0, 0.5) * 2
        r = 255; g = int(lerp(60, 230, k)); b = int(lerp(30, 150, k))
    return "#%02x%02x%02x" % (r, g, b)


def brand_iron(hand, tip, heat, t, letter=True):
    hx, hy = hand; tx, ty = tip
    dx, dy = tx - hx, ty - hy; L = math.hypot(dx, dy) + 1e-6; ux, uy = dx / L, dy / L
    o = ['<path d="M %s %s L %s %s" stroke="#5a3a20" stroke-width="16" stroke-linecap="round"></path>' % (f(hx - ux * 70), f(hy - uy * 70), f(hx + ux * 10), f(hy + uy * 10))]
    o.append('<path d="M %s %s L %s %s" stroke="#55555f" stroke-width="8" stroke-linecap="round"></path>' % (f(hx), f(hy), f(tx), f(ty)))
    # glowing last third of the rod
    c = heat_col(heat)
    o.append('<path d="M %s %s L %s %s" stroke="%s" stroke-width="8" stroke-linecap="round" opacity="%s"></path>' % (
        f(tx - ux * L * 0.35), f(ty - uy * L * 0.35), f(tx), f(ty), c, f(clamp(heat))))
    # brand head = letter D plate perpendicular
    px, py = -uy, ux
    if heat > 0.3:
        o.append('<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="%s" filter="url(#glowBig)"></circle>' % (f(tx), f(ty), f(16 + 6 * heat), c, f(0.4 * clamp(heat))))
    o.append('<path d="M %s %s L %s %s" stroke="%s" stroke-width="14" stroke-linecap="round" filter="url(#glow)"></path>' % (
        f(tx + px * 24), f(ty + py * 24), f(tx - px * 24), f(ty - py * 24), c))
    if letter:
        o.append('<text x="%s" y="%s" text-anchor="middle" font-family="Anton" font-size="34" fill="%s" filter="url(#glow)" transform="rotate(%s %s %s)">D</text>' % (
            f(tx + ux * 22), f(ty + uy * 22 + 12), c, f(math.degrees(math.atan2(uy, ux)) + 90), f(tx + ux * 22), f(ty + uy * 22)))
    # heat shimmer smoke
    if heat > 0.5:
        for i in range(3):
            ph = (t * 0.9 + i / 3) % 1
            o.append('<circle cx="%s" cy="%s" r="%s" fill="#bbb" opacity="%s"></circle>' % (
                f(tx + 10 * math.sin(ph * 7 + i)), f(ty - 20 - ph * 110), f(8 + ph * 22), f(0.25 * (1 - ph))))
    return "".join(o)


def steam(x, y, t, t0, n=10, s=1.0):
    if t < t0:
        return ""
    o = []
    for i in range(n):
        ph = ((t - t0) * 0.9 + i / n) % 1.0
        if t - t0 < i / n * 0.6:
            continue
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#f0f0f0" opacity="%s" filter="url(#glow)"></circle>' % (
            f(x + s * (25 * math.sin(i * 2.1 + ph * 4) + ph * 40 * math.sin(i))), f(y - s * ph * 260), f(s * (14 + ph * 50)), f(0.6 * (1 - ph))))
    return "".join(o)


def bflash(t, t0, dur=0.35, op=0.85, col="#fff"):
    if t < t0 or t > t0 + dur:
        return ""
    return '<rect width="1080" height="1920" fill="%s" opacity="%s"></rect>' % (col, f(op * (1 - (t - t0) / dur)))


def forehead(P, face=1):
    hx, hy = P["head"]
    return (hx + 30 * face, hy - 22)


def brand_mark(P, face, t, k=1.0, big=1.0):
    x, y = forehead(P, face)
    fl = 0.75 + 0.25 * math.sin(t * 9)
    return ('<text x="%s" y="%s" text-anchor="middle" font-family="Anton" font-size="%s" fill="#ff5a1a" opacity="%s" filter="url(#glow)">D</text>'
            '<text x="%s" y="%s" text-anchor="middle" font-family="Anton" font-size="%s" fill="#ffd08a" opacity="%s">D</text>') % (
        f(x - 6 * face), f(y + 14 * big), f(34 * big), f(k * fl), f(x - 6 * face), f(y + 14 * big), f(34 * big), f(k * 0.9))


def guard(P, face, t, expr="stern"):
    return character(P, face, "guard", expr, hat="cap", t=t)


def forge(x, y, t, blow=0.0):
    o = ['<rect x="%s" y="%s" width="300" height="240" fill="#3a2220" stroke="#ff2d55" stroke-width="3"></rect>' % (x - 150, y - 240)]
    for j in range(5):
        for i in range(6):
            o.append('<rect x="%s" y="%s" width="46" height="20" fill="none" stroke="#5a2e28" stroke-width="2"></rect>' % (x - 148 + i * 50 + (j % 2) * 25 - 12, y - 236 + j * 48))
    o.append('<ellipse cx="%s" cy="%s" rx="130" ry="26" fill="#ff5a1a" filter="url(#glowBig)" opacity="%s"></ellipse>' % (x, y - 240, f(0.7 + 0.3 * blow)))
    o.append('<ellipse cx="%s" cy="%s" rx="120" ry="18" fill="#ffb03a"></ellipse>' % (x, y - 242))
    o.append(flames(x, y - 245, 110, 90 + 60 * blow + 12 * math.sin(t * 9), t, 5))
    # bellows on the left
    sq = 0.5 + 0.5 * math.sin(t * 6)
    bx, by = x - 230, y - 150
    o.append('<path d="M %s %s L %s %s L %s %s Z" fill="#6a4228" stroke="#2a1608" stroke-width="3"></path>' % (bx - 70, f(by - 30 - 30 * sq), bx + 70, by, bx - 70, f(by + 30 + 30 * sq)))
    o.append('<path d="M %s %s L %s %s" stroke="#4a4a54" stroke-width="10"></path>' % (bx + 70, by, x - 150, y - 200))
    return "".join(o)


def block(x, y, w=130, h=150):
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="8" fill="#5a3a20" stroke="#ff2d55" stroke-width="3"></rect>'
            '<ellipse cx="%s" cy="%s" rx="%s" ry="16" fill="#7a5230" stroke="#ff2d55" stroke-width="2"></ellipse>'
            '<path d="M %s %s l 30 8 M %s %s l 20 -6" stroke="#3a2210" stroke-width="3"></path>') % (
        f(x - w / 2), f(y - h), w, h, f(x), f(y - h), f(w / 2), f(x - 40), f(y - h + 40), f(x + 10), f(y - h + 80))


def bread(x, y, s=1.0):
    return ('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#c8843a" stroke="#ffcf8a" stroke-width="2"></ellipse>'
            '<path d="M %s %s l 12 -10 M %s %s l 12 -10 M %s %s l 12 -10" stroke="#7a4a1a" stroke-width="3"></path>') % (
        f(x), f(y), f(40 * s), f(22 * s), f(x - 22 * s), f(y + 4), f(x - 4 * s), f(y + 4), f(x + 14 * s), f(y + 4))


def stall(x, y, t, taken=False):
    o = ['<rect x="%s" y="%s" width="12" height="320" fill="#4a2e18"></rect><rect x="%s" y="%s" width="12" height="320" fill="#4a2e18"></rect>' % (x - 200, y - 320, x + 188, y - 320)]
    for i in range(8):
        o.append('<path d="M %s %s L %s %s L %s %s L %s %s Z" fill="%s"></path>' % (
            x - 220 + i * 55, y - 330, x - 165 + i * 55, y - 330, x - 165 + i * 55, y - 280, x - 220 + i * 55, y - 290 + (i % 2) * 10, "#a01830" if i % 2 else "#e8dcc8"))
    o.append('<rect x="%s" y="%s" width="420" height="30" fill="#6a4228" stroke="#ff2d55" stroke-width="2"></rect>' % (x - 210, y - 160))
    o.append('<rect x="%s" y="%s" width="400" height="130" fill="#3a2414"></rect>' % (x - 200, y - 130))
    for i, bx in enumerate((x - 140, x - 60, x + 20, x + 100)):
        if not (taken and i == 0):
            o.append(bread(bx, y - 178))
    return "".join(o)


def bg_town(t, y=GH):
    return city_bg(t, y)


def hook_scene(t, c):
    """two guards hold the victim, the executioner presses the iron to the face at time c."""
    w = bg_town(t)
    w += crowd_bank(t, [-100, 60, 880, 1060], GH + 330, 1.1, torches=True, point=True, shout=t > c, seed=41)
    vx = 380
    struggle = 10 * math.sin(t * 17) * (1.0 if t < c + 1.2 else 0.4)
    V = shift_pose(stand(vx, GH, 1), struggle, 0)
    V["elbow"] = (vx - 30, GH - 270); V["hand"] = (vx - 80, GH - 230)
    V["elbow2"] = (vx - 50, GH - 280); V["hand2"] = (vx - 100, GH - 250)
    pressed = c - 0.05 < t < c + 1.3
    V["head_rot"] = -18 if pressed else -6
    G2 = stand(vx + 70, GH, -1)
    G2["hand"] = (V["shoulder"][0] + 14, V["shoulder"][1] + 20); G2["elbow"] = (vx + 70, GH - 280)
    G2["hand2"] = (V["head"][0] - 20, V["head"][1] - 45); G2["elbow2"] = (vx + 40, GH - 400)
    w += '<g opacity="0.85">' + guard(G2, -1, t) + '</g>'
    G1 = stand(vx - 150, GH, 1); G1["hand"] = (V["hand"][0] + 5, V["hand"][1]); G1["elbow"] = (vx - 150, GH - 260)
    G1["hand2"] = (V["neck"][0] - 10, V["neck"][1] + 30); G1["elbow2"] = (vx - 110, GH - 330)
    w += guard(G1, 1, t)
    w += character(V, 1, "victim", "scream" if (pressed or int(t * 5) % 2) else "pain", t=t)
    fh = forehead(V, 1)
    k = ease(clamp((t - (c - 2.6)) / 2.6))
    tip = (lerp(fh[0] + 150, fh[0] + 4, k), lerp(fh[1] - 40, fh[1], k))
    if t > c + 1.3:
        tip = (lerp(tip[0], tip[0] + 120, ease(clamp((t - c - 1.3) / 0.5))), tip[1])
    hand = (tip[0] + 150, tip[1] + 60)
    E = stand(hand[0] + 110, GH, -1)
    E["hand"] = hand; E["elbow"] = (hand[0] + 70, hand[1] + 60)
    E["hand2"] = (hand[0] + 70, hand[1] + 10); E["elbow2"] = (hand[0] + 120, hand[1] + 70)
    w += character(E, -1, "exec", "stern", t=t)
    w += brand_iron(hand, tip, 1.35, t)
    if t < c - 0.1:
        w += label(V["head"][0] - 10, V["head"][1] - 120, "DU", t, 0.3, "#ff2a3d")
        w += label(E["head"][0], E["head"][1] - 130, "HENKER", t, 0.6)
    if t >= c - 0.05:
        w += steam(fh[0], fh[1], t, c - 0.05, 12, 1.0)
        if t > c + 1.3:
            w += brand_mark(V, 1, t)
    if abs(t - c) < 0.3:
        w += impact_star(fh[0], fh[1], 1 - abs(t - c) / 0.3, 70)
    return w, V, fh


def hook_view(t, title=True, c=None):
    c = T["gesicht"] if c is None else c
    w, V, fh = hook_scene(t, c)
    k = ease(clamp((t - c + 0.1) / 0.8))
    z = lerp(1.5, 1.05, k)
    cx = lerp(fh[0] + 150, 540, k); cy = lerp(fh[1] + 170, GH - 360, k)
    sh = 14 * math.sin(t * 50) * clamp(1 - abs(t - c) / 0.5)
    over = bflash(t, c, 0.3, 0.5)
    if title:
        over += pop_text("SIE HALTEN DICH FEST…", 540, 1650, 92, t, -1, "#fff", glow=True, dur=T["gluehend"] - 0.1 + 1)
        over += pop_text("…GLÜHENDES EISEN", 540, 1650, 100, t, T["gluehend"] - 0.1, "#ff8a2a", glow=True, dur=c - T["gluehend"])
        over += pop_text("INS GESICHT!", 540, 1650, 130, t, c - 0.05, "#ff2a3d", glow=True)
    return w, (cx + sh, cy, z), over


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    return hook_view(t)


def shot_steal(t, t0, t1):
    w = bg_town(t)
    grab = T["brot"]
    w += stall(620, GH, t, taken=t > grab + 0.1)
    B = stand(700, GH - 140, -1)
    B["elbow"] = (650, GH - 420); B["hand"] = (580, GH - 470) if t > grab + 0.2 else (660, GH - 340)
    w += character(B, -1, "crowd", "scream" if t > grab + 0.2 else "stern", hat="cap", t=t)
    if t > grab + 0.2:
        w += label(700, GH - 690, "BÄCKER", t, grab + 0.2)
    # victim walks in, grabs, runs off left
    if t < grab:
        vx = lerp(200, 400, clamp((t - t0) / (grab - t0)))
        V = walk_pose(vx, GH, 1, t, sp=4.0, hunch=0.2, guard=False)
        V["elbow"] = (vx + 40, GH - 300); V["hand"] = (vx + 90 * clamp((t - grab + 0.6) / 0.6), GH - 300 - 30 * clamp((t - grab + 0.6) / 0.6))
        face = 1
    else:
        vx = lerp(400, -80, ease_in(clamp((t - grab - 0.3) / 1.8)))
        V = walk_pose(vx, GH, -1, t, sp=9.0, hunch=0.4, guard=False)
        V["elbow"] = (vx - 10, GH - 270); V["hand"] = (vx - 30, GH - 230)
        face = -1
    w += character(V, face, "victim", "fear" if t < grab else "scream", t=t)
    if t > grab:
        w += bread(V["hand"][0], V["hand"][1] - 10, 0.9)
    w += label(V["head"][0], V["head"][1] - 110, "DU", t, t0 + 0.1, "#ff2a3d")
    over = '<text x="1000" y="1540" text-anchor="end" font-family="Anton" font-size="42" fill="#ffb21a" opacity="0.9">DEUTSCHLAND · MITTELALTER</text>'
    over += pop_text("DEIN VERBRECHEN?", 540, 1650, 96, t, t0, "#fff", glow=True, dur=grab - t0 - 0.1)
    over += pop_text("EIN BROT GESTOHLEN", 540, 1650, 96, t, grab - 0.05, "#ffcf8a", glow=True, dur=T["nur"] - grab)
    over += stamp_red("NUR 1 BROT", t, T["nur"] - 0.05, 1650, 120, 620)
    return w, (470, GH - 330, 1.3), over


def shot_forge(t, t0, t1):
    w = '<rect x="-2000" y="-2000" width="6000" height="6000" fill="#140a0e"></rect>'
    w += '<rect x="-2000" y="%s" width="6000" height="2000" fill="#1e1416"></rect>' % GH
    w += forge(380, GH, t, blow=0.5 + 0.5 * math.sin(t * 6))
    tf = T["feuer"]
    heat = 0.0 if t < tf else clamp((t - tf) / (T["rot"] + 0.6 - tf)) * 1.4
    E = stand(720, GH, -1)
    tip = (lerp(560, 420, ease(clamp((t - t0) / (tf - t0 + 0.01)))), GH - 255)
    hand = (tip[0] + 210, tip[1] - 30)
    E["hand"] = hand; E["elbow"] = (hand[0] + 60, hand[1] + 70); E["hand2"] = (hand[0] + 60, hand[1] + 10); E["elbow2"] = (hand[0] + 110, hand[1] + 80)
    w += character(E, -1, "exec", "stern", t=t)
    w += brand_iron(hand, tip, heat, t)
    w += label(E["head"][0] + 10, E["head"][1] - 130, "HENKER", t, T["henker"] - 0.1)
    # sparks
    for i in range(10):
        ph = (t * 0.8 + i / 10) % 1
        w += '<circle cx="%s" cy="%s" r="4" fill="#ffcf6a" opacity="%s"></circle>' % (f(380 + 120 * math.sin(i * 3.3) * ph), f(GH - 270 - 300 * ph), f(1 - ph))
    # heat gauge
    over = '<rect x="70" y="600" width="50" height="600" rx="25" fill="#111" stroke="#fff" stroke-width="4"></rect>'
    hh = 590 * clamp(heat / 1.4)
    over += '<rect x="75" y="%s" width="40" height="%s" rx="20" fill="%s" filter="url(#glow)"></rect>' % (f(1195 - hh), f(hh), heat_col(max(heat, 0.2)))
    over += '<text x="95" y="580" text-anchor="middle" font-family="Anton" font-size="40" fill="#fff">HITZE</text>'
    over += pop_text("INS FEUER", 540, 1650, 120, t, tf - 0.1, "#ff8a2a", glow=True, dur=T["rot"] - tf)
    over += pop_text("BIS ES ROT GLÜHT", 540, 1650, 110, t, T["rot"] - 0.15, "#ff2a3d", glow=True)
    u = (t - t0) / (t1 - t0)
    return w, (lerp(560, 440, u), GH - 330, lerp(1.15, 1.9, u)), over


BX = 640   # block x


def block_pose(x=BX, t=0.0, kick=0.0):
    """kneeling, upper body bent forward, head lying on the block (facing right)."""
    k1 = 30 * math.sin(t * 15) * kick
    return {"knee": (x - 200, GH - 18), "knee2": (x - 215, GH - 20), "ankle": (x - 300 + k1, GH - 14 - abs(k1)), "ankle2": (x - 310 - k1, GH - 12),
            "hip": (x - 250, GH - 140), "shoulder": (x - 90, GH - 205), "neck": (x - 70, GH - 210), "head": (x - 5, GH - 205), "head_rot": -80,
            "elbow": (x - 170, GH - 240), "hand": (x - 230, GH - 200), "elbow2": (x - 175, GH - 245), "hand2": (x - 235, GH - 205)}


def block_scene(t, press_t=None, kick=1.0):
    w = '<rect x="-2000" y="-2000" width="6000" height="6000" fill="url(#xSky)"></rect>'
    w += city_bg(t, GH)
    w += block(BX, GH, 150, 150)
    V = block_pose(BX, t, kick)
    # guard 1 behind block, pushing the head down
    G1 = stand(BX + 140, GH, -1)
    G1["hand"] = (V["head"][0] + 10, V["head"][1] - 40); G1["elbow"] = (BX + 100, GH - 300)
    G1["hand2"] = (V["head"][0] + 30, V["head"][1] - 30); G1["elbow2"] = (BX + 120, GH - 280)
    # guard 2 behind the victim, pressing the back
    G2 = stand(V["hip"][0] - 40, GH, 1)
    G2["hand"] = (V["shoulder"][0] - 20, V["shoulder"][1] - 20); G2["elbow"] = (V["hip"][0], GH - 320)
    G2["hand2"] = (V["hip"][0] + 30, V["hip"][1] - 30); G2["elbow2"] = (V["hip"][0] - 10, GH - 280)
    w += guard(G2, 1, t) + guard(G1, -1, t)
    w += character(V, 1, "victim", "scream", t=t)
    return w, V, G1, G2


def shot_block(t, t0, t1):
    w, V, G1, G2 = block_scene(t)
    w += label(G2["head"][0], G2["head"][1] - 120, "WACHE", t, T["maenner"] - 0.1)
    w += label(G1["head"][0], G1["head"][1] - 120, "WACHE", t, T["maenner"] + 0.1)
    # executioner walks in from the right with the glowing iron
    ex = lerp(1150, 900, ease(clamp((t - t0) / (t1 - t0))))
    E = walk_pose(ex, GH, -1, t, sp=3.0, guard=False)
    hand = (ex - 70, GH - 300); tip = (hand[0] - 180, hand[1] + 40)
    E["hand"] = hand; E["elbow"] = (ex - 20, GH - 270)
    w += character(E, -1, "exec", "stern", t=t) + brand_iron(hand, tip, 1.4, t)
    over = pop_text("ZWEI MÄNNER", 540, 1650, 100, t, t0, "#fff", glow=True, dur=T["kopf"] - t0 - 0.2)
    over += pop_text("KOPF AUF DEN BLOCK", 540, 1650, 100, t, T["kopf"] - 0.2, "#ff2a3d", glow=True)
    return w, (BX + 30, GH - 330, 1.25), over


def shot_burn(t, t0, t1):
    w, V, G1, G2 = block_scene(t, kick=1.6)
    fh = (V["head"][0] - 5, V["head"][1] - 30)
    c = T["zischt"]
    k = ease(clamp((t - t0) / (c - t0)))
    tip = (lerp(fh[0] + 180, fh[0] + 10, k), lerp(fh[1] - 160, fh[1] - 25, k))
    hand = (tip[0] + 170, tip[1] - 90)
    E = stand(hand[0] + 120, GH, -1)
    E["hand"] = hand; E["elbow"] = (hand[0] + 60, hand[1] + 60); E["hand2"] = (hand[0] + 50, hand[1] + 20); E["elbow2"] = (hand[0] + 100, hand[1] + 80)
    w += character(E, -1, "exec", "stern", t=t)
    w += brand_iron(hand, tip, 1.4, t)
    w += steam(tip[0], tip[1], t, c - 0.05, 16, 1.3)
    if abs(t - c) < 0.35:
        w += impact_star(tip[0], tip[1], 1 - abs(t - c) / 0.35, 90)
    over = bflash(t, c - 0.03, 0.3, 0.45)
    over += bflash(t, c + 0.9, 0.3, 0.4, "#ff6a2a")
    over += '<text x="540" y="1640" text-anchor="middle" font-family="Anton" font-size="170" fill="#fff" stroke="#ff2a3d" stroke-width="8" paint-order="stroke" filter="url(#glowBig)" transform="rotate(-4 540 1600)">ZISCHHH!</text>' if c - 0.05 < t < T["verbrannt"] - 0.15 else ''
    over += pop_text("VERBRANNTES FLEISCH", 540, 1650, 96, t, T["verbrannt"] - 0.15, "#ff8a2a", glow=True)
    sh = 12 * math.sin(t * 60) * clamp(1 - (t - c) / 1.2) if t > c else 0
    z = lerp(1.7, 2.3, clamp((t - t0) / (c - t0)))
    return w, (fh[0] + 40 + sh, fh[1] + 80, z), over


def shot_mark(t, t0, t1):
    w = city_bg(t, GH)
    V = stand(520, GH, 1)
    V["hand"] = (560, GH - 240); V["elbow"] = (540, GH - 290)
    V["hand2"] = (V["head"][0] + 20, V["head"][1] + 40) if t < T["jeder"] else (500, GH - 210)
    V["elbow2"] = (560, GH - 320) if t < T["jeder"] else (505, GH - 280)
    w += character(V, 1, "victim", "pain" if t < T["jeder"] else "fear", t=t)
    w += brand_mark(V, 1, t, 1.0, 1.2)
    w += steam(forehead(V)[0], forehead(V)[1] - 10, t, t0, 5, 0.5)
    pt = T["jeder"]
    if t > pt - 0.2:
        w += crowd_bank(t, [60, 200, 840, 980], GH + 80, 1.05, torches=False, point=True, shout=True, seed=44)
    over = ''
    if t < pt - 0.2:
        x, y = forehead(V)
        over_l = label(x, y - 60, "D = DIEB", t, T["zeichen"])
        w += over_l
    over += pop_text("FÜR IMMER", 540, 1650, 130, t, T["immer"] - 0.15, "#ff2a3d", glow=True, dur=pt - T["immer"])
    over += pop_text("JEDER SIEHT:", 540, 1600, 90, t, pt - 0.1, "#fff", glow=True)
    over += stamp_red("DU BIST EIN DIEB", t, T["dieb"] - 0.05, 1730, 100, 760)
    k = ease(clamp((t - pt + 0.2) / 0.9))
    fx, fy = forehead(V)
    return w, (lerp(fx, 520, k), lerp(fy + 40, GH - 320, k), lerp(3.0, 1.3, k)), over


def rain(t, op=0.5):
    o = []
    for i in range(70):
        x = (i * 151 + t * 300) % 1400 - 160; y = (i * 263 + t * 1900) % 2200 - 200
        o.append('<path d="M %s %s l -14 46" stroke="#9ab4d8" stroke-width="3" opacity="%s"></path>' % (f(x), f(y), f(op)))
    return "".join(o)


def shot_reject(t, t0, t1):
    ta, tf, tz = T["arbeit"] - 0.25, T["familie"] - 0.25, T["zurueck"] - 0.25
    over = ''
    if t < tf:
        # work: master slams the door
        w = '<rect x="-2000" y="-2000" width="6000" height="6000" fill="url(#xSky)"></rect><rect x="-2000" y="%s" width="6000" height="2000" fill="#1a1418"></rect>' % GH
        w += gable_house(560, GH, 420, 640, seed=3)
        w += '<text x="770" y="%s" text-anchor="middle" font-family="Anton" font-size="44" fill="#ffcf8a">WERKSTATT</text>' % (GH - 700)
        dx0, dw = 700, 140
        w += '<rect x="%s" y="%s" width="%s" height="260" fill="#ffb35a" opacity="0.8"></rect>' % (dx0, GH - 260, dw)
        M = stand(dx0 + 70, GH, -1); M["hand"] = (dx0 - 10, GH - 330); M["elbow"] = (dx0 + 30, GH - 300)
        w += character(M, -1, "crowd", "scream", t=t)
        cl = ease_in(clamp((t - ta - 0.4) / 0.25))
        w += '<rect x="%s" y="%s" width="%s" height="260" fill="#3a2414" stroke="#ff2d55" stroke-width="3"></rect>' % (f(dx0 + dw * (1 - cl)), GH - 260, f(dw * cl + 2))
        V = stand(470, GH, 1); V["hand"] = (560, GH - 330); V["elbow"] = (510, GH - 300)
        w += character(V, 1, "victim", "fear", t=t) + brand_mark(V, 1, t)
        if cl >= 1:
            w += impact_star(dx0 + 10, GH - 140, clamp(1 - (t - ta - 0.65) / 0.3), 60)
        over += stamp_red("KEINE ARBEIT", t, ta + 0.25, 1650, 110, 680)
        cam = (600, GH - 320, 1.2)
    elif t < tz:
        # family turns away
        w = city_bg(t, GH)
        u = clamp((t - tf) / (tz - tf))
        V = stand(330, GH, 1); V["hand"] = (430, GH - 340); V["elbow"] = (380, GH - 320)
        w += character(V, 1, "victim", "pain", t=t) + brand_mark(V, 1, t)
        fx = lerp(640, 760, ease(u))
        W_ = walk_pose(fx, GH, 1, t, sp=3.0, guard=False) if u > 0.2 else stand(fx, GH, -1)
        w += character(W_, 1 if u > 0.2 else -1, "woman", "pain", hat="coif", t=t)
        C = walk_pose(0, 0, 1, t, sp=3.0, guard=False) if u > 0.2 else stand(0, 0, -1)
        w += '<g transform="translate(%s %s) scale(0.6)">%s</g>' % (f(fx + 110), GH, character(C, 1 if u > 0.2 else -1, "crowd", "fear", t=t))
        w += label(fx + 40, GH - 620, "FAMILIE", t, tf + 0.1)
        over += stamp_red("KEINE FAMILIE", t, tf + 0.25, 1650, 110, 720)
        cam = (540, GH - 320, 1.15)
    else:
        # alone on a road in the rain
        w = '<rect x="-2000" y="-2000" width="6000" height="6000" fill="#0c0c16"></rect>'
        w += '<path d="M -2000 %s L 4000 %s L 4000 3000 L -2000 3000 Z" fill="#161420"></path>' % (GH, GH)
        w += '<path d="M 540 %s L 300 3000 L 780 3000 Z" fill="#221c26"></path>' % (GH - 300)
        w += tree(200, GH - 300, 0.8)
        u = clamp((t - tz) / (t1 - tz))
        vx = lerp(560, 640, u)
        V = walk_pose(vx, GH - 100 * u, 1, t, sp=2.5, hunch=0.6, guard=False)
        w += '<g transform="translate(%s %s) scale(%s) translate(%s %s)">%s</g>' % (f(vx), f(GH), f(lerp(1.0, 0.7, u)), f(-vx), f(-GH), character(V, 1, "victim", "tired", t=t) + brand_mark(V, 1, t))
        over += rain(t)
        over += stamp_red("KEIN ZURÜCK", t, tz + 0.25, 1650, 110, 640)
        cam = (580, GH - 330, 1.2)
    return w, cam, over


def shot_word(t, t0, t1):
    w = '<rect x="-2000" y="-2000" width="6000" height="6000" fill="#07050a"></rect>'
    w += '<g transform="translate(540 780) scale(2.2) translate(-540 -780)">' + brand_iron((660, 700), (470, 840), 1.4, t) + '</g>'
    word = "GEBRANDMARKT"
    tw = T["gebrandmarkt"]
    n = int(clamp((t - tw + 0.1) / 0.9) * len(word) + 0.999)
    over = pop_text("DESHALB SAGEN WIR HEUTE NOCH:", 540, 1150, 60, t, t0, "#fff", glow=False)
    if n > 0:
        over += '<text x="540" y="1350" text-anchor="middle" font-family="Anton" font-size="148" fill="#ff7a1a" stroke="#000" stroke-width="10" paint-order="stroke" filter="url(#glowBig)">%s</text>' % word[:n]
    over += pop_text("= FÜR IMMER GEZEICHNET", 540, 1500, 64, t, tw + 1.0, "#ffb21a", glow=True)
    over += bflash(t, tw, 0.25, 0.4, "#ff6a2a")
    return w, (540, 960, 1.0), over


def cta(t, t0):
    return pop_text("FOLGE FÜR NR. 25", 540, 1480, 64, t, t0, "#ffb21a", glow=True)


def shot_end(t, t0, t1):
    c2 = T["gesicht"] + (T["sie_end"])
    w, cam, over = hook_view(t - T["sie_end"], title=False, c=99)
    over += pop_text("SIE HALTEN DICH FEST…", 540, 1650, 92, t, t0, "#fff", glow=True, dur=T["wieder"] - t0 - 0.1)
    over += pop_text("UND WIEDER…", 540, 1650, 120, t, T["wieder"] - 0.1, "#ff2a3d", glow=True)
    over += cta(t, T["eisen_end"])
    return w, cam, over


SHOTS = [
    (0.0, shot_hook), (T["dein"] - 0.1, shot_steal), (T["der"] - 0.1, shot_forge), (T["zwei"] - 0.1, shot_block),
    (T["dann"] - 0.1, shot_burn), (T["das"] - 0.1, shot_mark), (T["keine"] - 0.1, shot_reject),
    (T["deshalb"] - 0.1, shot_word), (T["sie_end"] - 0.05, shot_end),
]
