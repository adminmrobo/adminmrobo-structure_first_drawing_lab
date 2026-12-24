# Translate into Simplified Chinese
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

# 简体中文 (zh)
- 简体中文，中文句子用全角标点（，。：；“”（）），公式、数字、英文名内保持半角。
- 角色：博士、助手（Haru，艺名 Sena）、果蝇研究员、算盘宝。
- 博士讲解亲切；判定用短句（“算盘宝胜。”）。果蝇研究员口语、简短、爱质疑；算盘宝口语，带投资口头禅（“全押这边”“止损”“回本”）。
- “Transformer” 保留英文。按钮与标签保持简短。

# This job
The pages explain how finished anime-style drawings are broken down into structure (joints, angles, center line) and redrawn with an image AI. All characters are adults. A = picture made from the text prompt only, B = text prompt + structure guide.
- Source files are JSON {"id": "Korean"}. Many items are short labels, headings or measurement names; keep them short.
- A trailing particle-less name such as "창피한 하루" = "embarrassed Haru" (Haru is a person). "N장" counts pictures, "N쌍" pairs, "N배" = N times, "N도" degrees.
- "화면 왼쪽/오른쪽" = left/right as seen by the viewer. Character's own left/right must stay the character's own.
- Keep every HTML tag, href and entity exactly. Text inside <code lang='en'> or English prompt text stays in English unchanged. In the one long prompt template, translate only the Korean parts in parentheses.
- Plain, friendly wording for beginners. No Hangul may remain. Inside double quotes use typographic quotes, or escape them, so that the JSON is valid.
- Do not use straight double quotes (") or < > inside translated text except the HTML tags already present.

# Fixed terms (inflect naturally where the grammar needs it)
- 하루 (person) → Haru
- 시아 → 西娅
- 모아 → 茉雅
- 박사 → 博士
- 작화선생 (adult woman) → 作画老师
- 주판봇 → 算盘宝
- 스승 → 师父
- 안상선 → Ahn Sangsun
- (주)M-Robo 대표 → M-Robo 公司 CEO
- 구조 먼저 그리기 (series title) → 先画结构
- 연구실 04 (episode number) → 实验室 04
- 1관 (the drawing-lab hall) → 第1馆
- 18편 (episode) → 第18篇
- 3부 (part inside an episode) → 第3部
- 구조도 → 结构图
- 구조 분해 → 结构拆解
- 완성 그림 → 完成图
- 기준 그림 → 基准图
- 겹쳐 보기 → 叠加查看
- 문장 / 문장만 (= the written text prompt / text prompt only) → 文字 / 仅文字
- 요청문 → 提示词
- 통합 정리 → 综合整理
- 가운데 선 → 中线
- 눈 선 → 眼线位置线
- 흐름선 → 动势线
- 번 (hair) → 丸子头
- 앞머리 → 刘海
- 메이드복 → 女仆装
- 턱선 → 下颌线
- 윤곽선 → 轮廓线
- 역광 → 逆光
- 가장자리 빛 → 轮廓光
- 소실점 → 消失点
- 셀화 → 赛璐璐风
- 먹붓 → 水墨笔
- 런웨이 → T台
- 흑화 → 黑化
