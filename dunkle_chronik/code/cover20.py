import sys, json
sys.argv = ["x", "../v20/words_off.json", "../v20/cov.jsonl"]
import video20 as V
from lib import grad_defs
t = 0.4
t = 39.0
world, head = V.square(t, fire=0.75, smoke=0.3, expr="scream", flail=1.0)
cx, cy, z = 540, 770, 1.4
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#000"></rect>',
       '<g transform="translate(540 960) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeTop)"></rect><rect y="1350" width="1080" height="570" fill="url(#fadeTop)" transform="rotate(180 540 1635)"></rect>',
       V.txt("SIE VERBRANNTEN SIE LEBENDIG", 540, 200, 84, "#fff", "Anton", stroke=14),
       '<g filter="url(#glowBig)">' + V.txt("WEGEN EINER TOTEN KUH!", 540, 330, 92, "#ff2a3d", "Anton", stroke=16) + '</g>',
       V.txt("25.000 MENSCHEN – KEINE EINZIGE HEXE", 540, 440, 54, "#ffb21a", "Anton", stroke=14),
       '<text x="540" y="1800" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#fff" opacity="0.7">@dunkle.chronik · FOLTER NR. 20</text>',
       '</svg>']
s = "".join(svg).replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v20/cover.jsonl", "w").write(json.dumps(s) + "\n")
