import sys, json
sys.argv = ["x", "../v11/words_off.json", "../v11/cov.jsonl"]
import video11 as V
from lib import grad_defs
t = 4.2
world = V.boats_world(t, "scream", flies=45, wasps=6, flail=1.0, rot=0.2, settle=0.25)
z = 2.8
cx, cy = V.HEAD[0] + 110, V.HEAD[1] - 50
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#000"></rect>',
       '<g transform="translate(540 960) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeTop)"></rect>',
       V.txt("ZWEI BOOTE. HONIG.", 540, 210, 90, "#fff", "Anton", stroke=14),
       '<g filter="url(#glowBig)">' + V.txt("UND DANN DIE INSEKTEN", 540, 340, 96, "#ffcc00", "Anton", stroke=16) + '</g>',
       V.txt("17 TAGE LANG…", 540, 450, 80, "#ff2a3d", "Anton", stroke=14),
       '<text x="540" y="1800" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#fff" opacity="0.7">@dunkle.chronik · FOLTER NR. 11</text>',
       '</svg>']
s = "".join(svg).replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v11/cover.jsonl", "w").write(json.dumps(s) + "\n")
