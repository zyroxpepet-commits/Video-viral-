"""Dark sound design for Die Streckbank: drone music + SFX on cues, mixed under the voice."""
import sys, json, subprocess
import numpy as np
from scipy.io import wavfile
sys.path.insert(0, sys.argv[1] + "/v3"); sys.path.insert(0, sys.argv[1] + "/v4")
from sfxlib import SR, t_, bp, hp, lp, norm, fade, whoosh, boom, knack, riser, clink, rumble, crash
from sfx4 import sub_drop, impact

cues = json.load(open(sys.argv[2]))
T = cues["T"]
voice_path, out_path = sys.argv[3], sys.argv[4]
DUR = 64.0
N = int(DUR * SR) + SR
rng = np.random.default_rng(5)


def put(buf, sec, x, g=1.0):
    s = int(sec * SR)
    if s < 0:
        x = x[-s:]; s = 0
    e = min(len(buf), s + len(x))
    buf[s:e] += x[:e - s] * g


# ---------- music: dark drone + slow pulse ----------
t = np.arange(N) / SR
music = np.zeros(N)
for fq, a in ((36.71, 0.5), (73.42, 0.35), (110.0, 0.18), (146.83, 0.08), (73.9, 0.25)):
    ph = np.cumsum(fq * (1 + 0.002 * np.sin(2 * np.pi * 0.07 * t))) / SR
    saw = 2 * (ph % 1) - 1
    music += a * saw
music = lp(music, 420)
music *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.05 * t) ** 2
# low pulse (taiko-like) every 1.2 s from the law shot on
pulse = np.zeros(N)
p = T["zuerst"]
while p < T["und_heute"] - 0.5:
    put(pulse, p, boom(0.5, 90, 40), 0.35)
    p += 1.2
music += pulse
# eerie high pad
pad = 0.05 * np.sin(2 * np.pi * 587.33 * t + 2 * np.sin(2 * np.pi * 0.3 * t)) + 0.04 * np.sin(2 * np.pi * 880 * t)
music += lp(pad, 2500) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.11 * t))
# lift music for the modern part, darker again at the end
env = np.ones(N)
a, b = int(T["und_heute"] * SR), int(T["folge"] * SR)
env[a:b] = 0.55
music *= env
music = norm(music, 0.25)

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


def scream(sec, g=0.6, seed=0, d=1.3, f0=420):
    put(sfx, sec, formant_voice(d, f0 * 0.85, f0 * 0.7, f0 * 1.25, "a", 0.45, 0.2, seed), g)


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


put(sfx, 0.1, whoosh(0.3, False), 0.5)
creak(0.15, 0.5, 0.5)
bone_hit(0.65, 0.9)
scream(0.68, 0.8, 1, 1.3, 430)
for k in ("hexerei", "diebstahl", "mord"):
    stamp(T[k], 0.55)
put(sfx, T["egal"] - 0.3, riser(0.4, 100, 600), 0.15)
put(sfx, T["egal"], boom(0.5, 90, 40), 0.5)
paper(T["gestaendnis1"] - 0.3, 0.6, 0.4)
quill(T["gestaendnis1"] + 0.2, 0.8, 0.2)
for i in range(5):
    put(sfx, T["werkzeuge"] + 0.1 + i * 0.5, clink(), 0.2)
put(sfx, T["territion"] - 0.1, whoosh(0.3), 0.3)
put(sfx, T["territion"], boom(0.4, 120, 50), 0.45)
whimper(T["viele"] + 0.3, 0.25, 30)
put(sfx, T["dann_kommt"] - 0.4, riser(0.9, 90, 900), 0.2)
put(sfx, T["streckbank"], impact(), 0.75)
put(sfx, T["streckbank"] + 0.05, sub_drop(1.2), 0.5)
for i in range(4):
    put(sfx, T["haende"] + 0.2 + i * 0.22, knack(1, 60 + i, 0.06), 0.3)
    put(sfx, T["fuesse"] + 0.1 + i * 0.22, knack(1, 70 + i, 0.06), 0.3)
put(sfx, T["fest"], whoosh(0.2), 0.25)
creak(T["dann_dreht"] + 0.4, 1.1, 0.4)
ratchet(T["walze"], 6, 0.3)
creak(T["langsam"] + 0.2, 1.2, 0.35, 80)
for k in ("umdr1", "umdr2"):
    creak(T[k] - 0.1, 0.9, 0.5, 105)
    ratchet(T[k], 4, 0.35)
    put(sfx, T[k] + 0.05, boom(0.35, 110, 45), 0.4)
groan(T["umdr1"] + 0.3, 0.5, 2, 1.0)
groan(T["umdr2"] + 0.25, 0.6, 3, 1.1)
heartbeat(T["deine_m"] - 0.2, 4, 0.55)
put(sfx, T["muskeln"], rumble(1.2), 0.25)
scream(T["reissen"] + 0.05, 0.55, 4, 0.9, 390)
for ti, s in cues["impacts"]:
    if s == 1.0:
        bone_hit(ti, 1.0)
        scream(ti + 0.03, 0.8, int(ti), 1.4, 410 + int(ti) % 3 * 25)
creak(T["gelenken"], 0.8, 0.35, 90)
put(sfx, T["und_neben"], whoosh(0.3), 0.25)
quill(T["schreiber"] + 0.3, 2.4, 0.3)
paper(T["notiert"] + 0.2, 0.5, 0.3)
put(sfx, T["schreist"] + 0.05, formant_voice(0.6, 380, 300, 470, "a", 0.5, 0.25, 41), 0.4)
put(sfx, T["schreist"] + 0.75, formant_voice(0.5, 360, 280, 420, "o", 0.5, 0.25, 42), 0.35)
put(sfx, T["aber"] - 0.1, sub_drop(1.2), 0.5)
heartbeat(T["aber"] + 0.3, 3, 0.7)
whimper(T["aber"] + 0.8, 0.3, 50)
paper(T["ein_g"], 0.5, 0.35)
stamp(T["reichte"], 0.7)
put(sfx, T["am"], whoosh(0.4), 0.3)
put(sfx, T["freiwillig"], boom(0.3, 160, 70), 0.4)
put(sfx, T["widerrufen"] + 0.2, riser(1.0, 80, 700), 0.2)
put(sfx, T["vorne"] - 0.35, whoosh(0.5, False), 0.5)
creak(T["vorne"], 0.9, 0.45)
groan(T["vorne"] + 0.4, 0.45, 60, 1.0)
alarm(T["und_heute"] + 0.1, 2, 0.18)
for i in range(8):
    tick(T["warten"] + 0.2 + i * 0.12, 0.22)
put(sfx, T["folter2"], impact(), 0.5)
put(sfx, T["jetzt"], whoosh(0.4), 0.35)
put(sfx, T["folge"] - 0.1, riser(0.6, 150, 1200), 0.15)
put(sfx, T["naechstes"], impact(), 0.6)

sfx = norm(sfx, 0.7)

# ---------- voice + ducking ----------
sr, v = wavfile.read(voice_path)
v = v.astype(np.float64) / 32768.0
if v.ndim > 1:
    v = v.mean(1)
assert sr == SR, sr
voice = np.zeros(N)
voice[:min(N, len(v))] = v[:N]
envv = np.abs(voice)
k = int(0.15 * SR)
envv = np.convolve(envv, np.ones(k) / k, mode="same")
duck = 1 - 0.55 * np.clip(envv / (envv.max() * 0.25), 0, 1)
mix = voice * 1.0 + music * duck * 0.9 + sfx * 0.55
mix = mix[:int(DUR * SR)]
mix = np.tanh(mix * 1.1) / np.tanh(1.1)
wavfile.write(out_path, SR, (mix * 32767 * 0.95).astype(np.int16))
print("ok", out_path)
