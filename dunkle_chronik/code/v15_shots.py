
# ================= Streckbank shots — x-ray style, close framing =================
KEY = {w.lower() for w in ["Umdrehung", "SCHULTERN", "SPRINGEN", "HERAUS", "Streckbank", "Nürnberg", "1590", "gestohlen", "Nein", "Holzbank",
                           "Hände", "Kopf", "Füße", "festgebunden", "Walze", "Kurbel", "dreht", "Arme", "Beine", "Muskel", "brennt",
                           "Schreiber", "einziges", "Wort", "Schlimmste", "gestanden", "unschuldig", "gestand"]}
CHUNKS = make_chunks()

BY = 1200            # body axis (lying)
FX = 900             # feet anchor
VSC = 1.12
FLOOR = 1520
ROLL_X = 110         # head-end roller with crank
FOOT_X = 1010
DEFS15 = ('<defs><radialGradient id="sTorch" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ff8a3a" stop-opacity="0.55"></stop>'
          '<stop offset="1" stop-color="#ff8a3a" stop-opacity="0"></stop></radialGradient></defs>')


def to_world(p):
    return (FX + p[1] * VSC, BY - p[0] * VSC)


def victim_pose(t, k=0.0, flail=0.0):
    P = stand(0, 0, 1)
    w = math.sin(t * 9) * flail
    P["elbow"] = (14 + 4 * w, -470 - 40 * k); P["hand"] = (18, -560 - 80 * k)
    P["elbow2"] = (-6, -466 - 40 * k); P["hand2"] = (-4, -552 - 80 * k)
    P["knee"] = (6 + 4 * w, -100 + 20 * k); P["ankle"] = (10, -6 + 60 * k)
    P["knee2"] = (-10, -100 + 20 * k); P["ankle2"] = (-16, -6 + 60 * k)
    P["neck"] = (4, -370 - 10 * k); P["shoulder"] = (2, -352 - 10 * k); P["head"] = (10 + 3 * w, -430 - 14 * k)
    return P


def victim(t, k=0.0, expr="scream", flail=0.6, sh_glow=0.0):
    P = victim_pose(t, k, flail)
    o = '<g transform="translate(%s %s) scale(%s) rotate(-90)">%s</g>' % (FX, BY, VSC, character(P, 1, "victim", expr, t=t))
    if sh_glow > 0:
        sx, sy = to_world(P["shoulder"])
        o += '<circle cx="%s" cy="%s" r="46" fill="#ff2a3d" opacity="%s" filter="url(#glowBig)"></circle>' % (f(sx), f(sy - 6), f(sh_glow))
    return o, P


def room(t, light=1.0):
    o = [DEFS15, stone_blocks(-800, -400, 2700, FLOOR + 400, 26, 5)]
    o.append('<rect x="-800" y="%s" width="2700" height="1400" fill="#141016"></rect>' % FLOOR)
    for i in range(16):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#241e28" stroke-width="3"></line>' % (-800 + i * 180, FLOOR, -1000 + i * 240, FLOOR + 1300))
    o.append('<rect x="-800" y="-400" width="2700" height="%s" fill="#0a0c24" opacity="0.5"></rect>' % (FLOOR + 400))
    for tx in (-40, 560, 1160):
        fl = 0.85 + 0.15 * math.sin(t * 13 + tx)
        o.append('<circle cx="%s" cy="820" r="380" fill="url(#sTorch)" opacity="%s"></circle>' % (tx, f(light * fl)))
        o.append('<rect x="%s" y="840" width="20" height="90" fill="#3a2010"></rect>' % (tx - 10))
        o.append(flames(tx, 845, 46, 90, t, tx))
    for cx in (300, 820):
        o.append(chain_links((cx, 500), (cx + 50, 740), 9, 20))
    return "".join(o)


def bench():
    o = '<rect x="%s" y="%s" width="%s" height="44" rx="6" fill="#6a4424" stroke="#ff2d55" stroke-width="2.5"></rect>' % (ROLL_X - 30, BY + 34, FOOT_X - ROLL_X + 60)
    for x in range(ROLL_X, FOOT_X, 90):
        o += '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#4a2e18" stroke-width="3"></line>' % (x, BY + 36, x, BY + 76)
    for x in (ROLL_X + 10, FOOT_X - 20, (ROLL_X + FOOT_X) // 2):
        o += '<rect x="%s" y="%s" width="30" height="%s" fill="#4a2e18" stroke="#ff2d55" stroke-width="2"></rect>' % (x - 15, BY + 78, FLOOR - BY - 78)
    return o


def roller(x, y, ang, crank=True, r=46, glow=0.0):
    o = '<g transform="translate(%s %s)">' % (f(x), f(y))
    o += '<circle cx="0" cy="0" r="%s" fill="#7a5030" stroke="#ff2d55" stroke-width="3"></circle>' % r
    if crank:
        for i in range(4):
            a = math.radians(ang + i * 90)
            o += '<line x1="0" y1="0" x2="%s" y2="%s" stroke="#5a3418" stroke-width="16" stroke-linecap="round"></line>' % (f(math.cos(a) * r * 2.4), f(math.sin(a) * r * 2.4))
            o += '<circle cx="%s" cy="%s" r="11" fill="#3a2010"></circle>' % (f(math.cos(a) * r * 2.4), f(math.sin(a) * r * 2.4))
        # ratchet teeth
        for i in range(12):
            a = math.radians(ang + i * 30)
            o += '<path d="M%s %s L %s %s" stroke="#c8c8d0" stroke-width="5"></path>' % (f(math.cos(a) * r), f(math.sin(a) * r), f(math.cos(a) * (r + 12)), f(math.sin(a) * (r + 12)))
    a = math.radians(ang)
    o += '<line x1="0" y1="0" x2="%s" y2="%s" stroke="#3a2010" stroke-width="6"></line>' % (f(math.cos(a) * r), f(math.sin(a) * r))
    if glow > 0:
        o += '<circle cx="0" cy="0" r="%s" fill="none" stroke="#ff2a3d" stroke-width="10" opacity="%s" filter="url(#glow)"></circle>' % (r + 14, f(glow))
    return o + '</g>'


def rope(p, q, glow=0.0, taut=1.0, t=0.0):
    sag = 26 * (1 - taut) + 2 * math.sin(t * 30) * taut
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + sag
    o = ''
    if glow > 0:
        o += '<path d="M%s %s Q %s %s %s %s" stroke="#ff2a3d" stroke-width="16" fill="none" opacity="%s" filter="url(#glow)"></path>' % (f(p[0]), f(p[1]), f(mx), f(my), f(q[0]), f(q[1]), f(glow))
    o += '<path d="M%s %s Q %s %s %s %s" stroke="#d8b070" stroke-width="7" fill="none" stroke-dasharray="14 5"></path>' % (f(p[0]), f(p[1]), f(mx), f(my), f(q[0]), f(q[1]))
    return o


def scene(t, k=0.0, ang=0.0, expr="scream", flail=0.6, glow=0.0, sh_glow=0.0, exec_on=True, crank_k=0.0, ropes=(1, 1), scribe=False, light=1.0):
    o = room(t, light)
    if scribe:
        o += scribe_desk(t)
    # executioner at the crank (behind the roller)
    if exec_on:
        E = stand(ROLL_X + 90, FLOOR - 40, -1)
        a = math.radians(ang)
        hx, hy = ROLL_X + math.cos(a) * 110, BY + math.sin(a) * 110
        E["hand"] = (hx, hy); E["hand2"] = (hx - 10, hy + 6)
        E["elbow"] = ((E["shoulder"][0] + hx) / 2 + 10, (E["shoulder"][1] + hy) / 2 + 30)
        E["elbow2"] = (E["elbow"][0] + 14, E["elbow"][1] + 6)
        o += character(E, -1, "exec", "stern", hat="hood", t=t)
    o += bench()
    vo, P = victim(t, k, expr, flail, sh_glow)
    hands = to_world(P["hand"]); feet = to_world(P["ankle"])
    if ropes[0]:
        o += rope((ROLL_X + 30, BY - 20), hands, glow, 1.0, t)
    if ropes[1]:
        o += rope(feet, (FOOT_X - 30, BY - 10), glow, 1.0, t + 1)
    o += vo
    o += roller(ROLL_X, BY - 10, ang, True, 46, glow * 0.6)
    o += roller(FOOT_X, BY - 10, 0, False, 34)
    return o, P


def scribe_desk(t):
    o = '<rect x="1080" y="1250" width="380" height="30" fill="#5a3a1a" stroke="#ff2d55" stroke-width="2"></rect>'
    o += '<rect x="1110" y="1280" width="22" height="240" fill="#4a2e18"></rect><rect x="1410" y="1280" width="22" height="240" fill="#4a2e18"></rect>'
    o += '<path d="M 1150 1248 l 170 0 l 10 -8 l -170 0 Z" fill="#e8dcc0"></path>'
    S = stand(1380, FLOOR, -1)
    S["hand"] = (1260, 1235); S["elbow"] = (1320, 1180)
    o += character(S, -1, "scribe", "stern", hat="cap", t=t)
    o += '<path d="M 1258 1236 l -30 -60" stroke="#fff" stroke-width="5"></path><path d="M 1228 1176 q 20 -10 6 -40" stroke="#fff" stroke-width="3" fill="none"></path>'
    return o


def head_w(P):
    return to_world(P["head"])


# --------------------------- shots ---------------------------
def shot_hook(t, t0, t1):
    jolt = 1 - clamp(t / 0.25)
    turns = clamp((t - T["umdrehung"] + 0.2) / 0.6)
    k = 0.5 + 0.4 * turns + 0.08 * math.sin(t * 3)
    ang = -60 + 90 * turns
    w, P = scene(t, k, ang, "scream", 1.4, glow=0.4 + 0.3 * turns, sh_glow=0.6 * clamp((t - T["schultern"] + 0.2) / 0.3) * (0.6 + 0.4 * math.sin(t * 18)))
    hx, hy = head_w(P)
    out = ease(clamp((t - T["und0"] + 0.1) / 0.9))
    z = lerp(2.3, 1.15, out)
    cx = lerp(hx + 30, 540, out); cy = lerp(hy - 30, BY + 40, out)
    over = pop_text("DIE STRECKBANK", 540, 1640, 120, t, T["heraus"] - 0.1, RED, glow=True)
    sh = 14 * jolt * math.sin(t * 90) + 5 * math.sin(t * 43)
    return w, (cx + sh, cy, z), over


def shot_question(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w, P = scene(t, 0.4, -30, "fear", 0.5)
    hx, hy = head_w(P)
    return w, (lerp(540, hx + 120, u), lerp(BY + 40, hy, u), lerp(1.15, 1.6, ease(u))), ""


def shot_city(t, t0, t1):
    u = t - t0
    o = [DEFS15, '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#0c1030"></rect>', '<circle cx="820" cy="420" r="70" fill="#f2e6e6" opacity="0.9"></circle>']
    o.append(church_tower(560, 1300, 1.3))
    for i, x in enumerate((-280, 20, 830, 1120)):
        o.append(fachwerk_house(x, 1300, 300, 360, seed=i + 3, lit=(0, 2)))
    o.append('<rect x="-1500" y="1300" width="4080" height="2000" fill="#241a20"></rect>')
    o.append(cobbles(1300, 2300, -600, 1700, 3))
    G = stand(300, 1620, 1); G["elbow"] = (340, 1340); G["hand"] = (420, 1300)
    o.append(character(G, 1, "judge", "stern", t=t))
    V = stand(760, 1620, -1)
    no = t >= T["nein"] - 0.1
    o.append(character(V, -1, "victim", "fear" if not no else "stern", t=t))
    over = pop_text("NÜRNBERG 1590", 540, 1640, 110, t, T["nuernberg"] - 0.05, "#fff", glow=True, dur=T["man"] - T["nuernberg"])
    over += stamp_red("DIEB?", t, T["gestohlen"] - 0.1, 1640, 150, 480)
    over += pop_text("„NEIN.“", 540, 1820 - 140, 110, t, T["nein"] - 0.05, "#fff", glow=True) if t >= T["nein"] - 0.05 else ""
    return "".join(o), (540, 1300, 1.05 + 0.03 * u), over


def ring(x, y, r_, s, t, t0):
    if t < t0:
        return ""
    k = back_out(clamp((t - t0) / 0.25))
    return ('<g transform="translate(%s %s) scale(%s)"><circle cx="0" cy="0" r="%s" fill="none" stroke="#ff2a3d" stroke-width="8" filter="url(#glow)"></circle>%s</g>') % (
        f(x), f(y), f(k), r_, txt(s, 0, -r_ - 24, 56, "#fff", "Anton", stroke=8))


def shot_tie(t, t0, t1):
    rh = t >= T["haende"] - 0.2; rf = t >= T["fuesse"] - 0.2
    w, P = scene(t, 0.0, -90, "fear", 0.4, exec_on=False, ropes=(rh, rf))
    ha = to_world(P["hand"]); an = to_world(P["ankle"])
    w += ring(ha[0], ha[1], 70, "HÄNDE", t, T["haende"] - 0.1)
    w += ring(an[0], an[1], 70, "FÜSSE", t, T["fuesse"] - 0.1)
    over = pop_text("FESTGEBUNDEN", 540, 1640, 120, t, T["festgebunden"] - 0.1, RED, glow=True)
    return w, (540, BY + 20, 1.15), over


def shot_roller(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w, P = scene(t, 0.05, -90 + 10 * math.sin(t * 2), "fear", 0.4, glow=0.3)
    over = pop_text("DIE WALZE", 540, 1640, 120, t, T["walze"] - 0.1, "#ffb21a", glow=True, dur=T["und0"] if False else T["kurbel"] - T["walze"] - 0.3)
    over += pop_text("DIE KURBEL", 540, 1640, 120, t, T["kurbel"] - 0.2, RED, glow=True)
    return w, (ROLL_X + 40, BY + 80, 1.9 - 0.2 * u), over


def shot_turn(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    k = 0.1 + 0.9 * ease(u)
    ang = -90 + 420 * ease(u)
    w, P = scene(t, k, ang, "scream", 1.6, glow=0.4 + 0.4 * math.sin(t * 10) ** 2, sh_glow=0.5 * k)
    hx, hy = head_w(P)
    cam = (540, BY + 40, 1.15)
    if t >= T["arme"] - 0.15:
        ha = to_world(P["hand"]); cam = (ha[0] + 160, ha[1] - 20, 1.7)
    if t >= T["beine"] - 0.15:
        an = to_world(P["ankle"]); cam = (an[0] - 140, an[1] - 20, 1.7)
    if t >= T["muskel"] - 0.2:
        cam = (hx + 60, hy + 10, 2.0)
    over = pop_text("ER DREHT!", 540, 1640, 140, t, T["dreht"] - 0.1, RED, glow=True, dur=T["arme"] - T["dreht"] - 0.1)
    over += pop_text("JEDER MUSKEL BRENNT", 540, 1640, 92, t, T["muskel"] - 0.15, RED, glow=True)
    over += bar("ZUG", 240, 1760, 600, k, RED)
    sh = 8 * math.sin(t * 45)
    return w, (cam[0] + sh, cam[1], cam[2]), over


def shot_scribe(t, t0, t1):
    u = (t - t0) / (t1 - t0)
    w, P = scene(t, 0.9, 330 + 5 * math.sin(t * 3), "pain", 0.6, scribe=True)
    over = pop_text("DER SCHREIBER", 540, 1640, 110, t, T["schreiber"] - 0.2, "#fff", glow=True, dur=T["wort"] - T["schreiber"] - 0.2)
    over += pop_text("„GESTANDEN“?", 540, 1640, 120, t, T["wort"] - 0.15, "#ffb21a", glow=True)
    return w, (1060, BY + 40, 1.15 + 0.1 * u), over


def shot_twist(t, t0, t1):
    w, P = scene(t, 0.9, 330, "pain", 0.3, light=0.6)
    w += '<rect x="-1500" y="-1500" width="4080" height="4000" fill="#000" opacity="0.72"></rect>'
    over = pop_text("DAS SCHLIMMSTE?", 540, 420, 110, t, T["schlimmste"] - 0.1, "#fff", glow=True, dur=T["gestanden"] - T["schlimmste"] - 0.2)
    over += pop_text("FAST ALLE GESTANDEN", 540, 560, 96, t, T["gestanden"] - 0.15, "#ffb21a", glow=True)
    if t >= T["unschuldig"] - 0.15:
        k = back_out(clamp((t - T["unschuldig"] + 0.15) / 0.25))
        over += '<g transform="translate(540 1080) rotate(-6) scale(%s)">%s</g>' % (f(k), txt("UNSCHULDIG", 0, 0, 150, "#7dff9a", "Anton", stroke=12))
        x2 = clamp((t - T["unschuldig"] - 0.5) / 0.3)
        if x2 > 0:
            over += '<line x1="%s" y1="1040" x2="%s" y2="1000" stroke="#ff2a3d" stroke-width="18" stroke-linecap="round"></line>' % (f(160), f(160 + 760 * x2))
            over += stamp_red("SCHULDIG", t, T["unschuldig"] + 0.8, 1300, 150, 640)
    return w, (540, BY + 40, 1.15), over


def shot_loop(t, t0, t1):
    loop_t = T["es_end"] + 0.25
    if t >= loop_t:
        return shot_hook(t - loop_t, 0, 1)
    u = clamp((t - t0) / (loop_t - t0))
    w, P = scene(t, 0.5, -90 + 30 * u, "fear", 0.6)
    hx, hy = head_w(P)
    over = pop_text("WER NICHT GESTAND…", 540, 1640, 100, t, T["gestand"] - 0.3, RED, glow=True)
    return w, (lerp(540, hx + 30, ease(u)), lerp(BY + 40, hy - 30, ease(u)), lerp(1.15, 2.3, ease(u))), over


SHOTS = [
    (0.0, shot_hook), (T["wie"] - 0.1, shot_question), (T["nuernberg"] - 0.1, shot_city), (T["sie_legen"] - 0.1, shot_tie),
    (T["am"] - 0.1, shot_roller), (T["er"] - 0.1, shot_turn), (T["neben"] - 0.1, shot_scribe), (T["und_das"] - 0.1, shot_twist),
    (T["denn"] - 0.1, shot_loop),
]
