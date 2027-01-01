"""옷 가까이 보기 15장: 받은 그림 위에 겹치는 가이드 선(600×400 좌표). python3 build/guide_closeup.py"""
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T,M,D='#0b8f8a','#b5179e','#e0322c'
def p(d,c,w=3.2,dash=''): return f'<path d="{d}" fill="none" stroke="#fff" stroke-opacity=".85" stroke-width="{w+3}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{dash}/>'
def ring(x0,x1,y,d=13): return p(f'M{x0} {y} Q{(x0+x1)/2} {y+2*d} {x1} {y}',T)
def dot(x,y): return f'<circle cx="{x}" cy="{y}" r="7" fill="{D}" stroke="#fff" stroke-width="2.5"/>'
def fan(o,tips,c,b=.12):   # 한 점에서 퍼지는 주름. b는 굽은 정도
    s=''
    for x,y in tips:
        mx,my=(o[0]+x)/2,(o[1]+y)/2; s+=p(f'M{o[0]} {o[1]} Q{mx+(y-o[1])*b*(1 if x<o[0] else -1)*-1:.0f} {my-abs(x-o[0])*b:.0f} {x} {y}',c)
    return s+dot(*o)
def cur(L,c): return ''.join(p('M%d %d Q%d %d %d %d'%sum(q,()),c) for q in L)
def lin(L,c): return ''.join(p('M%d %d L%d %d'%sum(q,()),c) for q in L)+''.join(dot(*q[0]) for q in L)
G={
'gb_s1_1_moa_sleeve':ring(302,451,50)+ring(301,451,125)+ring(301,450,200)+ring(302,446,275)+ring(317,428,350,9),
'gb_s1_2_sia_cuff':ring(261,397,30)+ring(260,388,90)+ring(259,378,150)+ring(250,381,225,9)+ring(249,377,290,9),
'gb_s1_3_sia_collar':ring(178,422,45,17)+p('M160 95 Q300 190 440 95',T)+p('M160 95 Q166 82 178 78 M422 78 Q434 82 440 95',T),
'gb_s1_4_haru_coat_sleeve':ring(240,390,45)+ring(237,389,115)+ring(232,388,185)+ring(225,383,262),
'gb_s1_5_haru_jeans':ring(195,405,35)+ring(198,403,100)+ring(200,402,160,9)+ring(192,409,222,11)+ring(193,408,265,11),
'gb_s2_1_moa_shoulder':ring(80,352,330,12)+fan((238,68),[(128,190),(165,225),(205,190),(262,205),(310,240),(348,190)],M),
'gb_s2_2_sia_puff':ring(162,290,275,9)+fan((322,48),[(160,70),(172,118),(225,140),(282,150),(330,140)],M)+fan((222,192),[(170,165),(205,150),(262,160),(185,250),(252,235)],M,.05),
'gb_s2_3_sia_puff_back':ring(150,272,235,9)+fan((294,20),[(160,62),(178,112),(225,118),(262,122),(300,128)],M),
'gb_s2_4_haru_coat_shoulder':p('M229 318 C250 200 310 78 395 80 Q425 82 443 108',T,3.2,' stroke-dasharray="9 7"')+lin([((328,122),(290,226)),((347,102),(343,190)),((367,92),(403,240)),((418,85),(437,200))],M),
'gb_s2_5_haru_sneaker':p('M174 325 C178 280 235 258 300 258 C365 258 410 280 423 325',T,3.2,' stroke-dasharray="9 7"')+p('M152 298 C195 262 222 240 224 200 Q228 160 250 130',T,3.2,' stroke-dasharray="9 7"')+p('M446 298 C405 262 376 240 372 200 Q366 160 348 130',T,3.2,' stroke-dasharray="9 7"'),
'gb_s3_1_sia_armpit':''.join(p(f'M192 158 L{x} {y}',D) for x,y in((247,300),(292,322),(330,300),(344,268),(346,236)))+dot(192,158),
'gb_s3_2_moa_armpit':cur([((268,70),(258,165),(326,224)),((290,150),(312,218),(384,214)),((352,280),(318,318),(236,348))],M),
'gb_s3_3_haru_coat_armpit':''.join(p(f'M460 112 L{x} {y}',D) for x,y in((240,214),(215,300),(300,352),(350,372),(398,258)))+dot(460,112),
'gb_s3_4_haru_hoodie_armpit':cur([((412,122),(375,120),(328,130)),((408,135),(345,205),(228,222)),((396,190),(335,290),(205,318))],M)+dot(416,122),
'gb_s3_5_moa_neck':p('M152 62 Q205 140 335 168',T)+lin([((230,142),(296,158)),((222,158),(312,180)),((213,176),(296,212))],D)}
if __name__=='__main__':
    for k,s in G.items(): open(f'{R}/assets/guide/{k}_on.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400" width="600" height="400">{s}</svg>')
    print(len(G))
