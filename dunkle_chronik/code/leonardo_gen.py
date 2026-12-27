import json, sys, time, urllib.request
API = "https://cloud.leonardo.ai/api/rest/v1"
H = {"authorization": "Bearer proxy-injected", "content-type": "application/json", "accept": "application/json"}
STYLE = ", authentic late medieval Germany, period-accurate rough wool and linen clothing, gritty dirty faces, mud, no modern elements, dark cinematic digital painting, highly detailed, dramatic lighting, cold blue river tones and warm torchlight, vertical composition, no text"
NEG = "blood, gore, wounds, injury, corpse, text, letters, watermark, logo, extra fingers, deformed face, modern clothing, modern haircut, zipper, glasses, clean shaven model look"
def req(method, path, body=None):
    r = urllib.request.Request(API + path, data=json.dumps(body).encode() if body else None, headers=H, method=method)
    try:
        return json.load(urllib.request.urlopen(r, timeout=120))
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, e.read().decode()[:500]); sys.exit(1)
def gen(name, prompt, model="de7d3faf-762f-48e0-b3b7-9d0ac3a3fcf3", n=1, w=768, h=1344):
    body = {"modelId": model, "prompt": prompt + STYLE, "negative_prompt": NEG, "num_images": n, "width": w, "height": h, "alchemy": False}
    d = req("POST", "/generations", body)
    gid = d["sdGenerationJob"]["generationId"]; print(name, gid, "cost", d["sdGenerationJob"].get("apiCreditCost"))
    for _ in range(90):
        time.sleep(3)
        g = req("GET", "/generations/" + gid)["generations_by_pk"]
        if g["status"] == "COMPLETE":
            for i, im in enumerate(g["generated_images"]):
                fn = "%s_%d.jpg" % (name, i)
                r2 = urllib.request.Request(im["url"], headers={"User-Agent": "Mozilla/5.0"}); open(sys.argv[1] + "/" + fn, "wb").write(urllib.request.urlopen(r2, timeout=120).read()); print("saved", fn)
            return
        if g["status"] == "FAILED":
            print("FAILED"); return
if __name__ == "__main__":
    out = sys.argv[1]; jobs = json.load(open(sys.argv[2]))
    for j in jobs:
        gen(j["name"], j["prompt"], n=j.get("n", 1))
