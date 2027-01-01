import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(__file__)+'/../..');ROOT+='/'
from playwright.sync_api import sync_playwright
import re,json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for g,c in(('shadow','Infiltrator'),('dagger','Assassin'),('witch','Infernalist'),('duelist','Master at Arms')):
        t=open(ROOT+f'build/test-pages/{g}.html').read();ids=json.loads('"'+re.search(r'"p":"([^"]+)"',t)[1]+'"').split('|')[1:]
        q=b.new_page(viewport={'width':400,'height':640});E=[];q.on('pageerror',lambda e:E.append(str(e)));q.add_init_script("window.__s=[];window.ovApi={send:(k,v)=>__s.push([k,v]),logOn:()=>Promise.resolve(false),scan:()=>Promise.resolve([]),file:()=>Promise.resolve(''),on:f=>window.__f=f};");q.goto('file://'+ROOT+f'build/test-pages/{g}.html?s=a')
        q.evaluate("([ids,c])=>{__f('log',{on:true,f:'x'});__f('game',{t:'level',who:'Me',cls:c,l:100});ids.forEach(id=>__f('game',{t:'point',id}))}",[ids,c]);q.wait_for_timeout(1500)
        n=q.evaluate("__s.filter(x=>x[0]==='progress').pop()[1].p");u=len({i.rstrip('_') for i in ids});print(g,'codes',len(ids),'different',u,'ticked',n,E)
        for a in re.findall(r"n:\"([^\"]+)\"",t)[:0]:pass
