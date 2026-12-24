"""Decode the user's MP3 with Parakeet (sherpa-onnx), chunked at silences.

usage: python3 -I asr_probe.py MODEL_DIR WAV16K OUT_JSON
Writes tokens (with absolute timestamps), chunk list and the pause list.
"""
import sys, json
import numpy as np
from scipy.io import wavfile
import sherpa_onnx

model_dir, wav_path, out_json = sys.argv[1], sys.argv[2], sys.argv[3]

sr, x = wavfile.read(wav_path)
assert sr == 16000, sr
x = x.astype(np.float32) / 32768.0
dur = len(x) / sr

# ---- energy envelope (20 ms window, 10 ms hop)
win, hop = int(0.02 * sr), int(0.01 * sr)
n = 1 + (len(x) - win) // hop
env = np.empty(n, np.float32)
for i in range(n):
    seg = x[i * hop:i * hop + win]
    env[i] = 10 * np.log10(np.mean(seg * seg) + 1e-12)
p = np.percentile(env, [5, 10, 25, 50, 75, 90, 99])
print('env dB percentiles 5/10/25/50/75/90/99:', np.round(p, 1))
# threshold: midway between low cluster and speech level
lo, hi = np.percentile(env, 8), np.percentile(env, 92)
thr = lo + 0.30 * (hi - lo)
print('silence threshold dB: %.1f (lo %.1f hi %.1f)' % (thr, lo, hi))
sil = env < thr

# pauses >= 0.10 s
pauses = []
i = 0
while i < n:
    if sil[i]:
        j = i
        while j < n and sil[j]:
            j += 1
        if (j - i) * 0.01 >= 0.10:
            pauses.append((i * 0.01, j * 0.01 + 0.01))
        i = j
    else:
        i += 1
print('pauses >= 0.10 s:', len(pauses))
first_speech = next(i for i in range(n) if not sil[i]) * 0.01
last_speech = (n - 1 - next(i for i in range(n) if not sil[n - 1 - i])) * 0.01
print('first speech %.2f  last speech %.2f  duration %.2f' % (first_speech, last_speech, dur))

# ---- chunking at silences (<= ~15 s)
cand = [(a, b) for a, b in pauses if b - a >= 0.10 and a > 0.3 and b < dur - 0.2]
cuts = []
start = 0.0
while dur - start > 17.0:
    ok = [(a, b) for a, b in cand if start + 6.0 <= (a + b) / 2 <= start + 15.0]
    if not ok:
        ok = [(a, b) for a, b in cand if start + 3.0 <= (a + b) / 2 <= start + 19.0]
    if not ok:
        raise SystemExit('no split point after %.1f' % start)
    a, b = max(ok, key=lambda ab: ab[1] - ab[0])
    cuts.append((a + b) / 2)
    start = (a + b) / 2
bounds = [0.0] + cuts + [dur]
print('chunks:', [(round(bounds[k], 2), round(bounds[k + 1], 2)) for k in range(len(bounds) - 1)])

rec = sherpa_onnx.OfflineRecognizer.from_transducer(
    encoder=model_dir + '/encoder.int8.onnx',
    decoder=model_dir + '/decoder.int8.onnx',
    joiner=model_dir + '/joiner.int8.onnx',
    tokens=model_dir + '/tokens.txt',
    num_threads=2,
    model_type='nemo_transducer',
)

shifts_ms = [int(v) for v in (sys.argv[4].split(',') if len(sys.argv) > 4 else ['0'])]
for sh in shifts_ms:
    shift = sh / 1000.0
    out_tokens = []
    chunk_info = []
    for k in range(len(bounds) - 1):
        a, b = bounds[k], bounds[k + 1]
        seg = x[int(a * sr):int(b * sr)].copy()
        # pad 0.3 s (+ shift) of silence both sides and normalise gain
        pad_l = np.zeros(int((0.3 + shift) * sr), np.float32)
        pad_r = np.zeros(int(0.3 * sr), np.float32)
        seg = np.concatenate([pad_l, seg, pad_r])
        pk = np.max(np.abs(seg)) + 1e-9
        seg = seg * (0.7 / pk)
        st = rec.create_stream()
        st.accept_waveform(sr, seg)
        rec.decode_stream(st)
        r = st.result
        toks = list(r.tokens)
        ts = list(r.timestamps)
        durs = list(getattr(r, 'durations', []) or [])
        chunk_info.append({'a': a, 'b': b, 'text': r.text, 'ntok': len(toks)})
        if sh == shifts_ms[0]:
            print('[%5.1f-%5.1f] %s' % (a, b, r.text))
        for t_i, tok in enumerate(toks):
            out_tokens.append({'tok': tok, 't': a + ts[t_i] - 0.3 - shift,
                               'd': (durs[t_i] if t_i < len(durs) else None)})
    path = out_json.replace('.json', '_s%d.json' % sh)
    json.dump({'duration': dur, 'tokens': out_tokens, 'chunks': chunk_info,
               'pauses': pauses, 'thr_db': float(thr), 'first_speech': first_speech,
               'last_speech': last_speech}, open(path, 'w'), ensure_ascii=False, indent=0)
    print('saved', path, 'tokens', len(out_tokens))
