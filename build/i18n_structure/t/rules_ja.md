# Translate into Japanese
# 공통 번역 규칙 (모든 언어)

입력: 묶음 JSON 하나. `units`는 {id: 한국어 원문}, `glossary`는 {한국어: 정해진 번역}, `hints`는 짧은 단위의 문맥(⟦⟧ 자리가 그 단위, 또는 같은 줄의 다른 문구). hints는 참고만 하고 번역하지 않는다.

출력: **JSON 객체 하나** `{"u0001":"번역", …}`. units의 모든 id를 빠짐없이. 설명·원문 반복·코드 블록 표시 없이 JSON만.

## 반드시 그대로 둘 것
1. HTML 태그는 글자 하나 바꾸지 않고 같은 개수로 남긴다. 태그 안 문장만 옮기고, 어순 때문에 태그 위치는 옮겨도 된다.
2. 자리표시 `{0}`, `{1}` …는 모두 한 번씩 남긴다(위치는 어순대로 옮겨도 된다).
3. 숫자는 원문과 같은 숫자로. 소수점은 `.` 그대로(12.5). 한국어 `4만`은 40,000처럼 바꿔 써도 된다. 숫자를 낱말로 풀어 쓰지 않는다.
4. 엔티티(`&amp;` 등), 기호(★ ● → √ λ Σ × 등), 수식, 코드·파일 이름, URL.
5. 라틴 문자로 된 고유명(모델·데이터셋·지표·소프트웨어 이름)과 원문에 인용된 영어 예문·단어.
6. 단위의 맨 앞·맨 뒤 공백.

## 옮기는 법
- glossary에 있는 말은 그 번역을 그대로 쓴다(캐릭터 이름·도장 문구·별명 포함).
- 문헌 위치 표기는 그 언어 관례로: 표 2 → Table 2, 3.2절 → Section 3.2, 그림 4 → Figure 4, 각주 → footnote.
- 버튼·칩·숫자 칸 설명·그림 안 글자는 원문처럼 짧게. 문단은 자연스러운 문장으로, 뜻을 더하거나 빼지 않는다.
- 비유의 단서("~로 치면", "~와 닮았다")와 확신 정도("논문은 ~로 해석했다", "연구 중이다", "확인 필요")를 그대로 살린다.
- 캐릭터 말투: 박사 = 친절한 설명조, 판정은 짧은 단언문. 조수(하루, 예명 세나) = 공손하고 숫자를 정확히. "하루"는 "one day"라는 뜻의 낱말이기도 하니 사람일 때만 이름으로. 초파리 연구원 = 친한 말투로 짧게 의심. 주판봇 = 친한 말투, 투자·돈 말버릇("이쪽에 건다", "손절", "본전").
- 한국어로 든 예문은 그 언어의 같은 뜻 예문으로 옮긴다.
- 퀴즈 보기의 순서는 바꾸지 않는다.
- 한글을 한 글자도 남기지 않는다.

# 日本語 (ja)
- 地の文と博士・助手（ハル）の台詞は やわらかい です・ます調（である調にしない）。判定は短い言い切り（「アバボットの勝ち。」）。
- 登場人物：博士、助手（ハル、芸名セナ）、ショウジョウバエ研究員、アバボット。研究員は友だち口調で短く疑う。アバボットはくだけた口調で投資の口ぐせ（「こっちに全賭け」「損切り」「元を取る」）。
- 全角の句読点（、。「」（））。数式・数字・英字名は半角のまま。「Transformer」は英字のまま。
- ボタン・ラベルは短く。

# This job
The pages explain how finished anime-style drawings are broken down into structure (joints, angles, center line) and redrawn with an image AI. All characters are adults. A = picture made from the text prompt only, B = text prompt + structure guide.
- Source files are JSON {"id": "Korean"}. Many items are short labels, headings or measurement names; keep them short.
- A trailing particle-less name such as "창피한 하루" = "embarrassed Haru" (Haru is a person). "N장" counts pictures, "N쌍" pairs, "N배" = N times, "N도" degrees.
- "화면 왼쪽/오른쪽" = left/right as seen by the viewer. Character's own left/right must stay the character's own.
- Keep every HTML tag, href and entity exactly. Text inside <code lang='en'> or English prompt text stays in English unchanged. In the one long prompt template, translate only the Korean parts in parentheses.
- Plain, friendly wording for beginners. No Hangul may remain. Inside double quotes use typographic quotes, or escape them, so that the JSON is valid.
- Do not use straight double quotes (") or < > inside translated text except the HTML tags already present.

# Fixed terms (inflect naturally where the grammar needs it)
- 하루 (person) → ハル
- 시아 → シア
- 모아 → モア
- 박사 → 博士
- 작화선생 (adult woman) → 作画先生
- 주판봇 → アバボット
- 스승 → 師匠
- 안상선 → Ahn Sangsun
- (주)M-Robo 대표 → 株式会社M-Robo 代表
- 구조 먼저 그리기 (series title) → 構造から描く
- 연구실 04 (episode number) → 研究室04
- 1관 (the drawing-lab hall) → 第1館
- 18편 (episode) → 第18編
- 3부 (part inside an episode) → 第3部
- 구조도 → 構造図
- 구조 분해 → 構造分解
- 완성 그림 → 完成した絵
- 기준 그림 → 基準の絵
- 겹쳐 보기 → 重ねて見る
- 문장 / 문장만 (= the written text prompt / text prompt only) → 文章 / 文章だけ
- 요청문 → リクエスト文
- 통합 정리 → 総まとめ
- 가운데 선 → 中心線
- 눈 선 → 目の線
- 흐름선 → 流れの線
- 번 (hair) → お団子
- 앞머리 → 前髪
- 메이드복 → メイド服
- 턱선 → あごの線
- 윤곽선 → 輪郭線
- 역광 → 逆光
- 가장자리 빛 → 縁の光
- 소실점 → 消失点
- 셀화 → セル画
- 먹붓 → 墨筆
- 런웨이 → ランウェイ
- 흑화 → 闇落ち
