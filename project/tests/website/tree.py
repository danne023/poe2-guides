import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');ROOT=ROOT.rstrip('/')+'/'
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for g,E in(('shadow','bs'),('dagger','bs'),('witch','bes'),('duelist','bes')):
        for e in E:
            q=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce');er=[];q.on('pageerror',lambda x:er.append(str(x)))
            q.goto(f'file://{ROOT}build/guides/{g}.html')
            q.evaluate("(a)=>localStorage.setItem(a[0]+'-path-v1',JSON.stringify({i:0,w:3,b:1,k:{end:[a[1],1],lv:[5,1],v10:[true,1],tq:[1,1]}}))",[g,e]);q.reload()
            r=q.evaluate("""()=>{const $=i=>document.getElementById(i),L=v=>{const l=$('lv');l.value=v;l.dispatchEvent(new Event('change',{bubbles:true}))},out=[];let n=0,mx=0,bo=0;
              for(const v of[5,12,17,25,35,48,60,66,75,88,100]){L(v);$('n3').click();$('sg1').click();
                for(let i=0;i<40;i++){const t=$('pcard').innerText;if(/No points left|finished/.test(t))break;const m=t.match(/You can take (\\d+) of/);mx=Math.max(mx,$('pcard').querySelectorAll('.stl li').length);if(/onus point/.test(t))bo++;
                  const bt=$('pn');if(!bt){out.push(v+' no button: '+t.slice(0,60));break}
                  if(m){const B=[...$('pcard').querySelectorAll('[data-s]')].filter(x=>+x.dataset.s<+m[1]);if(!B.length)break;B.pop().click()}else bt.click();n++}
                $('pall').click();$('pgo').click();const c=document.querySelectorAll('#map circle').length;if(c<3)out.push(v+' empty map');if(/NaN|undefined/.test($('g1').innerHTML))out.push(v+' NaN')}
              return{n,mx,bo,end:$('pcard').innerText.slice(0,90).replace(/\\n/g,' | '),out}}""")
            print(g,e,r,er)
            # undo, own points, look ahead
            r=q.evaluate("""()=>{const $=i=>document.getElementById(i);localStorage.clear();return 1}""");q.reload()
            r=q.evaluate("""()=>{const $=i=>document.getElementById(i),l=$('lv');l.value=30;l.dispatchEvent(new Event('change',{bubbles:true}));$('n3').click();$('sg1').click();$('qf').click();const a=$('pcard').innerText.slice(0,60);$('pu')?.click();const b=$('pcard').innerText.slice(0,60);$('lgm').click();const k=document.querySelectorAll('#legs li').length;document.querySelectorAll('#legs [data-g]')[6].click();const c=$('pcard').innerText.slice(0,60);$('pbk').click();$('pmk').click();const d=$('pcard').innerText.slice(0,40);$('mdone').click();return[a,b,k,c,d].map(x=>String(x).replace(/\\n/g,' | '))}""");print('   ',r,er)
