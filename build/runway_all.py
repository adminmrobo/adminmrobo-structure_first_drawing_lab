# -*- coding: utf-8 -*-
"""1관 통합 드로잉 규칙서 — runway_all.html.
python3 build/runway_all.py : build/runway_all_data.json(13편의 런웨이 규칙)을 읽어 runway_all.html, docs/runway_all.json 을 쓴다."""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open(os.path.join(ROOT, "build", "runway_all_data.json"), encoding="utf-8"))
E = lambda t: html.escape(str(t), quote=True)
MODELS = ["haru", "sia", "moa"]
NAME = {"haru": "하루", "sia": "시아", "moa": "모아"}
MARK = {"o": 2, "~": 1, "x": 0}


def has_img(k):
    return os.path.exists(os.path.join(ROOT, "assets", "img", k + ".webp"))


def art(k, alt, ar):
    if has_img(k):
        return f'<figure class="rw-art"><img src="assets/img/{k}.webp" alt="{E(alt)}" loading="lazy"></figure>'
    return f'<figure class="rw-art"><div class="ph" style="aspect-ratio:{ar}" role="img" aria-label="{E(alt)}"><b>그림 준비 중</b><span>{k}</span></div></figure>'


def site(s):
    return f"https://adminmrobo.github.io/{s['repo']}/"


def tally():
    """심사가 끝난 편만 모아 줄별 결과를 센다."""
    rows, done = [], 0
    for s in A["series"]:
        j = s.get("judging") or {}
        if not j.get("s1"):
            continue
        done += 1
        for m in MODELS:
            for st in ("s1", "s2"):
                x = (j.get(st) or {}).get(m)
                if x:
                    rows.append((s["short"], m, st, x))
    return rows, done


def main():
    S = A["series"]
    base = A["baseline"]
    chars = A["chars"]
    rows, done = tally()
    if done:
        tot = {st: [0, 0] for st in ("s1", "s2")}
        for _, _, st, x in rows:
            v = x.get("rules", []) + [x.get("fixed"), x.get("base")]
            tot[st][0] += sum(MARK.get(a, 0) for a in v)
            tot[st][1] += 2 * len(v)
        res = (f"<p>심사를 마친 {done}편 기준 — 1세트(규칙 그대로) {tot['s1'][0]}/{tot['s1'][1]}점, 2세트(보강판) {tot['s2'][0]}/{tot['s2'][1]}점. "
               f"모델 39명 가운데 1세트가 이긴 경우는 {sum(1 for s in S for m in MODELS if (s.get('final') or {}).get(m) == 's1')}번입니다.</p>")
    else:
        res = "<p class='muted'>각 편의 심사가 끝나면 여기에 편별 결과와 AI가 자주 놓친 줄을 모읍니다. 지금은 13편 모두 그림을 기다리는 중입니다.</p>"

    L = A.get("lessons") or []
    lessons = ("<h3>13편에서 되풀이된 것</h3><ol>" + "".join(f"<li><b>{E(a)}</b> — {E(b)}</li>" for a, b in L) + "</ol>") if L else ""
    trs = []
    for s in S:
        cells = []
        for m in MODELS:
            cells.append("<td><ol>" + "".join(f"<li>{E(r[0])}</li>" for r in s["rules"][m]) + "</ol></td>")
        trs.append(f'<tr><th><a href="{site(s)}runway.html">{E(s["short"])}</a><small>{E(s["theme"])}</small></th>{"".join(cells)}</tr>')

    css = open(os.path.join(ROOT, "build", "runway_all.css"), encoding="utf-8").read() if os.path.exists(os.path.join(ROOT, "build", "runway_all.css")) else ""
    page = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>1관 통합 드로잉 규칙서 — 규칙으로 그리는 캐릭터</title>
<meta name="description" content="1관 13편의 런웨이 규칙 카드(하루 형태 · 시아 표현 · 모아 마감)를 한곳에 모은 통합 드로잉 규칙서.">
<meta property="og:image" content="assets/img/runway_all_cover.webp">
<style>
:root{{--rule:#d5dbe2;--panel:#f6f8fa;--panel2:#eef2f6;--text:#16212b;--muted:#5b6874;--teal:#0f8f84;--blue:#2458d6;--haru:#c42a6e;--sia:#3d3d52;--moa:#93651a;
--font:"IBM Plex Sans KR","Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",system-ui,sans-serif;color-scheme:light}}
*{{box-sizing:border-box}}body{{margin:0;background:#fff;color:var(--text);font:16px/1.8 var(--font);word-break:keep-all;overflow-x:hidden}}a{{color:var(--blue)}}
.wrap{{max-width:1180px;margin:0 auto;padding:0 18px}}h1{{font-size:clamp(28px,4.6vw,44px);line-height:1.25;margin:6px 0 10px}}h2{{font-size:clamp(22px,3vw,28px);margin:0 0 10px}}
section{{padding:28px 0;border-top:1px solid var(--panel2)}}.kicker{{color:var(--teal);font-weight:700;font-size:13px}}.muted{{color:var(--muted)}}
nav.rw{{position:sticky;top:0;background:rgba(255,255,255,.96);border-bottom:1px solid var(--rule);z-index:5}}nav.rw .in{{max-width:1180px;margin:0 auto;padding:8px 18px;display:flex;gap:14px;overflow-x:auto;white-space:nowrap;font-size:14px}}nav.rw a{{text-decoration:none}}
.cover img{{width:100%;display:block}}.rw-art{{margin:0}}.rw-art img{{width:100%;border-radius:12px}}.cover .rw-art img{{border-radius:0}}
.ph{{display:flex;flex-direction:column;justify-content:center;align-items:center;background:repeating-linear-gradient(45deg,var(--panel),var(--panel) 10px,var(--panel2) 10px,var(--panel2) 20px);border:1px dashed var(--rule);color:var(--muted);width:100%}}.ph span{{font:12px ui-monospace,monospace}}
.three{{background:var(--panel);border:1px solid var(--rule);border-radius:14px;padding:16px 18px}}.three ul{{margin:0;padding-left:20px}}
.tbl{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;min-width:860px;font-size:14px}}th,td{{border-bottom:1px solid var(--panel2);padding:8px;vertical-align:top;text-align:left}}
thead th{{position:sticky;top:0;background:#fff}}th small{{display:block;color:var(--muted);font-weight:400}}td ol{{margin:0;padding-left:18px}}
thead th.haru{{color:var(--haru)}}thead th.sia{{color:var(--sia)}}thead th.moa{{color:var(--moa)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:12px}}.card{{border:1px solid var(--rule);border-radius:14px;padding:12px 14px}}
footer{{border-top:1px solid var(--rule);padding:24px 0 40px;font-size:14px;color:var(--muted)}}
</style></head><body>
<nav class="rw"><div class="in"><a href="index.html">← 본편 목차</a><a href="#summary">세 줄 요약</a><a href="#base">기준선</a><a href="#cast">고정값</a><a href="#all">13편 규칙</a><a href="#result">심사 모음</a></div></nav>
<div class="cover">{art('runway_all_cover', '1관 통합 드로잉 규칙서 표지 — 열세 개의 런웨이가 한 무대로 이어진다', '16/9')}</div>
<header><div class="wrap" style="padding:18px 18px 4px"><span class="kicker">1관 · 규칙으로 그리는 캐릭터 · 통합본</span>
<h1>1관 통합 드로잉 규칙서</h1>
<p>1관 13편의 마지막 장 「런웨이 — AI에게 건네는 드로잉 규칙」에서 하루(형태)·시아(표현)·모아(마감)가 AI에게 건넨 규칙 카드를 한곳에 모았습니다. 편마다 규칙 그대로(1세트)와 보강판(2세트)을 그려 심사했고, 그 결과도 여기에 모읍니다.</p>
<p class="muted" style="font-size:14px">글 · 안상선 ((주)M-Robo 대표) · <a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">저자 소개</a> · {A['date']} · v{A['version']}</p></div></header>
<section id="summary"><div class="wrap"><div class="three"><h2>처음 오신 분께 — 세 줄 요약</h2><ul>
<li><b>무엇을</b> — 13편 × 규칙 카드 3장 = 117줄의 드로잉 규칙과, 모든 그림에 붙는 기준선 4줄.</li>
<li><b>왜 알아야 하나</b> — 같은 인물을 여러 주제로 그릴 때 규칙이 서로 부딪히지 않게 한눈에 봐야 합니다.</li>
<li><b>어디에 쓰나</b> — 그림 주제에 맞는 편의 카드를 골라 요청문에 붙이고, 기준선과 고정값은 언제나 함께 붙입니다.</li></ul></div></div></section>
<section id="base"><div class="wrap"><h2>기준선 — 모든 그림에 붙는 4줄</h2><ol>{''.join(f'<li>{E(k)}<br><code style="font-size:13px;color:var(--muted)">{E(e)}</code></li>' for k, e in base)}</ol></div></section>
<section id="cast"><div class="wrap"><h2>고정값 — 어느 편에서든 바뀌지 않는 것</h2>
{art('runway_all_group', '하루·시아·모아가 런웨이 끝에 나란히 서서 규칙 카드를 들고 있다', '16/9')}
<div class="grid" style="margin-top:12px">{''.join(f'<div class="card"><b>{NAME[m]}</b> · {E(chars[m][1])}<br><code style="font-size:12px;color:var(--muted)">{E(chars[m][2])}</code></div>' for m in MODELS)}</div>
<p>편끼리 겹치는 원리는 하나로 묶어 읽습니다: <b>광원은 하나</b>(본편·실천편·기분 편·디테일 편), <b>무게와 방향은 한쪽으로</b>(본편·옷장 편·머리카락 편·콘티 편), <b>바꾸는 것은 한 번에 하나</b>(표정 편·웃음 편·베리에이션), <b>세기와 축은 숫자로</b>(감정 세기 편·헤어 캐스팅 편). 부딪히는 규칙이 있으면 기준선 → 고정값 → 그 그림의 주제 편 순서로 앞선 것을 따릅니다.</p></div></section>
<section id="all"><div class="wrap"><h2>13편의 규칙 카드</h2><p>편 이름을 누르면 그 편의 런웨이(1·2세트 그림, 심사표, 최종 프롬프트)로 갑니다.</p>
<div class="tbl"><table><thead><tr><th>편</th><th class="haru">하루 · 형태</th><th class="sia">시아 · 표현</th><th class="moa">모아 · 마감</th></tr></thead><tbody>{''.join(trs)}</tbody></table></div>
<p>내려받기: <a href="docs/runway_all.json" download>runway_all.json</a> (13편 규칙·영어 문장·보강판 포함)</p></div></section>
<section id="result"><div class="wrap"><h2>심사 모음 — AI는 어떤 줄을 놓쳤나</h2>{res}{lessons}
<p>규칙은 출발점이지 정답이 아닙니다. 이 이야기는 2관 「AI로 그리는 캐릭터」에서 이어집니다.</p></div></section>
<footer><div class="wrap"><p>각 편의 원리 출처는 그 편의 목차 '원리와 출처'에 있습니다. 규칙 속 숫자는 모두 예시값입니다. 등장인물은 모두 성인이며, 캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.</p>
<p>글 · 안상선 ((주)M-Robo 대표) · {A['date']} · v{A['version']}</p></div></footer></body></html>"""
    open(os.path.join(ROOT, "runway_all.html"), "w", encoding="utf-8").write(page)
    out = dict(title="1관 통합 드로잉 규칙서", version=A["version"], baseline=[dict(ko=k, en=e) for k, e in base],
               characters={m: dict(ko=chars[m][1], en=chars[m][2]) for m in MODELS},
               series=[dict(title=s["short"], url=site(s) + "runway.html",
                            cards={m: [dict(ko=r[0], en=r[1], en_reinforced=r[2]) for r in s["rules"][m]] for m in MODELS},
                            final=s.get("final") or {}) for s in S])
    json.dump(out, open(os.path.join(ROOT, "docs", "runway_all.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("runway_all.html built")


if __name__ == "__main__":
    main()
