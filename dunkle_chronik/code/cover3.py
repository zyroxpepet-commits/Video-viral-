import sys, json
sys.argv = ["x", "../v3/words.json", "../v3/cov.jsonl"]
import video3 as V
from lib import grad_defs
t = V.T["eier"] + 0.05
world = V.stage(t) + V.victim(t, "scream", jitter=0) + V.egg(470, 370, 1.3, 30) + V.fg_crowd(t, 5, seed=9, laugh=True, y=1450, s=1.5)
cx, cy, z = 548, 520, 1.55
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#000"></rect>',
       '<g transform="translate(540 1000) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeTop)"></rect>',
       '<g filter="url(#glowBig)">' + V.txt("Der Pranger", 540, 330, 190, "#ff2a3d", "Pirata One", stroke=16) + '</g>',
       V.txt("EIN BROT GESTOHLEN –", 540, 1560, 84, "#fff", "Anton", stroke=16),
       V.txt("<tspan fill=\"#ff2a3d\">DIE GANZE STADT</tspan> WARF", 540, 1660, 84, "#fff", "Anton", stroke=16),
       '<text x="540" y="1760" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#fff" opacity="0.7">@dunkle.chronik · FOLTER NR. 03</text>',
       '</svg>']
s = "".join(svg).replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v3/cover.jsonl", "w").write(json.dumps(s) + "\n")
