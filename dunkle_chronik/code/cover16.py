import sys, json
sys.argv = ["x", "../v16/words_off.json", "../v16/cov.jsonl"]
import video16 as V
from lib import grad_defs
t = 0.4
world = V.underwater(t)
so, head = V.sack(t, 540, 1250, 1.3, snake_glow=0.8, chaos=1.0, sway=0.5)
world += so + V.surface(t, 0.2)
cx, cy, z = 560, 1180, 1.0
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#000"></rect>',
       '<g transform="translate(540 960) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeTop)"></rect><rect y="1350" width="1080" height="570" fill="url(#fadeTop)" transform="rotate(180 540 1635)"></rect>',
       V.txt("IM SACK MIT EINER SCHLANGE", 540, 200, 76, "#fff", "Anton", stroke=14),
       '<g filter="url(#glowBig)">' + V.txt("…UND INS WASSER!", 540, 330, 120, "#ff2a3d", "Anton", stroke=16) + '</g>',
       V.txt("DAS SÄCKEN – ES GAB ES WIRKLICH", 540, 440, 62, "#ffb21a", "Anton", stroke=14),
       '<text x="540" y="1800" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#fff" opacity="0.7">@dunkle.chronik · FOLTER NR. 16</text>',
       '</svg>']
s = "".join(svg).replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v16/cover.jsonl", "w").write(json.dumps(s) + "\n")
