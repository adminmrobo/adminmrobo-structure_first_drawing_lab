# -*- coding: utf-8 -*-
"""실패 그림 여덟 장의 분석 → failure_analysis.html. python3 build/failure_analysis.py
그림은 assets/fail/ (fail 나온 그림, guide 구조도, good 견줄 그림). 표시 번호의 자리는 600×900 기준.
첫 요청문은 각 편 저장소의 기록에서 확인한 문장이다(01편 75da1ca, 06편 ec625bb, 09편 620456a)."""
import os, html
from failure_talk import N, T, R
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); E = html.escape
W = "https://adminmrobo.github.io/"
# state: ok 다시 만들어 확인 / cmp 견준 그림으로 확인 / yet 아직 다시 만들지 않음
S = {"ok": "고쳐서 다시 만들어 확인함", "cmp": "같은 요청의 다른 그림과 견주어 확인함", "yet": "고친 문장으로 아직 다시 만들지 않음"}
F = [
 dict(k="frame", t="상반신을 그렸는데 온몸이 나왔다", kind="빠진 말", src=("기분 편", W+"drawing_lab_01/structure.html#warm"), used=1, st="ok", good="고친 뒤",
  m=[(430,120,"크기가 절반","구조도의 머리는 높이가 320인데 그림의 머리는 150쯤입니다. 약 0.47배로 줄어 구조도의 어깨선이 그림에서는 허리 아래에 놓입니다."),
     (300,650,"없던 하반신","구조도는 팔꿈치 높이에서 끝납니다. 치마, 다리, 구두는 모두 AI가 채운 것입니다."),
     (110,790,"벌어진 다리","두 발이 화면 너비의 절반 넘게 벌어졌습니다. 다리는 구조도에도 문장에도 자세가 없었습니다.")],
  good_pts="감은 눈, 턱 아래에 모은 손, 왼쪽 위에서 오는 빛은 맞게 옮겨졌습니다.",
  a="(구도를 적은 줄이 없음)", b="Framing: upper body from the top of the head to the waist, the figure fills the picture; not a full-body picture."),
 dict(k="glass", t="그리지 않은 안경이 생겼다", kind="잘못 적은 말", src=("표정 편", W+"drawing_lab_06/structure.html#shy"), used=1, st="ok", good="고친 뒤",
  m=[(235,470,"없던 안경","아래쪽만 테가 있는 안경입니다. 구조도에도, 시아의 옷차림 설명에도 안경은 없습니다."),
     (190,350,"올라간 얼굴","구조도의 눈은 위에서 약 57% 자리인데 그림에서는 약 43%입니다. 입도 함께 올라가 구조도의 입은 그림의 옷깃에 놓입니다."),
     (400,485,"이어진 홍조","두 볼에만 진하게 넣으려던 빗금이 코까지 이어졌습니다. 같은 요청문에 ‘두 볼과 코에 걸쳐’라는 말이 함께 있었습니다.")],
  good_pts="화면 오른쪽으로 쏠린 눈동자, 안쪽이 올라간 눈썹, 떨리는 입은 맞게 나왔습니다.",
  a="golden arrow = gaze direction, green = glasses, yellow = hand", b="golden arrow = gaze direction, yellow = hand … Do not add glasses, accessories or hair strands that are not described below."),
 dict(k="mark", t="모아에게 하루의 머리가 섞였다", kind="잘못 적은 말", src=("헤어 캐스팅 편", W+"drawing_lab_09/structure.html#dark"), used=1, st="ok", good="고친 뒤",
  m=[(428,50,"하루의 번","머리 양쪽에 번이 생겼습니다. 구조도에는 번을 뜻하는 초록 원이 없습니다."),
     (245,38,"하루의 남색 줄","앞머리 가운데의 남색 줄은 하루를 알아보게 하는 표지입니다. 긴 머리에도 한 가닥 더 있습니다."),
     (490,420,"하루의 분홍 가닥","분홍색이 머리 전체가 아니라 가닥으로만 섞였습니다. 베이지색과 분홍색을 둘 다 지키려 한 모습입니다."),
     (270,790,"온몸으로 나옴","1번 그림과 같은 문제입니다. 이 요청문에도 구도 줄이 없었습니다.")],
  good_pts="머리띠, 호박색 눈, 카디건과 차가운 표정은 모아의 것으로 나왔습니다. 다만 리본은 양쪽에 하나씩 생겼습니다.",
  a="Keep: two buns, the navy streak and the pink color, so she is still recognizable.", b="Keep: her ash-beige hair color and the white frilled headband, so she is still recognizable; no buns, no pink or navy strands."),
 dict(k="color", t="눈썹이 구조도처럼 빨갛다", kind="구조도의 선", src=("디테일 편", W+"drawing_lab_04/structure.html#turn"), used=1, st="ok", good="문장만 넣은 그림",
  m=[(250,268,"빨간 눈썹","머리보다 훨씬 진한 빨강입니다. 옆의 문장만 넣은 그림에서는 눈썹이 붉은 기가 도는 갈색 가는 선입니다."),
     (505,350,"같은 자리, 같은 굵기","두 눈썹의 자리와 길이가 구조도의 빨간 선과 거의 겹칩니다. 자리를 따르면서 색까지 가져왔습니다."),
     (300,615,"짧아진 턱","구조도의 턱끝은 660인데 그림에서는 600쯤입니다. 입도 구조도보다 위에 있습니다.")],
  good_pts="먼 쪽 눈이 좁아지고 고개가 돌아간 정도는 구조도를 잘 따랐습니다. 눈동자의 파란색은 하루의 원래 색과 구조도의 색이 우연히 같아 문제가 드러나지 않습니다.",
  a="(눈썹의 색을 적은 줄이 없음)", b="The guide colors only label the parts: eyebrows, eyes and hair keep the character's own natural colors. (구조도의 눈썹도 빨강에서 분홍빛으로 바꾼다)"),
 dict(k="line", t="윤기가 하얀 머리띠가 됐다", kind="잘못 적은 말", src=("머리카락 편", W+"drawing_lab_02/structure.html#shine"), used=1, st="ok", good="문장만 넣은 그림",
  m=[(172,112,"끊기지 않는 하얀 띠","한쪽 끝에서 반대쪽 끝까지 거의 하얀색으로 이어집니다. 머리카락의 윤기는 보통 군데군데 끊기고 머리색이 비칩니다."),
     (440,135,"구조도보다 위","구조도의 띠는 가운데가 118~137인데 그림의 띠는 95~107쯤입니다. 자리도 굵기도 구조도와 같지 않습니다.")],
  good_pts="머리의 둥근 면을 가로지르는 방향과 톱니 모양의 가장자리는 요청한 대로입니다.",
  a="Highlight: one bright curved band wraps around the head below the crown … The highlight band is continuous and clearly brighter than the rest of the hair.", b="Highlight: one soft curved band wraps around the head below the crown … The highlight is a soft, broken band in dark gray-blue, only slightly brighter than the hair; dark strands show through it. Framing: upper body from the top of the head to the waist; not a full-body picture."),
 dict(k="box", t="니트가 두 조각으로 나뉘었다", kind="잘못 적은 말", src=("첫 편", W+"adminmrobo-structure_first_drawing_lab/structure.html#box"), used=0, st="ok", good="구조도까지 넣은 그림",
  m=[(398,312,"벌어진 틈","니트가 가슴 밑에서 끊기고 맨살이 드러났습니다. 몸속 구조를 뜻한 틈이 옷의 틈이 되었습니다."),
     (265,240,"상자 모양의 윗부분","옷이 어깨에서 허리로 좁아지지 않고 네모나게 떨어집니다. 상자라는 말이 옷의 모양에 붙었습니다."),
     (275,400,"상자 모양의 아랫부분","아래 조각도 통처럼 곧습니다. 골반 상자를 옷 한 벌로 그린 것입니다.")],
  good_pts="허리에 얹은 오른손, 앞이 열린 가운, 머리부터 발끝까지의 구도는 맞습니다.",
  a="Body: ribcage box and pelvis box stacked with a small gap at the waist, both facing the viewer.", b="Body: the chest and the hips both face the viewer, with a natural waist between them. The knit top is one continuous piece that covers the waist."),
 dict(k="edge", t="윤곽선이 뿔 같은 가닥이 됐다", kind="구조도의 선", src=("헤어 캐스팅 편", W+"drawing_lab_09/structure.html#villain"), used=1, st="ok", good="문장만 넣은 그림",
  m=[(345,32,"정수리 위의 꺾인 선","머리에서 떨어진 가닥이 꼭대기에서 직각에 가깝게 꺾입니다. 구조도의 주황 선이 꺾이는 자리와 겹칩니다."),
     (125,65,"왼쪽의 뿔","끝이 뾰족하게 솟았다가 바로 내려옵니다. 역시 구조도의 꼭짓점 자리입니다."),
     (480,345,"부러진 듯한 가닥","귀 옆의 가닥도 각지게 꺾였습니다. 머리카락은 휘지만 꺾이지는 않아서 눈에 걸립니다.")],
  good_pts="크기가 다른 번 두 개, 한쪽만 올린 입꼬리, 상반신 구도는 요청대로입니다.",
  a="orange line = only the outer boundary of the whole hair mass (not a strand)", b="(구조도에서 꺾인 윤곽선을 지우고 빨간 점만 남긴다. 이 줄도 요청문에서 뺀다) Length: the loose hair is long and falls behind the shoulders down to the waist; no tall spike on top of the head."),
 dict(k="prop", t="적지 않은 스케치북이 따라왔다", kind="빠진 말", src=("카메라 앵글 편", W+"drawing_lab_15/structure.html#low"), used=0, st="ok", good="구조도까지 넣은 그림",
  m=[(328,330,"없던 스케치북","요청문 어디에도 없는 물건입니다. 함께 넣은 작화선생의 기준 그림에 있던 것입니다."),
     (428,400,"물건에 묶인 팔","화면 오른쪽의 팔이 몸에 붙었습니다. 빈손으로 걷는 옆 그림에서는 이 팔이 바깥으로 흔들립니다.")],
  good_pts="낮은 카메라, 위로 모이는 나무, 커진 앞발은 모두 나왔습니다.",
  a="(손에 무엇이 있는지 적은 줄이 없음)", b="Hands: both hands are empty and swing naturally; no sketchbook, no bag."),
]
KIND = [("빠진 말","적어야 할 것을 적지 않아 AI가 지어내거나 기준 그림에서 가져왔습니다."),("잘못 적은 말","적은 말이 그대로 그림이 되었습니다. AI는 뜻보다 낱말을 따라갑니다."),("구조도의 선","선의 색이나 모양이 그림에 그대로 남았습니다.")]
CSS = """.kinds{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin:18px 0 0}.kinds>div{border:1px solid var(--rule);border-radius:14px;padding:16px 18px}.kinds b{font-size:19px}.kinds ul{margin:8px 0 0;padding:0;list-style:none}.kinds a{display:block;padding:6px 0;line-height:1.5}
.fa{border-top:1px solid var(--rule);padding:44px 0}.fa .meta{color:var(--muted);margin-bottom:16px}.pics{display:grid;grid-template-columns:1.35fr 1fr 1fr;gap:18px;align-items:start}.pics figure{margin:0}.pics figcaption{padding-top:8px;line-height:1.5}.pics figcaption b{display:block}.pic{position:relative;border:1px solid var(--rule);border-radius:12px;overflow:hidden;background:#fff}.pic img{display:block;width:100%;height:auto}.pic .g{position:absolute;inset:0;mix-blend-mode:multiply;opacity:0;transition:opacity .15s}.on .g{opacity:1}.pic i{position:absolute;transform:translate(-50%,-50%);width:30px;height:30px;border-radius:50%;background:var(--red);color:#fff;border:2px solid #fff;font:700 16px/26px var(--font);text-align:center;box-shadow:0 1px 4px rgba(0,0,0,.35)}.none{aspect-ratio:2/3;display:flex;align-items:center;justify-content:center;text-align:center;padding:16px;color:var(--muted);background:var(--panel)}
.go{font:inherit;font-weight:700;min-height:44px;padding:8px 15px;border:1px solid var(--navy);border-radius:9px;background:#fff;color:var(--navy);cursor:pointer;margin-top:10px}.go[aria-pressed=true]{background:var(--navy);color:#fff}.wr{list-style:none;padding:0;margin:0;max-width:820px}.wr li{position:relative;padding:0 0 12px 40px}.wr li>span{position:absolute;left:0;top:2px;width:26px;height:26px;border-radius:50%;background:var(--red);color:#fff;font-weight:700;font-size:15px;line-height:26px;text-align:center}.wr b{display:block}
.fixp{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:8px}.fixp div{background:var(--panel);border:1px solid var(--rule);border-radius:12px;padding:12px 16px}.fixp b{display:block}.fixp .b{background:var(--teal-soft)}.fixp code{white-space:pre-wrap;overflow-wrap:anywhere;font-size:15px;line-height:1.6;word-break:normal}.cry{display:flex;align-items:center;gap:16px;margin:4px 0 26px}.cry img{width:132px;height:132px;border-radius:16px;flex:none;object-fit:cover}.cry .bub{background:var(--blue-soft);border-radius:16px;padding:14px 18px;font-size:18px;line-height:1.65;max-width:640px}.cry b,.hug b{display:block;font-size:14px;line-height:1.5}
.fa .talk{max-width:820px}.fa .line img{width:60px;height:60px}.fa .line .bub{max-width:none;flex:0 1 auto}.hug{display:grid;grid-template-columns:minmax(0,1fr) 150px minmax(0,1fr);gap:18px;align-items:end;background:var(--orange-soft);border-radius:16px;padding:20px 20px 0;margin:10px 0 18px}.hug>div{text-align:center}.hug .bub{background:#fff;border-radius:14px;padding:12px 14px;text-align:left;margin-bottom:10px;line-height:1.6}.hug img{display:block;width:120px;height:120px;margin:0 auto;object-fit:cover;border-radius:14px 14px 0 0}.hug .me img{width:150px;height:150px}.zoom{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin:8px 0 12px}.zoom.n4{grid-template-columns:repeat(4,minmax(0,1fr))}#frame .zoom.n2{max-width:560px}#frame .zoom img{aspect-ratio:2/3}.zoom.n2{grid-template-columns:repeat(2,minmax(0,1fr));max-width:820px}.zoom figure{margin:0}.zoom img{display:block;width:100%;height:auto;border:1px solid var(--rule);border-radius:12px}.zoom figcaption{padding-top:6px;line-height:1.5}.zoom figcaption b{display:block}.full summary{cursor:pointer;color:var(--blue);padding:10px 0;font-weight:700}.fa .cry:last-child{margin:22px 0 0}.st{font-weight:700}.st.ok,.st.cmp{color:var(--green)}.st.yet{color:#a34c06}
@media(max-width:860px){.kinds,.fixp{grid-template-columns:minmax(0,1fr)}.pics{grid-template-columns:1fr 1fr}.pics figure:first-child{grid-column:1/-1}}@media(max-width:560px){.zoom.n4{grid-template-columns:1fr 1fr}.zoom.n3:has(b){grid-template-columns:1fr}.zoom.n3{grid-template-columns:1fr 1fr}.cry{gap:10px}.cry img{width:92px;height:92px}.cry .bub{font-size:16.5px;padding:12px 14px}.hug{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;padding:14px 12px 0}.hug .me{grid-column:1/-1;grid-row:1}.hug .me img{border-radius:14px}.hug img{width:96px;height:96px}.hug .bub{font-size:15px;padding:10px 12px}}"""
def av(c, e, w, alt): return f'<img src="assets/chars/{c}_{e}.webp" alt="{alt}" width="{w}" height="{w}" loading="lazy">'
def nm(c): return f'<b style="color:var({N[c][1]})">{N[c][0]}</b>'
def cry(k):
    t = T[k]; w = t["who"]
    return f'<div class="cry">{av(w,"e21",132,"울고 있는 "+N[w][0])}<div class="bub">{nm(w)}{E(t["cry"])}</div></div>'
def talk(k):
    F = {"j":"jupanbot","f":"fruitfly"}
    return '<div class="talk">' + "".join(f'<div class="line">{av(F[c[0]],"e"+c[1:],96,N[c[0]][0])}<div class="bub">{nm(c[0])}{E(s)}</div></div>' for c, s in T[k]["talk"]) + "</div>"
def hug(k):
    t = T[k]; w = t["who"]; a, b = (f'<div><div class="bub">{nm(c.split("_")[0])}{E(s)}</div>{av(*c.split("_"),120,"위로하는 "+N[c.split("_")[0]][0])}</div>' for c, s in t["hug"])
    return f'<div class="hug">{a}<div class="me">{av(w,"e02",150,"눈물을 그치는 "+N[w][0])}</div>{b}</div>'
def retry(k):
    if k not in R: return ""
    d = R[k]; w = T[k]["who"]; F = {"j":"jupanbot","f":"fruitfly"}
    z = "".join(f'<figure><img src="assets/fail/{i}.webp" alt="{E(a+" — "+b)}" width="600" height="450" loading="lazy"><figcaption><b>{E(a)}</b>{E(b)}</figcaption></figure>' for i,a,b in d["zoom"])
    u = "".join(f'<figure><img src="assets/fail/{i}.webp" alt="{E(a)}" width="600" height="900" loading="lazy"><figcaption>{E(a)}</figcaption></figure>' for i,a in d.get("full",[]))
    t = "".join(f'<div class="line">{av(F[c[0]],"e"+c[1:],96,N[c[0]][0])}<div class="bub">{nm(c[0])}{E(s)}</div></div>' for c,s in d["talk"])
    full = f'<details class="full"><summary>다시 만든 그림 전체 보기</summary><div class="zoom n3">{u}</div></details>' if u else ""
    return f'<h3>고쳐서 다시 만들어 보니</h3><div class="zoom n{len(d["zoom"])}">{z}</div>{full}<div class="talk">{t}</div><div class="cry">{av(w,"e01",132,"웃는 "+N[w][0])}<div class="bub">{nm(w)}{E(d["smile"])}</div></div>'
def sec(n, f):
    pin = "".join(f'<i style="left:{x/6:.1f}%;top:{y/9:.1f}%">{j}</i>' for j,(x,y,_,_) in enumerate(f["m"],1))
    im = lambda s, a, c="": f'<img src="assets/fail/{f["k"]}_{s}.webp" alt="{E(a)}"{c} width="600" height="900" loading="lazy">'
    g = im("guide","구조도 — "+f["t"])
    third = f'<div class="pic">{im("good", f["good"]+" — "+f["t"])}</div>'
    gcap = "<b>함께 넣은 구조도</b>" if f["used"] else "<b>구조도 — 넣지 않음</b>이 그림은 문장만으로 만들었습니다. 견주어 보려고 놓았습니다."
    return f"""<section class="fa" id="{f['k']}"><div class="wrap"><h2>{n}. {E(f['t'])}</h2><p class="meta">어긋난 곳: {f['kind']} · {'구조도와 문장을 함께 넣음' if f['used'] else '문장만 넣음'} · <a href="{f['src'][1]}">{E(f['src'][0])}에서 나온 그림</a></p>
{cry(f['k'])}<div class="pics"><figure><div class="pic" id="p-{f['k']}">{im("fail","실패한 그림 — "+f["t"])}{im("guide","",' class="g"')}{pin}</div><figcaption><b>실패한 그림</b></figcaption><button type="button" class="go" aria-pressed="false" data-p="p-{f['k']}">구조도 겹쳐 보기</button></figure><figure><div class="pic">{g}</div><figcaption>{gcap}</figcaption></figure><figure>{third}<figcaption><b>{f['good']}</b></figcaption></figure></div>
<h3>어디가 틀렸나</h3><ol class="wr">{"".join(f'<li><span>{j}</span><b>{E(a)}</b>{E(b)}</li>' for j,(_,_,a,b) in enumerate(f["m"],1))}</ol><p><b>맞게 나온 것.</b> {E(f['good_pts'])}</p>
<h3>주판봇과 초파리의 원인 분석</h3>{talk(f['k'])}<h3>이렇게 고치면 돼</h3>{hug(f['k'])}
<div class="fixp"><div><b>문제가 된 줄</b><code>{E(f['a'])}</code></div><div class="b"><b>{'고친 줄' if f['st']=='ok' else '이렇게 고쳐 보세요'}</b><code>{E(f['b'])}</code></div></div><p style="margin-top:12px" class="st {f['st']}">{S[f['st']]}</p>{retry(f['k'])}</div></section>"""
kinds = "".join(f'<div><b>{k} — {sum(f["kind"]==k for f in F)}장</b><p>{d}</p><ul>'+"".join(f'<li><a href="#{f["k"]}">{n}. {E(f["t"])}</a></li>' for n,f in enumerate(F,1) if f["kind"]==k)+"</ul></div>" for k,d in KIND)
nw = sum(f["kind"]!="구조도의 선" for f in F); U = W+"adminmrobo-structure_first_drawing_lab/"
desc = "구조 먼저 그리기 1관에서 실제로 나온 실패 그림 여덟 장을 구조도, 요청문과 견주어 어디가 왜 틀렸는지 분석합니다."
JS = "document.addEventListener('click',function(e){var b=e.target.closest('[data-p]');if(!b)return;var o=document.getElementById(b.dataset.p).classList.toggle('on');b.setAttribute('aria-pressed',o);b.textContent=o?'겹친 구조도 지우기':'구조도 겹쳐 보기'})"
H = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>실패한 그림 여덟 장, 무엇이 틀렸나 — 구조 먼저 그리기 1관</title><meta name="description" content="{desc}">
<meta property="og:type" content="article"><meta property="og:title" content="실패한 그림 여덟 장, 무엇이 틀렸나"><meta property="og:description" content="{desc}"><meta property="og:image" content="{U}assets/og/og_index.jpg"><meta property="og:url" content="{U}failure_analysis.html"><meta name="twitter:card" content="summary_large_image"><meta name="author" content="안상선">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="assets/lab.css"><style>{CSS}</style></head>
<body><nav class="top"><div class="row"><a class="logo" href="structure_all.html#trap">← 통합 정리</a><div class="links">{"".join(f'<a href="#{f["k"]}">{n}번</a>' for n,f in enumerate(F,1))}</div></div></nav>
<header class="hero"><div class="wrap"><h1>실패한 그림 여덟 장,<br>무엇이 틀렸나</h1><p class="lead">그림마다 틀린 자리에 번호를 붙이고, 그때 넣은 구조도와 요청문을 나란히 놓았습니다. 잘못 나온 식구가 울고, 주판봇과 초파리가 원인을 따지고, 다른 식구들이 고치는 방법을 알려 줍니다. 끝에는 고쳐서 다시 만든 그림이 있습니다. 여덟 장 가운데 <b>{nw}장은 문장에서, {8-nw}장은 구조도의 선에서</b> 어긋났습니다.</p><p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{W}who_am_i/who_am_i.html">저자 소개</a> · 2026-12-26</p></div></header>
<section><div class="wrap"><h2>어긋난 곳은 세 가지입니다</h2><div class="kinds">{kinds}</div></div></section>
{"".join(sec(n,f) for n,f in enumerate(F,1))}
<section class="fa" id="note"><div class="wrap"><h2>이 분석을 읽을 때 조심할 점</h2><ul><li>요청문 하나에 그림을 한 번씩만 만들었습니다. 같은 문장으로도 다음에는 다르게 나올 수 있습니다.</li><li>1~3번은 여러 줄을 한꺼번에 고쳐 다시 만들었습니다. 한 줄의 효과만 따로 잰 것은 아닙니다. 4번과 5번은 고친 곳을 나누어 두 장씩 만들었습니다. 7번의 마지막 그림도 구조도와 문장을 함께 고쳤습니다.</li><li>자리를 나타내는 숫자는 그림을 가로 600, 세로 900으로 맞추고 눈으로 짚은 어림값입니다.</li><li>분석에는 AI의 도움을 받았습니다.</li></ul><p><a href="structure_all.html#write">여기서 배운 것을 담은 요청문 틀로 가기</a></p></div></section>
<footer><div class="wrap"><p>등장인물은 모두 성인입니다. 캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.</p></div></footer><script>{JS}</script></body></html>"""
open(os.path.join(ROOT,"failure_analysis.html"),"w",encoding="utf-8").write(H); print(len(F), {k:sum(f["kind"]==k for f in F) for k,_ in KIND})
