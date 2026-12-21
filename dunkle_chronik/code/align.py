"""align ASR tokens (out_s0.json) to script.txt -> words_off.json. usage: align.py dir"""
import json, re, difflib, sys
D = sys.argv[1]
d = json.load(open(D + '/out_s0.json'))
words = []
for tk in d['tokens']:
    s = tk['tok']
    if s.startswith(' ') or not words:
        words.append({'w': s.strip(), 't': tk['t'], 'e': tk['t'] + tk['d']})
    else:
        words[-1]['w'] += s; words[-1]['e'] = tk['t'] + tk['d']
script = [w for w in open(D + '/script.txt').read().split() if re.sub(r'\W', '', w)]
n = lambda w: re.sub(r'[^\wäöüß]', '', w.lower())
sm = difflib.SequenceMatcher(None, [n(w) for w in script], [n(w['w']) for w in words], autojunk=False)
out = [None] * len(script)
for a, b, size in sm.get_matching_blocks():
    for k in range(size):
        out[a + k] = (words[b + k]['t'], words[b + k]['e'])
miss = [i for i, o in enumerate(out) if o is None]
for i in miss:
    p = next((out[j] for j in range(i - 1, -1, -1) if out[j]), (0, 0))
    q = next((out[j] for j in range(i + 1, len(out)) if out[j]), (p[1] + .3, p[1] + .6))
    out[i] = (p[1], max(p[1] + 0.1, q[0]))
res = [{'w': w, 't': round(o[0], 3), 'e': round(o[1], 3)} for w, o in zip(script, out)]
json.dump(res, open(D + '/words_off.json', 'w'), ensure_ascii=False)
print(len(script), 'missing', [script[i] for i in miss])
print(' | '.join('%s %.2f' % (w['w'], w['t']) for w in res))
