# -*- coding: utf-8 -*-
"""구조 분해 페이지의 자료. 좌표는 600×900 그림에서 눈으로 짚은 위치이고, 비율과 각도는 이 좌표로 계산한다."""
import math
def D(a, b): return math.hypot(a[0]-b[0], a[1]-b[1])
def tilt(a, b):
    t = math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])); return "거의 수평" if abs(t) < 1.5 else f"{abs(t):.0f}°, 화면 {'오른쪽' if t > 0 else '왼쪽'}이 낮음"
HARU = "Haru, an adult woman in her twenties, long straight pink hair with navy streaks, one thick navy streak down the center of the bangs, two round hair buns, blue eyes"
SIA = "Sia, an adult woman in her twenties, long straight jet-black hair, gray eyes, small silver drop earrings"
MOA = "Moa, an adult woman in her twenties, long wavy ash-beige hair, white frilled headband, white ribbon over her LEFT ear (viewer's right), amber eyes"
DOC = "the Professor, an adult man in his thirties, spiky charcoal hair with a white streak at the front, very thick black eyebrows, teal rectangular glasses"
TEA = "the Art Teacher, an adult woman in her late thirties, chin-length dark navy bob, a small yellow pencil-shaped hairpin on the viewer's right, calm narrow eyes"
def P(c,*d,w=5): return [("path",q,c,w) for q in d]
def L(c,*p,w=3): return [("line",list(q),c,w) for q in p]
def dots(c,r,*p): return [("dot",q,c,r) for q in p]
def cir(cx,cy,r,c="T"): return P(c,f"M{cx-r},{cy} a{r},{r} 0 1,0 {2*r},0 a{r},{r} 0 1,0 {-2*r},0")
def ew(p): return max(x for x,_ in p)-min(x for x,_ in p)
def eh(p): return max(y for _,y in p)-min(y for _,y in p)
def face_o(cx,top,eye,hw,chin,cc=None):
    k=cx if cc is None else cc
    return P("out",f"M{cx},{top} C{cx-hw*.8:g},{top} {cx-hw-8},{eye-90} {cx-hw},{eye} C{cx-hw+3},{eye+(chin-eye)*.5:g} {k-hw*.6:g},{chin-28} {k},{chin} C{k+hw*.6:g},{chin-28} {cx+hw-3},{eye+(chin-eye)*.5:g} {cx+hw},{eye} C{cx+hw+8},{eye-90} {cx+hw*.8:g},{top} {cx},{top}Z",w=3)
FT="구조 분해 방식은 18편 포즈 구조도에서 이어졌습니다. 자리는 자동 추출이 아니라 그림을 보고 직접 짚었습니다."
APR=", wearing a black dress with a white frilled apron and a gray bow";HOOD=", wearing a lavender hoodie and a white lab coat";CARD=", wearing a camel cardigan over a white blouse with a plaid bow"
def wig(who,style,eyes): return who.split(", an adult")[0]+", an adult woman in her twenties; HAIRSTYLE CHANGE (a wig, ignore the hairstyle of the reference): "+style+"; "+eyes+" eyes"
def hx(*ps): return [("poly",p,"eye",.16) for p in ps]
def br(a,b): return f"{abs(math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))):.0f}°"
CLOSE="Framing: close-up portrait, the head fills most of the picture, cropped at the upper chest; not a full-body picture."
UP="Framing: upper body from the top of the head to the waist, the figure fills the picture; not a full-body picture."
FULL="Framing: full body, head to toe inside the frame, front view."
FACE_EN="It is a facial expression map: red lines = eyebrows, blue shapes = eyes with filled blue irises, orange shape = mouth, golden dots = sweat drops, golden lines = tears, magenta lines = symbols such as blush, gloom or trembling, golden arrow = gaze direction, green = glasses, yellow = the character's right arm and hand, red limb with dots = left arm and hand, teal = face center and eye level, gray = outlines."

def pol(c,o,*ps): return [("poly",list(p),c,o) for p in ps]
def tube(a,b,r1,r2,c):
    t=math.atan2(b[1]-a[1],b[0]-a[0])+math.pi/2; x,y=math.cos(t),math.sin(t)
    return [("poly",[(a[0]+x*r1,a[1]+y*r1),(b[0]+x*r2,b[1]+y*r2),(b[0]-x*r2,b[1]-y*r2),(a[0]-x*r1,a[1]-y*r1)],c,.16)]
def ov(cx,cy,rx,ry,c,w=5): return P(c,f"M{cx-rx},{cy} a{rx},{ry} 0 1,0 {2*rx},0 a{rx},{ry} 0 1,0 {-2*rx},0",w=w)
def ar(a,b): return [("line",[a,b],"sun",7,"",True)]
CREDIT="구조 분해 방식은 18편 포즈 구조도에서 이어졌습니다. 자리는 그림을 보고 직접 짚었습니다."

META = dict(repo="adminmrobo-structure_first_drawing_lab", series="구조 먼저 보는 캐릭터 그리기 연구실", short="첫 편", h1="구조 분해 — 상자, 빛, 주름을 다시 꺼낸다",
 desc="완성 그림 6장에서 몸의 상자와 원기둥, 빛과 그림자, 옷의 주름을 꺼내고 다시 만듭니다.",
 lead="이 연구실은 몸을 상자와 원기둥으로 보는 일에서 시작했습니다. 완성된 그림을 다시 상자로 되돌리고, 그 위에 빛과 주름을 하나씩 얹어 봅니다.",
 how="그림마다 완성 그림, 구조만, 겹쳐 보기를 나란히 놓았습니다. 색 도형은 몸의 상자와 원기둥, 금색 화살표는 빛이나 바람, 짙은 회색은 그림자, 빨간 점은 옷이 걸리는 곳입니다.",
 note="옷에 가린 팔꿈치, 골반, 무릎은 옷의 모양으로 짐작했습니다.",
 key=[("T","가슴과 골반 상자"),("RA","오른팔"),("LA","왼팔"),("RL","오른다리"),("LL","왼다리"),("sun","빛·바람"),("sh","그림자"),("con","옷이 걸리는 곳"),("ten","당겨진 주름"),("fold","늘어진 천")],
 guide_en="It is a body, light and cloth map: gray oval = head, green = ribcage and pelvis or shoulders and hips, yellow = the character's right arm, red limb = left arm, purple = right leg, blue limb = left leg, golden arrow = direction of light or wind, dark gray shapes = shadows, red dots = points where the cloth hangs or is held, orange lines = tension folds, thin blue curves = hanging or flowing cloth.",foot=CREDIT)
def ring(*p): return [("path",f"M{x-r},{y} Q{x},{y+r*.7:g} {x+r},{y}",c,4) for x,y,r,c in p]
v1=[("ell",300,118,52,74)]+pol("T",.18,[(232,215),(378,215),(368,350),(248,350)],[(252,385),(376,385),(382,475),(242,475)])+tube((232,235),(155,300),24,22,"RA")+tube((155,300),(245,385),22,16,"RA")+tube((378,235),(398,340),24,20,"LA")+tube((398,340),(415,490),20,14,"LA")+tube((282,475),(252,645),36,28,"RL")+tube((252,645),(243,775),28,20,"RL")+tube((345,475),(355,645),36,28,"LL")+tube((355,645),(364,778),28,20,"LL")+ring((272,540,34,"RL"),(250,690,25,"RL"),(350,540,34,"LL"),(360,690,25,"LL"))+pol("sh",.25,[(268,862),(300,815),(440,770),(590,745),(600,772),(440,850)])
JJ=dict(neck=(303,178),Rs=(235,205),Ls=(372,205),Re=(175,288),Rw=(282,335),Le=(390,300),Lw=(410,465),Rh=(278,330),Lh=(358,330),Rk=(272,590),Lk=(338,590),Ra=(272,840),La=(342,835))
v2=pol("sh",.3,[(0,805),(150,805),(255,835),(270,875),(0,868)],[(272,315),(238,340),(152,745),(240,768)],[(190,215),(172,288),(215,360),(240,320)])+[("body",JJ,(302,98,50,68),0)]+ar((585,90),(440,190))
JJ3=dict(JJ,neck=(303,170),Rs=(235,196),Ls=(372,196),Re=(175,278),Rw=(290,325),Le=(390,290),Lw=(412,445),Rh=(278,320),Lh=(358,320),Rk=(270,550),Lk=(335,555),Ra=(262,755),La=(325,765))
v3=[("body",JJ3,(300,90,50,68),0)]+pol("sh",.3,[(235,862),(330,845),(560,836),(565,850),(450,872),(300,880)])+L("con",[(255,812),(255,858)],[(335,822),(335,858)],w=4)+ar((30,70),(180,170))
v4=[("body",dict(neck=(298,225),Rs=(258,240),Ls=(345,240),Re=(248,135),Rw=(295,42),Le=(370,140),Lw=(358,45),Rh=(240,445),Lh=(318,445),Rk=(252,610),Ra=(260,770),Lk=(332,620),La=(350,785)),(300,160,46,62),0)]+dots("con",9,(262,232),(348,232),(325,32))+P("ten","M255,300 L262,245 M280,320 L268,250 M325,310 L345,245 M310,430 L340,260",w=5)+P("fold","M250,260 Q225,400 128,575 M352,255 Q395,420 475,520 L412,600 M340,290 Q360,450 412,600",w=5)
v5=L("out",[(0,500),(600,605)],[(0,430),(210,470)],[(400,500),(600,545)],[(65,440),(65,330),(600,385)],w=4)+[("body",dict(neck=(310,228),Rs=(242,252),Ls=(385,252),Re=(238,360),Rw=(258,455),Le=(372,360),Lw=(300,460),Rh=(262,470),Lh=(350,470),Rk=(238,540),Lk=(290,542),Ra=(238,735),La=(278,745)),(310,145,62,82),0)]+dots("con",8,(262,500),(352,508),(275,482))+P("fold","M205,470 Q200,520 180,555 M395,470 Q410,520 420,560 M255,500 Q300,530 370,515",w=5)+pol("sh",.24,[(150,585),(500,640),(540,790),(330,745),(160,680)])+ar((60,60),(170,170))
v6=[("body",dict(neck=(295,188),Rs=(262,215),Ls=(320,215),Le=(322,320),Lw=(306,480),Rh=(240,335),Lh=(300,330),Rk=(205,560),Ra=(152,800),Lk=(345,560),La=(432,770)),(286,125,52,64),0)]+dots("con",8,(228,325),(298,322),(300,72))+P("fold","M310,80 Q430,170 535,240 M330,150 Q420,250 520,300 M330,190 Q420,290 480,335","M345,370 Q450,365 552,390 M345,390 Q400,430 470,465","M298,335 Q420,480 580,540 M280,340 Q340,600 480,770 M230,340 Q180,550 135,745",w=5)+ar((25,300),(175,300))
CO=", wearing a gray knit top, blue jeans, white sneakers and a long open white lab coat"
def it(id,img,name,lead,frm,s,n,pr,fix,to,who,ref,why,**k): return dict(id=id,key="st00_"+id,img=img,name=name,lead=lead,**{"from":frm},s=s,n=n,pr=pr,fix=fix,to=to,who=who,ref=ref,fr="Framing: full body, head to toe inside the frame.",why=why,**k)
ITEMS=[
it("box","p1_try_step2","서 있는 하루 — 상자 두 개와 원기둥 여덟 개","가운과 후드를 벗겨 내면 가슴 상자와 골반 상자가 남습니다.",("01_structure.html","1부"),v1,
 [("가슴 상자 : 골반 상자의 높이",f"{(350-215)/(475-385):.1f} : 1",""),("키 ÷ 머리 높이",f"{(870-45)/(192-44):.1f}배","성인 만화 비율입니다."),("원기둥의 테","아래로 볼록","카메라가 가슴 높이라 다리를 내려다봅니다.")],
 [("몸통","가슴과 골반을 상자 두 개로 봅니다.","Body: ribcage box and pelvis box stacked with a small gap at the waist, both facing the viewer."),("팔다리","둥근 원기둥이라 테가 휩니다.","Limbs: arms and legs are cylinders; cuffs and hems curve around them like rings."),("자세","오른손을 허리에 올립니다.","Pose: right hand on the hip, left arm relaxed, weight on both feet, slight three-quarter view.")],
 ("가운이 넓어 골반의 자리가 잘 보이지 않습니다.","The coat is open wide so the waist and the pelvis can be clearly seen."),
 "시아로 옮기기",SIA+CO,"sia_anime_base.png","가운을 열면 골반 상자의 방향이 읽히는지 봅니다."),
it("light","p2_ex1_right","오른쪽에서 빛을 받은 시아 — 그림자가 한쪽으로 간다","몸의 그늘과 바닥 그림자가 모두 왼쪽에 있습니다.",("02_light.html","2부"),v2,
 [("바닥 그림자의 방향","화면 왼쪽","화면 밖까지 이어집니다."),("그늘의 자리","소매, 치마의 왼쪽",""),("빛의 높이","낮음","그림자가 길면 빛이 낮습니다.")],
 [("빛","오른쪽 위에서 옵니다.","Light: one key light from the viewer's right, slightly above."),("몸","왼쪽 면이 어둡습니다.","Form shadow: the left side of the sleeve, coat and legs is in shadow with a clear edge."),("바닥","그림자가 왼쪽으로 길게 갑니다.","Cast shadow: one long shadow stretches from the feet to the viewer's left.")],
 ("검은 옷이라 몸의 그늘이 잘 보이지 않습니다.","The clothes are light colored so the form shadow is easy to see."),
 "하루로 옮기기",HARU+HOOD+", jeans and lavender sneakers","haru_anime_base.png","밝은 옷을 입으면 같은 빛이 더 또렷한지 봅니다."),
it("jump","p2_ex2_jump","뛰어오른 시아 — 그림자가 발에서 떨어진다","발과 그림자 사이의 틈이 몸이 떠 있다는 표시입니다.",("02_light.html","2부"),v3,
 [("발과 그림자의 틈 ÷ 머리 높이",f"{(858-820)/136:.2f}배","화면에서 잰 값입니다."),("그림자의 너비 ÷ 키",f"{(565-235)/(820-22):.2f}배",""),("그림자의 가장자리","흐림","떨어질수록 흐려집니다.")],
 [("발","두 발이 모두 바닥에서 떨어집니다.","Feet: both feet are off the ground, toes pointing slightly down."),("그림자","발과 떨어진 곳에 흐리게 둡니다.","Shadow: a soft blurry oval shadow on the floor, separated from the shoes by a clear gap."),("빛","왼쪽 위에서 옵니다.","Light: from the upper left, so the shadow shifts toward the viewer's right.")],
 ("치마와 머리카락이 그대로 내려와 뛰는 느낌이 약합니다.","Hair and skirt lift upward slightly from the jump."),
 "모아로 옮기기",MOA+CARD+", a long brown skirt, white socks and brown loafers","moa_anime_base.png","머리카락과 치마까지 들리면 뛰는 순간으로 보이는지 봅니다."),
it("reach","p3_haru_arms_up","기지개 켜는 하루 — 어깨에서 천이 당겨진다","팔을 올리면 옷이 어깨에 걸려 위로 끌려 올라갑니다.",("03_folds.html","3부"),v4,
 [("옷이 걸린 곳","세 군데","두 어깨와 맞잡은 손입니다."),("가운 밑단의 너비 ÷ 어깨 너비",f"{(475-120)/(345-258):.1f}배","팔을 올리자 옆으로 퍼졌습니다."),("팔꿈치의 자리","머리 옆","")],
 [("자세","두 손을 머리 위에서 맞잡습니다.","Pose: both arms stretched up, hands clasped above the head."),("당김","주름이 어깨로 모입니다.","Tension: folds run diagonally from the chest up to each shoulder."),("늘어짐","가운 자락이 아래로 퍼집니다.","Hang: the open coat spreads outward and hangs in long smooth curves on both sides.")],
 ("후드의 배 부분이 그대로라 위로 끌려 올라간 느낌이 없습니다.","The hem of the knit top is pulled up a little, still covering the waist."),
 "시아로 옮기기",SIA+CO,"sia_anime_base.png","당기는 주름이 어깨까지 이어지는지 봅니다."),
it("bench","p3_moa_sit_bench","벤치에 앉은 모아 — 눌린 곳과 꺾인 곳","몸이 닿은 자리에서 천이 눌리고 무릎에서 꺾입니다.",("03_folds.html","3부"),v5,
 [("몸이 닿은 곳","엉덩이와 허벅지","빨간 점입니다."),("허벅지의 보이는 길이 ÷ 정강이",f"{math.hypot(24,70)/math.hypot(0,195):.2f}배","앞을 보고 앉아 짧아졌습니다."),("벤치의 기울기",tilt((0,500),(600,605)),"")],
 [("자세","두 손을 무릎 위에 모읍니다.","Pose: sitting on a stone bench facing the viewer, knees together, both hands resting on the lap."),("다리","허벅지는 짧게, 정강이는 길게 보입니다.","Legs: thighs strongly foreshortened, shins hanging straight down."),("그림자","벤치 밑이 가장 어둡습니다.","Shadow: the darkest shadow is under the bench seat.")],
 ("손과 치마가 겹쳐 엉덩이가 어디에 닿는지 보이지 않습니다.","The place where the hips press on the bench is visible, with short compressed folds at the bend of the hips."),
 "하루로 옮기기",HARU+HOOD+", jeans and lavender sneakers","haru_anime_base.png","청바지를 입으면 꺾인 주름이 더 잘 보이는지 봅니다.",bg="Background: a park in autumn with a stone bench."),
it("wind","p3_sia_walk_wind","바람 속의 시아 — 모두 같은 쪽으로 날린다","머리카락, 끈, 치마가 걸린 곳은 달라도 날리는 쪽은 같습니다.",("03_folds.html","3부"),v6,
 [("날리는 방향","화면 오른쪽","바람은 왼쪽에서 옵니다."),("치마가 날린 거리 ÷ 몸 너비",f"{(580-300)/(300-228):.1f}배",""),("걸린 곳","허리와 정수리","여기서부터 천과 머리카락이 흐릅니다.")],
 [("바람","왼쪽에서 오른쪽으로 붑니다.","Wind: strong wind from the viewer's left to right."),("흐름","모두 같은 쪽으로 날립니다.","Flow: hair, apron ribbon and long skirt all stream toward the viewer's right, starting from the crown and the waist."),("앞쪽","바람을 맞는 쪽 천은 몸에 붙습니다.","Front side: the cloth on the windward side is pressed flat against the legs. She walks toward the viewer's left, side view.")],
 ("머리띠처럼 가벼운 끈과 무거운 치마가 같은 세기로 날립니다.","Light ribbons fly almost horizontally, the heavy skirt lifts less."),
 "모아로 옮기기",MOA+CARD+", a white apron tied with a long ribbon at the back, a long brown skirt, white socks and brown loafers","moa_anime_base.png","가벼운 것과 무거운 것의 차이가 나오는지 봅니다.",bg="Background: a pale blue windy sky and light ground."),
]
ITEMS[-1]["fix"]=("얇은 끈과 무거운 치마가 같은 세기로 날립니다.",ITEMS[-1]["fix"][1])

# 결과
_F={'box': ('B', '가운을 열자 허리와 골반이 보입니다. B는 가슴과 골반의 자리가 구조도와 거의 겹칩니다. A는 ‘상자 두 개를 틈을 두고 쌓는다’는 문장을 옷에 그대로 적용해 니트가 두 조각으로 나뉘었습니다. 구조를 설명하는 말이 옷의 모양으로 읽힌 것입니다.'), 'light': ('=', '밝은 옷을 입으니 몸의 왼쪽 면에 생긴 그늘이 또렷합니다. 두 그림 모두 바닥 그림자가 화면 왼쪽으로 길게 뻗었습니다. 그림자의 자리는 B가 구조도에 더 가깝습니다.'), 'jump': ('=', '머리카락과 치마가 들리고 발과 그림자 사이에 틈이 생겨 뛰는 순간으로 보입니다. 두 그림의 그림자 자리도 비슷합니다. 허리에 올린 손까지 두 그림에서 같았습니다.'), 'reach': ('=', '주름이 가슴에서 두 어깨로 비스듬히 모이고, 니트 밑단이 조금 올라가 당겨진 느낌이 납니다. 두 그림 모두 가운 자락이 양옆으로 퍼졌습니다. 몸을 살짝 기울인 원래 자세는 두 그림 모두 곧게 펴졌습니다.'), 'bench': ('B', '청바지를 입으니 골반과 무릎에서 꺾인 주름이 보입니다. B는 비스듬한 벤치의 선이 구조도와 겹치고 등받이도 있습니다. A는 벤치가 정면으로 놓였고 등받이가 없습니다.'), 'wind': ('=', '가벼운 끈은 거의 옆으로 눕고 무거운 치마는 덜 들려, 무게의 차이가 보입니다. 두 그림 모두 머리카락, 끈, 치마가 같은 쪽으로 날립니다.')}
for _i in ITEMS: _i["res"]=_F[_i["id"]]
META["found"]=['여섯 장을 견주어 보니', '빛, 그림자, 바람처럼 방향을 말로 적을 수 있는 것은 문장만으로도 잘 나왔습니다.', '몸을 상자로 설명하는 말은 조심해야 합니다. 문장만 넣은 그림에서는 상자 두 개가 옷 두 조각이 되었습니다. 상자는 말로 적기보다 그림으로 보여 주는 편이 안전합니다.', '비스듬한 벤치처럼 배경의 각도가 필요한 장면은 구조도를 넣은 쪽이 정확했습니다.', '한 문장에 한 번씩만 만들어 본 결과입니다. 다시 만들면 달라질 수 있습니다.']
