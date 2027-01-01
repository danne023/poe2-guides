import os;ROOT=os.environ['PROJECT']+'/'
import re,json
H=open('head.html').read();A=open('app.js').read();old=open('base/v3.html').read();v5=open('base/v5.html').read()
def cut(t,a,b,inc=False):
    i=t.index(a);j=t.index(b,i+len(a));return t[i:j+(len(b) if inc else 0)]
def r(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:80]);return t.replace(a,b)
# ---------- HEAD
top=H[:H.index('<style>\nheader{')]
top=re.sub(r'(claude:search" content=")[^"]*',r'\1Step-by-step Path of Exile 2 guide that takes a new Duelist from level 1 to an endgame Explosive Bleed or Eviscerate build. Set your level and Home shows where to go next and what to change next. Has a zone-by-zone route map for all six acts with rewards and boss tips, an animated fight showing the button combo, gems, passive tree map, gear figure, a character check that lists what to fix first, how-to answers, word meanings and search. Dark red arena look.',top)
header='''<style>
header{position:relative;background:linear-gradient(#c62a35,#8f1425);overflow:hidden;padding-block:20px 22px!important}
#sky{position:absolute;inset:0;width:100%;height:100%}header .in{position:relative}
#hd{display:flex;flex-wrap:wrap;gap:12px 30px;align-items:center;justify-content:space-between}
#lvl{display:flex;align-items:center;gap:7px;font-weight:800;font-size:21px}#lvl label{margin-right:5px}
#lvl button{width:46px;height:46px;border-radius:50%;background:var(--bone);color:var(--ink);font-size:28px;font-weight:800;line-height:1}
#lvl input{width:70px;height:46px;border:3px solid var(--bone);border-radius:8px;background:var(--ink);color:var(--bone);text-align:center;font:800 24px "Alegreya Sans",sans-serif;appearance:textfield}#lvl input::-webkit-inner-spin-button{display:none}
#sword{position:relative;margin-top:44px}#sword svg{display:block;width:100%;height:auto;overflow:visible}#fill{transition:width .5s}
#you{position:absolute;top:-10px;transform:translate(-50%,-50%);background:var(--ice);color:var(--ink);font-weight:800;font-size:16px;line-height:1;padding:7px 11px;border-radius:6px;white-space:nowrap;transition:left .4s}#you::after{content:"";position:absolute;left:calc(50% - 7px);top:100%;border:7px solid transparent;border-top-color:var(--ice);border-bottom:0}
#marks span{position:absolute;top:50%;transform:translate(-50%,-50%);font-weight:800;font-size:clamp(15px,2.4vw,24px);color:#fff;text-shadow:0 1px 3px #22090e}
</style>
<header class="band">'''+cut(H,'<svg id="sky"','</svg>',True).replace('<circle cx="1110" cy="92" r="66" fill="#f39a6b"/><circle cx="1110" cy="92" r="50" fill="#ffc593"/>','')+'''
<div class="in"><div id="hd"><h1>Explosive Bleed Duelist</h1><div id="lvl"><label for="lv">My level</label><button id="ld" aria-label="Level down">&minus;</button><input id="lv" type="number" min="1" max="100" inputmode="numeric"><button id="lu" aria-label="Level up">+</button></div></div>
<div id="sword">'''+cut(H,'<svg viewBox="0 0 1000 170"','</svg>',True)+'''<div id="you"></div><div id="marks" aria-hidden="true"></div></div></div></header>
'''
nav='''<style>
nav{position:sticky;top:0;z-index:5;background:var(--red)}
#nav{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));max-width:1060px;margin:auto}
#nav button{padding:9px 2px 8px;font-weight:800;font-size:clamp(14px,2.2vw,19px);line-height:1.2}
#nav svg{width:clamp(26px,4.4vw,34px);height:clamp(26px,4.4vw,34px);margin:0 auto 3px}
#nav button[aria-pressed=true]{background:var(--deep)}
main{min-height:640px}.lead{font-size:20px;margin:6px 0 18px;max-width:38em}
.wd{font-weight:inherit;text-decoration:underline dotted 2px;text-underline-offset:4px;display:inline;line-height:inherit;text-align:inherit}
.dk{background:var(--ink);color:var(--bone)}.q{background:var(--up);color:var(--bone)}
details.fold{background:var(--mid);border-radius:12px;padding:0 18px;margin-top:10px}details.fold>summary{cursor:pointer;font-weight:800;font-size:20px;min-height:56px;padding:14px 0}details.fold[open]{padding-bottom:18px}
</style>
<nav aria-label="Guide sections"><div id="nav"></div></nav>
<main class="band"><div class="in">
'''
home='''<style>
#step{display:grid;grid-template-columns:48px minmax(0,1fr) 48px;gap:12px;align-items:center;text-align:center;margin-bottom:18px}
#step button{width:48px;height:48px;border-radius:50%;background:var(--up);font-size:26px;font-weight:800;line-height:1}#step button:disabled{opacity:.3}
#step small{display:block;color:var(--ice);font-weight:800;font-size:17px}#goal{font-size:19px;margin-top:4px}
#peek{display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;justify-content:center;background:var(--ice);color:var(--ink);border-radius:10px;padding:9px 14px;margin-bottom:16px;font-weight:700}

#pick{margin-bottom:18px}#pick>b{display:block;font-size:20px;margin-bottom:8px}#pick>div{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:10px}
#pick button{text-align:left;background:var(--mid);border:3px solid #7a4450;border-radius:12px;padding:12px 16px;font-size:17px;line-height:1.35}#pick strong{display:block;font:700 26px/1.1 "Grenze Gotisch",serif;margin-bottom:3px}
#pick button[aria-pressed=true]{background:var(--ice);color:var(--ink);border-color:#fff}
#rdy{margin-top:16px;background:var(--mid);border-radius:14px;padding:17px 18px 12px}#rdy h3{font-size:clamp(26px,3.6vw,32px)}#rb{display:grid;grid-template-columns:repeat(6,1fr);gap:5px;margin:12px 0}#rb i{height:14px;border-radius:3px;background:var(--up)}#rb .on{background:var(--red)}#rb.a1 .on{background:#ffc593}#rb.a2 .on{background:var(--ice)}#rdy p{font-size:19px}#rv{display:block;font-size:22px}
#cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:16px}
.card{background:var(--bone);color:var(--ink);border-radius:14px;overflow:hidden;display:flex;flex-direction:column}
.card>svg{display:block;width:100%;height:118px}.card>div{padding:15px 18px 18px;display:flex;flex-direction:column;flex:1}
.card small{font-weight:800;font-size:17px;color:var(--red)}.card h3{font-size:clamp(27px,3.6vw,33px);margin:2px 0 6px}.card p{font-size:19px;line-height:1.35}
.gift{display:inline-block;margin-top:9px;font-weight:800;background:#ffd9a8;border-radius:7px;padding:5px 11px;align-self:flex-start;line-height:1.25}
.row{display:flex;flex-wrap:wrap;gap:8px}.card .row{margin-top:auto;padding-top:16px}
.card .btn{background:var(--red);color:#fff}.card .lnk{min-height:48px;padding:8px 16px;border-radius:7px;background:#f3d9c9;font-weight:800}
#soon{margin-top:16px;background:var(--mid);border-radius:12px;padding:14px 18px;font-size:19px}#soon b{color:var(--ice)}
#ckc{margin-top:16px;display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center;justify-content:space-between;background:var(--red);border-radius:12px;padding:15px 18px;font-size:19px}#ckc b{display:block;font-size:21px}
#todo,#rl{list-style:none;margin:0;padding:0}
#todo label,#rl label{display:grid;grid-template-columns:28px 1fr;gap:13px;padding:9px 0;cursor:pointer;min-height:44px}
#todo input,#rl input{appearance:none;width:28px;height:28px;margin:0;border:3px solid var(--soft);border-radius:5px;cursor:pointer;display:grid;place-items:center}
#todo input:checked,#rl input:checked{background:var(--ice);border-color:var(--ice)}#todo input:checked::after,#rl input:checked::after{content:"";width:8px;height:14px;border:solid var(--ink);border-width:0 4px 4px 0;transform:translateY(-2px) rotate(45deg)}
#todo input:checked+span{opacity:.6;text-decoration:line-through}
</style>
<section id="v0">
<div id="peek" hidden><span id="pk"></span><button id="bk" class="btn dk">Back to my step</button></div>
<div id="step"><button id="sp" aria-label="Step before">&lsaquo;</button><div><small id="sl"></small><h2 id="sn"></h2><p id="goal"></p></div><button id="sq" aria-label="Step after">&rsaquo;</button></div>
<div id="pick" hidden><b>Pick your ending</b><div><button id="pk0"><strong>Explosive Bleed</strong>Keep what you have. Cheaper, no special sword. Longer combo on bosses.</button><button id="pk1"><strong>Eviscerate</strong>The most played and highest rated. Clears whole screens. Needs one special sword and more mana.</button><button id="pk2"><strong>Blood Eviscerate</strong>A new idea, found with a build calculator. Your swords heal you, so skills cost life instead of mana. Tougher, but not play-tested yet.</button></div></div>
<div id="cards"><div class="card" id="cz"></div><div class="card" id="cb"></div></div>
<div id="rdy" hidden><h3>Am I ready for harder maps?</h3><div id="rb" aria-hidden="true"></div><p><b id="rv"></b><span id="rn"></span></p><ul id="rl"></ul></div>
<p id="soon"></p>
<div id="ckc"><div><b>Dying, stuck or feeling weak?</b>Answer a few questions and see what to fix first.</div><button class="btn" id="ck">Check my character</button></div>
<details class="fold"><summary>All build tasks for this step</summary><ul id="todo"></ul></details>
</section>
'''
mp='''<style>
#acts{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px;margin:14px 0 16px}#acts button{min-height:50px;border-radius:9px;background:var(--mid);font-weight:800;line-height:1.1;font-size:clamp(15px,2.4vw,19px);padding:4px 2px}#acts button[aria-pressed=true]{background:var(--bone);color:var(--ink)}#acts .here::after{content:"";display:block;width:9px;height:9px;border-radius:50%;background:var(--ice);margin:4px auto 0}
#ascene{display:block;width:100%;height:clamp(110px,20vw,170px);border-radius:12px 12px 0 0}#ainfo{background:var(--mid);border-radius:0 0 12px 12px;padding:13px 18px;font-size:19px}#ainfo b{font:700 27px/1.1 "Grenze Gotisch",serif;display:block}
#trail{list-style:none;margin:20px 0 0;padding:0}
#trail>li{display:grid;grid-template-columns:52px minmax(0,1fr);gap:14px;position:relative;padding-bottom:14px}
#trail>li:not(:last-child)::before{content:"";position:absolute;left:23px;top:40px;bottom:0;border-left:6px dotted #7a4450}
#trail>li.dn::before{border-left:6px solid var(--red)!important}
.nd{width:52px;height:52px;border-radius:50%;background:var(--up);display:grid;place-items:center;position:relative;border:4px solid #7a4450}.nd svg{width:26px;height:26px}
.dn .nd{background:var(--red);border-color:var(--red)}.cu .nd{background:var(--ice);border-color:#fff;color:var(--ink)}.gi .nd{border-color:#ffc593;color:#ffc593}.gi.cu .nd{color:var(--ink)}.gi.dn .nd{color:#fff}.gi.dn .nd{border-color:var(--red)}
.zn{background:var(--mid);border-radius:12px;padding:11px 16px 12px}.zn b{font-weight:800;font-size:20px;line-height:1.2;display:block}.zn em{font-style:normal;font-weight:700;color:var(--soft);font-size:16px}
.dn .zn{padding-block:13px;background:none}.dn .zn b{font-size:18px;opacity:.75}
.cu .zn{background:var(--bone);color:var(--ink)}.cu .zn b{font:700 29px/1.1 "Grenze Gotisch",serif}.cu .zn em{color:#6b3f49}.zn .gift{color:var(--ink);font-size:17px}.zn .row{margin-top:14px}
.zf>summary{list-style:none;display:grid;grid-template-columns:minmax(0,1fr) 14px;gap:12px;align-items:center;color:inherit!important;padding:0!important}.zf>summary::-webkit-details-marker{display:none}.zf>summary::after{content:"";width:9px;height:9px;border:solid var(--soft);border-width:0 3px 3px 0;transform:rotate(45deg)}.zf[open]>summary::after{transform:rotate(-135deg)}.zf>p{margin-top:8px}.zf .rw{color:#ffc593;font-weight:700;font-size:17px;display:block}
.zn details details,.cu .zn details{margin-top:9px}.zn summary{cursor:pointer;font-weight:800;min-height:40px;padding-top:7px;color:var(--ice)}.cu .zn summary{color:var(--red)}.zn ol{margin:0;padding-left:22px}.zn li{padding:4px 0}
.zn .im{min-height:44px;font-weight:800;text-decoration:underline;color:var(--soft);font-size:16px}
#miss{background:#ffd9a8;color:var(--ink);border-radius:12px;padding:14px 18px;margin-top:18px}#miss button{min-height:44px;font-weight:800;text-decoration:underline;margin-right:16px}
</style>
<section id="v1" hidden><h2>Where to go</h2><div id="acts" role="group" aria-label="Choose an act"></div><svg id="ascene" viewBox="0 0 800 160" preserveAspectRatio="xMidYMax slice" aria-hidden="true"></svg><div id="ainfo"></div><div id="miss"></div><ol id="trail"></ol></section>
'''
def sec(n): 
    i=H.index(f'<section id="v{n}"');s=H.rfind('<style>',0,i);return H[s:H.index('</section>',i)+10]
fight=sec(0).replace('<section id="v0">','<section id="v2" hidden>')
fight=r(fight,'.fx{opacity:0','[data-a=E] #pl{transform:translateX(150px)}[data-a=E] #sw1{transform:rotate(10deg)}[data-a=E] #en{transform:translateX(14px)}[data-a=E] #fxN{opacity:1!important}[data-a=A] #pl{transform:translateX(130px)}[data-a=A] #sw1{transform:rotate(22deg)}[data-a=A] #fxI{opacity:1!important}[data-a=Y] #sw1{transform:rotate(-30deg)}[data-a=Y] #en{transform:translateX(-70px)}\n.fx{opacity:0')
g0=sec(1).replace('<section id="v1" hidden><h2>Put these gems in</h2>','<div id="g0"><h2>Put these gems in</h2>').replace('</section>','</div>')
g1=(cut(H,'<style>\n#rg{','</style>',True)+sec(2)).replace('<section id="v2" hidden>','<div id="g1" hidden>').replace('</section>','</div>')
g2=sec(3).replace('<section id="v3" hidden>','<div id="g2" hidden>').replace('</section>','</div>')
i=g2.index('<div id="tools">')
def pane(n): return cut(g2,f'<div class="pane" id="p-{n}">','\n<div class="pane"' if n<3 else '\n</div></div>') 
p0,p2=pane(0),pane(2);p3=g2[g2.index('<div class="pane" id="p-3">'):g2.rindex('</div></div>')]
if p3.count('<div')>p3.count('</div>'): p3+='</div>'*(p3.count('<div')-p3.count('</div>'))
g2=g2[:i]+f'''<div id="tools">
<details class="fold"><summary>Is this sword better than mine?</summary>{p0}</details>
<details class="fold" id="f2"><summary>Can I hold two swords yet?</summary>{p2}</details>
<details class="fold"><summary>Find good gear in shops faster</summary>{p3}</details></div></div>'''
g2=r(g2,'#tools{background:var(--steel);color:var(--ink);border-radius:14px;padding:20px;margin-top:30px}','#tools{margin-top:26px}#tools .fold{background:var(--steel);color:var(--ink)}')
g2=r(g2,'<h2>What to wear</h2><p class="lead">Tap a slot.</p>','<h2>What to wear</h2><p class="lead">Tap a slot to see what to look for.</p>')
build='<section id="v3" hidden><div class="seg" id="bs" style="margin-bottom:22px"></div>\n'+g0+g1+g2+'</section>\n'
hs=sec(5)
hs=hs[:hs.index('<section')]
hlp=re.sub(r'#probs\{.*?#fixout li::before\{[^}]*\}\n','',hs,flags=re.S)+'''<style>#how{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:0 14px;align-items:start;margin:6px 0 34px}#how ol{margin:0;padding-left:24px;font-size:19px}#how li{padding:4px 0}#how kbd{font:800 16px "Alegreya Sans",sans-serif;background:var(--bone);color:var(--ink);border-radius:5px;padding:2px 9px}</style>
<section id="v4" hidden><h2>How do I...</h2><div id="how"></div>
<h2>What does that word mean?</h2><div id="glo"></div>
<details id="cmp"><summary>Why this build and not another?</summary>
<p>Nobody has published a fair damage test, so this comes from build rankings, how many people play each one, and player comments. Bleed is the easy, cheap way through the story. Eviscerate is the stronger finish. You can pick on Home at level 66.</p><p>For Blood Eviscerate, 9 sword and skill setups were run through Path of Building, a free build calculator, with the same armour and the same number of passive points. It counts a standing target and assumes you are always healing from hits, so real fights will be lower for every build.</p>
<div id="rows"></div></details></section>
</div></main>
'''
tail=H[H.index('<style>\nfooter{'):]
tail=tail.replace('margin:18px 0 0;padding:0}#chk legend','margin:18px 0 0;padding:0}#chk legend').replace('.row{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}.dk{background:var(--ink);color:var(--bone)}','#chk .row{margin-top:20px}')
open('head6.html','w').write(top+header+nav+home+mp+fight+build+hlp+tail)
# ---------- DATA
data=cut(v5,'const $=i=>','const SK=')
data=data[:data.index('const stages=')]+open('stages.js').read()+data[data.index('const cmp='):]
data=data.replace("let st={i:0,p:0,g:4,k:{}}","let st={i:0,w:0,b:0,k:{}}")
GC=json.load(open('base/gc.json'))
def col(t):
    def f(m):
        n=m[1].replace('\\u2019',"'").replace('\u2019',"'");return f"'{m[1]}|{GC[n]}'" if n in GC else m[0]
    return re.sub(r"(?m)^ m:.*$",lambda l:re.sub(r"'([^'|]+)(?:\|\w+)?'",f,l[0]),t)
data=col(data);ev7=col(open('eviscerate.js').read()).replace('const EV=[','const EVD='+open('base/evis.json').read()+',BLD='+open('base/blood.json').read()+';\nconst EV=[',1)
data=r(data,"const P=[","let P=[")
i=data.index('const cmp=');j=data.index('const probs=')
data=data[:i]+open('compare.js').read()+data[j:]
data=r(data,"['Cap fire, cold and lightning resistance at 75%.','Then add life and armour to every piece.','Turn off Berserk. Later, take Abundance.']","['Get fire, cold and lightning resistance to 75%.','Then add life and armour to every piece.','Look for \u201cArmour also applies to Elemental Damage\u201d on body armour, helmet and gloves.','Turn off Berserk. Later, take Abundance.']")
data=r(data,'["Body armour","Armour, life, resistances"','["Body armour","Armour, life, and \u201cArmour also applies to Elemental Damage\u201d"')
data=r(data,'["Helmet","Armour, life, resistances"','["Helmet","Life, resistances, and \u201cArmour also applies to Elemental Damage\u201d"')
data=r(data,'"Physical damage to attacks, life, mana leech"','"Life, mana leech, melee skill levels, physical damage to attacks"')
data=r(data,'["Rings","Physical damage to attacks, resistances"','["Rings","Physical damage to attacks, resistances, mana leech"')
A=r(A,"'Hooded One':['Hooded One'","'Greentusk':['Greentusk','A special named sword. With it, Engage gives Frenzy Charges without blocking first. Buy it from other players. It cost about 20 Exalted Orbs in mid December.'],\n'Hooded One':['Hooded One'")
data=re.sub(r"const pos=.*?\n","",data)
A=A.replace("65% more","65% more")
gem=cut(A,"/* gems */","/* passives */");pas=cut(A,"/* passives */","/* gear */");gear=cut(A,"/* gear */","/* bosses */");fightjs=cut(A,"/* fight */","/* gems */");wordsjs=cut(A,"/* words */","/* level */");chk=A[A.index("/* character check */"):]
sk=cut(A,"const SK=","const arches=");ar=cut(A,"const arches=","arches('arch'")
gem=r(gem,"st.i?'Skills not shown here keep the gems they have.':'You need 8 Tier I Uncut Support Gems. The colour is the attribute each gem counts toward.'","st.i>1?'Skills not shown here keep the gems they have.':'Make these from Uncut Support Gems. Skills not shown need nothing yet.'")
gem=gem.replace("`Set ${i+1}: ${a}`","`Set ${i+1}: ${a}`").replace("<h2>Your 3 weapon sets</h2>","<h2>Your weapon sets</h2>")
pas=r(pas,"(I?'Tap a step to find it on the map. ':'Refund points that are not on this map, then tap each step. ')+","'Tap a step to find it on the map. '+")
pas=r(pas,"I<5?'Some quests","I<6?'Some quests")
fightjs=r(fightjs,"let f=st.i===5?1:0,","let f=st.i===6&&!ev()?1:0,");fightjs=r(fightjs,"(st.i===5?'dual':'')","(st.i===6?'dual':'')")
fightjs=r(fightjs,"if(play&&(st.v||0)===0)","if(play&&st.w===2)")
fightjs=r(fightjs," if(a==='R'){"," if(a==='E'){f=1;h-=45}if(a==='A')h-=30;\n if(a==='R'){")
fightjs=r(fightjs,"'BGR'.includes(q[0])","'BGRE'.includes(q[0])")
fightjs=r(fightjs,"m('Bleed',x.b,'#e01e3c')","(st.i?m('Bleed',x.b,'#e01e3c'):'')")
fightjs=r(fightjs,"$('md'+i).onclick=()=>{md=i;fight();$('md'+i).focus()}","$('md'+i).onclick=()=>{md=i;fight();$('md'+i).focus()}")
gear=gear.replace("st.i===3?","st.i===4?").replace("st.i][i].split","st.i][i].split")
gear=r(gear,"const order=","needs0;const order=").replace("needs0;const order=","const order=")
gear=r(gear,"needs=[['21|16'],","needs=[['0|0','9|8','14|11'],['21|16'],")
gear=r(gear,"Needs ${a} Strength, ${b} Dexterity.","${+a?`Needs ${a} Strength, ${b} Dexterity.`:'Anyone can use it.'}")
chk=r(chk,"['Corroded Longsword',1,15],['Bastard Sword',5,21.2],['Vampiric Longsword',9,25],...swords.slice(0,5)","...swords.slice(0,6)")
chk=r(chk,"want=[2,2,3,4,5,5][I]","want=[0,2,2,3,4,5,5][I]")
chk=chk.replace("jump(I,1)","toBuild(I,0)").replace("jump(Math.max(I,","toBuild(Math.max(I,").replace("x[0]===best[0]))),3);item()","x[0]===best[0]))),2);item()").replace("jump(I,0)","jump(I,2)").replace("()=>jump(I,2));\n const all","()=>toBuild(I,1));\n const all").replace("jump(miss[0].i,2)","toBuild(miss[0].i,1)")
chk=chk.replace("()=>{jump(1);scrollTo({top:0})}","()=>toZone('Trial of the Sekhemas')").replace("()=>{jump(2);scrollTo({top:0})}","()=>toZone('The Temple of Chaos')")
chk=chk.replace("const gearJump=()=>{jump(I,3);$('t1').click()}","const gearJump=()=>toBuild(I,2)").replace("()=>jump(I,3)","()=>toBuild(I,2)")
chk=chk.replace("()=>{$('p'+pi).click();jump(null,5)}","()=>pi>2?jump(I,2):toBuild(I,2)")
gj=cut(old,"const G=['a1'","const tab=()=>")
gj=r(gj,"'b3','fire','cold','light',","'b3',")
gj=gj[:gj.index(" const R=[['Fire'")]+gj[gj.index(" const q=['str'"):]
gj=r(gj,"[0,0,0,300,500,550]","[0,0,0,0,300,500,550]")
gj=r(gj,"const gear=()=>{","const gear=()=>{$('f2').hidden=st.i<5||bld();")
rest=cut(old,"const pre=(a,b)","$('wr').innerHTML=")
sync=r(cut(v5,"const ticks=()=>","\n}\n</script>"),"const v=+val('lv');","const v=+val('lv')||(old17()?17:0);")
foot=cut(v5,'<footer','</footer>',True)
foot=r(foot,"Checked December 29, 2026, patch 1.0.1. Based on P4wnyhof's bleed build. Life and armour targets come from one Eviscerate guide author.","Checked December 29, 2026, patch 1.0.1. Gem names and colours, passives and sword stats match game data from December 24. If a patch changes something, trust the game.")
foot=re.sub(r' Prefer Eviscerate\? <a.*?</a>\.','',foot)
foot=r(foot,'<a href="https://ericisgaming.com','<a href="https://metaroad.gg/poe2/build-guides/eviscerate-master-at-arms-build-guide">Metaroad</a>, <a href="https://conquestcapped.com/guides/path-of-exile-2/eviscerate-master-at-arms-build/">ConquestCapped Eviscerate</a>, <a href="https://mobalytics.gg/poe-2/profile/cyclon-definitiv/builds/definitiv-guide-to-eviscerate-master-at-arms-1-0">Cyclon Eviscerate</a>, <a href="https://ericisgaming.com')
foot=foot.replace('Boss tips: <a','Zone route: <a href="https://gamertagmythras.com/blog/path-of-exile-2/path-of-exile-2-campaign-walkthrough">Gamertag Mythras</a>, <a href="https://pathofexile2guide.com/campaign-walkthrough/">PoE2 Guide</a>, <a href="https://exilecompanion.com/poe2-campaign-guide/">Exile Companion</a>. Early levels: <a href="https://conquestcapped.com/guides/path-of-exile-2/perforate-bleed-master-at-arms-build/">ConquestCapped</a>, <a href="https://outputlag.com/guides/path-of-exile-2-duelist-leveling-guide-1-0/">Output Lag</a>. Boss tips: <a')
pas=r(pas,"$('rt').textContent=","$('rt').textContent=(ev()&&I>4?'First take back every point that is not on this map. The '+EVX().X.length+' red crosses were for bleed. ':'')+")
pas=r(pas,"I<6?'Some quests","I<6||ev()?'Some quests")
pas=r(pas,"const V=P.filter(p=>p[2]<=I),","const X=ev()&&I>4?EVX().X:[],V=P.filter(p=>p[2]<=I).concat(X),")
pas=r(pas,' +`<text x="',' +X.map(([x,y])=>`<path d="M${x-u} ${y-u}l${u*2} ${u*2}M${x+u} ${y-u}l${-u*2} ${u*2}" stroke="#ff5a6e" stroke-width="${u*.6}"/>`).join("")\n +`<text x="')
fightjs=r(fightjs,"$('scene').dataset.a=x.a","$('scene').dataset.a=looks[x.a]||x.a")
fightjs=r(fightjs,"if(a==='E'){f=1;h-=45}","if(a==='E'){f=ev()&&st.i>4?3:1;h-=ev()&&st.i>4?4:45}if(a==='W')f=0;if(a==='C'){f=0;h-=62}if(a==='Q')h-=2;")
fightjs=r(fightjs,"(st.i?m('Bleed'","(st.i&&!(ev()&&st.i>4)?m('Bleed'")
chk=r(chk,"'How many support gems are on Perforate?'","`How many support gems are on ${mainSkill()}?`")
chk=r(chk,"+Q('Do you hold Bloodied Blade before you use Perforate?',ch('c-st',['Yes','No'])))","+(mainSkill()==='Perforate'?Q('Do you hold Bloodied Blade before you use Perforate?',ch('c-st',['Yes','No'])):''))")
chk=r(chk,"on Perforate`,'Free","on ${mainSkill()}`,'Free")
chk=r(chk,"if(lv>=14&&did('c-st')","if(lv>=14&&mainSkill()==='Perforate'&&did('c-st')")
gear=r(gear,"const[n,w,r]=wear[slot];","const[n,w,r]=bld()&&st.i>4&&BW[slot]||wear[slot];");i=gear.index("const need=()=>");j=gear.index("\n",i)
gear=gear[:i]+"const need=()=>{const x=stages[st.i].x==='gb';$('need').hidden=!x;if(x)$('need').innerHTML='<p>Can\\u2019t reach the Strength for two swords? Stay on one until you can. The numbers above already count Manifold Master.</p>'};"+gear[j:]
main=open('main.js').read()
main=r(main,"Intimidate:'shout'}","Intimidate:'shout',Eviscerate:'evis','Infernal Cry':'shout','Slicing Winds':'slash'}")
gem=r(gem,"b.startsWith('Two')?2:1","/^Two|and any/.test(b)?2:1")
main=r(main,"f5:[2],f6:[2]}","f5:[2],f6:[2],x2:[3,2],x3:[3,1],x4:[3,0],x5:[3,0],x7:[3,0],x8:[3,0],y1:[3,2],y2:[3,2],y3:[3,1],y5:[3,2],y7:[3,1],y8:[3,1]}")
m1,m2=main.split('//SPLIT\n')
gear=gear.replace('let slot=0;','let slot=0;const NE=needs.slice(5);BL.w=swords.slice(5);',1)
js=data+ev7+sk+ar+m1+wordsjs+m2+fightjs+gem+pas+gear+gj+rest+chk+open('ready.js').read()+open('endings.js').read()+sync
out=open('head6.html').read()+foot+'\n\n<script>\n{\n'+js+'\n}\n</script>\n</body>\n</html>\n'
open(ROOT+'build/guides/duelist.html','w').write(out);print(len(out))
