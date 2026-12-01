"""썸네일용 음식 누끼: 사진을 썸네일과 같은 정사각형(1080)으로 맞춘 뒤 배경을 지운 PNG를 만든다.
사용법: python3 scripts/thumb_cutout.py <설정.json>  → 설정의 photos[0]·focus·zoom 기준, <설정>_cut.png 저장 후 설정에 cutout 기록"""
import json, sys
from pathlib import Path
from PIL import Image
from rembg import remove
cfg = Path(sys.argv[1]); sp = json.loads(cfg.read_text())
im = Image.open((cfg.parent / sp["photos"][0]).resolve()).convert("RGB"); w, h = im.size
z = sp.get("zoom", 100) / 100; s = max(1080 / w, 1080 / h) * z; W, H = round(w * s), round(h * s)
fx, fy = (sp.get("focus") or [[50, 50]])[0]
x, y = round((W - 1080) * fx / 100), round((H - 1080) * fy / 100)
sq = im.resize((W, H), Image.LANCZOS).crop((x, y, x + 1080, y + 1080))
out = cfg.with_name(cfg.stem + "_cut.png"); remove(sq).save(out)
sp["cutout"] = out.name; cfg.write_text(json.dumps(sp, ensure_ascii=False)); print("ok", out)
