"""Drawing toolkit for Dunkle Chronik videos (SVG strings)."""
import math

NEON = "#ff2a3d"
SKIN, SKIN_D = "#d6a985", "#b0805f"
SHIRT, SHIRT_D = "#cdbf9f", "#a8997a"
PANTS, PANTS_D = "#5a4030", "#45301f"
BLACK, BLACK_D = "#120c0c", "#0a0606"
WOOD, WOOD_D = "#4a2c18", "#2a170c"
BONE = "#E9DCC4"


def f(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")


def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_in(x):
    x = clamp(x)
    return x * x * x


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def back_out(x):
    x = clamp(x)
    c = 1.9
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def lerp(a, b, k):
    return a + (b - a) * k


def lerp_pt(p, q, k):
    return (lerp(p[0], q[0], k), lerp(p[1], q[1], k))


def lerp_pose(A, B, k):
    out = {}
    for key, v in A.items():
        w = B.get(key, v)
        out[key] = lerp_pt(v, w, k) if isinstance(v, tuple) else lerp(v, w, k)
    return out


def shift_pose(P, dx, dy):
    return {k: ((v[0] + dx, v[1] + dy) if isinstance(v, tuple) else v) for k, v in P.items()}


def _mix(hexc, k):
    c = [int(hexc[i:i + 2], 16) for i in (1, 3, 5)]
    if k >= 0:
        c = [int(v + (255 - v) * k) for v in c]
    else:
        c = [int(v * (1 + k)) for v in c]
    return "#%02x%02x%02x" % tuple(c)


GRAD_COLORS = set()


def g(color):
    GRAD_COLORS.add(color)
    return "url(#g%s)" % color[1:]


def grad_defs():
    out = []
    for c in sorted(GRAD_COLORS):
        out.append('<linearGradient id="g%s" x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" stop-color="%s"></stop>'
                   '<stop offset="0.45" stop-color="%s"></stop><stop offset="1" stop-color="%s"></stop></linearGradient>' % (c[1:], _mix(c, 0.22), c, _mix(c, -0.38)))
    return "".join(out)


def el(tag, a, inner=""):
    return "<%s %s>%s</%s>" % (tag, " ".join('%s="%s"' % kv for kv in a.items()), inner, tag)


def capsule(p1, p2, r1, r2, fill):
    (x1, y1), (x2, y2) = p1, p2
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    pts = [(x1 + nx * r1, y1 + ny * r1), (x2 + nx * r2, y2 + ny * r2),
           (x2 - nx * r2, y2 - ny * r2), (x1 - nx * r1, y1 - ny * r1)]
    d = "M" + " L".join(f(a) + " " + f(b) for a, b in pts) + " Z"
    return [("path", {"d": d, "fill": fill}),
            ("circle", {"cx": f(x1), "cy": f(y1), "r": f(r1), "fill": fill}),
            ("circle", {"cx": f(x2), "cy": f(y2), "r": f(r2), "fill": fill})]


def two_pass(shapes, w=7, color=NEON, glow="glow"):
    out = ['<g stroke="%s" stroke-width="%d" stroke-linejoin="round" filter="url(#%s)">' % (color, w, glow)]
    out += [el(t, a) for t, a in shapes]
    out.append("</g><g>")
    out += [el(t, a) for t, a in shapes]
    out.append("</g>")
    return "".join(out)


def face(cx, cy, rot, kind="pain", hair="#2b1a12", scale=1.0):
    g = ['<g transform="translate(%s %s) rotate(%s) scale(%s)">' % (f(cx), f(cy), f(rot), f(scale))]
    g.append('<ellipse cx="-33" cy="4" rx="6" ry="10" fill="#c29373" stroke="#8a5a40" stroke-width="1.5"></ellipse><ellipse cx="33" cy="4" rx="6" ry="10" fill="#c29373" stroke="#8a5a40" stroke-width="1.5"></ellipse>')
    g.append('<ellipse cx="0" cy="14" rx="26" ry="16" fill="#7a4a30" opacity="0.18"></ellipse>')
    if hair != "#d8d0c4":
        for i, (dx, dy) in enumerate([(-20, 18), (-14, 25), (-6, 29), (6, 29), (14, 25), (20, 18), (-24, 10), (24, 10), (-10, 22), (10, 22), (0, 31), (-17, 30), (17, 30)]):
            g.append('<circle cx="%d" cy="%d" r="0.9" fill="#3a2418" opacity="0.35"></circle>' % (dx, dy))
    g.append(el("path", {"d": "M-33 -4 Q -36 -40 0 -40 Q 36 -40 33 -4 Q 26 -24 0 -26 Q -26 -24 -33 -4 Z", "fill": hair}))
    ln = {"stroke": "#2b1a12", "stroke-linecap": "round", "stroke-linejoin": "round", "fill": "none"}
    if kind == "pain":
        g.append(el("path", dict(ln, d="M-20 -12 L-6 -6 M20 -12 L6 -6", **{"stroke-width": "4"})))
        g.append(el("path", dict(ln, d="M-18 -2 L-8 1 L-18 4 M18 -2 L8 1 L18 4", **{"stroke-width": "3.5"})))
        g.append(el("ellipse", {"cx": "0", "cy": "18", "rx": "9", "ry": "11", "fill": "#3a1010"}))
        g.append(el("path", {"d": "M-7 13 L7 13", "stroke": "#f2e8d8", "stroke-width": "3"}))
        g.append(el("path", {"d": "M-12 -22 Q 0 -26 12 -22 M-9 -17 Q 0 -20 9 -17", "stroke": "#8a5a40", "stroke-width": "1.5", "fill": "none"}))
        g.append('<path d="M26 -14 Q 30 -6 26 -2 Q 22 -6 26 -14 Z" fill="#cfe6ff" opacity="0.85"></path>')
    elif kind == "scream":
        g.append(el("path", dict(ln, d="M-21 -14 L-6 -8 M21 -14 L6 -8", **{"stroke-width": "4"})))
        g.append(el("circle", {"cx": "-11", "cy": "-1", "r": "5", "fill": "#fff"}))
        g.append(el("circle", {"cx": "11", "cy": "-1", "r": "5", "fill": "#fff"}))
        g.append(el("circle", {"cx": "-11", "cy": "-1", "r": "2", "fill": "#111"}))
        g.append(el("circle", {"cx": "11", "cy": "-1", "r": "2", "fill": "#111"}))
        g.append(el("ellipse", {"cx": "0", "cy": "20", "rx": "11", "ry": "14", "fill": "#3a1010"}))
        g.append('<path d="M-8 10 Q 0 8 8 10 L 8 13 L -8 13 Z" fill="#f2e8d8"></path><ellipse cx="0" cy="28" rx="6" ry="4" fill="#a03040"></ellipse>')
        g.append(el("path", {"d": "M-12 -22 Q 0 -27 12 -22 M-9 -17 Q 0 -21 9 -17", "stroke": "#8a5a40", "stroke-width": "1.5", "fill": "none"}))
        g.append(el("path", {"d": "M-16 10 Q -14 18 -10 24 M16 10 Q 14 18 10 24", "stroke": "#8a5a40", "stroke-width": "1.5", "fill": "none"}))
        g.append('<path d="M-27 -16 Q -31 -8 -27 -4 Q -23 -8 -27 -16 Z M28 -6 Q 32 2 28 6 Q 24 2 28 -6 Z" fill="#cfe6ff" opacity="0.85"></path>')
    elif kind == "fear":
        g.append(el("path", dict(ln, d="M-20 -8 L-6 -13 M20 -8 L6 -13", **{"stroke-width": "4"})))
        g.append(el("circle", {"cx": "-11", "cy": "0", "r": "6", "fill": "#fff"}))
        g.append(el("circle", {"cx": "11", "cy": "0", "r": "6", "fill": "#fff"}))
        g.append(el("circle", {"cx": "-11", "cy": "1", "r": "2.5", "fill": "#111"}))
        g.append(el("circle", {"cx": "11", "cy": "1", "r": "2.5", "fill": "#111"}))
        g.append(el("path", {"d": "M-8 20 Q 0 14 8 20", "stroke": "#3a1010", "stroke-width": "4", "fill": "none"}))
    elif kind == "tired":
        g.append(el("path", dict(ln, d="M-19 0 Q -11 5 -3 0 M19 0 Q 11 5 3 0", **{"stroke-width": "4"})))
        g.append(el("path", {"d": "M-19 6 Q -11 11 -3 6 M19 6 Q 11 11 3 6", "stroke": "#7a5a8a", "stroke-width": "3", "fill": "none"}))
        g.append(el("path", {"d": "M-8 20 L8 20", "stroke": "#3a1010", "stroke-width": "4", "stroke-linecap": "round"}))
    elif kind == "stern":
        g.append(el("path", dict(ln, d="M-21 -9 L-5 -5 M21 -9 L5 -5", **{"stroke-width": "5"})))
        g.append(el("circle", {"cx": "-11", "cy": "1", "r": "3.5", "fill": "#2b1a12"}))
        g.append(el("circle", {"cx": "11", "cy": "1", "r": "3.5", "fill": "#2b1a12"}))
        g.append(el("path", {"d": "M-9 20 L9 20", "stroke": "#3a1010", "stroke-width": "4", "stroke-linecap": "round"}))
    g.append(el("path", {"d": "M0 -2 L-4 9 L3 9", "stroke": "#8a5a40", "stroke-width": "2.5", "fill": "none", "stroke-linejoin": "round"}))
    g.append("</g>")
    return "".join(g)


PALETTES = {
    "victim": (SKIN, SKIN_D, SHIRT, SHIRT_D, PANTS, PANTS_D),
    "exec": (BLACK, BLACK_D, BLACK, BLACK_D, BLACK, BLACK_D),
    "crowd": (SKIN, SKIN_D, "#4a1a16", "#361210", "#2a1a12", "#20140e"),
    "judge": (SKIN, SKIN_D, "#1a1416", "#120e10", "#1a1416", "#120e10"),
    "scribe": (SKIN, SKIN_D, "#3a2a1c", "#2a1e14", "#3a2a1c", "#2a1e14"),
    "modern": ("#c79c80", "#a37a60", "#3d5a78", "#2e4560", "#2a2f3a", "#20242c"),
}


def person(P, kind="victim", face_rot=0, expr="pain", neon=True, color=NEON):
    sk, skd, sh, shd, pa, pad = PALETTES[kind]
    ex = kind == "exec"
    s = []
    s += capsule(P["hip"], P["knee2"], 21, 17, pad) + capsule(P["knee2"], P["ankle2"], 16, 11, pad)
    s.append(("ellipse", {"cx": f(P["ankle2"][0] + P.get("foot", 14)), "cy": f(P["ankle2"][1] + 6), "rx": "20", "ry": "9", "fill": BLACK_D if ex else skd}))
    s += capsule(P["shoulder"], P["elbow2"], 15, 12, shd) + capsule(P["elbow2"], P["hand2"], 11, 9, skd if not ex else BLACK_D)
    s.append(("circle", {"cx": f(P["hand2"][0]), "cy": f(P["hand2"][1]), "r": "11", "fill": skd if not ex else BLACK_D}))
    s += capsule(P["neck"], P["hip"], 38 if ex else 34, 32, g(sh))
    if kind == "judge":  # long robe
        nx, ny = P["neck"]; hx, hy = P["hip"]
        s.append(("path", {"d": "M%s %s L%s %s L%s %s L%s %s Z" % (f(nx - 36), f(ny + 10), f(nx + 36), f(ny + 10), f(hx + 70), f(hy + 190), f(hx - 70), f(hy + 190)), "fill": sh}))
    s += capsule(P["head"], P["neck"], 11, 12, sk)
    s += capsule(P["hip"], P["knee"], 21, 17, g(pa)) + capsule(P["knee"], P["ankle"], 16, 11, g(pa))
    s.append(("ellipse", {"cx": f(P["ankle"][0] + P.get("foot", 14)), "cy": f(P["ankle"][1] + 6), "rx": "20", "ry": "9", "fill": BLACK if ex else g(sk)}))
    s += capsule(P["shoulder"], P["elbow"], 15, 12, g(sh)) + capsule(P["elbow"], P["hand"], 11, 9, g(sk))
    s.append(("circle", {"cx": f(P["hand"][0]), "cy": f(P["hand"][1]), "r": "11", "fill": g(sk)}))
    hx, hy = P["head"]
    if ex:
        s.append(("path", {"d": "M%s %s L%s %s Q %s %s %s %s Z" % (f(hx), f(hy - 80), f(hx + 38), f(hy + 30), f(hx), f(hy + 44), f(hx - 38), f(hy + 30)), "fill": BLACK}))
    else:
        s.append(("circle", {"cx": f(hx), "cy": f(hy), "r": "34", "fill": g(sk)}))
    out = two_pass(s, color=color) if neon else "".join(el(t, a) for t, a in s)
    out += details(P, kind)
    if ex:
        out += el("path", {"d": "M%s %s l 12 -3 M%s %s l -12 -3" % (f(hx - 18), f(hy + 4), f(hx + 18), f(hy + 4)), "stroke": NEON, "stroke-width": "6", "stroke-linecap": "round", "filter": "url(#glow)"})
        nx, ny = P["neck"]; px, py = P["hip"]
        out += el("path", {"d": "M%s %s L%s %s L%s %s L%s %s Z" % (f(nx - 22), f(ny + 30), f(nx + 22), f(ny + 30), f(px + 30), f(py + 70), f(px - 30), f(py + 70)), "fill": "#3b2418", "stroke": "#1a0e08", "stroke-width": "3"})
    elif kind == "crowd":
        out += el("circle", {"cx": f(hx), "cy": f(hy - 1), "r": "35", "fill": "#2b1a12"})
    elif kind == "judge":
        nx, ny = P["neck"]
        out += el("path", {"d": "M%s %s L%s %s L%s %s Z" % (f(nx - 26), f(ny + 4), f(nx + 26), f(ny + 4), f(nx), f(ny + 34)), "fill": "#f2ece0"})
        out += face(hx, hy, face_rot, expr, hair="#d8d0c4")
        out += el("path", {"d": "M%s %s Q %s %s %s %s Z" % (f(hx - 36), f(hy - 18), f(hx), f(hy - 66), f(hx + 36), f(hy - 18)), "fill": "#7a0d16"})
    else:
        out += face(hx, hy, face_rot, expr)
    return out


def _unit(p, q):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy) or 1
    return dx / L, dy / L


def details(P, kind):
    """fingers, clothing folds, belt, sleeve cuffs, shoes."""
    out = []
    finger = {"exec": "#1a1212"}.get(kind, SKIN_D)
    for hk, ek in (("hand", "elbow"), ("hand2", "elbow2")):
        h, e = P[hk], P[ek]
        ux, uy = _unit(e, h)
        for a in (-0.45, -0.15, 0.15, 0.45):
            ca, sa = math.cos(a), math.sin(a)
            dx, dy = ux * ca - uy * sa, ux * sa + uy * ca
            out.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="5" stroke-linecap="round"></line>' % (
                f(h[0] + dx * 6), f(h[1] + dy * 6), f(h[0] + dx * 19), f(h[1] + dy * 19), finger))
    n, hp_ = P["neck"], P["hip"]
    ux, uy = _unit(n, hp_)
    px, py = -uy, ux
    if kind in ("victim", "crowd", "modern"):
        # folds
        for k, off in ((0.35, -12), (0.55, 10), (0.7, -6)):
            cx, cy = n[0] + (hp_[0] - n[0]) * k, n[1] + (hp_[1] - n[1]) * k
            out.append('<path d="M%s %s Q %s %s %s %s" stroke="#00000040" stroke-width="2.5" fill="none"></path>' % (
                f(cx + px * (off - 14)), f(cy + py * (off - 14)), f(cx + ux * 10 + px * off), f(cy + uy * 10 + py * off), f(cx + px * (off + 14)), f(cy + py * (off + 14))))
    if kind == "victim":
        bx, by = n[0] + (hp_[0] - n[0]) * 0.88, n[1] + (hp_[1] - n[1]) * 0.88
        out.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#8a6a3a" stroke-width="7"></line>' % (
            f(bx + px * 33), f(by + py * 33), f(bx - px * 33), f(by - py * 33)))
        # torn shirt hem
        hx2, hy2 = n[0] + (hp_[0] - n[0]) * 1.08, n[1] + (hp_[1] - n[1]) * 1.08
        pts = []
        for i in range(7):
            k = -1 + i / 3
            j = 7 if i % 2 else -3
            pts.append("%s %s" % (f(hx2 + px * 32 * k + ux * j), f(hy2 + py * 32 * k + uy * j)))
        out.append('<polyline points="%s" fill="none" stroke="#8a7a5a" stroke-width="2.5"></polyline>' % " ".join(pts))
        for ek, sk_ in (("elbow", "shoulder"), ("elbow2", "shoulder")):
            e, s_ = P[ek], P[sk_]
            ex_, ey_ = _unit(s_, e)
            out.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#8a7a5a" stroke-width="3"></line>' % (
                f(e[0] - ey_ * 13), f(e[1] + ex_ * 13), f(e[0] + ey_ * 13), f(e[1] - ex_ * 13)))
    if kind == "exec":
        bx, by = n[0] + (hp_[0] - n[0]) * 0.8, n[1] + (hp_[1] - n[1]) * 0.8
        out.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#5a3a20" stroke-width="9"></line><rect x="%s" y="%s" width="14" height="12" fill="#8a8070"></rect>' % (
            f(bx + px * 40), f(by + py * 40), f(bx - px * 40), f(by - py * 40), f(bx - 7), f(by - 6)))
    return "".join(out)


def bruise(x, y, r=26):
    return ('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#4a0f2a" opacity="0.55" filter="url(#soft)"></ellipse>'
            '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#7a1a2a" opacity="0.5" filter="url(#soft)"></ellipse>') % (
        f(x), f(y), f(r), f(r * 0.55), f(x + 3), f(y - 2), f(r * 0.5), f(r * 0.3))


def fog(t, y=650, w=1600):
    s = ""
    for i, (sp, dy, a) in enumerate(((14, 0, 0.07), (-9, 40, 0.06), (6, -60, 0.05))):
        x = ((t * sp * 10 + i * 500) % 2000) - 700
        s += '<ellipse cx="%s" cy="%s" rx="%s" ry="60" fill="#ffd8d8" opacity="%s" filter="url(#fogf)"></ellipse>' % (f(x), f(y + dy), f(w / 2), f(a))
    return s


def embers(x, y, t, n=10):
    s = ""
    for i in range(n):
        ph = (t * 0.6 + i / n) % 1.0
        ex = x + 25 * math.sin(i * 2.3 + t * 2) * ph + (i - n / 2) * 2
        ey = y - 60 - ph * 260
        s += '<circle cx="%s" cy="%s" r="%s" fill="#ffb347" opacity="%s"></circle>' % (f(ex), f(ey), f(2.5 * (1 - ph) + 1), f(0.9 * (1 - ph)))
    return s


def grass(y0, x0=-300, x1=1400, seed=3):
    import random
    rnd = random.Random(seed)
    s = []
    x = x0
    while x < x1:
        h = rnd.randint(10, 26)
        s.append("M%d %d l %d %d M%d %d l %d %d" % (x, y0, rnd.randint(-6, 6), -h, x + 4, y0, rnd.randint(-8, 8), -h + 6))
        if rnd.random() < 0.12:
            s.append("M%d %d a 9 6 0 1 1 18 0" % (x + 6, y0 + 4))
        x += rnd.randint(14, 34)
    return '<path d="%s" stroke="#2a1410" stroke-width="3" fill="#120808" stroke-linecap="round"></path>' % " ".join(s)


# ---------- scenery ----------
def neon_path(d, w=4, extra="", color=NEON):
    return '<path d="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linecap="round" stroke-linejoin="round" filter="url(#glow)" %s></path>' % (d, color, w, extra)


def moon(x, y, r=56):
    return ('<circle cx="%s" cy="%s" r="%s" fill="#efe4d0" opacity="0.12"></circle><circle cx="%s" cy="%s" r="%s" fill="#efe4d0" opacity="0.92"></circle>'
            % (f(x), f(y), f(r * 2), f(x), f(y), f(r)))


def tree(x, y, s=1.0):
    d = ("M{a} {y} L{b} {c} L{d} {e} M{b} {c} L{f} {g} M{b} {h} L{i} {j}").format(
        a=x, y=y, b=x, c=f(y - 260 * s), d=f(x - 90 * s), e=f(y - 380 * s), f=f(x + 70 * s), g=f(y - 400 * s), h=f(y - 160 * s), i=f(x + 100 * s), j=f(y - 230 * s))
    return ('<path d="%s" stroke="#0a0505" stroke-width="%s" stroke-linecap="round" fill="none"></path>' % (d, f(22 * s))) + neon_path(d, 3, 'opacity="0.55"')


def torch(x, y, t=0.0):
    k = 1 + 0.12 * math.sin(t * 23) + 0.06 * math.sin(t * 37)
    return ('<rect x="%s" y="%s" width="12" height="120" fill="#2A140C"></rect>'
            '<g transform="translate(%s %s) scale(1 %s)"><path d="M0 -70 Q -26 -30 -14 0 L14 0 Q 26 -30 0 -70 Z" fill="#ff7a1a"></path>'
            '<path d="M0 -40 Q -10 -15 -6 0 L6 0 Z" fill="#ffd27a"></path></g>'
            '<circle cx="%s" cy="%s" r="90" fill="#ff7a1a" opacity="0.08"></circle>') % (f(x - 6), f(y), f(x), f(y), f(k), f(x), f(y - 30))


def wheel(cx, cy, r, rot=0.0, spokes=8, neon=True, iron=True, sq=1.0):
    s = ['<g transform="translate(%s %s) scale(1 %s) rotate(%s)">' % (f(cx), f(cy), f(sq), f(rot))]
    if neon:
        s.append('<circle r="%s" fill="none" stroke="%s" stroke-width="5" filter="url(#glow)"></circle>' % (f(r + 13), NEON))
    s.append('<circle r="%s" fill="none" stroke="#3a2214" stroke-width="24"></circle>' % f(r))
    if iron:
        s.append('<circle r="%s" fill="none" stroke="#6b6362" stroke-width="7"></circle>' % f(r + 12))
    for i in range(spokes):
        a = math.pi * 2 * i / spokes
        s.append('<line x1="0" y1="0" x2="%s" y2="%s" stroke="#3a2214" stroke-width="11"></line>' % (f(r * math.cos(a)), f(r * math.sin(a))))
    s.append('<circle r="%s" fill="#3a2214" stroke="#1a0e08" stroke-width="4"></circle><circle r="%s" fill="#6b6362"></circle>' % (f(r / 5), f(r / 12)))
    s.append("</g>")
    return "".join(s)


def ground(y):
    d = "M-400 %d Q 300 %d 540 %d T 1480 %d" % (y, y - 20, y, y + 6)
    return ('<path d="M-400 %d Q 300 %d 540 %d T 1480 %d L 1480 2000 L -400 2000 Z" fill="#070404"></path>' % (y, y - 20, y, y + 6)) + neon_path(d, 3)


def houses(y=560):
    s = []
    for x, w, h in [(-200, 220, 240), (40, 230, 260), (240, 200, 300), (720, 210, 280), (880, 180, 240), (1080, 220, 270)]:
        top = y - h
        d = "M%d %d L%d %d L%d %d L%d %d L%d %d Z" % (x, y, x, top + 70, x + w // 2, top, x + w, top + 70, x + w, y)
        s.append('<path d="%s" fill="#140807"></path>' % d)
        s.append(neon_path(d, 3, 'opacity="0.6"'))
        s.append('<path d="M%d %d L%d %d M%d %d L%d %d M%d %d L%d %d" stroke="#2a120c" stroke-width="6"></path>' % (
            x + w // 3, top + 60, x + w // 3, y, x + 2 * w // 3, top + 60, x + 2 * w // 3, y, x, top + 150, x + w, top + 150))
        s.append('<rect x="%d" y="%d" width="26" height="34" fill="#ffb347" opacity="0.8"></rect>' % (x + w // 2 - 13, top + 90))
    # church spire
    s.append('<path d="M500 %d L500 %d L540 %d L580 %d L580 %d Z" fill="#140807"></path>' % (y, y - 330, y - 470, y - 330, y))
    s.append(neon_path("M500 %d L500 %d L540 %d L580 %d L580 %d" % (y, y - 330, y - 470, y - 330, y), 3, 'opacity="0.7"'))
    s.append('<path d="M540 %d L540 %d M528 %d L552 %d" stroke="%s" stroke-width="4" filter="url(#glow)"></path>' % (y - 470, y - 520, y - 505, y - 505, NEON))
    return "".join(s)


def crow(x, y, s=1.0, flap=0.0):
    w = 30 * s
    up = -14 * s * math.sin(flap)
    return ('<path d="M%s %s Q %s %s %s %s Q %s %s %s %s Q %s %s %s %s Q %s %s %s %s Z" fill="#050303" stroke="%s" stroke-width="2"></path>' % (
        f(x - w), f(y + up), f(x - w / 2), f(y - 6 * s + up / 2), f(x), f(y),
        f(x + w / 2), f(y - 6 * s + up / 2), f(x + w), f(y + up),
        f(x + w / 2), f(y + 4 * s), f(x), f(y + 8 * s), f(x - w / 2), f(y + 4 * s), f(x - w), f(y + up), NEON))


def bolt(x, y, s=1.0):
    return neon_path("M%s %s l %s %s l %s %s l %s %s" % (f(x), f(y), f(10 * s), f(-22 * s), f(8 * s), f(12 * s), f(10 * s), f(-22 * s)), 5)


def impact_star(x, y, k, r=60):
    """k in 0..1 (life of the effect)"""
    if k <= 0 or k >= 1:
        return ""
    rr = r * (0.6 + 0.8 * ease_out(k))
    op = 1 - k
    s = ['<g opacity="%s">' % f(op)]
    s.append('<circle cx="%s" cy="%s" r="%s" fill="#fff4e0" opacity="0.55"></circle>' % (f(x), f(y), f(rr * 0.5)))
    for i in range(9):
        a = i * 2 * math.pi / 9 + 0.3
        s.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="7" stroke-linecap="round" filter="url(#glow)"></line>' % (
            f(x + math.cos(a) * rr * 0.55), f(y + math.sin(a) * rr * 0.55), f(x + math.cos(a) * rr * 1.2), f(y + math.sin(a) * rr * 1.2), NEON))
    s.append("</g>")
    return "".join(s)


def crack(x, y, s=1.0, rot=0):
    return bruise(x, y, 30 * s) + '<g transform="translate(%s %s) rotate(%s) scale(%s)">%s</g>' % (
        f(x), f(y), f(rot), f(s), neon_path("M-22 -18 L-6 -4 L-14 6 L4 20 M-6 -4 L10 -14", 5, color="#ff4a5a"))
