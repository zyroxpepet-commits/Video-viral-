import sys, json
sys.argv = ["x", "../v22/words_off.json", "../v22/cov.jsonl"]
import video22 as V
from lib import grad_defs
t = 0.4
t = 21.5
world, P = V.torture_scene(t, pour=1.0, b=0.9, kick=1.0)
mx, my = V.mouth_of(P)
cx, cy, z = mx + 110, my - 190, 1.55
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#000"></rect>',
       '<g transform="translate(540 960) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeTop)"></rect><rect y="1350" width="1080" height="570" fill="url(#fadeTop)" transform="rotate(180 540 1635)"></rect>',
       V.txt("TRICHTER IN DEN MUND…", 540, 200, 84, "#fff", "Anton", stroke=14),
       '<g filter="url(#glowBig)">' + V.txt("VOLL MIT JAUCHE!", 540, 330, 92, "#ff2a3d", "Anton", stroke=16) + '</g>',
       V.txt("DER SCHWEDENTRUNK – DREISSIGJÄHRIGER KRIEG", 540, 440, 54, "#ffb21a", "Anton", stroke=14),
       '<text x="540" y="1800" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#fff" opacity="0.7">@dunkle.chronik · FOLTER NR. 22</text>',
       '</svg>']
s = "".join(svg).replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v22/cover.jsonl", "w").write(json.dumps(s) + "\n")
