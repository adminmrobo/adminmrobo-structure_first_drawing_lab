import json, os, sys, importlib.util, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from runway_series_all import SERIES
W = "/home/claude/w"
HERE = os.path.dirname(os.path.abspath(__file__))
langs = [l for l in ("en", "zh", "ja", "ru", "uz", "vi") if os.path.exists(f"{HERE}/runway_tr/{l}.py")]
TR = {}
for l in langs:
    sp = importlib.util.spec_from_file_location(l, f"{HERE}/runway_tr/{l}.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); TR[l] = m.TR
for s in SERIES:
    out = {}
    for l in langs:
        t = TR[l][s["sid"]]
        assert len(t["parts"]) == len(s["parts"]), (l, s["sid"])
        for mm in ("haru", "sia", "moa"): assert len(t["rules"][mm]) == 3
        assert len(t["weak"]) == 3 and len(t["actual"]) == 6 and len(t["comments"]) == 4, (l, s["sid"])
        out[l] = t
    R = os.path.join(W, s["repo"])
    json.dump(out, open(os.path.join(R, "build", "runway_i18n.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for f in ("runway.py", "runway_ui.py"):
        shutil.copy(os.path.join(HERE, f), os.path.join(R, "build", f))
    r = subprocess.run([sys.executable, "build/runway.py"], cwd=R, capture_output=True, text=True)
    print(s["sid"], langs, r.stdout.strip(), r.stderr.strip()[-400:])
