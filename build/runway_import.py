# -*- coding: utf-8 -*-
"""1관 런웨이 그림 반영 — GPT 작업 꾸러미 결과(out 폴더)를 13개 저장소의 assets/img/runway_*.webp 로 나눠 넣는다.
python3 build/runway_import.py <out 폴더> <저장소들이 있는 상위 폴더>
키 → 저장소·파일 이름은 docs/runway_gpt/jobs.jsonl 의 repo·dest 를 따른다.
세로(1024×1536) → 600×900, 가로 → 16:9로 잘라 표지는 1600×900, 그 밖은 1200×675."""
import glob, json, os, sys
from PIL import Image

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src, parent = sys.argv[1], sys.argv[2]
J = {j["key"]: j for j in (json.loads(l) for l in open(os.path.join(HERE, "docs", "runway_gpt", "jobs.jsonl"), encoding="utf-8") if l.strip())}
n, miss = 0, []
for f in sorted(glob.glob(os.path.join(src, "**", "*.png"), recursive=True)):
    key = os.path.basename(f)[:-4]
    j = J.get(key)
    if not j:
        miss.append(key); continue
    im = Image.open(f).convert("RGB"); w, h = im.size
    if w > h:
        nh = int(w * 9 / 16); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
        im = im.resize((1600, 900) if "cover" in j["dest"] else (1200, 675), Image.LANCZOS)
    else:
        im = im.resize((600, 900), Image.LANCZOS)
    d = os.path.join(parent, j["repo"], "assets", "img"); os.makedirs(d, exist_ok=True)
    im.save(os.path.join(d, j["dest"] + ".webp"), quality=86, method=6); n += 1
print("webp", n, "· 목록에 없는 키", miss)
