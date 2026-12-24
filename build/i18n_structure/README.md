# 구조 분해·통합 정리 외국어판 번역 기록
- `t/src_*.json` 한국어 조각, `t/out_<언어>_*.json` 번역, `t/rules_<언어>.md` 용어표와 규칙
- `asm.py`가 언어팩(ahnboat_translations/tools/langpack)으로 `structure.<언어>.html`, `structure_all.<언어>.html`, `index.<언어>.html`의 메뉴를 만든다. 경로는 작업 당시 것이니 옮겨 쓸 때 고친다.
- `build/structure_page.py`를 다시 돌리면 한국어 `structure.html`의 언어 선택 메뉴가 빠지므로 `asm.py`도 다시 돌린다.
- en·zh·ja·ru·uz·vi 모두 원어민 검수 전이다.
