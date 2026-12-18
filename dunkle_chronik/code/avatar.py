import sys, json
sys.argv = ["x", "../v1/words.json", "../v1/av.jsonl"]
import video as V
from lib import *
s = ('<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">__DEFS__'
     '<rect width="1080" height="1920" fill="#000"></rect>'
     '<g><rect width="1080" height="1080" fill="url(#bg)"></rect>'
     + wheel(540, 540, 360, 11) +
     '<circle cx="540" cy="540" r="215" fill="#0b0606" opacity="0.92"></circle>'
     '<g filter="url(#glowBig)">' + V.txt("DC", 540, 650, 330, "#ff2a3d", "Pirata One", stroke=12) + '</g>'
     '<rect width="1080" height="1080" fill="url(#scan)"></rect></g></svg>')
s = s.replace("__DEFS__", V.DEFS.replace("__GRADS__", grad_defs()), 1)
open("../v1/av.jsonl", "w").write(json.dumps(s) + "\n")
