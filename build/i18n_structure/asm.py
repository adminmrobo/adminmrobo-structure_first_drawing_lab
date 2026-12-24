"""번역 조각 → 언어팩 번역 기록 → 언어판 HTML → 20편 저장소. python3 asm.py [언어…]"""
import json,re,os,sys,glob,subprocess
LS=[a for a in sys.argv[1:] if len(a)==2] or ['en','zh','ja','ru','uz','vi']
os.chdir('/home/claude/w/tr'); import atoms; sys.argv=['x']; sys.path.insert(0,'langpack'); import langpack as P
U=atoms.units(); by={u['id']:u for u in U}
S={}; [S.update({a:(k,i) for i,a in json.load(open(f't/src_{k}.json')).items()}) for k in range(1,9)]
H=re.compile('[가-힣]'); HOME='/home/claude/'
for L in LS:
    O={k:json.load(open(f't/out_{L}_{k}.json')) for k in range(1,9)}; T={}
    for u in U:
        try: T[u['id']]=''.join((O[S[p][0]][S[p][1]] if k else p) for p,k in atoms.pieces(u['t']))
        except KeyError as e: print(L,'조각 없음',str(e)[:80])
    bad=P.absorb(L,T,set(by),by); print(L,'통과',len(by)-len(bad),'/',len(by))
    for k,v in list(bad.items())[:12]: print('  ',v,by[k]['t'][:90],'→',T.get(k,'')[:120])
rep=[r for r in P.merge('all') if r[0] in LS]; print('번역 없음',sum(r[2] for r in rep),'남은 한글',sum(r[3] for r in rep),[r for r in rep if r[2] or r[3]][:6])
WRAP=re.search(r'<style id="i18n-wrap">.*?</style>',open('/home/claude/drawing_lab_12/index.en.html').read(),re.S).group(0)
FX='<style id="i18n-structure">nav.top .links a{flex:none!important;white-space:nowrap}@media(max-width:860px){.cat summary{grid-template-columns:1fr!important}.cat summary>*{min-width:0}.cat .bar{grid-row:auto!important}.rec{text-align:left!important}}</style>'
rs=sorted({f.split('__')[0] for f in os.listdir('.') if '__s.html' in f}); FIRST='adminmrobo-structure_first_drawing_lab'
def has(r,f): return os.path.exists(HOME+r+'/'+f)
def loc(h,r,L):
    def one(m):
        q,u,a=m.groups(); g=re.match(r'https://adminmrobo\.github\.io/([\w-]+)/([\w/]+)\.html$',u)
        if g: R,f=g.groups(); pre=u[:-5]
        elif re.match(r'[\w/]+\.html$',u): R,f,pre=r,u[:-5],u[:-5]
        else: return m.group(0)
        ok=f in('structure','structure_all') or (R in rs and has(R,f'{f}.{L}.html'))
        return f'{q}{pre}.{L}.html{a}' if ok else m.group(0)
    return re.sub(r'(href=")([^"#?]+)([#?][^"]*)?(?=")',lambda m:one(type('M',(),{'groups':lambda s:(m[1],m[2],m[3] or ''),'group':lambda s,i:m[0]})()),h)
def put(src,r,name,L):
    h=open('dist/'+src+('' if L=='ko' else '.'+L)+'.html').read()
    h=h.replace(src,name).replace('dl_lang',KEY[r])
    if L!='ko':
        a,b=h.split('</head>',1); a=a.replace(f'/{name}.html"><meta name="twitter',f'/{name}.{L}.html"><meta name="twitter'); h=a+(WRAP if 'i18n-wrap' not in a else '')+FX+'</head>'+loc(b,r,L)
    open(f'{HOME}{r}/{name}'+('' if L=='ko' else '.'+L)+'.html','w').write(h)
KEY={r:re.search(r'"key": *"([^"]*)"',open(f'{HOME}{r}/index.en.html').read()).group(1) for r in rs}
for r in rs:
    for L in LS+['ko']:
        put(r+'__s',r,'structure',L)
        if r==FIRST: put('pgall__x',r,'structure_all',L)
        if L=='ko': continue
        m=open(f'dist/{r}__m.{L}.html').read(); n,k=[re.search(rf'<!-- structure:{x} -->.*?<!-- /structure:{x} -->',m,re.S).group(0) for x in('nav','link')]; k=loc(k,r,L).replace('</section>',FX.split('@media')[0]+'</style></section>')
        p=f'{HOME}{r}/index.{L}.html'; h=open(p).read(); h=re.sub(r'<!-- structure:(nav|link) -->.*?<!-- /structure:\1 -->','',h,flags=re.S)
        i=h.index('<div class="links">')+19; h=h[:i]+n+h[i:]; i=h.index('</header>',h.index('class="hero"'))+9; h=h[:i]+k+h[i:]; open(p,'w').write(h)
print('넣음',len(rs),LS)
