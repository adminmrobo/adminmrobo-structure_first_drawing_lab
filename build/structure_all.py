# -*- coding: utf-8 -*-
"""1관 각 편의 구조 분해 결과를 한 장으로 묶는다. python3 build/structure_all.py → structure_all.html + structure_all_summary.json
python3 build/structure_all.py --summary → 요약(structure_all_summary.json)만. ahnboat.xyz 캐릭터 디자인 첫 화면의 안내가 이 요약을 읽는다.
새 편을 더할 때: build/structure_all.json에 그 편의 그림을 넣고 다시 돌리면 편 수·쌍 수·결과가 모두 새로 세어진다.
자료는 build/structure_all.json (쌍마다 갈래·판정·해설). 숫자는 모두 이 자료에서 센다."""
import json, os, html, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); E = html.escape
D = json.load(open(os.path.join(ROOT, "build", "structure_all.json"), encoding="utf-8"))
C = [
 ("cam", "카메라, 원근, 배경", "구조도를 넣는다", "소실점, 거리에 따른 크기, 창틀과 계단의 자리는 문장으로 적기 어렵습니다. 선 몇 개로 그려 주면 배경까지 함께 맞습니다.", "지평선 한 줄과 멀어지는 선 두세 개, 인물의 관절 선이면 충분합니다."),
 ("face", "얼굴의 방향과 비율", "구조도를 넣는다", "얼굴을 얼마나 돌렸는지, 눈 사이가 얼마인지는 자리의 문제입니다. 가운데 선과 눈 선이 그 자리를 정해 줍니다.", "가운데 선, 눈 선, 턱의 겉선을 먼저 그립니다. 고개 각도는 문장에도 숫자로 적습니다."),
 ("sign", "손짓과 기호가 있는 감정", "구조도를 넣는다", "주먹, 손목시계, 떨림 선처럼 얼굴 밖에 놓이는 것이 많습니다. 어디에 놓을지는 구조도가 잘 지킵니다.", "고개와 눈이 서로 다른 쪽을 볼 때는 문장으로 한 번 더 적습니다."),
 ("move", "움직임과 과장", "구조도를 먼저 비튼다", "몸을 지나는 흐름선은 구조도로 잘 옮겨집니다. 하지만 구조도는 원래 그림보다 더 크게 과장해 주지 않습니다.", "더 웃기거나 더 세게 만들고 싶으면 구조도의 선부터 더 크게 휘게 합니다."),
 ("cloth", "의상과 옷 주름", "자리는 구조도, 정도는 문장", "방패, 목도리, 망토의 자리는 구조도가 정확합니다. 프릴의 풍성함이나 주름의 세기는 문장이 더 잘 통합니다.", "겉선이 겹치면 앞치마나 다른 옷으로 읽힐 수 있으니 옷마다 선을 나눕니다."),
 ("hair", "머리 모양", "이름이 있으면 문장", "단발, 포니테일, 땋은 머리는 이름만 적어도 나옵니다. 번의 정확한 자리나 어깨에서 꺾이는 자리는 구조도가 필요합니다.", "흐트러진 머리는 문장에 맡깁니다. 구조도의 선이 가닥을 얌전하게 붙잡습니다."),
 ("pose", "자세와 팔다리", "보통은 문장으로 충분", "서기, 앉기, 걷기, 숙이기는 문장만으로도 비슷했습니다. 굳은 몸을 고치거나 발판의 높이를 맞출 때, 두 사람이 맞붙어 싸울 때는 구조도가 나은 일이 많았습니다.", "좌우를 꼭 적습니다. ‘오른손, 화면 왼쪽’처럼 두 번 적으면 잘 지켜집니다."),
 ("light", "빛과 그림자", "문장으로 충분", "역광, 가장자리 빛, 창가의 빛은 이름이 분명해 AI가 잘 알아듣습니다.", "배경을 밝게 하라는 문장이 남아 있으면 어두운 장면과 부딪힙니다. 먼저 지웁니다."),
 ("expr", "표정", "문장으로 충분", "기쁨, 분노, 슬픔처럼 널리 알려진 표정은 문장만으로도 같은 세기로 나왔습니다. 눈동자를 점처럼 줄이거나 입을 비트는 일은 구조도가 나았습니다.", "눈썹, 눈, 입을 한 줄씩 나누어 적습니다."),
 ("style", "화풍", "문장으로 충분", "셀화, 펜 선, 먹붓은 모두 문장만으로 바뀌었습니다. 다만 세 쌍뿐이라 참고만 하는 것이 좋습니다.", "화풍 문장은 요청문의 마지막에 한 줄로 모아 적습니다."),
]
V = {"B": ("구조도를 넣은 쪽이 나음", "v-b"), "=": ("둘이 비슷함", "v-e"), "A": ("문장만 넣은 쪽이 나음", "v-a")}
cnt = lambda X: {v: sum(i["v"] == v for i in X) for v in "B=A"}
T = cnt(D); N = len(D)
REPOS = list(dict.fromkeys(re.search(r"github\.io/([^/]+)/", i["url"]).group(1) for i in D)); K = len(REPOS)   # 담긴 편
def summary():
    """첫 화면 안내용 요약: 편 수·쌍 수·결과별 수와 예시 한 장씩(갈래가 겹치지 않게, 세로 그림만)"""
    ex, used = {}, set()
    for v in "B=A":
        i = next((i for i in D if i["v"] == v and i["h"] == 300 and i["cat"] not in used), None)
        if i: used.add(i["cat"]); ex[v] = {"img": f"assets/all/{i['key']}.webp", "name": i["name"], "url": i["url"]}
    o = {"pairs": N, "volumes": K, "repos": REPOS, "result": T, "examples": ex}
    json.dump(o, open(os.path.join(ROOT, "structure_all_summary.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("요약:", K, "편", N, "쌍", T)
summary()
if "--summary" in sys.argv: sys.exit()
TRAP = [
 ("try_frame", "구도를 한 줄로 적습니다", "상반신만 그린 구조도를 넣었는데 온몸이 나오고 다리까지 벌어졌습니다. ‘머리부터 허리까지, 온몸이 아님’이라고 적자 고쳐졌습니다."),
 ("try_glass", "구조도에 그린 것만 설명합니다", "설명에 ‘초록은 안경’이라고 적었더니, 안경을 그리지 않았는데도 인물이 안경을 썼습니다."),
 ("try_mark", "원래 인물의 표지를 지웁니다", "하루의 구조를 모아에게 옮기자 하루의 번과 분홍 가닥까지 따라왔습니다. 구조도에는 번이 없었는데, 문장에 ‘번 두 개를 지킬 것’이라는 말이 남아 있었습니다."),
 ("try_color", "색은 표시일 뿐이라고 적습니다", "눈썹을 빨간 선으로 그렸더니 눈썹이 빨갛게 나왔습니다. 문장으로 막아도 조금 남을 때가 있어, 눈썹은 머리색으로 그리는 편이 낫습니다."),
 ("try_line", "은은한 것은 은은하다고 적습니다", "윤기를 ‘끊기지 않고 뚜렷하게 밝게’라고 적었더니 하얀 머리띠처럼 나왔습니다. 구조도를 넣지 않은 그림에서도 같았습니다."),
 ("try_box", "상자라는 말은 그림으로 보여 줍니다", "‘상자 두 개를 틈을 두고 쌓는다’고 문장으로만 적었더니 니트가 두 조각으로 나뉘었습니다."),
 ("try_edge", "바깥 윤곽선은 가닥으로 읽힙니다", "머리 전체의 경계를 뾰족한 선으로 그렸더니 정수리에 뿔 같은 가닥이 생겼습니다."),
 ("try_prop", "없어야 할 것도 적습니다", "바라지 않은 스케치북이 기준 그림에서 따라왔습니다. ‘손은 비어 있다’처럼 적어 둡니다. 표정도 적지 않으면 기준 그림의 웃음이 따라옵니다."),
]
TPL = """Illustration, vertical 2:3.
The FIRST attached image is a structure guide (colored lines on white). Follow its positions, angles, sizes and framing exactly, but do NOT draw the guide lines, dots or colors in the final picture. (여기에 색마다 무엇인지 적기 — 실제로 그린 것만)
The guide colors only label the parts: eyebrows, eyes and hair keep the character's own natural colors. Do not add glasses, accessories or hair strands that are not described below.
Character: (인물과 옷). Match the face, hair, colors and accessories of the SECOND attached image; the clothes are as written here.
Pose: (자세 — 오른손·왼손과 화면의 왼쪽·오른쪽을 함께)
Expression: (표정 — 적지 않으면 기준 그림의 표정이 따라옴)
Framing: (얼굴 / 허리까지 / 온몸)
Hands: (든 것이 없으면 empty hands)
Art style: (화풍 한 줄). Background: (배경 한 줄)."""
def bar(n, tot):
    lab = " · ".join(f"{V[v][0]} {n[v]}쌍" for v in "B=A")
    seg = "".join(f'<i class="{V[v][1]}" style="flex:{n[v]}" title="{V[v][0]}: {n[v]}쌍"><em>{n[v]}</em></i>' for v in "B=A" if n[v])
    return f'<span class="bar" role="img" aria-label="{lab}">{seg}</span>'
def row(c):
    X = [i for i in D if i["cat"] == c[0]]; n = cnt(X); ex = ([i for i in X if i["v"] == "B"][:1] + [i for i in X if i["v"] == "="][:1] + [i for i in X if i["v"] == "A"][:1])
    e = "".join(f'<a class="ex" href="{i["url"]}"><img src="assets/all/{i["key"]}.webp" alt="{E(i["name"])} — 문장만, 구조도, 구조도까지 넣은 결과" width="608" height="{i["h"]}" loading="lazy"><span class="abc"><i>문장만</i><i>구조도</i><i>구조도까지</i></span><b>{E(i["name"])}</b><span class="tag {V[i["v"]][1]}">{V[i["v"]][0]}</span></a>' for i in ex)
    return f'<details class="cat" id="c-{c[0]}"><summary><span class="nm">{E(c[1])}<small>{len(X)}쌍</small></span>{bar(n, len(X))}<span class="rec">{E(c[2])}</span></summary><div class="body"><p>{E(c[3])}</p><p><b>이렇게 해 보세요.</b> {E(c[4])}</p><div class="exs">{e}</div><p><button type="button" class="go" data-cat="{c[0]}">이 갈래의 그림 {len(X)}쌍 모두 보기</button></p></div></details>'
def card(i): return f'<a class="card" data-c="{i["cat"]}" data-v="{V[i["v"]][1]}" href="{i["url"]}"><img src="assets/all/{i["key"]}.webp" alt="" width="608" height="{i["h"]}" loading="lazy"><b>{E(i["name"])}</b><small>{E(i["short"])} · {E(i["to"])}</small><span class="tag {V[i["v"]][1]}">{V[i["v"]][0]}</span><p>{E(i["txt"])}</p></a>'
CSS = """.v-b{--k:#2458d6}.v-e{--k:#c3ccd6}.v-a{--k:#e8731a}.big{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:18px 0}.big div{border:1px solid var(--rule);border-top:6px solid var(--k);border-radius:12px;padding:14px 16px;background:#fff}.big b{display:block;font-size:38px;line-height:1.15;color:var(--text)}.big span{color:var(--muted)}
.ask{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;padding:0;margin:18px 0 0;list-style:none}.ask li{border:1px solid var(--rule);border-radius:14px;padding:16px 18px;background:#fff}.ask b{display:block;font-size:19px;line-height:1.45;margin-bottom:6px}.ask strong{color:var(--navy)}
.lg{display:flex;flex-wrap:wrap;gap:6px 18px;list-style:none;padding:0;margin:10px 0}.lg i{display:inline-block;width:14px;height:14px;border-radius:4px;background:var(--k);margin-right:7px;vertical-align:-2px}
.cat{border-bottom:1px solid var(--rule)}.cat summary{display:grid;grid-template-columns:200px minmax(0,1fr) 210px;gap:16px;align-items:center;padding:12px 6px;min-height:56px;cursor:pointer;list-style:none}.cat summary::-webkit-details-marker{display:none}.cat summary:hover{background:var(--panel)}.nm{font-weight:700}.nm small{display:block;font-weight:400;color:var(--muted)}.rec{font-weight:700;color:var(--navy)}.rec:after{content:"＋";float:right;color:var(--muted)}.cat[open] .rec:after{content:"－"}
.bar{display:flex;gap:2px;height:26px}.bar i{background:var(--k);display:flex;align-items:center;justify-content:center;min-width:22px}.bar i:first-child{border-radius:4px 0 0 4px}.bar i:last-child{border-radius:0 4px 4px 0}.bar i:only-child{border-radius:4px}.bar em{font-style:normal;font-size:14px;font-weight:700;color:#16212b}.bar .v-b em{color:#fff}
.body{padding:2px 6px 18px}.body .go{margin-top:16px}.more{display:block;margin:20px auto 0}.exs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}.ex,.card{display:block;border:1px solid var(--rule);border-radius:12px;overflow:hidden;background:#fff;color:inherit;text-decoration:none;padding-bottom:12px}.ex:hover,.card:hover{border-color:var(--blue)}.ex img,.card img{display:block;width:100%;height:auto;background:#fff}.ex b,.card b{display:block;padding:8px 12px 2px}.card small{display:block;padding:0 12px;color:var(--muted)}.card p{margin:8px 12px 0;font-size:15px;line-height:1.6}.abc{display:grid;grid-template-columns:repeat(3,1fr);text-align:center;font-size:13px;color:var(--muted);border-bottom:1px solid var(--rule);padding:3px 0}.abc i{font-style:normal}.tag{display:inline-flex;align-items:center;margin:6px 12px 0;font-size:14px}.tag:before{content:"";width:12px;height:12px;border-radius:4px;background:var(--k);margin-right:7px}
.go,.fl button{font:inherit;min-height:44px;padding:8px 15px;border:1px solid var(--rule);border-radius:9px;background:#fff;color:var(--text);cursor:pointer}.go{font-weight:700;color:var(--navy);border-color:var(--navy)}.fl{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}.fl button[aria-pressed=true]{background:var(--navy);color:#fff;border-color:var(--navy)}.gal{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:14px}.gal .card[hidden],.more[hidden]{display:none}
.trap{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;list-style:none;padding:0;margin:16px 0 0}.trap li{border:1px solid var(--rule);border-radius:12px;overflow:hidden;background:#fff}.trap img{display:block;width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;object-position:50% 0}.trap a{display:block;height:100%;color:inherit;text-decoration:none}.trap li:hover{border-color:var(--blue)}.trap em{display:block;padding:0 14px 14px;font-style:normal;font-weight:700;color:var(--blue)}.trap b{display:block;padding:12px 14px 4px;line-height:1.4}.trap p{margin:0;padding:0 14px 14px;font-size:15.5px;line-height:1.65}
.tpl{white-space:pre-wrap;overflow-wrap:anywhere;font-size:14.5px;line-height:1.7;background:var(--panel);border:1px solid var(--rule);border-radius:12px;padding:16px;color:var(--text)}.tb{overflow-x:auto}.tb table{border-collapse:collapse;min-width:520px}.tb td,.tb th{border-bottom:1px solid var(--rule);padding:7px 12px;text-align:right}.tb td:first-child,.tb th:first-child{text-align:left}
@media(max-width:860px){.ask,.exs,.gal{grid-template-columns:1fr}.trap{grid-template-columns:repeat(2,minmax(0,1fr))}.cat summary{grid-template-columns:minmax(0,1fr) auto;gap:6px 12px}.cat .bar{grid-column:1/-1;grid-row:2}.rec{text-align:right}.rec:after{margin-left:8px}.big b{font-size:30px}.big div{padding:10px 10px}.big span{font-size:14px;display:block;line-height:1.4}}@media(max-width:480px){.trap{grid-template-columns:1fr}.trap img{aspect-ratio:4/3}}"""
JS = """(function(){var c='all',v='all',lim=18,M=document.getElementById('more'),G=[].slice.call(document.querySelectorAll('.gal .card')),n=document.getElementById('cnt');function f(){var k=0;G.forEach(function(e){var s=(c=='all'||e.dataset.c==c)&&(v=='all'||e.dataset.v==v);if(s)k++;e.hidden=!s||k>lim});M.hidden=k<=lim;n.textContent=k;document.querySelectorAll('[data-fc]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.fc==c)});document.querySelectorAll('[data-fv]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.fv==v)})}
document.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;if(b.dataset.fc){c=b.dataset.fc;f()}else if(b.dataset.fv){v=b.dataset.fv;f()}else if(b.id=='more'){lim=999;f()}else if(b.dataset.cat){c=b.dataset.cat;v='all';f();document.getElementById('all').scrollIntoView()}else if(b.id=='cp'){var p=document.getElementById('tpl'),o=b.textContent,r=document.createRange();r.selectNodeContents(p);var s=getSelection();s.removeAllRanges();s.addRange(r);if(navigator.clipboard)navigator.clipboard.writeText(p.textContent).then(function(){b.textContent=b.dataset.ok;setTimeout(function(){b.textContent=o},1500)},function(){})}});f()})();"""
url = "https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/"
desc = f"같은 요청을 문장만으로, 또 구조도까지 넣어 만든 그림 {N}쌍을 견주어 언제 구조도가 필요한지 정리합니다."
tab = "".join("<tr><td>" + E(c[1]) + "</td>" + "".join(f"<td>{cnt([i for i in D if i['cat'] == c[0]])[v]}</td>" for v in "B=A") + f"<td>{sum(i['cat'] == c[0] for i in D)}</td></tr>" for c in C)
lg = "".join(f'<li class="{V[v][1]}"><i></i>{V[v][0]}</li>' for v in "B=A")
H = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>구조도를 그릴까, 문장으로 충분할까 — 구조 먼저 그리기 1관 통합 정리</title><meta name="description" content="{desc}">
<meta property="og:type" content="article"><meta property="og:title" content="구조도를 그릴까, 문장으로 충분할까"><meta property="og:description" content="{desc}"><meta property="og:image" content="{url}assets/og/og_index.jpg"><meta property="og:url" content="{url}structure_all.html"><meta name="twitter:card" content="summary_large_image"><meta name="author" content="안상선">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="assets/lab.css"><style>{CSS}</style></head>
<body><nav class="top"><div class="row"><a class="logo" href="index.html">구조 먼저 그리기 <i>· 통합 정리</i></a><div class="links"><a href="#ask">세 가지 질문</a><a href="#cats">갈래별 결과</a><a href="#trap">실패에서 배운 것</a><a href="#write">요청문 틀</a><a href="#all">그림 {N}쌍</a></div></div></nav>
<header class="hero"><div class="wrap"><span class="kicker">1관 {K}편 통합 정리</span><h1>구조도를 그릴까,<br>문장으로 충분할까</h1><p class="lead">같은 요청을 한 번은 문장만으로, 한 번은 구조도까지 넣어 만들었습니다. 그렇게 만든 그림 {N}쌍의 답은 간단합니다. <b>자리는 구조도에, 느낌과 화풍은 문장에</b> 맡기면 됩니다.</p>
<div class="big">{"".join(f'<div class="{V[v][1]}"><b>{T[v]}쌍</b><span>{V[v][0]}</span></div>' for v in "B=A")}</div>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">저자 소개</a> · 2026-12-25 · v1.0</p></div></header>
<section id="ask"><div class="wrap"><h2>그리기 전에 세 가지만 묻습니다</h2><ol class="ask"><li><b>손가락으로 짚을 수 있나요?</b>“창틀은 여기, 손은 여기”처럼 자리를 짚어야 한다면 <strong>구조도</strong>를 그립니다.</li><li><b>부르는 이름이 있나요?</b>기쁨, 단발, 역광, 먹붓처럼 이름이 있으면 <strong>문장</strong>으로 충분합니다.</li><li><b>더 크게, 더 흐트러지게 하고 싶나요?</b>자유로움은 <strong>문장</strong>에 맡깁니다. 구조도를 쓴다면 선부터 더 비틀어 그립니다.</li></ol></div></section>
<section id="cats"><div class="wrap"><h2>무엇을 그리느냐에 따라 답이 다릅니다</h2><p>위로 갈수록 구조도의 도움이 컸던 갈래입니다. 줄을 누르면 추천하는 방법과 예시가 열립니다.</p><ul class="lg">{lg}</ul>{"".join(row(c) for c in C)}
<details class="st-tbl"><summary style="padding:12px 0;cursor:pointer;color:var(--blue)">숫자를 표로 보기</summary><div class="tb"><table><tr><th>갈래</th><th>구조도를 넣은 쪽</th><th>비슷함</th><th>문장만 넣은 쪽</th><th>모두</th></tr>{tab}<tr><th>모두</th>{"".join(f"<th>{T[v]}</th>" for v in "B=A")}<th>{N}</th></tr></table></div></details></div></section>
<section id="trap"><div class="wrap"><h2>실패한 그림이 알려 준 여덟 가지</h2><p>요청문이나 구조도가 조금만 어긋나도 엉뚱한 그림이 나옵니다. 아래 그림은 모두 실제로 나온 결과입니다. 그림을 누르면 어디가 왜 틀렸는지 볼 수 있습니다.</p><ul class="trap">{"".join(f'<li><a href="failure_analysis.html#{k[4:]}"><img src="assets/all/{k}.webp" alt="{E(t)}" width="360" height="540" loading="lazy"><b>{n}. {E(t)}</b><p>{E(p)}</p><em>무엇이 틀렸나 보기</em></a></li>' for n, (k, t, p) in enumerate(TRAP, 1))}</ul>
<p style="margin-top:18px">하나 더 있습니다. <b>구조도는 원래 그림의 약점도 옮깁니다.</b> 몸통이 곧던 그림은 구조도를 넣은 쪽도 곧았습니다. 고치고 싶은 점은 문장보다 구조도에서 먼저 고칩니다.</p></div></section>
<section id="write"><div class="wrap"><h2>구조도와 함께 쓰는 요청문 틀</h2><p>첨부하는 순서가 중요합니다. <b>구조도가 첫 번째, 인물의 기준 그림이 그다음</b>입니다. 괄호 안만 바꿔 씁니다. 문장만 쓸 때는 구조도를 설명하는 두 문단을 빼고, SECOND를 지우면 됩니다.</p><pre class="tpl" id="tpl">{E(TPL)}</pre><p><button type="button" class="go" id="cp" data-ok="복사했습니다">요청문 틀 복사</button></p></div></section>
<section id="all"><div class="wrap"><h2>그림 {N}쌍 모두 보기</h2><p>왼쪽이 문장만 넣은 결과, 가운데가 구조도, 오른쪽이 구조도까지 넣은 결과입니다. 해설에서 A는 문장만, B는 구조도까지 넣은 그림을 가리킵니다. 누르면 그 편의 설명으로 갑니다.</p>
<div class="fl" role="group" aria-label="결과로 고르기"><button type="button" data-fv="all" aria-pressed="true">모든 결과</button>{"".join(f'<button type="button" data-fv="{V[v][1]}" aria-pressed="false">{V[v][0]}</button>' for v in "B=A")}</div>
<div class="fl" role="group" aria-label="갈래로 고르기"><button type="button" data-fc="all" aria-pressed="true">모든 갈래</button>{"".join(f'<button type="button" data-fc="{c[0]}" aria-pressed="false">{E(c[1])}</button>' for c in C)}</div>
<p class="muted" aria-live="polite">지금 보이는 그림: <b id="cnt">{N}</b>쌍</p><div class="gal">{"".join(card(i) for i in D)}</div><button type="button" class="go more" id="more">나머지 그림도 모두 보기</button></div></section>
<section id="limit"><div class="wrap"><h2>이 결과를 읽을 때 조심할 점</h2><ul><li>요청문 하나에 그림을 한 번씩만 만들었습니다. 다시 만들면 결과가 달라질 수 있습니다.</li><li>그림 {N * 2}장 가운데 50장은 요청문의 잘못을 고쳐 다시 만든 것입니다.</li><li>얼굴 편, 몸 부품 편, 옷장 편은 두 그림의 요청문 조건이 조금 다릅니다. 얼굴 편은 문장만 넣은 쪽에만 구도 문장이 들어 있습니다.</li><li>어느 쪽이 나은지는 그림을 나란히 놓고 구조도를 겹쳐 보며 정했습니다. 판정에는 AI의 도움을 받았고, 보는 사람에 따라 다를 수 있습니다.</li><li>갈래마다 그림의 수가 {min(sum(cnt([i for i in D if i["cat"] == c[0]]).values()) for c in C)}쌍에서 {max(sum(cnt([i for i in D if i["cat"] == c[0]]).values()) for c in C)}쌍으로 다릅니다. 비율보다 경향으로 보는 것이 좋습니다.</li><li>챗GPT의 그림 생성 기능으로 만들었습니다. 다른 도구에서는 다를 수 있습니다.</li></ul></div></section>
<footer><div class="wrap"><p>등장인물은 모두 성인입니다. 캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.</p><p><a href="index.html">첫 편 목차</a> · <a href="runway_all.html">1관 통합 드로잉 규칙서</a> · <a href="https://adminmrobo.github.io/drawing_lab_18/poses.html">18편 포즈 구조도</a></p></div></footer>
<script>{JS}</script></body></html>"""
OUT = os.path.join(ROOT, "structure_all.html")
if os.path.exists(OUT):   # 언어 선택 메뉴와 그림 픽셀 보정 코드는 앞 파일의 것을 그대로 옮긴다
    old = open(OUT, encoding="utf-8").read()
    m = re.search(r"<!-- i18n:switcher -->.*?<!-- /i18n:switcher -->", old, re.S); g = re.search(r"<!-- px-fix v1 -->.*?</script>(<!-- /px-fix -->)?", old, re.S)
    if m: H = H.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + m.group(0), 1)
    if g: H = H.replace("</head>", g.group(0) + "</head>", 1)
open(OUT, "w", encoding="utf-8").write(H); print(N, T, [(c[1], cnt([i for i in D if i["cat"] == c[0]])) for c in C])
