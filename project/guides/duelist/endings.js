/* frame */
const tabs=[['Home','home'],['Map','map'],['Fight','stab'],['Build','gem'],['Help','help']];
$('nav').innerHTML=tabs.map(([n,k],i)=>`<button id="n${i}">${svg(k)}${n}</button>`).join('')+`<button id="fs">${svg('find')}Search</button>`;
const view=v=>{st.w=v;save();tabs.forEach((_,i)=>{$('v'+i).hidden=i!==v;$('n'+i).setAttribute('aria-pressed',i===v)});loop()};
tabs.forEach((_,i)=>$('n'+i).onclick=()=>{if(i===1){act=null;trail()}view(i);const n=document.querySelector('nav');if(n.getBoundingClientRect().top<=0)n.scrollIntoView()});
const seg=b=>{st.b=b;save();[0,1,2].forEach(i=>{$('g'+i).hidden=i!==b;$('sg'+i).setAttribute('aria-pressed',i===b)})};
$('bs').innerHTML=['Gems','Passives','Gear'].map((t,i)=>`<button id="sg${i}">${t}</button>`).join('');[0,1,2].forEach(i=>$('sg'+i).onclick=()=>seg(i));
const draw=()=>{setPath();leg=-1;md=Math.min(md,stages[st.i].c.length-1);home();trail();fight();gems();route();item();need();gear();ready()};

/* search */
const index=()=>{const R=[],seen={},add=(t,s,f,x='')=>{const k=(t+'|'+s.replace(/step \d+/,'')).toLowerCase();if(seen[k])return;seen[k]=1;R.push({t,s,f,k:(t+' '+s+' '+x).toLowerCase()})};
 const a0=at(lv),ord=stages.map((_,i)=>i).sort((a,b)=>Math.abs(a-a0)-Math.abs(b-a0)||a-b);
 add('Check my character','See what to fix first',()=>$('ck').click(),probs.flat(2).join(' ')+' die dying dead weak slow stuck help');
 if(st.i>4||lv>=60)[['Pick your ending','pick','eviscerate bleed switch'],['Am I ready for harder maps?','rdy','tier 15 life armour safe']].forEach(([t,k,x])=>add(t,'On Home',()=>{jump(Math.max(5,st.i),0);$(k).scrollIntoView({block:'center'})},x));
 hows.forEach((h,i)=>add(h[0],'How to',()=>{view(4);$('hw'+i).open=true;$('hw'+i).scrollIntoView({block:'center'})},h[1].join(' ')));
 Z.forEach(z=>{add(z.n,'Place, '+acts[z.a].n,()=>toZone(z.n),z.d+' '+(z.r||''));if(z.b)add(z.b,'Boss, '+acts[z.a].n,()=>{toZone(z.n);$('z'+Z.indexOf(z)).querySelectorAll('details').forEach(d=>d.open=true)})});
 wear.forEach((x,i)=>add(x[0],'What to wear: '+x[1].toLowerCase(),()=>{slot=i;item();toBuild(st.i,2)},x[2]));
 ord.forEach(i=>{const s=stages[i],l='step '+(i+1);
  s.m.forEach(([n,...g])=>{add(n,'Skill and its gems, '+l,()=>toBuild(i,0),g.join(' '));g.forEach(q=>add(q.split('|')[0],'Gem for '+n+', '+l,()=>toBuild(i,0)))});
  swords[i].forEach(q=>add(q[0],'Sword, usable from level '+q[1],()=>{slot=0;toBuild(i,2);item()}));
  L[i].forEach((q,j)=>add(q[0],'Passive, '+l,()=>{toBuild(i,1);leg=j;route()},why[q[0]]));
  s.c.forEach(([n,k],j)=>add(n+' combo','Fight, '+l,()=>{jump(i,2);$('md'+j).click()},k.map(q=>S[q[0]][1]).join(' ')))});
 WK.forEach(k=>add(k,'What it means',()=>define(k),words[k][1]));
 return R};
let IX=[];
const find=()=>{const q=$('q').value.trim().toLowerCase().split(/\s+/).filter(Boolean);
 const hit=q.length?IX.filter(x=>q.every(z=>x.k.includes(z))).sort((a,b)=>b.t.toLowerCase().startsWith(q[0])-a.t.toLowerCase().startsWith(q[0])||b.t.toLowerCase().includes(q[0])-a.t.toLowerCase().includes(q[0])).slice(0,14):['Check my character','Make a new skill','Take points back','Bosses combo','Trial of the Sekhemas','Frenzy Charge'].map(t=>IX.find(x=>x.t===t)).filter(Boolean);
 $('res').innerHTML=hit.length?hit.map((x,i)=>`<button id="h${i}"><b>${x.t}</b>${x.s}</button>`).join(''):'<p>Nothing found. Try one word, like a skill, place or boss name.</p>';
 hit.forEach((x,i)=>$('h'+i).onclick=()=>{$('find').close();x.f()})};
const openFind=()=>{IX=index();$('q').value='';find();$('find').showModal();$('q').focus()};
$('fs').onclick=openFind;$('q').oninput=find;$('q').onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();$('h0')?.click()}};
document.addEventListener('keydown',e=>{if(e.key==='/'&&!/INPUT|TEXTAREA/.test(document.activeElement.tagName)&&!$('find').open){e.preventDefault();openFind()}});
if(!stages[st.i])st.i=0;st.i=at(lv);if(!tabs[st.w])st.w=0;if(!(st.b>=0&&st.b<3))st.b=0;
draw();fill();seg(st.b);view(st.w);
