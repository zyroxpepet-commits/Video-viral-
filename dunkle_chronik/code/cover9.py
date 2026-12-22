import sys, json
sys.argv = ["x", "../v9/words_off.json", "../v9/cov.jsonl"]
import video9 as V
from lib import grad_defs
t = 0.4
world = V.world(t, V.vic_arms_up(t, "scream"), light=0.9)
z = 1.55
cx, cy = 560, 1000
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#000"></rect>',
       '<g transform="translate(540 960) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeTop)"></rect>',
       V.txt("WIE FÜHLT ES SICH AN,", 540, 200, 78, "#fff", "Anton", stroke=14),
       '<g filter="url(#glowBig)">' + V.txt("LEBENDIG BEGRABEN", 540, 320, 112, "#ff2a3d", "Anton", stroke=16) + '</g>',
       V.txt("ZU WERDEN?", 540, 420, 78, "#fff", "Anton", stroke=14),
       '<text x="540" y="1800" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#fff" opacity="0.7">@dunkle.chronik · FOLTER NR. 09</text>',
       '</svg>']
s = "".join(svg).replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v9/cover.jsonl", "w").write(json.dumps(s) + "\n")
