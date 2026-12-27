"""Dark sound design for Kielholen: drone music + SFX on cues, mixed under the voice."""
import sys, json, subprocess, math
import numpy as np
from scipy.io import wavfile
sys.path.insert(0, sys.argv[1] + "/v3"); sys.path.insert(0, sys.argv[1] + "/v4")
from sfxlib import SR, t_, bp, hp, lp, norm, fade, whoosh, boom, knack, riser, clink, rumble, crash
from sfx4 import sub_drop, impact

cues = json.load(open(sys.argv[2]))
T = cues["T"]
voice_path, out_path = sys.argv[3], sys.argv[4]
DUR = cues['dur']
N = int(DUR * SR) + SR
rng = np.random.default_rng(5)


def put(buf, sec, x, g=1.0):
    s = int(sec * SR)
    if s < 0:
        x = x[-s:]; s = 0
    if s >= len(buf):
        return
    e = min(len(buf), s + len(x))
    buf[s:e] += x[:e - s] * g


# ---------- SFX ----------
sfx = np.zeros(N)


def heartbeat(sec, n=3, g=0.6):
    for i in range(n):
        put(sfx, sec + i * 0.85, boom(0.25, 70, 40), g)
        put(sfx, sec + i * 0.85 + 0.22, boom(0.2, 60, 35), g * 0.7)


def paper(sec, d=0.5, g=0.35):
    x = bp(rng.standard_normal(int(d * SR)), 1500, 7000) * np.abs(np.sin(np.linspace(0, 9, int(d * SR)))) * np.exp(-np.linspace(0, 3, int(d * SR)))
    put(sfx, sec, fade(norm(x)), g)


def caw(sec, g=0.4):
    for k in range(2):
        d = 0.28
        tt = t_(d)
        f0 = 620 + 80 * np.sin(2 * np.pi * 6 * tt)
        x = np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f0) / SR)) * np.exp(-tt / 0.14)
        x = bp(x + 0.3 * rng.standard_normal(len(tt)), 400, 3000)
        put(sfx, sec + k * 0.33, fade(norm(x)), g)


def tick(sec, g=0.3):
    tt = t_(0.03)
    put(sfx, sec, hp(rng.standard_normal(len(tt)), 3000) * np.exp(-tt / 0.004), g)


def alarm(sec, n=4, g=0.25):
    for i in range(n):
        tt = t_(0.12)
        put(sfx, sec + i * 0.25, fade(np.sign(np.sin(2 * np.pi * 1760 * tt)) * 0.5), g)


def formant_voice(d, f0s, f0e, f0peak=None, vowel="a", rough=0.35, breath=0.25, seed=0):
    """synthetic human cry: glottal saw + jitter through vowel formants."""
    r = np.random.default_rng(seed)
    tt = t_(d)
    u = tt / d
    if f0peak is None:
        f0 = f0s + (f0e - f0s) * u
    else:
        f0 = np.where(u < 0.3, f0s + (f0peak - f0s) * (u / 0.3), f0peak + (f0e - f0peak) * ((u - 0.3) / 0.7))
    vib = 1 + 0.025 * np.sin(2 * np.pi * 6.5 * tt) + 0.012 * np.convolve(r.standard_normal(len(tt)), np.ones(400) / 20, "same")
    ph = np.cumsum(f0 * vib) / SR
    src = 2 * (ph % 1) - 1
    src = src + rough * np.tanh(4 * src) * r.standard_normal(len(tt)) * 0.5
    src = src + breath * r.standard_normal(len(tt))
    F = {"a": ((800, 1.0, 90), (1250, 0.7, 110), (2700, 0.35, 170)),
         "o": ((500, 1.0, 80), (900, 0.6, 100), (2600, 0.2, 170)),
         "ae": ((700, 1.0, 90), (1750, 0.6, 120), (2800, 0.3, 170))}[vowel]
    y = np.zeros(len(tt))
    for fc, a, bw in F:
        y += a * bp(src, fc - bw, fc + bw)
    y = np.tanh(2.2 * y / (np.max(np.abs(y)) + 1e-9))
    env = np.minimum(1, tt / 0.04) * np.minimum(1, (d - tt) / (0.35 * d)) ** 1.5
    y = y * env
    # small room reverb
    out = y.copy()
    for dl, gg in ((0.031, 0.35), (0.047, 0.28), (0.083, 0.2), (0.127, 0.14)):
        k = int(dl * SR)
        out[k:] += gg * y[:-k]
    return fade(norm(out), 0.005, 0.05)


scr = np.zeros(N)


def hard_scream_wave(d, peak=750, seed=0, vowel="a"):
    """high, raspy pain scream: fast pitch rise, jitter, subharmonic rasp, bright formants, heavy drive, 2 layers."""
    out = np.zeros(int(d * SR))
    for layer, det in enumerate((1.0, 1.035)):
        r = np.random.default_rng(seed * 7 + layer)
        tt = t_(d); u = tt / d
        f0 = np.where(u < 0.07, peak * (0.55 + 0.45 * (u / 0.07)),
                      np.where(u < 0.75, peak * (1.0 - 0.15 * (u - 0.07) / 0.68), peak * (0.85 - 0.4 * ((u - 0.75) / 0.25))))
        walk = np.convolve(r.standard_normal(len(tt)), np.ones(600) / 600, "same") * 6
        f0 = f0 * det * (1 + 0.045 * np.sin(2 * np.pi * (6.5 + layer) * tt) + 0.03 * walk)
        # random pitch breaks (voice cracking)
        for _ in range(2):
            a = r.uniform(0.15, 0.6); b = a + r.uniform(0.04, 0.09)
            f0 = np.where((u > a) & (u < b), f0 * r.choice([1.25, 0.8]), f0)
        ph = np.cumsum(f0) / SR
        src = 2 * (ph % 1) - 1
        src = src * (1 + 0.35 * np.sign(np.sin(np.pi * ph)))           # subharmonic rasp
        src = src + 0.45 * r.standard_normal(len(tt)) * (0.6 + 0.4 * np.abs(src))
        F = {"a": ((1000, 1.0, 180), (1650, 0.85, 220), (3000, 0.6, 320), (4300, 0.3, 450)),
             "ae": ((850, 1.0, 160), (1950, 0.85, 240), (3100, 0.6, 320), (4400, 0.3, 450)),
             "o": ((700, 1.0, 150), (1150, 0.8, 200), (2900, 0.5, 320), (4000, 0.2, 400))}[vowel]
        y = sum(a * bp(src, fc - bw, fc + bw) for fc, a, bw in F)
        y = np.tanh(4.0 * y / (np.max(np.abs(y)) + 1e-9))
        env = np.minimum(1, tt / 0.02) * (0.85 + 0.15 * np.minimum(1, tt / 0.3)) * np.clip((d - tt) / (0.3 * d), 0, 1) ** 1.2
        out += y * env * (1.0 if layer == 0 else 0.7)
    o2 = out.copy()
    for dl, gg in ((0.023, 0.3), (0.041, 0.22), (0.077, 0.15), (0.119, 0.1)):
        k = int(dl * SR); o2[k:] += gg * out[:-k]
    return fade(norm(hp(o2, 220)), 0.003, 0.05)


def scream(sec, g=0.6, seed=0, d=1.3, f0=420):
    """main pain scream -> dedicated loud bus, high pitched."""
    peak = max(650, f0 * 1.75)
    put(scr, sec, hard_scream_wave(d * 1.15, peak, seed, "a"), min(1.0, g * 1.25))


def yelp(sec, g=0.6, seed=0):
    put(scr, sec, hard_scream_wave(0.55, 820, seed, "ae"), g)



def groan(sec, g=0.45, seed=0, d=1.6):
    put(sfx, sec, formant_voice(d, 150, 115, 175, "o", 0.5, 0.25, seed), g)


def whimper(sec, g=0.3, seed=0):
    for i in range(3):
        put(sfx, sec + i * 0.5, formant_voice(0.35, 330, 260, 380, "ae", 0.3, 0.35, seed + i), g * (1 - 0.2 * i))


def bone_hit(sec, g=1.0):
    put(sfx, sec - 0.25, whoosh(0.28, False), 0.5 * g)
    put(sfx, sec, impact(), 0.75 * g)
    put(sfx, sec + 0.01, knack(4, int(sec * 10)), 0.9 * g)


def creak(sec, d=0.9, g=0.4, f=95):
    tt = t_(d)
    pulses = (np.sin(2 * np.pi * (f + 25 * np.sin(2 * np.pi * 1.3 * tt)) * tt) > 0.6).astype(float)
    x = bp(pulses * rng.standard_normal(len(tt)) + 0.4 * pulses, 300, 2200)
    put(sfx, sec, fade(norm(x)) * np.minimum(1, tt / 0.1), g)


def ratchet(sec, n=6, g=0.35):
    for i in range(n):
        put(sfx, sec + i * 0.13, knack(1, 40 + i, 0.06), g)


def quill(sec, d=1.6, g=0.25):
    tt = t_(d)
    strokes = np.clip(np.sin(2 * np.pi * 3.1 * tt) + 0.3 * np.sin(2 * np.pi * 7.3 * tt), 0, 1)
    put(sfx, sec, fade(norm(bp(rng.standard_normal(len(tt)), 2500, 8000) * strokes)), g)


def stamp(sec, g=0.6):
    put(sfx, sec, boom(0.3, 200, 80), g)
    put(sfx, sec, knack(1, int(sec * 7), 0.06), g * 0.5)


# ---------- music: dark cinematic groove (D minor, 100 BPM) + distant muffled screams ----------
from scipy.signal import fftconvolve
t = np.arange(N) / SR
BPM = 100.0
beat = 60.0 / BPM
music = np.zeros(N)


def note_hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def pluck(freq, d=0.6, bright=0.5, seed=0):
    r = np.random.default_rng(seed)
    n = int(d * SR); p = max(2, int(SR / freq))
    buf = r.uniform(-1, 1, p) * bright
    out = np.zeros(n)
    for i in range(n):
        v = buf[i % p]
        out[i] = v
        buf[i % p] = 0.5 * (v + buf[(i + 1) % p]) * 0.996
    return out * np.exp(-np.linspace(0, 3, n))


def tone(freq, d, kind="saw", a=0.01, rel=0.2):
    tt = t_(d)
    ph = (freq * tt) % 1
    x = 2 * ph - 1 if kind == "saw" else np.sin(2 * np.pi * freq * tt)
    env = np.minimum(1, tt / a) * np.minimum(1, (d - tt) / rel).clip(0, 1)
    return x * env


# chord progression per bar (4 beats): Dm - Bb - Gm - A
prog = [(50, 53, 57), (46, 50, 53), (43, 46, 50), (45, 49, 52)]
bass = [38, 34, 31, 33]
start = 0.0
bar = 4 * beat
nbars = int(DUR / bar) + 1
pl_cache = {}
for b in range(nbars):
    t0 = start + b * bar
    ch = prog[b % 4]
    # low string bass: 8th-note ostinato
    for i in range(8):
        tb = t0 + i * beat / 2
        fq = note_hz(bass[b % 4] + (12 if i in (3, 7) else 0))
        put(music, tb, lp(tone(fq, beat / 2 * 0.9, "saw", 0.005, 0.08), 500), 0.28)
    # pad chord (whole bar)
    pad_ = sum(lp(tone(note_hz(m), bar, "saw", 0.4, 0.6), 1400) for m in ch) / 3
    put(music, t0, pad_, 0.16)
    # plucked arpeggio (16ths on top octave), from bar 2 on
    if b >= 1:
        arp = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 24]
        for i in range(8):
            m = arp[i % 4]
            if m not in pl_cache:
                pl_cache[m] = pluck(note_hz(m), 0.5, 0.6, m)
            put(music, t0 + i * beat / 2, pl_cache[m], 0.22)
    # drums: kick on 1 & 3, low tom fill end of every 2nd bar, hats on 8ths
    for i in (0, 2):
        put(music, t0 + i * beat, boom(0.45, 80, 38), 0.75)
    put(music, t0 + 1 * beat, boom(0.25, 180, 90) + 0.4 * hp(rng.standard_normal(int(0.25 * SR)), 1500) * np.exp(-np.linspace(0, 12, int(0.25 * SR))), 0.35)
    put(music, t0 + 3 * beat, boom(0.25, 180, 90) + 0.4 * hp(rng.standard_normal(int(0.25 * SR)), 1500) * np.exp(-np.linspace(0, 12, int(0.25 * SR))), 0.35)
    if b % 2 == 1:
        for j, tt_ in enumerate((3.5, 3.75)):
            put(music, t0 + tt_ * beat, boom(0.3, 130 - 20 * j, 60), 0.5)
    for i in range(8):
        h = hp(rng.standard_normal(int(0.04 * SR)), 7000) * np.exp(-np.linspace(0, 8, int(0.04 * SR)))
        put(music, t0 + i * beat / 2, h, 0.08 if i % 2 else 0.05)

# reverb IR for "far away" sounds
ir_n = int(1.6 * SR)
ir = rng.standard_normal(ir_n) * np.exp(-np.linspace(0, 7, ir_n))
ir = lp(ir, 3000); ir /= np.sqrt(np.sum(ir ** 2))
far = np.zeros(N)
# distant muffled screams / moans in the background, every ~3.5-6 s
ts_ = 2.0; si = 0
while ts_ < DUR - 2:
    kind = si % 3
    if kind == 0:
        x = formant_voice(1.4, 470, 340, 560, "a", 0.5, 0.25, 200 + si)
    elif kind == 1:
        x = formant_voice(1.8, 170, 120, 200, "o", 0.5, 0.3, 200 + si)
    else:
        x = formant_voice(1.1, 560, 420, 650, "ae", 0.45, 0.3, 200 + si)
    put(far, ts_, lp(x, 1100), 0.6)
    ts_ += 3.5 + (si * 1.7) % 2.5
    si += 1
far = fftconvolve(far, ir)[:N]
music += norm(far, 1.0) * 0.32
# eerie whisper-ish breath noise bed
breath_ = bp(rng.standard_normal(N), 600, 2500) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.13 * t)) ** 3
music += breath_ * 0.025
# quieter under the modern part, full again at the end
env = np.ones(N)
a, b = int((T["und_das"]) * SR), int(DUR * SR)
env[a:b] = 0.4
music *= env
music = norm(music, 0.3)


def stamp(sec, g=0.6):
    put(sfx, sec, boom(0.3, 200, 80), g)
    put(sfx, sec, knack(1, int(sec * 7), 0.06), g * 0.5)


def splat(sec, g=0.5, seed=0):
    r = np.random.default_rng(seed)
    d = 0.25; tt = t_(d)
    x = bp(r.standard_normal(len(tt)), 300, 3000) * np.exp(-tt / 0.05)
    put(sfx, sec, fade(norm(x)), g)
    put(sfx, sec, boom(0.15, 140, 60), g * 0.5)


def crowd_laugh(sec, d=2.0, g=0.3, n=6):
    for i in range(n):
        st = sec + i * d / n * 0.8
        x = formant_voice(0.9, 210 + 40 * (i % 3), 170, 260, "a", 0.4, 0.4, 300 + i)
        env = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 6.5 * t_(0.9)))
        put(sfx, st, x * env, g)


def chain_rattle(sec, d=0.8, g=0.35):
    for i in range(int(d / 0.07)):
        put(sfx, sec + i * 0.07 + rng.uniform(0, 0.03), clink(), g * rng.uniform(0.4, 1.0))


def murmur(sec, d=3.0, g=0.12):
    x = np.zeros(int(d * SR))
    for i in range(10):
        v = formant_voice(d, 140 + 20 * i, 130 + 15 * i, 160 + 20 * i, ["a", "o", "ae"][i % 3], 0.3, 0.5, 400 + i)
        x[:len(v)] += v
    put(sfx, sec, lp(fade(norm(x)), 1500), g)




def clang(sec, g=0.5, base=1.0, dec=0.5, seed=0):
    r = np.random.default_rng(seed)
    d = dec * 2.5; tt = t_(d)
    x = np.zeros(len(tt))
    for fr, a in ((180, 1.0), (437, 0.6), (893, 0.45), (1420, 0.3), (2210, 0.2)):
        x += a * np.sin(2 * np.pi * fr * base * r.uniform(0.98, 1.02) * tt) * np.exp(-tt / (dec * (1.2 - fr / 3000)))
    x += 0.6 * hp(r.standard_normal(len(tt)), 1500) * np.exp(-tt / 0.01)
    put(sfx, sec, fade(norm(x)), g)


def thud_inside(sec, g=0.5, seed=0):
    clang(sec, g * 0.7, 0.7, 0.35, seed)
    put(sfx, sec, boom(0.25, 110, 50), g)


def roar(sec, d=1.6, g=0.7, seed=0):
    tt = t_(d)
    f0 = 85 + 25 * np.sin(np.pi * np.clip(tt / d, 0, 1)) + 3 * np.sin(2 * np.pi * 6 * tt)
    ph = 2 * np.pi * np.cumsum(f0) / SR
    x = sum((1 / k) * np.sin(k * ph) for k in range(1, 30))
    x = x * (1 + 0.4 * rng.standard_normal(len(tt)) * 0.3)
    x = bp(x, 120, 1400) + 0.5 * bp(x, 500, 900)
    env = np.minimum(1, tt / 0.15) * np.minimum(1, (d - tt) / 0.4)
    x = np.tanh(2.5 * norm(x * env))
    put(scr, sec, norm(x), g)
    put(sfx, sec, boom(min(d, 1.0), 60, 35), g * 0.4)


def muffled_scream(sec, g=0.7, seed=0, d=1.2, peak=780):
    """scream from inside the metal belly: band-limited + metallic resonance."""
    x = hard_scream_wave(d, peak, seed, "a")
    x = bp(x, 300, 2600)
    tt = t_(len(x) / SR)
    ring = np.zeros(len(x))
    k = int(0.011 * SR)
    ring[k:] = x[:-k] * 0.5
    put(scr, sec, norm(x + ring), g)


def fire_bed(a, b, g=0.25):
    d = b - a; tt = t_(d)
    x = lp(rng.standard_normal(len(tt)), 700) * 0.5
    put(sfx, a, fade(norm(x), 0.3, 0.4), g)
    for i in range(int(d * 12)):
        put(sfx, a + rng.uniform(0, d), knack(1, int(rng.integers(1000)), 0.05), g * rng.uniform(0.2, 0.6))


def ignite(sec, g=0.6):
    put(sfx, sec, whoosh(0.7), g)
    put(sfx, sec, boom(0.6, 90, 40), g * 0.6)


def sizzle(sec, d=1.0, g=0.3):
    tt = t_(d)
    x = hp(rng.standard_normal(len(tt)), 3500) * (0.5 + 0.5 * (rng.random(len(tt)) > 0.6))
    put(sfx, sec, fade(norm(x) * np.minimum(1, tt / 0.3), 0.05, 0.3), g)


def lyre(sec, notes, g=0.3):
    for i, m in enumerate(notes):
        put(sfx, sec + i * 0.22, pluck(note_hz(m), 0.9, 0.6, i), g)


def pound_series(a, b, rate=0.26, g=0.5, seed=0):
    tt = a; i = 0
    while tt < b:
        thud_inside(tt, g * (0.7 + 0.3 * ((i * 7) % 3) / 2), seed + i)
        tt += rate * (0.85 + 0.3 * ((i * 5) % 4) / 3); i += 1


def hook_sound(t0, dur, seed=0):
    muffled_scream(t0, 1.0, seed + 1, 1.2, 820)
    muffled_scream(t0 + 1.25, 0.8, seed + 2, 0.9, 760)
    pound_series(t0 + 0.05, t0 + dur, 0.26, 0.55, seed + 10)
    fire_bed(t0, t0 + dur + 0.3, 0.25)
    sizzle(t0, dur, 0.15)




from scipy.signal import fftconvolve as _fc
def drum_roll(a, b, g=0.35, rate=11.0, seed=0):
    r = np.random.default_rng(seed)
    tt = a
    while tt < b:
        d = 0.08; x = bp(r.standard_normal(int(d * SR)), 150, 2500) * np.exp(-t_(d) / 0.02)
        put(sfx, tt, x, g * r.uniform(0.6, 1.0))
        put(sfx, tt, boom(0.08, 120, 80), g * 0.3)
        tt += 1 / rate * r.uniform(0.85, 1.15)


def wood_knock(sec, g=0.5):
    put(sfx, sec, knack(1, int(sec * 13), 0.08), g)
    put(sfx, sec, boom(0.18, 160, 90), g * 0.7)




muff = np.zeros(N)       # sounds heard from inside the grave (muffled, loud)
ir_t = t_(1.2)
ir_d = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 0.25); ir_d[0] = 5.0
S = lambda k: T[k] - 0.1


def breath(sec, n=3, g=0.15, rate=0.9, seed=0, gasp=False):
    r = np.random.default_rng(seed)
    for i in range(n):
        for k, (dd, f1, f2) in enumerate(((0.35 if gasp else 0.45, 500, 2200), (0.5, 300, 1400))):
            x = bp(r.standard_normal(int(dd * SR)), f1, f2) * np.sin(np.linspace(0, np.pi, int(dd * SR))) ** 2
            put(sfx, sec + i * rate + k * (0.32 if gasp else 0.45), x, g * (1.3 if (gasp and k == 0) else 1))


def stone_thud(sec, g=0.6, seed=0):
    r = np.random.default_rng(seed)
    x = lp(r.standard_normal(int(0.25 * SR)), 260) * np.exp(-t_(0.25) / 0.05)
    x += 0.8 * np.sin(2 * np.pi * r.uniform(60, 80) * t_(0.25)) * np.exp(-t_(0.25) / 0.07)
    put(muff, sec, norm(x), g)


def pound(a, b, rate=4.5, g=0.6, seed=0):
    i = 0; tt = a
    while tt < b:
        stone_thud(tt, g * (0.8 + 0.2 * (i % 2)), seed + i); tt += 1 / rate; i += 1


def stone_grind(sec, d=1.0, g=0.6):
    tt = t_(d)
    x = bp(rng.standard_normal(len(tt)), 80, 700) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 9 * tt)))
    x *= np.minimum(1, tt / 0.1) * np.minimum(1, (d - tt) / 0.1)
    put(muff, sec, norm(x), g)


def shovel_load(sec, g=0.5, seed=0, muffled=False):
    r = np.random.default_rng(seed)
    sc = bp(r.standard_normal(int(0.25 * SR)), 900, 4000) * np.exp(-t_(0.25) / 0.08)   # blade into dirt
    fall = lp(r.standard_normal(int(0.6 * SR)), 900 if not muffled else 300) * np.exp(-t_(0.6) / 0.2)
    put(muff, sec, sc if not muffled else lp(sc, 500), g * 0.6)
    put(muff, sec + 0.35, fall, g)


def ladder_steps(a, b, g=0.4):
    tt = a
    while tt < b:
        wood_knock(tt, g); creak(tt + 0.05, 0.25, g * 0.4, 160); tt += 0.38


def flame_sputter(sec, d=1.0, g=0.3):
    r = np.random.default_rng(5)
    for i in range(int(d * 18)):
        c = bp(r.standard_normal(int(0.02 * SR)), 1500, 6000) * np.exp(-t_(0.02) / 0.005)
        put(sfx, sec + r.uniform(0, d), c, g * r.uniform(0.3, 1))


def item_pop(sec, f0=880, g=0.35):
    tt = t_(0.35)
    x = (np.sin(2 * np.pi * f0 * tt) + 0.4 * np.sin(2 * np.pi * f0 * 2 * tt)) * np.exp(-tt / 0.09)
    put(sfx, sec, x, g)


def tinnitus(a, b, g=0.05):
    tt = t_(b - a)
    x = np.sin(2 * np.pi * 6200 * tt) * np.minimum(1, tt / 0.3) * np.minimum(1, (b - a - tt) / 0.3)
    put(sfx, a, x, g)



bz = np.zeros(N)


def buzz(a, b, n=1.0, g=0.3, seed=0, wasp=False):
    """fly / wasp drone: many detuned saw-ish buzzers with flutter."""
    d = b - a
    if d <= 0:
        return
    r = np.random.default_rng(seed); tt = t_(d)
    x = np.zeros(len(tt))
    m = max(1, int(min(n, 14)))
    for i in range(m):
        f0 = r.uniform(150, 230) if wasp else r.uniform(190, 330)
        fm = f0 * (1 + 0.04 * np.sin(2 * np.pi * r.uniform(2, 6) * tt + r.uniform(0, 6)))
        ph = 2 * np.pi * np.cumsum(fm) / SR
        v = np.sign(np.sin(ph)) * 0.4 + np.sin(2 * ph) * 0.3 + np.sin(3 * ph) * 0.2
        am = 0.5 + 0.5 * np.sin(2 * np.pi * r.uniform(0.3, 1.5) * tt + r.uniform(0, 6))   # flies passing by
        x += v * am
    x = bp(x, 180, 4000 if not wasp else 2500)
    put(bz, a, fade(norm(x), 0.15, 0.2), g)


def squelch(sec, g=0.35, seed=0):
    r = np.random.default_rng(seed); d = 0.35; tt = t_(d)
    f = 300 + 500 * np.exp(-tt / 0.08)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.1) + 0.3 * lp(r.standard_normal(len(tt)), 900) * np.exp(-tt / 0.06)
    put(sfx, sec, norm(x), g)


def gulp(sec, n=4, g=0.4, seed=0):
    for i in range(n):
        squelch(sec + i * 0.28, g, seed + i)


def retch(sec, g=0.5, seed=0):
    r = np.random.default_rng(seed); d = 0.7; tt = t_(d)
    f0 = 120 + 40 * np.sin(2 * np.pi * 3 * tt)
    x = np.sin(2 * np.pi * np.cumsum(f0) / SR) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 9 * tt)))
    x = bp(x + 0.6 * r.standard_normal(len(tt)), 200, 1800) * np.minimum(1, tt / 0.05) * np.exp(-tt / 0.35)
    put(sfx, sec, norm(x), g)


def lapping(a, b, g=0.15):
    d = b - a; tt = t_(d)
    x = bp(rng.standard_normal(len(tt)), 300, 1500) * (0.3 + 0.7 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.6 * tt)) ** 4)
    put(sfx, a, fade(norm(x), 0.3, 0.3), g)


def wet_squirm(a, b, g=0.15):
    r = np.random.default_rng(3); tt = a
    while tt < b:
        squelch(tt, g * r.uniform(0.3, 1), int(tt * 100)); tt += r.uniform(0.08, 0.25)


def flatline(sec, d=1.5, g=0.25):
    tt = t_(d)
    put(sfx, sec, np.sin(2 * np.pi * 1000 * tt) * np.minimum(1, tt / 0.02) * np.minimum(1, (d - tt) / 0.2), g)


def beep(sec, g=0.2):
    tt = t_(0.12)
    put(sfx, sec, np.sin(2 * np.pi * 1000 * tt) * np.exp(-tt / 0.06), g)


def brush(sec, d=1.0, g=0.3):
    tt = t_(d)
    x = bp(rng.standard_normal(len(tt)), 1500, 6000) * (0.5 + 0.5 * np.sin(2 * np.pi * 5 * tt)) ** 2
    put(sfx, sec, fade(x, 0.05, 0.1), g)




def uw_bed(a, b, g=0.5):
    """underwater pressure: deep filtered rumble + slow swirl."""
    d = b - a; tt = t_(d)
    x = lp(rng.standard_normal(len(tt)), 180) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.4 * tt))
    x += 0.4 * bp(rng.standard_normal(len(tt)), 200, 600) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.23 * tt)) ** 2
    put(muff, a, fade(norm(x), 0.15, 0.3), g)


def blub(sec, g=0.3, seed=0):
    r = np.random.default_rng(seed)
    d = r.uniform(0.04, 0.09); tt = t_(d)
    f0 = r.uniform(300, 900)
    x = np.sin(2 * np.pi * np.cumsum(f0 * (1 + 2.2 * tt / d)) / SR) * np.sin(np.pi * tt / d)
    put(sfx, sec, x, g)


def bubble_stream(a, b, rate=14, g=0.25, seed=0):
    r = np.random.default_rng(seed); tt = a; i = 0
    while tt < b:
        blub(tt, g * r.uniform(0.4, 1.0), seed + i); tt += r.exponential(1 / rate); i += 1


def big_splash(sec, g=0.9):
    x = hp(rng.standard_normal(int(0.9 * SR)), 900) * np.exp(-t_(0.9) / 0.22)
    put(sfx, sec, x, g)
    put(sfx, sec, boom(0.8, 70, 30), g * 0.7)
    bubble_stream(sec + 0.1, sec + 0.9, 40, 0.3, int(sec * 10))


def uw_scream(sec, g=0.8, seed=0, d=1.1, peak=760):
    x = hard_scream_wave(d, peak, seed, "o")
    x = lp(x, 900)
    tt = t_(len(x) / SR)
    x *= 0.7 + 0.3 * np.sin(2 * np.pi * 7 * tt)
    put(muff, sec, norm(x), g)
    bubble_stream(sec, sec + d, 30, 0.35, seed + 99)


def cough(sec, n=3, g=0.6, seed=0):
    r = np.random.default_rng(seed)
    for i in range(n):
        d = 0.18; tt = t_(d)
        x = bp(r.standard_normal(len(tt)), 250, 2200) * np.exp(-tt / 0.05) * (1 + 0.6 * np.sin(2 * np.pi * 140 * tt))
        put(sfx, sec + i * r.uniform(0.22, 0.32), norm(x), g * r.uniform(0.7, 1.0))
        put(sfx, sec + i * 0.28 + 0.05, hp(r.standard_normal(int(0.2 * SR)), 2500) * np.exp(-t_(0.2) / 0.05), g * 0.25)   # water spray


def sea_waves(a, b, g=0.2):
    d = b - a; tt = t_(d)
    x = bp(rng.standard_normal(len(tt)), 200, 2500) * (0.35 + 0.65 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.18 * tt + 1)) ** 2)
    put(sfx, a, fade(norm(x), 0.3, 0.3), g)


def crowd_roar(sec, d=3.0, g=0.3, seed=0):
    r = np.random.default_rng(seed)
    x = np.zeros(int(d * SR))
    for i in range(8):
        v = formant_voice(d, 180 + 25 * i, 160 + 20 * i, 220 + 30 * i, ["a", "o", "ae"][i % 3], 0.4, 0.8, 600 + seed + i)
        x[:len(v)] += v[:len(x)]
    x += 0.5 * bp(r.standard_normal(len(x)), 300, 2500)
    put(sfx, sec, fade(norm(x), 0.3, 0.6), g)





def laugh(sec, d=2.0, g=0.3, seed=0):
    r = np.random.default_rng(seed)
    x = np.zeros(int(d * SR)); tt = t_(d)
    for i in range(7):
        v = formant_voice(d, 200 + 30 * i, 170 + 25 * i, 240 + 35 * i, ["a", "ae", "a"][i % 3], 0.4, 0.8, 900 + seed + i)
        am = (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * r.uniform(4.5, 6.5) * tt + r.uniform(0, 6)))) * np.exp(-0.4 * tt)
        x[:len(v)] += (v[:len(x)] * am[:len(v)])
    x += 0.25 * bp(r.standard_normal(len(x)), 400, 3000)
    put(sfx, sec, fade(norm(x), 0.05, 0.5), g)


def winch(sec, n=8, g=0.35, step=0.11):
    for i in range(n):
        put(sfx, sec + i * step, boom(0.05, 420, 220) + 0.5 * hp(rng.standard_normal(int(0.05 * SR)), 2000) * np.exp(-np.linspace(0, 10, int(0.05 * SR))), g)
    creak(sec, n * step, g * 0.8, 85)


def ship_creak(a, b, g=0.2, seed=0):
    r = np.random.default_rng(seed); t = a
    while t < b:
        creak(t, r.uniform(0.5, 1.1), g * r.uniform(0.6, 1), r.uniform(70, 120)); t += r.uniform(1.2, 2.4)


def waves(a, b, g=0.25):
    sea_waves(a, b, g)


def rope_pull(sec, n=5, g=0.3, step=0.22):
    for i in range(n):
        put(sfx, sec + i * step, whoosh(0.18), g * 0.6)
        creak(sec + i * step, 0.15, g, 160)


# ======== extra realism layer ========
def drips(a, b, rate=3.0, g=0.18, seed=0):
    r = np.random.default_rng(seed); t = a
    while t < b:
        d = 0.08; tt = t_(d); f = r.uniform(900, 1800)
        x = np.sin(2 * np.pi * f * (1 + 2 * np.exp(-tt / 0.01)) * tt) * np.exp(-tt / 0.02)
        put(sfx, t, x, g * r.uniform(0.5, 1)); t += r.exponential(1 / rate)


def wind(a, b, g=0.12, seed=0):
    r = np.random.default_rng(seed); d = b - a; tt = t_(d)
    x = bp(r.standard_normal(len(tt)), 150, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.3 * tt))
    put(sfx, a, fade(norm(x), 0.5, 0.5), g)


def steps(a, n, g=0.3, step=0.3, seed=0):
    r = np.random.default_rng(seed)
    for i in range(n):
        put(sfx, a + i * step + r.uniform(-0.03, 0.03), boom(0.12, 150, 70) + 0.3 * bp(r.standard_normal(int(0.12 * SR)), 800, 3000) * np.exp(-np.linspace(0, 8, int(0.12 * SR))), g)


def bell(sec, g=0.15, f=330):
    d = 3.0; tt = t_(d)
    x = sum(a * np.sin(2 * np.pi * f * m * tt) * np.exp(-tt / (1.6 / m)) for a, m in ((1, 1), (0.6, 2.01), (0.4, 2.76), (0.25, 4.1)))
    put(sfx, sec, norm(x), g)


def jeer(sec, d=1.5, g=0.3, seed=0):
    """crowd shouting / booing"""
    x = np.zeros(int(d * SR))
    for i in range(6):
        v = formant_voice(d, 230 + 40 * i, 180 + 30 * i, 300 + 40 * i, ["o", "a", "ae"][i % 3], 0.6, 0.5, 700 + seed + i)
        x[:len(v)] += v[:len(x)] * (0.6 + 0.4 * np.sin(2 * np.pi * (1.5 + i * 0.3) * t_(d)[:len(v)] + i))
    put(sfx, sec, fade(norm(x), 0.1, 0.4), g)



# ---- hook: dragged under the hull ----
uw_bed(0.0, T["wie"] - 0.1, 0.6)
bubble_stream(0.0, T["wie"] - 0.2, 18, 0.45, 1)
uw_scream(0.03, 0.85, 2, 1.2, 800)
heartbeat(0.1, 6, 0.55)
big_splash(0.0, 0.6)
rope_pull(0.2, 6, 0.3)
put(sfx, T["ziehen0"], boom(0.7, 70, 35), 0.55)
put(sfx, T["schiff0"], boom(0.9, 50, 25), 0.5)
ship_creak(0.3, T["wie"], 0.2, 3)
put(sfx, T["wasser0"], sub_drop(1.0), 0.55)
for i in range(5):
    blub(T["wasser0"] + 0.1 + i * 0.13, 0.35, 10 + i)
put(sfx, T["seil0"], whoosh(0.5), 0.45)
# question / sea
put(sfx, T["wie"], riser(1.8, 200, 1200), 0.12)
waves(T["wie"], T["eiskaltes"], 0.25)
ship_creak(T["wie"], T["eiskaltes"], 0.25, 4)
wind(T["auf"] - 0.3, T["eiskaltes"], 0.14, 5)
bell(T["auf"] + 0.3, 0.15, 520)
# deck: captain + sailor
steps(T["du"] - 0.2, 6, 0.3, 0.3, 6)
murmur(T["du"], T["meer"] - T["du"], 0.1)
stamp(T["gehorcht"] - 0.05, 0.9)
put(sfx, T["gehorcht"], boom(0.6, 70, 35), 0.45)
# binding + rope under the ship
for i in range(4):
    creak(T["fesseln"] + i * 0.25, 0.2, 0.3, 200)
chain_rattle(T["haende"], 0.6, 0.25)
rope_pull(T["seil1"], 8, 0.3, 0.3)
put(sfx, T["seil1"], riser(2.5, 150, 900), 0.15)
# crew + push
jeer(T["die"], 1.6, 0.3, 7)
laugh(T["mannschaft"] + 0.3, 1.2, 0.3, 8)
scream(T["stossen"] + 0.2, 0.6, 9, 1.0, 460)
put(sfx, T["stossen"], whoosh(0.6), 0.6)
crowd_roar(T["meer"] - 0.2, 1.2, 0.3, 10)
big_splash(T["meer"] - 0.05, 1.0)
put(sfx, T["meer"], sub_drop(1.1), 0.6)
# underwater drag
uw_bed(T["eiskaltes"] - 0.1, T["auf2"], 0.6)
bubble_stream(T["eiskaltes"], T["auf2"], 20, 0.45, 11)
heartbeat(T["eiskaltes"], 9, 0.6)
put(sfx, T["rumpf"], boom(0.8, 60, 30), 0.6)
for i in range(6):
    put(sfx, T["rumpf"] + 0.3 + i * 0.35, boom(0.2, 120, 70) + 0.4 * hp(rng.standard_normal(int(0.2 * SR)), 2500) * np.exp(-np.linspace(0, 9, int(0.2 * SR))), 0.35)
uw_scream(T["muscheln"] + 0.2, 0.8, 12, 1.0, 820)
put(sfx, T["messer"], whoosh(0.3), 0.35)
uw_scream(T["luft"], 0.85, 13, 1.1, 840)
# count 10/20/30: heartbeat louder, ticking
for key in ("zehn", "zwanzig", "dreissig"):
    put(sfx, T[key], boom(0.6, 60, 30), 0.55)
    for i in range(4):
        tick(T[key] + 0.25 * i, 0.25)
heartbeat(T["dreissig"] - 0.2, 4, 0.8)
put(sfx, T["herz"], sub_drop(0.8), 0.4)
# hauled up
big_splash(T["auf2"] + 0.6, 0.7)
drips(T["auf2"] + 0.8, T["und_der"], 6, 0.22, 14)
breath(T["hoch"], 4, 0.45, 1.4, 15, gasp=True)
cough(T["keuchst"] + 0.4, 3, 0.45, 16)
jeer(T["hoch"] + 0.2, 1.2, 0.3, 17)
put(sfx, T["brennt"], boom(0.5, 70, 35), 0.35)
# captain: once more
waves(T["und_der"], T["viele"], 0.2)
ship_creak(T["und_der"], T["viele"], 0.25, 18)
scream(T["noch"] + 0.1, 0.3, 19, 0.6, 300)
stamp(T["noch"] - 0.05, 0.9)
put(sfx, T["noch"], boom(0.8, 55, 28), 0.6)
crowd_roar(T["noch"] + 0.2, 1.0, 0.35, 20)
# death
uw_bed(T["viele"] - 0.1, T["und_das"], 0.45)
for i in range(4):
    blub(T["viele"] + 0.4 + i * 0.5, 0.3 - 0.05 * i, 21 + i)
heartbeat(T["viele"], 3, 0.4)
flatline(T["ertranken"] + 0.3, 1.0, 0.18)
# twist
put(sfx, T["und_das"], sub_drop(0.9), 0.45)
waves(T["und_das"], DUR, 0.22)
ship_creak(T["und_das"], DUR, 0.2, 22)
wind(T["und_das"], DUR, 0.1, 23)
put(sfx, T["wirklich"], boom(0.6, 70, 35), 0.4)
put(sfx, T["marine"], boom(0.5, 80, 40), 0.3)
stamp(T["kielholen"] - 0.05, 1.0)
put(sfx, T["kielholen"], boom(0.9, 55, 28), 0.7)
# camera whooshes
for key in ["wie", "auf", "du", "fesseln", "die", "eiskaltes", "zehn", "auf2", "und_der", "viele", "und_das", "man"]:
    put(sfx, T[key] - 0.2, whoosh(0.35), 0.28)
# loop tail
big_splash(T["loop"], 0.6)
uw_scream(T["loop"] + 0.05, 0.7, 30, 0.7, 800)

# ======== MORE screams & struggle underwater (user request) ========
def thrash(sec, g=0.4, seed=0):
    """muffled body hitting water / hull + bubble burst"""
    r = np.random.default_rng(seed); d = 0.35; tt = t_(d)
    x = lp(r.standard_normal(len(tt)), 900) * np.exp(-tt / 0.08) + 0.6 * boom(d, 90, 50)[:len(tt)]
    put(sfx, sec, norm(x), g)
    blub(sec + 0.05, g * 0.8, seed + 100)


def gurgle(sec, d=0.8, g=0.4, seed=0):
    r = np.random.default_rng(seed); t = sec
    while t < sec + d:
        blub(t, g * r.uniform(0.6, 1.0), int(r.integers(1000))); t += r.uniform(0.05, 0.12)


# hook: constant panic
for i, ts in enumerate([0.05, 1.1, 2.2, 3.3]):
    uw_scream(ts, 0.95, 200 + i, 1.0, 780 + 30 * i)
for i in range(10):
    thrash(0.2 + i * 0.42, 0.35, 210 + i)
gurgle(0.6, 1.2, 0.35, 220); gurgle(2.8, 1.0, 0.35, 221)
# overboard: sailor screams while falling
scream(T["stossen"] + 0.1, 0.9, 230, 1.2, 520)
scream(T["meer"] - 0.3, 0.7, 231, 0.6, 560)
# dragged under the hull: screams every ~1.1 s, thrashing, choking
tc = T["eiskaltes"] - 0.05; k = 0
while tc < T["auf2"] - 0.3:
    uw_scream(tc, 0.9, 240 + k, 0.9 + 0.2 * (k % 2), 760 + 40 * (k % 3)); tc += 1.05; k += 1
for i in range(int((T["auf2"] - T["eiskaltes"]) / 0.33)):
    thrash(T["eiskaltes"] + 0.1 + i * 0.33, 0.22, 270 + i)
gurgle(T["luft"], 1.4, 0.45, 300); gurgle(T["dreissig"], 1.2, 0.5, 301)
for key in ("zehn", "zwanzig", "dreissig"):
    uw_scream(T[key] + 0.35, 1.0, 310 + len(key), 1.0, 820)
# hauled up: screaming for air
scream(T["auf2"] + 0.7, 0.8, 320, 1.0, 480)
scream(T["keuchst"] - 0.1, 0.5, 321, 0.7, 430)
# "noch einmal": sailor begs/screams, then dragged again
scream(T["noch"] + 0.5, 0.85, 322, 1.2, 540)
big_splash(T["viele"] - 0.25, 0.6)
uw_scream(T["viele"] - 0.1, 0.9, 323, 1.2, 800)
gurgle(T["viele"] + 0.3, 1.5, 0.35, 324)
# crew roars above
crowd_roar(T["auf2"] + 0.5, 1.4, 0.3, 325)
jeer(T["und_der"], 1.2, 0.3, 326)

# ======== crew hauling the rope ========
def heave(sec, g=0.35, seed=0):
    """group grunt 'HO!' of several sailors"""
    r = np.random.default_rng(seed); d = 0.32; tt = t_(d)
    x = np.zeros(len(tt))
    for i in range(5):
        f0 = r.uniform(110, 170) * (1 + 0.25 * tt / d)
        ph = 2 * np.pi * np.cumsum(f0) / SR
        x += np.sign(np.sin(ph)) * 0.5 + np.sin(2 * ph) * 0.3
    x = lp(x + 0.4 * r.standard_normal(len(tt)), 1100)
    x *= np.minimum(1, tt / 0.03) * np.exp(-tt / 0.14)
    put(sfx, sec, norm(x), g)
    put(sfx, sec, boom(0.25, 90, 50), g * 0.5)


def haul_seq(a, b, period=0.75, g=0.32, seed=0):
    k = 0; t0 = a
    while t0 < b:
        heave(t0, g, seed + k)
        creak(t0 + 0.05, 0.3, g * 0.9, 140 + 20 * (k % 3))
        put(sfx, t0 + 0.08, whoosh(0.25), g * 0.5)
        t0 += period; k += 1


haul_seq(T["seil1"] + 0.2, T["die"] - 0.2, 0.8, 0.22, 400)
haul_seq(T["eiskaltes"] + 0.3, T["auf2"] + 1.2, 0.75, 0.24, 420)
haul_seq(T["rumpf"] - 0.05, T["muscheln"] - 0.1, 0.45, 0.38, 460)   # ZIEHT! shot
crowd_roar(T["rumpf"], max(1.0, T["muscheln"] - T["rumpf"]), 0.3, 470)
steps(T["rumpf"], 6, 0.3, 0.18, 471)
haul_seq(T["noch"] + 0.6, T["viele"] + 2.5, 0.75, 0.2, 480)

muff = _fc(muff, ir_d)[:N] * 0.2 + muff
muff = norm(muff, 0.9)

sfx = norm(sfx, 0.7)

# ---------- voice + ducking ----------
sr, v = wavfile.read(voice_path)
v = v.astype(np.float64) / 32768.0
if v.ndim > 1:
    v = v.mean(1)
assert sr == SR, sr
voice = np.zeros(N)
voice[:min(N, len(v))] = v[:N]
# level whispered passages up (slow gain riding, no clipping: limited to x3)
_k = int(0.5 * SR)
_env = np.sqrt(np.convolve(voice ** 2, np.ones(_k) / _k, mode="same")) + 1e-6
_tgt = np.percentile(_env[_env > 0.01], 70)
_g = np.clip(_tgt / _env, 1.0, 3.0)
_g[_env < 0.004] = 1.0
_g = np.convolve(_g, np.ones(_k) / _k, mode="same")
voice = voice * _g
voice = voice / max(1.0, np.abs(voice).max() / 0.95)
envv = np.abs(voice)
k = int(0.15 * SR)
envv = np.convolve(envv, np.ones(k) / k, mode="same")
duck = 1 - 0.45 * np.clip(envv / (envv.max() * 0.25), 0, 1)

scr = norm(scr, 0.95)
duck2 = 1 - 0.72 * np.clip(envv / (envv.max() * 0.2), 0, 1)
k2 = int(0.05 * SR)
duck2 = np.convolve(duck2, np.ones(k2) / k2, mode="same")
BZG = 0.7
mix = voice * 1.8 + music * duck * 1.1 + sfx * 0.78 * duck2 + scr * 1.25 * duck2 + muff * 0.8 * (0.4 + 0.6 * duck2) + bz * BZG * duck
mix = mix[:int(DUR * SR)]
mix = mix * 0.42          # headroom: no saturation on the voice
mix = np.tanh(mix)
mix = mix / np.abs(mix).max() * 0.89
wavfile.write(out_path, SR, (mix * 32767 * 0.95).astype(np.int16))
print("ok", out_path)
