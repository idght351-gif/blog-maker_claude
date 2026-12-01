"""간판·매장 사진에서 가게 메인 색을 뽑는다 (썸네일 위쪽 글씨용).
사용법: python3 scripts/brand_color.py <사진> → #rrggbb (어두운 배경에서 읽히도록 밝기를 올린 값)"""
import colorsys, sys
from PIL import Image
im = Image.open(sys.argv[1]).convert("RGB"); im.thumbnail((300, 300))
q = im.quantize(colors=12, method=Image.Quantize.MEDIANCUT); pal = q.getpalette()
best = None
for cnt, idx in sorted(q.getcolors(), reverse=True):
    r, g, b = pal[idx * 3: idx * 3 + 3]; h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    if s > 0.35 and v > 0.3: best = (h, s, v); break
if not best: print("#f6c453"); sys.exit()
h, s, v = best; r, g, b = colorsys.hsv_to_rgb(h, min(s, 0.75), max(v, 0.9))
print("#%02x%02x%02x" % (int(r * 255), int(g * 255), int(b * 255)))
