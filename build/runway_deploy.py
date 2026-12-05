# -*- coding: utf-8 -*-
"""13개 저장소에 runway 장을 넣는다: build/runway.py, build/runway_series.json, 작화선생 얼굴, 참고 그림, 빌드."""
import json, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from runway_series_all import SERIES, BASELINE, CHARS, ROLE
from runway_extra import STAGE_EN, OUTFIT_KO

W = "/home/claude/w"
HERE = os.path.dirname(os.path.abspath(__file__))
TEACHER = "/home/claude/ref/drawing_lab_12/assets/chars/teacher_e01.webp"
REFS = "/home/claude/w/drawing_lab_01/assets/refs"

def data_for(s, old=None):
    d = dict(version="1.0", date="2026-12-05", sid=s["sid"], repo=s["repo"], short=s["short"], theme=s["theme"], stage=s["stage"],
             stage_en=STAGE_EN[s["sid"]], parts=s["parts"], framing=s["framing"], outfit=s["outfit"], outfit_ko=OUTFIT_KO[s["sid"]],
             pose=s["pose"], style=s.get("style"), rules=s["rules"], weak=s["weak"], baseline=BASELINE,
             chars={k: list(v) for k, v in CHARS.items()}, role={k: list(v) for k, v in ROLE.items()},
             judging={}, comments={}, final={}, actual={})
    if old:  # 심사 결과는 보존
        for k in ("judging", "comments", "final", "actual", "version", "date"):
            if old.get(k):
                d[k] = old[k]
    return d

if __name__ == "__main__" and "--all-only" not in sys.argv:
    only = sys.argv[1:]
    for s in SERIES:
        if only and s["sid"] not in only:
            continue
        R = os.path.join(W, s["repo"])
        p = os.path.join(R, "build", "runway_series.json")
        old = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None
        json.dump(data_for(s, old), open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        shutil.copy(os.path.join(HERE, "runway.py"), os.path.join(R, "build", "runway.py"))
        shutil.copy(TEACHER, os.path.join(R, "assets", "chars", "teacher_e01.webp"))
        os.makedirs(os.path.join(R, "assets", "refs"), exist_ok=True)
        for m in ("haru", "sia", "moa"):
            for suf in ("_anime_base.png", "_sheet.png"):
                dst = os.path.join(R, "assets", "refs", m + suf)
                if not os.path.exists(dst):
                    shutil.copy(os.path.join(REFS, m + suf), dst)
        r = subprocess.run([sys.executable, "build/runway.py"], cwd=R, capture_output=True, text=True)
        print(s["sid"], r.stdout.strip(), r.stderr.strip()[-400:])

def build_all():
    R = os.path.join(W, "adminmrobo-structure_first_drawing_lab")
    ser = [json.load(open(os.path.join(W, s["repo"], "build", "runway_series.json"), encoding="utf-8")) for s in SERIES]
    from judging_lessons import LESSONS
    data = dict(version="1.1", date="2026-12-05", baseline=BASELINE, chars={k: list(v) for k, v in CHARS.items()}, series=ser, lessons=LESSONS)
    json.dump(data, open(os.path.join(R, "build", "runway_all_data.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    shutil.copy(os.path.join(HERE, "runway_all.py"), os.path.join(R, "build", "runway_all.py"))
    r = subprocess.run([sys.executable, "build/runway_all.py"], cwd=R, capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip()[-400:])

if __name__ == "__main__":
    build_all()
