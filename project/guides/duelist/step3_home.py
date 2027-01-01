import os;ROOT=os.environ['PROJECT']+'/'
import re,subprocess
s=open(ROOT+'build/guides/duelist.html').read();W=ROOT+'guides/shared/'
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90]);s=s.replace(a,b)
i=s.index('<style>\n#step{');j=s.index('</section>',i)+10;s=s[:i]+open(W+'home.html').read()+s[j:]
i=s.index("const art=()=>");j=s.index('/* help */',i)
D='''const WHEN={z4:6,z5:'Freythorn',a5:16,b1:'Trial of the Sekhemas',b2:22,c2:'The Azak Bog',c3:'The Temple of Chaos',c4:'The Temple of Chaos',d2:54,d5:58,e5:70,f4:85,y6:85};
const ENDS=[['b','Explosive Bleed','Keep what you have. Cheapest.'],['e','Eviscerate','The most played. Clears whole screens. Needs one special sword.'],['s','Blood Eviscerate','A new idea from a build calculator. Tougher, but not play-tested.']];
'''
s=s[:i]+D+open(W+'art_d.js').read()+open(W+'home.js').read()+'\n'+s[j:]
# maps check lives in a fold; endings are picked in the hero or the plan
i=s.index("const PK=['b','e','s'];");j=s.index("\n",s.index("PK.forEach((k,i)=>$('pk'+i).onclick",i))
s=s[:i]+'''const ready=()=>{$('rdy').hidden=lv<66;const n=RD.findIndex(x=>!val(x[0])),a=n<0?2:n===5?1:0;
 $('rv').textContent=['Stay on easy maps for now','Ready for harder maps, not tier 15 yet','Ready for tier 15 maps'][a];
 $('rn').textContent=n<0?'Some bosses can still kill you in one hit, so keep dodging.':'Fix this next: '+RD[n][2];
 $('rb').className='a'+a;$('rb').innerHTML=RD.map(x=>`<i class="${val(x[0])?'on':''}"></i>`).join('');
 $('rl').innerHTML=RD.map(([id,x])=>`<li><label><input type="checkbox" id="${id}" ${val(id)?'checked':''}><span>${x}</span></label></li>`).join('')};
$('rl').onchange=e=>{const id=e.target.id;put(id,e.target.checked);ready();$(id).focus()};'''+s[j:]
r("const tabs=[['Home','home']","const tabs=[['Now','home']")
s=re.sub(r"\$\('marks'\)\.innerHTML=stages\.map.*?;\n","$('marks').innerHTML='';\n",s,count=1)
r("['Pick your ending','pick','eviscerate bleed switch'],","")
r("if(st.i>4||lv>=60)[[","if(lv>=66)[[")
r("()=>{jump(Math.max(5,st.i),0);$(k).scrollIntoView({block:'center'})}","()=>{jump(at(lv),0);$(k).open=true;$(k).scrollIntoView({block:'center'})}")
r("hows.forEach((h,i)=>add(h[0],'How to'","add('The whole plan','All steps, and your ending',()=>$('pl').click(),'steps list ending choose switch');\n hows.forEach((h,i)=>add(h[0],'How to'")
s=s.replace("Still dying? Tap Check my character on Home.","Still dying? Tap \\u201cI\\u2019m stuck\\u201d on the Now screen.").replace("You can pick on Home at level 66.","You pick at level 66.")
s=s.replace("Follow the build card on Home.","Follow the build card on the Now screen.")
r("$('n'+i).setAttribute('aria-pressed',i===v)});loop();","$('n'+i).setAttribute('aria-pressed',i===v)});loop();$('peek').hidden=st.i===at(lv)||v<2;")
r("Set your level and Home shows where to go next and what to change next.","Set your level and it shows one thing to do now.")
r("stages[st.i].t.forEach(([id])=>{const e=$(id);if(e)e.checked=!!val(id)});","")
# calmer passive help
r("$('ptip').innerHTML=`<b>","$('ptip').innerHTML=`<details><summary style=\"cursor:pointer;font-weight:800;font-size:20px;min-height:44px;padding-top:7px\">Can\\u2019t find it, or can\\u2019t take it?</summary><b>") if 0 else None
r('<div id="ptip"></div>','<details class="fold"><summary>Can’t find the point, or can’t take it?</summary><div id="ptip"></div></details>')
r("#ptip{margin-top:16px;background:var(--mid);border-radius:12px;padding:14px 18px}","#ptip{padding-bottom:4px}")
r('#sword{position:relative;margin-top:44px}','#sword{position:relative;max-width:760px;margin:40px auto 0}')
open(ROOT+'build/guides/duelist.html','w').write(s);print(len(s)//1024,'KB')
