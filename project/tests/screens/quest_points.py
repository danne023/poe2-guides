"""counts skill points from the finished quests, in the program and on the website, for all builds"""
import os,tempfile
R=os.environ.get("PROJECT") or os.path.abspath(os.path.dirname(os.path.abspath(__file__))+"/../..")
T=tempfile.mkdtemp()
import re
from playwright.sync_api import sync_playwright
I="window.__s=[];window.ovApi={send:(k,v)=>__s.push([k,v]),logOn:()=>Promise.resolve(true),scan:()=>Promise.resolve([]),file:()=>Promise.resolve(''),on:f=>window.__f=f};"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for g in('dagger','shadow','witch','duelist'):
        h=open(R+f'/build/test-pages/{g}.html').read();k=h.rindex("addEventListener('resize'");open(T+f'/x_{g}.html','w').write(h[:k]+'window.__x=s=>eval(s);'+h[k:])
        er=[];q=b.new_page(viewport=dict(width=1060,height=800));q.on('pageerror',lambda e:er.append(str(e)[:200]));q.add_init_script(I);q.goto('file://'+T+f'/x_{g}.html?s=a')
        q.evaluate("()=>{__f('mode','big');__f('start',{a:false})}")
        print(g,'quests',q.evaluate("s=>__x(s)","bkZ().map((z,j)=>bkN[j]+'='+z.n+' '+z.l).join('; ')") if g=='dagger' else q.evaluate("s=>__x(s)","bkZ().length"))
        print('  by level, nothing ticked:',q.evaluate("s=>__x(s)","[1,9,10,13,17,21,22,29,35,45,60,66,100].map(l=>{setLv(l);return l+':'+(pts(l)-l+1)}).join(' ')"))
        print('  Danne: level 21, 24 points used, in Act 2:',q.evaluate("s=>__x(s)","""(()=>{const o=[];setLv(21);put('tq',1);oDraw();oTake(PLN.seq.slice(0,24));oGo('tree');o.push('free '+oFree());const B=()=>[...document.querySelectorAll('#ovb [data-bk]')].map(b=>b.textContent.slice(0,14)+(b.getAttribute('aria-pressed')==='true'?'*':''));o.push(B());document.querySelector('#ovb [data-bk="2"]').click();o.push('after Kabala '+oFree(),document.querySelector('#opt').textContent);document.querySelector('#ovb [data-bk="2"]').click();o.push('back '+oFree(),document.querySelector('#opt').hidden);put('pos','Deshar');oDraw();o.push('standing in Deshar '+oFree());document.querySelector('#ovb [data-bk="2"]').click();o.push('Kabala skipped '+oFree());setLv(22);oDraw();o.push('level 22: '+oFree());return JSON.stringify(o)})()"""))
        print('  next point level, always rising:',q.evaluate("s=>__x(s)","(()=>{for(let l=1;l<100;l++){setLv(l);let a=0;for(let n=1;n<123;n++){const v=pointLv(n);if(v<a||!(v>0))return 'BAD '+l+' '+n;a=v}}return 'ok'})()"),q.evaluate("s=>__x(s)","pts0(100)"))
        if g=='dagger':q.set_viewport_size(dict(width=460,height=740));q.evaluate("s=>__x(s)","oMode='small';put('bk','--1');setLv(21);put('pos','');oDraw();oGo('tree');document.querySelector('.obk').closest('.gp').scrollIntoView({block:'start'})");q.wait_for_timeout(300);q.screenshot(path=T+'/a.png')
        w=b.new_page(viewport=dict(width=1000,height=900));w.on('pageerror',lambda e:er.append(str(e)[:200]));w.goto('file://'+R+f'/build/site/{g}.html')
        w.evaluate("()=>{const I=document.querySelector('#lvl input');I.value=21;I.dispatchEvent(new Event('change',{bubbles:true}));document.getElementById('n3').click();[...document.querySelectorAll('#bs button')].find(b=>b.textContent==='Skill tree').click();document.getElementById('qf')?.click();document.querySelector('.bks summary')?.click()}");w.wait_for_timeout(500)
        t=lambda:w.evaluate("()=>document.querySelector('#pcard .sp1')?.textContent+' | '+document.querySelector('.bks summary')?.textContent")
        a=t();w.click('.bks [data-bk="2"]');w.wait_for_timeout(200);print('  web:',a,'->',t());
        if g=='dagger':w.locator('#pcard').screenshot(path=T+'/w1.png')
        print('  errors',er)
