"""Remove pauses between words: keep at most KEEP s of each gap, then speed up by TEMPO.
usage: tighten.py raw48.wav words_raw.json out_off.wav words_off.json TEMPO"""
import sys, json, subprocess, numpy as np
from scipy.io import wavfile
src, wj, out, wout, tempo = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5])
sr, x = wavfile.read(src); x = x.astype(np.float32)
W = json.load(open(wj)); KEEP = 0.09; XF = int(0.012 * sr)
segs = []; shift = []; cur = 0.0; removed = 0.0
cuts = []
win = int(0.01 * sr); xs = x / 32768.0
rms = np.array([np.sqrt(np.mean(xs[i:i + win] ** 2)) for i in range(0, len(xs) - win, win)])
db = 20 * np.log10(rms + 1e-9); thr = -40
i = 0; n = len(db)
while i < n:
    if db[i] < thr:
        j = i
        while j < n and db[j] < thr: j += 1
        a, b = i * 0.01, j * 0.01
        if i > 0 and b - a > KEEP + 0.04:
            cuts.append((a + KEEP * 0.5, b - KEEP * 0.5))
        i = j
    else:
        i += 1
pieces = []; pos = 0.0
for a, b in cuts:
    pieces.append((pos, a)); pos = b
pieces.append((pos, len(x) / sr))
y = np.zeros(0, np.float32)
for s, e in pieces:
    seg = x[int(s * sr):int(e * sr)].copy()
    if len(y) >= XF and len(seg) >= XF:
        r = np.linspace(0, 1, XF)
        y[-XF:] = y[-XF:] * (1 - r) + seg[:XF] * r
        seg = seg[XF:]
    y = np.concatenate([y, seg])
def remap(t):
    off = 0.0
    for a, b in cuts:
        if t >= b: off += (b - a) - XF / sr
        elif t > a: return remap(a)
    return (t - off) / tempo
wavfile.write("/tmp/_tight.wav", sr, np.clip(y, -32768, 32767).astype(np.int16))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "/tmp/_tight.wav", "-af", "atempo=%s" % tempo, "-ar", "48000", "-ac", "1", out], check=True)
O = [{"w": w["w"], "t": round(remap(w["t"]), 3), "e": round(remap(w["e"]), 3)} for w in W]
for i in range(len(O) - 1):
    O[i]["e"] = max(O[i]["e"], min(O[i + 1]["t"], O[i]["t"] + 0.12))
json.dump(O, open(wout, "w"), ensure_ascii=False)
print("dur %.2f" % (len(y) / sr / tempo), "cuts", len(cuts))
