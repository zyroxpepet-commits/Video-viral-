import sys, json
sys.argv = ["x", "../v7/words_off.json", "../v7/hx.jsonl"]
import video7 as V
S = V.SHOTS + [(V.DUR, None)]
rng = {fn.__name__: (S[i][0], S[i + 1][0]) for i, (t0, fn) in enumerate(V.SHOTS)}
hits = []
def add(lst, a, b, kind):
    for h in lst:
        if a <= h < b:
            hits.append((round(h, 3), kind))
a, b = rng["shot_hook"]; add(V.HOOK_HITS, a, b, "close")
a, b = rng["shot_loop"]; add(V.LOOP_HITS, a, b + 1, "close")
a, b = rng["shot_bucket"]; add(V.TROPF_HITS, a, b, "close")
a, b = rng["shot_irregular"]; add(V.IRREG, a, b, "close")
for name, per, ph, kind in (("shot_title", 0.9, 0.2, "far"), ("shot_laugh", 0.9, 0.3, "close"), ("shot_hour", 0.7, 0.1, "close"),
                            ("shot_day", 0.8, 0.2, "mid"), ("shot_scream", 0.6, 0.15, "close")):
    a, b = rng[name]; add(V.regular_hits(a, b, per, ph), a, b, kind)
a, b = rng["shot_judge"]; add(V.regular_hits(a - 1, b, 0.75, 0.1), a, b, "stone")
json.dump({"hits": sorted(hits), "shots": rng}, open("../v7/hits.json", "w"), indent=0)
print(len(hits))
