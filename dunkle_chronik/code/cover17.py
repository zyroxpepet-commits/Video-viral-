import sys, json
sys.argv = ["x", "../v17/words_off.json", "../v17/cov.jsonl"]
import video17 as V
from lib import grad_defs
t = 0.4
world = V.underwater(t)
so, head = V.caged(t, 540, 1500, "scream", 3, rope_to=(510, 200))
world += so + V.bubbles(t, head[0] + 40, head[1], 26, 7, 50, 380) + V.surface(t, 0.2)
cx, cy, z = 545, 1200, 2.3
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#000"></rect>',
       '<g transform="translate(540 960) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeTop)"></rect><rect y="1350" width="1080" height="570" fill="url(#fadeTop)" transform="rotate(180 540 1635)"></rect>',
       V.txt("ZU KLEINES BROT?", 540, 200, 96, "#fff", "Anton", stroke=14),
       '<g filter="url(#glowBig)">' + V.txt("AB IN DEN FLUSS!", 540, 330, 120, "#ff2a3d", "Anton", stroke=16) + '</g>',
       V.txt("DAS BÄCKERSCHUPFEN – ES GAB ES WIRKLICH", 540, 440, 58, "#ffb21a", "Anton", stroke=14),
       '<text x="540" y="1800" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#fff" opacity="0.7">@dunkle.chronik · FOLTER NR. 17</text>',
       '</svg>']
s = "".join(svg).replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v17/cover.jsonl", "w").write(json.dumps(s) + "\n")
