"""Detailed x-ray neon characters + scenery for Dunkle Chronik (style v3).
Own designs: profile heads with visible skull, living eyes, bone hands, layered neon."""
import math
from lib import f, el, capsule, _unit, lerp, clamp, ease

NE = "#ff2d55"       # neon rim
NE_CORE = "#ffc4cf"  # hot core line
BONE = "#eee3e3"
BONE_D = "#b8a8aa"
_uid = [0]


def uid(p="c"):
    _uid[0] += 1
    return "%s%d" % (p, _uid[0])


XR_DEFS = (
    '<filter id="xIn" x="-5%" y="-5%" width="110%" height="110%"><feMorphology in="SourceAlpha" operator="erode" radius="1.5" result="e"></feMorphology><feGaussianBlur in="e" stdDeviation="2.5" result="eb"></feGaussianBlur><feComposite in="SourceAlpha" in2="eb" operator="out" result="ring"></feComposite><feFlood flood-color="#ff2d55" flood-opacity="0.6"></feFlood><feComposite in2="ring" operator="in" result="gl"></feComposite><feMerge><feMergeNode in="SourceGraphic"></feMergeNode><feMergeNode in="gl"></feMergeNode></feMerge></filter>'
    '<linearGradient id="xCloth" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0" stop-color="#2c1a33"></stop><stop offset="1" stop-color="#110b17"></stop></linearGradient>'
    '<linearGradient id="xClothB" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0" stop-color="#1d2238"></stop><stop offset="1" stop-color="#0c0e18"></stop></linearGradient>'
    '<linearGradient id="xDark" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0" stop-color="#17131c"></stop><stop offset="1" stop-color="#08070b"></stop></linearGradient>'
    '<radialGradient id="xSkin" cx="40%" cy="35%" r="75%"><stop offset="0" stop-color="#7a4e5a" stop-opacity="0.8"></stop><stop offset="1" stop-color="#2a141c" stop-opacity="0.92"></stop></radialGradient>'
    '<radialGradient id="xSkull" cx="40%" cy="30%" r="80%"><stop offset="0" stop-color="#f6eeee"></stop><stop offset="0.7" stop-color="#cdbfc2"></stop><stop offset="1" stop-color="#8f7d82"></stop></radialGradient>'
    '<linearGradient id="xWood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a5232"></stop><stop offset="0.5" stop-color="#5a3a22"></stop><stop offset="1" stop-color="#3a2414"></stop></linearGradient>'
    '<linearGradient id="xStone" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a3440"></stop><stop offset="0.45" stop-color="#5a5260"></stop><stop offset="1" stop-color="#2a2530"></stop></linearGradient>'
    '<linearGradient id="xIron" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a9aa6"></stop><stop offset="0.5" stop-color="#54545e"></stop><stop offset="1" stop-color="#2a2a30"></stop></linearGradient>'
    '<radialGradient id="xLamp" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffb060" stop-opacity="0.55"></stop><stop offset="1" stop-color="#ff5020" stop-opacity="0"></stop></radialGradient>'
    '<linearGradient id="xSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050309"></stop><stop offset="0.6" stop-color="#1a0610"></stop><stop offset="1" stop-color="#3a0a14"></stop></linearGradient>'
    '<filter id="xBlur6" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="6"></feGaussianBlur></filter>'
    '<filter id="xBlur14" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"></feGaussianBlur></filter>'
    '<filter id="xBlur3" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3"></feGaussianBlur></filter>'
)


def neon_shapes(shapes, rim=NE, core=NE_CORE, wide=26, mid=11, cw=4, inner=True, glow_op=0.55):
    """shapes: list of (tag, attrs). Layered neon outline with inner glow, fills on top."""
    o = ['<g stroke="%s" stroke-width="%d" stroke-linejoin="round" filter="url(#xBlur14)" opacity="%s">' % (rim, wide, f(glow_op))]
    o += [el(t, dict(a, fill="none")) for t, a in shapes]
    nf = lambda a: dict(a, fill="none") if a.get("fill") == "url(#xSkin)" else a
    o.append('</g><g stroke="%s" stroke-width="%d" stroke-linejoin="round" filter="url(#xBlur3)">' % (rim, mid))
    o += [el(t, nf(a)) for t, a in shapes]
    o.append('</g><g stroke="%s" stroke-width="%s" stroke-linejoin="round">' % (core, f(cw)))
    o += [el(t, nf(a)) for t, a in shapes]
    o.append('</g><g filter="url(#xIn)">' if inner else "</g><g>")
    o += [el(t, a) for t, a in shapes]
    o.append("</g>")
    return "".join(o)


def limb(p, q, r1, r2, fill, bulge=0.0):
    """tapered limb as one smooth path with a slight muscle bulge."""
    (x1, y1), (x2, y2) = p, q
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    rm = (r1 + r2) / 2 + bulge
    d = "M%s %s Q %s %s %s %s A %s %s 0 0 1 %s %s Q %s %s %s %s A %s %s 0 0 1 %s %s Z" % (
        f(x1 + nx * r1), f(y1 + ny * r1), f(mx + nx * rm * 1.15), f(my + ny * rm * 1.15), f(x2 + nx * r2), f(y2 + ny * r2),
        f(r2), f(r2), f(x2 - nx * r2), f(y2 - ny * r2),
        f(mx - nx * rm * 1.15), f(my - ny * rm * 1.15), f(x1 - nx * r1), f(y1 - ny * r1),
        f(r1), f(r1), f(x1 + nx * r1), f(y1 + ny * r1))
    return ("path", {"d": d, "fill": fill})


def torso(n, h, w_sh, w_hip, fill, face=1):
    ux, uy = _unit(n, h); px, py = -uy, ux
    pts = [(n[0] + px * w_sh * 0.55 - ux * 6, n[1] + py * w_sh * 0.55 - uy * 6),
           (n[0] + px * w_sh, n[1] + py * w_sh + 0 + uy * 14),
           (h[0] + px * w_hip, h[1] + py * w_hip),
           (h[0] - px * w_hip, h[1] - py * w_hip),
           (n[0] - px * w_sh, n[1] - py * w_sh + uy * 14),
           (n[0] - px * w_sh * 0.55 - ux * 6, n[1] - py * w_sh * 0.55 - uy * 6)]
    c = [(lerp(pts[1][0], pts[2][0], 0.5) + px * 6, lerp(pts[1][1], pts[2][1], 0.5) + py * 6),
         (lerp(pts[3][0], pts[4][0], 0.5) - px * 6, lerp(pts[3][1], pts[4][1], 0.5) - py * 6)]
    d = "M%s %s Q %s %s %s %s Q %s %s %s %s L %s %s Q %s %s %s %s Q %s %s %s %s Z" % (
        f(pts[0][0]), f(pts[0][1]), f(pts[1][0] - ux * 10), f(pts[1][1] - uy * 10), f(pts[1][0]), f(pts[1][1]),
        f(c[0][0]), f(c[0][1]), f(pts[2][0]), f(pts[2][1]), f(pts[3][0]), f(pts[3][1]),
        f(c[1][0]), f(c[1][1]), f(pts[4][0]), f(pts[4][1]), f(pts[4][0] - ux * 10), f(pts[4][1] - uy * 10), f(pts[5][0]), f(pts[5][1]))
    return ("path", {"d": d, "fill": fill})


def hand_shape(h, e, r=13, fill="url(#xSkin)"):
    ux, uy = _unit(e, h)
    cx, cy = h[0] + ux * 6, h[1] + uy * 6
    ang = math.degrees(math.atan2(uy, ux))
    d = "M-4 -%s Q 14 -%s 26 -6 Q 30 0 26 6 Q 14 %s -4 %s Z" % (f(r), f(r + 2), f(r + 2), f(r))
    return ("path", {"d": d, "fill": fill, "transform": "translate(%s %s) rotate(%s)" % (f(cx), f(cy), f(ang))})


def hand_bones(h, e, op=0.9):
    ux, uy = _unit(e, h)
    cx, cy = h[0] + ux * 6, h[1] + uy * 6
    ang = math.degrees(math.atan2(uy, ux))
    o = ['<g transform="translate(%s %s) rotate(%s)" stroke="%s" stroke-linecap="round" opacity="%s">' % (f(cx), f(cy), f(ang), BONE, f(op))]
    for i, yy in enumerate((-8, -3, 2, 7)):
        o.append('<line x1="-2" y1="%s" x2="9" y2="%s" stroke-width="3.2"></line>' % (f(yy * 0.6), f(yy * 0.9)))
        o.append('<line x1="12" y1="%s" x2="18" y2="%s" stroke-width="2.6"></line><line x1="20.5" y1="%s" x2="24" y2="%s" stroke-width="2.2"></line>' % (
            f(yy * 0.95), f(yy * 0.95), f(yy * 0.9), f(yy * 0.85)))
    o.append('<line x1="0" y1="-10" x2="8" y2="-15" stroke-width="3"></line>')
    o.append("</g>")
    return "".join(o)


def bone(p, q, w=7, op=0.4, twin=False):
    o = []
    if twin:
        ux, uy = _unit(p, q); px, py = -uy, ux
        for s in (-3.5, 3.5):
            o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s" stroke-linecap="round" opacity="%s"></line>' % (
                f(p[0] + px * s), f(p[1] + py * s), f(q[0] + px * s), f(q[1] + py * s), BONE, f(w * 0.5), f(op)))
    else:
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s" stroke-linecap="round" opacity="%s"></line>' % (
            f(p[0]), f(p[1]), f(q[0]), f(q[1]), BONE, f(w), f(op)))
    for c in (p, q):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="%s"></circle>' % (f(c[0]), f(c[1]), f(w * 0.8), BONE, f(op)))
    return "".join(o)


def spine_ribs(n, h, op=0.35, face=1):
    ux, uy = _unit(n, h); px, py = -uy, ux
    L = math.hypot(h[0] - n[0], h[1] - n[1])
    o = []
    k = 4
    off = -10 * face  # spine sits toward the back
    while k < L - 4:
        cx, cy = n[0] + ux * k + px * off, n[1] + uy * k + py * off
        o.append('<rect x="%s" y="%s" width="12" height="7" rx="2" fill="%s" opacity="%s" transform="rotate(%s %s %s)"></rect>' % (
            f(cx - 6), f(cy - 3.5), BONE, f(op), f(math.degrees(math.atan2(uy, ux)) - 90), f(cx), f(cy)))
        k += 10
    for i in range(6):
        kk = 16 + i * 13
        cx, cy = n[0] + ux * kk + px * off, n[1] + uy * kk + py * off
        ex, ey = cx + px * 44 * face + ux * 14, cy + py * 44 * face + uy * 14
        o.append('<path d="M%s %s Q %s %s %s %s" stroke="%s" stroke-width="3.4" fill="none" stroke-linecap="round" opacity="%s"></path>' % (
            f(cx), f(cy), f(cx + px * 30 * face - ux * 6), f(cy + py * 30 * face - uy * 6), f(ex), f(ey), BONE, f(op * 0.8)))
    return "".join(o)


def head_profile(cx, cy, rot=0, face=1, expr="pain", s=1.0, xray=True, hair="#120d16", hat=None, t=0.0):
    """profile head facing right (face=1) or left (-1). xray: translucent skin over skull + living eye."""
    jaw = {"scream": 11, "pain": 5, "fear": 4, "grin": 3}.get(expr, 0)
    sc = "scale(%s %s)" % (f(s * face), f(s))
    o = ['<g transform="translate(%s %s) rotate(%s) %s">' % (f(cx), f(cy), f(rot * face), sc)]
    skin_d = ("M-32 8 C -42 -14 -36 -44 -6 -48 C 18 -51 36 -38 37 -18 L 38 -9 C 39 -5 37 -2 39 2 L 48 15 C 49 18 45 19 41 19 "
              "L 41 %s C 44 %s 43 %s 40 %s C 42 %s 41 %s 38 %s C 38 %s 35 %s 27 %s C 17 %s 9 %s 4 40 L -12 48 C -22 40 -28 26 -32 8 Z") % (
        f(22), f(24), f(27 + jaw * 0.4), f(28 + jaw * 0.6), f(31 + jaw), f(34 + jaw), f(35 + jaw), f(41 + jaw), f(47 + jaw), f(49 + jaw), f(51 + jaw), f(47 + jaw * 0.6))
    if xray:
        rim = [("path", {"d": skin_d, "fill": "url(#xSkin)"})]
        o.append(neon_shapes(rim, wide=22, mid=9, cw=3))
        o.append('<g transform="translate(3 1) scale(0.84)">')
        # skull
        o.append('<path d="M-27 6 C -35 -14 -30 -40 -5 -43 C 15 -45 31 -33 32 -15 L 33 -7 C 30 -5 30 0 32 3 L 37 13 L 34 15 L 35 19 '
                 'L 18 21 L 8 14 C 2 22 -12 24 -27 6 Z" fill="url(#xSkull)" opacity="0.92"></path>')
        o.append('<path d="M-6 -42 C -2 -30 -12 -24 -8 -12 M-20 -30 C -14 -24 -18 -16 -14 -10" stroke="%s" stroke-width="1.4" fill="none" opacity="0.8"></path>' % BONE_D)
        o.append('<path d="M6 10 C 14 6 24 8 30 10" stroke="%s" stroke-width="2.4" fill="none"></path>' % BONE_D)  # cheekbone
        o.append('<path d="M33 6 L 37 13 L 32 13 Z" fill="#2a1016"></path>')  # nasal cavity
        # teeth
        o.append('<path d="M19 18 L 36 17 L 36 23 L 19 23 Z" fill="#fffaf0"></path>')
        for i in range(5):
            o.append('<line x1="%s" y1="17.5" x2="%s" y2="23" stroke="#8a7a7a" stroke-width="0.9"></line>' % (f(22 + i * 3.2), f(22 + i * 3.2)))
        if jaw > 1:
            o.append('<path d="M19 23 L 36 23 L 35 %s L 19 %s Z" fill="#14060a"></path>' % (f(23 + jaw), f(23 + jaw)))
        # mandible
        o.append('<path d="M6 14 C 4 26 10 %s 20 %s L 34 %s C 36 %s 36 %s 34 %s L 19 %s C 14 %s 10 20 6 14 Z" fill="url(#xSkull)" opacity="0.92"></path>' % (
            f(36 + jaw), f(40 + jaw), f(38 + jaw), f(36 + jaw), f(30 + jaw), f(24 + jaw), f(24 + jaw), f(26 + jaw)))
        o.append('<path d="M19 %s L 35 %s L 35 %s L 19 %s Z" fill="#fffaf0"></path>' % (f(24 + jaw), f(24 + jaw), f(29 + jaw), f(29 + jaw)))
        for i in range(5):
            o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#8a7a7a" stroke-width="0.9"></line>' % (f(22 + i * 3.2), f(24 + jaw), f(22 + i * 3.2), f(29 + jaw)))
        # neck vertebrae
        for i in range(3):
            o.append('<rect x="-6" y="%s" width="12" height="7" rx="2" fill="%s" opacity="0.7"></rect>' % (f(42 + i * 9), BONE))
        # orbit + living eye
        o.append('<ellipse cx="21" cy="-5" rx="9.5" ry="8.5" fill="#1c0a10"></ellipse>')
        ew = 7.0 if expr in ("scream", "fear") else 6.2
        o.append('<ellipse cx="22" cy="-6" rx="%s" ry="%s" fill="#fff"></ellipse>' % (f(ew), f(ew * 0.78)))
        look = 3.2 if expr != "fear" else 1.5
        o.append('<circle cx="%s" cy="-6" r="%s" fill="#e3112f"></circle><circle cx="%s" cy="-6" r="1.6" fill="#000"></circle><circle cx="%s" cy="-8" r="1.1" fill="#fff"></circle>' % (
            f(22 + look), f(3.6 if expr != "scream" else 2.8), f(22 + look), f(21 + look)))
        if expr == "pain":  # lid squeezed
            o.append('<path d="M13 -12 Q 22 -15 31 -11 L 31 -6 Q 22 -9 13 -6 Z" fill="#3a2028"></path>')
        o.append('<path d="M11 %s Q 22 %s 33 %s" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round"></path>' % (
            "-15" if expr != "pain" else "-13", "-20" if expr in ("fear", "scream") else "-17", "-13" if expr != "stern" else "-17", NE_CORE))
        if expr in ("pain", "scream", "fear"):
            o.append('<path d="M30 0 Q 35 9 30 13 Q 25 9 30 0 Z" fill="#7fd0ff"></path>')
            o.append('<path d="M2 -40 Q 6 -32 2 -28 Q -2 -32 2 -40 Z" fill="#7fd0ff" opacity="0.9"></path>')
        o.append('</g>')
        # ear
        o.append('<path d="M-12 -2 C -22 -4 -24 14 -14 18 C -9 19 -7 15 -8 11" stroke="#ff8fa6" stroke-width="2" fill="none" opacity="0.8"></path>')
        # hair cap with strands (translucent dark)
        o.append('<path d="M-34 8 C -44 -20 -32 -52 -2 -52 C 20 -52 35 -42 35 -28 C 22 -36 4 -38 -8 -32 C -18 -26 -22 -10 -24 12 Z" fill="%s" opacity="0.92"></path>' % hair)
        for i in range(7):
            o.append('<path d="M%s -48 Q %s -34 %s -18" stroke="#3a2e44" stroke-width="1.5" fill="none"></path>' % (f(-22 + i * 7), f(-28 + i * 7.5), f(-30 + i * 6)))
    else:
        o.append(neon_shapes([("path", {"d": skin_d, "fill": "url(#xDark)"})], rim="#b0142e", core="#ff6f88", wide=14, mid=6, cw=2, glow_op=0.35))
        o.append('<path d="M-34 8 C -44 -20 -32 -52 -2 -52 C 20 -52 35 -42 35 -28 C 22 -36 4 -38 -8 -32 C -18 -26 -22 -10 -24 12 Z" fill="#05040a"></path>')
        o.append('<ellipse cx="22" cy="-6" rx="7.5" ry="5.2" fill="#f4eeee"></ellipse><circle cx="25" cy="-6" r="3" fill="#e3112f"></circle><circle cx="25" cy="-6" r="1.3" fill="#000"></circle>')
        o.append('<path d="M11 %s L 33 -14" stroke="#ff6f88" stroke-width="3" stroke-linecap="round"></path>' % ("-19" if expr == "stern" else "-15"))
        if expr in ("grin", "laugh"):
            o.append('<path d="M30 24 Q 36 30 41 26 L 40 22 Z" fill="#fff"></path>')
        o.append('<path d="M-6 0 C -14 -2 -16 12 -8 16" stroke="#ff6f88" stroke-width="2" fill="none"></path>')
    if hat == "hood":
        o.append('<path d="M-40 30 C -46 -20 -20 -70 6 -100 C 30 -60 46 -20 42 30 C 30 10 -20 10 -40 30 Z" fill="#07060a" stroke="#5a1622" stroke-width="3"></path>')
        o.append('<ellipse cx="22" cy="-6" rx="6" ry="3" fill="#ff2d55" filter="url(#xBlur3)"></ellipse><ellipse cx="22" cy="-6" rx="4" ry="2" fill="#ffd0d8"></ellipse>')
    elif hat == "cap":
        o.append('<path d="M-40 -14 C -40 -50 -6 -62 18 -56 C 34 -52 42 -40 40 -24 C 20 -32 -14 -30 -40 -14 Z" fill="#3a2016" stroke="#b0142e" stroke-width="2.5"></path>'
                 '<path d="M-44 -12 C -20 -30 24 -32 46 -22" stroke="#5a3424" stroke-width="7" fill="none" stroke-linecap="round"></path>')
    elif hat == "gugel":
        o.append('<path d="M-46 40 C -52 -10 -36 -60 0 -62 C 30 -62 44 -44 42 -22 C 30 -36 0 -40 -14 -28 C -24 -18 -28 0 -26 20 L -10 46 L -60 60 Z" fill="#3a1418" stroke="#b0142e" stroke-width="2.5"></path>'
                 '<path d="M-36 -40 C -60 -40 -80 -20 -92 6" stroke="#3a1418" stroke-width="12" fill="none" stroke-linecap="round"></path>')
    elif hat == "longhair":
        o.append('<path d="M-30 -30 C -52 -10 -50 40 -40 78 C -34 96 -22 100 -14 92 C -22 60 -18 20 -8 -6 Z" fill="#120d16" opacity="0.92" stroke="#ff2d55" stroke-width="1.5"></path>')
        for i in range(4):
            o.append('<path d="M%s -20 C %s 20 %s 50 %s 86" stroke="#3a2e44" stroke-width="1.4" fill="none"></path>' % (f(-28 + i * 4), f(-44 + i * 5), f(-40 + i * 6), f(-30 + i * 5)))
    elif hat == "coif":
        o.append('<path d="M-38 20 C -46 -30 -10 -58 14 -52 C 34 -46 40 -30 38 -18 C 26 -30 -4 -34 -18 -20 C -26 -10 -28 8 -26 24 Z" fill="#e8e0d4" opacity="0.95" stroke="#b0142e" stroke-width="2.5"></path>')
    o.append("</g>")
    return "".join(o)


def character(P, face=1, kind="victim", expr="pain", hat=None, t=0.0, sleeves_up=True, dress=False):
    """full body. P: pose dict (head, neck, shoulder, elbow, hand, elbow2, hand2, hip, knee, ankle, knee2, ankle2)."""
    xr = kind == "victim"
    cloth = "url(#xCloth)" if xr else ("url(#xClothB)" if kind in ("crowd", "judge", "scribe", "woman") else "url(#xDark)")
    cloth_far = cloth
    skin = "url(#xSkin)" if xr else "url(#xDark)"
    shp_far = [limb(P["hip"], P["knee2"], 20, 16, cloth_far, 2), limb(P["knee2"], P["ankle2"], 16, 10, cloth_far, 2),
               ("ellipse", {"cx": f(P["ankle2"][0] + 14 * face), "cy": f(P["ankle2"][1] + 6), "rx": "21", "ry": "9", "fill": "#0d0a10"}),
               limb(P["shoulder"], P["elbow2"], 14, 11, cloth_far, 2), limb(P["elbow2"], P["hand2"], 11, 8, skin if (xr and sleeves_up) else cloth_far, 1),
               hand_shape(P["hand2"], P["elbow2"], 12, skin)]
    body = [torso(P["neck"], P["hip"], 36 if kind != "exec" else 44, 30 if kind != "woman" else 50, cloth, face)]
    if kind == "crowd":
        n, h = P["neck"], P["hip"]
        body.append(("path", {"d": "M%s %s L%s %s L%s %s Q %s %s %s %s Z" % (f(h[0] - 32), f(h[1] - 30), f(h[0] + 32), f(h[1] - 30), f(h[0] + 44), f(h[1] + 60), f(h[0]), f(h[1] + 70), f(h[0] - 44), f(h[1] + 60)), "fill": cloth}))
    if kind in ("judge", "woman") or dress:
        n, h = P["neck"], P["hip"]
        body.append(("path", {"d": "M%s %s L%s %s L%s %s Q %s %s %s %s Z" % (f(h[0] - 34), f(h[1] - 10), f(h[0] + 34), f(h[1] - 10), f(h[0] + 62), f(h[1] + 200), f(h[0]), f(h[1] + 212), f(h[0] - 62), f(h[1] + 200)), "fill": cloth}))
    shp_near = [limb(P["hip"], P["knee"], 21, 17, cloth, 3), limb(P["knee"], P["ankle"], 16, 10, cloth, 2),
                ("ellipse", {"cx": f(P["ankle"][0] + 14 * face), "cy": f(P["ankle"][1] + 6), "rx": "22", "ry": "10", "fill": "#0d0a10"}),
                limb(P["shoulder"], P["elbow"], 15, 12, cloth, 2), limb(P["elbow"], P["hand"], 11, 8, skin if (xr and sleeves_up) else cloth, 1),
                hand_shape(P["hand"], P["elbow"], 13, skin)]
    neck = [limb(P["head"], P["neck"], 13, 14, skin)]
    if xr:
        rim, core, w1, w2, gop = NE, NE_CORE, 26, 11, 0.55
    elif kind == "exec":
        rim, core, w1, w2, gop = "#5a0e1c", "#7a2230", 10, 5, 0.3
    else:
        rim, core, w1, w2, gop = "#c0163a", "#ff7a92", 16, 7, 0.38
    o = [neon_shapes(shp_far, rim, core, w1, w2, 3.5 if xr else 2, inner=xr, glow_op=gop * 0.7)]
    o.append(neon_shapes(neck + body + shp_near, rim, core, w1, w2, 3.5 if xr else 2, inner=xr, glow_op=gop))
    n, h = P["neck"], P["hip"]
    ux, uy = _unit(n, h); px, py = -uy, ux
    # clothing details
    if xr:
        o.append(spine_ribs(n, h, 0.32, face))
        o.append(bone(P["hip"], P["knee"], 8, 0.22) + bone(P["knee"], P["ankle"], 7, 0.22, True))
        o.append(bone(P["shoulder"], P["elbow"], 6, 0.25) + bone(P["elbow"], P["hand"], 6, 0.6 if sleeves_up else 0.25, True))
        o.append(bone(P["shoulder"], P["elbow2"], 6, 0.15) + bone(P["elbow2"], P["hand2"], 6, 0.4 if sleeves_up else 0.15, True))
        o.append(hand_bones(P["hand2"], P["elbow2"], 0.7) + hand_bones(P["hand"], P["elbow"], 0.95))
        # torn tunic hem + rope belt + patches
        bx, by = n[0] + ux * 0.86 * math.hypot(h[0] - n[0], h[1] - n[1]), n[1] + uy * 0.86 * math.hypot(h[0] - n[0], h[1] - n[1])
        o.append('<path d="M%s %s Q %s %s %s %s" stroke="#8a6a3a" stroke-width="6" fill="none"></path>' % (
            f(bx + px * 32), f(by + py * 32), f(bx + ux * 5), f(by + uy * 5), f(bx - px * 32), f(by - py * 32)))
        o.append('<path d="M%s %s l %s %s l %s %s" stroke="#8a6a3a" stroke-width="4" fill="none" stroke-linecap="round"></path>' % (
            f(bx - px * 10 * face), f(by - py * 10 * face), f(ux * 18 + px * 3), f(uy * 18 + py * 3), f(ux * 12 - px * 4), f(uy * 12 - py * 4)))
        for k, off in ((0.3, -14), (0.5, 12), (0.68, -4)):
            cx, cy = n[0] + (h[0] - n[0]) * k, n[1] + (h[1] - n[1]) * k
            o.append('<path d="M%s %s Q %s %s %s %s" stroke="#4a3050" stroke-width="2.2" fill="none"></path>' % (
                f(cx + px * (off - 12)), f(cy + py * (off - 12)), f(cx + ux * 9 + px * off), f(cy + uy * 9 + py * off), f(cx + px * (off + 12)), f(cy + py * (off + 12))))
        # sleeve cuffs
        for ek, sk in (("elbow", "shoulder"), ("elbow2", "shoulder")):
            e, s_ = P[ek], P[sk]
            ex_, ey_ = _unit(s_, e)
            o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#5a3a60" stroke-width="4" stroke-linecap="round"></line>' % (
                f(e[0] - ey_ * 12), f(e[1] + ex_ * 12), f(e[0] + ey_ * 12), f(e[1] - ex_ * 12)))
    else:
        # buttons only for officials; peasants get tunic skirt + belt
        for k in ((0.2, 0.38, 0.56) if kind in ("judge", "official") else ()):
            cx, cy = n[0] + (h[0] - n[0]) * k + px * 14 * face, n[1] + (h[1] - n[1]) * k + py * 14 * face
            o.append('<circle cx="%s" cy="%s" r="3.5" fill="#b89a6a" opacity="0.8"></circle>' % (f(cx), f(cy)))
        bx, by = n[0] + (h[0] - n[0]) * 0.82, n[1] + (h[1] - n[1]) * 0.82
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="8"></line>' % (
            f(bx + px * 34), f(by + py * 34), f(bx - px * 34), f(by - py * 34), "#3a2418" if kind == "exec" else "#5a1020"))
        if kind == "exec":
            o.append('<rect x="%s" y="%s" width="16" height="14" rx="2" fill="url(#xIron)"></rect>' % (f(bx - 8), f(by - 7)))
    hx, hy = P["head"]
    head_rot = math.degrees(math.atan2(n[0] - hx, hy - n[1])) * 0.5 * face if False else 0
    o.append(head_profile(hx, hy, P.get("head_rot", 0), face, expr, 1.0, xr, hat=hat if hat else ("hood" if kind == "exec" else None), t=t))
    return "".join(o)


# ---------------- poses ----------------
def stand(x, y, face=1):
    """standing pose with feet at (x,y)."""
    P = {"ankle": (x + 8 * face, y - 10), "ankle2": (x - 18 * face, y - 10), "knee": (x + 6 * face, y - 105), "knee2": (x - 12 * face, y - 105),
         "hip": (x, y - 200), "neck": (x + 4 * face, y - 370), "shoulder": (x + 2 * face, y - 352), "head": (x + 10 * face, y - 430),
         "elbow": (x + 14 * face, y - 270), "hand": (x + 20 * face, y - 200), "elbow2": (x - 14 * face, y - 272), "hand2": (x - 8 * face, y - 205)}
    return P


def kneel(x, y, face=1):
    return {"ankle": (x - 70 * face, y - 10), "ankle2": (x - 80 * face, y - 12), "knee": (x + 20 * face, y - 18), "knee2": (x + 8 * face, y - 20),
            "hip": (x - 40 * face, y - 110), "neck": (x - 30 * face, y - 280), "shoulder": (x - 32 * face, y - 262), "head": (x - 20 * face, y - 340),
            "elbow": (x - 10 * face, y - 185), "hand": (x + 20 * face, y - 130), "elbow2": (x - 50 * face, y - 190), "hand2": (x - 40 * face, y - 120)}


def throw_pose(x, y, face=1, k=0.0):
    """k 0 = arm back, 1 = released forward."""
    P = stand(x, y, face)
    P["neck"] = (x + (4 + 14 * k) * face, y - 368)
    P["head"] = (x + (12 + 20 * k) * face, y - 428)
    P["shoulder"] = (x + (2 + 12 * k) * face, y - 350)
    a = math.radians(lerp(200, 330, k))  # arm angle
    sx, sy = P["shoulder"]
    a2 = a + math.radians(35 * (1 - k))
    P["elbow"] = (sx + math.cos(a) * 78 * face, sy + math.sin(a) * 78)
    P["hand"] = (P["elbow"][0] + math.cos(a2) * 72 * face, P["elbow"][1] + math.sin(a2) * 72)
    P["elbow2"] = (x + 30 * face, y - 285)
    P["hand2"] = (x + 50 * face, y - 230)
    P["knee"] = (x + 40 * face, y - 100); P["ankle"] = (x + 60 * face, y - 10)
    return P


# ---------------- scenery ----------------
def fachwerk_house(x, y, w, h, seed=0, lit=(0, 2), roof=1.0):
    """half-timbered house, base at (x,y)."""
    import random
    r = random.Random(seed)
    o = []
    rh = h * 0.55 * roof
    o.append('<path d="M%s %s L %s %s L %s %s L %s %s Z" fill="#2a1418"></path>' % (f(x), f(y), f(x), f(y - h), f(x + w), f(y - h), f(x + w), f(y)))
    o.append('<path d="M%s %s L %s %s L %s %s Z" fill="#160a0e" stroke="#ff2d55" stroke-width="2.5" filter="url(#glow)"></path>' % (
        f(x - 18), f(y - h), f(x + w / 2), f(y - h - rh), f(x + w + 18), f(y - h)))
    o.append('<path d="M%s %s L %s %s L %s %s Z" fill="#1a0c10"></path>' % (f(x - 18), f(y - h), f(x + w / 2), f(y - h - rh), f(x + w + 18), f(y - h)))
    for i in range(int(w / 26)):  # roof tiles rows
        pass
    for j in range(4):
        yy = y - h - rh * (j + 1) / 5
        half = (w / 2 + 18) * (1 - (j + 1) / 5)
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#2c1418" stroke-width="2"></line>' % (f(x + w / 2 - half), f(yy), f(x + w / 2 + half), f(yy)))
    tw = "#4a2a1a"
    floors = 2 if h > 260 else 1
    fh = h / floors
    for fl in range(floors + 1):
        o.append('<rect x="%s" y="%s" width="%s" height="8" fill="%s"></rect>' % (f(x), f(y - fl * fh - 4), f(w), tw))
    n = max(2, int(w / 70))
    for i in range(n + 1):
        xx = x + i * w / n
        o.append('<rect x="%s" y="%s" width="8" height="%s" fill="%s"></rect>' % (f(xx - 4), f(y - h), f(h), tw))
    win = 0
    for fl in range(floors):
        for i in range(n):
            x0, x1 = x + i * w / n, x + (i + 1) * w / n
            y0, y1 = y - (fl + 1) * fh, y - fl * fh
            if (i + fl) % 2 == 0:
                o.append('<path d="M%s %s L %s %s M %s %s L %s %s" stroke="%s" stroke-width="7"></path>' % (f(x0), f(y1), f(x1), f(y0), f(x1), f(y1), f(x0), f(y0), tw))
            else:
                wx, wy, ww, wh = (x0 + x1) / 2 - 16, (y0 + y1) / 2 - 22, 32, 44
                on = win in lit
                o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="%s"></rect>' % (f(wx), f(wy), f(ww), f(wh), "#ffb35a" if on else "#0c0608"))
                if on:
                    o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="url(#xLamp)"></rect>' % (f(wx - 40), f(wy - 40), f(ww + 80), f(wh + 80)))
                o.append('<path d="M%s %s L %s %s M %s %s L %s %s" stroke="%s" stroke-width="3"></path>' % (f(wx + ww / 2), f(wy), f(wx + ww / 2), f(wy + wh), f(wx), f(wy + wh / 2), f(wx + ww), f(wy + wh / 2), tw))
                win += 1
    if floors == 2 or h > 200:
        o.append('<path d="M%s %s L %s %s L %s %s L %s %s Z" fill="#120808" stroke="%s" stroke-width="4"></path>' % (
            f(x + w * 0.4), f(y), f(x + w * 0.4), f(y - 70), f(x + w * 0.6), f(y - 70), f(x + w * 0.6), f(y), tw))
    return "".join(o)


def church_tower(x, y, s=1.0):
    o = ['<g transform="translate(%s %s) scale(%s)">' % (f(x), f(y), f(s))]
    o.append('<rect x="-50" y="-420" width="100" height="420" fill="#1a0c12"></rect>')
    o.append('<path d="M-60 -420 L 0 -640 L 60 -420 Z" fill="#12080c" stroke="#ff2d55" stroke-width="3" filter="url(#glow)"></path>')
    o.append('<path d="M0 -640 L 0 -700 M-16 -680 L 16 -680" stroke="#ff2d55" stroke-width="5" filter="url(#glow)"></path>')
    o.append('<circle cx="0" cy="-330" r="26" fill="#0c0608" stroke="#ffb35a" stroke-width="3"></circle><path d="M0 -330 L 0 -348 M0 -330 L 12 -326" stroke="#ffb35a" stroke-width="3"></path>')
    o.append('<path d="M-18 -240 L -18 -200 L 18 -200 L 18 -240 Q 0 -262 -18 -240 Z" fill="#ffb35a" opacity="0.85"></path>')
    o.append("</g>")
    return "".join(o)


def cobbles(y0, y1, x0=-400, x1=1500, seed=4):
    import random
    r = random.Random(seed)
    o = ['<rect x="%s" y="%s" width="%s" height="%s" fill="#140a0e"></rect>' % (f(x0), f(y0), f(x1 - x0), f(y1 - y0))]
    yy = y0 + 6
    row = 0
    while yy < y1:
        hgt = 10 + (yy - y0) * 0.05
        xx = x0 + (row % 2) * hgt
        while xx < x1:
            wv = hgt * r.uniform(1.4, 2.2)
            o.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="#24151a" stroke="#0a0508" stroke-width="2"></rect>' % (
                f(xx), f(yy), f(wv - 3), f(hgt - 3), f(hgt * 0.35)))
            xx += wv
        yy += hgt
        row += 1
    return "".join(o)


def lantern(x, y, t=0.0):
    fl = 0.85 + 0.15 * math.sin(t * 13 + x)
    o = ['<circle cx="%s" cy="%s" r="110" fill="url(#xLamp)" opacity="%s"></circle>' % (f(x), f(y + 10), f(fl))]
    o.append('<path d="M%s %s L %s %s" stroke="#2a1a14" stroke-width="5"></path>' % (f(x), f(y - 60), f(x), f(y - 26)))
    o.append('<path d="M%s %s L %s %s L %s %s L %s %s Z" fill="#ffcf7a" opacity="%s" stroke="#1a100c" stroke-width="4"></path>' % (
        f(x - 16), f(y - 24), f(x + 16), f(y - 24), f(x + 12), f(y + 30), f(x - 12), f(y + 30), f(fl)))
    o.append('<path d="M%s %s L %s %s L %s %s Z" fill="#1a100c"></path>' % (f(x - 22), f(y - 24), f(x), f(y - 40), f(x + 22), f(y - 24)))
    return "".join(o)


def market(t=0.0, moon=True):
    o = ['<rect x="-1500" y="-1500" width="4080" height="4000" fill="url(#xSky)"></rect>']
    import random
    r = random.Random(2)
    for i in range(60):
        o.append('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"></circle>' % (f(r.uniform(-300, 1400)), f(r.uniform(-400, 250)), f(r.uniform(0.8, 2)), f(r.uniform(0.2, 0.7))))
    if moon:
        o.append('<circle cx="820" cy="40" r="120" fill="#ff2d55" opacity="0.08" filter="url(#xBlur14)"></circle><circle cx="820" cy="40" r="58" fill="#f2e6e6"></circle>'
                 '<circle cx="800" cy="28" r="10" fill="#d8caca"></circle><circle cx="838" cy="58" r="7" fill="#d8caca"></circle>')
    o.append(church_tower(560, 560, 0.9))
    houses = [(-300, 260, 360, 1), (-30, 230, 300, 2), (210, 210, 260, 3), (720, 230, 320, 4), (960, 260, 360, 5), (1200, 240, 300, 6)]
    for hx, w, h, sd in houses:
        o.append(fachwerk_house(hx, 600, w, h, sd, lit=(sd % 3, (sd + 1) % 4)))
    o.append(cobbles(600, 1400))
    o.append(lantern(130, 420, t) + lantern(980, 430, t))
    o.append('<rect x="-1500" y="560" width="4080" height="120" fill="#3a0a14" opacity="0.25" filter="url(#xBlur14)"></rect>')
    return "".join(o)


def pillory(x, y, t=0.0, sign="DIEB", collar_k=1.0):
    """stone pillory column on a platform; collar ring height y-ish. Returns (svg_back, collar_point)."""
    o = []
    o.append('<path d="M%s %s L %s %s L %s %s L %s %s Z" fill="#2a2430" stroke="#0a080c" stroke-width="3"></path>' % (
        f(x - 230), f(y), f(x - 200), f(y - 50), f(x + 200), f(y - 50), f(x + 230), f(y)))
    o.append('<path d="M%s %s L %s %s L %s %s L %s %s Z" fill="#363040" stroke="#0a080c" stroke-width="3"></path>' % (
        f(x - 190), f(y - 50), f(x - 165), f(y - 95), f(x + 165), f(y - 95), f(x + 190), f(y - 50)))
    for i in range(6):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#1a1620" stroke-width="2"></line>' % (f(x - 180 + i * 70), f(y - 50), f(x - 170 + i * 66), f(y - 95)))
    o.append('<rect x="%s" y="%s" width="84" height="560" fill="url(#xStone)" stroke="#0a080c" stroke-width="3"></rect>' % (f(x - 42), f(y - 655)))
    for i in range(8):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#221e28" stroke-width="2"></line>' % (f(x - 42), f(y - 140 - i * 64), f(x + 42), f(y - 140 - i * 64)))
    o.append('<rect x="%s" y="%s" width="110" height="34" rx="4" fill="#4a4452" stroke="#0a080c" stroke-width="3"></rect>' % (f(x - 55), f(y - 690)))
    o.append('<path d="M%s %s L %s %s L %s %s Z" fill="#3a3442" stroke="#ff2d55" stroke-width="2.5" filter="url(#glow)"></path>' % (f(x - 50), f(y - 690), f(x), f(y - 760), f(x + 50), f(y - 690)))
    return "".join(o)


def iron_collar(cx, cy, k=1.0, rot=0):
    """Halseisen around a neck at (cx,cy); k=open(0)..closed(1). chain to the left."""
    a = (1 - k) * 60
    o = ['<g transform="translate(%s %s) rotate(%s)">' % (f(cx), f(cy), f(rot))]
    o.append('<g transform="rotate(%s -26 0)"><path d="M-26 0 A 26 12 0 0 1 26 0" stroke="url(#xIron)" stroke-width="10" fill="none"></path></g>' % f(-a))
    o.append('<path d="M-26 0 A 26 12 0 0 0 26 0" stroke="url(#xIron)" stroke-width="10" fill="none"></path>')
    o.append('<circle cx="26" cy="0" r="6" fill="#6a6a74" stroke="#222" stroke-width="2"></circle>')
    o.append("</g>")
    return "".join(o)


def chain(p, q, n=9, sag=18):
    o = []
    for i in range(n + 1):
        k = i / n
        x = lerp(p[0], q[0], k); y = lerp(p[1], q[1], k) + sag * 4 * k * (1 - k)
        if i % 2:
            o.append('<ellipse cx="%s" cy="%s" rx="7" ry="4.5" fill="none" stroke="#7a7a86" stroke-width="3"></ellipse>' % (f(x), f(y)))
        else:
            o.append('<ellipse cx="%s" cy="%s" rx="3" ry="6" fill="none" stroke="#5a5a64" stroke-width="3"></ellipse>' % (f(x), f(y)))
    return "".join(o)


def sign_board(x, y, text="DIEB", rot=-4, s=1.0):
    return ('<g transform="translate(%s %s) rotate(%s) scale(%s)"><path d="M-40 -60 L 0 -96 L 40 -60" stroke="#6a5a4a" stroke-width="3" fill="none"></path>'
            '<rect x="-95" y="-60" width="190" height="74" rx="4" fill="#e9dcc4" stroke="#3a2414" stroke-width="5"></rect>'
            '<text x="0" y="-8" font-family="Pirata One" font-size="58" text-anchor="middle" fill="#b0102a">%s</text></g>') % (f(x), f(y), f(rot), f(s), text)


def egg(x, y, r=1.0, rot=0, splat=0.0):
    if splat <= 0:
        return '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#efe6d0" stroke="#8a7a5a" stroke-width="2" transform="rotate(%s %s %s)"></ellipse>' % (
            f(x), f(y), f(9 * r), f(12 * r), f(rot), f(x), f(y))
    k = splat
    return ('<g transform="translate(%s %s) scale(%s)" opacity="%s"><path d="M-22 4 Q -14 -14 0 -10 Q 16 -16 22 2 Q 12 14 0 10 Q -14 16 -22 4 Z" fill="#d9c24a"></path>'
            '<circle cx="0" cy="-1" r="7" fill="#f0a020"></circle><path d="M-10 6 L -12 22 M6 8 L 8 26" stroke="#d9c24a" stroke-width="4" stroke-linecap="round"></path></g>') % (
        f(x), f(y), f(0.6 + 0.6 * min(1, k * 3)), f(clamp(1.4 - k * 0.5)))


def mud(x, y, s=1.0):
    return '<path d="M%s %s q 10 -14 24 -4 q 14 -8 18 8 q -6 14 -22 10 q -14 8 -20 -14 Z" fill="#3a2a1a" transform="scale(%s)" transform-origin="%s %s"></path>' % (
        f(x - 20), f(y), f(s), f(x), f(y))


# ---------------- detailed devices (v3) ----------------
def stone_blocks(x, y, w, h, rows=8, seed=1, base="#4a4452"):
    import random
    r = random.Random(seed)
    o = ['<rect x="%s" y="%s" width="%s" height="%s" fill="url(#xStone)"></rect>' % (f(x), f(y), f(w), f(h))]
    rh = h / rows
    for i in range(rows):
        yy = y + i * rh
        off = (i % 2) * w / 2
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#1a161e" stroke-width="3"></line>' % (f(x), f(yy), f(x + w), f(yy)))
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#6a6274" stroke-width="1.2" opacity="0.6"></line>' % (f(x), f(yy + 2.5), f(x + w), f(yy + 2.5)))
        xx = x + off
        while xx < x + w:
            if xx > x + 2:
                o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#1a161e" stroke-width="3"></line>' % (f(xx), f(yy), f(xx), f(yy + rh)))
            xx += w / 2
        if r.random() < 0.35:  # crack
            cx = x + r.uniform(0.2, 0.8) * w
            o.append('<path d="M%s %s l %s %s l %s %s l %s %s" stroke="#15121a" stroke-width="1.6" fill="none"></path>' % (
                f(cx), f(yy + 4), f(r.uniform(-6, 6)), f(rh * 0.3), f(r.uniform(-6, 6)), f(rh * 0.3), f(r.uniform(-4, 4)), f(rh * 0.25)))
        if r.random() < 0.3:  # moss / dirt stain
            o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#2a3a24" opacity="0.45"></ellipse>' % (
                f(x + r.uniform(0.1, 0.9) * w), f(yy + rh * 0.9), f(r.uniform(6, 14)), f(r.uniform(3, 5))))
    o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="#0a080c" stroke-width="3"></rect>' % (f(x), f(y), f(w), f(h)))
    return "".join(o)


def padlock(x, y, s=1.0, open_k=0.0):
    return ('<g transform="translate(%s %s) scale(%s)">'
            '<path d="M-9 0 L -9 %s A 9 9 0 0 1 9 %s L 9 0" stroke="url(#xIron)" stroke-width="4.5" fill="none"></path>'
            '<rect x="-14" y="0" width="28" height="24" rx="4" fill="#8a6a2a" stroke="#3a2a10" stroke-width="2.5"></rect>'
            '<rect x="-11" y="2" width="8" height="20" rx="2" fill="#c8a050" opacity="0.6"></rect>'
            '<circle cx="0" cy="10" r="3" fill="#2a1a08"></circle><path d="M0 11 L 0 17" stroke="#2a1a08" stroke-width="2.5"></path></g>') % (
        f(x), f(y), f(s), f(-12 - 8 * open_k), f(-12 - 8 * open_k))


def collar_detail(cx, cy, k=1.0, s=1.0):
    """hinged Halseisen, seen slightly from above, with rivets, hinge and lock tab."""
    a = (1 - k) * 70
    o = ['<g transform="translate(%s %s) scale(%s)">' % (f(cx), f(cy), f(s))]
    o.append('<ellipse cx="0" cy="0" rx="34" ry="13" fill="none" stroke="#1a1a20" stroke-width="15"></ellipse>')
    o.append('<path d="M-34 0 A 34 13 0 0 0 34 0" stroke="url(#xIron)" stroke-width="12" fill="none"></path>')
    o.append('<g transform="rotate(%s -34 0)"><path d="M-34 0 A 34 13 0 0 1 34 0" stroke="url(#xIron)" stroke-width="12" fill="none"></path>'
             '<rect x="28" y="-8" width="16" height="12" rx="2" fill="#5a5a64" stroke="#222" stroke-width="2"></rect></g>' % f(-a))
    for ang in (200, 240, 290, 330):
        rx, ry = 34 * math.cos(math.radians(ang)), -13 * math.sin(math.radians(ang)) * -1
        o.append('<circle cx="%s" cy="%s" r="2.4" fill="#c0c0cc"></circle>' % (f(rx), f(ry)))
    o.append('<rect x="-42" y="-7" width="12" height="14" rx="3" fill="#3a3a44" stroke="#111" stroke-width="2"></rect>')  # hinge
    o.append('<circle cx="-36" cy="0" r="3" fill="#9a9aa6"></circle>')
    o.append("</g>")
    return "".join(o)


def chain_links(p, q, n=10, sag=14, w=1.0):
    o = []
    for i in range(n + 1):
        k = i / n
        x = lerp(p[0], q[0], k); y = lerp(p[1], q[1], k) + sag * 4 * k * (1 - k)
        k2 = min(1, k + 1 / n)
        x2 = lerp(p[0], q[0], k2); y2 = lerp(p[1], q[1], k2) + sag * 4 * k2 * (1 - k2)
        ang = math.degrees(math.atan2(y2 - y, x2 - x))
        if i % 2:
            o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="none" stroke="#9a9aa6" stroke-width="%s" transform="rotate(%s %s %s)"></ellipse>'
                     '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="none" stroke="#3a3a44" stroke-width="1.2" transform="rotate(%s %s %s)"></ellipse>' % (
                         f(x), f(y), f(9 * w), f(5 * w), f(3.2 * w), f(ang), f(x), f(y), f(x), f(y), f(9 * w), f(5 * w), f(ang), f(x), f(y)))
        else:
            o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#6a6a76" stroke-width="%s" stroke-linecap="round"></line>' % (
                f(x - 7 * w * math.cos(math.radians(ang))), f(y - 7 * w * math.sin(math.radians(ang))),
                f(x + 7 * w * math.cos(math.radians(ang))), f(y + 7 * w * math.sin(math.radians(ang))), f(4 * w)))
    return "".join(o)


def pillory2(x, y, t=0.0):
    """detailed stone Pranger: 3-step platform, block column, carved capital, iron ring bolts."""
    o = []
    for i, (w, hgt) in enumerate(((480, 40), (410, 38), (340, 36))):
        yy = y - 40 * i
        o.append('<path d="M%s %s L %s %s L %s %s L %s %s Z" fill="%s" stroke="#0a080c" stroke-width="3"></path>' % (
            f(x - w / 2), f(yy), f(x - w / 2 + 14), f(yy - hgt), f(x + w / 2 - 14), f(yy - hgt), f(x + w / 2), f(yy), ("#2a2430", "#332c3a", "#3c3444")[i]))
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#5a5266" stroke-width="2"></line>' % (f(x - w / 2 + 14), f(yy - hgt + 2), f(x + w / 2 - 14), f(yy - hgt + 2)))
        for j in range(1, int(w / 80)):
            o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#16121a" stroke-width="2"></line>' % (f(x - w / 2 + j * 80), f(yy), f(x - w / 2 + j * 80 + 4), f(yy - hgt)))
    top = y - 120
    o.append('<rect x="%s" y="%s" width="120" height="26" fill="#4a4252" stroke="#0a080c" stroke-width="3"></rect>' % (f(x - 60), f(top - 26)))
    o.append(stone_blocks(x - 46, top - 586, 92, 560, 9, 7))
    cap = top - 586
    o.append('<path d="M%s %s L %s %s L %s %s L %s %s Z" fill="#4a4252" stroke="#0a080c" stroke-width="3"></path>' % (
        f(x - 46), f(cap), f(x - 66), f(cap - 30), f(x + 66), f(cap - 30), f(x + 46), f(cap)))
    for j in range(5):
        o.append('<path d="M%s %s q 6 10 12 0" stroke="#2a2430" stroke-width="2" fill="none"></path>' % (f(x - 58 + j * 24), f(cap - 22)))
    o.append('<rect x="%s" y="%s" width="140" height="18" fill="#554c5e" stroke="#0a080c" stroke-width="3"></rect>' % (f(x - 70), f(cap - 48)))
    o.append('<path d="M%s %s L %s %s L %s %s Z" fill="#3a3442" stroke="#ff2d55" stroke-width="2.5" filter="url(#glow)"></path>' % (f(x - 62), f(cap - 48), f(x), f(cap - 130), f(x + 62), f(cap - 48)))
    o.append('<circle cx="%s" cy="%s" r="9" fill="#2a2430" stroke="#ff2d55" stroke-width="2" filter="url(#glow)"></circle>' % (f(x), f(cap - 136)))
    # iron ring bolts on the column (for the chain)
    for yy in (cap + 150, cap + 330):
        o.append('<circle cx="%s" cy="%s" r="7" fill="#2a2a30" stroke="#8a8a96" stroke-width="2"></circle><ellipse cx="%s" cy="%s" rx="9" ry="13" fill="none" stroke="url(#xIron)" stroke-width="4"></ellipse>' % (
            f(x - 30), f(yy), f(x - 30), f(yy + 12)))
    # rotten food remnants at the base
    for dx, dy, c in ((-120, -122, "#3a2a1a"), (90, -124, "#d9c24a"), (40, -122, "#3a2a1a"), (-60, -124, "#6a7a2a")):
        o.append('<ellipse cx="%s" cy="%s" rx="14" ry="5" fill="%s" opacity="0.85"></ellipse>' % (f(x + dx), f(y + dy), c))
    return "".join(o)


def schandgeige(cx, cy, rot=0, s=1.0, open_k=0.0):
    """wooden 'shame violin': board locking neck and both wrists."""
    o = ['<g transform="translate(%s %s) rotate(%s) scale(%s)">' % (f(cx), f(cy), f(rot), f(s))]
    body = "M-70 -38 Q -40 -48 0 -40 Q 30 -36 60 -26 L 150 -18 Q 162 0 150 18 L 60 26 Q 30 36 0 40 Q -40 48 -70 38 Q -88 0 -70 -38 Z"
    o.append('<path d="%s" fill="url(#xWood)" stroke="#1a0e06" stroke-width="4"></path>' % body)
    for i in range(6):
        o.append('<path d="M%s -30 Q %s 0 %s 30" stroke="#3a2210" stroke-width="1.6" fill="none" opacity="0.7"></path>' % (f(-60 + i * 30), f(-54 + i * 30), f(-60 + i * 30)))
    o.append('<line x1="-80" y1="0" x2="158" y2="0" stroke="#1a0e06" stroke-width="3"></line>')
    o.append('<circle cx="-30" cy="0" r="24" fill="#120a06"></circle>')  # neck hole
    o.append('<circle cx="100" cy="-1" r="12" fill="#120a06"></circle><circle cx="130" cy="-1" r="11" fill="#120a06"></circle>')  # wrists
    for bx in (-62, 20, 70, 150):
        o.append('<rect x="%s" y="-6" width="8" height="12" fill="url(#xIron)" stroke="#111" stroke-width="1.5"></rect>' % f(bx - 4))
    o.append(padlock(-80, 4, 0.9))
    o.append("</g>")
    return "".join(o)
