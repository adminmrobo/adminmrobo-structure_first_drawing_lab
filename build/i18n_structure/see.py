import asyncio,os,sys,glob,re
from playwright.async_api import async_playwright
LS=sys.argv[1:]; rs=sorted({f.split('__')[0] for f in os.listdir('/home/claude/w/tr') if '__s.html' in f})
JS="""()=>{const W=innerWidth,o=[];document.querySelectorAll('.sd *,.sd-nav,main *,section *,header *').forEach(e=>{const r=e.getBoundingClientRect();if(e.closest('svg')&&e.tagName!='svg')return;if(r.width&&r.right>W+2&&!e.closest('nav,pre,.tb,table'))o.push(e.tagName+'.'+(e.className.baseVal??e.className)+':'+(e.textContent||'').trim().slice(0,30))});
const clip=[...document.querySelectorAll('a,button,b,span,small,td')].filter(e=>e.scrollWidth>e.clientWidth+3&&e.clientWidth>0&&getComputedStyle(e).overflow!='visible'&&!e.closest('nav')).length;
const vis=document.body.innerText.replace(/한국어/g,'').match(/[가-힣]+/g);return [document.documentElement.scrollWidth-W,o.slice(0,3),clip,location.pathname.includes('structure')?(vis||[]).slice(0,5):[],[...document.images].filter(i=>i.complete&&!i.naturalWidth).length]}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(**({'executable_path':'/usr/bin/google-chrome'} if os.path.exists('/usr/bin/google-chrome') else {}),args=['--no-sandbox']); bad=n=0
        async def abort(r): await r.abort()
        for w in (390,1280):
            c=await b.new_context(viewport={'width':w,'height':900}); await c.route(re.compile('^https?://'),abort)
            q=await c.new_page(); er=[]; q.on('pageerror',lambda e:er.append(str(e)[:120]))
            for r in rs:
                for l in LS:
                    for f in ['index','structure']+(['structure_all'] if r.startswith('admin') else []):
                        er.clear(); await q.goto(f'file:///home/claude/{r}/{f}.{l}.html',wait_until='domcontentloaded'); await q.wait_for_timeout(120); x=await q.evaluate(JS); n+=1
                        if x[0]>1 or x[2] or x[3] or x[4] or er: bad+=1; print(w,r,f,l,x,er[:2])
        print('본 화면',n,'문제',bad); await b.close()
asyncio.run(main())
