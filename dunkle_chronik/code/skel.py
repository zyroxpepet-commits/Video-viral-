
# ================= skeleton neon style (format "Wie fühlt es sich an") =================
RED = "#ff2a3d"
WOOD = "#e08a3a"
STONE = "#9a8a80"


def _seg(p, q):
    return 'M%s %s L%s %s' % (f(p[0]), f(p[1]), f(q[0]), f(q[1]))


def skel(P, kind="victim", expr="fear", face=1, t=0.0, op=1.0, veil=False, robe=False, glow=1.0):
    """white skeleton inside black tube body with thick red neon rim. Head is always front-facing (readable)."""
    far = [(P["shoulder"], P["elbow2"]), (P["elbow2"], P["hand2"]), (P["hip"], P["knee2"]), (P["knee2"], P["ankle2"])]
    near = [(P["shoulder"], P["elbow"]), (P["elbow"], P["hand"]), (P["hip"], P["knee"]), (P["knee"], P["ankle"])]
    o = ['<g opacity="%s">' % f(op)]

    def tubes(segs, alpha):
        d = " ".join(_seg(p, q) for p, q in segs)
        s = ''
        if glow > 0:
            s += '<path d="%s" stroke="%s" stroke-width="40" stroke-linecap="round" fill="none" opacity="%s" filter="url(#glow)"></path>' % (d, RED, f(0.55 * alpha * glow))
        s += '<path d="%s" stroke="#fff" stroke-width="27" stroke-linecap="round" fill="none" opacity="%s"></path>' % (d, f(alpha))
        s += '<path d="%s" stroke="#050505" stroke-width="21" stroke-linecap="round" fill="none"></path>' % d
        s += '<path d="%s" stroke="#fff" stroke-width="4" stroke-linecap="round" fill="none" opacity="%s"></path>' % (d, f(0.95 * alpha))
        for p, q in segs:
            for pt in (p, q):
                s += '<circle cx="%s" cy="%s" r="6.5" fill="#050505" stroke="#fff" stroke-width="3" opacity="%s"></circle>' % (f(pt[0]), f(pt[1]), f(alpha))
        # hands / feet
        return s

    o.append(tubes(far, 0.6))
    # torso
    n, h = P["neck"], P["hip"]
    d = _seg(n, h)
    if glow > 0:
        o.append('<path d="%s" stroke="%s" stroke-width="86" stroke-linecap="round" fill="none" opacity="%s" filter="url(#glow)"></path>' % (d, RED, f(0.55 * glow)))
    o.append('<path d="%s" stroke="#fff" stroke-width="66" stroke-linecap="round" fill="none"></path>' % d)
    o.append('<path d="%s" stroke="#050505" stroke-width="59" stroke-linecap="round" fill="none"></path>' % d)
    L = math.hypot(h[0] - n[0], h[1] - n[1]); ux, uy = (h[0] - n[0]) / L, (h[1] - n[1]) / L; px, py = -uy, ux
    for i in range(11):   # spine chain
        k = 0.05 + i * 0.09
        o.append('<circle cx="%s" cy="%s" r="5" fill="#050505" stroke="#fff" stroke-width="2.5"></circle>' % (f(n[0] + ux * L * k), f(n[1] + uy * L * k)))
    for i in range(6):    # ribs
        k = 0.12 + i * 0.075
        cx, cy = n[0] + ux * L * k, n[1] + uy * L * k
        for s_ in (-1, 1):
            o.append('<path d="M %s %s Q %s %s %s %s" stroke="#fff" stroke-width="3" fill="none" opacity="0.9"></path>' % (
                f(cx), f(cy), f(cx + px * 22 * s_ - ux * 4), f(cy + py * 22 * s_ - uy * 4), f(cx + px * 24 * s_ + ux * 10), f(cy + py * 24 * s_ + uy * 10)))
    o.append('<ellipse cx="%s" cy="%s" rx="22" ry="12" fill="none" stroke="#fff" stroke-width="3" transform="rotate(%s %s %s)"></ellipse>' % (
        f(h[0] - ux * 8), f(h[1] - uy * 8), f(math.degrees(math.atan2(py, px))), f(h[0] - ux * 8), f(h[1] - uy * 8)))  # pelvis
    if robe:
        sh = P["shoulder"]
        o.append('<path d="M %s %s L %s %s L %s %s L %s %s Z" fill="#f2e6e6" opacity="0.12" stroke="#fff" stroke-width="3" stroke-dasharray="none"></path>' % (
            f(sh[0] - 36), f(sh[1]), f(sh[0] + 36), f(sh[1]), f(h[0] + 58 + (P["knee"][0] - h[0]) * 0.5), f(P["knee"][1] + 40),
            f(h[0] - 58 + (P["knee"][0] - h[0]) * 0.5), f(P["knee"][1] + 40)))
    o.append(tubes(near, 1.0))
    # neck
    o.append('<path d="%s" stroke="#fff" stroke-width="20" stroke-linecap="round"></path><path d="%s" stroke="#050505" stroke-width="14" stroke-linecap="round"></path>' % (
        _seg(P["head"], n), _seg(P["head"], n)))
    o.append(skull(P["head"][0], P["head"][1], expr, kind, face, t, glow, veil))
    o.append('</g>')
    return "".join(o)


def skull(x, y, expr="fear", kind="victim", face=1, t=0.0, glow=1.0, veil=False, s=1.0):
    o = ['<g transform="translate(%s %s) scale(%s)">' % (f(x), f(y), f(s))]
    if kind == "exec":
        o.append('<path d="M -50 34 L 50 34 L %s -120 Z" fill="%s" opacity="%s" filter="url(#glow)"></path>' % (f(12 * face), RED, f(0.6 * glow)))
        o.append('<path d="M -50 34 L 50 34 L %s -120 Z" fill="#050505" stroke="#fff" stroke-width="3"></path>' % f(12 * face))
        o.append('<ellipse cx="%s" cy="-4" rx="7" ry="4" fill="#fff"></ellipse>' % f(18 * face))
        o.append('</g>')
        return "".join(o)
    if glow > 0:
        o.append('<circle r="50" fill="%s" opacity="%s" filter="url(#glow)"></circle>' % (RED, f(0.6 * glow)))
    if veil:
        o.append('<path d="M -54 -10 Q -56 -62 0 -66 Q 56 -62 54 -10 L 62 70 L -62 70 Z" fill="#f2e6e6" opacity="0.18" stroke="#fff" stroke-width="3"></path>')
    o.append('<circle r="42" fill="#050505" stroke="#fff" stroke-width="4"></circle>')
    o.append('<path d="M -28 -26 Q 0 -40 28 -26" stroke="#fff" stroke-width="2.5" fill="none" opacity="0.6"></path>')
    if kind in ("priest", "judge"):
        o.append('<path d="M -44 -6 Q -40 -50 0 -52 Q 40 -50 44 -6 Q 30 -30 0 -32 Q -30 -30 -44 -6 Z" fill="#e8e0d8" opacity="0.85"></path>')
    # eyes
    blink = 1.0
    ey = {"scream": 9, "fear": 8, "pain": 4, "stern": 5, "calm": 6, "tired": 3}.get(expr, 7)
    for sx in (-15, 15):
        o.append('<ellipse cx="%s" cy="-6" rx="11" ry="%s" fill="%s" stroke="#fff" stroke-width="2.5"></ellipse>' % (sx, f(ey * blink), RED))
        o.append('<circle cx="%s" cy="-6" r="2.6" fill="#fff"></circle>' % (sx + (1 if expr != "fear" else 0)))
    if expr in ("pain", "scream"):
        o.append('<path d="M -26 -22 L -6 -16 M 26 -22 L 6 -16" stroke="#fff" stroke-width="3"></path>')
    o.append('<path d="M -3 6 L 0 12 L 3 6" stroke="#fff" stroke-width="2" fill="none"></path>')
    # mouth with teeth
    mh = {"scream": 22, "fear": 10, "pain": 9, "stern": 5, "calm": 5, "tired": 6}.get(expr, 8)
    if expr == "scream":
        mh += 3 * math.sin(t * 30)
    o.append('<rect x="-16" y="17" width="32" height="%s" rx="4" fill="#050505" stroke="#fff" stroke-width="2.5"></rect>' % f(mh))
    for i in range(1, 6):
        xx = -16 + i * 32 / 6
        o.append('<line x1="%s" y1="17" x2="%s" y2="%s" stroke="#fff" stroke-width="1.8"></line>' % (f(xx), f(xx), f(17 + min(6, mh / 2))))
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#fff" stroke-width="1.8"></line>' % (f(xx), f(17 + mh), f(xx), f(17 + mh - min(6, mh / 2))))
    o.append('</g>')
    return "".join(o)


def pose(**kw):
    return kw


def P_stand(x, y, face=1):
    return stand(x, y, face)


def P_arms_up(x, y, face=1, k=0.0, wob=0.0):
    """standing, both hands pressed above the head (against the ceiling)"""
    P = stand(x, y, face)
    sx, sy = P["shoulder"]
    P["elbow"] = (sx + 50 * face, sy - 70 + wob); P["hand"] = (sx + 30 * face, sy - 150 + wob)
    P["elbow2"] = (sx - 40 * face, sy - 66 - wob); P["hand2"] = (sx - 20 * face, sy - 148 - wob)
    return P


def P_hammer(x, y, face=1, t=0.0, rate=7.0):
    """facing a wall, fists hammering"""
    P = stand(x, y, face)
    sx, sy = P["shoulder"]
    a = math.sin(t * rate); b = math.sin(t * rate + math.pi)
    P["elbow"] = (sx + 50 * face, sy + 20); P["hand"] = (sx + (95 + 15 * a) * face, sy - 40 - 30 * a)
    P["elbow2"] = (sx + 40 * face, sy + 26); P["hand2"] = (sx + (88 + 15 * b) * face, sy - 30 - 30 * b)
    P["head"] = (P["head"][0] + 10 * face, P["head"][1] + 4)
    return P


def P_sit(x, y, face=1):
    """sitting on a bed edge at height y (hip on y)"""
    return {"hip": (x, y), "neck": (x + 6 * face, y - 170), "shoulder": (x + 6 * face, y - 152), "head": (x + 12 * face, y - 230),
            "knee": (x + 90 * face, y + 6), "ankle": (x + 96 * face, y + 100), "knee2": (x + 80 * face, y + 10), "ankle2": (x + 70 * face, y + 102),
            "elbow": (x + 40 * face, y - 80), "hand": (x + 90 * face, y - 20), "elbow2": (x + 26 * face, y - 84), "hand2": (x + 70 * face, y - 10)}


def P_curl(x, y, face=1, br=0.0):
    """sitting on the floor, knees up, arms around knees (exhausted)"""
    return {"hip": (x, y - 20), "neck": (x + 30 * face, y - 180 + br), "shoulder": (x + 28 * face, y - 160 + br), "head": (x + 50 * face, y - 236 + br),
            "knee": (x + 100 * face, y - 110), "ankle": (x + 130 * face, y - 10), "knee2": (x + 90 * face, y - 100), "ankle2": (x + 120 * face, y - 12),
            "elbow": (x + 70 * face, y - 90), "hand": (x + 105 * face, y - 120), "elbow2": (x + 60 * face, y - 84), "hand2": (x + 96 * face, y - 112)}


def P_walk(x, y, face=1, t=0.0, sp=6.0):
    P = stand(x, y, face)
    a = math.sin(t * sp)
    P["knee"] = (x + 20 * a * face + 6 * face, y - 105); P["ankle"] = (x + 40 * a * face, y - 10)
    P["knee2"] = (x - 20 * a * face, y - 105); P["ankle2"] = (x - 40 * a * face, y - 10)
    P["hand"] = (x - 30 * a * face + 20 * face, y - 205); P["hand2"] = (x + 30 * a * face, y - 205)
    return P


def P_point(x, y, face=1):
    P = stand(x, y, face)
    sx, sy = P["shoulder"]
    P["elbow"] = (sx + 70 * face, sy + 10); P["hand"] = (sx + 150 * face, sy - 10)
    return P


def P_dig(x, y, face=1, t=0.0):
    P = stand(x, y, face)
    a = (math.sin(t * 4) + 1) / 2
    P["neck"] = (x + 30 * face, y - 350); P["shoulder"] = (x + 30 * face, y - 334); P["head"] = (x + 52 * face, y - 404)
    P["hand"] = (x + lerp(60, 120, a) * face, y - lerp(170, 110, a)); P["elbow"] = (x + 60 * face, y - 250)
    P["hand2"] = (x + lerp(10, 60, a) * face, y - lerp(250, 190, a)); P["elbow2"] = (x + 30 * face, y - 280)
    return P, P["hand"], P["hand2"]


def shovel(h1, h2, t):
    dx, dy = h1[0] - h2[0], h1[1] - h2[1]
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    tip = (h1[0] + ux * 120, h1[1] + uy * 120)
    st = (h2[0] - ux * 40, h2[1] - uy * 40)
    return ('<path d="%s" stroke="%s" stroke-width="9" stroke-linecap="round"></path>'
            '<path d="M %s %s l %s %s l %s %s l %s %s Z" fill="#c0c0c8" stroke="#fff" stroke-width="2"></path>') % (
        _seg(st, tip), WOOD, f(tip[0] - uy * 22), f(tip[1] + ux * 22), f(ux * 50 + uy * 4), f(uy * 50 - ux * 4), f(-uy * 44 - ux * 4), f(ux * 44 - uy * 4), f(-ux * 46), f(-uy * 46))
