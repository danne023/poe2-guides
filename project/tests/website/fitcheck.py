import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');ROOT=ROOT.rstrip('/')+'/'
import sys
from playwright.sync_api import sync_playwright
G=sys.argv[1].split(',');opt=sys.argv[2] if len(sys.argv)>2 else ''
W=[(280,653),(320,568),(360,740),(390,844),(844,390),(600,960),(768,1024),(1024,768),(1366,768),(1920,1080),(2560,1440),(3440,1440),(3840,2160)]
JS='''()=>{const w=innerWidth,o=[];document.querySelectorAll('body *').forEach(e=>{if(e.closest('svg')&&e.tagName!=='svg')return;const r=e.getBoundingClientRect();if(!r.width||!r.height)return;let p=e,sc=false;while(p=p.parentElement){const c=getComputedStyle(p);if(/auto|scroll|hidden|clip/.test(c.overflowX)&&p!==document.body){sc=true;break}}if(!sc&&(r.right>w+1||r.left<-1))o.push(e.tagName+'#'+e.id+'.'+(e.className.baseVal??e.className)+' '+Math.round(r.left)+'-'+Math.round(r.right));if(e.scrollWidth>e.clientWidth+2&&e.clientWidth>0&&getComputedStyle(e).overflowX==='visible'&&getComputedStyle(e).display!=='inline'&&/^(BUTTON|H1|H2|H3|H4|P|LI|SPAN|B|SMALL)$/.test(e.tagName))o.push('spill '+e.tagName+'#'+e.id+'.'+e.className+' "'+e.textContent.slice(0,24)+'" '+e.scrollWidth+'>'+e.clientWidth)});return[document.documentElement.scrollWidth-w,[...new Set(o)].slice(0,5)]}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for n in G:
        g=b.new_page();opt and g.add_init_script('localStorage.setItem("poe2look",'+repr(opt)+')');e=[];g.on('pageerror',lambda x:e.append(str(x)));g.goto(f'file://{ROOT}build/guides/{n}.html')
        g.evaluate("()=>{const l=document.querySelector('#lv');l.value=17;l.dispatchEvent(new Event('change',{bubbles:true}))}")
        for w,h in W:
            g.set_viewport_size({'width':w,'height':h});g.wait_for_timeout(60);bad=[]
            for v in range(6):
                if not g.locator(f'#n{v}').count():continue
                g.evaluate(f"document.querySelector('#n{v}').click()")
                for s in ([0,1,2,3,4,5,6] if v==3 else ['a','b'] if v==2 else [None]):
                    if s in('a','b'):g.evaluate("document.querySelector('#fs%d').click()"%(s=='b'))
                    elif s is not None:
                        if not g.locator(f'#sg{s}').count():continue
                        g.evaluate(f"document.querySelector('#sg{s}').click()")
                    r=g.evaluate(JS)
                    if r[0]>0 or r[1]:bad.append((v,s,r))
            print(n,w,h,'OK' if not bad else bad[:5])
        print(n,'errors',e)
