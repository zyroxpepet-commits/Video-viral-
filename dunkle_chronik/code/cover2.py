import sys, json
sys.argv = ["x", "../v2/words.json", "/dev/null"]
import video2 as V
from lib import *
t = 33.4
world = V.dungeon(t) + V.rack(t, 1.0, 0.8, "scream", executioner=True, jitter=0.0)
cx, cy, z = 500, 540, 1.32
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#070303"></rect>',
       '<g transform="translate(540 1020) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#scan)"></rect><rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeT)"></rect>',
       '<rect y="1320" width="1080" height="600" fill="url(#fadeB)"></rect>',
       '<g transform="translate(540 330)"><rect x="-200" y="-50" width="400" height="70" rx="8" fill="#c8102e"></rect>'
       '<text x="0" y="0" font-family="Inter" font-weight="800" font-size="36" letter-spacing="4" text-anchor="middle" fill="#fff">FOLTER NR. 02</text></g>',
       '<g filter="url(#glowBig)">' + V.txt("Die Streckbank", 540, 600, 200, "#ff2a3d", "Pirata One", stroke=16) + '</g>',
       V.txt("SIE ZOGEN DICH", 540, 1470, 92, "#fff", "Anton", stroke=16),
       V.txt("<tspan fill=\"#ff2a3d\">AUSEINANDER</tspan>", 540, 1575, 92, "#fff", "Anton", stroke=16),
       V.txt("@dunkle.chronik", 540, 1665, 36, "#E9DCC4", "Inter", stroke=6, extra='font-weight="800"'),
       '</svg>']
s = "".join(svg)
defs = V.DEFS.replace("__GRADS__", grad_defs()).replace("</defs>", '<linearGradient id="fadeT" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0"></stop><stop offset="1" stop-color="#000" stop-opacity="0.7"></stop></linearGradient></defs>')
s = s.replace("__DEFS__", defs, 1)
open("../v2/cover.jsonl", "w").write(json.dumps(s) + "\n")
