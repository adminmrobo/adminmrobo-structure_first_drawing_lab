import json,os
N={'en':'English','zh':'Simplified Chinese','ja':'Japanese','ru':'Russian','uz':'Uzbek (Latin script)','vi':'Vietnamese'}
G='''하루 (person)|Haru|Haru|ハル|Хару|Haru|Haru
시아|Sia|西娅|シア|Сия|Sia|Sia
모아|Moa|茉雅|モア|Моа|Moa|Moa
박사|the Doctor|博士|博士|Доктор|Doktor|Tiến sĩ
작화선생 (adult woman)|the Art Teacher|作画老师|作画先生|Учительница рисования|Rassom oʻqituvchi|Họa sư
주판봇|AbaBot|算盘宝|アバボット|АбаБот|AbaBot|AbaBot
스승|the Master|师父|師匠|Наставник|Ustoz|Sư phụ
안상선|Ahn Sangsun|Ahn Sangsun|Ahn Sangsun|Ahn Sangsun|Ahn Sangsun|Ahn Sangsun
(주)M-Robo 대표|CEO, M-Robo Inc.|M-Robo 公司 CEO|株式会社M-Robo 代表|генеральный директор M-Robo|M-Robo kompaniyasi rahbari|Giám đốc điều hành M-Robo
구조 먼저 그리기 (series title)|Structure First, Then Draw|先画结构|構造から描く|Сначала структура|Avval tuzilmani chizing|Vẽ cấu trúc trước
연구실 04 (episode number)|Lab 04|实验室 04|研究室04|Лаборатория 04|Laboratoriya 04|Phòng thí nghiệm 04
1관 (the drawing-lab hall)|Hall 1|第1馆|第1館|Зал 1|1-zal|Khu 1
18편 (episode)|Episode 18|第18篇|第18編|Выпуск 18|18-son|Tập 18
3부 (part inside an episode)|Part 3|第3部|第3部|Часть 3|3-qism|Phần 3
구조도|structure guide|结构图|構造図|схема структуры|tuzilma sxemasi|sơ đồ cấu trúc
구조 분해|Structure breakdown|结构拆解|構造分解|Разбор структуры|Tuzilma tahlili|Phân tích cấu trúc
완성 그림|finished picture|完成图|完成した絵|готовый рисунок|tayyor rasm|tranh hoàn chỉnh
기준 그림|reference picture|基准图|基準の絵|эталонный рисунок|namuna rasm|tranh chuẩn
겹쳐 보기|overlay view|叠加查看|重ねて見る|наложение|ustma-ust koʻrish|xem chồng lớp
문장 / 문장만 (= the written text prompt / text prompt only)|text prompt / text only|文字 / 仅文字|文章 / 文章だけ|текст / только текст|matn / faqat matn|câu chữ / chỉ câu chữ
요청문|prompt|提示词|リクエスト文|запрос|soʻrov matni|lời nhắc
통합 정리|Overall summary|综合整理|総まとめ|Общий обзор|Umumiy xulosa|Tổng kết chung
가운데 선|center line|中线|中心線|средняя линия|markaziy chiziq|đường giữa
눈 선|eye line|眼线位置线|目の線|линия глаз|koʻz chizigʻi|đường mắt
흐름선|line of action|动势线|流れの線|линия движения|harakat chizigʻi|đường động thái
번 (hair)|bun|丸子头|お団子|пучок|soch tugunchasi|búi tóc
앞머리|bangs|刘海|前髪|чёлка|peshona sochi|tóc mái
메이드복|maid outfit|女仆装|メイド服|наряд горничной|oqsoch libosi|trang phục hầu gái
턱선|jawline|下颌线|あごの線|линия челюсти|jagʻ chizigʻi|đường hàm
윤곽선|outline|轮廓线|輪郭線|контур|kontur|đường viền
역광|backlight|逆光|逆光|контровой свет|orqa yorugʻlik|ngược sáng
가장자리 빛|rim light|轮廓光|縁の光|краевой свет|chekka yorugʻlik|ánh sáng viền
소실점|vanishing point|消失点|消失点|точка схода|tutashish nuqtasi|điểm tụ
셀화|cel shading|赛璐璐风|セル画|сел-арт|sel uslubi|kiểu cel
먹붓|ink brush|水墨笔|墨筆|кисть и тушь|siyoh moʻyqalam|bút lông mực
런웨이|runway|T台|ランウェイ|подиум|podium|sàn diễn
흑화|darkening (character turning dark)|黑化|闇落ち|переход на тёмную сторону|qorongʻi tomonga oʻtish|hắc hóa'''.split('\n')
A=json.load(open('atoms.json')); os.makedirs('t',exist_ok=True)
ch=[[]]; n=0
for i,a in enumerate(A):
    if n>11500: ch.append([]); n=0
    ch[-1].append((i,a)); n+=len(a)+8
for k,c in enumerate(ch,1): json.dump({f'{i}':a for i,a in c},open(f't/src_{k}.json','w'),ensure_ascii=False,indent=0)
for j,(l,name) in enumerate(N.items(),1):
    r=open('langpack/rules/common.md').read()+'\n'+open(f'langpack/rules/lang/{l}.md').read()
    open(f't/rules_{l}.md','w').write(f'# Translate into {name}\n'+r+'''
# This job
The pages explain how finished anime-style drawings are broken down into structure (joints, angles, center line) and redrawn with an image AI. All characters are adults. A = picture made from the text prompt only, B = text prompt + structure guide.
- Source files are JSON {"id": "Korean"}. Many items are short labels, headings or measurement names; keep them short.
- A trailing particle-less name such as "창피한 하루" = "embarrassed Haru" (Haru is a person). "N장" counts pictures, "N쌍" pairs, "N배" = N times, "N도" degrees.
- "화면 왼쪽/오른쪽" = left/right as seen by the viewer. Character's own left/right must stay the character's own.
- Keep every HTML tag, href and entity exactly. Text inside <code lang='en'> or English prompt text stays in English unchanged. In the one long prompt template, translate only the Korean parts in parentheses.
- Plain, friendly wording for beginners. No Hangul may remain. Inside double quotes use typographic quotes, or escape them, so that the JSON is valid.
- Do not use straight double quotes (") or < > inside translated text except the HTML tags already present.

# Fixed terms (inflect naturally where the grammar needs it)
'''+'\n'.join(f'- {g.split("|")[0]} → {g.split("|")[j]}' for g in G)+'\n')
print(len(ch),[len(c) for c in ch],[os.path.getsize(f't/src_{k}.json') for k in range(1,len(ch)+1)]); 
