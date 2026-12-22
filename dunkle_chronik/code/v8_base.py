TOP = 1000
FX, FY = 300, 958


def supine_pose(fx=FX, fy=FY):
    P = stand(fx, fy, -1)
    P["elbow"] = (fx - 18, fy - 275); P["hand"] = (fx - 22, fy - 205)
    P["elbow2"] = (fx - 6, fy - 280); P["hand2"] = (fx - 10, fy - 210)
    return P


def rot_pt(p, fx=FX, fy=FY):
    dx, dy = p[0] - fx, p[1] - fy
    return (fx - dy, fy + dx)


HEAD = rot_pt(supine_pose()["head"])
BELLY = (575, 922)


def victim_supine(t, expr="fear"):
    g_ = character(supine_pose(), -1, "victim", expr, t=t)
    return '<g transform="rotate(90 %s %s)">%s</g>' % (FX, FY, g_)


def table(x0=40, x1=1000):
    o = ['<rect x="%s" y="%s" width="%s" height="44" fill="url(#xWood)" stroke="#ff2d55" stroke-width="2"></rect>' % (x0, TOP, x1 - x0)]
    for x in (x0 + 30, x1 - 60):
        o.append('<rect x="%s" y="%s" width="30" height="330" fill="#2a170c" stroke="#120804" stroke-width="2"></rect>' % (x, TOP + 44))
    for i in range(int((x1 - x0) / 60)):
        o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#1a0e06" stroke-width="2"></line>' % (x0 + i * 60, TOP + 4, x0 + i * 60 + 20, TOP + 40))
    return "".join(o)


STRAPS = {"arme": (FX + 205, 34), "beine": (FX + 70, 34), "kopf": (HEAD[0] + 5, 70)}


def straps(t, k_arme=1.0, k_beine=1.0, k_kopf=1.0, glow=0.0):
    o = []
    for key, kk in (("beine", k_beine), ("arme", k_arme)):
        if kk <= 0:
            continue
        x, w = STRAPS[key]
        y0 = TOP - 95 if key != "kopf" else HEAD[1] - 20
        h = (TOP - y0 + 10) * ease(clamp(kk))
        o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="#3a1a10" stroke="#1a0804" stroke-width="3"></rect>' % (f(x - w / 2), f(TOP + 10 - h), f(w), f(h)))
        o.append('<rect x="%s" y="%s" width="%s" height="16" fill="#c0a060"></rect>' % (f(x - w / 2 + 4), f(TOP - 50), f(w - 8)) if kk >= 1 and key != "kopf" else "")
        if glow > 0 and kk >= 1:
            o.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="#ff2a3d" stroke-width="6" opacity="%s" filter="url(#glow)"></rect>' % (
                f(x - w / 2 - 6), f(TOP + 4 - h), f(w + 12), f(h + 12), f(glow)))
    if k_kopf > 0:  # head clamp boards
        hk = ease(clamp(k_kopf))
        for sgn in (-1, 1):
            o.append('<rect x="%s" y="%s" width="26" height="130" fill="url(#xWood)" stroke="#1a0e06" stroke-width="3"></rect>' % (
                f(HEAD[0] + sgn * lerp(170, 92, hk) - 13), f(TOP - 110)))
    return "".join(o)


def dungeon(t, light=1.0):
    o = ['<rect x="-1500" y="-1500" width="4080" height="4000" fill="#0b0608"></rect>']
    r = random.Random(4)
    for row in range(-8, 16):
        off = 60 if row % 2 else 0
        for col in range(-6, 16):
            x = col * 130 + off - 300; y = row * 70
            o.append('<rect x="%s" y="%s" width="124" height="64" rx="6" fill="#1a1216" stroke="#05030a" stroke-width="3" opacity="%s"></rect>' % (
                x, y, f(r.uniform(0.6, 1.0))))
    o.append('<rect x="-1500" y="%s" width="4080" height="2000" fill="url(#xStone)" opacity="0.7"></rect>' % (TOP + 380))
    o.append(torch(-60, 620, t) if light else "")
    o.append('<ellipse cx="300" cy="700" rx="900" ry="700" fill="#ff7a1a" opacity="%s" filter="url(#xBlur14)"></ellipse>' % f(0.05 * light))
    return "".join(o)


