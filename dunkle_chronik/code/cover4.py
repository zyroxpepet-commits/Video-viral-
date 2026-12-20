import sys, json
sys.argv = ["x", "../v4/words_off.json", "../v4/cov.jsonl"]
import video4 as V
from lib import grad_defs
from xr2 import stand
t = 0.3
P = stand(560, 940, -1)
P["elbow"] = (510, 640); P["hand"] = (470, 540)
P["elbow2"] = (620, 650); P["hand2"] = (650, 550)
world = V.river(t) + V.woman(P, -1, "scream", t) + V.water_cover(V.WL + 80, t, 0.8) + V.ripples(t, 560, V.WL + 80, -0.2, 3)
cx, cy, z = 560, 560, 2.3
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#000"></rect>',
       '<g transform="translate(540 960) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeTop)"></rect>',
       '<g filter="url(#glowBig)">' + V.txt("Die Wasserprobe", 540, 320, 160, "#ff2a3d", "Pirata One", stroke=16) + '</g>',
       V.txt("ERTRINKEN = UNSCHULDIG", 540, 1560, 84, "#fff", "Anton", stroke=16),
       V.txt("ÜBERLEBEN = <tspan fill=\"#ff2a3d\">HEXE</tspan>", 540, 1660, 84, "#fff", "Anton", stroke=16),
       '<text x="540" y="1760" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#fff" opacity="0.7">@dunkle.chronik · FOLTER NR. 04</text>',
       '</svg>']
s = "".join(svg).replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v4/cover.jsonl", "w").write(json.dumps(s) + "\n")
