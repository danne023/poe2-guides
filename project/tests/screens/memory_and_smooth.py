import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(__file__)+'/../..');ROOT+='/'
from playwright.sync_api import sync_playwright
I="window.ovApi={send:()=>{},logOn:()=>Promise.resolve(true),scan:()=>Promise.resolve([]),file:()=>Promise.resolve(''),on:f=>window.__f=f};"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-gpu'])
    q=b.new_page(viewport={'width':1000,'height':760});q.add_init_script(I);q.goto('file://'+ROOT+'build/test-pages/dagger.html?s=a');q.evaluate("()=>{__f('mode','big');__f('start',{a:true});for(let i=0;i<30;i++)document.querySelector('#ov [data-o=lu]').click();document.querySelector('#ov [data-t=tree]').click();document.querySelector('#ov [data-o=tnew]').click()}")
    c=q.context.new_cdp_session(q);c.send('Performance.enable')
    def m():
        for _ in range(3):c.send('HeapProfiler.collectGarbage')
        d={x['name']:x['value'] for x in c.send('Performance.getMetrics')['metrics']};return round(d['JSHeapUsedSize']/1e6,1),int(d['Nodes']),int(d['JSEventListeners'])
    print(m())
    for _ in range(4):
        q.evaluate("()=>{for(let i=0;i<150;i++)for(const t of['now','tree','combo','boss','skills','gear'])document.querySelector('#ov [data-t='+t+']').click()}");q.wait_for_timeout(900);print(m())
    # smoothness
    fr=q.evaluate("""async()=>{const R={};const run=async(n,f)=>{const T=[];let l=performance.now(),on=true;const t=x=>{T.push(x-l);l=x;on&&requestAnimationFrame(t)};requestAnimationFrame(t);await f();on=false;T.shift();T.sort((a,b)=>a-b);R[n]=[T.length,+(T[T.length>>1]).toFixed(1),+(T[Math.floor(T.length*.95)]).toFixed(1)]};const W=ms=>new Promise(r=>setTimeout(r,ms)),c=s=>document.querySelector('#ov '+s).click();
     await run('tabs',async()=>{for(const t of['now','combo','skills','gear','boss','now']){c('[data-t='+t+']');await W(220)}});c('[data-t=tree]');await W(400);await run('map flight',async()=>{for(let i=0;i<4;i++){c('[data-o=whole]');await W(450);c('[data-o=aim]');await W(400)}});await run('take a point',async()=>{for(let i=0;i<6;i++){c('[data-o=next]');await W(450)}});return R}""");print('frames [count, middle ms, slow ms]',fr)
