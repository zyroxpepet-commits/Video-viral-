import sys, json
sys.argv = ["x", "../v10b/words_off.json", "../v10b/cov.jsonl"]
import video10 as V
from lib import grad_defs
t = 1.0
s_ = V.HOOK_S - 0.01
world, head = V.world(t, s_, "scream")
(x, y), _ = V.rope_at(s_)
z = 1.9
cx, cy = x - 20, y - 160
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#000"></rect>',
       '<g transform="translate(540 960) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeTop)"></rect>',
       V.txt("SIE ZIEHEN DICH", 540, 210, 86, "#fff", "Anton", stroke=14),
       '<g filter="url(#glowBig)">' + V.txt("UNTER DAS SCHIFF", 540, 340, 118, "#ff2a3d", "Anton", stroke=16) + '</g>',
       V.txt("…UND DU LEBST NOCH", 540, 450, 78, "#fff", "Anton", stroke=14),
       '<text x="540" y="1800" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#fff" opacity="0.7">@dunkle.chronik · FOLTER NR. 10</text>',
       '</svg>']
s = "".join(svg).replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v10b/cover.jsonl", "w").write(json.dumps(s) + "\n")
