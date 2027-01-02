"""last step for every guide: gear types, calmer text sizes, every screen size, eyesight options"""
import sys,re,json
import os;ROOT=os.environ['PROJECT']+'/'
F,C=sys.argv[1:3];s=open(F).read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90]);s=s.replace(a,b)
WJ=lambda f:open(ROOT+'guides/shared/'+f).read()
r('/*MINEJS*/',WJ('mine_witch.js') if C=='witch' else WJ(f'mine_{C}.js')+WJ('trainer.js').replace('const mineUI=()=>{},mineHome','const mineHome'))
# game file, act bosses, the new skill tree, one special screen per class
import mkids,btip
i=s.index('<style>\n#pcard{');j=s.index('<ol id="legs"></ol></div>')+len('<ol id="legs"></ol></div>');s=s[:i]+WJ('tree2.html')+s[j:]
i=s.index('const dirs=[[');s0=s[i:];a=s0.index('const nextP=');b=s0.index('cam)paint()});',a)+len('cam)paint()});');s=s[:i]+s0[:a]+WJ('tree2.js')+s0[b:]
GF=WJ('gamefile.js').replace('__IDS__',mkids.ids(C,s))+WJ('bosscards.js').replace('__BTIP__',json.dumps(btip.B[C],ensure_ascii=False))
CARD1={'shadow':('boom','Trap board','Throw traps on a small map and see what you hit',"toBuild(at(lv),6)"),'duelist':('boom','Chain reaction','Blow up a whole pack with one hit',"toBuild(at(lv),6)"),'dagger':('ecl','Burst clock','Train your combo against the clock',"view(2);fightTab(0);$('bc').scrollIntoView({block:'start'})")}
if C!='witch':
    k,t,d,go=CARD1[C];r("mineHome=()=>{$('mh').innerHTML=''}","mineHome=()=>{$('mh').innerHTML=`<button class=\"mhc\" id=\"mhq\">${svg('"+k+"')}<b>"+t+"</b><span>"+d+"</span></button>`;$('mhq').onclick=()=>{"+go+"}}")
if C=='dagger':GF+=WJ('burst.js')
i=s.index('/* at a glance */');s=s[:i]+GF+'\n'+s[i:]
r("mineUI();mineHome();tryUI()}","mineUI();mineHome();tryUI();"+("bcUI();" if C=='dagger' else '')+"bossUI()}")
r('<section id="v2" hidden>','<section id="v2" hidden><div class="seg" id="fsw"><button id="fs0" aria-pressed="true">My combo</button><button id="fs1" aria-pressed="false">Act bosses</button></div><div id="ab"></div>')
r('<div id="try"></div>','<div id="try"></div>'+('<div id="bc"></div>' if C=='dagger' else ''))
r('<button id="pl">See the whole plan</button>','<button id="pl">See the whole plan</button><button id="gf"'+(' class="wd"' if C!='witch' else '')+'>Put this build in my game</button>')
r('<dialog id="plan"',WJ('gamefile.html')+'<dialog id="plan"')
r("if(q.k==='z'){act=null;trail();view(1);","if(q.k==='z'&&q.z.k==='b'&&q.z.a<6)toBoss(q.z.a);else if(q.k==='z'){act=null;trail();view(1);")
r("$('pb2').onclick=()=>{jump(at(lv),2);","$('pb2').onclick=()=>{jump(at(lv),2);fightTab(0);")
r("const tips=z=>","const tips=z=>(z.k==='b'&&z.a<6?`<button class=\"lk2\" data-bo=\"${z.a}\">See the boss in pictures</button>`:'')+(")
i=s.index("const tips=z=>");j=s.index("`:'';",i);s=s[:j]+"`:'');"+s[j+5:]
r("$('trail').onclick=e=>{","$('trail').onclick=e=>{const bo=e.target.closest('[data-bo]');if(bo)return toBoss(+bo.dataset.bo);")
i=s.index("{k:'p',id:'pp',t:n>1?");j=s.index('});',i);s=s[:i]+"{k:'p',id:'pp',t:n>1?`Spend ${n} skill tree points`:'Spend 1 skill tree point',d:(g=>g?`Your goal is <b>${tn(g.ids[g.ids.length-1])}</b>. ${why[tn(g.ids[g.ids.length-1])]||''}.`:'')(P.G.find(g=>!g.done))"+s[j:]
r("t:'Set up your passive tree',d:'Mark the points you have once. After that, the guide tells you the next one.'","t:'Set up your skill tree',d:'Tell the guide once what your tree looks like. After that, it shows you one goal at a time.'")
r("'Spend passive points'","'Spend skill tree points'");r("'Mark the points you already have. Then take the flashing point, one at a time.'","'Click the numbered points in the game, in the same order. Then press the button that says you took them.'")
IX={'witch':("'Who to switch on with your Spirit'",None),'shadow':("'Throw traps and see what you hit'","'try train learn place floor map board game'"),'duelist':("'Blow up a whole pack'","'try train learn explode blood game pack'"),'dagger':("'Why this beats the other builds'",None)}[C]
if IX[1]:
    i=s.index('if(MINE)add(MINE,');j=s.index(';',i);s=s[:i]+f"add(MINE,{IX[0]},()=>toBuild(at(lv),6),{IX[1]})"+s[j:]
r("add('The whole plan',","add('Put this build in my game','A file for the Build Planner',gfOpen,'build file planner download import export game');AR.forEach((b,i)=>add(b.n+' in pictures','Act boss '+(i+1),()=>toBoss(i),'boss dodge act '+b.r.join(' ')));"+("add('Burst clock','Train your combo against the clock',()=>$('mhq').click(),'rhythm timing practice');" if C=='dagger' else '')+"add('The whole plan',")
r('__GB__',json.dumps(json.load(open(ROOT+'guides/data/gb.json'))[C],ensure_ascii=False,separators=(',',':')))
# text sizes: eight steps instead of twenty, all scale with one setting
def m(n):
    for a,b in((14,14),(15,15),(17,16),(19,17),(21,18),(25,20),(30,24),(99,27)):
        if n<=a:return b
sz=lambda n:f'calc({n/16:g}rem*var(--{"h" if n>22 else "t"}))'
cl={'32px,5.4vw,50px':(25,4.2,36),'29px,4.4vw,40px':(23,3.2,30),'31px,4.4vw,42px':(24,3.4,31),'33px,5.4vw,48px':(26,4,35),'27px,4vw,36px':(23,3.2,28),'15px,2.4vw,24px':(14,2,19),'15px,2.4vw,19px':(14,2.2,17),'14px,2.2vw,19px':(13,2,17)}
def c(k):
    a,b,d=cl[k];return f'calc(clamp({a/16:g}rem,{b}vw,{d/16:g}rem)*var(--{"h" if d>22 else "t"}))'
s=re.sub(r'font-size:clamp\(([^)]*)\)',lambda k:'font-size:'+c(k[1]),s)
s=re.sub(r'(font:\d+ )clamp\(([^)]*)\)',lambda k:k[1]+c(k[2]),s)
s=re.sub(r'font-size:([\d.]+)px',lambda k:'font-size:'+sz(m(float(k[1]))),s)
s=re.sub(r'(font:(?:\d+ )?)([\d.]+)px',lambda k:k[1]+sz(m(float(k[2]))),s)
for a in('"Grenze Gotisch",Georgia,serif','"Grenze Gotisch",serif'):s=s.replace(a,'var(--fd)')
for a in('"Alegreya Sans",system-ui,sans-serif','"Alegreya Sans",sans-serif',"'Alegreya Sans',sans-serif"):s=s.replace(a,'var(--fb)')
assert '1060px' in s;s=s.replace('max-width:1060px','max-width:calc(1060px*var(--t))').replace('max-width:760px','max-width:calc(760px*var(--t))')
r('family=Alegreya+Sans','family=Atkinson+Hyperlegible:wght@400;700&family=Alegreya+Sans')

# dark cards by default, softer whites, two lighter choices
def soften(k):
    h=k[1];c=[int(h[i:i+2],16) for i in(0,2,4)];g=sum(c)/3;return '--bone:#%02x%02x%02x'%tuple(round((x*.82+g*.18)*.9) for x in c)
s=re.sub(r'--bone:#([0-9a-f]{6})',soften,s,count=1)
CARD=['#now{','#pick{margin-top:16px;','.fs{display:grid;grid-template-columns:auto 1fr;gap:6px 18px;','.cu .zn{','#rows div:first-child{']
for a in CARD:r(a+'background:var(--bone);color:var(--ink)',a+'background:var(--card);color:var(--cink)')
r('color:var(--ink);background:var(--bone);border-radius:14px;width:min(620px','color:var(--cink);background:var(--card);border-radius:14px;width:min(620px')
r('#find form{position:sticky;top:0;background:var(--bone)','#find form{position:sticky;top:0;background:var(--card)')
s=s.replace('background:#fff;color:var(--ink)','background:var(--field);color:var(--cink)').replace('border:3px solid var(--ink)','border:3px solid var(--line)')
s=re.sub(r'style="background:#(?:f3d9c9|dccfe8|cfe0da)"','style="background:var(--card2);color:var(--cink)"',s)
s=s.replace('background:#f3d9c9;color:var(--ink)','background:var(--card2);color:var(--cink)').replace('background:#f3d9c9','background:var(--card2)')
s=s.replace('background:#ffd9a8;color:var(--ink)','background:var(--warm);color:var(--wink)').replace('style="background:#ffd9a8"','style="background:var(--warm);color:var(--wink)"')
s=re.sub(r'(?<![-a-z])color:var\(--red\)','color:var(--acc)',s).replace('#stp button[aria-pressed=true]{background:var(--bone);color:var(--acc)}','#stp button[aria-pressed=true]{background:var(--bone);color:var(--ink)}')
s=s.replace('rgba(0,0,0,.07)','var(--tint)').replace('rgba(0,0,0,.06)','var(--tint)').replace('rgba(0,0,0,.12)','var(--line)').replace('rgba(0,0,0,.18)','var(--line)')
s=s.replace('#pick .fold{margin-top:10px;background:var(--tint);color:var(--ink)}','#pick .fold{margin-top:10px;background:var(--tint);color:var(--cink)}').replace('#tools .fold{background:var(--steel);color:var(--ink)}','#tools .fold{background:var(--mid);color:var(--bone)}')
s=re.sub(r'#sets li\{background:var\(--steel\);color:var\(--ink\)','#sets li{background:var(--mid);color:var(--bone)',s)
s=s.replace('background:var(--ink);color:var(--bone)"','background:var(--b2);color:var(--b2t)"').replace('.dk{background:var(--ink);color:var(--bone)}','.dk{background:var(--b2);color:var(--b2t)}').replace('#pick .key{background:var(--ink);color:var(--bone)}','')
s=s.replace('#now .tag{display:inline-block;background:var(--red)','#now .tag{display:inline-block;background:var(--go)').replace('border:4px solid var(--bone)','border:4px solid var(--card)').replace('#now .big{background:var(--red)','#now .big{background:var(--go)').replace('.fs .btn{margin-top:14px;background:var(--red)','.fs .btn{margin-top:14px;background:var(--go)').replace('margin-top:12px;background:var(--red);color:#fff;width:100%','margin-top:12px;background:var(--go);color:#fff;width:100%')
s,k=re.subn(r'\.cu \.zn em\{color:#[0-9a-f]+\}','.cu .zn em{color:var(--cink);opacity:.85}',s);assert k==1
r('.zn .gift{color:var(--ink)','.zn .gift{color:var(--wink)')
r('Try mana, Jamanra or Skewer','Try mana, Jamanra or '+{'witch':'Spirit','shadow':'Detonate','dagger':'Eclipse','duelist':'Skewer'}[C])
r('</head>','''<style>
:root{--card:var(--up);--cink:var(--bone);--card2:rgba(255,255,255,.1);--tint:rgba(0,0,0,.24);--line:rgba(255,255,255,.16);--acc:var(--ice);--field:rgba(0,0,0,.34);--b2:var(--bone);--b2t:var(--ink);--warm:#5a4526;--wink:#ffdcae;--go:color-mix(in srgb,var(--red) 86%,white);--z:1;--hz:1;--fit:1;--t:calc(var(--z)*var(--fit));--h:calc(var(--t)*var(--hz));--fd:"Grenze Gotisch",Georgia,serif;--fb:"Alegreya Sans",system-ui,sans-serif}
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}h1,h2,h3,h4,b,p,li,small,button{overflow-wrap:break-word}
#v3>div>h2{margin-bottom:10px}#lvl{flex-wrap:wrap}#lvl input{width:calc(62px*var(--z))!important}
#aa{width:auto!important;border-radius:23px!important;padding:0 15px;margin-left:8px;font-size:calc(1.1rem*var(--t))!important}
#lk{border:0;border-radius:18px;padding:0;background:var(--card);color:var(--cink);width:min(560px,calc(100vw - 20px));max-height:calc(100dvh - 20px);overflow:auto}#lk::backdrop{background:rgba(0,0,0,.72)}#lk>div{padding:20px}
#lk .o{display:grid;gap:10px;margin:12px 0 16px}#lk .o button{text-align:left;border:3px solid var(--line);border-radius:12px;padding:11px 15px;line-height:1.3}#lk .o button[aria-pressed=true]{border-color:var(--acc);background:var(--tint)}#lk .o b{display:block;font-size:calc(1.125rem*var(--t))}
#lk .z{display:flex;flex-wrap:wrap;align-items:center;gap:10px;font-weight:800}#lk .z span{flex-basis:100%}#lk .z button{width:50px;height:50px;border-radius:50%;background:var(--b2);color:var(--b2t);font-size:24px;line-height:1}#lk .z output{min-width:4em;text-align:center}
#lk label{display:flex;gap:12px;align-items:center;min-height:48px;margin-top:8px;font-weight:800;cursor:pointer}#lk label input{flex:none;margin:0}#lk .btn{margin-top:12px;background:var(--go);color:#fff;width:100%}
.own input,#lk label input{appearance:none;color:inherit;background:none;margin:0;width:28px!important;height:28px!important;border:3px solid currentColor;border-radius:6px;cursor:pointer;display:grid;place-items:center}.own input:checked,#lk label input:checked{background:var(--red);border-color:var(--red)}.own input:checked::after,#lk label input:checked::after{content:"";width:8px;height:14px;border:solid #fff;border-width:0 4px 4px 0;transform:translateY(-2px) rotate(45deg)}
.fa{grid-template-columns:auto 1fr auto!important}.fa .key{min-width:calc(3.4rem*var(--t))}
/* lighter cards */
.gray{--card:#aba7ad;--cink:#17131b;--card2:rgba(0,0,0,.13);--tint:rgba(0,0,0,.1);--line:rgba(0,0,0,.24);--acc:color-mix(in srgb,var(--red) 42%,black);--field:#c9c5cb;--b2:#1c1822;--b2t:#ece8ee;--go:var(--red)}
.lite{--card:#eee8de;--cink:#17131b;--card2:rgba(0,0,0,.09);--tint:rgba(0,0,0,.07);--line:rgba(0,0,0,.18);--acc:var(--red);--field:#fff;--b2:#1c1822;--b2t:#ece8ee;--go:var(--red)}
__CSS__
/* plain letters */
.pl{--fb:"Atkinson Hyperlegible",Verdana,system-ui,sans-serif;--fd:var(--fb);--fit:.94}.pl h1,.pl h2,.pl h3{line-height:1.18;letter-spacing:-.01em}
/* strong contrast, thicker lines */
.far,.near{--soft:var(--bone)}.far body,.near body{font-weight:700}.far .lat>svg,.near .lat>svg{opacity:.7}
.far .sk2,.far .pn,.far .fl,.far .get,.far .f3>div,.far .fold,.near .sk2,.near .pn,.near .fl,.near .get,.near .f3>div,.near .fold{box-shadow:0 0 0 2px var(--steel)}
.far body{line-height:1.6;word-spacing:.05em}.far p,.far li{line-height:1.6!important}
.near{--hz:1.18}.near .ic,.near .raw,.near .fi svg{transform:scale(1.1)}.near .ic{stroke-width:5}
/* small, wide and very big screens */
.nar .band{padding-inline:10px}.nar .ln{grid-template-columns:38px minmax(0,1fr)}.nar .ln>svg{width:38px;height:38px}.nar .ln>.key{grid-column:2;justify-self:start}.nar #kl .ln{grid-template-columns:1fr}.nar .key{white-space:normal}.nar .sk2 h3{min-width:100%;order:3}.nar .fr{grid-template-columns:40px 1fr}.nar .fi svg{width:38px;height:38px}.nar .fr .own{grid-column:2;flex-direction:row;justify-content:flex-start;gap:10px}.nar .fs{grid-template-columns:1fr}.nar .fs>svg{width:44px;height:44px}.nar .src{grid-template-columns:40px 1fr}.nar .src .raw,.nar .pk1 .raw{width:38px;height:38px}.nar .src .own{grid-column:2;flex-direction:row;justify-content:flex-start;gap:10px}.nar .pk1{grid-template-columns:40px 1fr;gap:10px}.nar .sk2 .sup li{grid-template-columns:34px 1fr}.nar .sup .own{grid-column:2;flex-direction:row;justify-content:flex-start;gap:10px}.nar .fa{grid-template-columns:auto 1fr!important}.nar .fa button{grid-column:2;text-align:left;padding:0}.nar #nav{grid-template-columns:repeat(3,minmax(0,1fr))}.nar #bs button{padding:6px 11px}.nar .spk{grid-template-columns:44px minmax(0,1fr) 44px;gap:6px}.nar .spk button.ar{width:44px;height:44px}.nar .pn,.nar .sk2,.nar .fl,.nar #pick,.nar .get{padding-inline:12px}.nar .nav2 button{padding:4px 9px;white-space:nowrap}
@media(max-height:520px) and (min-width:560px){header{padding-block:8px!important}#sword{display:none}#hd{gap:4px 20px;flex-wrap:nowrap}h1{font-size:calc(1.4rem*var(--h))}#lvl{flex-wrap:nowrap}#lvl button,#lvl input{height:40px!important}#nav button{display:flex;align-items:center;justify-content:center;gap:7px;padding:6px 2px}#nav svg{margin:0!important;width:22px!important;height:22px!important}main.band{padding-top:14px}}
@media(min-width:1800px) and (min-height:900px){:root{--fit:1.12}.pl{--fit:1.05}}
@media(min-width:2400px) and (min-height:1100px){body{zoom:1.22}#lk,dialog{zoom:1}}
@media(min-width:3400px) and (min-height:1800px){body{zoom:1.75}}
</style>
</head>'''.replace('__CSS__',open(ROOT+'guides/shared/mine.css').read()))
r('Keys: <a','''Farming: <a href="https://conquestcapped.com/guides/path-of-exile-2/campaign-speedrun/">ConquestCapped zones</a>, <a href="https://www.mmojugg.com/news/path-of-exile-2-easy-currency-gear-farming.html">MMOJugg campaign farming</a>, <a href="https://www.mmogah.com/news/path-of-exile-2/best-farming-spots-in-poe-2-acts-1-3">MMOGah farming spots</a>, <a href="https://exiletr.com/wiki/vendor?lang=en">ExileTR sellers</a>, <a href="https://allthings.how/path-of-exile-2-how-to-reset-instance/">AllThings.How resetting an area</a>. Keys: <a''')
r('<button id="lu" aria-label="Level up">+</button>','<button id="lu" aria-label="Level up">+</button><button id="aa" aria-label="Text size and eyesight">Aa</button>')
r('<nav aria-label="Guide sections">','''<dialog id="lk" aria-label="Text size and eyesight"><div><h3>Make it easy to read</h3><div class="o"><button data-m="n"><b>Normal</b>The guide as it is.</button><button data-m="far"><b>Far-sighted</b>Close things look blurry. Bigger, thicker, plain letters with more space.</button><button data-m="near"><b>Near-sighted</b>Far things look blurry. Bigger titles and pictures and stronger lines, so you can sit back.</button></div><div class="z"><span>Text size</span><button data-z="-1" aria-label="Smaller text">&minus;</button><output id="zo"></output><button data-z="1" aria-label="Bigger text">+</button></div><div class="z c3"><span>Cards</span><button data-c3="d">Dark</button><button data-c3="gray">Soft gray</button><button data-c3="lite">Bright</button></div><label><input type="checkbox" id="pf">Plain letters everywhere</label><button class="btn" id="lkx">Done</button></div></dialog>
<script>
/* reading options: kept on this device */
{const R=document.documentElement,g=i=>document.getElementById(i),K='poe2look';let o={m:'n',z:1,p:false,c:'d'};try{o={...o,...JSON.parse(localStorage.getItem(K)||'{}')}}catch(e){}
const fit=()=>R.classList.toggle('nar',innerWidth/o.z<345),on=()=>{o.z=Math.min(1.8,Math.max(.8,+o.z||1));R.style.setProperty('--z',o.z);R.classList.toggle('far',o.m==='far');R.classList.toggle('near',o.m==='near');R.classList.toggle('pl',!!o.p);['gray','lite'].forEach(c=>R.classList.toggle(c,o.c===c));document.querySelectorAll('#lk [data-c3]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c3===o.c));fit();g('zo').textContent=Math.round(o.z*100)+'%';g('pf').checked=!!o.p;document.querySelectorAll('#lk [data-m]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===o.m))},set=n=>{Object.assign(o,n);on();try{localStorage.setItem(K,JSON.stringify(o))}catch(e){}};
g('aa').onclick=()=>{g('lk').showModal();g('lk').scrollTop=0};g('lkx').onclick=()=>g('lk').close();g('pf').onchange=e=>set({p:e.target.checked});
g('lk').onclick=e=>{const m=e.target.closest('[data-m]'),z=e.target.closest('[data-z]'),c=e.target.closest('[data-c3]');if(c)set({c:c.dataset.c3});if(e.target===g('lk'))g('lk').close();if(m)set({n:{m:'n',z:1,p:false},far:{m:'far',z:1.3,p:true},near:{m:'near',z:1.15,p:true}}[m.dataset.m]);if(z)set({z:Math.round((o.z+z.dataset.z*.1)*100)/100})};
addEventListener('resize',fit);on()}
</script>
<nav aria-label="Guide sections">''')
r("add('Where to farm'","add('Text size and eyesight','Bigger text, far-sighted, near-sighted, plain letters',()=>$('aa').click(),'font big small glasses read zoom accessibility');add('Where to farm'")
s,k=re.subn(r'Checked December \d+, 2026, patch 1\.0\.1\.','Checked January 2, 2027, patch 1.0.1, Hotfix 10.',s);assert k==1,k
r('Farming: <a','Game file: <a href="https://www.pathofexile.com/developer/docs/game#buildplanner">the game\u2019s own rules for build files</a>. Act bosses: RaidDex, RPGStash, xBoosty and Output Lag, compared with each other. Farming: <a')
# the special screen has its own title in every build
for k,(t,d) in {'shadow':('Trap board','Throw traps on a small map and see what you hit.'),'duelist':('Chain reaction','Blow up a whole pack with one hit.')}.items():
    if k==C:s,n=re.subn(r'>My army</h2>(\s*<p[^>]*>)[^<]*</p>',lambda m:f'>{t}</h2>'+m[1]+d+'</p>',s);assert n==1,n
open(F,'w').write(s);print(C,len(s)//1024,'KB')
