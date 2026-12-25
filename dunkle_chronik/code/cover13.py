import sys, json
sys.argv = ["x", "../v13/words_off.json", "../v13/cov.jsonl"]
import video13 as V
from lib import grad_defs
t = 2.0
world, P = V.scene(t, 0.6, 1.0, 1.0, rear=0.7, expr="scream", flail=1.0, glow=0.6)
cx, cy, z = 470, V.BY + 40, 0.7
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#000"></rect>',
       '<g transform="translate(540 960) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeTop)"></rect><rect y="1350" width="1080" height="570" fill="url(#fadeTop)" transform="rotate(180 540 1635)"></rect>',
       V.txt("VIER PFERDE", 540, 200, 92, "#fff", "Anton", stroke=14),
       '<g filter="url(#glowBig)">' + V.txt("GEVIERTEILT", 540, 330, 120, "#ff2a3d", "Anton", stroke=16) + '</g>',
       V.txt("…UND ES KLAPPTE NICHT", 540, 440, 76, "#ffb21a", "Anton", stroke=14),
       '<text x="540" y="1800" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#fff" opacity="0.7">@dunkle.chronik · FOLTER NR. 13</text>',
       '</svg>']
s = "".join(svg).replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v13/cover.jsonl", "w").write(json.dumps(s) + "\n")
