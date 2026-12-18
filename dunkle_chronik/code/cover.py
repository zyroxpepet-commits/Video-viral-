import sys, json
sys.argv = ["x", "../v1/words.json", "../v1/cover.jsonl"]
import video as V
from lib import *
t = 9.0
# scene: executioner with wheel overhead, victim screaming
world = V.sky_bg() + V.rad_set(t) + V.victim_lying("scream") + V.exec_with_wheel(V.E_OVER)
world += V.bruise(650, 690, 40) + crack(650, 690, 1.4)
cx, cy, z = 500, 500, 1.4
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#070303"></rect>',
       '<g transform="translate(540 1020) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#scan)"></rect><rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeT)"></rect>',
       '<rect y="1320" width="1080" height="600" fill="url(#fadeB)"></rect>',
       '<g transform="translate(540 330)"><rect x="-200" y="-50" width="400" height="70" rx="8" fill="#c8102e"></rect>'
       '<text x="0" y="0" font-family="Inter" font-weight="800" font-size="36" letter-spacing="4" text-anchor="middle" fill="#fff">FOLTER NR. 01</text></g>',
       '<g filter="url(#glowBig)">' + V.txt("Das Rad", 540, 600, 260, "#ff2a3d", "Pirata One", stroke=16) + '</g>',
       V.txt("DIE GRAUSAMSTE STRAFE", 540, 1470, 92, "#fff", "Anton", stroke=16),
       V.txt("DER DEUTSCHEN <tspan fill=\"#ff2a3d\">GESCHICHTE</tspan>", 540, 1575, 92, "#fff", "Anton", stroke=16),
       V.txt("@dunkle.chronik", 540, 1665, 36, "#E9DCC4", "Inter", stroke=6, extra='font-weight="800"'),
       '</svg>']
s = "".join(svg)
defs = V.DEFS.replace("__GRADS__", grad_defs()).replace("</defs>", '<linearGradient id="fadeT" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0"></stop><stop offset="1" stop-color="#000" stop-opacity="0.7"></stop></linearGradient></defs>')
s = s.replace("__DEFS__", defs, 1)
open("../v1/cover.jsonl", "w").write(json.dumps(s) + "\n")
