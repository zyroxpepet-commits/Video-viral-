import sys, json
sys.argv = ["x", "../v15/words_off.json", "../v15/cov.jsonl"]
import video15 as V
from lib import grad_defs
t = 1.3
world, P = V.scene(t, 0.9, 30, "scream", 1.0, glow=0.6, sh_glow=0.6)
hx, hy = V.head_w(P)
cx, cy, z = hx - 20, hy + 120, 1.45
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#000"></rect>',
       '<g transform="translate(540 960) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeTop)"></rect><rect y="1350" width="1080" height="570" fill="url(#fadeTop)" transform="rotate(180 540 1635)"></rect>',
       V.txt("DIE STRECKBANK", 540, 200, 92, "#fff", "Anton", stroke=14),
       '<g filter="url(#glowBig)">' + V.txt("NOCH EINE UMDREHUNG", 540, 330, 120, "#ff2a3d", "Anton", stroke=16) + '</g>',
       V.txt("FAST ALLE GESTANDEN…", 540, 440, 76, "#ffb21a", "Anton", stroke=14),
       '<text x="540" y="1800" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#fff" opacity="0.7">@dunkle.chronik · FOLTER NR. 15</text>',
       '</svg>']
s = "".join(svg).replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v15/cover.jsonl", "w").write(json.dumps(s) + "\n")
