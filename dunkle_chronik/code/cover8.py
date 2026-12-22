import sys, json
sys.argv = ["x", "../v8/words_off.json", "../v8/cov.jsonl"]
import video8 as V
from lib import grad_defs
t = 0.1
world = V.scene(t, "scream", 0.5, 1.0, "panic")
z = 1.9
cx, cy = V.BELLY[0], V.BELLY[1] - 120 - 120 / z
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">', "__DEFS__",
       '<rect width="1080" height="1920" fill="#000"></rect>',
       '<g transform="translate(540 960) scale(%s) translate(%s %s)">%s</g>' % (z, -cx, -cy, world),
       '<rect width="1080" height="1920" fill="url(#vig)"></rect>',
       '<rect width="1080" height="560" fill="url(#fadeTop)"></rect>', V.head_panel(t, 'scream', 780, 0.6),
       '<g filter="url(#glowBig)">' + V.txt("Die Rattenfolter", 540, 900, 140, "#ff2a3d", "Pirata One", stroke=16) + '</g>',
       V.txt("EIN EIMER. EINE RATTE.", 540, 1560, 96, "#fff", "Anton", stroke=16),
       V.txt("UND NUR <tspan fill=\"#ff7a1a\">EIN WEG</tspan> HINAUS", 540, 1665, 84, "#fff", "Anton", stroke=16),
       '<text x="540" y="1760" font-family="RC" font-weight="700" font-size="36" text-anchor="middle" fill="#fff" opacity="0.7">@dunkle.chronik · FOLTER NR. 08</text>',
       '</svg>']
s = "".join(svg).replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v8/cover.jsonl", "w").write(json.dumps(s) + "\n")
