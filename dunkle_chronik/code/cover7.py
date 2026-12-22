import sys, json
sys.argv = ["x", "../v7/words_off.json", "../v7/cov.jsonl"]
import video7 as V
from lib import grad_defs
t = 0.1
world = V.hook_world(t, [0.25], "fear")
cx, cy, z = V.FORE[0] - 20, V.FORE[1] - 40, 3.2
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#000"></rect>',
       '<g transform="translate(540 960) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeTop)"></rect>',
       '<g filter="url(#glowBig)">' + V.txt("Die Wasserfolter", 540, 320, 150, "#9fdcff", "Pirata One", stroke=16) + '</g>',
       V.txt("1 TROPFEN…", 540, 1560, 96, "#fff", "Anton", stroke=16),
       V.txt("UND DU WIRST <tspan fill=\"#ff2a3d\">WAHNSINNIG</tspan>", 540, 1665, 84, "#fff", "Anton", stroke=16),
       '<text x="540" y="1760" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#fff" opacity="0.7">@dunkle.chronik · FOLTER NR. 07</text>',
       '</svg>']
s = "".join(svg).replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v7/cover.jsonl", "w").write(json.dumps(s) + "\n")
