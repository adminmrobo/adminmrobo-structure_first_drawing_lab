import json, os, sys, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from runway_judging import J
from runway_series_all import SERIES
W = "/home/claude/w"
V = {"o": 2, "~": 1, "x": 0}
summary = []
for s in SERIES:
    p = os.path.join(W, s["repo"], "build", "runway_series.json")
    d = json.load(open(p, encoding="utf-8"))
    j = J[s["sid"]]
    jud, fin, tot = {}, {}, {}
    for st in ("s1", "s2"):
        jud[st] = {}
        for m in ("haru", "sia", "moa"):
            mk = j[st][m]; assert len(mk) == 5 and set(mk) <= set("o~x"), (s["sid"], st, m, mk)
            jud[st][m] = dict(rules=list(mk[:3]), fixed=mk[3], base=mk[4])
            tot[(st, m)] = sum(V[c] for c in mk)
    for m in ("haru", "sia", "moa"):
        fin[m] = "s1" if tot[("s1", m)] > tot[("s2", m)] else "s2"
    d.update(judging=jud, final=fin, comments=j["comments"], actual=j["actual"], version="1.1")
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    r = subprocess.run([sys.executable, "build/runway.py"], cwd=os.path.join(W, s["repo"]), capture_output=True, text=True)
    s1 = sum(tot[("s1", m)] for m in ("haru", "sia", "moa")); s2 = sum(tot[("s2", m)] for m in ("haru", "sia", "moa"))
    summary.append((s["sid"], s1, s2))
    print(s["sid"], s1, s2, fin, r.stdout.strip(), r.stderr[-300:])
print(sum(a for _, a, _ in summary), sum(b for _, _, b in summary), "of", 30 * 13)
