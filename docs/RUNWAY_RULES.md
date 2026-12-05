# 런웨이 — AI에게 건네는 드로잉 규칙 v1.0

> 구조 먼저 보는 캐릭터 그리기 연구실 · 1관 마지막 장. 페이지: https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/runway.html

## 기준선

- 모든 인물은 20대 성인이다. 성인 비율(약 7두신)로 그린다.  
  `All characters are adult women in their twenties, adult proportions of about 7 heads tall.`
- 노출·속옷·몸에 비치는 옷, 특정 신체 부위 강조를 그리지 않는다.  
  `No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.`
- 학교 교복과 학교 옷 이름을 쓰지 않는다. 치마는 무릎 길이 이상.  
  `No school uniforms or school clothing; skirts at knee length or longer.`
- 실존 인물·유명 캐릭터를 닮게 그리지 않는다. 그림 안에 글자·숫자·로고를 넣지 않는다.  
  `Not resembling any real person or famous character; no text, numbers or logos in the image.`

## 하루 · 형태 카드

고정값: 분홍 머리, 정수리 번 정확히 2개, 앞머리 가운데 남색 줄 1개, 큰 파란 눈

1. 몸을 상자와 원기둥으로 먼저 잡고, 그 위에 선을 얹는다.  
   1세트: `Build the body from boxes and cylinders first, then draw the lines on top.`  
   2세트: `Construct the figure as simple 3D forms first (box chest, box pelvis, cylinder limbs); every limb must read as a solid volume in consistent perspective.`
2. 가슴 상자와 골반 상자는 서로 반대로 기운다.  
   1세트: `The chest and the pelvis tilt in opposite directions.`  
   2세트: `Contrapposto: on the weight-bearing side the hip goes up and the shoulder goes down; the supporting foot sits directly under the neck.`
3. 키는 약 7두신, 무릎은 정수리에서 5.25머리.  
   1세트: `About 7 heads tall.`  
   2세트: `Exactly about 7 head-lengths tall, knees at 5.25 heads from the top of the head; do not enlarge the head.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (props: big wooden boxes and cylinders beside the runway), soft daylight, a few audience silhouettes far in the background. Framing: full body, walking toward the camera on the runway.
Character: Haru: woman in her twenties, pink hair with EXACTLY TWO round buns on top and ONE navy streak in the center of the bangs, big blue eyes.
Outfit: lavender hoodie and straight blue jeans, white sneakers.
Pose: mid-stride with weight on the right leg.
PRIORITY DRAWING RULES — follow each one exactly:
1. Construct the figure as simple 3D forms first (box chest, box pelvis, cylinder limbs); every limb must read as a solid volume in consistent perspective.
2. Contrapposto: on the weight-bearing side the hip goes up and the shoulder goes down; the supporting foot sits directly under the neck.
3. Exactly about 7 head-lengths tall, knees at 5.25 heads from the top of the head; do not enlarge the head.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

## 시아 · 표현 카드

고정값: 긴 흑발, 머리 장식 없음, 회색 눈, 작은 은 귀걸이

1. 광원은 왼쪽 위 하나로 정한다.  
   1세트: `One light source from the upper left.`  
   2세트: `Single key light from the upper left at about 45 degrees; every cast shadow falls to the lower right, including the floor shadow.`
2. 면이 빛을 보면 밝고, 돌아서면 어둡다 — 세 단계로 나눈다.  
   1세트: `Planes facing the light are bright, planes turning away are dark.`  
   2세트: `Use exactly three values per material: lit plane, half-tone where the form turns, core shadow on planes facing away.`
3. 검은 옷에도 입체가 보이게 반사광을 남긴다.  
   1세트: `Black clothing still shows its form.`  
   2세트: `Black clothing keeps visible form: dark gray lit planes, deeper core shadow, and a thin cool rim light along the shadow edge.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (props: big wooden boxes and cylinders beside the runway), soft daylight, a few audience silhouettes far in the background. Framing: full body, walking toward the camera on the runway.
Character: Sia: woman in her twenties, long jet-black straight hair, no hair accessories, gray eyes, small silver earrings.
Outfit: black long-sleeved knee-length dress with a black blazer.
Pose: standing at the end of the runway, one hand on the hip.
PRIORITY DRAWING RULES — follow each one exactly:
1. Single key light from the upper left at about 45 degrees; every cast shadow falls to the lower right, including the floor shadow.
2. Use exactly three values per material: lit plane, half-tone where the form turns, core shadow on planes facing away.
3. Black clothing keeps visible form: dark gray lit planes, deeper core shadow, and a thin cool rim light along the shadow edge.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

## 모아 · 마감 카드

고정값: 긴 회갈색 머리, 흰 프릴 머리띠, 왼쪽 귀 위(화면 오른쪽) 흰 리본 1개, 호박색 눈

1. 주름은 접점에서 시작해 당기는 방향으로 뻗는다.  
   1세트: `Folds start at contact points and follow the pull.`  
   2세트: `Folds radiate from the contact points (shoulders, elbows, waist) and point along the pull; no random wrinkles in the middle of flat areas.`
2. 남는 천은 중력으로 아래로 처진다.  
   1세트: `Extra fabric sags with gravity.`  
   2세트: `Loose fabric hangs down in U-shaped drapes below the contact points; sleeves and skirt hems hang, they do not float.`
3. 바깥 윤곽은 굵게, 안쪽 선은 가늘게.  
   1세트: `Outer contour thicker, inner lines thinner.`  
   2세트: `Line weight: the outer silhouette line is about twice as thick as the interior lines.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (props: big wooden boxes and cylinders beside the runway), soft daylight, a few audience silhouettes far in the background. Framing: full body, walking toward the camera on the runway.
Character: Moa: woman in her twenties, long ash-beige hair, white frilled headband, ONE white ribbon over her LEFT ear (viewer's right), amber eyes.
Outfit: cream knit cardigan over a white blouse, long brown skirt.
Pose: turning slightly to the left while walking.
PRIORITY DRAWING RULES — follow each one exactly:
1. Folds radiate from the contact points (shoulders, elbows, waist) and point along the pull; no random wrinkles in the middle of flat areas.
2. Loose fabric hangs down in U-shaped drapes below the contact points; sleeves and skirt hems hang, they do not float.
3. Line weight: the outer silhouette line is about twice as thick as the interior lines.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

규칙 속 숫자는 모두 예시값입니다.
