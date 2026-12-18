import math, re, sys

NEON = "#ff2a3d"
SKIN, SKIN_D = "#d6a985", "#b0805f"
SHIRT, SHIRT_D = "#cdbf9f", "#a8997a"
PANTS, PANTS_D = "#5a4030", "#45301f"
BLACK, BLACK_D = "#120c0c", "#0a0606"


def f(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")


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


def el(tag, a):
    return "<%s %s></%s>" % (tag, " ".join('%s="%s"' % kv for kv in a.items()), tag)


def two_pass(shapes, glow, w=7):
    """outline pass (neon, glowing) then fill pass -> union outline."""
    out = ['<g stroke="%s" stroke-width="%d" stroke-linejoin="round" filter="url(#%s)">' % (NEON, w, glow)]
    out += [el(t, a) for t, a in shapes]
    out.append("</g><g>")
    out += [el(t, a) for t, a in shapes]
    out.append("</g>")
    return "".join(out)


def face(cx, cy, rot, kind="pain", hair="#2b1a12"):
    """face drawn in local frame, rotated by rot degrees around head centre."""
    g = ['<g transform="translate(%s %s) rotate(%s)">' % (f(cx), f(cy), f(rot))]
    g.append(el("path", {"d": "M-33 -4 Q -36 -40 0 -40 Q 36 -40 33 -4 Q 26 -24 0 -26 Q -26 -24 -33 -4 Z", "fill": hair}))
    if kind == "pain":
        g.append(el("path", {"d": "M-20 -12 L-6 -6 M20 -12 L6 -6", "stroke": "#2b1a12", "stroke-width": "4", "stroke-linecap": "round", "fill": "none"}))
        g.append(el("path", {"d": "M-18 -2 L-8 1 L-18 4 M18 -2 L8 1 L18 4", "stroke": "#2b1a12", "stroke-width": "3.5", "stroke-linecap": "round", "stroke-linejoin": "round", "fill": "none"}))
        g.append(el("ellipse", {"cx": "0", "cy": "18", "rx": "9", "ry": "11", "fill": "#3a1010"}))
        g.append(el("path", {"d": "M-7 13 L7 13", "stroke": "#f2e8d8", "stroke-width": "3"}))
    elif kind == "shame":
        g.append(el("path", {"d": "M-20 -8 L-6 -12 M20 -8 L6 -12", "stroke": "#2b1a12", "stroke-width": "4", "stroke-linecap": "round", "fill": "none"}))
        g.append(el("circle", {"cx": "-11", "cy": "0", "r": "4", "fill": "#2b1a12"}))
        g.append(el("circle", {"cx": "11", "cy": "0", "r": "4", "fill": "#2b1a12"}))
        g.append(el("path", {"d": "M-10 20 Q 0 12 10 20", "stroke": "#3a1010", "stroke-width": "4", "fill": "none", "stroke-linecap": "round"}))
        g.append(el("path", {"d": "M-13 5 L-15 16", "stroke": "#9fd3ff", "stroke-width": "3", "stroke-linecap": "round"}))
    g.append(el("path", {"d": "M0 -2 L-4 9 L3 9", "stroke": "#8a5a40", "stroke-width": "2.5", "fill": "none", "stroke-linejoin": "round"}))
    g.append("</g>")
    return "".join(g)


def person(P, glow, kind="victim", face_rot=0, expr="pain", back=False):
    """P: dict of joints. back-side limbs drawn first in darker shade."""
    ex = kind == "exec"
    sk, skd = (BLACK, BLACK_D) if ex else (SKIN, SKIN_D)
    sh, shd = (BLACK, BLACK_D) if ex else (SHIRT, SHIRT_D)
    pa, pad = (BLACK, BLACK_D) if ex else (PANTS, PANTS_D)
    if kind == "crowd":
        sh, shd, pa, pad = "#4a1a16", "#361210", "#2a1a12", "#20140e"
    s = []
    # back limbs
    s += capsule(P["hip"], P["knee2"], 21, 17, pad) + capsule(P["knee2"], P["ankle2"], 16, 11, pad)
    s.append(("ellipse", {"cx": f(P["ankle2"][0] + P.get("foot", 14)), "cy": f(P["ankle2"][1] + 6), "rx": "20", "ry": "9", "fill": BLACK_D if ex else skd}))
    s += capsule(P["shoulder"], P["elbow2"], 15, 12, shd) + capsule(P["elbow2"], P["hand2"], 11, 9, skd)
    s.append(("circle", {"cx": f(P["hand2"][0]), "cy": f(P["hand2"][1]), "r": "11", "fill": skd}))
    # torso + neck
    s += capsule(P["neck"], P["hip"], 38 if ex else 34, 32, sh)
    s += capsule(P["head"], P["neck"], 11, 12, sk)
    # front limbs
    s += capsule(P["hip"], P["knee"], 21, 17, pa) + capsule(P["knee"], P["ankle"], 16, 11, pa)
    s.append(("ellipse", {"cx": f(P["ankle"][0] + P.get("foot", 14)), "cy": f(P["ankle"][1] + 6), "rx": "20", "ry": "9", "fill": BLACK if ex else sk}))
    s += capsule(P["shoulder"], P["elbow"], 15, 12, sh) + capsule(P["elbow"], P["hand"], 11, 9, sk)
    s.append(("circle", {"cx": f(P["hand"][0]), "cy": f(P["hand"][1]), "r": "11", "fill": sk}))
    hx, hy = P["head"]
    if ex:
        # pointed hood
        s.append(("path", {"d": "M%s %s L%s %s Q %s %s %s %s Z" % (f(hx), f(hy - 80), f(hx + 38), f(hy + 30), f(hx), f(hy + 44), f(hx - 38), f(hy + 30)), "fill": BLACK}))
    else:
        s.append(("circle", {"cx": f(hx), "cy": f(hy), "r": "34", "fill": sk}))
    out = two_pass(s, glow)
    if ex:
        out += el("path", {"d": "M%s %s l 12 -3 M%s %s l -12 -3" % (f(hx - 18), f(hy + 4), f(hx + 18), f(hy + 4)), "stroke": NEON, "stroke-width": "6", "stroke-linecap": "round", "filter": "url(#%s)" % glow})
        # leather apron
        nx, ny = P["neck"]; px, py = P["hip"]
        out += el("path", {"d": "M%s %s L%s %s L%s %s L%s %s Z" % (f(nx - 22), f(ny + 30), f(nx + 22), f(ny + 30), f(px + 30), f(py + 70), f(px - 30), f(py + 70)), "fill": "#3b2418", "stroke": "#1a0e08", "stroke-width": "3"})
    elif kind == "crowd":
        out += el("circle", {"cx": f(hx), "cy": f(hy - 1), "r": "35", "fill": "#2b1a12"})
    else:
        out += face(hx, hy, face_rot, expr)
    return out


def defs(gid):
    return ('<defs><filter id="%s" x="-30%%" y="-30%%" width="160%%" height="160%%"><feGaussianBlur stdDeviation="6" result="b"></feGaussianBlur>'
            '<feMerge><feMergeNode in="b"></feMergeNode><feMergeNode in="SourceGraphic"></feMergeNode></feMerge></filter></defs>') % gid


def neon(d, gid, w=4, extra=""):
    return '<path d="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linecap="round" stroke-linejoin="round" filter="url(#%s)" %s></path>' % (d, NEON, w, gid, extra)


def tree(x, y, gid, s=1.0):
    d = ("M{a} {y} L{b} {c} L{d} {e} M{b} {c} L{f} {g} M{b} {h} L{i} {j}").format(
        a=x, y=y, b=x, c=y - 260 * s, d=x - 90 * s, e=y - 380 * s, f=x + 70 * s, g=y - 400 * s, h=y - 160 * s, i=x + 100 * s, j=y - 230 * s)
    return ('<path d="%s" stroke="#0a0505" stroke-width="%d" stroke-linecap="round" fill="none"></path>' % (d, 22 * s)) + neon(d, gid, 3, 'opacity="0.55"')


def torch(x, y):
    return ('<rect x="%d" y="%d" width="12" height="120" fill="#2A140C"></rect>'
            '<path d="M%d %d Q %d %d %d %d L%d %d Q %d %d %d %d Z" fill="#ff7a1a"></path>'
            '<path d="M%d %d Q %d %d %d %d L%d %d Z" fill="#ffd27a"></path>') % (
        x - 6, y, x, y - 70, x - 26, y - 30, x - 14, y, x + 14, y, x + 26, y - 30, x, y - 70,
        x, y - 40, x - 10, y - 15, x - 6, y, x + 6, y)


def wheel(cx, cy, r, gid, spokes=8):
    s = ['<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#3a2214" stroke-width="22"></circle>' % (cx, cy, r)]
    for i in range(spokes):
        a = math.pi * 2 * i / spokes
        s.append('<line x1="%d" y1="%d" x2="%s" y2="%s" stroke="#3a2214" stroke-width="10"></line>' % (cx, cy, f(cx + r * math.cos(a)), f(cy + r * math.sin(a))))
    s.append('<circle cx="%d" cy="%d" r="%d" fill="#3a2214"></circle>' % (cx, cy, r // 5))
    s.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="4" filter="url(#%s)"></circle>' % (cx, cy, r + 12, NEON, gid))
    return "".join(s)


def ground(y, gid):
    return ('<path d="M0 %d Q 300 %d 540 %d T 1080 %d L 1080 860 L 0 860 Z" fill="#070404"></path>' % (y, y - 20, y, y + 6)) + neon("M0 %d Q 300 %d 540 %d T 1080 %d" % (y, y - 20, y, y + 6), gid, 3)


def moon(x, y, r=56):
    return '<circle cx="%d" cy="%d" r="%d" fill="#efe4d0" opacity="0.92"></circle><circle cx="%d" cy="%d" r="%d" fill="#efe4d0" opacity="0.12"></circle>' % (x, y, r, x, y, r * 2)


def scene_rad():
    g = "glowR"
    s = [defs(g), moon(560, 130), tree(960, 740, g, 1.0)]
    # wheel on pole in background (the final display)
    s.append('<rect x="174" y="170" width="14" height="580" fill="#1f120a"></rect>')
    s.append('<ellipse cx="181" cy="170" rx="95" ry="24" fill="none" stroke="#3a2214" stroke-width="14"></ellipse>')
    s.append(neon("M86 170 A 95 24 0 0 0 276 170 A 95 24 0 0 0 86 170", g, 3))
    s.append(ground(745, g))
    s.append(torch(490, 560))
    # stakes + rope
    s.append('<rect x="118" y="680" width="14" height="70" fill="#3a2214"></rect><rect x="752" y="680" width="14" height="70" fill="#3a2214"></rect>')
    # wooden blocks (Unterlagen)
    s.append('<rect x="560" y="712" width="56" height="30" fill="#4a2c18" stroke="#1a0e08" stroke-width="3"></rect><rect x="350" y="712" width="56" height="30" fill="#4a2c18" stroke="#1a0e08" stroke-width="3"></rect>')
    V = dict(head=(268, 672), neck=(300, 682), shoulder=(305, 684), hip=(470, 690), knee=(585, 690), knee2=(590, 680),
             ankle=(735, 700), ankle2=(738, 690), elbow=(230, 698), elbow2=(232, 688), hand=(150, 704), hand2=(152, 694), foot=0)
    s.append(person(V, g, "victim", face_rot=-90))
    s.append('<path d="M128 700 L 148 704 M 755 696 L 740 698" stroke="#c9a46a" stroke-width="5"></path>')
    # executioner lifting the wheel
    E = dict(head=(820, 395), neck=(812, 440), shoulder=(810, 448), hip=(800, 575), knee=(770, 655), knee2=(835, 660),
             ankle=(760, 738), ankle2=(850, 738), elbow=(745, 395), elbow2=(790, 378), hand=(690, 330), hand2=(760, 318), foot=-10)
    s.append(wheel(715, 215, 110, g))
    s.append(person(E, g, "exec"))
    # strike arc + impact
    s.append(neon("M640 340 Q 600 520 620 660", g, 5, 'stroke-dasharray="14 14"'))
    s.append(neon("M598 650 l -24 -20 M620 646 l 0 -30 M642 650 l 24 -20", g, 6))
    return "".join(s)


def scene_streck():
    g = "glowC"
    s = [defs(g)]
    s.append('<path d="M120 760 L 120 250 Q 120 50 540 50 Q 960 50 960 250 L 960 760 Z" fill="#1a0a08"></path>')
    s.append(neon("M120 760 L 120 250 Q 120 50 540 50 Q 960 50 960 250 L 960 760", g, 3))
    for i in range(5):  # stone joints
        s.append('<line x1="120" y1="%d" x2="960" y2="%d" stroke="#120706" stroke-width="3"></line>' % (180 + i * 110, 180 + i * 110))
    s.append(torch(820, 250))
    # chains on wall
    s.append(neon("M380 140 Q 400 260 420 140 M660 140 Q 680 260 700 140", g, 3, 'opacity="0.7"'))
    s.append('<path d="M0 760 L 1080 760 L 1080 860 L 0 860 Z" fill="#070404"></path>')
    # rack
    s.append('<rect x="250" y="590" width="630" height="34" fill="#3a2214" stroke="#1a0e08" stroke-width="3"></rect>')
    s.append('<rect x="280" y="624" width="26" height="136" fill="#2a170c"></rect><rect x="830" y="624" width="26" height="136" fill="#2a170c"></rect>')
    for cx in (285, 860):
        s.append('<circle cx="%d" cy="600" r="46" fill="#3a2214" stroke="#1a0e08" stroke-width="5"></circle><line x1="%d" y1="556" x2="%d" y2="644" stroke="#1a0e08" stroke-width="9"></line><line x1="%d" y1="600" x2="%d" y2="600" stroke="#1a0e08" stroke-width="9"></line>' % (cx, cx, cx, cx - 44, cx + 44))
    s.append(neon("M250 590 L 880 590", g, 3))
    V = dict(head=(470, 552), neck=(505, 560), shoulder=(505, 560), hip=(670, 566), knee=(752, 566), knee2=(755, 558),
             ankle=(820, 572), ankle2=(822, 562), elbow=(415, 540), elbow2=(418, 530), hand=(345, 560), hand2=(348, 550), foot=0)
    s.append(person(V, g, "victim", face_rot=-90))
    s.append('<path d="M285 585 L 345 560 M285 575 L 348 550 M860 588 L 822 572 M860 578 L 822 562" stroke="#c9a46a" stroke-width="5"></path>')
    # crank
    s.append('<line x1="285" y1="600" x2="230" y2="505" stroke="#5a5050" stroke-width="12" stroke-linecap="round"></line>')
    E = dict(head=(150, 410), neck=(162, 455), shoulder=(165, 462), hip=(150, 590), knee=(120, 670), knee2=(185, 672),
             ankle=(100, 750), ankle2=(205, 750), elbow=(200, 500), elbow2=(185, 492), hand=(230, 508), hand2=(225, 500), foot=0)
    s.append(person(E, g, "exec"))
    # strain marks
    s.append(neon("M440 500 l 10 -22 l 8 12 l 10 -22 M600 520 l 10 -22 l 8 12 l 10 -22 M760 520 l 10 -22 l 8 12 l 10 -22", g, 5))
    return "".join(s)


def scene_pranger():
    g = "glowP"
    s = [defs(g), moon(840, 110, 50)]
    # half-timbered houses skyline
    houses = [(40, 230, 260), (240, 200, 300), (720, 210, 280), (880, 180, 240)]
    for x, w, h in houses:
        top = 560 - h
        d = "M%d 560 L%d %d L%d %d L%d %d L%d 560 Z" % (x, x, top + 70, x + w // 2, top, x + w, top + 70, x + w)
        s.append('<path d="%s" fill="#140807"></path>' % d)
        s.append(neon(d, g, 3, 'opacity="0.6"'))
        s.append('<path d="M%d %d L%d 560 M%d %d L%d 560 M%d %d L%d %d" stroke="#2a120c" stroke-width="6"></path>' % (x + w // 3, top + 60, x + w // 3, x + 2 * w // 3, top + 60, x + 2 * w // 3, x, top + 150, x + w, top + 150))
        s.append('<rect x="%d" y="%d" width="26" height="34" fill="#ffb347" opacity="0.8"></rect>' % (x + w // 2 - 13, top + 90))
    s.append('<path d="M0 560 L 1080 560 L 1080 860 L 0 860 Z" fill="#0d0606"></path>')
    s.append(neon("M0 560 L 1080 560", g, 2, 'opacity="0.5"'))
    # platform + post
    s.append('<rect x="330" y="690" width="420" height="40" fill="#2a170c"></rect>')
    s.append('<rect x="515" y="150" width="50" height="545" fill="#3a2214"></rect>')
    V = dict(head=(540, 205), neck=(570, 255), shoulder=(575, 262), hip=(660, 440), knee=(640, 560), knee2=(690, 565),
             ankle=(645, 680), ankle2=(705, 680), elbow=(480, 260), elbow2=(640, 250), hand=(410, 205), hand2=(670, 205), foot=12)
    s.append(person(V, g, "victim", face_rot=0, expr="shame"))
    # board on top of the victim (head & hands come through)
    s.append('<rect x="330" y="172" width="420" height="66" rx="6" fill="#4a2c18" stroke="%s" stroke-width="4" filter="url(#%s)"></rect>' % (NEON, g))
    s.append('<line x1="330" y1="205" x2="750" y2="205" stroke="#1a0e08" stroke-width="4"></line>')
    s.append(face(540, 205, 0, "shame").replace("<g transform", '<circle cx="540" cy="205" r="34" fill="%s"></circle><g transform' % SKIN, 1))
    s.append('<circle cx="410" cy="205" r="13" fill="%s"></circle><circle cx="670" cy="205" r="13" fill="%s"></circle>' % (SKIN, SKIN))
    s.append('<g transform="rotate(-5 560 340)"><rect x="480" y="300" width="160" height="62" rx="4" fill="#E9DCC4"></rect><text x="560" y="348" text-anchor="middle" font-family="Pirata One, serif" font-size="46" fill="#0B0606">DIEB</text></g>')
    # projectiles
    s.append('<circle cx="430" cy="90" r="20" fill="#c8102e"></circle><circle cx="425" cy="85" r="6" fill="#ff6b6b"></circle>')
    s.append('<path d="M250 330 Q 330 80 412 90" stroke="#E9DCC4" stroke-width="3" stroke-dasharray="8 10" fill="none"></path>')
    s.append('<ellipse cx="700" cy="140" rx="14" ry="18" fill="#efe6c8"></ellipse>')
    s.append('<path d="M360 260 l -18 -6 M372 236 l -16 -14 M380 214 l -4 -20" stroke="#c8102e" stroke-width="6" stroke-linecap="round"></path>')
    # crowd seen from behind, foreground
    C1 = dict(head=(150, 650), neck=(150, 690), shoulder=(150, 700), hip=(150, 840), knee=(140, 900), knee2=(170, 900),
              ankle=(140, 960), ankle2=(170, 960), elbow=(205, 620), elbow2=(110, 760), hand=(240, 545), hand2=(110, 820))
    C2 = dict(head=(320, 700), neck=(320, 740), shoulder=(320, 750), hip=(320, 880), knee=(310, 940), knee2=(330, 940),
              ankle=(310, 990), ankle2=(330, 990), elbow=(270, 790), elbow2=(370, 790), hand=(270, 850), hand2=(370, 850))
    C3 = dict(head=(820, 690), neck=(820, 730), shoulder=(820, 740), hip=(820, 870), knee=(810, 930), knee2=(830, 930),
              ankle=(810, 990), ankle2=(830, 990), elbow=(870, 700), elbow2=(770, 790), hand=(860, 640), hand2=(770, 850))
    for C in (C1, C2, C3):
        C = {k: (v if k == "foot" else (v[0], v[1] - 90)) for k, v in C.items()}
        s.append(person(C, g, "crowd"))
    return "".join(s)


if __name__ == "__main__":
    import pathlib
    proj = pathlib.Path(sys.argv[1])
    for fn, fn_scene in (("Roue.dc.html", scene_rad), ("Chevalet.dc.html", scene_streck), ("Pilori.dc.html", scene_pranger)):
        p = proj / fn
        t = p.read_text()
        m = re.search(r'(<svg style="position: absolute; top: 560px; left: 0" width="1080" height="860" viewBox="0 0 1080 860" role="img" aria-label="[^"]*">)(.*?)(</svg>)', t, re.S)
        assert m, fn
        t = t[:m.start(2)] + fn_scene() + t[m.end(2):]
        p.write_text(t)
    print("ok")
