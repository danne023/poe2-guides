import os;ROOT=os.environ.get('PROJECT') or os.path.abspath(os.path.dirname(__file__)+'/../..');ROOT+='/'
from playwright.sync_api import sync_playwright
I="window.__s=[];window.ovApi={send:(k,v)=>__s.push([k,v]),logOn:()=>Promise.resolve(true),scan:()=>Promise.resolve([]),file:()=>Promise.resolve(''),on:f=>window.__f=f};"
bad=0
def T(n,ok,x=''):
    global bad;bad+=not ok;print('PASS' if ok else 'FAIL',n,x)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for g in('dagger','shadow','witch','duelist'):
        q=b.new_page(viewport={'width':1080,'height':820});er=[];q.on('pageerror',lambda e:er.append(str(e)[:200]))
        h=open(ROOT+f'build/test-pages/{g}.html').read();i=h.rindex('}\n</script>');h=h[:i]+"window.__g={get PLN(){return PLN},get cam(){return oCam},xy:oXY,stepsOf,curG,TN,get sel(){return oSel},way:oWay};"+h[i:];open('/tmp/mt.html','w').write(h)
        q.add_init_script(I);q.goto('file:///tmp/mt.html?s=a');q.evaluate("()=>{__f('mode',true);for(let i=0;i<29;i++)document.querySelector('#ov [data-o=lu]').click();document.querySelector('#ov [data-t=tree]').click();document.querySelector('#ov [data-o=town]').click()}");q.wait_for_timeout(300)
        own=lambda:q.evaluate('__g.PLN.con.size-1');bx=q.evaluate("(()=>{const r=ovm.getBoundingClientRect();return[r.x,r.y,r.width,r.height]})()")
        pos=lambda i:[a+c for a,c in zip(bx,q.evaluate('i=>__g.xy(i)',i))]
        # own points: click a far point on the road
        t=q.evaluate("(()=>{const s=__g.PLN.seq;return s.slice(6,40).find(i=>{const p=__g.xy(i);return p[0]>190&&p[0]<600&&p[1]>90&&p[1]<560})})()");q.wait_for_timeout(450);q.mouse.click(*pos(t));q.wait_for_timeout(150);T(g+': click picks the point',q.evaluate('__g.sel')==t);n=q.evaluate('i=>__g.way(i).length',t);q.click('[data-o=stake]');q.wait_for_timeout(150);T('the way to it is filled in',own()==n,n)
        q.click('#ov [data-o=back]');T('Back one takes it all back',own()==0);q.click('#ov [data-o=next]');q.click('#ov [data-o=next]');q.click('#ov [data-o=next]');T('I took it, three times',own()==3);q.click('#ov [data-o=aim]');q.wait_for_timeout(450)
        # not in build
        e=q.evaluate("(()=>{const P=__g.PLN;for(let i=1;i<__g.TN.length;i++){const p=__g.xy(i);if(!P.con.has(i)&&!P.seq.includes(i)&&p[0]>190&&p[0]<600&&p[1]>110&&p[1]<560)return i}})()");q.mouse.click(*pos(e));m=q.evaluate('i=>__g.way(i).length',e);q.click('[data-o=stake]');T('a point outside the guide',own()==3+m,m)
        q.evaluate("i=>0",0);q.wait_for_timeout(100);q.click('#ov [data-o=back]');f=q.evaluate('[...__g.PLN.con][1]');q.click('#ov [data-o=aim]');q.wait_for_timeout(500);P=pos(f)
        if bx[0]<P[0]<bx[0]+bx[2] and bx[1]+60<P[1]<bx[1]+bx[3]:q.mouse.click(*P);q.click('[data-o=sdrop]');T('removing the first point removes all behind it',own()==0,own());q.click('#ov [data-o=back]');T('and back',own()==3)
        q.click('#ov [data-o=aim]');q.wait_for_timeout(500);c0=q.evaluate('__g.cam');q.mouse.move(bx[0]+300,bx[1]+300);q.mouse.down();q.mouse.move(bx[0]+200,bx[1]+260,steps=5);q.wait_for_timeout(150);q.mouse.up();c1=q.evaluate('__g.cam');T('drag moves the map',abs((c1['x']-c0['x'])*c0['s']-100)<2,);s0=own();T('a drag is not a click',s0==3);q.mouse.move(bx[0]+200,bx[1]+260);q.mouse.down();q.mouse.move(bx[0]+300,bx[1]+300,steps=5);q.mouse.up();q.wait_for_timeout(1500);c3=q.evaluate('__g.cam');q.wait_for_timeout(200);T('a quick drag rolls out and stops',(c1['x']-c3['x'])*c3['s']>102 and q.evaluate('__g.cam.x')==c3['x'],round((c1['x']-c3['x'])*c3['s']));c1=c3
        w0=q.evaluate("([x,y])=>{const c=__g.cam;return[c.x+(x-ovm.clientWidth/2)/c.s]}",[300,300])[0];q.mouse.move(bx[0]+300,bx[1]+300);[q.mouse.wheel(0,-100) for _ in range(3)];q.wait_for_timeout(350);c2=q.evaluate('__g.cam');w1=q.evaluate("([x,y])=>{const c=__g.cam;return[c.x+(x-ovm.clientWidth/2)/c.s]}",[300,300])[0];T('wheel zooms at the pointer',c2['s']>c1['s'] and abs(w1-w0)<2);[q.mouse.wheel(0,100) for _ in range(30)];q.wait_for_timeout(350);q.click('#ov [data-o=aim]');q.wait_for_timeout(500);T('My next point comes back',abs(q.evaluate('__g.cam.s')-c0['s'])<.01)
        tm=q.evaluate("()=>{document.querySelector('[data-o=whole]').click();const a=performance.now();for(let i=0;i<20;i++){document.querySelector('[data-o=zi]').click();document.querySelector('[data-o=zo]').click()}return(performance.now()-a)/40}");T('one picture of the whole tree is fast',tm<25,f'{tm:.1f} ms');T('no script errors',not er,er)
print('bad',bad)
