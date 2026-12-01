"""누끼(cutout PNG) 속 음식에서 강조색을 뽑는다 → 썸네일 accent.
사용법: python3 scripts/food_accent.py <누끼.png>"""
import colorsys, sys
from PIL import Image
im = Image.open(sys.argv[1]).convert("RGBA"); im.thumbnail((300, 300))
px = [p[:3] for p in im.getdata() if p[3] > 200]
src = Image.new("RGB", (len(px), 1)); src.putdata(px)
q = src.quantize(colors=10, method=Image.Quantize.MEDIANCUT); pal = q.getpalette()
best, score = None, -1
for cnt, i in q.getcolors():
    r, g, b = pal[i * 3:i * 3 + 3]; h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    sc = cnt * (s ** 1.5) * (v > .25)
    if sc > score: best, score = (h, s, v), sc
h, s, v = best; r, g, b = colorsys.hsv_to_rgb(h, min(max(s, .55), .8), max(v, .92))
print("#%02x%02x%02x" % (int(r * 255), int(g * 255), int(b * 255)))
