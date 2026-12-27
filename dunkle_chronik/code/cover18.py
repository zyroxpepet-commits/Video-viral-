import sys, json
sys.argv = ["x", "../v18/words_off.json", "../v18/cov.jsonl"]
import video18 as V
from lib import grad_defs
t = 0.4
world = V.underwater(t)
world += V.ship(t)
so, head = V.sailor_on_rope(t, 0.45, "scream", 1.5, upright=0.0)
world += so + V.bubbles(t, head[0] + 40, head[1], 26, 7, 50, 380) + V.surface(t, 0.2)
cx, cy, z = head[0] + 120, head[1] - 60, 1.25
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#000"></rect>',
       '<g transform="translate(540 960) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeTop)"></rect><rect y="1350" width="1080" height="570" fill="url(#fadeTop)" transform="rotate(180 540 1635)"></rect>',
       V.txt("UNTER DEM SCHIFF DURCH", 540, 200, 90, "#fff", "Anton", stroke=14),
       '<g filter="url(#glowBig)">' + V.txt("UNTER WASSER!", 540, 330, 120, "#ff2a3d", "Anton", stroke=16) + '</g>',
       V.txt("DAS KIELHOLEN – ES GAB ES WIRKLICH", 540, 440, 62, "#ffb21a", "Anton", stroke=14),
       '<text x="540" y="1800" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#fff" opacity="0.7">@dunkle.chronik · FOLTER NR. 18</text>',
       '</svg>']
s = "".join(svg).replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v18/cover.jsonl", "w").write(json.dumps(s) + "\n")
