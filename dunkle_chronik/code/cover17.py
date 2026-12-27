"""Cover Nr.17: hook image + titles"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
D = sys.argv[1]; F = "/tmp/claude-0/s/784605706384/scratchpad/zip/video8_code/work/fonts/Montserrat-Black.ttf"
im = Image.open(D + "/sel/01_hook.jpg").convert("RGB")
s = 1920 / im.height * 1.12; im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
x0 = (im.width - 1080) // 2; im = im.crop((x0, 120, x0 + 1080, 2040))
im = im.filter(ImageFilter.UnsharpMask(2.2, 90, 2)); im = ImageEnhance.Contrast(im).enhance(1.12)
ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for y in range(560):
    d.line((0, y, 1080, y), fill=(0, 0, 0, int(200 * (1 - y / 560))))
im = Image.alpha_composite(im.convert("RGBA"), ov); d = ImageDraw.Draw(im)
def t(s, y, size, col):
    f = ImageFont.truetype(F, size); w = d.textlength(s, font=f)
    while w > 1020:
        size -= 4; f = ImageFont.truetype(F, size); w = d.textlength(s, font=f)
    d.text(((1080 - w) / 2, y), s, font=f, fill=col, stroke_width=10, stroke_fill=(0, 0, 0))
t("ZU KLEINES BROT?", 110, 104, (255, 255, 255))
t("AB IN DEN FLUSS!", 240, 124, (255, 60, 50))
t("DAS BÄCKERSCHUPFEN – ES GAB ES WIRKLICH", 400, 56, (255, 214, 0))
f = ImageFont.truetype(F, 34); s = "@dunkle.chronik · FOLTER NR. 17"
d.text(((1080 - d.textlength(s, font=f)) / 2, 1820), s, font=f, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
im.convert("RGB").save(D + "/cover.jpg", quality=95)
