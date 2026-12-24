# Translate into Uzbek (Latin script)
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

# Oʻzbekcha (uz)
- Lotin yozuvi. oʻ va gʻ uchun U+02BB (ʻ), tutuq belgisi uchun U+02BC (ʼ) ishlatiladi; oddiy apostrof (') emas.
- Qahramonlar: Doktor, Yordamchi (Haru, sahna nomi Sena), Meva pashshasi tadqiqotchisi, AbaBot.
- Doktor samimiy tushuntiradi (siz), hukm qisqa gap bilan («AbaBot gʻolib.»). Pashsha tadqiqotchisi — sen, qisqa va shubhali. AbaBot — sen, investor iboralari («hammasini shunga tikaman», «zararni qirqaman»).
- Oʻnlik nuqta oʻzgarmaydi (12.5).
- Uslub: yumshoq, samimiy tushuntirish (rasmiy idora uslubi emas).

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
- 시아 → Sia
- 모아 → Moa
- 박사 → Doktor
- 작화선생 (adult woman) → Rassom oʻqituvchi
- 주판봇 → AbaBot
- 스승 → Ustoz
- 안상선 → Ahn Sangsun
- (주)M-Robo 대표 → M-Robo kompaniyasi rahbari
- 구조 먼저 그리기 (series title) → Avval tuzilmani chizing
- 연구실 04 (episode number) → Laboratoriya 04
- 1관 (the drawing-lab hall) → 1-zal
- 18편 (episode) → 18-son
- 3부 (part inside an episode) → 3-qism
- 구조도 → tuzilma sxemasi
- 구조 분해 → Tuzilma tahlili
- 완성 그림 → tayyor rasm
- 기준 그림 → namuna rasm
- 겹쳐 보기 → ustma-ust koʻrish
- 문장 / 문장만 (= the written text prompt / text prompt only) → matn / faqat matn
- 요청문 → soʻrov matni
- 통합 정리 → Umumiy xulosa
- 가운데 선 → markaziy chiziq
- 눈 선 → koʻz chizigʻi
- 흐름선 → harakat chizigʻi
- 번 (hair) → soch tugunchasi
- 앞머리 → peshona sochi
- 메이드복 → oqsoch libosi
- 턱선 → jagʻ chizigʻi
- 윤곽선 → kontur
- 역광 → orqa yorugʻlik
- 가장자리 빛 → chekka yorugʻlik
- 소실점 → tutashish nuqtasi
- 셀화 → sel uslubi
- 먹붓 → siyoh moʻyqalam
- 런웨이 → podium
- 흑화 → qorongʻi tomonga oʻtish
