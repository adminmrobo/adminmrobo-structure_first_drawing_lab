import json,re
SPL=re.compile(r"""(<code\b.*?</code>|</?(?:span|small|i|em|div|br|button|input|summary|svg|p|li|u)\b[^>]*>|<a class=[^>]*>|(?<=</b>)(?=<)|(?<=</a>)(?=<a\b)|(?<=</a>) · (?=<a\b)|(?<=[.?!] )(?=<a href="[^"]*">[^<]*</a>\s*$)|(?<=^<b>더 또렷하게 만들 곳</b>)|(?<=^<b>더한 문장</b>)|&nbsp;)""",re.S)
ATTR=re.compile(r'(\s(?:title|aria-label|alt)=")([^"]*[가-힣][^"]*)(")')
H=re.compile('[가-힣]')
def units(): 
    U=json.load(open('langpack/work/units.json')); return U
def edge(s):
    """바깥을 감싼 태그와 공백을 떼어 (앞, 알맹이, 뒤)로"""
    a=b=''
    while True:
        m=re.match(r'(\s+|</(?:b|strong|a)>)',s)
        if m: a+=m.group(0); s=s[m.end():]; continue
        m=re.search(r'(\s+|<(?:b|strong|a)\b[^>]*>)$',s)
        if m: b=m.group(0)+b; s=s[:m.start()]; continue
        m=re.fullmatch(r'(<(b|strong|a)\b[^>]*>)((?:(?!</?\2\b).)*)(</\2>)',s,re.S)
        if m: a+=m.group(1); b=m.group(4)+b; s=m.group(3); continue
        o=re.match(r'<(b|strong|a)\b[^>]*>',s)
        if o and f'</{o.group(1)}>' not in s: a+=o.group(0); s=s[o.end():]; continue
        c=re.search(r'</(b|strong|a)>$',s)
        if c and not re.search(rf'<{c.group(1)}\b',s): b=c.group(0)+b; s=s[:c.start()]; continue
        return a,s,b
SEP=re.compile(r'( — | · |^\d+\. |: \d+쌍)')
def pieces(t):
    """[(원래 글 그대로, None) | (알맹이, 1)] 를 이으면 원문"""
    if len(t)>600 and t.startswith('Illustration'): return [(t,1)]
    out=[]
    for x in SPL.split(t):
        if not x: continue
        if not H.search(x): out.append((x,0)); continue
        if re.match(r'<code\b',x): out.append((x,1)); continue
        if x.startswith('<') and x.endswith('>') and x.count('<')==1:
            p=0
            for m in ATTR.finditer(x):
                out.append((x[p:m.start(2)],0)); out+=split2(m.group(2)); p=m.end(2)
            out.append((x[p:],0)); continue
        a,c,b=edge(x)
        if a: out.append((a,0))
        out+=split2(c)
        if b: out.append((b,0))
    return out
def split2(c):
    if '<' in c or len(c)>150 or re.search(r'[.?!]\s',c.rstrip()): 
        if ' — ' not in c or '<' in c: return [(c,1)]
    r=[]
    for y in SEP.split(c):
        if y: r.append((y,1 if H.search(y) else 0))
    return r
if __name__=='__main__':
    U=units(); A={}
    for u in U:
        P=pieces(u['t']); assert ''.join(p for p,_ in P)==u['t'],u['t'][:200]
        for p,k in P:
            if k: A.setdefault(p,len(A))
    print(len(A),sum(map(len,A))); json.dump(list(A),open('atoms.json','w'),ensure_ascii=False,indent=0)
    import random; random.seed(3); print(*random.sample(list(A),40),sep='\n'); print('---'); print(*sorted([a for a in A if '<' in a],key=len)[::12],sep='\n')
