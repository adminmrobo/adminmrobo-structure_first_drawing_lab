"""외국어판 통합 정리(structure_all.<언어>.html)에 19편 6쌍을 더하고 숫자를 다시 맞춘다. 한 번만 돌린다: python3 build/i18n_structure/add_19.py
숫자는 build/structure_all.json에서 세고, 번역은 add_19.json에서 읽는다."""
import json, os, re, html
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); E = html.escape
D = json.load(open(R + "/build/structure_all.json")); A = json.load(open(R + "/build/i18n_structure/add_19.json"))
NEW = [i for i in D if i["key"].startswith("st19_")]; OLD = [i for i in D if i not in NEW]
cnt = lambda X: [sum(i["v"] == v for i in X) for v in "B=A"]
ORDER = "cam face sign move cloth hair pose light expr style".split(); CL = {"B": "v-b", "=": "v-e", "A": "v-a"}
UNIT = r"(\d+)( ?)(пар[аы]?|pairs?|对|組|juft|cặp)"
def unit(l, n, u):
    if l == "en": return "pair" if n == 1 else "pairs"
    if l == "ru": return "пара" if n % 10 == 1 and n % 100 != 11 else "пары" if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else "пар"
    return u
def seq(s, l, ns):
    it = iter(ns)
    def f(m): n = next(it); return f"{n}{m[2]}{unit(l, n, m[3])}"
    s, k = re.subn(UNIT, f, s); assert k == len(ns), (l, k, ns, s[:200]); return s
def one(t, a, b, n=1): assert t.count(a) == n, (a[:80], t.count(a)); return t.replace(a, b)
def sub(t, p, f): t, k = re.subn(p, f, t, count=1, flags=re.S); assert k == 1, p; return t
T, N = cnt(D), len(D); size = [sum(i["cat"] == c for i in D) for c in ORDER]
for l, a in A.items():
    p = f"{R}/structure_all.{l}.html"; t = open(p, encoding="utf-8").read(); assert "st19_" not in t
    head, b = t.split("<body", 1)
    head, k = re.subn(r"(content=\"[^\"]*)120", r"\g<1>%d" % N, head); assert k == 2, (l, k)
    b = sub(b, r'(class="kicker">.*?</span>)', lambda m: one(m[1], "20", "21").replace("21 выпусков", "21 выпуска"))
    b = sub(b, r'<p class="lead">.*?</p>', lambda m: one(m[0], "120", str(N)))
    b = sub(b, r'<div class="big">.*?</div></div>', lambda m: seq(m[0], l, T))
    b = sub(b, r'href="#all">[^<]*', lambda m: one(m[0], "120", str(N))); b = sub(b, r'<section id="all">.*?</h2>', lambda m: one(m[0], "120", str(N)))
    b = one(b, '<b id="cnt">120</b>', f'<b id="cnt">{N}</b>')
    i = b.index('id="limit"'); L = b[i:]
    L = one(L, "240", str(N * 2)); L = sub(L, r"18( ?)(пар|pairs|对|組|juft|cặp)", lambda m: f"{max(size)}{m[1]}{m[2]}"); b = b[:i] + L
    lab = [re.escape(x) for x in re.findall(r'<div class="v-.">.*?<span>(.*?)</span>', b)[:3]]
    cards = ""
    for x in NEW:
        k = x["key"][5:]; nm, to, tx = a["c"][k]; v = CL[x["v"]]; tag = html.unescape(re.sub(r"\\(.)", r"\1", lab["B=A".index(x["v"])]))
        cards += f'<a class="card" data-c="{x["cat"]}" data-v="{v}" href="{x["url"]}"><img src="assets/all/{x["key"]}.webp" alt="" width="608" height="{x["h"]}" loading="lazy"><b>{E(nm, False)}</b><small>{E(a["short"], False)} · {E(to, False)}</small><span class="tag {v}">{tag}</span><p>{E(tx, False)}</p></a>'
    b = one(b, '</a></div><button type="button" class="go more"', "</a>" + cards + '</div><button type="button" class="go more"')
    bar0 = re.search(r'id="c-cam">.*?(<span class="bar".*?</span>)', b, re.S)[1]   # 세 결과가 모두 있는 막대를 본으로 쓴다
    for c in ("pose", "cam"):
        n = cnt([i for i in D if i["cat"] == c]); o = sum(i["cat"] == c for i in OLD)
        def cat(m):
            s = m[0]; q = [seq(z, l, w) for z, w in zip(re.findall(r'aria-label="[^"]*"|title="[^"]*"', bar0), [n] + [[y] for y in n])]
            nb = iter(q); s = sub(s, r'<span class="bar".*?</span>', lambda _: re.sub(r'aria-label="[^"]*"|title="[^"]*"', lambda _: next(nb), bar0))
            fl, em = iter(n), iter(n); s = re.sub(r"flex:\d+", lambda _: f"flex:{next(fl)}", s); s = re.sub(r"<em>\d+</em>", lambda _: f"<em>{next(em)}</em>", s)
            s = sub(s, r"<small>.*?</small>", lambda z: seq(z[0], l, [sum(n)])); s = sub(s, r'<button type="button" class="go".*?</button>', lambda z: one(z[0], str(o), str(sum(n))))
            if c == "pose":
                s = sub(s, r'(<div class="body"><p>.*?)</p>', lambda z: z[1] + ("" if l in ("zh", "ja") else " ") + a["pose"] + "</p>")
                e = re.findall(r'<a class="ex".*?</a>', s, re.S)[0]; x = next(i for i in NEW if i["v"] == "A"); nm = E(a["c"]["fold"][0], False); old = re.search(r"</span><b>(.*?)</b>", e)[1]
                e = re.sub(r'href="[^"]*"', f'href="{x["url"]}"', e); e = re.sub(r'src="[^"]*"', f'src="assets/all/{x["key"]}.webp"', e); e = e.replace(old, nm).replace('height="300"', 'height="113"')
                e = sub(e, r'<span class="tag.*?</span>', lambda _: '<span class="tag v-a">' + re.sub(r"\\(.)", r"\1", lab[2]) + "</span>"); s = one(s, "</a></div><p>", "</a>" + e + "</div><p>")
            return s
        b = sub(b, rf'<details class="cat" id="c-{c}">.*?</details>', cat)
    def tbl(m):
        rows = re.findall(r"<tr>.*?</tr>", m[0], re.S); out = m[0]
        for r, c in zip(rows[1:-1], ORDER):
            n = cnt([i for i in D if i["cat"] == c]); w = iter(n + [sum(n)]); out = out.replace(r, re.sub(r"<td>\d+</td>", lambda _: f"<td>{next(w)}</td>", r))
        w = iter(T + [N]); return out.replace(rows[-1], re.sub(r"<th>\d+</th>", lambda _: f"<th>{next(w)}</th>", rows[-1]))
    b = sub(b, r'<details class="st-tbl">.*?</details>', tbl)
    open(p, "w", encoding="utf-8").write(head + "<body" + b); print(l, "ok")
