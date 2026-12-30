

# ================= Schwedentrunk props =================
GY = 1300          # ground of the farmyard
BROWN = "#6a4a1c"


def supine(x, y, t, kick=1.0, arch=0.0):
    """lying on the back, head to the left, face up. hip at (x, y)."""
    k1 = math.sin(t * 9) * kick; k2 = math.sin(t * 9 + 2.1) * kick
    P = {"hip": (x, y - 10 * arch), "neck": (x - 175, y - 8 - 14 * arch), "shoulder": (x - 160, y - 10 - 14 * arch), "head": (x - 235, y - 14),
         "knee": (x + 105 + 10 * k1, y - 70 - 30 * k1), "ankle": (x + 200 + 30 * k1, y - 5 - 20 * max(0, k1)),
         "knee2": (x + 95 + 10 * k2, y - 60 - 30 * k2), "ankle2": (x + 190 + 30 * k2, y - 2 - 20 * max(0, k2)),
         "elbow": (x - 110, y + 40), "hand": (x - 30, y + 50), "elbow2": (x - 120, y + 36), "hand2": (x - 40, y + 46), "head_rot": -90}
    return P


def mouth_of(P):
    hx, hy = P["head"]
    return hx + 22, hy - 30


def funnel(mx, my, s=1.0, fill_k=0.0):
    o = '<g transform="translate(%s %s) scale(%s)">' % (f(mx), f(my), f(s))
    o += '<path d="M -10 -10 L -70 -150 L 70 -150 L 10 -10 L 6 8 L -6 8 Z" fill="#8a8a94" stroke="#ff2d55" stroke-width="3"></path>'
    o += '<ellipse cx="0" cy="-150" rx="70" ry="14" fill="#2a2228" stroke="#cfd0d8" stroke-width="3"></ellipse>'
    if fill_k > 0:
        o += '<ellipse cx="0" cy="-150" rx="%s" ry="%s" fill="%s"></ellipse>' % (f(62 * fill_k), f(11 * fill_k), BROWN)
    o += '<path d="M -50 -140 L -14 -24" stroke="#e8e8f0" stroke-width="4" opacity="0.5"></path>'
    return o + '</g>'


def bucket(x, y, tilt=0.0, s=1.0, full=True):
    o = '<g transform="translate(%s %s) rotate(%s) scale(%s)">' % (f(x), f(y), f(tilt), f(s))
    o += '<path d="M -55 -60 L 55 -60 L 44 60 L -44 60 Z" fill="#5a3a20" stroke="#ff2d55" stroke-width="3"></path>'
    for yy in (-30, 30):
        o += '<rect x="-54" y="%s" width="108" height="9" fill="#2a2228"></rect>' % yy
    o += '<path d="M -55 -60 Q 0 -140 55 -60" stroke="#2a2228" stroke-width="5" fill="none"></path>'
    if full:
        o += '<ellipse cx="0" cy="-60" rx="54" ry="11" fill="%s"></ellipse>' % BROWN
    return o + '</g>'


def stream(x0, y0, x1, y1, t, w=16):
    """brown liquid stream with wobble and drops"""
    mx = (x0 + x1) / 2 + 12 * math.sin(t * 13); my = (y0 + y1) / 2
    o = '<path d="M %s %s Q %s %s %s %s" stroke="%s" stroke-width="%s" fill="none" stroke-linecap="round" opacity="0.95"></path>' % (
        f(x0), f(y0), f(mx), f(my), f(x1), f(y1), BROWN, f(w))
    o += '<path d="M %s %s Q %s %s %s %s" stroke="#a07a3a" stroke-width="%s" fill="none" opacity="0.6"></path>' % (
        f(x0 + 3), f(y0), f(mx + 3), f(my), f(x1 + 2), f(y1), f(w * 0.3))
    r = random.Random(int(t * 15))
    for i in range(6):
        dx = r.uniform(-60, 60); dy = r.uniform(-40, 10)
        o += '<circle cx="%s" cy="%s" r="%s" fill="%s"></circle>' % (f(x1 + dx), f(y1 + dy), f(r.uniform(3, 8)), BROWN)
    return o


def big_hat(head, face=1, s=1.0, feather="#e8e0d0"):
    hx, hy = head
    o = '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#0b0a10" stroke="#5a1622" stroke-width="3"></ellipse>' % (f(hx), f(hy - 32 * s), f(80 * s), f(16 * s))
    o += '<path d="M %s %s Q %s %s %s %s Z" fill="#0b0a10" stroke="#5a1622" stroke-width="3"></path>' % (
        f(hx - 42 * s), f(hy - 34 * s), f(hx), f(hy - 110 * s), f(hx + 42 * s), f(hy - 34 * s))
    o += '<path d="M %s %s Q %s %s %s %s" stroke="%s" stroke-width="%s" fill="none" stroke-linecap="round"></path>' % (
        f(hx - 20 * face * s), f(hy - 60 * s), f(hx - 90 * face * s), f(hy - 120 * s), f(hx - 130 * face * s), f(hy - 70 * s), feather, f(10 * s))
    return o


def trooper(P, face, t, expr="grin"):
    return character(P, face, "crowd", expr, t=t) + big_hat(P["head"], face) + crossbelt(P, face)


def belly(P, b):
    """swollen belly on a supine victim, b 0..1"""
    if b <= 0:
        return ''
    hx, hy = P["hip"]; nx, ny = P["neck"]
    cx, cy = (hx * 0.62 + nx * 0.38), (hy + ny) / 2 - 10 - 40 * b
    return ('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#xSkin)" stroke="#ff2d55" stroke-width="4" opacity="0.92" filter="url(#glow)"></ellipse>'
            '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" opacity="0.5"></ellipse>') % (
        f(cx), f(cy), f(70 + 30 * b), f(18 + 62 * b), f(cx), f(cy + 10), f(50 * b), f(36 * b), BROWN)


def farmyard(t, fire=0.0):
    o = ['<rect x="-3000" y="-1500" width="9000" height="5000" fill="url(#xSky)"></rect>']
    o.append('<circle cx="780" cy="420" r="62" fill="#f2e6e6" opacity="0.85"></circle>')
    for i, x in enumerate((-300, 60, 760, 1120)):
        o.append(fachwerk_house(x, GY - 120, 320, 340, seed=i + 3, lit=(1,)))
    if fire > 0:
        for i, x in enumerate((60, 260, 900)):
            o.append(flames(x, GY - 380, 90, 160 * fire, t, i + 5))
        o.append('<rect x="-3000" y="-1500" width="9000" height="5000" fill="#ff5a1a" opacity="%s"></rect>' % f(0.06 * fire))
    o.append('<rect x="-3000" y="%s" width="9000" height="2000" fill="#1e1712"></rect>' % (GY - 120))
    # puddle of slurry + straw
    o.append('<ellipse cx="560" cy="%s" rx="420" ry="40" fill="#3a2a14" opacity="0.8"></ellipse>' % (GY + 70))
    r = random.Random(3)
    for i in range(40):
        x = r.uniform(-400, 1500); y = r.uniform(GY - 110, GY + 300)
        o.append('<path d="M %s %s l %s %s" stroke="#a08040" stroke-width="3" opacity="0.5"></path>' % (f(x), f(y), f(r.uniform(-30, 30)), f(r.uniform(-8, 8))))
    return "".join(o)


def torture_scene(t, pour=1.0, b=0.0, kick=1.0, expr="scream", show_pourer=True, holder=True, fire=0.0, fill_k=0.6):
    o = [farmyard(t, fire)]
    vx = 560
    P = supine(vx, GY + 60, t, kick)
    mx, my = mouth_of(P)
    shake_ = 3 * math.sin(t * 30) * kick
    bx, by = mx + 70, my - 330
    tilt = lerp(0, -115, pour)
    # soldiers BEHIND the victim
    if show_pourer:
        S = stand(mx + 230, GY - 30, -1)
        S["elbow"] = (mx + 190, by + 70); S["hand"] = (bx + 40, by + 40)
        S["elbow2"] = (mx + 160, by + 130); S["hand2"] = (bx + 20, by + 70)
        o.append('<g opacity="0.9">' + trooper(S, -1, t, "grin") + '</g>')
    if holder:
        H = kneel(mx - 40, GY - 20, 1)
        H["elbow"] = (mx - 20, my - 90); H["hand"] = (mx - 6, my - 120)
        H["elbow2"] = (mx - 70, my - 40); H["hand2"] = (P["head"][0] - 30, P["head"][1] - 40)
        o.append('<g opacity="0.9">' + trooper(H, 1, t, "grin") + '</g>')
    o.append('<ellipse cx="%s" cy="%s" rx="330" ry="110" fill="#ff2d55" opacity="0.10" filter="url(#glowBig)"></ellipse>' % (f(vx - 60), f(GY + 30)))
    o.append(character(P, 1, "victim", expr, t=t))
    o.append(belly(P, b))
    o.append(funnel(mx + shake_, my, 1.0, fill_k if pour > 0 else 0))
    if show_pourer:
        o.append(bucket(bx, by, tilt, 1.0, True))
        if pour > 0.6:
            o.append(stream(bx - 50, by - 10, mx + shake_, my - 150, t, 18))
    # liquid overflowing from the mouth
    if pour > 0.6:
        for i in range(3):
            ph = (t * 1.3 + i / 3.0) % 1.0
            o.append('<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="%s"></circle>' % (
                f(mx + 14 + 30 * ph), f(my + 10 + 40 * ph * ph), f(7 - 3 * ph), BROWN, f(1 - ph)))
    return "".join(o), P


# --------------------------- shots ---------------------------
def hook_view(t, zoom_out=True, title=True):
    w, P = torture_scene(t, pour=1.0, b=0.35 + 0.1 * math.sin(t * 2), kick=1.0)
    k = ease(clamp((t - T["jauche"] + 0.2) / 0.8)) if zoom_out else 0.0
    mx, my = mouth_of(P)
    z = lerp(2.2, 1.0, k)
    cx = lerp(mx + 70, 600, k); cy = lerp(my - 140, GY - 300, k)
    over = ''
    if title:
        over += pop_text("TRICHTER IN DEN MUND…", 540, 1650, 96, t, -1, "#fff", glow=True, dur=T["jauche"] - 0.15 + 1)
        over += pop_text("…VOLL MIT JAUCHE!", 540, 1650, 110, t, T["jauche"] - 0.1, "#c89a4a", glow=True, dur=T["schweden"] - T["jauche"] - 0.1)
        over += pop_text("SCHWEDENTRUNK!", 540, 1650, 116, t, T["schweden"] - 0.1, "#ff2a3d", glow=True)
    sh = 5 * math.sin(t * 41) * (1 - k)
    return w, (cx + sh, cy, z), over


def shot_hook(t, t0, t1):
    return hook_view(t)


def shot_raid(t, t0, t1):
    """soldiers storm the village: running troopers, fleeing peasant, fire"""
    w = farmyard(t, fire=clamp((t - t0) / 1.5))
    for i, base in enumerate((-200, 60, 1200)):
        x = base + 300 * (t - t0) * (1 if base < 600 else -1)
        fc = 1 if base < 600 else -1
        P = walk_pose(x, GY, fc, t + i, 10.0, 0.2, guard=False)
        P["elbow"] = (P["shoulder"][0] + 50 * fc, P["shoulder"][1] - 40); P["hand"] = (P["shoulder"][0] + 70 * fc, P["shoulder"][1] - 130)
        w += trooper(P, fc, t, "grin")
        w += '<path d="M %s %s L %s %s" stroke="#cfd0d8" stroke-width="7" stroke-linecap="round"></path>' % (
            f(P["hand"][0]), f(P["hand"][1]), f(P["hand"][0] + 30 * fc), f(P["hand"][1] - 110))
    if t > T["geld"] - 0.5:
        # victim grabbed by the collar
        V = stand(620, GY + 40, -1)
        V = shift_pose(V, 6 * math.sin(t * 16), 0)
        V["elbow"] = (580, GY - 300); V["hand"] = (520, GY - 360)
        w += character(V, -1, "victim", "fear", t=t)
        S = stand(880, GY + 40, -1)
        S["elbow"] = (820, GY - 300); S["hand"] = (V["neck"][0] + 20, V["neck"][1] + 20)
        w += trooper(S, -1, t, "grin")
        w += label(V["head"][0], V["head"][1] - 110, "DU", t, T["geld"] - 0.4, "#ff2a3d")
    over = '<text x="1000" y="1520" text-anchor="end" font-family="Anton" font-size="44" fill="#ffb21a" opacity="0.9">DREISSIGJÄHRIGER KRIEG · 1618–1648</text>'
    over += pop_text("SOLDATEN STÜRMEN DEIN DORF", 540, 1650, 82, t, T["soldaten"] - 0.1, "#fff", glow=True, dur=T["geld"] - T["soldaten"] - 0.1)
    over += stamp_red("„WO IST DEIN GELD?“", t, T["geld"] - 0.1, 1650, 90, 860)
    u = (t - t0) / (t1 - t0)
    return w, (600, GY - 320, lerp(1.0, 1.25, u)), over


def shot_thrown(t, t0, t1):
    tf = T["werfen"] + 0.3
    k = ease(clamp((t - tf) / 0.35))
    w = farmyard(t, 0.5)
    vx = 560
    Pst = stand(vx - 100, GY + 60, 1)
    Pst["head_rot"] = 0
    Pdn = supine(vx, GY + 60, t, 1.0)
    P = lerp_pose(Pst, Pdn, k)
    P["head_rot"] = lerp(0, -90, k)
    w += character(P, 1, "victim", "scream", t=t)
    if t > T["haelt"] - 0.3:
        mx, my = mouth_of(Pdn)
        H = kneel(mx - 120, GY + 70, 1)
        H["elbow2"] = (mx - 90, my + 20); H["hand2"] = (Pdn["head"][0] - 10, Pdn["head"][1] - 20)
        H["elbow"] = (mx - 60, my + 30); H["hand"] = (Pdn["head"][0] + 20, Pdn["head"][1] + 10)
        w += trooper(H, 1, t, "grin")
        w += label(H["head"][0], H["head"][1] - 120, "SOLDAT", t, T["haelt"] - 0.2)
    else:
        S = stand(vx - 300, GY + 60, 1)
        sh = ease(clamp((t - tf + 0.3) / 0.3))
        S["elbow"] = (vx - 230, GY - 280); S["hand"] = (lerp(vx - 190, vx - 120, sh), GY - 300 + 40 * sh)
        w += trooper(S, 1, t, "grin")
    if 0 < t - tf - 0.3 < 0.4:
        w += impact_star(vx - 100, GY + 40, (t - tf - 0.3) / 0.4, 70)
    over = pop_text("AUF DEN BODEN", 540, 1650, 110, t, T["werfen"] - 0.1, "#fff", glow=True, dur=T["haelt"] - T["werfen"] - 0.15)
    over += pop_text("KOPF FESTGEHALTEN", 540, 1650, 100, t, T["haelt"] - 0.1, "#ff2a3d", glow=True)
    return w, (560, GY - 160, lerp(1.25, 1.5, clamp((t - t0) / (t1 - t0)))), over


def shot_pour(t, t0, t1):
    pour = ease(clamp((t - T["giessen"] + 0.2) / 0.5))
    n_b = 1 + int(max(0, t - T["giessen"]) / 0.55)
    w, P = torture_scene(t, pour=pour, b=0.15 * pour, kick=0.8)
    w += label(P["head"][0] + 300, P["head"][1] - 470, "JAUCHE", t, T["giessen"], "#c89a4a")
    over = pop_text("SIE GIESSEN", 540, 1650, 110, t, T["giessen"] - 0.1, "#c89a4a", glow=True, dur=T["eimer"] - T["giessen"] - 0.1)
    if t > T["eimer"] - 0.1:
        over += '<text x="540" y="1680" text-anchor="middle" font-family="Anton" font-size="120" fill="#ff2a3d" stroke="#000" stroke-width="10" paint-order="stroke" filter="url(#glowBig)">%d. EIMER</text>' % min(n_b, 9)
    mx, my = mouth_of(P)
    return w, (mx + 120, my - 180, lerp(1.4, 1.6, clamp((t - t0) / (t1 - t0)))), over


def shot_belly(t, t0, t1):
    b = lerp(0.3, 1.0, ease(clamp((t - T["bauch"]) / 1.4)))
    choke = t > T["wuergst"] - 0.1
    w, P = torture_scene(t, pour=1.0, b=b, kick=1.4 if choke else 0.9, expr="scream" if int(t * 5) % 2 else "pain")
    over = pop_text("DER BAUCH BLÄHT SICH", 540, 1650, 96, t, T["bauch"] - 0.1, "#fff", glow=True, dur=T["wuergst"] - T["bauch"] - 0.1)
    over += pop_text("DU WÜRGST", 540, 1650, 120, t, T["wuergst"] - 0.1, "#c89a4a", glow=True, dur=T["keine"] - T["wuergst"] - 0.1)
    over += stamp_red("KEINE LUFT", t, T["keine"] - 0.05, 1650, 120, 640)
    if t > T["keine"] - 0.1:
        over += '<rect width="1080" height="1920" fill="#000" opacity="%s"></rect>' % f(0.25 + 0.15 * math.sin(t * 6))
    hx, hy = P["hip"]
    if t < T["wuergst"] - 0.1:
        cam = (hx - 70, hy - 110, lerp(1.9, 2.2, clamp((t - t0) / 1.2)))
    else:
        mx, my = mouth_of(P)
        cam = (mx + 60 + 5 * math.sin(t * 37), my - 40, 2.4)
    return w, cam, over


def shot_money(t, t0, t1):
    w, P = torture_scene(t, pour=0.0 if t < T["weiter"] - 0.2 else ease(clamp((t - T["weiter"] + 0.2) / 0.4)), b=0.85, kick=0.6, expr="fear")
    mx, my = mouth_of(P)
    over = pop_text("„WO IST DAS GELD?“", 540, 1650, 100, t, T["sag"] - 0.1, "#fff", glow=True, dur=T["oder"] - T["sag"] - 0.1)
    over += pop_text("…ODER WEITER!", 540, 1650, 116, t, T["oder"] - 0.1, "#ff2a3d", glow=True)
    over += pop_text("HÄTTEST DU ES VERRATEN?", 540, 1500, 64, t, T["sag"] + 0.4, "#ffb21a", glow=True)
    u = (t - t0) / (t1 - t0)
    return w, (mx + 100, my - 120, lerp(1.3, 1.55, u)), over


def shot_end(t, t0, t1):
    tt = t - T["sie_end"]
    w, cam, over = hook_view(tt, zoom_out=False, title=False)
    over += pop_text("UND WIEDER…", 540, 1650, 110, t, T["wieder"] - 0.1, "#ff2a3d", glow=True)
    over += pop_text("HÄTTEST DU ES VERRATEN?", 540, 1500, 64, t, t0, "#ffb21a", glow=True)
    return w, cam, over


SHOTS = [
    (0.0, shot_hook), (T["dreissig"] - 0.15, shot_raid), (T["werfen0"] - 0.15, shot_thrown), (T["dann"] - 0.1, shot_pour),
    (T["dein_b"] - 0.1, shot_belly), (T["sag"] - 0.15, shot_money), (T["sie_end"] - 0.05, shot_end),
]
