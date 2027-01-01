import os;ROOT=os.environ['PROJECT']+'/'
import re,json
import subprocess
s=open(ROOT+'build/guides/duelist.html').read()
W=ROOT+'guides/shared/'
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# html: swap the old passive panel
i=s.index('<div id="g1" hidden>');i=s.rfind('<style>\n#rg{',0,i);j=s.index('<style>\n#dw{')
s=s[:i]+open(W+'passive.html').read()+s[j:]
# data
L=re.search(r',L=(\[\[\[.*?\]\]\]),BG=',s)[1]
i=s.index('let P=[[');j=s.index('\n',i);s=s[:i]+'let P=[],E=[],L='+L+';'+s[j:]
s=re.sub(r'const EVD=(\{.*?\}),BLD=(\{.*?\});',lambda m:'const EVD='+json.dumps({'L':json.loads(m[1])['L']},separators=(',',':'))+',BLD='+json.dumps({'L':json.loads(m[2])['L']},separators=(',',':'))+';',s,count=1)
cut('/* passives */','/* gear */','const T='+open('skill-tree.json').read()+",DOWN=1,START='at the bottom',ATTR='Choose <b>Strength</b> when the game asks. Take Dexterity only if a gem or sword you want needs it.';\n"+open(W+'passive.js').read()+'\n')
r("const draw=()=>{setPath();leg=-1;","const draw=()=>{setPath();cam=null;")
r("()=>{toBuild(i,1);leg=j;route()}","()=>{toBuild(i,1);const n=T.g[ekey()].flatMap(g=>g[0]).find(n=>tn(n)===q[0]);if(n!=null){focusOn(n);paint()}}")
# opening the panel needs a size before painting
r("$('sg'+i).setAttribute('aria-pressed',i===b)})};","$('sg'+i).setAttribute('aria-pressed',i===b)});if(b===1&&PLN)paint()};")
r("$('n'+i).setAttribute('aria-pressed',i===v)});loop()};","$('n'+i).setAttribute('aria-pressed',i===v)});loop();if(v===3&&PLN&&!$('g1').hidden)paint()};")
# character check now reads the marked tree
i=s.index(" +(due.length?Q('Tap every passive");j=s.index("\n",s.index("not on the Passives map?'",i));s=s[:i]+s[j+1:]
r("const form=()=>{const due=legsAll().filter(x=>x.c<=pts(lv));","const form=()=>{")
i=s.index(" if(did('c-of')==='Yes')");j=s.index("\n",s.index("const miss=due.filter",i))
s=s[:i]+""" {const p=plan(),u=p.con.size-1,a=pts(lv);if(u){known++;if(p.extra.length)add(`${p.extra.length} passive points are not needed`,'They are orange on the passive map. Take them back when you have gold.',()=>toBuild(I,1))}
 if(u<a-2&&p.nn!=null)add(u?`Spend your passive points, next is ${tn(p.nn)}`:'Mark your passive points',u?`You marked ${u}. At level ${lv} you should have about ${a}.`:'Then the guide can show your next point.',()=>toBuild(I,1))}"""+s[j:]
cut("const legsAll=","const ch=","")
r("First take back your 18 bleed","First take back your 18 bleed") if "First take back your 18 bleed" in s else None
for a,b in (("Take back your 18 bleed passive points, then follow the Passives map","Open Passives. It shows which bleed points to take back and what to take next"),("Take back your 17 bleed passive points, then follow the Passives map. Giant\\u2019s Blood comes first","Open Passives. It shows which bleed points to take back and what to take next. Giant\\u2019s Blood comes first")):r(a,b)
r("['Press <kbd>P</kbd> to open the tree.','Open Build, Passives in this guide.','Take the points in the order shown.']","['Press <kbd>P</kbd> to open the tree.','Open Build, Passives in this guide.','Mark the points you already have. Then take the flashing point, one at a time.']")
r("Refund only points that are not on the Passives map. The price is shown first.","Refund only the orange points on the Passives map. The price is shown first.")
r("task();fill();gear()};\n(async","task();fill();gear();route()};\n(async")
r(" about 40% harder to kill"," about 30% harder to kill") # both sides now counted with the same trial bonus
s=s.replace("if(last[0]==='b')put(last[1],false);","if(last[0]==='p')return;if(last[0]==='b')put(last[1],false);")
open(ROOT+'build/guides/duelist.html','w').write(s);print(len(s)//1024,'KB')
