import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(__file__)+'/../..');ROOT+='/'
from playwright.sync_api import sync_playwright
import sys
I="window.__s=[];window.ovApi={send:(k,v)=>__s.push([k,v]),logOn:()=>Promise.resolve(true),scan:()=>Promise.resolve([]),file:()=>Promise.resolve(''),on:f=>window.__f=f};"
JS="""async([L,tabs])=>{const E=new Set(),q=s=>[...document.querySelectorAll(s)],c=document.querySelector('#ovh'),W=ms=>new Promise(r=>setTimeout(r,ms));let n=0;
 for(const l of L){__f('game',{t:'level',who:'Me',cls:CL,l});q('#ovb [data-p="1"]').forEach(b=>b.click());
  for(const t of tabs){document.querySelector('#ov [data-t='+t+']').click();const B=document.querySelector('#ovb'),O=document.querySelector('.otp')||B;
   if(B.scrollWidth>B.clientWidth+1||O.scrollWidth>O.clientWidth+1||document.querySelector('.oh').scrollWidth>innerWidth)E.add('wide '+t+' at '+l);
   if(/undefined|NaN|\\[object|null/.test(document.querySelector('#ov').textContent))E.add('word '+t+' at '+l+': '+document.querySelector('#ov').textContent.match(/.{30}(undefined|NaN|\\[object|null).{20}/)?.[0]);
   for(const e of q('#ovb [data-h],#ovb button,.oh button,.oh [data-h]')){if(e.disabled||!e.offsetParent)continue;c.classList.add('on');e.dispatchEvent(new PointerEvent('pointermove',{bubbles:true,clientX:innerWidth*((n*37%100)/100),clientY:innerHeight*((n*53%100)/100)}));n++;
    if(e.dataset.h){if(!c.classList.contains('on')||c.textContent.length<12)E.add('no card '+t+' '+e.dataset.h+' at '+l);const r=c.getBoundingClientRect();if(r.left<0||r.top<0||r.right>innerWidth+1||r.bottom>innerHeight+1)E.add('card outside '+e.dataset.h+' at '+l);if(c.scrollHeight>c.clientHeight+2)E.add('card cut '+t+' '+e.dataset.h+' at '+l)}
    if(c.classList.contains('on')&&/undefined|NaN|\\[object/.test(c.textContent))E.add('card word '+e.dataset.h+' '+c.textContent.slice(0,90))}}}
 return[n,[...E].slice(0,12)]}"""
C={'shadow':'Shadow','dagger':'Shadow','witch':'Witch','duelist':'Duelist'}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for g in sys.argv[1:] or C:
        for w,h,k in((1080,820,1),(460,740,1),(340,400,1),(760,560,1.3),(460,900,1.6),(1500,1000,1.6)):
            q=b.new_page(viewport={'width':w,'height':h});er=[];q.on('pageerror',lambda e:er.append(str(e)[:200]));q.add_init_script(I);q.goto('file://'+ROOT+f'build/test-pages/{g}.html?s=a')
            q.evaluate("([big,k])=>{__f('mode',big);__f('start',{a:false});__f('log',{on:true,f:'x'});for(let i=0;i<Math.round((k-1)*10);i++){document.querySelector('#ov [data-o=set]').click();document.querySelector('#ov [data-k=\"1\"]').click();document.querySelector('#ov [data-o=set]').click()}document.querySelector('#ov [data-t=tree]').click();}",[w>740,k])
            L=list(range(1,101)) if w==1080 else [1,2,5,9,16,23,31,45,52,66,80,100]
            r=q.evaluate(JS.replace('CL',repr(C[g])),[L,['now','tree','combo','skills','gear','boss']]);print(g,w,h,k,'cards',r[0],r[1],er[:3],flush=True);q.close()
