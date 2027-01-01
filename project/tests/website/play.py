import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');ROOT=ROOT.rstrip('/')+'/'
from playwright.sync_api import sync_playwright
J="(v)=>{const l=document.querySelector('#lv');l.value=v;l.dispatchEvent(new Event('change',{bubbles:true}))}"
CL="(s)=>document.querySelector(s).dispatchEvent(new MouseEvent('click',{bubbles:true}))"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def pg(g,lv,**k):
        q=b.new_page(viewport={'width':390,'height':844},**k);q.er=[];q.on('pageerror',lambda e:q.er.append(str(e)));q.goto(f'file://{ROOT}build/guides/{g}.html');q.evaluate(J,lv);return q
    for lv in(3,17,35,60,90):
        q=pg('shadow',lv);q.evaluate(CL,'#mhq')
        for k in range(40):
            if 'Beaten' in q.inner_text('#tbm') or 'died' in q.inner_text('#tbm'):break
            q.evaluate(CL,'#tbg');y=q.evaluate("()=>{const g=document.querySelector('#tbz circle[fill=\"#ffe14d\"]');return g?g.getAttribute('cx')+','+g.getAttribute('cy'):null}");pk=q.evaluate("()=>document.querySelector('#tbk .pk')?.dataset.k")
            q.evaluate(CL,f'#tbp [data-p="{y}"]' if y else f'#tbk [data-k={pk}]' if pk else '#tbw')
        print('trap',lv,q.inner_text('#tbm'),q.er)
    for lv in(5,30,80):
        q=pg('duelist',lv);q.evaluate(CL,'#mhq')
        for r in range(2):
            for k in range(20):
                if 'All gone' in q.inner_text('#crm'):break
                q.evaluate(CL,'#crg');q.evaluate("()=>{const c=document.querySelector('#crx circle'),x=(+c.getAttribute('cx')).toFixed(1),y=(+c.getAttribute('cy')).toFixed(1);[...document.querySelectorAll('.cre[data-i]')].find(e=>e.getAttribute('transform')===`translate(${x} ${y})`).dispatchEvent(new MouseEvent('click',{bubbles:true}))}")
            print('chain',lv,q.inner_text('#crm'),q.er);q.evaluate(CL,'#crn')
    for lv in(3,10,18,30,48,60,90):
        q=pg('dagger',lv,reduced_motion='reduce');q.evaluate(CL,'#mhq');q.evaluate(CL,'#bcg')
        for k in range(30):
            if 'right the first' in q.inner_text('#bcm'):break
            q.evaluate("()=>{const w=document.querySelector('#bcc svg').style.color;const b=[...document.querySelectorAll('#bck button')].find(b=>b.style.borderColor===w);b.click()}")
        print('clock calm',lv,q.inner_text('#bcm'),q.er)
    q=pg('dagger',60);q.evaluate(CL,'#mhq');q.evaluate("()=>document.querySelector('[data-sp=\"2\"]').click()");q.evaluate(CL,'#bcg')
    import time
    for k in range(400):
        t=q.evaluate("""()=>{const s=document.querySelector('#bcc svg');if(!s)return 'end';const a=+document.querySelector('#bch').style.transform.replace(/[^0-9.]/g,''),g=[...document.querySelectorAll('#bcn>g')],i=g.findIndex(x=>x.querySelector('circle').getAttribute('r')==='27');if(i<0)return;const n=g.length,w=(i+1)/(n+1)*360;if(a>w-4){[...document.querySelectorAll('#bck button')].find(b=>b.style.borderColor===s.style.color).click()}}""")
        if t=='end':break
        time.sleep(.03)
    print('clock fast',q.inner_text('#bcm'),q.er)
    for lv,e in((20,'b'),(50,'b'),(70,'b'),(70,'e'),(70,'s')):
        q=pg('witch',lv);
        if lv>65:q.evaluate("(e)=>{document.querySelector('#pl').click();document.querySelector(`#plan [data-end=${e}]`).click();document.querySelector('#plan form button').click()}",e)
        q.evaluate(CL,'#n3');q.evaluate(CL,'#sg6');t=[]
        while q.evaluate("()=>{const c=document.querySelector('.lu1.nxt input');if(c){c.click();return 1}}"):t.append(q.inner_text('.lug').strip())
        q.wait_for_timeout(200);print('army',lv,e,t,q.er,q.evaluate("()=>document.querySelector('#lar')?.innerText.includes('undefined')"))
    for g in('shadow','dagger','witch','duelist'):
        q=pg(g,40)
        for i in range(6):q.evaluate(CL,'#n2');q.evaluate(CL,'#fs1');q.evaluate(CL,f'#ab [data-b="{i}"]')
        q.evaluate(CL,'#ab [data-bz]');print(g,'bosses',q.evaluate("()=>document.querySelectorAll('#trail [data-bo]').length"),q.er)
