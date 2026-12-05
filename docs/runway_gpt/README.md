# 1관 런웨이 장 — 13편 공통 도구 (이 저장소에 원본을 둔다)

| 파일 | 하는 일 |
|---|---|
| build/runway_series_all.py · runway_extra.py | 13편의 규칙 카드(우리말·1세트 영어·2세트 보강판), 의상·자세·무대 |
| build/runway_deploy.py | 13개 저장소에 runway.py·runway_series.json을 넣고 빌드, 통합본 runway_all.html 빌드 (`--all-only`) |
| build/runway_judging.py · runway_apply_judging.py · judging_lessons.py | 2026-12-05 심사 결과(○△×, 실제 그림 설명, 심사평, 되풀이된 것) |
| build/runway_tr/*.py · runway_build_i18n.py · runway_ui.py | 6개 언어 번역과 화면 글 → 저장소마다 build/runway_i18n.json |
| build/runway_import.py | GPT 결과 out 폴더 → 13개 저장소 assets/img/runway_*.webp |
| docs/runway_gpt/jobs.jsonl · *.zip | 그림 93장 요청문 원본과 작업 꾸러미 |

스크립트 안의 작업 폴더 경로(/home/claude/w 등)는 13개 저장소를 한 폴더에 나란히 받아 둔 자리로 바꿔 쓴다.
