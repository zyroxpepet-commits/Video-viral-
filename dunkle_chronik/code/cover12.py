import sys, json
sys.argv = ["x", "../v12/words_off.json", "../v12/cov.jsonl"]
import video12 as V
from lib import grad_defs
t = 3.2
world = V.scene(t, 0.75, "scream", 1.2, glow=0.9, face_glow=0.9)
hx, hy = V.victim_head()
z = 1.5
cx, cy = V.MX, hy + 230
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#000"></rect>',
       '<g transform="translate(540 960) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeTop)"></rect>',
       V.txt("DIE EISERNE JUNGFRAU", 540, 200, 92, "#fff", "Anton", stroke=14),
       '<g filter="url(#glowBig)">' + V.txt("VOLLER STACHELN", 540, 330, 120, "#ff2a3d", "Anton", stroke=16) + '</g>',
       V.txt("…ODER NUR EIN MYTHOS?", 540, 440, 76, "#ffb21a", "Anton", stroke=14),
       '<text x="540" y="1800" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#fff" opacity="0.7">@dunkle.chronik · FOLTER NR. 12</text>',
       '</svg>']
s = "".join(svg).replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v12/cover.jsonl", "w").write(json.dumps(s) + "\n")
