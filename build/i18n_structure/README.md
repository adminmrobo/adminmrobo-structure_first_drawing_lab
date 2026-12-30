# 구조 분해·통합 정리 외국어판 번역 기록
- `t/src_*.json` 한국어 조각, `t/out_<언어>_*.json` 번역, `t/rules_<언어>.md` 용어표와 규칙
- `asm.py`가 언어팩(ahnboat_translations/tools/langpack)으로 `structure.<언어>.html`, `structure_all.<언어>.html`, `index.<언어>.html`의 메뉴를 만든다. 경로는 작업 당시 것이니 옮겨 쓸 때 고친다.
- `build/structure_page.py`를 다시 돌리면 한국어 `structure.html`의 언어 선택 메뉴가 빠지므로 `asm.py`도 다시 돌린다.
- en·zh·ja·ru·uz·vi 모두 원어민 검수 전이다.
- 2026-12-30: 19편 6쌍을 `add_19.py`와 `add_19.json`(번역)으로 더했다. 한 번만 돌리는 도구이며, 다음 편은 이 파일을 본으로 쓴다. 첫 화면 외국어판의 구조 분해 안내가 자동 번역 작업(96109a1)에서 한국어로 덮여 050664f의 번역본으로 되살렸다.
