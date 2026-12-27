"""Dunkle Chronik Nr.17 - Bäckerschupfen. Montage of AI illustrations (Leonardo) with
camera moves, water/bubble/splash overlays, flashes, shakes, pop texts and karaoke subtitles.
usage: python3 video17.py <v17 dir> <out frames dir> [frame list a,b,c]"""
import sys, os, json, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
from multiprocessing import Pool

D = sys.argv[1]; OUT = sys.argv[2]
W_, H_ = 1080, 1920; FPS = 30
FONT = "/tmp/claude-0/s/784605706384/scratchpad/zip/video8_code/work/fonts/Montserrat-Black.ttf"
WORDS = json.load(open(os.path.join(D, "words.json")))


def wt(prefix, n=0):
    hits = [w for w in WORDS if w["w"].startswith(prefix)]
    assert len(hits) > n, prefix
    return hits[n]["t"]


T = dict(
    wie=wt("Wie"), sued=wt("Süddeutschland"), du=wt("Du", 0), wenig=wt("wenig"), stadtwache=wt("Stadtwache"),
    der=wt("Der"), sperren=wt("sperren"), eisenkorb=wt("Eisenkorb"), haengt=wt("hängt"), fluss=wt("Fluss"),
    dann=wt("Dann"), los=wt("los"), eiskaltes=wt("Eiskaltes"), schluckst=wt("schluckst"), strampelst=wt("strampelst"),
    luft=wt("Luft"), ziehen=wt("ziehen", 0), menge=wt("Menge"), und_dann=wt("dann…"), runter=wt("runter"),
    einmal=wt("Einmal"), zweimal=wt("Zweimal"), dreimal=wt("Dreimal"), am=wt("Am"), nass=wt("Nass"),
    gedemuetigt=wt("Gedemütigt"), lebendig=wt("lebendig"), und_das=wt("Und", 2), schlimmste=wt("Schlimmste"),
    wirklich=wt("wirklich"), staedten=wt("Städten"), man=wt("Man"), schupfen=wt("Bäckerschupfen"),
    jetzt=wt("JETZT"), wasser0=wt("WASSER"),
)
END = WORDS[-1]["e"]
DUR = round(END + 0.75, 2)
NF = int(DUR * FPS)
T["loop"] = END + 0.3

# ---------- images (pre-upscaled + sharpened once per worker) ----------
_IM = {}


def img(name):
    if name not in _IM:
        im = Image.open(os.path.join(D, "sel", name + ".jpg")).convert("RGB")
        s = 1920 * 1.18 / im.height
        im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=90, threshold=2))
        im = ImageEnhance.Contrast(im).enhance(1.12)
        im = ImageEnhance.Color(im).enhance(1.12)
        _IM[name] = im
    return _IM[name]


def cam(name, z, fx, fy):
    """crop of image at zoom z (1 = fits height), focus fx,fy in 0..1"""
    im = img(name)
    base = im.height / 1920 / 1.0
    ch = 1920 * base / z / 1.0 / (im.height / 1920) * (im.height / 1920)
    ch = im.height / 1.18 / z * 1.0
    cw = ch * W_ / H_
    cw = min(cw, im.width); ch = cw * H_ / W_
    x0 = (im.width - cw) * fx; y0 = (im.height - ch) * fy
    return im.resize((W_, H_), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))


def ease(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)


def lerp(a, b, x):
    return a + (b - a) * x


# ---------- shot list: (start, image, z0, z1, fx0, fy0, fx1, fy1, shake) ----------
S = [
    (0.0, "01_hook", 1.38, 1.12, 0.5, 0.25, 0.5, 0.32, 1.0),
    (T["wie"] - 0.1, "06_korb_nah", 1.05, 1.3, 0.5, 0.5, 0.5, 0.3, 0.0),
    (T["sued"] - 0.1, "04_markt", 1.25, 1.02, 0.5, 0.15, 0.5, 0.6, 0.0),
    (T["du"] - 0.1, "02_brot", 1.05, 1.35, 0.5, 0.6, 0.45, 0.35, 0.0),
    (T["stadtwache"] - 0.15, "03_backstube", 1.1, 1.3, 0.3, 0.5, 0.65, 0.4, 0.15),
    (T["der"] - 0.1, "08_menge", 1.25, 1.05, 0.2, 0.6, 0.8, 0.6, 0.0),
    (T["sperren"] - 0.1, "05_korb_weit", 1.35, 1.05, 0.55, 0.3, 0.5, 0.55, 0.0),
    (T["dann"] - 0.1, "06_korb_nah", 1.4, 1.6, 0.5, 0.35, 0.5, 0.5, 0.6),
    (T["los"] + 0.45, "07_unterwasser", 1.0, 1.3, 0.5, 0.6, 0.5, 0.45, 0.5),
    (T["ziehen"] - 0.1, "09_hochziehen", 1.15, 1.35, 0.6, 0.5, 0.6, 0.6, 0.4),
    (T["menge"] - 0.1, "08_menge", 1.1, 1.3, 0.5, 0.6, 0.6, 0.55, 0.0),
    (T["und_dann"] - 0.15, "07_unterwasser", 1.4, 1.15, 0.5, 0.45, 0.5, 0.55, 0.3),
    (T["einmal"] - 0.05, "09_hochziehen", 1.3, 1.45, 0.6, 0.55, 0.6, 0.6, 0.7),
    (T["zweimal"] - 0.05, "07_unterwasser", 1.3, 1.45, 0.5, 0.5, 0.5, 0.45, 0.7),
    (T["dreimal"] - 0.05, "09_hochziehen", 1.45, 1.6, 0.6, 0.6, 0.6, 0.65, 0.9),
    (T["am"] - 0.1, "10_ufer", 1.0, 1.25, 0.5, 0.7, 0.5, 0.55, 0.0),
    (T["und_das"] - 0.1, "12_ende", 1.2, 1.4, 0.5, 0.4, 0.5, 0.35, 0.0),
    (T["wirklich"] - 0.5, "11_holzschnitt", 1.0, 1.2, 0.5, 0.5, 0.5, 0.45, 0.0),
    (T["man"] - 0.1, "12_ende", 1.0, 1.15, 0.5, 0.5, 0.5, 0.4, 0.0),
    (T["loop"], "01_hook", 1.6, 1.4, 0.5, 0.22, 0.5, 0.25, 1.0),
]
UNDERWATER = {"07_unterwasser"}

# ---------- pop texts: (t, text, y, size, color, kind) ----------
POPS = [
    (T["wie"] + 0.35, "ALS BÄCKER", 300, 108, (255, 255, 255), "pop", T["sued"] - 0.1),
    (T["wie"] + 0.75, "GETAUFT?", 430, 140, (255, 60, 50), "pop", T["sued"] - 0.1),
    (T["sued"] + 0.1, "SÜDDEUTSCHLAND", 300, 96, (255, 255, 255), "pop", T["du"] - 0.1),
    (T["sued"] + 1.2, "UM 1600", 420, 120, (255, 200, 60), "pop", T["du"] - 0.1),
    (T["wenig"], "ZU LEICHT!", 330, 150, (255, 60, 50), "stamp", T["stadtwache"] - 0.15),
    (T["eisenkorb"], "EISENKORB", 300, 120, (255, 255, 255), "pop", T["dann"] - 0.1),
    (T["fluss"], "ÜBER DEM FLUSS", 430, 92, (120, 200, 255), "pop", T["dann"] - 0.1),
    (T["los"], "LOS!", 360, 230, (255, 60, 50), "stamp", T["los"] + 0.45),
    (T["luft"], "KEINE LUFT!", 330, 140, (255, 60, 50), "stamp", T["ziehen"] - 0.1),
    (T["menge"] + 0.2, "DIE MENGE LACHT", 330, 96, (255, 255, 255), "pop", T["und_dann"] - 0.15),
    (T["runter"], "WIEDER RUNTER!", 330, 110, (120, 200, 255), "pop", T["einmal"] - 0.05),
    (T["einmal"], "1×", 420, 300, (255, 255, 255), "stamp", T["zweimal"] - 0.05),
    (T["zweimal"], "2×", 420, 300, (255, 200, 60), "stamp", T["dreimal"] - 0.05),
    (T["dreimal"], "3×", 420, 300, (255, 60, 50), "stamp", T["am"] - 0.1),
    (T["nass"], "NASS.", 280, 110, (120, 200, 255), "pop", T["und_das"] - 0.1),
    (T["gedemuetigt"], "GEDEMÜTIGT.", 400, 110, (255, 255, 255), "pop", T["und_das"] - 0.1),
    (T["lebendig"], "ABER LEBENDIG", 530, 96, (255, 200, 60), "pop", T["und_das"] - 0.1),
    (T["schlimmste"] - 0.2, "DAS SCHLIMMSTE?", 380, 116, (255, 60, 50), "pop", T["wirklich"] - 0.5),
    (T["wirklich"], "ES GAB ES WIRKLICH", 300, 92, (255, 255, 255), "pop", T["man"] - 0.1),
    (T["staedten"] - 0.3, "IN VIELEN STÄDTEN", 420, 92, (255, 200, 60), "pop", T["man"] - 0.1),
    (T["schupfen"], "DAS", 330, 110, (255, 255, 255), "pop", T["loop"]),
    (T["schupfen"] + 0.05, "BÄCKERSCHUPFEN", 470, 104, (255, 60, 50), "stamp", T["loop"]),
]
FLASH = [T["jetzt"], T["los"] + 0.45, T["runter"], T["einmal"], T["zweimal"], T["dreimal"], T["schupfen"], T["loop"]]
SHAKE = [(0.0, 0.8), (T["jetzt"], 0.9), (T["wasser0"], 0.8), (T["los"] + 0.45, 1.2), (T["luft"], 0.7),
         (T["runter"], 0.9), (T["einmal"], 0.6), (T["zweimal"], 0.7), (T["dreimal"], 0.9), (T["schupfen"], 0.8), (T["loop"], 1.0)]
SPLASH = [0.0, T["los"] + 0.45, T["runter"], T["zweimal"], T["loop"]]
XRAY = [(T["luft"] - 0.05, 0.45), (T["dreimal"], 0.25)]

_F = {}


def font(s):
    if s not in _F:
        _F[s] = ImageFont.truetype(FONT, s)
    return _F[s]


def shot_at(t):
    cur = S[0]; nxt = None
    for i, s in enumerate(S):
        if s[0] <= t:
            cur = s; nxt = S[i + 1][0] if i + 1 < len(S) else DUR
    return cur, nxt


def text_c(dr, x, y, s, size, fill, stroke=10, scale=1.0, rot=0, base=None):
    f = font(max(10, int(size * scale)))
    w = dr.textlength(s, font=f)
    while w > W_ - 60 and size > 30:
        size -= 6; f = font(max(10, int(size * scale))); w = dr.textlength(s, font=f)
    dr.text((x - w / 2, y - f.size / 2), s, font=f, fill=fill, stroke_width=max(3, int(stroke * scale)), stroke_fill=(0, 0, 0))


def subtitle(dr, t):
    # groups of words: break on punctuation or 3 words
    groups = []; g = []
    for w in WORDS:
        g.append(w)
        if w["w"][-1] in ".!?…:" or len(g) == 3:
            groups.append(g); g = []
    if g:
        groups.append(g)
    for g in groups:
        a = g[0]["t"] - 0.05; b = g[-1]["e"] + 0.12
        if a <= t < b:
            f = font(84)
            words = [w["w"].upper() for w in g]
            total = sum(dr.textlength(x, font=f) for x in words) + 24 * (len(words) - 1)
            if total > W_ - 80:
                f = font(int(84 * (W_ - 80) / total)); total = W_ - 80
            x = (W_ - total) / 2; y = 1430
            pop = 1 + 0.12 * max(0, 1 - (t - a) / 0.12)
            for w, txt in zip(g, words):
                on = w["t"] - 0.03 <= t
                col = (255, 214, 0) if on and t < w["e"] + 0.15 else (255, 255, 255)
                dr.text((x, y), txt, font=f, fill=col, stroke_width=9, stroke_fill=(0, 0, 0))
                x += dr.textlength(txt, font=f) + 24
            return


def render(fi):
    t = fi / FPS
    (t0, name, z0, z1, fx0, fy0, fx1, fy1, sh), t1 = shot_at(t)
    p = ease((t - t0) / max(0.1, t1 - t0)) * 0.6 + 0.4 * min(1, (t - t0) / max(0.1, t1 - t0))
    z = lerp(z0, z1, p)
    # punch-in at shot start
    z *= 1 + 0.06 * max(0, 1 - (t - t0) / 0.25)
    fx = lerp(fx0, fx1, p); fy = lerp(fy0, fy1, p)
    # shakes
    amp = sh * 0.004 * (1 + math.sin(t * 3))
    for ts, a in SHAKE:
        if 0 <= t - ts < 0.5:
            amp += a * 0.03 * (1 - (t - ts) / 0.5)
    fx = min(1, max(0, fx + amp * math.sin(t * 61.0)))
    fy = min(1, max(0, fy + amp * math.cos(t * 53.0)))
    frame = cam(name, z, fx, fy)
    arr = np.asarray(frame).astype(np.float32)
    # underwater: blue tint + caustic wobble brightness
    if name in UNDERWATER or (name == "01_hook"):
        yy = np.linspace(0, 1, H_)[:, None]
        caus = 0.06 * np.sin(yy * 40 + t * 3 + np.sin(np.linspace(0, 6, W_)[None, :] + t) * 2)
        arr *= (1 + caus)[..., None]
        if name in UNDERWATER:
            arr = arr * np.array([0.85, 0.98, 1.1])
    # x-ray flash
    for ts, d in XRAY:
        if 0 <= t - ts < d:
            k = 1 - (t - ts) / d
            g = arr.mean(2, keepdims=True)
            inv = (255 - g) * np.array([1.0, 0.25, 0.2])
            arr = arr * (1 - 0.8 * k) + inv * 0.8 * k
    # vignette
    if not hasattr(render, "vig"):
        yy, xx = np.mgrid[0:H_, 0:W_]
        r = np.sqrt(((xx - W_ / 2) / (W_ * 0.75)) ** 2 + ((yy - H_ * 0.45) / (H_ * 0.7)) ** 2)
        render.vig = np.clip(1.15 - 0.55 * r ** 2, 0.45, 1)[..., None].astype(np.float32)
    arr *= render.vig
    # flashes
    for ts in FLASH:
        if 0 <= t - ts < 0.18:
            arr = arr + (255 - arr) * (0.75 * (1 - (t - ts) / 0.18))
    # transition dip at shot change
    if t - t0 < 0.08 and t0 > 0:
        arr *= 0.55 + 0.45 * (t - t0) / 0.08
    arr = np.clip(arr + np.random.default_rng(fi).normal(0, 4, (H_, W_, 1)), 0, 255)
    frame = Image.fromarray(arr.astype(np.uint8))
    dr = ImageDraw.Draw(frame, "RGBA")
    # bubbles (underwater + hook)
    if name in UNDERWATER or name == "01_hook":
        r = random.Random(7)
        for i in range(55):
            bx = r.uniform(0, W_); sp = r.uniform(120, 420); ph = r.uniform(0, 30)
            by = H_ - ((t * sp + ph * 100) % (H_ + 200)) + 100
            bx += 14 * math.sin(t * 3 + i)
            rad = r.uniform(4, 18)
            dr.ellipse((bx - rad, by - rad, bx + rad, by + rad), outline=(220, 240, 255, 170), width=3)
            dr.ellipse((bx - rad * 0.4, by - rad * 0.6, bx - rad * 0.05, by - rad * 0.25), fill=(255, 255, 255, 150))
    # splash particles
    for ts in SPLASH:
        if 0 <= t - ts < 0.9:
            k = (t - ts) / 0.9
            r = random.Random(int(ts * 100))
            for i in range(90):
                ang = r.uniform(-math.pi, 0); v = r.uniform(600, 1900)
                px = W_ / 2 + math.cos(ang) * v * k * 0.8 + r.uniform(-200, 200)
                py = H_ * 0.62 + math.sin(ang) * v * k + 1600 * k * k
                rad = r.uniform(4, 14) * (1 - k * 0.5)
                dr.ellipse((px - rad, py - rad, px + rad, py + rad), fill=(235, 248, 255, int(220 * (1 - k))))
    # pop texts
    for ts, s, y, size, col, kind, te in POPS:
        if ts <= t < te:
            a = t - ts
            if kind == "stamp":
                sc = 1 + 1.2 * max(0, 1 - a / 0.12)
            else:
                sc = 0.6 + 0.4 * min(1, a / 0.1) + 0.12 * math.sin(min(1, a / 0.25) * math.pi)
            text_c(dr, W_ / 2, y, s, size, col, 12, sc)
    subtitle(dr, t)
    # watermark
    f = font(34)
    s = "@dunkle.chronik"
    dr.text((W_ - dr.textlength(s, font=f) - 40, 1800), s, font=f, fill=(255, 255, 255, 140))
    frame.save(os.path.join(OUT, "%05d.jpg" % fi), quality=92)
    return fi


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    json.dump({"T": T, "dur": DUR, "impacts": []}, open(os.path.join(D, "frames_cues.json"), "w"), ensure_ascii=False, indent=1)
    if len(sys.argv) > 3:
        frames = [int(float(x) * FPS) for x in sys.argv[3].split(",")]
    else:
        frames = list(range(NF))
    with Pool(os.cpu_count()) as p:
        for _ in p.imap_unordered(render, frames, chunksize=8):
            pass
    print("frames", len(frames), "dur", DUR)
