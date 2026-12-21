import sys, json
sys.argv = ["x", "../v5/words_off.json", "../v5/cov.jsonl"]
import video5 as V
from lib import grad_defs
t = 0.35
world = V.hook_frame(t, heat=0.9)
cx, cy, z = 470, 860, 1.55
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#000"></rect>',
       '<g transform="translate(540 1000) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeTop)"></rect>',
       '<g filter="url(#glowBig)">' + V.txt("Der eherne Stier", 540, 320, 150, "#ff2a3d", "Pirata One", stroke=16) + '</g>',
       V.txt("DEINE SCHREIE KLINGEN", 540, 1560, 84, "#fff", "Anton", stroke=16),
       V.txt("WIE EIN <tspan fill=\"#ff2a3d\">STIER</tspan>", 540, 1660, 84, "#fff", "Anton", stroke=16),
       '<text x="540" y="1760" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#fff" opacity="0.7">@dunkle.chronik · FOLTER NR. 05</text>',
       '</svg>']
s = "".join(svg).replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v5/cover.jsonl", "w").write(json.dumps(s) + "\n")
