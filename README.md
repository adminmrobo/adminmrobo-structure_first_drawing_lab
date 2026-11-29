**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 구조 먼저 보는 캐릭터 그리기 연구실

> 픽셀 캐릭터를 실사까지 — 구조 → 빛 → 주름 순서로 그리는 원리를 실험으로 익히고, 그 원리로 AI 그림 프롬프트를 조립합니다.

**사이트:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/

사람은 그림을 한 번에 그리지 않습니다. 상자와 원기둥으로 구조를 잡고, 빛을 정하고, 천을 얹습니다. 3D 렌더링도, 그림 생성 AI도 같은 순서로 움직입니다. 이 연구실에서는 이 원리로 연구실의 픽셀 캐릭터 하루·시아·모아를 애니풍과 실사풍으로 데려갑니다.

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 등장인물
| 역할 | 캐릭터 |
|---|---|
| 모델 | 조수 하루(1·4부), 인턴1 시아(2부), 인턴2 모아(3부), 5·6부는 셋 모두 |
| 화가 | 주판봇(성급하게 결과부터), 초파리 연구원(구조부터 의심) |
| 평가단 | X1·X2·X3 |
| 해설 | 박사 |

## 구성
| 부 | 페이지 | 다루는 것 |
|---|---|---|
| 목차 | `index.html` | 읽는 순서, 큰 그림(앞 부의 한계 → 다음 부의 이유), 등장인물 |
| 1부 | `01_structure.html` | 도형으로 단순화, 원기둥 고리선(sin), 돌려 보기(3D 마네킹), 원근 간격, 레이어 쌓기 |
| 2부 | `02_light.html` | 밝기 = cos θ, 입체·떨어지는 그림자, 섬 그림자, 그림자 흐림·반사광, VFX 렌더 층 |
| 3부 | `03_folds.html` | 당김·모임·처짐 주름(천 시뮬레이션), 주름 자리, 흐름과 꺾임, 굽힘과 남는 천(rθ) |
| 4부 | `04_ai_learns.html` | 비슷한 그림 묶기(K-평균), 잠재공간, 확산 모델, 안내 강도 |
| 5부 | `05_pixel_to_real.html` | 캐릭터 고정 문장, 화풍 바꾸기, 원본 반영 강도, 포즈·선화·깊이 가이드, 프롬프트 조립 실습 |
| 6부 | `06_failure_lab.html` | 의도적 실패 8종 진단(증상 → 원인 → 원리 → 고치는 프롬프트) |
| 7부 | `practice/index.html` | 실전 연습장: 촬영 스튜디오·의상실·프롬프트 공방·진단 데스크 |

모든 실험은 외부 라이브러리 없이 동작하며, 그림 파일이 없어도 페이지가 완성 상태입니다.

## 그림
- 본문 그림 40장은 Genspark로 만듭니다. 요청문: `docs/image_requests/` (대화 C01~C11, 저장 이름은 `checklist.csv`).
- 받은 그림은 `assets/img/{이름}.webp`로 넣고 `python3 build/build.py`를 다시 돌리면 '그림 준비 중' 자리가 채워집니다. 표지가 들어오면 `python3 build/make_og.py`로 공유 미리보기를 다시 만듭니다.
- 이 시리즈만 본문 그림에 애니풍·반실사·실사풍을 허용합니다(표지는 픽셀아트). 실사풍은 캐릭터를 코스프레한 가상의 성인 모델이며 실존 인물이 아닙니다.

## 빌드와 점검
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 원리와 출처
1~3부의 그리기 원리는 일반적인 드로잉 원리이며, 다테 나오토 『デジタルツールで描く！服のシワと影の描き方』(マイナビ) 1장 기본편을 참고해 정리했습니다. 책의 그림·문장·도식은 옮기지 않고 연구실 캐릭터와 실험으로 새로 구성했습니다. AI 원리는 DDPM(Ho et al., 2020), Classifier-Free Guidance(Ho & Salimans, 2022), SDEdit(Meng et al., 2021), ControlNet(Zhang et al., 2023)을 바탕으로 쉽게 풀었습니다. 전체 목록은 각 페이지 바닥글에 있습니다.

## 저작권
글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)
캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="en"></a>

# Character drawing lab that looks at structure first

> From pixel characters to realistic — learn through experiments the principles of drawing in order: structure → light → folds, and assemble AI image prompts from them.

**Site:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html

People don't draw in one go. They set up structure with boxes and cylinders, decide the light, then drape the cloth. 3D rendering and image-generating AI both move in the same order. In this lab, we take the lab's pixel characters Haru, Sia, and Moa into anime and realistic styles using these principles.

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. Opening a translated address opens it as-is.
- Add `?lang=en` (or similar) to the end of the address to open that language directly.
- Language edition files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cast
| Role | Character |
|---|---|
| Model | Assistant Haru (Parts 1 and 4), intern 1 Sia (Part 2), intern 2 Moa (Part 3); all three in Parts 5 and 6 |
| Painter | AbaBot (rushes to results), Fruit Fly Researcher (suspects structure first) |
| Evaluators | X1·X2·X3 |
| Commentary | Doctor |

## Structure
| Part | Page | What it covers |
|---|---|---|
| Contents | `index.html` | Reading order, big picture (limits of the previous part → why the next part), cast |
| Part 1 | `01_structure.html` | Simplifying to shapes, cylinder contour lines (sin), turning (3D mannequin), perspective spacing, layer stacking |
| Part 2 | `02_light.html` | Brightness = cos θ, volumetric and falling shadows, island shadows, shadow blur and reflected light, VFX render layers |
| Part 3 | `03_folds.html` | Pulling, gathering, and sagging folds (cloth simulation), where folds form, flow and bends, bending and leftover cloth (rθ) |
| Part 4 | `04_ai_learns.html` | Grouping similar images (K-means), latent space, diffusion models, guidance strength |
| Part 5 | `05_pixel_to_real.html` | Fixed character sentences, style change, original-reference strength, pose/line/depth guides, prompt assembly practice |
| Part 6 | `06_failure_lab.html` | Diagnosis of 8 deliberate failures (symptom → cause → principle → prompt to fix it) |
| Part 7 | `practice/index.html` | Practice range: photo studio, wardrobe, prompt workshop, diagnosis desk |

Every experiment runs without external libraries, and the page is complete even without image files.

## Figure
- The 40 in-text images are made with Genspark. Request text: `docs/image_requests/` (conversations C01–C11, saved names in `checklist.csv`).
- Place received images at `assets/img/{name}.webp` and re-run `python3 build/build.py` to fill the 'image in preparation' placeholders. When the cover arrives, re-run `python3 build/make_og.py` to rebuild the share preview.
- This series alone allows anime, semi-realistic, and realistic styles in in-text images (the cover is pixel art). Realistic style is a fictional adult model cosplaying the character, not a real person.

## Build and checks
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Principles and sources
The drawing principles in Parts 1–3 are general drawing principles, organized with reference to Naoto Date, 『デジタルツールで描く！服のシワと影の描き方』 (Mynavi), Chapter 1 Basics. The book's images, text, and diagrams are not reused; the lab built new content with its own characters and experiments. The AI principles are simplified from DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021), and ControlNet (Zhang et al., 2023). The full list is in each page's footer.

## Copyright
Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Character names, settings, and art may not be used without permission from the copyright holder, Ahn Sangsun. Character art: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="zh"></a>

# 先看结构的角色绘制实验室

> 从像素角色到真实感 — 通过实验掌握结构 → 光 → 褶皱的绘制原理，并用它组装 AI 绘图提示词。

**网站：** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html

人不会一次画完图画。先用方块和圆柱抓出结构，确定光，再披上布料。3D 渲染和图像生成 AI 也按同样的顺序运作。本实验室用这个原理，把实验室的像素角色 Haru、Sia、Moa 带到动漫风和真实风。

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅来选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是受支持的语言，会自动切换到对应语言版本。直接用译文地址打开则保持原样。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 登场人物
| 角色 | 人物 |
|---|---|
| 模特 | 助手 Haru（第1·4部），实习生1 Sia（第2部），实习生2 Moa（第3部），第5·6部三人全部 |
| 画师 | 算盘宝（急于先看结果）、果蝇研究员（先怀疑结构） |
| 评审团 | X1·X2·X3 |
| 讲解 | 博士 |

## 结构
| 部 | 页面 | 内容 |
|---|---|---|
| 目录 | `index.html` | 阅读顺序、整体概览（前一部的局限 → 下一部的原因）、登场人物 |
| 第1部 | `01_structure.html` | 简化为几何形体、圆柱环线（sin）、转动观察（3D 人台）、透视间距、图层叠加 |
| 第2部 | `02_light.html` | 亮度 = cos θ、立体感与投影、孤岛阴影、阴影模糊与反射光、VFX 渲染层 |
| 第3部 | `03_folds.html` | 拉扯·聚拢·下垂褶皱（布料模拟）、褶皱产生位置、走向与折角、弯折与多余布料（rθ） |
| 第4部 | `04_ai_learns.html` | 相似图归类（K-means）、潜空间、扩散模型、引导强度 |
| 第5部 | `05_pixel_to_real.html` | 角色固定句子、画风转换、原图保留强度、姿势·线稿·深度引导图、提示词组装练习 |
| 第6部 | `06_failure_lab.html` | 刻意制造的 8 种失败诊断（症状 → 原因 → 原理 → 修改提示词） |
| 第7部 | `practice/index.html` | 实战练习场：拍摄棚·服装间·提示词工坊·诊断台 |

所有实验都不依赖外部库运行，即使没有图片文件，页面也是完整的。

## 图
- 正文配图 40 张用 Genspark 制作。请求文本：`docs/image_requests/`（对话 C01–C11，保存名见 `checklist.csv`）。
- 收到的图片放入 `assets/img/{名称}.webp` 后，重新运行 `python3 build/build.py`，“图片准备中”占位即会被替换。封面到位后，运行 `python3 build/make_og.py` 重新生成分享预览图。
- 本系列仅在正文配图中允许动漫风、半写实风和写实风（封面为像素画）。写实风是角色的 cosplay，是虚构的成年模特，并非真实人物。

## 构建与检查
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 原理与出处
第1–3部的绘制原理是一般绘画原理，参考了伊达直人『デジタルツールで描く！服のシワと影の描き方』（Mynavi）第1章基础篇整理而成。书中的图画、文字、示意图均未搬运，而是用实验室角色与实验重新构成。AI 原理则基于 DDPM（Ho et al., 2020）、Classifier-Free Guidance（Ho & Salimans, 2022）、SDEdit（Meng et al., 2021）、ControlNet（Zhang et al., 2023）简化而成。完整列表见各页面页脚。

## 版权
文：安相善（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
角色名称、设定与图像未经版权所有者安尚善许可不得使用。角色图：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="ja"></a>

# 構造から先に見るキャラクター描き研究室

> ピクセルキャラを実写まで — 構造 → 光 → しわの順に描く原理を実験で学び、その原理でAIの画像プロンプトを組み立てます。

**サイト:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html

人は絵を一度に描きません。箱と円柱で構造を取り、光を決め、布をのせます。3Dレンダリングも、画像生成AIも同じ順で動きます。この研究室では、この原理で研究室のピクセルキャラ ハル・シア・モアをアニメ風と実写風へ連れて行きます。

## 言語

このシリーズは韓国語の原本と、外国語版6つで見られます。

- 選び方：画面最上部のメニューにある 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスから入ったときはそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 登場人物
| 役割 | キャラクター |
|---|---|
| モデル | 助手ハル（1・4部）、インターン1 シア（2部）、インターン2 モア（3部）、5・6部は三人全員 |
| 画家 | アバボット（結果を先に急ぐ）、ショウジョウバエ研究員（構造から疑う） |
| 評価団 | X1·X2·X3 |
| 解説 | 博士 |

## 構成
| 部 | ページ | 扱う内容 |
|---|---|---|
| 目次 | `index.html` | 読む順序、全体像（前の部の限界 → 次の部の理由）、登場人物 |
| 1部 | `01_structure.html` | 図形への単純化、円柱の輪郭線（sin）、回して見る（3Dマネキン）、遠近の間隔、レイヤーの重ね方 |
| 2部 | `02_light.html` | 明るさ = cos θ、立体感・落ちる影、島の影、影のぼかし・反射光、VFXのレンダ層 |
| 3部 | `03_folds.html` | 引っぱり・集まり・たるみのしわ（布のシミュレーション）、しわの位置、流れと折れ、曲げと余る布（rθ） |
| 4部 | `04_ai_learns.html` | 似た絵をまとめる（K-平均）、潜在空間、拡散モデル、誘導の強さ |
| 5部 | `05_pixel_to_real.html` | キャラクターの固定の文、画風の変え方、元画像の反映強度、ポーズ・線画・深度のガイド、プロンプトの組み立て練習 |
| 6部 | `06_failure_lab.html` | 意図的な失敗8種の診断（症状 → 原因 → 原理 → 直すプロンプト） |
| 7部 | `practice/index.html` | 実戦練習場：撮影スタジオ・衣装室・プロンプト工房・診断デスク |

全ての実験は外部ライブラリなしで動き、絵のファイルがなくてもページは完成した状態です。

## 図
- 本文の絵40枚はGensparkで作ります。依頼文：`docs/image_requests/`（会話 C01〜C11、保存名は `checklist.csv`）。
- 受け取った絵は `assets/img/{名前}.webp` に入れ、`python3 build/build.py` を再実行すると「絵の準備中」の場所が埋まります。表紙が届いたら `python3 build/make_og.py` で共有プレビューを作り直します。
- このシリーズだけ、本文の絵にアニメ風・準実写風・実写風を許可しています（表紙はピクセルアート）。実写風はキャラクターのコスプレをした架空の成人モデルで、実在の人物ではありません。

## ビルドと点検
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 原理と出典
1〜3部の描画原理は一般的な描画の原理で、伊達直人『デジタルツールで描く！服のシワと影の描き方』（マイナビ）第1章 基本編を参考に整理しました。本の絵・文・図は写さず、研究室のキャラクターと実験で新しく組み立てました。AIの原理は DDPM（Ho et al., 2020）、Classifier-Free Guidance（Ho & Salimans, 2022）、SDEdit（Meng et al., 2021）、ControlNet（Zhang et al., 2023）をもとにやさしく解説しました。全一覧は各ページのフッターにあります。

## 著作権
文 · 安相善（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
キャラクターの名前・設定・絵は、著作権者 安相善の許可なく使用できません。キャラクター画像：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="uz"></a>

# Tuzilma avval koʻriladigan personaj chizish laboratoriyasi

> Piksel personajni fotorealistikgacha — tuzilma → yorugʻlik → burma tartibida chizish tamoyilini tajribada oʻrganasiz va shu tamoyil bilan AI rasm promptini yigʻasiz.

**Sayt:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html

Odam rasmni bir zumda chizmaydi. Quti va silindr bilan tuzilmani quradi, yorugʻlikni belgilaydi, keyin matoni qoʻyadi. 3D render ham, tasvir yaratuvchi AI ham shu tartibda ishlaydi. Bu laboratoriyada shu tamoyil bilan piksel personajlar Haru, Sia va Moa ni anime va fotorealistik uslubga olib boramiz.

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirganda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtadi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Qahramonlar
| Rol | Personaj |
|---|---|
| Modellar | Yordamchi Haru (1 va 4-boʻlim), stajyor 1 Sia (2-boʻlim), stajyor 2 Moa (3-boʻlim), 5 va 6-boʻlimlarda uchalasi |
| Rassomlar | AbaBot (avval natija, shoshilinch), Meva pashshasi tadqiqotchisi (avval tuzilmadan shubhalanadi) |
| Baholovchilar | X1·X2·X3 |
| Izoh | Doktor |

## Tuzilma
| Boʻlim | Sahifa | Mazmuni |
|---|---|---|
| Mundarija | `index.html` | Oʻqish tartibi, katta rasm (oldingi boʻlim cheklovi → keyingi boʻlim sababi), qahramonlar |
| 1-boʻlim | `01_structure.html` | Shaklga soddalashtirish, silindr halqa chiziqlari (sin), aylantirib koʻrish (3D manekin), perspektiv oraliqlari, qatlamlarni yigʻish |
| 2-boʻlim | `02_light.html` | Yorugʻlik = cos θ, hajm va tushuvchi soya, orol soyasi, soya xiraligi va aks etgan yorugʻlik, VFX render qatlami |
| 3-boʻlim | `03_folds.html` | Tortish, yigʻilish, osilish burmalari (mato simulyatsiyasi), burmalar joyi, oqim va burilish, egilish va qolgan mato (rθ) |
| 4-boʻlim | `04_ai_learns.html` | Oʻxshash rasmlarni guruhlash (K-means), yashirin fazo, diffuziya modellari, yoʻriqlash kuchi |
| 5-boʻlim | `05_pixel_to_real.html` | Personajning doimiy jumlasi, uslubni oʻzgartirish, asl rasmga bogʻliqlik kuchi, poza, chiziq va chuqurlik yoʻriqlari, prompt yigʻish mashqi |
| 6-boʻlim | `06_failure_lab.html` | Ataylab 8 xato tashxisi (belgi → sabab → tamoyil → tuzatuvchi prompt) |
| 7-boʻlim | `practice/index.html` | Amaliy maydon: foto studiya, kiyim xonasi, prompt ustaxonasi, tashxis stoli |

Barcha tajribalar tashqi kutubxonasiz ishlaydi va rasm fayllari boʻlmasa ham sahifa toʻliq holatda.

## Rasm
- Matndagi 40 ta rasm Genspark orqali yaratiladi. Soʻrov matni: `docs/image_requests/` (C01–C11 suhbatlari, saqlash nomi `checklist.csv`).
- Olingan rasmlarni `assets/img/{nom}.webp` ga joylang va `python3 build/build.py` ni qayta ishga tushiring — «rasm tayyorlanmoqda» oʻrinlari toʻladi. Muqova kelsa, ulashish uchun oldindan koʻrish rasmini `python3 build/make_og.py` bilan qayta yarating.
- Bu seriyada matn rasmlarida anime, yarim-fotorealistik va fotorealistik uslublarga ruxsat berilgan (muqova piksel-art). Fotorealistik uslub — personajni kosplay qilgan xayoliy katta yoshli model, real odam emas.

## Yigʻish va tekshirish
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Tamoyil va manba
1–3-boʻlimdagi chizish tamoyillari umumiy chizish tamoyillari boʻlib, Date Naoto «デジタルツールで描く！服のシワと影の描き方» (Mynavi) kitobining 1-bob asosiy qismi asosida tartibga solingan. Kitobning rasmlari, matni va chizmalari koʻchirilmagan; laboratoriya personajlari va tajribalari bilan qayta tuzilgan. AI tamoyillari DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021), ControlNet (Zhang et al., 2023) asosida soddalashtirilgan. Toʻliq roʻyxat har bir sahifa pastki qismida.

## Mualliflik huquqi
Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Personaj nomlari, sozlamalari va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas. Personaj rasmlari: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="ru"></a>

# Лаборатория рисования персонажа с опорой на структуру

> От пиксельного персонажа до реализма — принцип «структура → свет → складки» проверяем на опытах и собираем из него промпты для ИИ-рисунков.

**Сайт:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html

Человека не рисуют за один раз. Сначала задают структуру коробками и цилиндрами, затем выбирают свет, потом накладывают ткань. 3D-рендеринг и генеративные модели изображений движутся в том же порядке. В этой лаборатории по такому принципу мы переносим пиксельных персонажей лаборатории — Хару, Сию и Моа — в аниме- и реалистичный стиль.

## Язык

Эту серию можно читать на корейском (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐, либо в правом нижнем углу нажмите баннер 🌐. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы переходите на его версию. Если вы открыли адрес перевода, он открывается сразу.
- Добавьте к адресу `?lang=en` (или другой код), чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Персонажи
| Роль | Персонаж |
|---|---|
| Модель | Ассистент Хару (части 1 и 4), стажёр Сия (часть 2), стажёр Моа (часть 3), в частях 5 и 6 — все три |
| Художники | АбаБот (сразу результат), Исследователь-дрозофила (сомневается в структуре) |
| Жюри | X1·X2·X3 |
| Комментарии | Доктор |

## Состав
| Часть | Страница | Что здесь |
|---|---|---|
| Оглавление | `index.html` | Порядок чтения, общая картина (ограничения предыдущей части → причина следующей), персонажи |
| Часть 1 | `01_structure.html` | Упрощение до фигур, линии колец цилиндра (sin), поворот (3D-манекен), интервалы перспективы, наслоение |
| Часть 2 | `02_light.html` | Яркость = cos θ, объёмная и падающая тень, островная тень, размытие тени и отражённый свет, слои VFX-рендера |
| Часть 3 | `03_folds.html` | Складки натяжения, сборки, провисания (симуляция ткани), места появления складок, направление и изломы, изгиб и остаточная ткань (rθ) |
| Часть 4 | `04_ai_learns.html` | Группировка похожих картинок (K-means), латентное пространство, диффузионные модели, сила управления |
| Часть 5 | `05_pixel_to_real.html` | Фиксированные фразы персонажа, смена стиля, сила опоры на оригинал, направляющие по позе, линиям и глубине, практика сборки промпта |
| Часть 6 | `06_failure_lab.html` | Диагностика 8 намеренных ошибок (симптом → причина → принцип → промпт для исправления) |
| Часть 7 | `practice/index.html` | Практическая зона: фотостудия, гардеробная, мастерская промптов, диагностический стол |

Все опыты работают без внешних библиотек, а страница полностью готова даже без картинок.

## Рисунок
- Картинки в тексте (40 штук) создаются в Genspark. Запросы: `docs/image_requests/` (диалоги C01–C11, имя для сохранения — `checklist.csv`).
- Полученные картинки сохраняйте как `assets/img/{имя}.webp`, затем запустите `python3 build/build.py` — заглушки «рисунок готовится» заменятся. Когда придёт обложка, пересоберите предпросмотр командой `python3 build/make_og.py`.
- Только в этой серии в картинках в тексте допускаются аниме-, полуреалистичный и реалистичный стили (обложка — пиксель-арт). Реалистичный стиль — это косплей персонажей взрослыми моделями-вымыслом, а не реальные люди.

## Сборка и проверка
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Принципы и источники
Принципы рисунка частей 1–3 — общие принципы рисунка, изложенные с опорой на главу 1 книги Наото Дате «デジタルツールで描く！服のシワと影の描き方» (Mynavi). Рисунки, тексты и схемы из книги не переносились; всё построено заново на персонажах и опытах лаборатории. Принципы ИИ изложены просто с опорой на DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021) и ControlNet (Zhang et al., 2023). Полный список — внизу каждой страницы.

## Авторские права
Текст · Ан Сансон (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Имена, описания и рисунки персонажей нельзя использовать без разрешения правообладателя Ан Сансона. Картинки персонажей: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="vi"></a>

# Xưởng vẽ nhân vật từ cấu trúc

> Từ nhân vật pixel đến ảnh thật — học nguyên lý vẽ theo trình tự cấu trúc → ánh sáng → nếp vải qua thí nghiệm, rồi ghép prompt vẽ AI bằng nguyên lý đó.

**Trang web:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html

Con người không vẽ một lần. Họ dựng cấu trúc bằng hộp và trụ tròn, định ánh sáng, rồi phủ vải. Kết xuất 3D và AI vẽ tranh cũng chạy theo cùng thứ tự. Xưởng này đưa nhân vật pixel Haru, Sia và Moa sang phong cách anime và ảnh thật bằng chính nguyên lý ấy.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: dùng ô 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ, trang sẽ chuyển sang bản ngôn ngữ đó. Nếu mở bằng địa chỉ bản dịch thì giữ nguyên.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật
| Vai trò | Nhân vật |
|---|---|
| Người mẫu | Trợ lý Haru (Phần 1·4), thực tập 1 Sia (Phần 2), thực tập 2 Moa (Phần 3), Phần 5·6 là cả ba |
| Họa sĩ | AbaBot (vẽ kết quả ngay một cách vội vàng), Nhà nghiên cứu Ruồi giấm (nghi ngờ cấu trúc trước) |
| Đánh giá viên | X1·X2·X3 |
| Giải thích | Tiến sĩ |

## Cấu trúc
| Phần | Trang | Nội dung |
|---|---|---|
| Mục lục | `index.html` | Thứ tự đọc, bức tranh lớn (giới hạn của phần trước → lý do phần sau), nhân vật |
| Phần 1 | `01_structure.html` | Đơn giản hóa thành khối hình, đường viền trụ (sin), xoay thử (ma-nơ-canh 3D), khoảng cách phối cảnh, xếp lớp |
| Phần 2 | `02_light.html` | Độ sáng = cos θ, nổi khối·bóng đổ, bóng đảo, làm mờ bóng·phản xạ, các lớp kết xuất VFX |
| Phần 3 | `03_folds.html` | Nếp kéo·tụ·chảy xệ (mô phỏng vải), vị trí nếp, dòng và chỗ gấp, uốn và vải thừa (rθ) |
| Phần 4 | `04_ai_learns.html` | Gom ảnh giống nhau (K-means), không gian tiềm ẩn, mô hình khuếch tán, cường độ hướng dẫn |
| Phần 5 | `05_pixel_to_real.html` | Câu cố định nhân vật, đổi phong cách, cường độ giữ ảnh gốc, hướng dẫn tư thế·nét·độ sâu, thực hành ghép prompt |
| Phần 6 | `06_failure_lab.html` | Chẩn đoán 8 lỗi cố ý (triệu chứng → nguyên nhân → nguyên lý → prompt sửa) |
| Phần 7 | `practice/index.html` | Sân luyện thực hành: studio chụp·phòng may·xưởng prompt·bàn chẩn đoán |

Mọi thí nghiệm chạy không cần thư viện ngoài, và trang vẫn hoàn chỉnh dù không có tệp ảnh.

## Hình
- 40 ảnh trong bài được tạo bằng Genspark. Yêu cầu: `docs/image_requests/` (hội thoại C01~C11, tên lưu trong `checklist.csv`).
- Đặt ảnh nhận được vào `assets/img/{tên}.webp` rồi chạy lại `python3 build/build.py` để thay các chỗ "Đang chuẩn bị ảnh". Khi có ảnh bìa, chạy `python3 build/make_og.py` để làm lại ảnh xem trước khi chia sẻ.
- Riêng loạt này cho phép ảnh minh họa phong cách anime, bán thực và ảnh thật (ảnh bìa là pixel art). Phong cách ảnh thật là người mẫu trưởng thành hóa trang nhân vật, không phải người thật có thật.

## Build và kiểm tra
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Nguyên lý và nguồn
Nguyên lý vẽ Phần 1–3 là nguyên lý vẽ chung, tóm tắt dựa trên Chương 1 của Date Naoto 『デジタルツールで描く！服のシワと影の描き方』(Mynavi). Không sao chép hình, câu hay sơ đồ của sách; đã dựng lại bằng nhân vật và thí nghiệm của xưởng. Nguyên lý AI được diễn giải đơn giản từ DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021) và ControlNet (Zhang et al., 2023). Danh sách đầy đủ ở chân trang mỗi bài.

## Bản quyền
Tác giả · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Tên, thiết lập và hình ảnh nhân vật không được sử dụng khi chưa có sự cho phép của tác giả Ahn Sangsun. Tranh nhân vật: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Character drawing lab that looks at structure first

> From pixel characters to realistic — learn through experiments the principles of drawing in order: structure → light → folds, and assemble AI image prompts from them.

**Site:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html

People don't draw in one go. They set up structure with boxes and cylinders, decide the light, then drape the cloth. 3D rendering and image-generating AI both move in the same order. In this lab, we take the lab's pixel characters Haru, Sia, and Moa into anime and realistic styles using these principles.

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. Opening a translated address opens it as-is.
- Add `?lang=en` (or similar) to the end of the address to open that language directly.
- Language edition files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cast
| Role | Character |
|---|---|
| Model | Assistant Haru (Parts 1 and 4), intern 1 Sia (Part 2), intern 2 Moa (Part 3); all three in Parts 5 and 6 |
| Painter | AbaBot (rushes to results), Fruit Fly Researcher (suspects structure first) |
| Evaluators | X1·X2·X3 |
| Commentary | Doctor |

## Structure
| Part | Page | What it covers |
|---|---|---|
| Contents | `index.html` | Reading order, big picture (limits of the previous part → why the next part), cast |
| Part 1 | `01_structure.html` | Simplifying to shapes, cylinder contour lines (sin), turning (3D mannequin), perspective spacing, layer stacking |
| Part 2 | `02_light.html` | Brightness = cos θ, volumetric and falling shadows, island shadows, shadow blur and reflected light, VFX render layers |
| Part 3 | `03_folds.html` | Pulling, gathering, and sagging folds (cloth simulation), where folds form, flow and bends, bending and leftover cloth (rθ) |
| Part 4 | `04_ai_learns.html` | Grouping similar images (K-means), latent space, diffusion models, guidance strength |
| Part 5 | `05_pixel_to_real.html` | Fixed character sentences, style change, original-reference strength, pose/line/depth guides, prompt assembly practice |
| Part 6 | `06_failure_lab.html` | Diagnosis of 8 deliberate failures (symptom → cause → principle → prompt to fix it) |
| Part 7 | `practice/index.html` | Practice range: photo studio, wardrobe, prompt workshop, diagnosis desk |

Every experiment runs without external libraries, and the page is complete even without image files.

## Figure
- The 40 in-text images are made with Genspark. Request text: `docs/image_requests/` (conversations C01–C11, saved names in `checklist.csv`).
- Place received images at `assets/img/{name}.webp` and re-run `python3 build/build.py` to fill the 'image in preparation' placeholders. When the cover arrives, re-run `python3 build/make_og.py` to rebuild the share preview.
- This series alone allows anime, semi-realistic, and realistic styles in in-text images (the cover is pixel art). Realistic style is a fictional adult model cosplaying the character, not a real person.

## Build and checks
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Principles and sources
The drawing principles in Parts 1–3 are general drawing principles, organized with reference to Naoto Date, 『デジタルツールで描く！服のシワと影の描き方』 (Mynavi), Chapter 1 Basics. The book's images, text, and diagrams are not reused; the lab built new content with its own characters and experiments. The AI principles are simplified from DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021), and ControlNet (Zhang et al., 2023). The full list is in each page's footer.

## Copyright
Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Character names, settings, and art may not be used without permission from the copyright holder, Ahn Sangsun. Character art: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="en"></a>

# Character drawing lab that looks at structure first

> From pixel characters to realistic — learn through experiments the principles of drawing in order: structure → light → folds, and assemble AI image prompts from them.

**Site:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html

People don't draw in one go. They set up structure with boxes and cylinders, decide the light, then drape the cloth. 3D rendering and image-generating AI both move in the same order. In this lab, we take the lab's pixel characters Haru, Sia, and Moa into anime and realistic styles using these principles.

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. Opening a translated address opens it as-is.
- Add `?lang=en` (or similar) to the end of the address to open that language directly.
- Language edition files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cast
| Role | Character |
|---|---|
| Model | Assistant Haru (Parts 1 and 4), intern 1 Sia (Part 2), intern 2 Moa (Part 3); all three in Parts 5 and 6 |
| Painter | AbaBot (rushes to results), Fruit Fly Researcher (suspects structure first) |
| Evaluators | X1·X2·X3 |
| Commentary | Doctor |

## Structure
| Part | Page | What it covers |
|---|---|---|
| Contents | `index.html` | Reading order, big picture (limits of the previous part → why the next part), cast |
| Part 1 | `01_structure.html` | Simplifying to shapes, cylinder contour lines (sin), turning (3D mannequin), perspective spacing, layer stacking |
| Part 2 | `02_light.html` | Brightness = cos θ, volumetric and falling shadows, island shadows, shadow blur and reflected light, VFX render layers |
| Part 3 | `03_folds.html` | Pulling, gathering, and sagging folds (cloth simulation), where folds form, flow and bends, bending and leftover cloth (rθ) |
| Part 4 | `04_ai_learns.html` | Grouping similar images (K-means), latent space, diffusion models, guidance strength |
| Part 5 | `05_pixel_to_real.html` | Fixed character sentences, style change, original-reference strength, pose/line/depth guides, prompt assembly practice |
| Part 6 | `06_failure_lab.html` | Diagnosis of 8 deliberate failures (symptom → cause → principle → prompt to fix it) |
| Part 7 | `practice/index.html` | Practice range: photo studio, wardrobe, prompt workshop, diagnosis desk |

Every experiment runs without external libraries, and the page is complete even without image files.

## Figure
- The 40 in-text images are made with Genspark. Request text: `docs/image_requests/` (conversations C01–C11, saved names in `checklist.csv`).
- Place received images at `assets/img/{name}.webp` and re-run `python3 build/build.py` to fill the 'image in preparation' placeholders. When the cover arrives, re-run `python3 build/make_og.py` to rebuild the share preview.
- This series alone allows anime, semi-realistic, and realistic styles in in-text images (the cover is pixel art). Realistic style is a fictional adult model cosplaying the character, not a real person.

## Build and checks
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Principles and sources
The drawing principles in Parts 1–3 are general drawing principles, organized with reference to Naoto Date, 『デジタルツールで描く！服のシワと影の描き方』 (Mynavi), Chapter 1 Basics. The book's images, text, and diagrams are not reused; the lab built new content with its own characters and experiments. The AI principles are simplified from DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021), and ControlNet (Zhang et al., 2023). The full list is in each page's footer.

## Copyright
Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Character names, settings, and art may not be used without permission from the copyright holder, Ahn Sangsun. Character art: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="zh"></a>

# 先看结构的角色绘制实验室

> 从像素角色到真实感 — 通过实验掌握结构 → 光 → 褶皱的绘制原理，并用它组装 AI 绘图提示词。

**网站：** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html

人不会一次画完图画。先用方块和圆柱抓出结构，确定光，再披上布料。3D 渲染和图像生成 AI 也按同样的顺序运作。本实验室用这个原理，把实验室的像素角色 Haru、Sia、Moa 带到动漫风和真实风。

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅来选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是受支持的语言，会自动切换到对应语言版本。直接用译文地址打开则保持原样。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 登场人物
| 角色 | 人物 |
|---|---|
| 模特 | 助手 Haru（第1·4部），实习生1 Sia（第2部），实习生2 Moa（第3部），第5·6部三人全部 |
| 画师 | 算盘宝（急于先看结果）、果蝇研究员（先怀疑结构） |
| 评审团 | X1·X2·X3 |
| 讲解 | 博士 |

## 结构
| 部 | 页面 | 内容 |
|---|---|---|
| 目录 | `index.html` | 阅读顺序、整体概览（前一部的局限 → 下一部的原因）、登场人物 |
| 第1部 | `01_structure.html` | 简化为几何形体、圆柱环线（sin）、转动观察（3D 人台）、透视间距、图层叠加 |
| 第2部 | `02_light.html` | 亮度 = cos θ、立体感与投影、孤岛阴影、阴影模糊与反射光、VFX 渲染层 |
| 第3部 | `03_folds.html` | 拉扯·聚拢·下垂褶皱（布料模拟）、褶皱产生位置、走向与折角、弯折与多余布料（rθ） |
| 第4部 | `04_ai_learns.html` | 相似图归类（K-means）、潜空间、扩散模型、引导强度 |
| 第5部 | `05_pixel_to_real.html` | 角色固定句子、画风转换、原图保留强度、姿势·线稿·深度引导图、提示词组装练习 |
| 第6部 | `06_failure_lab.html` | 刻意制造的 8 种失败诊断（症状 → 原因 → 原理 → 修改提示词） |
| 第7部 | `practice/index.html` | 实战练习场：拍摄棚·服装间·提示词工坊·诊断台 |

所有实验都不依赖外部库运行，即使没有图片文件，页面也是完整的。

## 图
- 正文配图 40 张用 Genspark 制作。请求文本：`docs/image_requests/`（对话 C01–C11，保存名见 `checklist.csv`）。
- 收到的图片放入 `assets/img/{名称}.webp` 后，重新运行 `python3 build/build.py`，“图片准备中”占位即会被替换。封面到位后，运行 `python3 build/make_og.py` 重新生成分享预览图。
- 本系列仅在正文配图中允许动漫风、半写实风和写实风（封面为像素画）。写实风是角色的 cosplay，是虚构的成年模特，并非真实人物。

## 构建与检查
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 原理与出处
第1–3部的绘制原理是一般绘画原理，参考了伊达直人『デジタルツールで描く！服のシワと影の描き方』（Mynavi）第1章基础篇整理而成。书中的图画、文字、示意图均未搬运，而是用实验室角色与实验重新构成。AI 原理则基于 DDPM（Ho et al., 2020）、Classifier-Free Guidance（Ho & Salimans, 2022）、SDEdit（Meng et al., 2021）、ControlNet（Zhang et al., 2023）简化而成。完整列表见各页面页脚。

## 版权
文：安相善（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
角色名称、设定与图像未经版权所有者安尚善许可不得使用。角色图：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="ja"></a>

# 構造から先に見るキャラクター描き研究室

> ピクセルキャラを実写まで — 構造 → 光 → しわの順に描く原理を実験で学び、その原理でAIの画像プロンプトを組み立てます。

**サイト:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html

人は絵を一度に描きません。箱と円柱で構造を取り、光を決め、布をのせます。3Dレンダリングも、画像生成AIも同じ順で動きます。この研究室では、この原理で研究室のピクセルキャラ ハル・シア・モアをアニメ風と実写風へ連れて行きます。

## 言語

このシリーズは韓国語の原本と、外国語版6つで見られます。

- 選び方：画面最上部のメニューにある 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスから入ったときはそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 登場人物
| 役割 | キャラクター |
|---|---|
| モデル | 助手ハル（1・4部）、インターン1 シア（2部）、インターン2 モア（3部）、5・6部は三人全員 |
| 画家 | アバボット（結果を先に急ぐ）、ショウジョウバエ研究員（構造から疑う） |
| 評価団 | X1·X2·X3 |
| 解説 | 博士 |

## 構成
| 部 | ページ | 扱う内容 |
|---|---|---|
| 目次 | `index.html` | 読む順序、全体像（前の部の限界 → 次の部の理由）、登場人物 |
| 1部 | `01_structure.html` | 図形への単純化、円柱の輪郭線（sin）、回して見る（3Dマネキン）、遠近の間隔、レイヤーの重ね方 |
| 2部 | `02_light.html` | 明るさ = cos θ、立体感・落ちる影、島の影、影のぼかし・反射光、VFXのレンダ層 |
| 3部 | `03_folds.html` | 引っぱり・集まり・たるみのしわ（布のシミュレーション）、しわの位置、流れと折れ、曲げと余る布（rθ） |
| 4部 | `04_ai_learns.html` | 似た絵をまとめる（K-平均）、潜在空間、拡散モデル、誘導の強さ |
| 5部 | `05_pixel_to_real.html` | キャラクターの固定の文、画風の変え方、元画像の反映強度、ポーズ・線画・深度のガイド、プロンプトの組み立て練習 |
| 6部 | `06_failure_lab.html` | 意図的な失敗8種の診断（症状 → 原因 → 原理 → 直すプロンプト） |
| 7部 | `practice/index.html` | 実戦練習場：撮影スタジオ・衣装室・プロンプト工房・診断デスク |

全ての実験は外部ライブラリなしで動き、絵のファイルがなくてもページは完成した状態です。

## 図
- 本文の絵40枚はGensparkで作ります。依頼文：`docs/image_requests/`（会話 C01〜C11、保存名は `checklist.csv`）。
- 受け取った絵は `assets/img/{名前}.webp` に入れ、`python3 build/build.py` を再実行すると「絵の準備中」の場所が埋まります。表紙が届いたら `python3 build/make_og.py` で共有プレビューを作り直します。
- このシリーズだけ、本文の絵にアニメ風・準実写風・実写風を許可しています（表紙はピクセルアート）。実写風はキャラクターのコスプレをした架空の成人モデルで、実在の人物ではありません。

## ビルドと点検
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 原理と出典
1〜3部の描画原理は一般的な描画の原理で、伊達直人『デジタルツールで描く！服のシワと影の描き方』（マイナビ）第1章 基本編を参考に整理しました。本の絵・文・図は写さず、研究室のキャラクターと実験で新しく組み立てました。AIの原理は DDPM（Ho et al., 2020）、Classifier-Free Guidance（Ho & Salimans, 2022）、SDEdit（Meng et al., 2021）、ControlNet（Zhang et al., 2023）をもとにやさしく解説しました。全一覧は各ページのフッターにあります。

## 著作権
文 · 安相善（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
キャラクターの名前・設定・絵は、著作権者 安相善の許可なく使用できません。キャラクター画像：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="uz"></a>

# Tuzilma avval koʻriladigan personaj chizish laboratoriyasi

> Piksel personajni fotorealistikgacha — tuzilma → yorugʻlik → burma tartibida chizish tamoyilini tajribada oʻrganasiz va shu tamoyil bilan AI rasm promptini yigʻasiz.

**Sayt:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html

Odam rasmni bir zumda chizmaydi. Quti va silindr bilan tuzilmani quradi, yorugʻlikni belgilaydi, keyin matoni qoʻyadi. 3D render ham, tasvir yaratuvchi AI ham shu tartibda ishlaydi. Bu laboratoriyada shu tamoyil bilan piksel personajlar Haru, Sia va Moa ni anime va fotorealistik uslubga olib boramiz.

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirganda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtadi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Qahramonlar
| Rol | Personaj |
|---|---|
| Modellar | Yordamchi Haru (1 va 4-boʻlim), stajyor 1 Sia (2-boʻlim), stajyor 2 Moa (3-boʻlim), 5 va 6-boʻlimlarda uchalasi |
| Rassomlar | AbaBot (avval natija, shoshilinch), Meva pashshasi tadqiqotchisi (avval tuzilmadan shubhalanadi) |
| Baholovchilar | X1·X2·X3 |
| Izoh | Doktor |

## Tuzilma
| Boʻlim | Sahifa | Mazmuni |
|---|---|---|
| Mundarija | `index.html` | Oʻqish tartibi, katta rasm (oldingi boʻlim cheklovi → keyingi boʻlim sababi), qahramonlar |
| 1-boʻlim | `01_structure.html` | Shaklga soddalashtirish, silindr halqa chiziqlari (sin), aylantirib koʻrish (3D manekin), perspektiv oraliqlari, qatlamlarni yigʻish |
| 2-boʻlim | `02_light.html` | Yorugʻlik = cos θ, hajm va tushuvchi soya, orol soyasi, soya xiraligi va aks etgan yorugʻlik, VFX render qatlami |
| 3-boʻlim | `03_folds.html` | Tortish, yigʻilish, osilish burmalari (mato simulyatsiyasi), burmalar joyi, oqim va burilish, egilish va qolgan mato (rθ) |
| 4-boʻlim | `04_ai_learns.html` | Oʻxshash rasmlarni guruhlash (K-means), yashirin fazo, diffuziya modellari, yoʻriqlash kuchi |
| 5-boʻlim | `05_pixel_to_real.html` | Personajning doimiy jumlasi, uslubni oʻzgartirish, asl rasmga bogʻliqlik kuchi, poza, chiziq va chuqurlik yoʻriqlari, prompt yigʻish mashqi |
| 6-boʻlim | `06_failure_lab.html` | Ataylab 8 xato tashxisi (belgi → sabab → tamoyil → tuzatuvchi prompt) |
| 7-boʻlim | `practice/index.html` | Amaliy maydon: foto studiya, kiyim xonasi, prompt ustaxonasi, tashxis stoli |

Barcha tajribalar tashqi kutubxonasiz ishlaydi va rasm fayllari boʻlmasa ham sahifa toʻliq holatda.

## Rasm
- Matndagi 40 ta rasm Genspark orqali yaratiladi. Soʻrov matni: `docs/image_requests/` (C01–C11 suhbatlari, saqlash nomi `checklist.csv`).
- Olingan rasmlarni `assets/img/{nom}.webp` ga joylang va `python3 build/build.py` ni qayta ishga tushiring — «rasm tayyorlanmoqda» oʻrinlari toʻladi. Muqova kelsa, ulashish uchun oldindan koʻrish rasmini `python3 build/make_og.py` bilan qayta yarating.
- Bu seriyada matn rasmlarida anime, yarim-fotorealistik va fotorealistik uslublarga ruxsat berilgan (muqova piksel-art). Fotorealistik uslub — personajni kosplay qilgan xayoliy katta yoshli model, real odam emas.

## Yigʻish va tekshirish
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Tamoyil va manba
1–3-boʻlimdagi chizish tamoyillari umumiy chizish tamoyillari boʻlib, Date Naoto «デジタルツールで描く！服のシワと影の描き方» (Mynavi) kitobining 1-bob asosiy qismi asosida tartibga solingan. Kitobning rasmlari, matni va chizmalari koʻchirilmagan; laboratoriya personajlari va tajribalari bilan qayta tuzilgan. AI tamoyillari DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021), ControlNet (Zhang et al., 2023) asosida soddalashtirilgan. Toʻliq roʻyxat har bir sahifa pastki qismida.

## Mualliflik huquqi
Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Personaj nomlari, sozlamalari va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas. Personaj rasmlari: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="ru"></a>

# Лаборатория рисования персонажа с опорой на структуру

> От пиксельного персонажа до реализма — принцип «структура → свет → складки» проверяем на опытах и собираем из него промпты для ИИ-рисунков.

**Сайт:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html

Человека не рисуют за один раз. Сначала задают структуру коробками и цилиндрами, затем выбирают свет, потом накладывают ткань. 3D-рендеринг и генеративные модели изображений движутся в том же порядке. В этой лаборатории по такому принципу мы переносим пиксельных персонажей лаборатории — Хару, Сию и Моа — в аниме- и реалистичный стиль.

## Язык

Эту серию можно читать на корейском (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐, либо в правом нижнем углу нажмите баннер 🌐. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы переходите на его версию. Если вы открыли адрес перевода, он открывается сразу.
- Добавьте к адресу `?lang=en` (или другой код), чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Персонажи
| Роль | Персонаж |
|---|---|
| Модель | Ассистент Хару (части 1 и 4), стажёр Сия (часть 2), стажёр Моа (часть 3), в частях 5 и 6 — все три |
| Художники | АбаБот (сразу результат), Исследователь-дрозофила (сомневается в структуре) |
| Жюри | X1·X2·X3 |
| Комментарии | Доктор |

## Состав
| Часть | Страница | Что здесь |
|---|---|---|
| Оглавление | `index.html` | Порядок чтения, общая картина (ограничения предыдущей части → причина следующей), персонажи |
| Часть 1 | `01_structure.html` | Упрощение до фигур, линии колец цилиндра (sin), поворот (3D-манекен), интервалы перспективы, наслоение |
| Часть 2 | `02_light.html` | Яркость = cos θ, объёмная и падающая тень, островная тень, размытие тени и отражённый свет, слои VFX-рендера |
| Часть 3 | `03_folds.html` | Складки натяжения, сборки, провисания (симуляция ткани), места появления складок, направление и изломы, изгиб и остаточная ткань (rθ) |
| Часть 4 | `04_ai_learns.html` | Группировка похожих картинок (K-means), латентное пространство, диффузионные модели, сила управления |
| Часть 5 | `05_pixel_to_real.html` | Фиксированные фразы персонажа, смена стиля, сила опоры на оригинал, направляющие по позе, линиям и глубине, практика сборки промпта |
| Часть 6 | `06_failure_lab.html` | Диагностика 8 намеренных ошибок (симптом → причина → принцип → промпт для исправления) |
| Часть 7 | `practice/index.html` | Практическая зона: фотостудия, гардеробная, мастерская промптов, диагностический стол |

Все опыты работают без внешних библиотек, а страница полностью готова даже без картинок.

## Рисунок
- Картинки в тексте (40 штук) создаются в Genspark. Запросы: `docs/image_requests/` (диалоги C01–C11, имя для сохранения — `checklist.csv`).
- Полученные картинки сохраняйте как `assets/img/{имя}.webp`, затем запустите `python3 build/build.py` — заглушки «рисунок готовится» заменятся. Когда придёт обложка, пересоберите предпросмотр командой `python3 build/make_og.py`.
- Только в этой серии в картинках в тексте допускаются аниме-, полуреалистичный и реалистичный стили (обложка — пиксель-арт). Реалистичный стиль — это косплей персонажей взрослыми моделями-вымыслом, а не реальные люди.

## Сборка и проверка
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Принципы и источники
Принципы рисунка частей 1–3 — общие принципы рисунка, изложенные с опорой на главу 1 книги Наото Дате «デジタルツールで描く！服のシワと影の描き方» (Mynavi). Рисунки, тексты и схемы из книги не переносились; всё построено заново на персонажах и опытах лаборатории. Принципы ИИ изложены просто с опорой на DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021) и ControlNet (Zhang et al., 2023). Полный список — внизу каждой страницы.

## Авторские права
Текст · Ан Сансон (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Имена, описания и рисунки персонажей нельзя использовать без разрешения правообладателя Ан Сансона. Картинки персонажей: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="vi"></a>

# Xưởng vẽ nhân vật từ cấu trúc

> Từ nhân vật pixel đến ảnh thật — học nguyên lý vẽ theo trình tự cấu trúc → ánh sáng → nếp vải qua thí nghiệm, rồi ghép prompt vẽ AI bằng nguyên lý đó.

**Trang web:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html

Con người không vẽ một lần. Họ dựng cấu trúc bằng hộp và trụ tròn, định ánh sáng, rồi phủ vải. Kết xuất 3D và AI vẽ tranh cũng chạy theo cùng thứ tự. Xưởng này đưa nhân vật pixel Haru, Sia và Moa sang phong cách anime và ảnh thật bằng chính nguyên lý ấy.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: dùng ô 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ, trang sẽ chuyển sang bản ngôn ngữ đó. Nếu mở bằng địa chỉ bản dịch thì giữ nguyên.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật
| Vai trò | Nhân vật |
|---|---|
| Người mẫu | Trợ lý Haru (Phần 1·4), thực tập 1 Sia (Phần 2), thực tập 2 Moa (Phần 3), Phần 5·6 là cả ba |
| Họa sĩ | AbaBot (vẽ kết quả ngay một cách vội vàng), Nhà nghiên cứu Ruồi giấm (nghi ngờ cấu trúc trước) |
| Đánh giá viên | X1·X2·X3 |
| Giải thích | Tiến sĩ |

## Cấu trúc
| Phần | Trang | Nội dung |
|---|---|---|
| Mục lục | `index.html` | Thứ tự đọc, bức tranh lớn (giới hạn của phần trước → lý do phần sau), nhân vật |
| Phần 1 | `01_structure.html` | Đơn giản hóa thành khối hình, đường viền trụ (sin), xoay thử (ma-nơ-canh 3D), khoảng cách phối cảnh, xếp lớp |
| Phần 2 | `02_light.html` | Độ sáng = cos θ, nổi khối·bóng đổ, bóng đảo, làm mờ bóng·phản xạ, các lớp kết xuất VFX |
| Phần 3 | `03_folds.html` | Nếp kéo·tụ·chảy xệ (mô phỏng vải), vị trí nếp, dòng và chỗ gấp, uốn và vải thừa (rθ) |
| Phần 4 | `04_ai_learns.html` | Gom ảnh giống nhau (K-means), không gian tiềm ẩn, mô hình khuếch tán, cường độ hướng dẫn |
| Phần 5 | `05_pixel_to_real.html` | Câu cố định nhân vật, đổi phong cách, cường độ giữ ảnh gốc, hướng dẫn tư thế·nét·độ sâu, thực hành ghép prompt |
| Phần 6 | `06_failure_lab.html` | Chẩn đoán 8 lỗi cố ý (triệu chứng → nguyên nhân → nguyên lý → prompt sửa) |
| Phần 7 | `practice/index.html` | Sân luyện thực hành: studio chụp·phòng may·xưởng prompt·bàn chẩn đoán |

Mọi thí nghiệm chạy không cần thư viện ngoài, và trang vẫn hoàn chỉnh dù không có tệp ảnh.

## Hình
- 40 ảnh trong bài được tạo bằng Genspark. Yêu cầu: `docs/image_requests/` (hội thoại C01~C11, tên lưu trong `checklist.csv`).
- Đặt ảnh nhận được vào `assets/img/{tên}.webp` rồi chạy lại `python3 build/build.py` để thay các chỗ "Đang chuẩn bị ảnh". Khi có ảnh bìa, chạy `python3 build/make_og.py` để làm lại ảnh xem trước khi chia sẻ.
- Riêng loạt này cho phép ảnh minh họa phong cách anime, bán thực và ảnh thật (ảnh bìa là pixel art). Phong cách ảnh thật là người mẫu trưởng thành hóa trang nhân vật, không phải người thật có thật.

## Build và kiểm tra
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Nguyên lý và nguồn
Nguyên lý vẽ Phần 1–3 là nguyên lý vẽ chung, tóm tắt dựa trên Chương 1 của Date Naoto 『デジタルツールで描く！服のシワと影の描き方』(Mynavi). Không sao chép hình, câu hay sơ đồ của sách; đã dựng lại bằng nhân vật và thí nghiệm của xưởng. Nguyên lý AI được diễn giải đơn giản từ DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021) và ControlNet (Zhang et al., 2023). Danh sách đầy đủ ở chân trang mỗi bài.

## Bản quyền
Tác giả · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Tên, thiết lập và hình ảnh nhân vật không được sử dụng khi chưa có sự cho phép của tác giả Ahn Sangsun. Tranh nhân vật: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 先看结构的角色绘制实验室

> 从像素角色到真实感 — 通过实验掌握结构 → 光 → 褶皱的绘制原理，并用它组装 AI 绘图提示词。

**网站：** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html

人不会一次画完图画。先用方块和圆柱抓出结构，确定光，再披上布料。3D 渲染和图像生成 AI 也按同样的顺序运作。本实验室用这个原理，把实验室的像素角色 Haru、Sia、Moa 带到动漫风和真实风。

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅来选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是受支持的语言，会自动切换到对应语言版本。直接用译文地址打开则保持原样。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 登场人物
| 角色 | 人物 |
|---|---|
| 模特 | 助手 Haru（第1·4部），实习生1 Sia（第2部），实习生2 Moa（第3部），第5·6部三人全部 |
| 画师 | 算盘宝（急于先看结果）、果蝇研究员（先怀疑结构） |
| 评审团 | X1·X2·X3 |
| 讲解 | 博士 |

## 结构
| 部 | 页面 | 内容 |
|---|---|---|
| 目录 | `index.html` | 阅读顺序、整体概览（前一部的局限 → 下一部的原因）、登场人物 |
| 第1部 | `01_structure.html` | 简化为几何形体、圆柱环线（sin）、转动观察（3D 人台）、透视间距、图层叠加 |
| 第2部 | `02_light.html` | 亮度 = cos θ、立体感与投影、孤岛阴影、阴影模糊与反射光、VFX 渲染层 |
| 第3部 | `03_folds.html` | 拉扯·聚拢·下垂褶皱（布料模拟）、褶皱产生位置、走向与折角、弯折与多余布料（rθ） |
| 第4部 | `04_ai_learns.html` | 相似图归类（K-means）、潜空间、扩散模型、引导强度 |
| 第5部 | `05_pixel_to_real.html` | 角色固定句子、画风转换、原图保留强度、姿势·线稿·深度引导图、提示词组装练习 |
| 第6部 | `06_failure_lab.html` | 刻意制造的 8 种失败诊断（症状 → 原因 → 原理 → 修改提示词） |
| 第7部 | `practice/index.html` | 实战练习场：拍摄棚·服装间·提示词工坊·诊断台 |

所有实验都不依赖外部库运行，即使没有图片文件，页面也是完整的。

## 图
- 正文配图 40 张用 Genspark 制作。请求文本：`docs/image_requests/`（对话 C01–C11，保存名见 `checklist.csv`）。
- 收到的图片放入 `assets/img/{名称}.webp` 后，重新运行 `python3 build/build.py`，“图片准备中”占位即会被替换。封面到位后，运行 `python3 build/make_og.py` 重新生成分享预览图。
- 本系列仅在正文配图中允许动漫风、半写实风和写实风（封面为像素画）。写实风是角色的 cosplay，是虚构的成年模特，并非真实人物。

## 构建与检查
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 原理与出处
第1–3部的绘制原理是一般绘画原理，参考了伊达直人『デジタルツールで描く！服のシワと影の描き方』（Mynavi）第1章基础篇整理而成。书中的图画、文字、示意图均未搬运，而是用实验室角色与实验重新构成。AI 原理则基于 DDPM（Ho et al., 2020）、Classifier-Free Guidance（Ho & Salimans, 2022）、SDEdit（Meng et al., 2021）、ControlNet（Zhang et al., 2023）简化而成。完整列表见各页面页脚。

## 版权
文：安相善（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
角色名称、设定与图像未经版权所有者安尚善许可不得使用。角色图：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="en"></a>

# Character drawing lab that looks at structure first

> From pixel characters to realistic — learn through experiments the principles of drawing in order: structure → light → folds, and assemble AI image prompts from them.

**Site:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html

People don't draw in one go. They set up structure with boxes and cylinders, decide the light, then drape the cloth. 3D rendering and image-generating AI both move in the same order. In this lab, we take the lab's pixel characters Haru, Sia, and Moa into anime and realistic styles using these principles.

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. Opening a translated address opens it as-is.
- Add `?lang=en` (or similar) to the end of the address to open that language directly.
- Language edition files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cast
| Role | Character |
|---|---|
| Model | Assistant Haru (Parts 1 and 4), intern 1 Sia (Part 2), intern 2 Moa (Part 3); all three in Parts 5 and 6 |
| Painter | AbaBot (rushes to results), Fruit Fly Researcher (suspects structure first) |
| Evaluators | X1·X2·X3 |
| Commentary | Doctor |

## Structure
| Part | Page | What it covers |
|---|---|---|
| Contents | `index.html` | Reading order, big picture (limits of the previous part → why the next part), cast |
| Part 1 | `01_structure.html` | Simplifying to shapes, cylinder contour lines (sin), turning (3D mannequin), perspective spacing, layer stacking |
| Part 2 | `02_light.html` | Brightness = cos θ, volumetric and falling shadows, island shadows, shadow blur and reflected light, VFX render layers |
| Part 3 | `03_folds.html` | Pulling, gathering, and sagging folds (cloth simulation), where folds form, flow and bends, bending and leftover cloth (rθ) |
| Part 4 | `04_ai_learns.html` | Grouping similar images (K-means), latent space, diffusion models, guidance strength |
| Part 5 | `05_pixel_to_real.html` | Fixed character sentences, style change, original-reference strength, pose/line/depth guides, prompt assembly practice |
| Part 6 | `06_failure_lab.html` | Diagnosis of 8 deliberate failures (symptom → cause → principle → prompt to fix it) |
| Part 7 | `practice/index.html` | Practice range: photo studio, wardrobe, prompt workshop, diagnosis desk |

Every experiment runs without external libraries, and the page is complete even without image files.

## Figure
- The 40 in-text images are made with Genspark. Request text: `docs/image_requests/` (conversations C01–C11, saved names in `checklist.csv`).
- Place received images at `assets/img/{name}.webp` and re-run `python3 build/build.py` to fill the 'image in preparation' placeholders. When the cover arrives, re-run `python3 build/make_og.py` to rebuild the share preview.
- This series alone allows anime, semi-realistic, and realistic styles in in-text images (the cover is pixel art). Realistic style is a fictional adult model cosplaying the character, not a real person.

## Build and checks
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Principles and sources
The drawing principles in Parts 1–3 are general drawing principles, organized with reference to Naoto Date, 『デジタルツールで描く！服のシワと影の描き方』 (Mynavi), Chapter 1 Basics. The book's images, text, and diagrams are not reused; the lab built new content with its own characters and experiments. The AI principles are simplified from DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021), and ControlNet (Zhang et al., 2023). The full list is in each page's footer.

## Copyright
Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Character names, settings, and art may not be used without permission from the copyright holder, Ahn Sangsun. Character art: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="zh"></a>

# 先看结构的角色绘制实验室

> 从像素角色到真实感 — 通过实验掌握结构 → 光 → 褶皱的绘制原理，并用它组装 AI 绘图提示词。

**网站：** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html

人不会一次画完图画。先用方块和圆柱抓出结构，确定光，再披上布料。3D 渲染和图像生成 AI 也按同样的顺序运作。本实验室用这个原理，把实验室的像素角色 Haru、Sia、Moa 带到动漫风和真实风。

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅来选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是受支持的语言，会自动切换到对应语言版本。直接用译文地址打开则保持原样。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 登场人物
| 角色 | 人物 |
|---|---|
| 模特 | 助手 Haru（第1·4部），实习生1 Sia（第2部），实习生2 Moa（第3部），第5·6部三人全部 |
| 画师 | 算盘宝（急于先看结果）、果蝇研究员（先怀疑结构） |
| 评审团 | X1·X2·X3 |
| 讲解 | 博士 |

## 结构
| 部 | 页面 | 内容 |
|---|---|---|
| 目录 | `index.html` | 阅读顺序、整体概览（前一部的局限 → 下一部的原因）、登场人物 |
| 第1部 | `01_structure.html` | 简化为几何形体、圆柱环线（sin）、转动观察（3D 人台）、透视间距、图层叠加 |
| 第2部 | `02_light.html` | 亮度 = cos θ、立体感与投影、孤岛阴影、阴影模糊与反射光、VFX 渲染层 |
| 第3部 | `03_folds.html` | 拉扯·聚拢·下垂褶皱（布料模拟）、褶皱产生位置、走向与折角、弯折与多余布料（rθ） |
| 第4部 | `04_ai_learns.html` | 相似图归类（K-means）、潜空间、扩散模型、引导强度 |
| 第5部 | `05_pixel_to_real.html` | 角色固定句子、画风转换、原图保留强度、姿势·线稿·深度引导图、提示词组装练习 |
| 第6部 | `06_failure_lab.html` | 刻意制造的 8 种失败诊断（症状 → 原因 → 原理 → 修改提示词） |
| 第7部 | `practice/index.html` | 实战练习场：拍摄棚·服装间·提示词工坊·诊断台 |

所有实验都不依赖外部库运行，即使没有图片文件，页面也是完整的。

## 图
- 正文配图 40 张用 Genspark 制作。请求文本：`docs/image_requests/`（对话 C01–C11，保存名见 `checklist.csv`）。
- 收到的图片放入 `assets/img/{名称}.webp` 后，重新运行 `python3 build/build.py`，“图片准备中”占位即会被替换。封面到位后，运行 `python3 build/make_og.py` 重新生成分享预览图。
- 本系列仅在正文配图中允许动漫风、半写实风和写实风（封面为像素画）。写实风是角色的 cosplay，是虚构的成年模特，并非真实人物。

## 构建与检查
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 原理与出处
第1–3部的绘制原理是一般绘画原理，参考了伊达直人『デジタルツールで描く！服のシワと影の描き方』（Mynavi）第1章基础篇整理而成。书中的图画、文字、示意图均未搬运，而是用实验室角色与实验重新构成。AI 原理则基于 DDPM（Ho et al., 2020）、Classifier-Free Guidance（Ho & Salimans, 2022）、SDEdit（Meng et al., 2021）、ControlNet（Zhang et al., 2023）简化而成。完整列表见各页面页脚。

## 版权
文：安相善（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
角色名称、设定与图像未经版权所有者安尚善许可不得使用。角色图：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="ja"></a>

# 構造から先に見るキャラクター描き研究室

> ピクセルキャラを実写まで — 構造 → 光 → しわの順に描く原理を実験で学び、その原理でAIの画像プロンプトを組み立てます。

**サイト:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html

人は絵を一度に描きません。箱と円柱で構造を取り、光を決め、布をのせます。3Dレンダリングも、画像生成AIも同じ順で動きます。この研究室では、この原理で研究室のピクセルキャラ ハル・シア・モアをアニメ風と実写風へ連れて行きます。

## 言語

このシリーズは韓国語の原本と、外国語版6つで見られます。

- 選び方：画面最上部のメニューにある 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスから入ったときはそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 登場人物
| 役割 | キャラクター |
|---|---|
| モデル | 助手ハル（1・4部）、インターン1 シア（2部）、インターン2 モア（3部）、5・6部は三人全員 |
| 画家 | アバボット（結果を先に急ぐ）、ショウジョウバエ研究員（構造から疑う） |
| 評価団 | X1·X2·X3 |
| 解説 | 博士 |

## 構成
| 部 | ページ | 扱う内容 |
|---|---|---|
| 目次 | `index.html` | 読む順序、全体像（前の部の限界 → 次の部の理由）、登場人物 |
| 1部 | `01_structure.html` | 図形への単純化、円柱の輪郭線（sin）、回して見る（3Dマネキン）、遠近の間隔、レイヤーの重ね方 |
| 2部 | `02_light.html` | 明るさ = cos θ、立体感・落ちる影、島の影、影のぼかし・反射光、VFXのレンダ層 |
| 3部 | `03_folds.html` | 引っぱり・集まり・たるみのしわ（布のシミュレーション）、しわの位置、流れと折れ、曲げと余る布（rθ） |
| 4部 | `04_ai_learns.html` | 似た絵をまとめる（K-平均）、潜在空間、拡散モデル、誘導の強さ |
| 5部 | `05_pixel_to_real.html` | キャラクターの固定の文、画風の変え方、元画像の反映強度、ポーズ・線画・深度のガイド、プロンプトの組み立て練習 |
| 6部 | `06_failure_lab.html` | 意図的な失敗8種の診断（症状 → 原因 → 原理 → 直すプロンプト） |
| 7部 | `practice/index.html` | 実戦練習場：撮影スタジオ・衣装室・プロンプト工房・診断デスク |

全ての実験は外部ライブラリなしで動き、絵のファイルがなくてもページは完成した状態です。

## 図
- 本文の絵40枚はGensparkで作ります。依頼文：`docs/image_requests/`（会話 C01〜C11、保存名は `checklist.csv`）。
- 受け取った絵は `assets/img/{名前}.webp` に入れ、`python3 build/build.py` を再実行すると「絵の準備中」の場所が埋まります。表紙が届いたら `python3 build/make_og.py` で共有プレビューを作り直します。
- このシリーズだけ、本文の絵にアニメ風・準実写風・実写風を許可しています（表紙はピクセルアート）。実写風はキャラクターのコスプレをした架空の成人モデルで、実在の人物ではありません。

## ビルドと点検
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 原理と出典
1〜3部の描画原理は一般的な描画の原理で、伊達直人『デジタルツールで描く！服のシワと影の描き方』（マイナビ）第1章 基本編を参考に整理しました。本の絵・文・図は写さず、研究室のキャラクターと実験で新しく組み立てました。AIの原理は DDPM（Ho et al., 2020）、Classifier-Free Guidance（Ho & Salimans, 2022）、SDEdit（Meng et al., 2021）、ControlNet（Zhang et al., 2023）をもとにやさしく解説しました。全一覧は各ページのフッターにあります。

## 著作権
文 · 安相善（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
キャラクターの名前・設定・絵は、著作権者 安相善の許可なく使用できません。キャラクター画像：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="uz"></a>

# Tuzilma avval koʻriladigan personaj chizish laboratoriyasi

> Piksel personajni fotorealistikgacha — tuzilma → yorugʻlik → burma tartibida chizish tamoyilini tajribada oʻrganasiz va shu tamoyil bilan AI rasm promptini yigʻasiz.

**Sayt:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html

Odam rasmni bir zumda chizmaydi. Quti va silindr bilan tuzilmani quradi, yorugʻlikni belgilaydi, keyin matoni qoʻyadi. 3D render ham, tasvir yaratuvchi AI ham shu tartibda ishlaydi. Bu laboratoriyada shu tamoyil bilan piksel personajlar Haru, Sia va Moa ni anime va fotorealistik uslubga olib boramiz.

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirganda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtadi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Qahramonlar
| Rol | Personaj |
|---|---|
| Modellar | Yordamchi Haru (1 va 4-boʻlim), stajyor 1 Sia (2-boʻlim), stajyor 2 Moa (3-boʻlim), 5 va 6-boʻlimlarda uchalasi |
| Rassomlar | AbaBot (avval natija, shoshilinch), Meva pashshasi tadqiqotchisi (avval tuzilmadan shubhalanadi) |
| Baholovchilar | X1·X2·X3 |
| Izoh | Doktor |

## Tuzilma
| Boʻlim | Sahifa | Mazmuni |
|---|---|---|
| Mundarija | `index.html` | Oʻqish tartibi, katta rasm (oldingi boʻlim cheklovi → keyingi boʻlim sababi), qahramonlar |
| 1-boʻlim | `01_structure.html` | Shaklga soddalashtirish, silindr halqa chiziqlari (sin), aylantirib koʻrish (3D manekin), perspektiv oraliqlari, qatlamlarni yigʻish |
| 2-boʻlim | `02_light.html` | Yorugʻlik = cos θ, hajm va tushuvchi soya, orol soyasi, soya xiraligi va aks etgan yorugʻlik, VFX render qatlami |
| 3-boʻlim | `03_folds.html` | Tortish, yigʻilish, osilish burmalari (mato simulyatsiyasi), burmalar joyi, oqim va burilish, egilish va qolgan mato (rθ) |
| 4-boʻlim | `04_ai_learns.html` | Oʻxshash rasmlarni guruhlash (K-means), yashirin fazo, diffuziya modellari, yoʻriqlash kuchi |
| 5-boʻlim | `05_pixel_to_real.html` | Personajning doimiy jumlasi, uslubni oʻzgartirish, asl rasmga bogʻliqlik kuchi, poza, chiziq va chuqurlik yoʻriqlari, prompt yigʻish mashqi |
| 6-boʻlim | `06_failure_lab.html` | Ataylab 8 xato tashxisi (belgi → sabab → tamoyil → tuzatuvchi prompt) |
| 7-boʻlim | `practice/index.html` | Amaliy maydon: foto studiya, kiyim xonasi, prompt ustaxonasi, tashxis stoli |

Barcha tajribalar tashqi kutubxonasiz ishlaydi va rasm fayllari boʻlmasa ham sahifa toʻliq holatda.

## Rasm
- Matndagi 40 ta rasm Genspark orqali yaratiladi. Soʻrov matni: `docs/image_requests/` (C01–C11 suhbatlari, saqlash nomi `checklist.csv`).
- Olingan rasmlarni `assets/img/{nom}.webp` ga joylang va `python3 build/build.py` ni qayta ishga tushiring — «rasm tayyorlanmoqda» oʻrinlari toʻladi. Muqova kelsa, ulashish uchun oldindan koʻrish rasmini `python3 build/make_og.py` bilan qayta yarating.
- Bu seriyada matn rasmlarida anime, yarim-fotorealistik va fotorealistik uslublarga ruxsat berilgan (muqova piksel-art). Fotorealistik uslub — personajni kosplay qilgan xayoliy katta yoshli model, real odam emas.

## Yigʻish va tekshirish
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Tamoyil va manba
1–3-boʻlimdagi chizish tamoyillari umumiy chizish tamoyillari boʻlib, Date Naoto «デジタルツールで描く！服のシワと影の描き方» (Mynavi) kitobining 1-bob asosiy qismi asosida tartibga solingan. Kitobning rasmlari, matni va chizmalari koʻchirilmagan; laboratoriya personajlari va tajribalari bilan qayta tuzilgan. AI tamoyillari DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021), ControlNet (Zhang et al., 2023) asosida soddalashtirilgan. Toʻliq roʻyxat har bir sahifa pastki qismida.

## Mualliflik huquqi
Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Personaj nomlari, sozlamalari va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas. Personaj rasmlari: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="ru"></a>

# Лаборатория рисования персонажа с опорой на структуру

> От пиксельного персонажа до реализма — принцип «структура → свет → складки» проверяем на опытах и собираем из него промпты для ИИ-рисунков.

**Сайт:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html

Человека не рисуют за один раз. Сначала задают структуру коробками и цилиндрами, затем выбирают свет, потом накладывают ткань. 3D-рендеринг и генеративные модели изображений движутся в том же порядке. В этой лаборатории по такому принципу мы переносим пиксельных персонажей лаборатории — Хару, Сию и Моа — в аниме- и реалистичный стиль.

## Язык

Эту серию можно читать на корейском (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐, либо в правом нижнем углу нажмите баннер 🌐. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы переходите на его версию. Если вы открыли адрес перевода, он открывается сразу.
- Добавьте к адресу `?lang=en` (или другой код), чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Персонажи
| Роль | Персонаж |
|---|---|
| Модель | Ассистент Хару (части 1 и 4), стажёр Сия (часть 2), стажёр Моа (часть 3), в частях 5 и 6 — все три |
| Художники | АбаБот (сразу результат), Исследователь-дрозофила (сомневается в структуре) |
| Жюри | X1·X2·X3 |
| Комментарии | Доктор |

## Состав
| Часть | Страница | Что здесь |
|---|---|---|
| Оглавление | `index.html` | Порядок чтения, общая картина (ограничения предыдущей части → причина следующей), персонажи |
| Часть 1 | `01_structure.html` | Упрощение до фигур, линии колец цилиндра (sin), поворот (3D-манекен), интервалы перспективы, наслоение |
| Часть 2 | `02_light.html` | Яркость = cos θ, объёмная и падающая тень, островная тень, размытие тени и отражённый свет, слои VFX-рендера |
| Часть 3 | `03_folds.html` | Складки натяжения, сборки, провисания (симуляция ткани), места появления складок, направление и изломы, изгиб и остаточная ткань (rθ) |
| Часть 4 | `04_ai_learns.html` | Группировка похожих картинок (K-means), латентное пространство, диффузионные модели, сила управления |
| Часть 5 | `05_pixel_to_real.html` | Фиксированные фразы персонажа, смена стиля, сила опоры на оригинал, направляющие по позе, линиям и глубине, практика сборки промпта |
| Часть 6 | `06_failure_lab.html` | Диагностика 8 намеренных ошибок (симптом → причина → принцип → промпт для исправления) |
| Часть 7 | `practice/index.html` | Практическая зона: фотостудия, гардеробная, мастерская промптов, диагностический стол |

Все опыты работают без внешних библиотек, а страница полностью готова даже без картинок.

## Рисунок
- Картинки в тексте (40 штук) создаются в Genspark. Запросы: `docs/image_requests/` (диалоги C01–C11, имя для сохранения — `checklist.csv`).
- Полученные картинки сохраняйте как `assets/img/{имя}.webp`, затем запустите `python3 build/build.py` — заглушки «рисунок готовится» заменятся. Когда придёт обложка, пересоберите предпросмотр командой `python3 build/make_og.py`.
- Только в этой серии в картинках в тексте допускаются аниме-, полуреалистичный и реалистичный стили (обложка — пиксель-арт). Реалистичный стиль — это косплей персонажей взрослыми моделями-вымыслом, а не реальные люди.

## Сборка и проверка
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Принципы и источники
Принципы рисунка частей 1–3 — общие принципы рисунка, изложенные с опорой на главу 1 книги Наото Дате «デジタルツールで描く！服のシワと影の描き方» (Mynavi). Рисунки, тексты и схемы из книги не переносились; всё построено заново на персонажах и опытах лаборатории. Принципы ИИ изложены просто с опорой на DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021) и ControlNet (Zhang et al., 2023). Полный список — внизу каждой страницы.

## Авторские права
Текст · Ан Сансон (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Имена, описания и рисунки персонажей нельзя использовать без разрешения правообладателя Ан Сансона. Картинки персонажей: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="vi"></a>

# Xưởng vẽ nhân vật từ cấu trúc

> Từ nhân vật pixel đến ảnh thật — học nguyên lý vẽ theo trình tự cấu trúc → ánh sáng → nếp vải qua thí nghiệm, rồi ghép prompt vẽ AI bằng nguyên lý đó.

**Trang web:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html

Con người không vẽ một lần. Họ dựng cấu trúc bằng hộp và trụ tròn, định ánh sáng, rồi phủ vải. Kết xuất 3D và AI vẽ tranh cũng chạy theo cùng thứ tự. Xưởng này đưa nhân vật pixel Haru, Sia và Moa sang phong cách anime và ảnh thật bằng chính nguyên lý ấy.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: dùng ô 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ, trang sẽ chuyển sang bản ngôn ngữ đó. Nếu mở bằng địa chỉ bản dịch thì giữ nguyên.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật
| Vai trò | Nhân vật |
|---|---|
| Người mẫu | Trợ lý Haru (Phần 1·4), thực tập 1 Sia (Phần 2), thực tập 2 Moa (Phần 3), Phần 5·6 là cả ba |
| Họa sĩ | AbaBot (vẽ kết quả ngay một cách vội vàng), Nhà nghiên cứu Ruồi giấm (nghi ngờ cấu trúc trước) |
| Đánh giá viên | X1·X2·X3 |
| Giải thích | Tiến sĩ |

## Cấu trúc
| Phần | Trang | Nội dung |
|---|---|---|
| Mục lục | `index.html` | Thứ tự đọc, bức tranh lớn (giới hạn của phần trước → lý do phần sau), nhân vật |
| Phần 1 | `01_structure.html` | Đơn giản hóa thành khối hình, đường viền trụ (sin), xoay thử (ma-nơ-canh 3D), khoảng cách phối cảnh, xếp lớp |
| Phần 2 | `02_light.html` | Độ sáng = cos θ, nổi khối·bóng đổ, bóng đảo, làm mờ bóng·phản xạ, các lớp kết xuất VFX |
| Phần 3 | `03_folds.html` | Nếp kéo·tụ·chảy xệ (mô phỏng vải), vị trí nếp, dòng và chỗ gấp, uốn và vải thừa (rθ) |
| Phần 4 | `04_ai_learns.html` | Gom ảnh giống nhau (K-means), không gian tiềm ẩn, mô hình khuếch tán, cường độ hướng dẫn |
| Phần 5 | `05_pixel_to_real.html` | Câu cố định nhân vật, đổi phong cách, cường độ giữ ảnh gốc, hướng dẫn tư thế·nét·độ sâu, thực hành ghép prompt |
| Phần 6 | `06_failure_lab.html` | Chẩn đoán 8 lỗi cố ý (triệu chứng → nguyên nhân → nguyên lý → prompt sửa) |
| Phần 7 | `practice/index.html` | Sân luyện thực hành: studio chụp·phòng may·xưởng prompt·bàn chẩn đoán |

Mọi thí nghiệm chạy không cần thư viện ngoài, và trang vẫn hoàn chỉnh dù không có tệp ảnh.

## Hình
- 40 ảnh trong bài được tạo bằng Genspark. Yêu cầu: `docs/image_requests/` (hội thoại C01~C11, tên lưu trong `checklist.csv`).
- Đặt ảnh nhận được vào `assets/img/{tên}.webp` rồi chạy lại `python3 build/build.py` để thay các chỗ "Đang chuẩn bị ảnh". Khi có ảnh bìa, chạy `python3 build/make_og.py` để làm lại ảnh xem trước khi chia sẻ.
- Riêng loạt này cho phép ảnh minh họa phong cách anime, bán thực và ảnh thật (ảnh bìa là pixel art). Phong cách ảnh thật là người mẫu trưởng thành hóa trang nhân vật, không phải người thật có thật.

## Build và kiểm tra
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Nguyên lý và nguồn
Nguyên lý vẽ Phần 1–3 là nguyên lý vẽ chung, tóm tắt dựa trên Chương 1 của Date Naoto 『デジタルツールで描く！服のシワと影の描き方』(Mynavi). Không sao chép hình, câu hay sơ đồ của sách; đã dựng lại bằng nhân vật và thí nghiệm của xưởng. Nguyên lý AI được diễn giải đơn giản từ DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021) và ControlNet (Zhang et al., 2023). Danh sách đầy đủ ở chân trang mỗi bài.

## Bản quyền
Tác giả · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Tên, thiết lập và hình ảnh nhân vật không được sử dụng khi chưa có sự cho phép của tác giả Ahn Sangsun. Tranh nhân vật: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 構造から先に見るキャラクター描き研究室

> ピクセルキャラを実写まで — 構造 → 光 → しわの順に描く原理を実験で学び、その原理でAIの画像プロンプトを組み立てます。

**サイト:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html

人は絵を一度に描きません。箱と円柱で構造を取り、光を決め、布をのせます。3Dレンダリングも、画像生成AIも同じ順で動きます。この研究室では、この原理で研究室のピクセルキャラ ハル・シア・モアをアニメ風と実写風へ連れて行きます。

## 言語

このシリーズは韓国語の原本と、外国語版6つで見られます。

- 選び方：画面最上部のメニューにある 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスから入ったときはそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 登場人物
| 役割 | キャラクター |
|---|---|
| モデル | 助手ハル（1・4部）、インターン1 シア（2部）、インターン2 モア（3部）、5・6部は三人全員 |
| 画家 | アバボット（結果を先に急ぐ）、ショウジョウバエ研究員（構造から疑う） |
| 評価団 | X1·X2·X3 |
| 解説 | 博士 |

## 構成
| 部 | ページ | 扱う内容 |
|---|---|---|
| 目次 | `index.html` | 読む順序、全体像（前の部の限界 → 次の部の理由）、登場人物 |
| 1部 | `01_structure.html` | 図形への単純化、円柱の輪郭線（sin）、回して見る（3Dマネキン）、遠近の間隔、レイヤーの重ね方 |
| 2部 | `02_light.html` | 明るさ = cos θ、立体感・落ちる影、島の影、影のぼかし・反射光、VFXのレンダ層 |
| 3部 | `03_folds.html` | 引っぱり・集まり・たるみのしわ（布のシミュレーション）、しわの位置、流れと折れ、曲げと余る布（rθ） |
| 4部 | `04_ai_learns.html` | 似た絵をまとめる（K-平均）、潜在空間、拡散モデル、誘導の強さ |
| 5部 | `05_pixel_to_real.html` | キャラクターの固定の文、画風の変え方、元画像の反映強度、ポーズ・線画・深度のガイド、プロンプトの組み立て練習 |
| 6部 | `06_failure_lab.html` | 意図的な失敗8種の診断（症状 → 原因 → 原理 → 直すプロンプト） |
| 7部 | `practice/index.html` | 実戦練習場：撮影スタジオ・衣装室・プロンプト工房・診断デスク |

全ての実験は外部ライブラリなしで動き、絵のファイルがなくてもページは完成した状態です。

## 図
- 本文の絵40枚はGensparkで作ります。依頼文：`docs/image_requests/`（会話 C01〜C11、保存名は `checklist.csv`）。
- 受け取った絵は `assets/img/{名前}.webp` に入れ、`python3 build/build.py` を再実行すると「絵の準備中」の場所が埋まります。表紙が届いたら `python3 build/make_og.py` で共有プレビューを作り直します。
- このシリーズだけ、本文の絵にアニメ風・準実写風・実写風を許可しています（表紙はピクセルアート）。実写風はキャラクターのコスプレをした架空の成人モデルで、実在の人物ではありません。

## ビルドと点検
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 原理と出典
1〜3部の描画原理は一般的な描画の原理で、伊達直人『デジタルツールで描く！服のシワと影の描き方』（マイナビ）第1章 基本編を参考に整理しました。本の絵・文・図は写さず、研究室のキャラクターと実験で新しく組み立てました。AIの原理は DDPM（Ho et al., 2020）、Classifier-Free Guidance（Ho & Salimans, 2022）、SDEdit（Meng et al., 2021）、ControlNet（Zhang et al., 2023）をもとにやさしく解説しました。全一覧は各ページのフッターにあります。

## 著作権
文 · 安相善（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
キャラクターの名前・設定・絵は、著作権者 安相善の許可なく使用できません。キャラクター画像：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="en"></a>

# Character drawing lab that looks at structure first

> From pixel characters to realistic — learn through experiments the principles of drawing in order: structure → light → folds, and assemble AI image prompts from them.

**Site:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html

People don't draw in one go. They set up structure with boxes and cylinders, decide the light, then drape the cloth. 3D rendering and image-generating AI both move in the same order. In this lab, we take the lab's pixel characters Haru, Sia, and Moa into anime and realistic styles using these principles.

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. Opening a translated address opens it as-is.
- Add `?lang=en` (or similar) to the end of the address to open that language directly.
- Language edition files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cast
| Role | Character |
|---|---|
| Model | Assistant Haru (Parts 1 and 4), intern 1 Sia (Part 2), intern 2 Moa (Part 3); all three in Parts 5 and 6 |
| Painter | AbaBot (rushes to results), Fruit Fly Researcher (suspects structure first) |
| Evaluators | X1·X2·X3 |
| Commentary | Doctor |

## Structure
| Part | Page | What it covers |
|---|---|---|
| Contents | `index.html` | Reading order, big picture (limits of the previous part → why the next part), cast |
| Part 1 | `01_structure.html` | Simplifying to shapes, cylinder contour lines (sin), turning (3D mannequin), perspective spacing, layer stacking |
| Part 2 | `02_light.html` | Brightness = cos θ, volumetric and falling shadows, island shadows, shadow blur and reflected light, VFX render layers |
| Part 3 | `03_folds.html` | Pulling, gathering, and sagging folds (cloth simulation), where folds form, flow and bends, bending and leftover cloth (rθ) |
| Part 4 | `04_ai_learns.html` | Grouping similar images (K-means), latent space, diffusion models, guidance strength |
| Part 5 | `05_pixel_to_real.html` | Fixed character sentences, style change, original-reference strength, pose/line/depth guides, prompt assembly practice |
| Part 6 | `06_failure_lab.html` | Diagnosis of 8 deliberate failures (symptom → cause → principle → prompt to fix it) |
| Part 7 | `practice/index.html` | Practice range: photo studio, wardrobe, prompt workshop, diagnosis desk |

Every experiment runs without external libraries, and the page is complete even without image files.

## Figure
- The 40 in-text images are made with Genspark. Request text: `docs/image_requests/` (conversations C01–C11, saved names in `checklist.csv`).
- Place received images at `assets/img/{name}.webp` and re-run `python3 build/build.py` to fill the 'image in preparation' placeholders. When the cover arrives, re-run `python3 build/make_og.py` to rebuild the share preview.
- This series alone allows anime, semi-realistic, and realistic styles in in-text images (the cover is pixel art). Realistic style is a fictional adult model cosplaying the character, not a real person.

## Build and checks
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Principles and sources
The drawing principles in Parts 1–3 are general drawing principles, organized with reference to Naoto Date, 『デジタルツールで描く！服のシワと影の描き方』 (Mynavi), Chapter 1 Basics. The book's images, text, and diagrams are not reused; the lab built new content with its own characters and experiments. The AI principles are simplified from DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021), and ControlNet (Zhang et al., 2023). The full list is in each page's footer.

## Copyright
Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Character names, settings, and art may not be used without permission from the copyright holder, Ahn Sangsun. Character art: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="zh"></a>

# 先看结构的角色绘制实验室

> 从像素角色到真实感 — 通过实验掌握结构 → 光 → 褶皱的绘制原理，并用它组装 AI 绘图提示词。

**网站：** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html

人不会一次画完图画。先用方块和圆柱抓出结构，确定光，再披上布料。3D 渲染和图像生成 AI 也按同样的顺序运作。本实验室用这个原理，把实验室的像素角色 Haru、Sia、Moa 带到动漫风和真实风。

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅来选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是受支持的语言，会自动切换到对应语言版本。直接用译文地址打开则保持原样。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 登场人物
| 角色 | 人物 |
|---|---|
| 模特 | 助手 Haru（第1·4部），实习生1 Sia（第2部），实习生2 Moa（第3部），第5·6部三人全部 |
| 画师 | 算盘宝（急于先看结果）、果蝇研究员（先怀疑结构） |
| 评审团 | X1·X2·X3 |
| 讲解 | 博士 |

## 结构
| 部 | 页面 | 内容 |
|---|---|---|
| 目录 | `index.html` | 阅读顺序、整体概览（前一部的局限 → 下一部的原因）、登场人物 |
| 第1部 | `01_structure.html` | 简化为几何形体、圆柱环线（sin）、转动观察（3D 人台）、透视间距、图层叠加 |
| 第2部 | `02_light.html` | 亮度 = cos θ、立体感与投影、孤岛阴影、阴影模糊与反射光、VFX 渲染层 |
| 第3部 | `03_folds.html` | 拉扯·聚拢·下垂褶皱（布料模拟）、褶皱产生位置、走向与折角、弯折与多余布料（rθ） |
| 第4部 | `04_ai_learns.html` | 相似图归类（K-means）、潜空间、扩散模型、引导强度 |
| 第5部 | `05_pixel_to_real.html` | 角色固定句子、画风转换、原图保留强度、姿势·线稿·深度引导图、提示词组装练习 |
| 第6部 | `06_failure_lab.html` | 刻意制造的 8 种失败诊断（症状 → 原因 → 原理 → 修改提示词） |
| 第7部 | `practice/index.html` | 实战练习场：拍摄棚·服装间·提示词工坊·诊断台 |

所有实验都不依赖外部库运行，即使没有图片文件，页面也是完整的。

## 图
- 正文配图 40 张用 Genspark 制作。请求文本：`docs/image_requests/`（对话 C01–C11，保存名见 `checklist.csv`）。
- 收到的图片放入 `assets/img/{名称}.webp` 后，重新运行 `python3 build/build.py`，“图片准备中”占位即会被替换。封面到位后，运行 `python3 build/make_og.py` 重新生成分享预览图。
- 本系列仅在正文配图中允许动漫风、半写实风和写实风（封面为像素画）。写实风是角色的 cosplay，是虚构的成年模特，并非真实人物。

## 构建与检查
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 原理与出处
第1–3部的绘制原理是一般绘画原理，参考了伊达直人『デジタルツールで描く！服のシワと影の描き方』（Mynavi）第1章基础篇整理而成。书中的图画、文字、示意图均未搬运，而是用实验室角色与实验重新构成。AI 原理则基于 DDPM（Ho et al., 2020）、Classifier-Free Guidance（Ho & Salimans, 2022）、SDEdit（Meng et al., 2021）、ControlNet（Zhang et al., 2023）简化而成。完整列表见各页面页脚。

## 版权
文：安相善（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
角色名称、设定与图像未经版权所有者安尚善许可不得使用。角色图：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="ja"></a>

# 構造から先に見るキャラクター描き研究室

> ピクセルキャラを実写まで — 構造 → 光 → しわの順に描く原理を実験で学び、その原理でAIの画像プロンプトを組み立てます。

**サイト:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html

人は絵を一度に描きません。箱と円柱で構造を取り、光を決め、布をのせます。3Dレンダリングも、画像生成AIも同じ順で動きます。この研究室では、この原理で研究室のピクセルキャラ ハル・シア・モアをアニメ風と実写風へ連れて行きます。

## 言語

このシリーズは韓国語の原本と、外国語版6つで見られます。

- 選び方：画面最上部のメニューにある 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスから入ったときはそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 登場人物
| 役割 | キャラクター |
|---|---|
| モデル | 助手ハル（1・4部）、インターン1 シア（2部）、インターン2 モア（3部）、5・6部は三人全員 |
| 画家 | アバボット（結果を先に急ぐ）、ショウジョウバエ研究員（構造から疑う） |
| 評価団 | X1·X2·X3 |
| 解説 | 博士 |

## 構成
| 部 | ページ | 扱う内容 |
|---|---|---|
| 目次 | `index.html` | 読む順序、全体像（前の部の限界 → 次の部の理由）、登場人物 |
| 1部 | `01_structure.html` | 図形への単純化、円柱の輪郭線（sin）、回して見る（3Dマネキン）、遠近の間隔、レイヤーの重ね方 |
| 2部 | `02_light.html` | 明るさ = cos θ、立体感・落ちる影、島の影、影のぼかし・反射光、VFXのレンダ層 |
| 3部 | `03_folds.html` | 引っぱり・集まり・たるみのしわ（布のシミュレーション）、しわの位置、流れと折れ、曲げと余る布（rθ） |
| 4部 | `04_ai_learns.html` | 似た絵をまとめる（K-平均）、潜在空間、拡散モデル、誘導の強さ |
| 5部 | `05_pixel_to_real.html` | キャラクターの固定の文、画風の変え方、元画像の反映強度、ポーズ・線画・深度のガイド、プロンプトの組み立て練習 |
| 6部 | `06_failure_lab.html` | 意図的な失敗8種の診断（症状 → 原因 → 原理 → 直すプロンプト） |
| 7部 | `practice/index.html` | 実戦練習場：撮影スタジオ・衣装室・プロンプト工房・診断デスク |

全ての実験は外部ライブラリなしで動き、絵のファイルがなくてもページは完成した状態です。

## 図
- 本文の絵40枚はGensparkで作ります。依頼文：`docs/image_requests/`（会話 C01〜C11、保存名は `checklist.csv`）。
- 受け取った絵は `assets/img/{名前}.webp` に入れ、`python3 build/build.py` を再実行すると「絵の準備中」の場所が埋まります。表紙が届いたら `python3 build/make_og.py` で共有プレビューを作り直します。
- このシリーズだけ、本文の絵にアニメ風・準実写風・実写風を許可しています（表紙はピクセルアート）。実写風はキャラクターのコスプレをした架空の成人モデルで、実在の人物ではありません。

## ビルドと点検
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 原理と出典
1〜3部の描画原理は一般的な描画の原理で、伊達直人『デジタルツールで描く！服のシワと影の描き方』（マイナビ）第1章 基本編を参考に整理しました。本の絵・文・図は写さず、研究室のキャラクターと実験で新しく組み立てました。AIの原理は DDPM（Ho et al., 2020）、Classifier-Free Guidance（Ho & Salimans, 2022）、SDEdit（Meng et al., 2021）、ControlNet（Zhang et al., 2023）をもとにやさしく解説しました。全一覧は各ページのフッターにあります。

## 著作権
文 · 安相善（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
キャラクターの名前・設定・絵は、著作権者 安相善の許可なく使用できません。キャラクター画像：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="uz"></a>

# Tuzilma avval koʻriladigan personaj chizish laboratoriyasi

> Piksel personajni fotorealistikgacha — tuzilma → yorugʻlik → burma tartibida chizish tamoyilini tajribada oʻrganasiz va shu tamoyil bilan AI rasm promptini yigʻasiz.

**Sayt:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html

Odam rasmni bir zumda chizmaydi. Quti va silindr bilan tuzilmani quradi, yorugʻlikni belgilaydi, keyin matoni qoʻyadi. 3D render ham, tasvir yaratuvchi AI ham shu tartibda ishlaydi. Bu laboratoriyada shu tamoyil bilan piksel personajlar Haru, Sia va Moa ni anime va fotorealistik uslubga olib boramiz.

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirganda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtadi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Qahramonlar
| Rol | Personaj |
|---|---|
| Modellar | Yordamchi Haru (1 va 4-boʻlim), stajyor 1 Sia (2-boʻlim), stajyor 2 Moa (3-boʻlim), 5 va 6-boʻlimlarda uchalasi |
| Rassomlar | AbaBot (avval natija, shoshilinch), Meva pashshasi tadqiqotchisi (avval tuzilmadan shubhalanadi) |
| Baholovchilar | X1·X2·X3 |
| Izoh | Doktor |

## Tuzilma
| Boʻlim | Sahifa | Mazmuni |
|---|---|---|
| Mundarija | `index.html` | Oʻqish tartibi, katta rasm (oldingi boʻlim cheklovi → keyingi boʻlim sababi), qahramonlar |
| 1-boʻlim | `01_structure.html` | Shaklga soddalashtirish, silindr halqa chiziqlari (sin), aylantirib koʻrish (3D manekin), perspektiv oraliqlari, qatlamlarni yigʻish |
| 2-boʻlim | `02_light.html` | Yorugʻlik = cos θ, hajm va tushuvchi soya, orol soyasi, soya xiraligi va aks etgan yorugʻlik, VFX render qatlami |
| 3-boʻlim | `03_folds.html` | Tortish, yigʻilish, osilish burmalari (mato simulyatsiyasi), burmalar joyi, oqim va burilish, egilish va qolgan mato (rθ) |
| 4-boʻlim | `04_ai_learns.html` | Oʻxshash rasmlarni guruhlash (K-means), yashirin fazo, diffuziya modellari, yoʻriqlash kuchi |
| 5-boʻlim | `05_pixel_to_real.html` | Personajning doimiy jumlasi, uslubni oʻzgartirish, asl rasmga bogʻliqlik kuchi, poza, chiziq va chuqurlik yoʻriqlari, prompt yigʻish mashqi |
| 6-boʻlim | `06_failure_lab.html` | Ataylab 8 xato tashxisi (belgi → sabab → tamoyil → tuzatuvchi prompt) |
| 7-boʻlim | `practice/index.html` | Amaliy maydon: foto studiya, kiyim xonasi, prompt ustaxonasi, tashxis stoli |

Barcha tajribalar tashqi kutubxonasiz ishlaydi va rasm fayllari boʻlmasa ham sahifa toʻliq holatda.

## Rasm
- Matndagi 40 ta rasm Genspark orqali yaratiladi. Soʻrov matni: `docs/image_requests/` (C01–C11 suhbatlari, saqlash nomi `checklist.csv`).
- Olingan rasmlarni `assets/img/{nom}.webp` ga joylang va `python3 build/build.py` ni qayta ishga tushiring — «rasm tayyorlanmoqda» oʻrinlari toʻladi. Muqova kelsa, ulashish uchun oldindan koʻrish rasmini `python3 build/make_og.py` bilan qayta yarating.
- Bu seriyada matn rasmlarida anime, yarim-fotorealistik va fotorealistik uslublarga ruxsat berilgan (muqova piksel-art). Fotorealistik uslub — personajni kosplay qilgan xayoliy katta yoshli model, real odam emas.

## Yigʻish va tekshirish
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Tamoyil va manba
1–3-boʻlimdagi chizish tamoyillari umumiy chizish tamoyillari boʻlib, Date Naoto «デジタルツールで描く！服のシワと影の描き方» (Mynavi) kitobining 1-bob asosiy qismi asosida tartibga solingan. Kitobning rasmlari, matni va chizmalari koʻchirilmagan; laboratoriya personajlari va tajribalari bilan qayta tuzilgan. AI tamoyillari DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021), ControlNet (Zhang et al., 2023) asosida soddalashtirilgan. Toʻliq roʻyxat har bir sahifa pastki qismida.

## Mualliflik huquqi
Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Personaj nomlari, sozlamalari va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas. Personaj rasmlari: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="ru"></a>

# Лаборатория рисования персонажа с опорой на структуру

> От пиксельного персонажа до реализма — принцип «структура → свет → складки» проверяем на опытах и собираем из него промпты для ИИ-рисунков.

**Сайт:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html

Человека не рисуют за один раз. Сначала задают структуру коробками и цилиндрами, затем выбирают свет, потом накладывают ткань. 3D-рендеринг и генеративные модели изображений движутся в том же порядке. В этой лаборатории по такому принципу мы переносим пиксельных персонажей лаборатории — Хару, Сию и Моа — в аниме- и реалистичный стиль.

## Язык

Эту серию можно читать на корейском (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐, либо в правом нижнем углу нажмите баннер 🌐. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы переходите на его версию. Если вы открыли адрес перевода, он открывается сразу.
- Добавьте к адресу `?lang=en` (или другой код), чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Персонажи
| Роль | Персонаж |
|---|---|
| Модель | Ассистент Хару (части 1 и 4), стажёр Сия (часть 2), стажёр Моа (часть 3), в частях 5 и 6 — все три |
| Художники | АбаБот (сразу результат), Исследователь-дрозофила (сомневается в структуре) |
| Жюри | X1·X2·X3 |
| Комментарии | Доктор |

## Состав
| Часть | Страница | Что здесь |
|---|---|---|
| Оглавление | `index.html` | Порядок чтения, общая картина (ограничения предыдущей части → причина следующей), персонажи |
| Часть 1 | `01_structure.html` | Упрощение до фигур, линии колец цилиндра (sin), поворот (3D-манекен), интервалы перспективы, наслоение |
| Часть 2 | `02_light.html` | Яркость = cos θ, объёмная и падающая тень, островная тень, размытие тени и отражённый свет, слои VFX-рендера |
| Часть 3 | `03_folds.html` | Складки натяжения, сборки, провисания (симуляция ткани), места появления складок, направление и изломы, изгиб и остаточная ткань (rθ) |
| Часть 4 | `04_ai_learns.html` | Группировка похожих картинок (K-means), латентное пространство, диффузионные модели, сила управления |
| Часть 5 | `05_pixel_to_real.html` | Фиксированные фразы персонажа, смена стиля, сила опоры на оригинал, направляющие по позе, линиям и глубине, практика сборки промпта |
| Часть 6 | `06_failure_lab.html` | Диагностика 8 намеренных ошибок (симптом → причина → принцип → промпт для исправления) |
| Часть 7 | `practice/index.html` | Практическая зона: фотостудия, гардеробная, мастерская промптов, диагностический стол |

Все опыты работают без внешних библиотек, а страница полностью готова даже без картинок.

## Рисунок
- Картинки в тексте (40 штук) создаются в Genspark. Запросы: `docs/image_requests/` (диалоги C01–C11, имя для сохранения — `checklist.csv`).
- Полученные картинки сохраняйте как `assets/img/{имя}.webp`, затем запустите `python3 build/build.py` — заглушки «рисунок готовится» заменятся. Когда придёт обложка, пересоберите предпросмотр командой `python3 build/make_og.py`.
- Только в этой серии в картинках в тексте допускаются аниме-, полуреалистичный и реалистичный стили (обложка — пиксель-арт). Реалистичный стиль — это косплей персонажей взрослыми моделями-вымыслом, а не реальные люди.

## Сборка и проверка
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Принципы и источники
Принципы рисунка частей 1–3 — общие принципы рисунка, изложенные с опорой на главу 1 книги Наото Дате «デジタルツールで描く！服のシワと影の描き方» (Mynavi). Рисунки, тексты и схемы из книги не переносились; всё построено заново на персонажах и опытах лаборатории. Принципы ИИ изложены просто с опорой на DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021) и ControlNet (Zhang et al., 2023). Полный список — внизу каждой страницы.

## Авторские права
Текст · Ан Сансон (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Имена, описания и рисунки персонажей нельзя использовать без разрешения правообладателя Ан Сансона. Картинки персонажей: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="vi"></a>

# Xưởng vẽ nhân vật từ cấu trúc

> Từ nhân vật pixel đến ảnh thật — học nguyên lý vẽ theo trình tự cấu trúc → ánh sáng → nếp vải qua thí nghiệm, rồi ghép prompt vẽ AI bằng nguyên lý đó.

**Trang web:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html

Con người không vẽ một lần. Họ dựng cấu trúc bằng hộp và trụ tròn, định ánh sáng, rồi phủ vải. Kết xuất 3D và AI vẽ tranh cũng chạy theo cùng thứ tự. Xưởng này đưa nhân vật pixel Haru, Sia và Moa sang phong cách anime và ảnh thật bằng chính nguyên lý ấy.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: dùng ô 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ, trang sẽ chuyển sang bản ngôn ngữ đó. Nếu mở bằng địa chỉ bản dịch thì giữ nguyên.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật
| Vai trò | Nhân vật |
|---|---|
| Người mẫu | Trợ lý Haru (Phần 1·4), thực tập 1 Sia (Phần 2), thực tập 2 Moa (Phần 3), Phần 5·6 là cả ba |
| Họa sĩ | AbaBot (vẽ kết quả ngay một cách vội vàng), Nhà nghiên cứu Ruồi giấm (nghi ngờ cấu trúc trước) |
| Đánh giá viên | X1·X2·X3 |
| Giải thích | Tiến sĩ |

## Cấu trúc
| Phần | Trang | Nội dung |
|---|---|---|
| Mục lục | `index.html` | Thứ tự đọc, bức tranh lớn (giới hạn của phần trước → lý do phần sau), nhân vật |
| Phần 1 | `01_structure.html` | Đơn giản hóa thành khối hình, đường viền trụ (sin), xoay thử (ma-nơ-canh 3D), khoảng cách phối cảnh, xếp lớp |
| Phần 2 | `02_light.html` | Độ sáng = cos θ, nổi khối·bóng đổ, bóng đảo, làm mờ bóng·phản xạ, các lớp kết xuất VFX |
| Phần 3 | `03_folds.html` | Nếp kéo·tụ·chảy xệ (mô phỏng vải), vị trí nếp, dòng và chỗ gấp, uốn và vải thừa (rθ) |
| Phần 4 | `04_ai_learns.html` | Gom ảnh giống nhau (K-means), không gian tiềm ẩn, mô hình khuếch tán, cường độ hướng dẫn |
| Phần 5 | `05_pixel_to_real.html` | Câu cố định nhân vật, đổi phong cách, cường độ giữ ảnh gốc, hướng dẫn tư thế·nét·độ sâu, thực hành ghép prompt |
| Phần 6 | `06_failure_lab.html` | Chẩn đoán 8 lỗi cố ý (triệu chứng → nguyên nhân → nguyên lý → prompt sửa) |
| Phần 7 | `practice/index.html` | Sân luyện thực hành: studio chụp·phòng may·xưởng prompt·bàn chẩn đoán |

Mọi thí nghiệm chạy không cần thư viện ngoài, và trang vẫn hoàn chỉnh dù không có tệp ảnh.

## Hình
- 40 ảnh trong bài được tạo bằng Genspark. Yêu cầu: `docs/image_requests/` (hội thoại C01~C11, tên lưu trong `checklist.csv`).
- Đặt ảnh nhận được vào `assets/img/{tên}.webp` rồi chạy lại `python3 build/build.py` để thay các chỗ "Đang chuẩn bị ảnh". Khi có ảnh bìa, chạy `python3 build/make_og.py` để làm lại ảnh xem trước khi chia sẻ.
- Riêng loạt này cho phép ảnh minh họa phong cách anime, bán thực và ảnh thật (ảnh bìa là pixel art). Phong cách ảnh thật là người mẫu trưởng thành hóa trang nhân vật, không phải người thật có thật.

## Build và kiểm tra
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Nguyên lý và nguồn
Nguyên lý vẽ Phần 1–3 là nguyên lý vẽ chung, tóm tắt dựa trên Chương 1 của Date Naoto 『デジタルツールで描く！服のシワと影の描き方』(Mynavi). Không sao chép hình, câu hay sơ đồ của sách; đã dựng lại bằng nhân vật và thí nghiệm của xưởng. Nguyên lý AI được diễn giải đơn giản từ DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021) và ControlNet (Zhang et al., 2023). Danh sách đầy đủ ở chân trang mỗi bài.

## Bản quyền
Tác giả · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Tên, thiết lập và hình ảnh nhân vật không được sử dụng khi chưa có sự cho phép của tác giả Ahn Sangsun. Tranh nhân vật: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Tuzilma avval koʻriladigan personaj chizish laboratoriyasi

> Piksel personajni fotorealistikgacha — tuzilma → yorugʻlik → burma tartibida chizish tamoyilini tajribada oʻrganasiz va shu tamoyil bilan AI rasm promptini yigʻasiz.

**Sayt:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html

Odam rasmni bir zumda chizmaydi. Quti va silindr bilan tuzilmani quradi, yorugʻlikni belgilaydi, keyin matoni qoʻyadi. 3D render ham, tasvir yaratuvchi AI ham shu tartibda ishlaydi. Bu laboratoriyada shu tamoyil bilan piksel personajlar Haru, Sia va Moa ni anime va fotorealistik uslubga olib boramiz.

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirganda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtadi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Qahramonlar
| Rol | Personaj |
|---|---|
| Modellar | Yordamchi Haru (1 va 4-boʻlim), stajyor 1 Sia (2-boʻlim), stajyor 2 Moa (3-boʻlim), 5 va 6-boʻlimlarda uchalasi |
| Rassomlar | AbaBot (avval natija, shoshilinch), Meva pashshasi tadqiqotchisi (avval tuzilmadan shubhalanadi) |
| Baholovchilar | X1·X2·X3 |
| Izoh | Doktor |

## Tuzilma
| Boʻlim | Sahifa | Mazmuni |
|---|---|---|
| Mundarija | `index.html` | Oʻqish tartibi, katta rasm (oldingi boʻlim cheklovi → keyingi boʻlim sababi), qahramonlar |
| 1-boʻlim | `01_structure.html` | Shaklga soddalashtirish, silindr halqa chiziqlari (sin), aylantirib koʻrish (3D manekin), perspektiv oraliqlari, qatlamlarni yigʻish |
| 2-boʻlim | `02_light.html` | Yorugʻlik = cos θ, hajm va tushuvchi soya, orol soyasi, soya xiraligi va aks etgan yorugʻlik, VFX render qatlami |
| 3-boʻlim | `03_folds.html` | Tortish, yigʻilish, osilish burmalari (mato simulyatsiyasi), burmalar joyi, oqim va burilish, egilish va qolgan mato (rθ) |
| 4-boʻlim | `04_ai_learns.html` | Oʻxshash rasmlarni guruhlash (K-means), yashirin fazo, diffuziya modellari, yoʻriqlash kuchi |
| 5-boʻlim | `05_pixel_to_real.html` | Personajning doimiy jumlasi, uslubni oʻzgartirish, asl rasmga bogʻliqlik kuchi, poza, chiziq va chuqurlik yoʻriqlari, prompt yigʻish mashqi |
| 6-boʻlim | `06_failure_lab.html` | Ataylab 8 xato tashxisi (belgi → sabab → tamoyil → tuzatuvchi prompt) |
| 7-boʻlim | `practice/index.html` | Amaliy maydon: foto studiya, kiyim xonasi, prompt ustaxonasi, tashxis stoli |

Barcha tajribalar tashqi kutubxonasiz ishlaydi va rasm fayllari boʻlmasa ham sahifa toʻliq holatda.

## Rasm
- Matndagi 40 ta rasm Genspark orqali yaratiladi. Soʻrov matni: `docs/image_requests/` (C01–C11 suhbatlari, saqlash nomi `checklist.csv`).
- Olingan rasmlarni `assets/img/{nom}.webp` ga joylang va `python3 build/build.py` ni qayta ishga tushiring — «rasm tayyorlanmoqda» oʻrinlari toʻladi. Muqova kelsa, ulashish uchun oldindan koʻrish rasmini `python3 build/make_og.py` bilan qayta yarating.
- Bu seriyada matn rasmlarida anime, yarim-fotorealistik va fotorealistik uslublarga ruxsat berilgan (muqova piksel-art). Fotorealistik uslub — personajni kosplay qilgan xayoliy katta yoshli model, real odam emas.

## Yigʻish va tekshirish
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Tamoyil va manba
1–3-boʻlimdagi chizish tamoyillari umumiy chizish tamoyillari boʻlib, Date Naoto «デジタルツールで描く！服のシワと影の描き方» (Mynavi) kitobining 1-bob asosiy qismi asosida tartibga solingan. Kitobning rasmlari, matni va chizmalari koʻchirilmagan; laboratoriya personajlari va tajribalari bilan qayta tuzilgan. AI tamoyillari DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021), ControlNet (Zhang et al., 2023) asosida soddalashtirilgan. Toʻliq roʻyxat har bir sahifa pastki qismida.

## Mualliflik huquqi
Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Personaj nomlari, sozlamalari va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas. Personaj rasmlari: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="en"></a>

# Character drawing lab that looks at structure first

> From pixel characters to realistic — learn through experiments the principles of drawing in order: structure → light → folds, and assemble AI image prompts from them.

**Site:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html

People don't draw in one go. They set up structure with boxes and cylinders, decide the light, then drape the cloth. 3D rendering and image-generating AI both move in the same order. In this lab, we take the lab's pixel characters Haru, Sia, and Moa into anime and realistic styles using these principles.

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. Opening a translated address opens it as-is.
- Add `?lang=en` (or similar) to the end of the address to open that language directly.
- Language edition files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cast
| Role | Character |
|---|---|
| Model | Assistant Haru (Parts 1 and 4), intern 1 Sia (Part 2), intern 2 Moa (Part 3); all three in Parts 5 and 6 |
| Painter | AbaBot (rushes to results), Fruit Fly Researcher (suspects structure first) |
| Evaluators | X1·X2·X3 |
| Commentary | Doctor |

## Structure
| Part | Page | What it covers |
|---|---|---|
| Contents | `index.html` | Reading order, big picture (limits of the previous part → why the next part), cast |
| Part 1 | `01_structure.html` | Simplifying to shapes, cylinder contour lines (sin), turning (3D mannequin), perspective spacing, layer stacking |
| Part 2 | `02_light.html` | Brightness = cos θ, volumetric and falling shadows, island shadows, shadow blur and reflected light, VFX render layers |
| Part 3 | `03_folds.html` | Pulling, gathering, and sagging folds (cloth simulation), where folds form, flow and bends, bending and leftover cloth (rθ) |
| Part 4 | `04_ai_learns.html` | Grouping similar images (K-means), latent space, diffusion models, guidance strength |
| Part 5 | `05_pixel_to_real.html` | Fixed character sentences, style change, original-reference strength, pose/line/depth guides, prompt assembly practice |
| Part 6 | `06_failure_lab.html` | Diagnosis of 8 deliberate failures (symptom → cause → principle → prompt to fix it) |
| Part 7 | `practice/index.html` | Practice range: photo studio, wardrobe, prompt workshop, diagnosis desk |

Every experiment runs without external libraries, and the page is complete even without image files.

## Figure
- The 40 in-text images are made with Genspark. Request text: `docs/image_requests/` (conversations C01–C11, saved names in `checklist.csv`).
- Place received images at `assets/img/{name}.webp` and re-run `python3 build/build.py` to fill the 'image in preparation' placeholders. When the cover arrives, re-run `python3 build/make_og.py` to rebuild the share preview.
- This series alone allows anime, semi-realistic, and realistic styles in in-text images (the cover is pixel art). Realistic style is a fictional adult model cosplaying the character, not a real person.

## Build and checks
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Principles and sources
The drawing principles in Parts 1–3 are general drawing principles, organized with reference to Naoto Date, 『デジタルツールで描く！服のシワと影の描き方』 (Mynavi), Chapter 1 Basics. The book's images, text, and diagrams are not reused; the lab built new content with its own characters and experiments. The AI principles are simplified from DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021), and ControlNet (Zhang et al., 2023). The full list is in each page's footer.

## Copyright
Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Character names, settings, and art may not be used without permission from the copyright holder, Ahn Sangsun. Character art: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="zh"></a>

# 先看结构的角色绘制实验室

> 从像素角色到真实感 — 通过实验掌握结构 → 光 → 褶皱的绘制原理，并用它组装 AI 绘图提示词。

**网站：** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html

人不会一次画完图画。先用方块和圆柱抓出结构，确定光，再披上布料。3D 渲染和图像生成 AI 也按同样的顺序运作。本实验室用这个原理，把实验室的像素角色 Haru、Sia、Moa 带到动漫风和真实风。

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅来选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是受支持的语言，会自动切换到对应语言版本。直接用译文地址打开则保持原样。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 登场人物
| 角色 | 人物 |
|---|---|
| 模特 | 助手 Haru（第1·4部），实习生1 Sia（第2部），实习生2 Moa（第3部），第5·6部三人全部 |
| 画师 | 算盘宝（急于先看结果）、果蝇研究员（先怀疑结构） |
| 评审团 | X1·X2·X3 |
| 讲解 | 博士 |

## 结构
| 部 | 页面 | 内容 |
|---|---|---|
| 目录 | `index.html` | 阅读顺序、整体概览（前一部的局限 → 下一部的原因）、登场人物 |
| 第1部 | `01_structure.html` | 简化为几何形体、圆柱环线（sin）、转动观察（3D 人台）、透视间距、图层叠加 |
| 第2部 | `02_light.html` | 亮度 = cos θ、立体感与投影、孤岛阴影、阴影模糊与反射光、VFX 渲染层 |
| 第3部 | `03_folds.html` | 拉扯·聚拢·下垂褶皱（布料模拟）、褶皱产生位置、走向与折角、弯折与多余布料（rθ） |
| 第4部 | `04_ai_learns.html` | 相似图归类（K-means）、潜空间、扩散模型、引导强度 |
| 第5部 | `05_pixel_to_real.html` | 角色固定句子、画风转换、原图保留强度、姿势·线稿·深度引导图、提示词组装练习 |
| 第6部 | `06_failure_lab.html` | 刻意制造的 8 种失败诊断（症状 → 原因 → 原理 → 修改提示词） |
| 第7部 | `practice/index.html` | 实战练习场：拍摄棚·服装间·提示词工坊·诊断台 |

所有实验都不依赖外部库运行，即使没有图片文件，页面也是完整的。

## 图
- 正文配图 40 张用 Genspark 制作。请求文本：`docs/image_requests/`（对话 C01–C11，保存名见 `checklist.csv`）。
- 收到的图片放入 `assets/img/{名称}.webp` 后，重新运行 `python3 build/build.py`，“图片准备中”占位即会被替换。封面到位后，运行 `python3 build/make_og.py` 重新生成分享预览图。
- 本系列仅在正文配图中允许动漫风、半写实风和写实风（封面为像素画）。写实风是角色的 cosplay，是虚构的成年模特，并非真实人物。

## 构建与检查
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 原理与出处
第1–3部的绘制原理是一般绘画原理，参考了伊达直人『デジタルツールで描く！服のシワと影の描き方』（Mynavi）第1章基础篇整理而成。书中的图画、文字、示意图均未搬运，而是用实验室角色与实验重新构成。AI 原理则基于 DDPM（Ho et al., 2020）、Classifier-Free Guidance（Ho & Salimans, 2022）、SDEdit（Meng et al., 2021）、ControlNet（Zhang et al., 2023）简化而成。完整列表见各页面页脚。

## 版权
文：安相善（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
角色名称、设定与图像未经版权所有者安尚善许可不得使用。角色图：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="ja"></a>

# 構造から先に見るキャラクター描き研究室

> ピクセルキャラを実写まで — 構造 → 光 → しわの順に描く原理を実験で学び、その原理でAIの画像プロンプトを組み立てます。

**サイト:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html

人は絵を一度に描きません。箱と円柱で構造を取り、光を決め、布をのせます。3Dレンダリングも、画像生成AIも同じ順で動きます。この研究室では、この原理で研究室のピクセルキャラ ハル・シア・モアをアニメ風と実写風へ連れて行きます。

## 言語

このシリーズは韓国語の原本と、外国語版6つで見られます。

- 選び方：画面最上部のメニューにある 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスから入ったときはそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 登場人物
| 役割 | キャラクター |
|---|---|
| モデル | 助手ハル（1・4部）、インターン1 シア（2部）、インターン2 モア（3部）、5・6部は三人全員 |
| 画家 | アバボット（結果を先に急ぐ）、ショウジョウバエ研究員（構造から疑う） |
| 評価団 | X1·X2·X3 |
| 解説 | 博士 |

## 構成
| 部 | ページ | 扱う内容 |
|---|---|---|
| 目次 | `index.html` | 読む順序、全体像（前の部の限界 → 次の部の理由）、登場人物 |
| 1部 | `01_structure.html` | 図形への単純化、円柱の輪郭線（sin）、回して見る（3Dマネキン）、遠近の間隔、レイヤーの重ね方 |
| 2部 | `02_light.html` | 明るさ = cos θ、立体感・落ちる影、島の影、影のぼかし・反射光、VFXのレンダ層 |
| 3部 | `03_folds.html` | 引っぱり・集まり・たるみのしわ（布のシミュレーション）、しわの位置、流れと折れ、曲げと余る布（rθ） |
| 4部 | `04_ai_learns.html` | 似た絵をまとめる（K-平均）、潜在空間、拡散モデル、誘導の強さ |
| 5部 | `05_pixel_to_real.html` | キャラクターの固定の文、画風の変え方、元画像の反映強度、ポーズ・線画・深度のガイド、プロンプトの組み立て練習 |
| 6部 | `06_failure_lab.html` | 意図的な失敗8種の診断（症状 → 原因 → 原理 → 直すプロンプト） |
| 7部 | `practice/index.html` | 実戦練習場：撮影スタジオ・衣装室・プロンプト工房・診断デスク |

全ての実験は外部ライブラリなしで動き、絵のファイルがなくてもページは完成した状態です。

## 図
- 本文の絵40枚はGensparkで作ります。依頼文：`docs/image_requests/`（会話 C01〜C11、保存名は `checklist.csv`）。
- 受け取った絵は `assets/img/{名前}.webp` に入れ、`python3 build/build.py` を再実行すると「絵の準備中」の場所が埋まります。表紙が届いたら `python3 build/make_og.py` で共有プレビューを作り直します。
- このシリーズだけ、本文の絵にアニメ風・準実写風・実写風を許可しています（表紙はピクセルアート）。実写風はキャラクターのコスプレをした架空の成人モデルで、実在の人物ではありません。

## ビルドと点検
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 原理と出典
1〜3部の描画原理は一般的な描画の原理で、伊達直人『デジタルツールで描く！服のシワと影の描き方』（マイナビ）第1章 基本編を参考に整理しました。本の絵・文・図は写さず、研究室のキャラクターと実験で新しく組み立てました。AIの原理は DDPM（Ho et al., 2020）、Classifier-Free Guidance（Ho & Salimans, 2022）、SDEdit（Meng et al., 2021）、ControlNet（Zhang et al., 2023）をもとにやさしく解説しました。全一覧は各ページのフッターにあります。

## 著作権
文 · 安相善（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
キャラクターの名前・設定・絵は、著作権者 安相善の許可なく使用できません。キャラクター画像：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="uz"></a>

# Tuzilma avval koʻriladigan personaj chizish laboratoriyasi

> Piksel personajni fotorealistikgacha — tuzilma → yorugʻlik → burma tartibida chizish tamoyilini tajribada oʻrganasiz va shu tamoyil bilan AI rasm promptini yigʻasiz.

**Sayt:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html

Odam rasmni bir zumda chizmaydi. Quti va silindr bilan tuzilmani quradi, yorugʻlikni belgilaydi, keyin matoni qoʻyadi. 3D render ham, tasvir yaratuvchi AI ham shu tartibda ishlaydi. Bu laboratoriyada shu tamoyil bilan piksel personajlar Haru, Sia va Moa ni anime va fotorealistik uslubga olib boramiz.

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirganda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtadi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Qahramonlar
| Rol | Personaj |
|---|---|
| Modellar | Yordamchi Haru (1 va 4-boʻlim), stajyor 1 Sia (2-boʻlim), stajyor 2 Moa (3-boʻlim), 5 va 6-boʻlimlarda uchalasi |
| Rassomlar | AbaBot (avval natija, shoshilinch), Meva pashshasi tadqiqotchisi (avval tuzilmadan shubhalanadi) |
| Baholovchilar | X1·X2·X3 |
| Izoh | Doktor |

## Tuzilma
| Boʻlim | Sahifa | Mazmuni |
|---|---|---|
| Mundarija | `index.html` | Oʻqish tartibi, katta rasm (oldingi boʻlim cheklovi → keyingi boʻlim sababi), qahramonlar |
| 1-boʻlim | `01_structure.html` | Shaklga soddalashtirish, silindr halqa chiziqlari (sin), aylantirib koʻrish (3D manekin), perspektiv oraliqlari, qatlamlarni yigʻish |
| 2-boʻlim | `02_light.html` | Yorugʻlik = cos θ, hajm va tushuvchi soya, orol soyasi, soya xiraligi va aks etgan yorugʻlik, VFX render qatlami |
| 3-boʻlim | `03_folds.html` | Tortish, yigʻilish, osilish burmalari (mato simulyatsiyasi), burmalar joyi, oqim va burilish, egilish va qolgan mato (rθ) |
| 4-boʻlim | `04_ai_learns.html` | Oʻxshash rasmlarni guruhlash (K-means), yashirin fazo, diffuziya modellari, yoʻriqlash kuchi |
| 5-boʻlim | `05_pixel_to_real.html` | Personajning doimiy jumlasi, uslubni oʻzgartirish, asl rasmga bogʻliqlik kuchi, poza, chiziq va chuqurlik yoʻriqlari, prompt yigʻish mashqi |
| 6-boʻlim | `06_failure_lab.html` | Ataylab 8 xato tashxisi (belgi → sabab → tamoyil → tuzatuvchi prompt) |
| 7-boʻlim | `practice/index.html` | Amaliy maydon: foto studiya, kiyim xonasi, prompt ustaxonasi, tashxis stoli |

Barcha tajribalar tashqi kutubxonasiz ishlaydi va rasm fayllari boʻlmasa ham sahifa toʻliq holatda.

## Rasm
- Matndagi 40 ta rasm Genspark orqali yaratiladi. Soʻrov matni: `docs/image_requests/` (C01–C11 suhbatlari, saqlash nomi `checklist.csv`).
- Olingan rasmlarni `assets/img/{nom}.webp` ga joylang va `python3 build/build.py` ni qayta ishga tushiring — «rasm tayyorlanmoqda» oʻrinlari toʻladi. Muqova kelsa, ulashish uchun oldindan koʻrish rasmini `python3 build/make_og.py` bilan qayta yarating.
- Bu seriyada matn rasmlarida anime, yarim-fotorealistik va fotorealistik uslublarga ruxsat berilgan (muqova piksel-art). Fotorealistik uslub — personajni kosplay qilgan xayoliy katta yoshli model, real odam emas.

## Yigʻish va tekshirish
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Tamoyil va manba
1–3-boʻlimdagi chizish tamoyillari umumiy chizish tamoyillari boʻlib, Date Naoto «デジタルツールで描く！服のシワと影の描き方» (Mynavi) kitobining 1-bob asosiy qismi asosida tartibga solingan. Kitobning rasmlari, matni va chizmalari koʻchirilmagan; laboratoriya personajlari va tajribalari bilan qayta tuzilgan. AI tamoyillari DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021), ControlNet (Zhang et al., 2023) asosida soddalashtirilgan. Toʻliq roʻyxat har bir sahifa pastki qismida.

## Mualliflik huquqi
Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Personaj nomlari, sozlamalari va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas. Personaj rasmlari: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="ru"></a>

# Лаборатория рисования персонажа с опорой на структуру

> От пиксельного персонажа до реализма — принцип «структура → свет → складки» проверяем на опытах и собираем из него промпты для ИИ-рисунков.

**Сайт:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html

Человека не рисуют за один раз. Сначала задают структуру коробками и цилиндрами, затем выбирают свет, потом накладывают ткань. 3D-рендеринг и генеративные модели изображений движутся в том же порядке. В этой лаборатории по такому принципу мы переносим пиксельных персонажей лаборатории — Хару, Сию и Моа — в аниме- и реалистичный стиль.

## Язык

Эту серию можно читать на корейском (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐, либо в правом нижнем углу нажмите баннер 🌐. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы переходите на его версию. Если вы открыли адрес перевода, он открывается сразу.
- Добавьте к адресу `?lang=en` (или другой код), чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Персонажи
| Роль | Персонаж |
|---|---|
| Модель | Ассистент Хару (части 1 и 4), стажёр Сия (часть 2), стажёр Моа (часть 3), в частях 5 и 6 — все три |
| Художники | АбаБот (сразу результат), Исследователь-дрозофила (сомневается в структуре) |
| Жюри | X1·X2·X3 |
| Комментарии | Доктор |

## Состав
| Часть | Страница | Что здесь |
|---|---|---|
| Оглавление | `index.html` | Порядок чтения, общая картина (ограничения предыдущей части → причина следующей), персонажи |
| Часть 1 | `01_structure.html` | Упрощение до фигур, линии колец цилиндра (sin), поворот (3D-манекен), интервалы перспективы, наслоение |
| Часть 2 | `02_light.html` | Яркость = cos θ, объёмная и падающая тень, островная тень, размытие тени и отражённый свет, слои VFX-рендера |
| Часть 3 | `03_folds.html` | Складки натяжения, сборки, провисания (симуляция ткани), места появления складок, направление и изломы, изгиб и остаточная ткань (rθ) |
| Часть 4 | `04_ai_learns.html` | Группировка похожих картинок (K-means), латентное пространство, диффузионные модели, сила управления |
| Часть 5 | `05_pixel_to_real.html` | Фиксированные фразы персонажа, смена стиля, сила опоры на оригинал, направляющие по позе, линиям и глубине, практика сборки промпта |
| Часть 6 | `06_failure_lab.html` | Диагностика 8 намеренных ошибок (симптом → причина → принцип → промпт для исправления) |
| Часть 7 | `practice/index.html` | Практическая зона: фотостудия, гардеробная, мастерская промптов, диагностический стол |

Все опыты работают без внешних библиотек, а страница полностью готова даже без картинок.

## Рисунок
- Картинки в тексте (40 штук) создаются в Genspark. Запросы: `docs/image_requests/` (диалоги C01–C11, имя для сохранения — `checklist.csv`).
- Полученные картинки сохраняйте как `assets/img/{имя}.webp`, затем запустите `python3 build/build.py` — заглушки «рисунок готовится» заменятся. Когда придёт обложка, пересоберите предпросмотр командой `python3 build/make_og.py`.
- Только в этой серии в картинках в тексте допускаются аниме-, полуреалистичный и реалистичный стили (обложка — пиксель-арт). Реалистичный стиль — это косплей персонажей взрослыми моделями-вымыслом, а не реальные люди.

## Сборка и проверка
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Принципы и источники
Принципы рисунка частей 1–3 — общие принципы рисунка, изложенные с опорой на главу 1 книги Наото Дате «デジタルツールで描く！服のシワと影の描き方» (Mynavi). Рисунки, тексты и схемы из книги не переносились; всё построено заново на персонажах и опытах лаборатории. Принципы ИИ изложены просто с опорой на DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021) и ControlNet (Zhang et al., 2023). Полный список — внизу каждой страницы.

## Авторские права
Текст · Ан Сансон (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Имена, описания и рисунки персонажей нельзя использовать без разрешения правообладателя Ан Сансона. Картинки персонажей: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="vi"></a>

# Xưởng vẽ nhân vật từ cấu trúc

> Từ nhân vật pixel đến ảnh thật — học nguyên lý vẽ theo trình tự cấu trúc → ánh sáng → nếp vải qua thí nghiệm, rồi ghép prompt vẽ AI bằng nguyên lý đó.

**Trang web:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html

Con người không vẽ một lần. Họ dựng cấu trúc bằng hộp và trụ tròn, định ánh sáng, rồi phủ vải. Kết xuất 3D và AI vẽ tranh cũng chạy theo cùng thứ tự. Xưởng này đưa nhân vật pixel Haru, Sia và Moa sang phong cách anime và ảnh thật bằng chính nguyên lý ấy.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: dùng ô 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ, trang sẽ chuyển sang bản ngôn ngữ đó. Nếu mở bằng địa chỉ bản dịch thì giữ nguyên.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật
| Vai trò | Nhân vật |
|---|---|
| Người mẫu | Trợ lý Haru (Phần 1·4), thực tập 1 Sia (Phần 2), thực tập 2 Moa (Phần 3), Phần 5·6 là cả ba |
| Họa sĩ | AbaBot (vẽ kết quả ngay một cách vội vàng), Nhà nghiên cứu Ruồi giấm (nghi ngờ cấu trúc trước) |
| Đánh giá viên | X1·X2·X3 |
| Giải thích | Tiến sĩ |

## Cấu trúc
| Phần | Trang | Nội dung |
|---|---|---|
| Mục lục | `index.html` | Thứ tự đọc, bức tranh lớn (giới hạn của phần trước → lý do phần sau), nhân vật |
| Phần 1 | `01_structure.html` | Đơn giản hóa thành khối hình, đường viền trụ (sin), xoay thử (ma-nơ-canh 3D), khoảng cách phối cảnh, xếp lớp |
| Phần 2 | `02_light.html` | Độ sáng = cos θ, nổi khối·bóng đổ, bóng đảo, làm mờ bóng·phản xạ, các lớp kết xuất VFX |
| Phần 3 | `03_folds.html` | Nếp kéo·tụ·chảy xệ (mô phỏng vải), vị trí nếp, dòng và chỗ gấp, uốn và vải thừa (rθ) |
| Phần 4 | `04_ai_learns.html` | Gom ảnh giống nhau (K-means), không gian tiềm ẩn, mô hình khuếch tán, cường độ hướng dẫn |
| Phần 5 | `05_pixel_to_real.html` | Câu cố định nhân vật, đổi phong cách, cường độ giữ ảnh gốc, hướng dẫn tư thế·nét·độ sâu, thực hành ghép prompt |
| Phần 6 | `06_failure_lab.html` | Chẩn đoán 8 lỗi cố ý (triệu chứng → nguyên nhân → nguyên lý → prompt sửa) |
| Phần 7 | `practice/index.html` | Sân luyện thực hành: studio chụp·phòng may·xưởng prompt·bàn chẩn đoán |

Mọi thí nghiệm chạy không cần thư viện ngoài, và trang vẫn hoàn chỉnh dù không có tệp ảnh.

## Hình
- 40 ảnh trong bài được tạo bằng Genspark. Yêu cầu: `docs/image_requests/` (hội thoại C01~C11, tên lưu trong `checklist.csv`).
- Đặt ảnh nhận được vào `assets/img/{tên}.webp` rồi chạy lại `python3 build/build.py` để thay các chỗ "Đang chuẩn bị ảnh". Khi có ảnh bìa, chạy `python3 build/make_og.py` để làm lại ảnh xem trước khi chia sẻ.
- Riêng loạt này cho phép ảnh minh họa phong cách anime, bán thực và ảnh thật (ảnh bìa là pixel art). Phong cách ảnh thật là người mẫu trưởng thành hóa trang nhân vật, không phải người thật có thật.

## Build và kiểm tra
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Nguyên lý và nguồn
Nguyên lý vẽ Phần 1–3 là nguyên lý vẽ chung, tóm tắt dựa trên Chương 1 của Date Naoto 『デジタルツールで描く！服のシワと影の描き方』(Mynavi). Không sao chép hình, câu hay sơ đồ của sách; đã dựng lại bằng nhân vật và thí nghiệm của xưởng. Nguyên lý AI được diễn giải đơn giản từ DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021) và ControlNet (Zhang et al., 2023). Danh sách đầy đủ ở chân trang mỗi bài.

## Bản quyền
Tác giả · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Tên, thiết lập và hình ảnh nhân vật không được sử dụng khi chưa có sự cho phép của tác giả Ahn Sangsun. Tranh nhân vật: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Лаборатория рисования персонажа с опорой на структуру

> От пиксельного персонажа до реализма — принцип «структура → свет → складки» проверяем на опытах и собираем из него промпты для ИИ-рисунков.

**Сайт:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html

Человека не рисуют за один раз. Сначала задают структуру коробками и цилиндрами, затем выбирают свет, потом накладывают ткань. 3D-рендеринг и генеративные модели изображений движутся в том же порядке. В этой лаборатории по такому принципу мы переносим пиксельных персонажей лаборатории — Хару, Сию и Моа — в аниме- и реалистичный стиль.

## Язык

Эту серию можно читать на корейском (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐, либо в правом нижнем углу нажмите баннер 🌐. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы переходите на его версию. Если вы открыли адрес перевода, он открывается сразу.
- Добавьте к адресу `?lang=en` (или другой код), чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Персонажи
| Роль | Персонаж |
|---|---|
| Модель | Ассистент Хару (части 1 и 4), стажёр Сия (часть 2), стажёр Моа (часть 3), в частях 5 и 6 — все три |
| Художники | АбаБот (сразу результат), Исследователь-дрозофила (сомневается в структуре) |
| Жюри | X1·X2·X3 |
| Комментарии | Доктор |

## Состав
| Часть | Страница | Что здесь |
|---|---|---|
| Оглавление | `index.html` | Порядок чтения, общая картина (ограничения предыдущей части → причина следующей), персонажи |
| Часть 1 | `01_structure.html` | Упрощение до фигур, линии колец цилиндра (sin), поворот (3D-манекен), интервалы перспективы, наслоение |
| Часть 2 | `02_light.html` | Яркость = cos θ, объёмная и падающая тень, островная тень, размытие тени и отражённый свет, слои VFX-рендера |
| Часть 3 | `03_folds.html` | Складки натяжения, сборки, провисания (симуляция ткани), места появления складок, направление и изломы, изгиб и остаточная ткань (rθ) |
| Часть 4 | `04_ai_learns.html` | Группировка похожих картинок (K-means), латентное пространство, диффузионные модели, сила управления |
| Часть 5 | `05_pixel_to_real.html` | Фиксированные фразы персонажа, смена стиля, сила опоры на оригинал, направляющие по позе, линиям и глубине, практика сборки промпта |
| Часть 6 | `06_failure_lab.html` | Диагностика 8 намеренных ошибок (симптом → причина → принцип → промпт для исправления) |
| Часть 7 | `practice/index.html` | Практическая зона: фотостудия, гардеробная, мастерская промптов, диагностический стол |

Все опыты работают без внешних библиотек, а страница полностью готова даже без картинок.

## Рисунок
- Картинки в тексте (40 штук) создаются в Genspark. Запросы: `docs/image_requests/` (диалоги C01–C11, имя для сохранения — `checklist.csv`).
- Полученные картинки сохраняйте как `assets/img/{имя}.webp`, затем запустите `python3 build/build.py` — заглушки «рисунок готовится» заменятся. Когда придёт обложка, пересоберите предпросмотр командой `python3 build/make_og.py`.
- Только в этой серии в картинках в тексте допускаются аниме-, полуреалистичный и реалистичный стили (обложка — пиксель-арт). Реалистичный стиль — это косплей персонажей взрослыми моделями-вымыслом, а не реальные люди.

## Сборка и проверка
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Принципы и источники
Принципы рисунка частей 1–3 — общие принципы рисунка, изложенные с опорой на главу 1 книги Наото Дате «デジタルツールで描く！服のシワと影の描き方» (Mynavi). Рисунки, тексты и схемы из книги не переносились; всё построено заново на персонажах и опытах лаборатории. Принципы ИИ изложены просто с опорой на DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021) и ControlNet (Zhang et al., 2023). Полный список — внизу каждой страницы.

## Авторские права
Текст · Ан Сансон (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Имена, описания и рисунки персонажей нельзя использовать без разрешения правообладателя Ан Сансона. Картинки персонажей: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="en"></a>

# Character drawing lab that looks at structure first

> From pixel characters to realistic — learn through experiments the principles of drawing in order: structure → light → folds, and assemble AI image prompts from them.

**Site:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html

People don't draw in one go. They set up structure with boxes and cylinders, decide the light, then drape the cloth. 3D rendering and image-generating AI both move in the same order. In this lab, we take the lab's pixel characters Haru, Sia, and Moa into anime and realistic styles using these principles.

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. Opening a translated address opens it as-is.
- Add `?lang=en` (or similar) to the end of the address to open that language directly.
- Language edition files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cast
| Role | Character |
|---|---|
| Model | Assistant Haru (Parts 1 and 4), intern 1 Sia (Part 2), intern 2 Moa (Part 3); all three in Parts 5 and 6 |
| Painter | AbaBot (rushes to results), Fruit Fly Researcher (suspects structure first) |
| Evaluators | X1·X2·X3 |
| Commentary | Doctor |

## Structure
| Part | Page | What it covers |
|---|---|---|
| Contents | `index.html` | Reading order, big picture (limits of the previous part → why the next part), cast |
| Part 1 | `01_structure.html` | Simplifying to shapes, cylinder contour lines (sin), turning (3D mannequin), perspective spacing, layer stacking |
| Part 2 | `02_light.html` | Brightness = cos θ, volumetric and falling shadows, island shadows, shadow blur and reflected light, VFX render layers |
| Part 3 | `03_folds.html` | Pulling, gathering, and sagging folds (cloth simulation), where folds form, flow and bends, bending and leftover cloth (rθ) |
| Part 4 | `04_ai_learns.html` | Grouping similar images (K-means), latent space, diffusion models, guidance strength |
| Part 5 | `05_pixel_to_real.html` | Fixed character sentences, style change, original-reference strength, pose/line/depth guides, prompt assembly practice |
| Part 6 | `06_failure_lab.html` | Diagnosis of 8 deliberate failures (symptom → cause → principle → prompt to fix it) |
| Part 7 | `practice/index.html` | Practice range: photo studio, wardrobe, prompt workshop, diagnosis desk |

Every experiment runs without external libraries, and the page is complete even without image files.

## Figure
- The 40 in-text images are made with Genspark. Request text: `docs/image_requests/` (conversations C01–C11, saved names in `checklist.csv`).
- Place received images at `assets/img/{name}.webp` and re-run `python3 build/build.py` to fill the 'image in preparation' placeholders. When the cover arrives, re-run `python3 build/make_og.py` to rebuild the share preview.
- This series alone allows anime, semi-realistic, and realistic styles in in-text images (the cover is pixel art). Realistic style is a fictional adult model cosplaying the character, not a real person.

## Build and checks
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Principles and sources
The drawing principles in Parts 1–3 are general drawing principles, organized with reference to Naoto Date, 『デジタルツールで描く！服のシワと影の描き方』 (Mynavi), Chapter 1 Basics. The book's images, text, and diagrams are not reused; the lab built new content with its own characters and experiments. The AI principles are simplified from DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021), and ControlNet (Zhang et al., 2023). The full list is in each page's footer.

## Copyright
Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Character names, settings, and art may not be used without permission from the copyright holder, Ahn Sangsun. Character art: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="zh"></a>

# 先看结构的角色绘制实验室

> 从像素角色到真实感 — 通过实验掌握结构 → 光 → 褶皱的绘制原理，并用它组装 AI 绘图提示词。

**网站：** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html

人不会一次画完图画。先用方块和圆柱抓出结构，确定光，再披上布料。3D 渲染和图像生成 AI 也按同样的顺序运作。本实验室用这个原理，把实验室的像素角色 Haru、Sia、Moa 带到动漫风和真实风。

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅来选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是受支持的语言，会自动切换到对应语言版本。直接用译文地址打开则保持原样。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 登场人物
| 角色 | 人物 |
|---|---|
| 模特 | 助手 Haru（第1·4部），实习生1 Sia（第2部），实习生2 Moa（第3部），第5·6部三人全部 |
| 画师 | 算盘宝（急于先看结果）、果蝇研究员（先怀疑结构） |
| 评审团 | X1·X2·X3 |
| 讲解 | 博士 |

## 结构
| 部 | 页面 | 内容 |
|---|---|---|
| 目录 | `index.html` | 阅读顺序、整体概览（前一部的局限 → 下一部的原因）、登场人物 |
| 第1部 | `01_structure.html` | 简化为几何形体、圆柱环线（sin）、转动观察（3D 人台）、透视间距、图层叠加 |
| 第2部 | `02_light.html` | 亮度 = cos θ、立体感与投影、孤岛阴影、阴影模糊与反射光、VFX 渲染层 |
| 第3部 | `03_folds.html` | 拉扯·聚拢·下垂褶皱（布料模拟）、褶皱产生位置、走向与折角、弯折与多余布料（rθ） |
| 第4部 | `04_ai_learns.html` | 相似图归类（K-means）、潜空间、扩散模型、引导强度 |
| 第5部 | `05_pixel_to_real.html` | 角色固定句子、画风转换、原图保留强度、姿势·线稿·深度引导图、提示词组装练习 |
| 第6部 | `06_failure_lab.html` | 刻意制造的 8 种失败诊断（症状 → 原因 → 原理 → 修改提示词） |
| 第7部 | `practice/index.html` | 实战练习场：拍摄棚·服装间·提示词工坊·诊断台 |

所有实验都不依赖外部库运行，即使没有图片文件，页面也是完整的。

## 图
- 正文配图 40 张用 Genspark 制作。请求文本：`docs/image_requests/`（对话 C01–C11，保存名见 `checklist.csv`）。
- 收到的图片放入 `assets/img/{名称}.webp` 后，重新运行 `python3 build/build.py`，“图片准备中”占位即会被替换。封面到位后，运行 `python3 build/make_og.py` 重新生成分享预览图。
- 本系列仅在正文配图中允许动漫风、半写实风和写实风（封面为像素画）。写实风是角色的 cosplay，是虚构的成年模特，并非真实人物。

## 构建与检查
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 原理与出处
第1–3部的绘制原理是一般绘画原理，参考了伊达直人『デジタルツールで描く！服のシワと影の描き方』（Mynavi）第1章基础篇整理而成。书中的图画、文字、示意图均未搬运，而是用实验室角色与实验重新构成。AI 原理则基于 DDPM（Ho et al., 2020）、Classifier-Free Guidance（Ho & Salimans, 2022）、SDEdit（Meng et al., 2021）、ControlNet（Zhang et al., 2023）简化而成。完整列表见各页面页脚。

## 版权
文：安相善（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
角色名称、设定与图像未经版权所有者安尚善许可不得使用。角色图：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="ja"></a>

# 構造から先に見るキャラクター描き研究室

> ピクセルキャラを実写まで — 構造 → 光 → しわの順に描く原理を実験で学び、その原理でAIの画像プロンプトを組み立てます。

**サイト:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html

人は絵を一度に描きません。箱と円柱で構造を取り、光を決め、布をのせます。3Dレンダリングも、画像生成AIも同じ順で動きます。この研究室では、この原理で研究室のピクセルキャラ ハル・シア・モアをアニメ風と実写風へ連れて行きます。

## 言語

このシリーズは韓国語の原本と、外国語版6つで見られます。

- 選び方：画面最上部のメニューにある 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスから入ったときはそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 登場人物
| 役割 | キャラクター |
|---|---|
| モデル | 助手ハル（1・4部）、インターン1 シア（2部）、インターン2 モア（3部）、5・6部は三人全員 |
| 画家 | アバボット（結果を先に急ぐ）、ショウジョウバエ研究員（構造から疑う） |
| 評価団 | X1·X2·X3 |
| 解説 | 博士 |

## 構成
| 部 | ページ | 扱う内容 |
|---|---|---|
| 目次 | `index.html` | 読む順序、全体像（前の部の限界 → 次の部の理由）、登場人物 |
| 1部 | `01_structure.html` | 図形への単純化、円柱の輪郭線（sin）、回して見る（3Dマネキン）、遠近の間隔、レイヤーの重ね方 |
| 2部 | `02_light.html` | 明るさ = cos θ、立体感・落ちる影、島の影、影のぼかし・反射光、VFXのレンダ層 |
| 3部 | `03_folds.html` | 引っぱり・集まり・たるみのしわ（布のシミュレーション）、しわの位置、流れと折れ、曲げと余る布（rθ） |
| 4部 | `04_ai_learns.html` | 似た絵をまとめる（K-平均）、潜在空間、拡散モデル、誘導の強さ |
| 5部 | `05_pixel_to_real.html` | キャラクターの固定の文、画風の変え方、元画像の反映強度、ポーズ・線画・深度のガイド、プロンプトの組み立て練習 |
| 6部 | `06_failure_lab.html` | 意図的な失敗8種の診断（症状 → 原因 → 原理 → 直すプロンプト） |
| 7部 | `practice/index.html` | 実戦練習場：撮影スタジオ・衣装室・プロンプト工房・診断デスク |

全ての実験は外部ライブラリなしで動き、絵のファイルがなくてもページは完成した状態です。

## 図
- 本文の絵40枚はGensparkで作ります。依頼文：`docs/image_requests/`（会話 C01〜C11、保存名は `checklist.csv`）。
- 受け取った絵は `assets/img/{名前}.webp` に入れ、`python3 build/build.py` を再実行すると「絵の準備中」の場所が埋まります。表紙が届いたら `python3 build/make_og.py` で共有プレビューを作り直します。
- このシリーズだけ、本文の絵にアニメ風・準実写風・実写風を許可しています（表紙はピクセルアート）。実写風はキャラクターのコスプレをした架空の成人モデルで、実在の人物ではありません。

## ビルドと点検
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 原理と出典
1〜3部の描画原理は一般的な描画の原理で、伊達直人『デジタルツールで描く！服のシワと影の描き方』（マイナビ）第1章 基本編を参考に整理しました。本の絵・文・図は写さず、研究室のキャラクターと実験で新しく組み立てました。AIの原理は DDPM（Ho et al., 2020）、Classifier-Free Guidance（Ho & Salimans, 2022）、SDEdit（Meng et al., 2021）、ControlNet（Zhang et al., 2023）をもとにやさしく解説しました。全一覧は各ページのフッターにあります。

## 著作権
文 · 安相善（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
キャラクターの名前・設定・絵は、著作権者 安相善の許可なく使用できません。キャラクター画像：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="uz"></a>

# Tuzilma avval koʻriladigan personaj chizish laboratoriyasi

> Piksel personajni fotorealistikgacha — tuzilma → yorugʻlik → burma tartibida chizish tamoyilini tajribada oʻrganasiz va shu tamoyil bilan AI rasm promptini yigʻasiz.

**Sayt:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html

Odam rasmni bir zumda chizmaydi. Quti va silindr bilan tuzilmani quradi, yorugʻlikni belgilaydi, keyin matoni qoʻyadi. 3D render ham, tasvir yaratuvchi AI ham shu tartibda ishlaydi. Bu laboratoriyada shu tamoyil bilan piksel personajlar Haru, Sia va Moa ni anime va fotorealistik uslubga olib boramiz.

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirganda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtadi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Qahramonlar
| Rol | Personaj |
|---|---|
| Modellar | Yordamchi Haru (1 va 4-boʻlim), stajyor 1 Sia (2-boʻlim), stajyor 2 Moa (3-boʻlim), 5 va 6-boʻlimlarda uchalasi |
| Rassomlar | AbaBot (avval natija, shoshilinch), Meva pashshasi tadqiqotchisi (avval tuzilmadan shubhalanadi) |
| Baholovchilar | X1·X2·X3 |
| Izoh | Doktor |

## Tuzilma
| Boʻlim | Sahifa | Mazmuni |
|---|---|---|
| Mundarija | `index.html` | Oʻqish tartibi, katta rasm (oldingi boʻlim cheklovi → keyingi boʻlim sababi), qahramonlar |
| 1-boʻlim | `01_structure.html` | Shaklga soddalashtirish, silindr halqa chiziqlari (sin), aylantirib koʻrish (3D manekin), perspektiv oraliqlari, qatlamlarni yigʻish |
| 2-boʻlim | `02_light.html` | Yorugʻlik = cos θ, hajm va tushuvchi soya, orol soyasi, soya xiraligi va aks etgan yorugʻlik, VFX render qatlami |
| 3-boʻlim | `03_folds.html` | Tortish, yigʻilish, osilish burmalari (mato simulyatsiyasi), burmalar joyi, oqim va burilish, egilish va qolgan mato (rθ) |
| 4-boʻlim | `04_ai_learns.html` | Oʻxshash rasmlarni guruhlash (K-means), yashirin fazo, diffuziya modellari, yoʻriqlash kuchi |
| 5-boʻlim | `05_pixel_to_real.html` | Personajning doimiy jumlasi, uslubni oʻzgartirish, asl rasmga bogʻliqlik kuchi, poza, chiziq va chuqurlik yoʻriqlari, prompt yigʻish mashqi |
| 6-boʻlim | `06_failure_lab.html` | Ataylab 8 xato tashxisi (belgi → sabab → tamoyil → tuzatuvchi prompt) |
| 7-boʻlim | `practice/index.html` | Amaliy maydon: foto studiya, kiyim xonasi, prompt ustaxonasi, tashxis stoli |

Barcha tajribalar tashqi kutubxonasiz ishlaydi va rasm fayllari boʻlmasa ham sahifa toʻliq holatda.

## Rasm
- Matndagi 40 ta rasm Genspark orqali yaratiladi. Soʻrov matni: `docs/image_requests/` (C01–C11 suhbatlari, saqlash nomi `checklist.csv`).
- Olingan rasmlarni `assets/img/{nom}.webp` ga joylang va `python3 build/build.py` ni qayta ishga tushiring — «rasm tayyorlanmoqda» oʻrinlari toʻladi. Muqova kelsa, ulashish uchun oldindan koʻrish rasmini `python3 build/make_og.py` bilan qayta yarating.
- Bu seriyada matn rasmlarida anime, yarim-fotorealistik va fotorealistik uslublarga ruxsat berilgan (muqova piksel-art). Fotorealistik uslub — personajni kosplay qilgan xayoliy katta yoshli model, real odam emas.

## Yigʻish va tekshirish
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Tamoyil va manba
1–3-boʻlimdagi chizish tamoyillari umumiy chizish tamoyillari boʻlib, Date Naoto «デジタルツールで描く！服のシワと影の描き方» (Mynavi) kitobining 1-bob asosiy qismi asosida tartibga solingan. Kitobning rasmlari, matni va chizmalari koʻchirilmagan; laboratoriya personajlari va tajribalari bilan qayta tuzilgan. AI tamoyillari DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021), ControlNet (Zhang et al., 2023) asosida soddalashtirilgan. Toʻliq roʻyxat har bir sahifa pastki qismida.

## Mualliflik huquqi
Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Personaj nomlari, sozlamalari va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas. Personaj rasmlari: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="ru"></a>

# Лаборатория рисования персонажа с опорой на структуру

> От пиксельного персонажа до реализма — принцип «структура → свет → складки» проверяем на опытах и собираем из него промпты для ИИ-рисунков.

**Сайт:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html

Человека не рисуют за один раз. Сначала задают структуру коробками и цилиндрами, затем выбирают свет, потом накладывают ткань. 3D-рендеринг и генеративные модели изображений движутся в том же порядке. В этой лаборатории по такому принципу мы переносим пиксельных персонажей лаборатории — Хару, Сию и Моа — в аниме- и реалистичный стиль.

## Язык

Эту серию можно читать на корейском (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐, либо в правом нижнем углу нажмите баннер 🌐. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы переходите на его версию. Если вы открыли адрес перевода, он открывается сразу.
- Добавьте к адресу `?lang=en` (или другой код), чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Персонажи
| Роль | Персонаж |
|---|---|
| Модель | Ассистент Хару (части 1 и 4), стажёр Сия (часть 2), стажёр Моа (часть 3), в частях 5 и 6 — все три |
| Художники | АбаБот (сразу результат), Исследователь-дрозофила (сомневается в структуре) |
| Жюри | X1·X2·X3 |
| Комментарии | Доктор |

## Состав
| Часть | Страница | Что здесь |
|---|---|---|
| Оглавление | `index.html` | Порядок чтения, общая картина (ограничения предыдущей части → причина следующей), персонажи |
| Часть 1 | `01_structure.html` | Упрощение до фигур, линии колец цилиндра (sin), поворот (3D-манекен), интервалы перспективы, наслоение |
| Часть 2 | `02_light.html` | Яркость = cos θ, объёмная и падающая тень, островная тень, размытие тени и отражённый свет, слои VFX-рендера |
| Часть 3 | `03_folds.html` | Складки натяжения, сборки, провисания (симуляция ткани), места появления складок, направление и изломы, изгиб и остаточная ткань (rθ) |
| Часть 4 | `04_ai_learns.html` | Группировка похожих картинок (K-means), латентное пространство, диффузионные модели, сила управления |
| Часть 5 | `05_pixel_to_real.html` | Фиксированные фразы персонажа, смена стиля, сила опоры на оригинал, направляющие по позе, линиям и глубине, практика сборки промпта |
| Часть 6 | `06_failure_lab.html` | Диагностика 8 намеренных ошибок (симптом → причина → принцип → промпт для исправления) |
| Часть 7 | `practice/index.html` | Практическая зона: фотостудия, гардеробная, мастерская промптов, диагностический стол |

Все опыты работают без внешних библиотек, а страница полностью готова даже без картинок.

## Рисунок
- Картинки в тексте (40 штук) создаются в Genspark. Запросы: `docs/image_requests/` (диалоги C01–C11, имя для сохранения — `checklist.csv`).
- Полученные картинки сохраняйте как `assets/img/{имя}.webp`, затем запустите `python3 build/build.py` — заглушки «рисунок готовится» заменятся. Когда придёт обложка, пересоберите предпросмотр командой `python3 build/make_og.py`.
- Только в этой серии в картинках в тексте допускаются аниме-, полуреалистичный и реалистичный стили (обложка — пиксель-арт). Реалистичный стиль — это косплей персонажей взрослыми моделями-вымыслом, а не реальные люди.

## Сборка и проверка
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Принципы и источники
Принципы рисунка частей 1–3 — общие принципы рисунка, изложенные с опорой на главу 1 книги Наото Дате «デジタルツールで描く！服のシワと影の描き方» (Mynavi). Рисунки, тексты и схемы из книги не переносились; всё построено заново на персонажах и опытах лаборатории. Принципы ИИ изложены просто с опорой на DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021) и ControlNet (Zhang et al., 2023). Полный список — внизу каждой страницы.

## Авторские права
Текст · Ан Сансон (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Имена, описания и рисунки персонажей нельзя использовать без разрешения правообладателя Ан Сансона. Картинки персонажей: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="vi"></a>

# Xưởng vẽ nhân vật từ cấu trúc

> Từ nhân vật pixel đến ảnh thật — học nguyên lý vẽ theo trình tự cấu trúc → ánh sáng → nếp vải qua thí nghiệm, rồi ghép prompt vẽ AI bằng nguyên lý đó.

**Trang web:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html

Con người không vẽ một lần. Họ dựng cấu trúc bằng hộp và trụ tròn, định ánh sáng, rồi phủ vải. Kết xuất 3D và AI vẽ tranh cũng chạy theo cùng thứ tự. Xưởng này đưa nhân vật pixel Haru, Sia và Moa sang phong cách anime và ảnh thật bằng chính nguyên lý ấy.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: dùng ô 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ, trang sẽ chuyển sang bản ngôn ngữ đó. Nếu mở bằng địa chỉ bản dịch thì giữ nguyên.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật
| Vai trò | Nhân vật |
|---|---|
| Người mẫu | Trợ lý Haru (Phần 1·4), thực tập 1 Sia (Phần 2), thực tập 2 Moa (Phần 3), Phần 5·6 là cả ba |
| Họa sĩ | AbaBot (vẽ kết quả ngay một cách vội vàng), Nhà nghiên cứu Ruồi giấm (nghi ngờ cấu trúc trước) |
| Đánh giá viên | X1·X2·X3 |
| Giải thích | Tiến sĩ |

## Cấu trúc
| Phần | Trang | Nội dung |
|---|---|---|
| Mục lục | `index.html` | Thứ tự đọc, bức tranh lớn (giới hạn của phần trước → lý do phần sau), nhân vật |
| Phần 1 | `01_structure.html` | Đơn giản hóa thành khối hình, đường viền trụ (sin), xoay thử (ma-nơ-canh 3D), khoảng cách phối cảnh, xếp lớp |
| Phần 2 | `02_light.html` | Độ sáng = cos θ, nổi khối·bóng đổ, bóng đảo, làm mờ bóng·phản xạ, các lớp kết xuất VFX |
| Phần 3 | `03_folds.html` | Nếp kéo·tụ·chảy xệ (mô phỏng vải), vị trí nếp, dòng và chỗ gấp, uốn và vải thừa (rθ) |
| Phần 4 | `04_ai_learns.html` | Gom ảnh giống nhau (K-means), không gian tiềm ẩn, mô hình khuếch tán, cường độ hướng dẫn |
| Phần 5 | `05_pixel_to_real.html` | Câu cố định nhân vật, đổi phong cách, cường độ giữ ảnh gốc, hướng dẫn tư thế·nét·độ sâu, thực hành ghép prompt |
| Phần 6 | `06_failure_lab.html` | Chẩn đoán 8 lỗi cố ý (triệu chứng → nguyên nhân → nguyên lý → prompt sửa) |
| Phần 7 | `practice/index.html` | Sân luyện thực hành: studio chụp·phòng may·xưởng prompt·bàn chẩn đoán |

Mọi thí nghiệm chạy không cần thư viện ngoài, và trang vẫn hoàn chỉnh dù không có tệp ảnh.

## Hình
- 40 ảnh trong bài được tạo bằng Genspark. Yêu cầu: `docs/image_requests/` (hội thoại C01~C11, tên lưu trong `checklist.csv`).
- Đặt ảnh nhận được vào `assets/img/{tên}.webp` rồi chạy lại `python3 build/build.py` để thay các chỗ "Đang chuẩn bị ảnh". Khi có ảnh bìa, chạy `python3 build/make_og.py` để làm lại ảnh xem trước khi chia sẻ.
- Riêng loạt này cho phép ảnh minh họa phong cách anime, bán thực và ảnh thật (ảnh bìa là pixel art). Phong cách ảnh thật là người mẫu trưởng thành hóa trang nhân vật, không phải người thật có thật.

## Build và kiểm tra
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Nguyên lý và nguồn
Nguyên lý vẽ Phần 1–3 là nguyên lý vẽ chung, tóm tắt dựa trên Chương 1 của Date Naoto 『デジタルツールで描く！服のシワと影の描き方』(Mynavi). Không sao chép hình, câu hay sơ đồ của sách; đã dựng lại bằng nhân vật và thí nghiệm của xưởng. Nguyên lý AI được diễn giải đơn giản từ DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021) và ControlNet (Zhang et al., 2023). Danh sách đầy đủ ở chân trang mỗi bài.

## Bản quyền
Tác giả · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Tên, thiết lập và hình ảnh nhân vật không được sử dụng khi chưa có sự cho phép của tác giả Ahn Sangsun. Tranh nhân vật: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Xưởng vẽ nhân vật từ cấu trúc

> Từ nhân vật pixel đến ảnh thật — học nguyên lý vẽ theo trình tự cấu trúc → ánh sáng → nếp vải qua thí nghiệm, rồi ghép prompt vẽ AI bằng nguyên lý đó.

**Trang web:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html

Con người không vẽ một lần. Họ dựng cấu trúc bằng hộp và trụ tròn, định ánh sáng, rồi phủ vải. Kết xuất 3D và AI vẽ tranh cũng chạy theo cùng thứ tự. Xưởng này đưa nhân vật pixel Haru, Sia và Moa sang phong cách anime và ảnh thật bằng chính nguyên lý ấy.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: dùng ô 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ, trang sẽ chuyển sang bản ngôn ngữ đó. Nếu mở bằng địa chỉ bản dịch thì giữ nguyên.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật
| Vai trò | Nhân vật |
|---|---|
| Người mẫu | Trợ lý Haru (Phần 1·4), thực tập 1 Sia (Phần 2), thực tập 2 Moa (Phần 3), Phần 5·6 là cả ba |
| Họa sĩ | AbaBot (vẽ kết quả ngay một cách vội vàng), Nhà nghiên cứu Ruồi giấm (nghi ngờ cấu trúc trước) |
| Đánh giá viên | X1·X2·X3 |
| Giải thích | Tiến sĩ |

## Cấu trúc
| Phần | Trang | Nội dung |
|---|---|---|
| Mục lục | `index.html` | Thứ tự đọc, bức tranh lớn (giới hạn của phần trước → lý do phần sau), nhân vật |
| Phần 1 | `01_structure.html` | Đơn giản hóa thành khối hình, đường viền trụ (sin), xoay thử (ma-nơ-canh 3D), khoảng cách phối cảnh, xếp lớp |
| Phần 2 | `02_light.html` | Độ sáng = cos θ, nổi khối·bóng đổ, bóng đảo, làm mờ bóng·phản xạ, các lớp kết xuất VFX |
| Phần 3 | `03_folds.html` | Nếp kéo·tụ·chảy xệ (mô phỏng vải), vị trí nếp, dòng và chỗ gấp, uốn và vải thừa (rθ) |
| Phần 4 | `04_ai_learns.html` | Gom ảnh giống nhau (K-means), không gian tiềm ẩn, mô hình khuếch tán, cường độ hướng dẫn |
| Phần 5 | `05_pixel_to_real.html` | Câu cố định nhân vật, đổi phong cách, cường độ giữ ảnh gốc, hướng dẫn tư thế·nét·độ sâu, thực hành ghép prompt |
| Phần 6 | `06_failure_lab.html` | Chẩn đoán 8 lỗi cố ý (triệu chứng → nguyên nhân → nguyên lý → prompt sửa) |
| Phần 7 | `practice/index.html` | Sân luyện thực hành: studio chụp·phòng may·xưởng prompt·bàn chẩn đoán |

Mọi thí nghiệm chạy không cần thư viện ngoài, và trang vẫn hoàn chỉnh dù không có tệp ảnh.

## Hình
- 40 ảnh trong bài được tạo bằng Genspark. Yêu cầu: `docs/image_requests/` (hội thoại C01~C11, tên lưu trong `checklist.csv`).
- Đặt ảnh nhận được vào `assets/img/{tên}.webp` rồi chạy lại `python3 build/build.py` để thay các chỗ "Đang chuẩn bị ảnh". Khi có ảnh bìa, chạy `python3 build/make_og.py` để làm lại ảnh xem trước khi chia sẻ.
- Riêng loạt này cho phép ảnh minh họa phong cách anime, bán thực và ảnh thật (ảnh bìa là pixel art). Phong cách ảnh thật là người mẫu trưởng thành hóa trang nhân vật, không phải người thật có thật.

## Build và kiểm tra
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Nguyên lý và nguồn
Nguyên lý vẽ Phần 1–3 là nguyên lý vẽ chung, tóm tắt dựa trên Chương 1 của Date Naoto 『デジタルツールで描く！服のシワと影の描き方』(Mynavi). Không sao chép hình, câu hay sơ đồ của sách; đã dựng lại bằng nhân vật và thí nghiệm của xưởng. Nguyên lý AI được diễn giải đơn giản từ DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021) và ControlNet (Zhang et al., 2023). Danh sách đầy đủ ở chân trang mỗi bài.

## Bản quyền
Tác giả · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Tên, thiết lập và hình ảnh nhân vật không được sử dụng khi chưa có sự cho phép của tác giả Ahn Sangsun. Tranh nhân vật: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="en"></a>

# Character drawing lab that looks at structure first

> From pixel characters to realistic — learn through experiments the principles of drawing in order: structure → light → folds, and assemble AI image prompts from them.

**Site:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html

People don't draw in one go. They set up structure with boxes and cylinders, decide the light, then drape the cloth. 3D rendering and image-generating AI both move in the same order. In this lab, we take the lab's pixel characters Haru, Sia, and Moa into anime and realistic styles using these principles.

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. Opening a translated address opens it as-is.
- Add `?lang=en` (or similar) to the end of the address to open that language directly.
- Language edition files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cast
| Role | Character |
|---|---|
| Model | Assistant Haru (Parts 1 and 4), intern 1 Sia (Part 2), intern 2 Moa (Part 3); all three in Parts 5 and 6 |
| Painter | AbaBot (rushes to results), Fruit Fly Researcher (suspects structure first) |
| Evaluators | X1·X2·X3 |
| Commentary | Doctor |

## Structure
| Part | Page | What it covers |
|---|---|---|
| Contents | `index.html` | Reading order, big picture (limits of the previous part → why the next part), cast |
| Part 1 | `01_structure.html` | Simplifying to shapes, cylinder contour lines (sin), turning (3D mannequin), perspective spacing, layer stacking |
| Part 2 | `02_light.html` | Brightness = cos θ, volumetric and falling shadows, island shadows, shadow blur and reflected light, VFX render layers |
| Part 3 | `03_folds.html` | Pulling, gathering, and sagging folds (cloth simulation), where folds form, flow and bends, bending and leftover cloth (rθ) |
| Part 4 | `04_ai_learns.html` | Grouping similar images (K-means), latent space, diffusion models, guidance strength |
| Part 5 | `05_pixel_to_real.html` | Fixed character sentences, style change, original-reference strength, pose/line/depth guides, prompt assembly practice |
| Part 6 | `06_failure_lab.html` | Diagnosis of 8 deliberate failures (symptom → cause → principle → prompt to fix it) |
| Part 7 | `practice/index.html` | Practice range: photo studio, wardrobe, prompt workshop, diagnosis desk |

Every experiment runs without external libraries, and the page is complete even without image files.

## Figure
- The 40 in-text images are made with Genspark. Request text: `docs/image_requests/` (conversations C01–C11, saved names in `checklist.csv`).
- Place received images at `assets/img/{name}.webp` and re-run `python3 build/build.py` to fill the 'image in preparation' placeholders. When the cover arrives, re-run `python3 build/make_og.py` to rebuild the share preview.
- This series alone allows anime, semi-realistic, and realistic styles in in-text images (the cover is pixel art). Realistic style is a fictional adult model cosplaying the character, not a real person.

## Build and checks
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Principles and sources
The drawing principles in Parts 1–3 are general drawing principles, organized with reference to Naoto Date, 『デジタルツールで描く！服のシワと影の描き方』 (Mynavi), Chapter 1 Basics. The book's images, text, and diagrams are not reused; the lab built new content with its own characters and experiments. The AI principles are simplified from DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021), and ControlNet (Zhang et al., 2023). The full list is in each page's footer.

## Copyright
Written by Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Character names, settings, and art may not be used without permission from the copyright holder, Ahn Sangsun. Character art: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="zh"></a>

# 先看结构的角色绘制实验室

> 从像素角色到真实感 — 通过实验掌握结构 → 光 → 褶皱的绘制原理，并用它组装 AI 绘图提示词。

**网站：** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html

人不会一次画完图画。先用方块和圆柱抓出结构，确定光，再披上布料。3D 渲染和图像生成 AI 也按同样的顺序运作。本实验室用这个原理，把实验室的像素角色 Haru、Sia、Moa 带到动漫风和真实风。

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：点击页面最上方菜单中的 🌐 语言选择框，或右下角的 🌐 横幅来选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言是受支持的语言，会自动切换到对应语言版本。直接用译文地址打开则保持原样。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 登场人物
| 角色 | 人物 |
|---|---|
| 模特 | 助手 Haru（第1·4部），实习生1 Sia（第2部），实习生2 Moa（第3部），第5·6部三人全部 |
| 画师 | 算盘宝（急于先看结果）、果蝇研究员（先怀疑结构） |
| 评审团 | X1·X2·X3 |
| 讲解 | 博士 |

## 结构
| 部 | 页面 | 内容 |
|---|---|---|
| 目录 | `index.html` | 阅读顺序、整体概览（前一部的局限 → 下一部的原因）、登场人物 |
| 第1部 | `01_structure.html` | 简化为几何形体、圆柱环线（sin）、转动观察（3D 人台）、透视间距、图层叠加 |
| 第2部 | `02_light.html` | 亮度 = cos θ、立体感与投影、孤岛阴影、阴影模糊与反射光、VFX 渲染层 |
| 第3部 | `03_folds.html` | 拉扯·聚拢·下垂褶皱（布料模拟）、褶皱产生位置、走向与折角、弯折与多余布料（rθ） |
| 第4部 | `04_ai_learns.html` | 相似图归类（K-means）、潜空间、扩散模型、引导强度 |
| 第5部 | `05_pixel_to_real.html` | 角色固定句子、画风转换、原图保留强度、姿势·线稿·深度引导图、提示词组装练习 |
| 第6部 | `06_failure_lab.html` | 刻意制造的 8 种失败诊断（症状 → 原因 → 原理 → 修改提示词） |
| 第7部 | `practice/index.html` | 实战练习场：拍摄棚·服装间·提示词工坊·诊断台 |

所有实验都不依赖外部库运行，即使没有图片文件，页面也是完整的。

## 图
- 正文配图 40 张用 Genspark 制作。请求文本：`docs/image_requests/`（对话 C01–C11，保存名见 `checklist.csv`）。
- 收到的图片放入 `assets/img/{名称}.webp` 后，重新运行 `python3 build/build.py`，“图片准备中”占位即会被替换。封面到位后，运行 `python3 build/make_og.py` 重新生成分享预览图。
- 本系列仅在正文配图中允许动漫风、半写实风和写实风（封面为像素画）。写实风是角色的 cosplay，是虚构的成年模特，并非真实人物。

## 构建与检查
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 原理与出处
第1–3部的绘制原理是一般绘画原理，参考了伊达直人『デジタルツールで描く！服のシワと影の描き方』（Mynavi）第1章基础篇整理而成。书中的图画、文字、示意图均未搬运，而是用实验室角色与实验重新构成。AI 原理则基于 DDPM（Ho et al., 2020）、Classifier-Free Guidance（Ho & Salimans, 2022）、SDEdit（Meng et al., 2021）、ControlNet（Zhang et al., 2023）简化而成。完整列表见各页面页脚。

## 版权
文：安相善（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
角色名称、设定与图像未经版权所有者安尚善许可不得使用。角色图：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="ja"></a>

# 構造から先に見るキャラクター描き研究室

> ピクセルキャラを実写まで — 構造 → 光 → しわの順に描く原理を実験で学び、その原理でAIの画像プロンプトを組み立てます。

**サイト:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html

人は絵を一度に描きません。箱と円柱で構造を取り、光を決め、布をのせます。3Dレンダリングも、画像生成AIも同じ順で動きます。この研究室では、この原理で研究室のピクセルキャラ ハル・シア・モアをアニメ風と実写風へ連れて行きます。

## 言語

このシリーズは韓国語の原本と、外国語版6つで見られます。

- 選び方：画面最上部のメニューにある 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスから入ったときはそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 登場人物
| 役割 | キャラクター |
|---|---|
| モデル | 助手ハル（1・4部）、インターン1 シア（2部）、インターン2 モア（3部）、5・6部は三人全員 |
| 画家 | アバボット（結果を先に急ぐ）、ショウジョウバエ研究員（構造から疑う） |
| 評価団 | X1·X2·X3 |
| 解説 | 博士 |

## 構成
| 部 | ページ | 扱う内容 |
|---|---|---|
| 目次 | `index.html` | 読む順序、全体像（前の部の限界 → 次の部の理由）、登場人物 |
| 1部 | `01_structure.html` | 図形への単純化、円柱の輪郭線（sin）、回して見る（3Dマネキン）、遠近の間隔、レイヤーの重ね方 |
| 2部 | `02_light.html` | 明るさ = cos θ、立体感・落ちる影、島の影、影のぼかし・反射光、VFXのレンダ層 |
| 3部 | `03_folds.html` | 引っぱり・集まり・たるみのしわ（布のシミュレーション）、しわの位置、流れと折れ、曲げと余る布（rθ） |
| 4部 | `04_ai_learns.html` | 似た絵をまとめる（K-平均）、潜在空間、拡散モデル、誘導の強さ |
| 5部 | `05_pixel_to_real.html` | キャラクターの固定の文、画風の変え方、元画像の反映強度、ポーズ・線画・深度のガイド、プロンプトの組み立て練習 |
| 6部 | `06_failure_lab.html` | 意図的な失敗8種の診断（症状 → 原因 → 原理 → 直すプロンプト） |
| 7部 | `practice/index.html` | 実戦練習場：撮影スタジオ・衣装室・プロンプト工房・診断デスク |

全ての実験は外部ライブラリなしで動き、絵のファイルがなくてもページは完成した状態です。

## 図
- 本文の絵40枚はGensparkで作ります。依頼文：`docs/image_requests/`（会話 C01〜C11、保存名は `checklist.csv`）。
- 受け取った絵は `assets/img/{名前}.webp` に入れ、`python3 build/build.py` を再実行すると「絵の準備中」の場所が埋まります。表紙が届いたら `python3 build/make_og.py` で共有プレビューを作り直します。
- このシリーズだけ、本文の絵にアニメ風・準実写風・実写風を許可しています（表紙はピクセルアート）。実写風はキャラクターのコスプレをした架空の成人モデルで、実在の人物ではありません。

## ビルドと点検
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## 原理と出典
1〜3部の描画原理は一般的な描画の原理で、伊達直人『デジタルツールで描く！服のシワと影の描き方』（マイナビ）第1章 基本編を参考に整理しました。本の絵・文・図は写さず、研究室のキャラクターと実験で新しく組み立てました。AIの原理は DDPM（Ho et al., 2020）、Classifier-Free Guidance（Ho & Salimans, 2022）、SDEdit（Meng et al., 2021）、ControlNet（Zhang et al., 2023）をもとにやさしく解説しました。全一覧は各ページのフッターにあります。

## 著作権
文 · 安相善（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
キャラクターの名前・設定・絵は、著作権者 安相善の許可なく使用できません。キャラクター画像：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="uz"></a>

# Tuzilma avval koʻriladigan personaj chizish laboratoriyasi

> Piksel personajni fotorealistikgacha — tuzilma → yorugʻlik → burma tartibida chizish tamoyilini tajribada oʻrganasiz va shu tamoyil bilan AI rasm promptini yigʻasiz.

**Sayt:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html

Odam rasmni bir zumda chizmaydi. Quti va silindr bilan tuzilmani quradi, yorugʻlikni belgilaydi, keyin matoni qoʻyadi. 3D render ham, tasvir yaratuvchi AI ham shu tartibda ishlaydi. Bu laboratoriyada shu tamoyil bilan piksel personajlar Haru, Sia va Moa ni anime va fotorealistik uslubga olib boramiz.

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilida koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirganda brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtadi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Qahramonlar
| Rol | Personaj |
|---|---|
| Modellar | Yordamchi Haru (1 va 4-boʻlim), stajyor 1 Sia (2-boʻlim), stajyor 2 Moa (3-boʻlim), 5 va 6-boʻlimlarda uchalasi |
| Rassomlar | AbaBot (avval natija, shoshilinch), Meva pashshasi tadqiqotchisi (avval tuzilmadan shubhalanadi) |
| Baholovchilar | X1·X2·X3 |
| Izoh | Doktor |

## Tuzilma
| Boʻlim | Sahifa | Mazmuni |
|---|---|---|
| Mundarija | `index.html` | Oʻqish tartibi, katta rasm (oldingi boʻlim cheklovi → keyingi boʻlim sababi), qahramonlar |
| 1-boʻlim | `01_structure.html` | Shaklga soddalashtirish, silindr halqa chiziqlari (sin), aylantirib koʻrish (3D manekin), perspektiv oraliqlari, qatlamlarni yigʻish |
| 2-boʻlim | `02_light.html` | Yorugʻlik = cos θ, hajm va tushuvchi soya, orol soyasi, soya xiraligi va aks etgan yorugʻlik, VFX render qatlami |
| 3-boʻlim | `03_folds.html` | Tortish, yigʻilish, osilish burmalari (mato simulyatsiyasi), burmalar joyi, oqim va burilish, egilish va qolgan mato (rθ) |
| 4-boʻlim | `04_ai_learns.html` | Oʻxshash rasmlarni guruhlash (K-means), yashirin fazo, diffuziya modellari, yoʻriqlash kuchi |
| 5-boʻlim | `05_pixel_to_real.html` | Personajning doimiy jumlasi, uslubni oʻzgartirish, asl rasmga bogʻliqlik kuchi, poza, chiziq va chuqurlik yoʻriqlari, prompt yigʻish mashqi |
| 6-boʻlim | `06_failure_lab.html` | Ataylab 8 xato tashxisi (belgi → sabab → tamoyil → tuzatuvchi prompt) |
| 7-boʻlim | `practice/index.html` | Amaliy maydon: foto studiya, kiyim xonasi, prompt ustaxonasi, tashxis stoli |

Barcha tajribalar tashqi kutubxonasiz ishlaydi va rasm fayllari boʻlmasa ham sahifa toʻliq holatda.

## Rasm
- Matndagi 40 ta rasm Genspark orqali yaratiladi. Soʻrov matni: `docs/image_requests/` (C01–C11 suhbatlari, saqlash nomi `checklist.csv`).
- Olingan rasmlarni `assets/img/{nom}.webp` ga joylang va `python3 build/build.py` ni qayta ishga tushiring — «rasm tayyorlanmoqda» oʻrinlari toʻladi. Muqova kelsa, ulashish uchun oldindan koʻrish rasmini `python3 build/make_og.py` bilan qayta yarating.
- Bu seriyada matn rasmlarida anime, yarim-fotorealistik va fotorealistik uslublarga ruxsat berilgan (muqova piksel-art). Fotorealistik uslub — personajni kosplay qilgan xayoliy katta yoshli model, real odam emas.

## Yigʻish va tekshirish
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Tamoyil va manba
1–3-boʻlimdagi chizish tamoyillari umumiy chizish tamoyillari boʻlib, Date Naoto «デジタルツールで描く！服のシワと影の描き方» (Mynavi) kitobining 1-bob asosiy qismi asosida tartibga solingan. Kitobning rasmlari, matni va chizmalari koʻchirilmagan; laboratoriya personajlari va tajribalari bilan qayta tuzilgan. AI tamoyillari DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021), ControlNet (Zhang et al., 2023) asosida soddalashtirilgan. Toʻliq roʻyxat har bir sahifa pastki qismida.

## Mualliflik huquqi
Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Personaj nomlari, sozlamalari va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas. Personaj rasmlari: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="ru"></a>

# Лаборатория рисования персонажа с опорой на структуру

> От пиксельного персонажа до реализма — принцип «структура → свет → складки» проверяем на опытах и собираем из него промпты для ИИ-рисунков.

**Сайт:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html

Человека не рисуют за один раз. Сначала задают структуру коробками и цилиндрами, затем выбирают свет, потом накладывают ткань. 3D-рендеринг и генеративные модели изображений движутся в том же порядке. В этой лаборатории по такому принципу мы переносим пиксельных персонажей лаборатории — Хару, Сию и Моа — в аниме- и реалистичный стиль.

## Язык

Эту серию можно читать на корейском (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите язык в поле 🌐, либо в правом нижнем углу нажмите баннер 🌐. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы переходите на его версию. Если вы открыли адрес перевода, он открывается сразу.
- Добавьте к адресу `?lang=en` (или другой код), чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Персонажи
| Роль | Персонаж |
|---|---|
| Модель | Ассистент Хару (части 1 и 4), стажёр Сия (часть 2), стажёр Моа (часть 3), в частях 5 и 6 — все три |
| Художники | АбаБот (сразу результат), Исследователь-дрозофила (сомневается в структуре) |
| Жюри | X1·X2·X3 |
| Комментарии | Доктор |

## Состав
| Часть | Страница | Что здесь |
|---|---|---|
| Оглавление | `index.html` | Порядок чтения, общая картина (ограничения предыдущей части → причина следующей), персонажи |
| Часть 1 | `01_structure.html` | Упрощение до фигур, линии колец цилиндра (sin), поворот (3D-манекен), интервалы перспективы, наслоение |
| Часть 2 | `02_light.html` | Яркость = cos θ, объёмная и падающая тень, островная тень, размытие тени и отражённый свет, слои VFX-рендера |
| Часть 3 | `03_folds.html` | Складки натяжения, сборки, провисания (симуляция ткани), места появления складок, направление и изломы, изгиб и остаточная ткань (rθ) |
| Часть 4 | `04_ai_learns.html` | Группировка похожих картинок (K-means), латентное пространство, диффузионные модели, сила управления |
| Часть 5 | `05_pixel_to_real.html` | Фиксированные фразы персонажа, смена стиля, сила опоры на оригинал, направляющие по позе, линиям и глубине, практика сборки промпта |
| Часть 6 | `06_failure_lab.html` | Диагностика 8 намеренных ошибок (симптом → причина → принцип → промпт для исправления) |
| Часть 7 | `practice/index.html` | Практическая зона: фотостудия, гардеробная, мастерская промптов, диагностический стол |

Все опыты работают без внешних библиотек, а страница полностью готова даже без картинок.

## Рисунок
- Картинки в тексте (40 штук) создаются в Genspark. Запросы: `docs/image_requests/` (диалоги C01–C11, имя для сохранения — `checklist.csv`).
- Полученные картинки сохраняйте как `assets/img/{имя}.webp`, затем запустите `python3 build/build.py` — заглушки «рисунок готовится» заменятся. Когда придёт обложка, пересоберите предпросмотр командой `python3 build/make_og.py`.
- Только в этой серии в картинках в тексте допускаются аниме-, полуреалистичный и реалистичный стили (обложка — пиксель-арт). Реалистичный стиль — это косплей персонажей взрослыми моделями-вымыслом, а не реальные люди.

## Сборка и проверка
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Принципы и источники
Принципы рисунка частей 1–3 — общие принципы рисунка, изложенные с опорой на главу 1 книги Наото Дате «デジタルツールで描く！服のシワと影の描き方» (Mynavi). Рисунки, тексты и схемы из книги не переносились; всё построено заново на персонажах и опытах лаборатории. Принципы ИИ изложены просто с опорой на DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021) и ControlNet (Zhang et al., 2023). Полный список — внизу каждой страницы.

## Авторские права
Текст · Ан Сансон (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Имена, описания и рисунки персонажей нельзя использовать без разрешения правообладателя Ан Сансона. Картинки персонажей: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="vi"></a>

# Xưởng vẽ nhân vật từ cấu trúc

> Từ nhân vật pixel đến ảnh thật — học nguyên lý vẽ theo trình tự cấu trúc → ánh sáng → nếp vải qua thí nghiệm, rồi ghép prompt vẽ AI bằng nguyên lý đó.

**Trang web:** https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html

Con người không vẽ một lần. Họ dựng cấu trúc bằng hộp và trụ tròn, định ánh sáng, rồi phủ vải. Kết xuất 3D và AI vẽ tranh cũng chạy theo cùng thứ tự. Xưởng này đưa nhân vật pixel Haru, Sia và Moa sang phong cách anime và ảnh thật bằng chính nguyên lý ấy.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: dùng ô 🌐 chọn ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trong trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ, trang sẽ chuyển sang bản ngôn ngữ đó. Nếu mở bằng địa chỉ bản dịch thì giữ nguyên.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật
| Vai trò | Nhân vật |
|---|---|
| Người mẫu | Trợ lý Haru (Phần 1·4), thực tập 1 Sia (Phần 2), thực tập 2 Moa (Phần 3), Phần 5·6 là cả ba |
| Họa sĩ | AbaBot (vẽ kết quả ngay một cách vội vàng), Nhà nghiên cứu Ruồi giấm (nghi ngờ cấu trúc trước) |
| Đánh giá viên | X1·X2·X3 |
| Giải thích | Tiến sĩ |

## Cấu trúc
| Phần | Trang | Nội dung |
|---|---|---|
| Mục lục | `index.html` | Thứ tự đọc, bức tranh lớn (giới hạn của phần trước → lý do phần sau), nhân vật |
| Phần 1 | `01_structure.html` | Đơn giản hóa thành khối hình, đường viền trụ (sin), xoay thử (ma-nơ-canh 3D), khoảng cách phối cảnh, xếp lớp |
| Phần 2 | `02_light.html` | Độ sáng = cos θ, nổi khối·bóng đổ, bóng đảo, làm mờ bóng·phản xạ, các lớp kết xuất VFX |
| Phần 3 | `03_folds.html` | Nếp kéo·tụ·chảy xệ (mô phỏng vải), vị trí nếp, dòng và chỗ gấp, uốn và vải thừa (rθ) |
| Phần 4 | `04_ai_learns.html` | Gom ảnh giống nhau (K-means), không gian tiềm ẩn, mô hình khuếch tán, cường độ hướng dẫn |
| Phần 5 | `05_pixel_to_real.html` | Câu cố định nhân vật, đổi phong cách, cường độ giữ ảnh gốc, hướng dẫn tư thế·nét·độ sâu, thực hành ghép prompt |
| Phần 6 | `06_failure_lab.html` | Chẩn đoán 8 lỗi cố ý (triệu chứng → nguyên nhân → nguyên lý → prompt sửa) |
| Phần 7 | `practice/index.html` | Sân luyện thực hành: studio chụp·phòng may·xưởng prompt·bàn chẩn đoán |

Mọi thí nghiệm chạy không cần thư viện ngoài, và trang vẫn hoàn chỉnh dù không có tệp ảnh.

## Hình
- 40 ảnh trong bài được tạo bằng Genspark. Yêu cầu: `docs/image_requests/` (hội thoại C01~C11, tên lưu trong `checklist.csv`).
- Đặt ảnh nhận được vào `assets/img/{tên}.webp` rồi chạy lại `python3 build/build.py` để thay các chỗ "Đang chuẩn bị ảnh". Khi có ảnh bìa, chạy `python3 build/make_og.py` để làm lại ảnh xem trước khi chia sẻ.
- Riêng loạt này cho phép ảnh minh họa phong cách anime, bán thực và ảnh thật (ảnh bìa là pixel art). Phong cách ảnh thật là người mẫu trưởng thành hóa trang nhân vật, không phải người thật có thật.

## Build và kiểm tra
```
python3 build/build.py          # 페이지 만들기
python3 build/check_numbers.py  # 본문 숫자 검산
python3 build/make_og.py        # 공유 미리보기 그림
python3 build/check_missions.py # 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요)
```

## Nguyên lý và nguồn
Nguyên lý vẽ Phần 1–3 là nguyên lý vẽ chung, tóm tắt dựa trên Chương 1 của Date Naoto 『デジタルツールで描く！服のシワと影の描き方』(Mynavi). Không sao chép hình, câu hay sơ đồ của sách; đã dựng lại bằng nhân vật và thí nghiệm của xưởng. Nguyên lý AI được diễn giải đơn giản từ DDPM (Ho et al., 2020), Classifier-Free Guidance (Ho & Salimans, 2022), SDEdit (Meng et al., 2021) và ControlNet (Zhang et al., 2023). Danh sách đầy đủ ở chân trang mỗi bài.

## Bản quyền
Tác giả · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Tên, thiết lập và hình ảnh nhân vật không được sử dụng khi chưa có sự cho phép của tác giả Ahn Sangsun. Tranh nhân vật: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).
