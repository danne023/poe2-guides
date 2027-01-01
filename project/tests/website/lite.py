import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');ROOT=ROOT.rstrip('/')+'/'
from playwright.sync_api import sync_playwright
from PIL import Image
J="(v)=>{const l=document.querySelector('#lv');l.value=v;l.dispatchEvent(new Event('change',{bubbles:true}))}"
ims=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for g,c,lv,act in(('witch','lite',30,["#n3","#sg1","#q0","#pall"]),('shadow','gray',17,["#n3","#sg1","#q0"]),('dagger','lite',20,["#n0"]),('duelist','d',16,["#n2","#fs1"])):
        q=b.new_page(viewport={'width':420,'height':1150});q.add_init_script("localStorage.setItem('poe2look',JSON.stringify({c:'%s'}))"%c);q.goto(f'file://{ROOT}build/guides/{g}.html');q.evaluate(J,lv)
        for a in act:q.evaluate("(a)=>document.querySelector(a).click()",a)
        q.wait_for_timeout(700);q.evaluate("scrollTo(0,300)");q.wait_for_timeout(100);q.screenshot(path='/tmp/l.png');ims.append(Image.open('/tmp/l.png').copy())
o=Image.new('RGB',(1720,1150));[o.paste(x,(k*430,0)) for k,x in enumerate(ims)];o.save('/tmp/L.png')
