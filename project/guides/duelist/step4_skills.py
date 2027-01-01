import os;ROOT=os.environ['PROJECT']+'/'
import subprocess
W=ROOT+'guides/shared/';F=ROOT+'build/guides/duelist.html'
s=open(F).read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90]);s=s.replace(a,b)
r('<section id="v3" hidden><div class="seg" id="bs" style="margin-bottom:22px"></div>',open(W+'sheet.html').read()+'<section id="v3" hidden><div class="spk"></div><div class="seg" id="bs"></div>\n<div id="g3" hidden><h2>Everything at a glance</h2><div id="gl0" style="margin-top:14px"></div></div>\n<div id="g4" hidden><h2>Easy keys</h2><p class="lead">The skills you press most sit on your mouse, so your left hand can rest.</p><div id="kopt"></div><div id="kb"></div><ul id="kl"></ul><div class="kset"><h3>How to set it up</h3><ol><li>Open Options, then Input. Choose the way you like to move.</li><li>In the same list, click a skill slot and press the key or mouse button you want.</li><li>Back in the game, click a slot on your skill bar and pick the skill for it.</li><li>Practice on weak enemies for five minutes. If something feels bad, swap those two.</li></ol></div></div>\n<div id="g5" hidden><h2>Where to farm</h2><div id="fm"></div></div>\n<div id="g6" hidden><h2>My army</h2><p class="lead">Who fights for you, and how many you can have.</p><div id="mine"></div></div>')
r('<h2>Put these gems in</h2>','<h2>Your skills and gems</h2>')
r('<div id="gems"></div>','<div id="pick"></div><div id="gems"></div>')
r('<h2>What to wear</h2><p class="lead">Tap a slot to see what to look for.</p>','<h2>What to wear</h2><p class="lead">Tap a slot to see what to look for and where to get it.</p><p id="wlv"></p>')
r('<div id="fh"><h2>How to fight</h2>','<div class="spk"></div><div id="fh"><h2>How to fight</h2>')
# old renderers out, shared ones in
i=s.index("const gems=()=>{const s=stages[st.i];");j=s.index("const T={",i);s=s[:i]+s[j:]
i=s.index("const item=()=>{");j=s.index("$('doll').innerHTML",i)
old=s[i:j]
s=s[:i]+s[j:]
craft=lambda:0
sh=open(W+'sheet.js').read().replace('/*GEMS*/',(open(W+'gems.js').read()+open(W+'farm.js').read()+'/*MINEJS*/').replace('__GT__',open(ROOT+'guides/data/gt.json').read()))
r("const base=[...swords.slice(0,6)",open(W+'info.js').read()+open('d10.js').read()+sh+"const base=[...swords.slice(0,6)")
# sword list stays under the sword slot
r("+slotGet(slot);order.forEach","+(slot?'':SWL())+slotGet(slot);$('wlv').textContent=`Your level: ${lv}. You are in ${acts[Math.min(6,Z[Math.min(here(),Z.length-1)].a)].n==='After'?'maps':acts[Z[Math.min(here(),Z.length-1)].a].n}.`;order.forEach")
r("const wearOf=","const SWL=()=>swords[st.i].map(([n,l,d,t],i)=>{const[a,b]=needs[st.i][i].split('|');return `<div class=\"bl\"><b>${n}</b>${blade(d)}<p>${l>lv?`From level ${l}`:'You can use it now'}. ${+a?`Needs ${a} Strength, ${b} Dexterity.`:'No Strength needed.'}${t?' '+t+'.':''}</p></div>`}).join('')+'<p class=\"note\">Longer blade means more base damage.</p>';\nconst wearOf=")
r("'Hooded One':['Hooded One'","'Jeweller\\u2019s Orb':['Jeweller\\u2019s Orbs?','Adds a support slot to a skill. A new skill has 2. Lesser gives a 3rd, Greater a 4th, Perfect a 5th.'],\n'Uncut gem':['uncut (?:skill |support |spirit )?gems?','A rough stone you pick up. Right-click it and choose what it becomes. The number is its level.'],\n'Hooded One':['Hooded One'")
r("want=[0,2,2,3,4,5,5][I];","want=Math.min([0,2,2,3,4,5,5][I],slotsAt(lv));")
# frame
r("[0,1,2].forEach(i=>{$('g'+i).hidden=i!==b;$('sg'+i).setAttribute('aria-pressed',i===b)});if(b===1&&PLN)paint()","[0,1,2,3,4,5,6].forEach(i=>{if(i===6&&!MINE)return;$('g'+i).hidden=i!==b;$('sg'+i).setAttribute('aria-pressed',i===b)});document.querySelector('#v3 .spk').hidden=b>4;if(b===5)farmUI();if(b===6)mineUI();if(b===1&&PLN)paint()")
r("['Gems','Passives','Gear'].map((t,i)=>`<button id=\"sg${i}\">${t}</button>`).join('');[0,1,2].forEach","[[3,'At a glance'],...(MINE?[[6,MINE]]:[]),[0,'Skills'],[1,'Skill tree'],[2,'Items'],[5,'Where to farm'],[4,'Keys']].map(([i,t])=>`<button id=\"sg${i}\">${t}</button>`).join('');[0,1,2,3,4,5,...(MINE?[6]:[])].forEach")
r("if(!(st.b>=0&&st.b<3))st.b=0;","if(!(st.b>=0&&st.b<(MINE?7:6))||!val('v10')){st.b=3;st.k.v10=[true,1]}")
r("loop();$('peek').hidden=st.i===at(lv)||v<2;","loop();")
r("if(v===3&&PLN&&!$('g1').hidden)paint()}","if(v===3){glance();if(PLN&&!$('g1').hidden)paint()}}")
r("gems();route();item();need();gear();ready()}","stepUI();gems();route();item();need();gear();ready();kbUI();glance();farmUI();mineUI();mineHome();tryUI()}")
# keys in the fight steps
r("$('cn').textContent=`${cur+1}. ${S[x.a][1]}`;","$('cn').innerHTML=`${cur+1}. ${S[x.a][1]} ${keyTag(keyFor(x.a))}`;")
r("${svg(S[a][0])}<span>${S[a][1]}</span></button>","${svg(S[a][0])}<span>${S[a][1]}</span>${keyTag(keyFor(a))}</button>")
r("const show=()=>{const k=stages","const keyFor=a=>slotOf()[{B:'Bloodied Blade',A:'Bloodied Blade'}[a]||S[a][1]]||'';\nconst show=()=>{const k=stages")
s=s.replace("Build, Gems","Build, Skills").replace("Open Build, Passives in this guide.","Open Build, Skill tree in this guide.").replace("on the Passives map","on the skill tree map").replace("follow the Passives map","follow the skill tree map").replace("Finish the Passives map","Finish the skill tree map").replace("Open Passives. It shows","Open Build, Skill tree. It shows")
r("['Find my way',","['Buy an item from another player',['Press <kbd>/</kbd> to open the Market, or use pathofexile.com/trade2. New accounts can trade from level 25.','Choose Instant Buyout, and set the maximum level to your level.','Travel to the seller\\u2019s hideout and buy it from Ange. The seller can be offline.','You pay the price plus a small gold fee.']],\n['Change my keys',['Open Options, then Input.','Click a skill slot and press the new key or mouse button.','Build, Keys in this guide shows an easy layout.']],\n['Find my way',")
r("add('The whole plan',","add('Everything at a glance','Skills, items and skill tree',()=>toBuild(st.i,3),'overview summary important cheat sheet');if(MINE)add(MINE,'Who to switch on with your Spirit',()=>toBuild(at(lv),6),'spirit minions army summon helpers how many skeleton spectre');if(PRAC)add('Practice my combo','Press the buttons and see what happens',()=>$('pb2').click(),'try train learn rotation order combo');add('Where to farm','Best place at your level for gear and gems',()=>toBuild(at(lv),5),'farming spot grind loot drop equipment gems level up gambling reset area');add('Easy keys','Keyboard and mouse layout',()=>toBuild(st.i,4),'keybind binding hotkey mouse button side finger');\n Object.keys(SKI).filter(n=>n in SLOT||ON.includes(n)).forEach(n=>add(n,'What this skill does',()=>{const i=stages.findIndex((_,i)=>setup(i).some(x=>x.n===n));toBuild(i<0?st.i:i,0)},SKI[n]));\n UNIQ.forEach(u=>add(u.n,'Where to get it',()=>{slot=u.s;toBuild(5,2);item()},'unique buy trade chance orb'));\n add('The whole plan',")
r("Early levels: <a","Buying, sellers and crafting: <a href=\"https://allthings.how/path-of-exile-2-trade/\">AllThings.How trading</a>, <a href=\"https://conquestcapped.com/guides/path-of-exile-2/tips-and-tricks/\">ConquestCapped tips</a>, <a href=\"https://outputlag.com/guides/path-of-exile-2-how-to-craft-1-0-crafting-guide/\">Output Lag crafting</a>, <a href=\"https://game8.co/games/Path-of-Exile-2/archives/488776\">Game8 Orb of Chance</a>. Prices: <a href=\"https://www.poeoverlay.com/market-history/poe2/conquerors-of-wraeclast/weapons/sable-edge\">PoE Overlay</a>, <a href=\"https://dadsofexile.com/boss-drops\">Dads of Exile</a>. Keys: <a href=\"https://raegrok.com/guides/poe2-keybinds-and-shortcuts/\">Raegrok</a>, <a href=\"https://mmosetup.com/poe/poe2-1-0-wasd-vs-controller-hardware-setup/\">MMO Setup</a>. Early levels: <a")
r('Keys: <a','''Gems: <a href="https://goffmeta.com/poe-2/guides/poe-2-gem-tiers-and-uncut-gems">GoffMeta drop levels</a>, <a href="https://raiddex.com/en/path-of-exile-2/guides/skill-gems">Raiddex gem slots</a>, <a href="https://mobalytics.gg/poe-2/guides/0-5-campaign-checklist-stats-rewards-skillpoints-and-more">Mobalytics campaign rewards</a>. Keys: <a''')
s=s.replace('Stack bleed','Perforate again. Only the strongest bleed counts')
i=s.index('id="v2"');j=s.index('</section>',i);s=s[:j]+'<div id="try"></div>'+s[j:]
open(F,'w').write(s);print(len(s)//1024,'KB')
