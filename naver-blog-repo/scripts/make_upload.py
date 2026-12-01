"""build 파일의 사진을 임시저장용 1600px 파일로 만든다 (drafts/<가게>_upload/).
사용법: python3 scripts/make_upload.py drafts/build_<가게>.py drafts/<가게>_upload
- ("img", ["THUMB"]) 는 THUMB_FILE(썸네일 jpg)을 그대로 넣음: 글 맨 위 대표 사진 자리는 썸네일 (2026-12-01 사용자 지시)
- GIF는 그대로 복사, 사진은 자르지 않고 긴 변 1600px (NOCROP는 세로 8000px까지)"""
import importlib.util, shutil, sys
from pathlib import Path
sp = importlib.util.spec_from_file_location("m", sys.argv[1]); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
up = Path(sys.argv[2]); up.mkdir(parents=True, exist_ok=True)
for b in m.B:
    if b[0] != "img": continue
    for n in b[1]:
        if "." in n: shutil.copy(m.PHOTOS / f"IMG_{n}", up / f"IMG_{n}"); continue
        im = m.load(n); im.thumbnail((1600, 1600) if n not in getattr(m, "NOCROP", set()) else (1600, 8000))
        im.convert("RGB").save(up / f"IMG_{n}.jpg", quality=92 if n == "THUMB" else 90)
used = {p.stem.replace("IMG_", "") for p in up.iterdir()}
allp = {p.stem.replace("IMG_", "") for p in m.PHOTOS.glob("IMG_*")}
print("사진", len(used), "| 안 넣은 사진", sorted(allp - used) or "없음")
