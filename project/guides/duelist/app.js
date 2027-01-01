const SK={Perforate:'stab','Rending Dash':'dash','Bloodied Blade':'hold','Herald of Blood':'drop',Skewer:'spear','Blood Rage':'rage',Sandblast:'sand','Gladiator\u2019s Prowess':'evis'};
ico.drop='<path d="M24 5c9 13 14 19 14 26a14 14 0 0 1-28 0c0-7 5-13 14-26z"/><path d="M18 32a6 6 0 0 0 6 6"/>';
ico.gem='<path d="M14 8h20l10 12-20 22L4 20z"/><path d="M4 20h40M18 20l6 22 6-22-6-12z"/>';
ico.tree='<circle cx="24" cy="8" r="4"/><circle cx="10" cy="24" r="4"/><circle cx="38" cy="24" r="4"/><circle cx="24" cy="40" r="4"/><path d="M21 11l-8 10M27 11l8 10M13 27l8 10"/>';
ico.helm='<path d="M10 42V22a14 14 0 0 1 28 0v20h-9V26H19v16z"/>';
ico.horn='<path d="M14 18a10 10 0 0 1 20 0v12l-5 10H19l-5-10z"/><path d="M14 18Q5 16 4 5q6 8 13 8M34 18q9-2 10-13-6 8-13 8M20 24h1M27 24h1"/>';
ico.help='<path d="M16 17a8 8 0 1 1 11 8q-3 2-3 6"/><path d="M24 40v.5"/><circle cx="24" cy="24" r="21"/>';
const svg=(k,c='ic')=>`<svg class="${c}" viewBox="0 0 48 48" aria-hidden="true">${ico[k]}</svg>`;
const arches=(id,n,w,y,h)=>{$(id).innerHTML=Array.from({length:n},(_,i)=>{const x=i*w+w*.2,b=w*.6,t=y-Math.sin((i+.5)/n*Math.PI)*h*.75;return `<path d="M${x} ${t+h}V${t+b*.5}a${b/2} ${b/2} 0 0 1 ${b} 0V${t+h}z"/>`}).join('')};
arches('arch',15,80,235,95);arches('arch2',11,59,128,62);
const pos=i=>24+i*13.6;
$('marks').innerHTML=stages.map((s,i)=>`<button id="m${i}" style="left:${pos(i)}%" aria-label="Level ${s.l}: ${s.n}">${s.l}</button>`).join('');

/* words */
const words={'Ascendancy':['ascendancy|Blood of the Arena|Manifold Master','Your special class path. You earn it by finishing Trials, and it gives big bonuses the normal tree does not have.'],
'Bleed':['bleed(?:ing)?','Damage that keeps ticking after your hit lands. You can run away while it works. It is this build\u2019s main damage.'],
'Blood Stance':['Blood Stance','A short power state. Hold Bloodied Blade with a Frenzy Charge ready to enter it. Perforate gets bloody explosions while it is on.'],
'Ready Stance':['Ready Stance','The state you enter by holding Bloodied Blade without a charge. Some skills and passives are stronger in it.'],
'DPS':['DPS|damage per second','Damage per second. On a sword, it is the average hit times attacks per second. Higher is better.'],
'Essence':['(?:Greater )?Essence of Abrasion','A crafting item. Use it on a magic sword to make it rare, with added physical damage guaranteed.'],
'Frenzy Charge':['Frenzy Charges?','A token some skills spend for a stronger effect. You get one by killing with Rending Dash, or by using Blood Rage.'],
'Glory':['Glory','A meter that fills as you fight. Sandblast can only be used when it is full.'],
'Haemocrystals':['Haemocrystals','A support gem that turns the bleed on an enemy into crystals that explode.'],
'Hooded One':['Hooded One','The town character who refunds passive points for gold. Each point costs more as you level up.'],
'Leech':['leech','Getting life or mana back from the damage you deal.'],
'Mastery':['Mastery','The bonus each weapon set gets once you have Manifold Master. You pick one per set.'],
'Passive points':['passive points?','Points you spend on the big skill tree. You get one each level and some from quests.'],
'Rage':['Rage','A meter that fills when you hit in melee and boosts your attack damage. It drains when you stop hitting.'],
'Resistances':['resistances?','How much elemental damage you ignore. 75% is the normal maximum, so get fire, cold and lightning there.'],
'Rune':['Runes?','A small item you put in a socket on your gear for an extra bonus.'],
'Spirit':['Spirit','What you use to keep always-on skills running, like Herald of Blood.'],
'Support gem':['support gems?|supports','A gem you attach to a skill to make it stronger. You make them from Uncut Support Gems.'],
'Trial':['Trial of the Sekhemas|Trial of Chaos','A special dungeon. Finishing one gives you ascendancy points.'],
'Weapon set':['weapon sets?','You can carry several weapon setups. The game swaps to the right one when you use a skill locked to it.']};
const WR=new RegExp('Blood Rage|\\b(?:'+Object.values(words).map(x=>'('+x[0]+')').join('|')+')\\b','gi'),WK=Object.keys(words);
const w=t=>{const seen={};return t.replace(WR,(m,...g)=>{const i=g.slice(0,WK.length).findIndex(x=>x!==undefined);if(i<0||seen[i])return m;seen[i]=1;return `<button class="wd" data-w="${WK[i]}">${m}</button>`})};
const define=k=>{$('wt').textContent=k;$('wm').textContent=words[k][1];$('word').showModal()};
document.addEventListener('click',e=>{const b=e.target.closest('[data-w]');if(b){e.preventDefault();define(b.dataset.w)}else if(e.target.tagName==='DIALOG')e.target.close()});
$('glo').innerHTML=WK.map(k=>`<button data-w="${k}">${k}</button>`).join('');

/* level */
const at=v=>Math.max(0,stages.findLastIndex(s=>s.l<=v));
const soon=[[14,'Perforate and Rending Dash',1],[16,'Rippled Longsword',3],[22,'Skewer and Blood Rage',1],[22,'First ascendancy trial',2],[23,'Ritual Sword',3],[27,'Arced Blade',3],[31,'Second ascendancy trial',1],[33,'Flourished Longsword',3],[37,'Saw Blade',3],[45,'Arming Longsword',3],[51,'Claymore',3],[52,'Sandblast',1],[58,'Regalia Longsword',3],[58,'Berserk',5],[67,'Hungering Longsword',3],[73,'Greatsword',3],[75,'Holy Longsword',3],[85,'Two swords with Giant\u2019s Blood',2]];
let lv=+val('lv')||stages[st.i]?.l||17;
const spot=v=>{const i=at(v),a=stages[i],b=stages[i+1];return v<17?pos(0)-4:b?pos(i)+(v-a.l)/(b.l-a.l)*(pos(i+1)-pos(i)):pos(i)+Math.min(4,(v-85)*.3)};
const pts=v=>v-1+(v<18?4:v<31?8:v<45?12:v<53?16:v<59?20:24);
const level=()=>{$('you').style.left=spot(lv)+'%';$('fill').style.width=(spot(lv)*10-150)+'px';if(document.activeElement!==$('lv'))$('lv').value=lv;$('bl0').textContent='Level '+lv;
 const N=soon.filter(x=>x[0]>=lv).slice(0,3);
 $('soon').innerHTML=(N.length?'<strong>Coming up</strong>':'')+N.map(([l,t],i)=>`<button id="so${i}"><b>${l===lv?'Now':'Level '+l}</b>${t}</button>`).join('');
 N.forEach(([l,,v],i)=>$('so'+i).onclick=()=>{jump(at(Math.max(17,l)),v)})};
const setLv=(v,keep)=>{v=Math.max(1,Math.min(100,Math.round(+v)||17));lv=v;if(!keep)put('lv',v);st.i=at(v);save();draw()};
const jump=(i,v)=>{if(i!=null&&i!==st.i){st.i=i;save();draw()}if(v!=null){view(v);document.querySelector('nav').scrollIntoView({block:'start'})}};

/* next task */
let undo=null;
const go={a1:1,a5:3,a6:2,a7:3,b2:1,c4:1,c5:1,d1:3,d2:3,d6:2,e1:1,e2:1,e3:3,e4:3,e6:3,f1:3,f2:3,f3:2,f5:0,f6:0};
const tabs=[['Fight','stab'],['Gems','gem'],['Passives','tree'],['Gear','helm'],['Bosses','horn'],['Help','help']];
const task=()=>{const s=stages[st.i],t=s.t,left=t.filter(x=>!val(x[0])),n=t.length-left.length,c=left[0],un=undo&&t.some(x=>x[0]===undo)?'<button class="lnk" id="ud">Undo</button>':'';
 $('pips').innerHTML=t.map((_,i)=>`<i class="${i<n?'on':''}"></i>`).join('');$('pips').setAttribute('aria-label',`${n} of ${t.length} tasks done`);
 if(c){$('nl').textContent=`Do this next. Task ${n+1} of ${t.length}`;$('nt').innerHTML=w(c[1]);$('bn').textContent='Next: '+c[1];
  $('nb').innerHTML=(c[0] in go?`<button class="lnk" id="show">Show me</button>`:'')+'<button class="btn" id="did">Done</button>'+un;
  if($('show'))$('show').onclick=()=>{view(go[c[0]]);document.querySelector('nav').scrollIntoView({block:'start'})};
  $('did').onclick=()=>{undo=c[0];put(c[0],true);const e=$(c[0]);if(e)e.checked=true;task();$('did')?.focus()}}
 else{const m=stages[st.i+1];$('nl').textContent='All done for this step';$('nt').textContent=m?`Keep playing until level ${m.l}`:'Your build is complete';$('bn').textContent=$('nt').textContent;
  $('nb').innerHTML=(m?`<button class="btn" id="did">${lv>=m.l?'Next step':`I\u2019m level ${m.l} now`}</button>`:'')+un;if(m)$('did').onclick=()=>lv>=m.l?jump(st.i+1):setLv(m.l)}
 if($('ud'))$('ud').onclick=()=>{const u=undo;undo=null;put(u,false);const e=$(u);if(e)e.checked=false;task()};ways()};
const ways=()=>{$('ways').innerHTML=stages.map((s,i)=>{const n=s.t.filter(x=>val(x[0])).length;return `<button id="wy${i}"><i>${s.l}</i><span><b>${s.n}</b>${s.g}</span><em>${i===at(lv)?'You are here':n===s.t.length?'Done':n?`${n} of ${s.t.length}`:''}</em></button>`}).join('');stages.forEach((_,i)=>$('wy'+i).onclick=()=>{jump(i);scrollTo({top:0})});
 const p=st.i!==at(lv);$('peek').hidden=!p;if(p){$('pk').textContent=`You are looking at the level ${stages[st.i].l} step. You are level ${lv}.`;$('bk').textContent='Back to my step'}};
$('bk').onclick=()=>jump(at(lv));

/* fight */
let md=0,cur=0,tm=0,play=!matchMedia('(prefers-reduced-motion:reduce)').matches;
const frames=k=>{let f=st.i===5?1:0,r=10,b=0,h=100,s='';return k.map(([a,d],i)=>{
 if(a==='D'){if(!i){f=1}else{b=0;h-=28}}
 if(a==='B'){s=f?'Blood Stance':'Ready Stance';f=Math.max(0,f-1)}
 if(a==='G'){s='Ready and Blood Stance';f=Math.max(0,f-1);h-=5}
 if(a==='P'){if(k[i+1]?.[0]==='R'){r=100;b=Math.max(b,30)}else b=100;h-=s?22:8}
 if(a==='R'){r=10;f=3}if(a==='K')h-=6;if(a==='N')h-=22;
 return{a,d,f,r,b,h:Math.max(6,h),s}})};
const show=()=>{const k=stages[st.i].c[md][1],F=frames(k),x=F[cur];
 $('scene').dataset.a=x.a;$('scene').setAttribute('class',(x.s?'st ':'')+(st.i===5?'dual':''));$('drip').style.opacity=x.b/100;
 $('cn').textContent=`${cur+1}. ${S[x.a][1]}`;$('cd').innerHTML=w(x.d);$('stn').innerHTML=x.s?w('You are in '+x.s):'';
 const m=(n,v,c)=>`<div class="mt">${n}<div><i style="width:${v}%;background:${c}"></i></div></div>`;
 $('mts').innerHTML=m('Enemy life',x.h,'#fff1e4')+m('Bleed',x.b,'#e01e3c')+(k.some(q=>q[0]==='R')?m('Rage',x.r,'#ffb066'):'')+(k.some(q=>'BGR'.includes(q[0]))?`<div class="mt">Frenzy<span>${[0,1,2].map(i=>`<i class="${i<x.f?'on':''}"></i>`).join('')}</span></div>`:'');
 k.forEach((_,i)=>$('s'+i)?.setAttribute('aria-pressed',i===cur))};
const loop=()=>{clearInterval(tm);if(play&&(st.v||0)===0)tm=setInterval(()=>{if(document.hidden)return;cur=(cur+1)%stages[st.i].c[md][1].length;show()},2300)};
const fight=()=>{const c=stages[st.i].c;cur=0;
 $('mode').innerHTML=c.map(([n],i)=>`<button id="md${i}" aria-pressed="${i===md}">${n}</button>`).join('')+`<button id="pp">${play?'Pause':'Play'}</button>`;
 c.forEach((_,i)=>$('md'+i).onclick=()=>{md=i;fight();$('md'+i).focus()});
 $('pp').onclick=()=>{play=!play;$('pp').textContent=play?'Pause':'Play';loop()};
 $('stp').innerHTML=c[md][1].map(([a],i)=>`<li><button id="s${i}" aria-label="Step ${i+1}: ${S[a][1]}">${svg(S[a][0])}<span>${S[a][1]}</span></button></li>`).join('');
 c[md][1].forEach((_,i)=>$('s'+i).onclick=()=>{cur=i;play=false;$('pp').textContent='Play';loop();show()});
 show();loop()};

/* gems */
const gc={STR:['#f0506a','#a3152a','Red'],DEX:['#b4dd8a','#5f8f3a','Green'],INT:['#9cc6ff','#3f74c4','Blue'],x:['#dfe6e9','#8b9aa3','']};
const gem=c=>{const[a,b]=gc[c||'x'];return `<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="23" fill="#120508"/><path d="M24 6l15 9v18l-15 9-15-9V15z" fill="${b}"/><path d="M24 6l15 9-15 9-15-9z" fill="${a}"/><path d="M9 15l15 9v18L9 33z" fill="${a}" opacity=".55"/><path d="M24 11l7 4-7 4-7-4z" fill="#fff" opacity=".6"/></svg>`};
const upSword=n=>`<svg viewBox="0 0 ${n>1?70:40} 110" aria-hidden="true">${Array.from({length:n},(_,i)=>`<g transform="translate(${i*30} 0)"><path d="M20 2l8 12v64H12V14z" fill="#f4f7f8"/><path d="M20 2l8 12v64h-8z" fill="#8b9aa3"/><path d="M4 78h32v7H4z" fill="#a3152a"/><path d="M16 85h8v16h-8z" fill="#5b2a2c"/><circle cx="20" cy="104" r="5" fill="#22090e"/></g>`).join('')}</svg>`;
const gems=()=>{const s=stages[st.i];
 $('gl').textContent=st.i?'Skills not shown here keep the gems they have.':'You need 8 Tier I Uncut Support Gems. The colour is the attribute each gem counts toward.';
 $('gems').innerHTML=s.m.filter(m=>m[0]!=='Everything else').map(([n,...g])=>{const keep=g[0].startsWith('Keep');return `<div class="sk"><h3>${svg(SK[n]||'gem')}${n}</h3>${keep?'<p>No change.</p>':`<ul>${g.map(x=>{const[a,c]=x.split('|');return `<li>${gem(c)}${a}${c?`<small>${gc[c][2]}, ${c}</small>`:''}</li>`}).join('')}</ul>`}</div>`}).join('');
 $('sets').innerHTML=s.s?`<h2>Your 3 weapon sets</h2><ol>${s.s.map(([a,b],i)=>`<li>${upSword(b.startsWith('Two')?2:1)}<b>Set ${i+1}: ${a}</b><span>${b.replace(/\. Mastery/,'<br>Mastery')}</span></li>`).join('')}</ol>`:''};

/* passives */
let leg=-1;
const route=()=>{const I=st.i,D=P.filter(p=>p[2]>=0&&p[2]<=I).length;
 const have=pts(lv);let c0=P.filter(p=>p[2]>=0&&p[2]<I).length;const by=L[I].map(l=>(c0+=l[1])<=have);
 if(leg<0){leg=by.findIndex(x=>!x);if(leg<0)leg=0}
 $('rt').textContent=(I?'Tap a step to find it on the map. ':'Refund points that are not on this map, then tap each step. ')+`At level ${lv} you have about ${have} points. This step ends at ${D}. On Attribute points, take Strength unless a gem or sword needs Dexterity.`;
 $('wsp').lastElementChild.textContent=I<5?'Some quests give these. Spend them on this same route, like normal points.':'Creator\u2019s tip at level 80+: put 14 of them on Bleeding Damage points for the set that uses Perforate.';
 $('legs').innerHTML=L[I].map(([n,c,t],i)=>`<li><button id="lg${i}" aria-pressed="${i===leg}"><i>${i+1}</i><span><b>${n==='Rage on Hit'?'Rage on Hit, all 3':n}</b>${why[n]}${by[i]?' <small class="hv">Have this by now</small>':''}<span>${t?`Path: ${t}${n==='Rage on Hit'?'':', then '+n}`:'Right next to the path you have'}</span></span><em>${c} pt${c>1?'s':''}</em></button></li>`).join('');
 L[I].forEach((_,i)=>$('lg'+i).onclick=()=>{leg=i;route();$('lg'+i).focus()});
 const V=P.filter(p=>p[2]<=I),xs=V.map(p=>p[0]),ys=V.map(p=>p[1]);let x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys);const m=(x1-x0)*.09+150;x0-=m;x1+=m;y0-=m;y1+=m;
 if(y1-y0>(x1-x0)*1.15){const g=((y1-y0)/1.15-(x1-x0))/2;x0-=g;x1+=g}
 const W=x1-x0,H=y1-y0,u=W/100,hi=L[I][leg][3],lo=hi-L[I][leg][1]+1,on=i=>i>=lo&&i<=hi;
 const col=k=>k<0?'#e01e3c':k<I?'#d9bfb2':k===I?'#7fb9c9':'#4a2630';
 $('map').setAttribute('viewBox',`${x0} ${y0} ${W} ${H}`);
 $('map').innerHTML=BG.filter(b=>b[0]>x0&&b[0]<x1&&b[1]>y0&&b[1]<y1).map(b=>`<circle cx="${b[0]}" cy="${b[1]}" r="${b[2]?u*.75:u*.42}" fill="#43202a"/>`).join('')
 +E.map(([a,b])=>[P[a],P[b],Math.max(P[a][2],P[b][2]),on(Math.max(a,b))&&(on(a)||P[Math.min(a,b)][2]<=I)]).sort((a,b)=>a[3]-b[3]||b[2]-a[2]).map(([a,b,k,h])=>`<path d="M${a[0]} ${a[1]}L${b[0]} ${b[1]}" stroke="${h?'#fff':col(k)}" stroke-width="${u*(h?1.1:.55)}"/>`).join('')
 +P.map((p,i)=>[p,i]).sort((a,b)=>on(a[1])-on(b[1])||b[0][2]-a[0][2]).map(([p,i])=>`<circle cx="${p[0]}" cy="${p[1]}" r="${i?u*(on(i)?1.5:.95):u*2.4}" fill="${on(i)?'#fff':col(p[2])}"/>`).join('')
 +`<text x="${P[0][0]}" y="${P[0][1]-u*3.6}" text-anchor="middle" font-size="${u*4.4}" font-weight="800" fill="#fff1e4">Start</text>`
 +L[I].map((l,i)=>[l,i]).sort((a,b)=>(a[1]===leg)-(b[1]===leg)).map(([l,i])=>{const p=P[l[3]],q=i===leg;return `<g data-l="${i}" style="cursor:pointer"><circle cx="${p[0]}" cy="${p[1]}" r="${u*(q?3.9:2.8)}" fill="${q?'#e01e3c':'#bdeefb'}" stroke="${q?'#fff':'#120508'}" stroke-width="${u*.6}"/><text x="${p[0]}" y="${p[1]+u*(q?1.7:1.35)}" text-anchor="middle" font-size="${u*(q?5:4)}" font-weight="800" fill="${q?'#fff':'#22090e'}">${i+1}</text></g>`}).join('')};
$('map').onclick=e=>{const g=e.target.closest('[data-l]');if(g){leg=+g.dataset.l;route()}};

/* gear */
const F=(a,b)=>`<svg viewBox="0 0 48 48" aria-hidden="true">${a}${b||''}</svg>`,s1='#c3ced3',s2='#8b9aa3',rd='#c3102d',go1='#ffc593',go2='#c97f4f',br='#8a4b3a';
const gi=[F(`<path d="M40 4l4 0 0 4-24 26-6-6z" fill="${s1}"/><path d="M44 4v4L20 34l-3-3z" fill="${s2}"/><path d="M10 24l14 14-4 3L7 28z" fill="${rd}"/><path d="M13 32l4 4-8 8-4-4z" fill="${br}"/>`),
F(`<path d="M10 8l9 4q5 4 10 0l9-4 6 10-7 5v21H11V23l-7-5z" fill="${s1}"/><path d="M24 14q3 0 5-2l9-4 6 10-7 5v21H24z" fill="${s2}"/><path d="M11 32h26v5H11z" fill="${rd}"/>`),
F(`<path d="M9 43V23a15 15 0 0 1 30 0v20l-10-4H19z" fill="${s1}"/><path d="M24 8a15 15 0 0 1 15 15v20l-10-4h-5z" fill="${s2}"/><path d="M14 23h20v5h-7v11h-6V28h-7z" fill="#22090e"/><path d="M21 3h6v14h-6z" fill="${rd}"/>`),
F(`<path d="M13 44V28L8 18l5-3 4 6V6h5v12h2V5h5v13h2V8h5v20l-4 8v8z" fill="${s1}"/><path d="M24 5h5v13h2V8h5v20l-4 8v8h-8z" fill="${s2}"/><path d="M12 36h20v5H12z" fill="${rd}"/>`),
F(`<path d="M12 5h15v22l15 8v8H12z" fill="${br}"/><path d="M27 27l15 8v8H27z" fill="#5b2a2c"/><path d="M10 12h19v5H10zM10 21h19v5H10z" fill="${s1}"/><path d="M12 40h30v4H12z" fill="#22090e"/>`),
F(`<circle cx="24" cy="29" r="13" fill="none" stroke="${go1}" stroke-width="6"/><path d="M24 42a13 13 0 0 0 13-13" fill="none" stroke="${go2}" stroke-width="6"/><path d="M17 8h14l4 6-11 9-11-9z" fill="${rd}"/>`),
F(`<path d="M8 5q2 20 16 22Q38 25 40 5" fill="none" stroke="${go1}" stroke-width="4"/><path d="M24 22l10 9-10 14-10-14z" fill="${rd}"/><path d="M24 22l10 9-10 14z" fill="#8f1425"/><path d="M24 22l4 5-4 5-4-5z" fill="#ffc593"/>`),
F(`<path d="M3 17h42v14H3z" fill="${br}"/><path d="M3 25h42v6H3z" fill="#5b2a2c"/><path d="M16 12h16v24H16z" fill="${go1}"/><path d="M21 17h6v14h-6z" fill="#22090e"/>`),
F(`<path d="M19 4h10v8H19z" fill="${br}"/><path d="M17 12h14q11 9 9 20-3 12-16 12T8 32q-2-11 9-20z" fill="${s1}"/><path d="M24 12h7q11 9 9 20-3 12-16 12z" fill="${s2}"/><path d="M24 20l6 9-6 9-6-9z" fill="${rd}"/>`)];
const order=[0,2,6,3,1,5,4,7,8],needs=[['21|16'],['29|21','33|24'],['39|29','44|32'],['52|37','59|42','68|48'],['78|56','114|41'],['274|99','228|161']];
let slot=0;
const blade=d=>`<svg viewBox="0 0 ${64+d*2} 34" style="width:${(64+d*2)*1.05}px" aria-hidden="true"><path d="M44 8h${d*2}l18 9-18 9H44z" fill="#f4f7f8"/><path d="M44 17h${d*2+18}l-18 9H44z" fill="#8b9aa3"/><path d="M36 1h7v32h-7z" fill="#c3102d"/><path d="M10 13h26v8H10z" fill="#8a4b3a"/><circle cx="7" cy="17" r="6" fill="#c3ced3"/></svg>`;
const item=()=>{const[n,w,r]=wear[slot];
 $('it').innerHTML=`<h3>${n}</h3><p>${w}</p>${r?`<p class="rn">Rune: ${r}</p>`:''}`+(slot?'':swords[st.i].map(([n,l,d,t],i)=>{const[a,b]=needs[st.i][i].split('|');return `<div class="bl"><b>${n}</b>${blade(d)}<p>Level ${l}. Needs ${a} Strength, ${b} Dexterity.${t?' '+t+'.':''}</p></div>`}).join('')+`<p class="note">Longer blade means more base damage.</p>`+(st.i===3?'<div class="bl"><b>How to craft it</b><p>1. Find a magic two-handed sword with a high physical damage %.<br>2. Use Essence of Abrasion on it. Aim for 300+ damage per second.<br>3. In Act 5, do it again with Greater Essence of Abrasion. Aim for about 500.</p></div>':''));
 order.forEach(i=>$('w'+i).setAttribute('aria-pressed',i===slot))};
$('doll').innerHTML=order.map(i=>`<button id="w${i}">${gi[i]}${wear[i][0]}</button>`).join('');
order.forEach(i=>$('w'+i).onclick=()=>{slot=i;item()});
const need=()=>{const x=stages[st.i].x,b=(v,t)=>`<div><b>${v}</b>${t}</div>`;$('need').hidden=!x;if(x)$('need').innerHTML=x==='def'?b('75%','fire, cold, lightning')+b('2,500','life')+b('15,000','armour')+'<p>Get these before you buy damage. Hard map bosses can still kill you in one hit.</p>':b('3,000','life')+b('20,000','armour')+'<p>Can\u2019t reach the Strength for two swords? Stay on one until you can. The numbers above already count Manifold Master.</p>'};

/* bosses */
const face=(a,b)=>`<svg viewBox="0 0 58 58" aria-hidden="true"><circle cx="29" cy="29" r="29" fill="${a}"/><path d="M14 26Q4 22 6 8q7 11 14 12M44 26q10-4 8-18-7 11-14 12" fill="#fff1e4"/><path d="M15 27q0-13 14-13t14 13q0 9-5 13l-3 8H23l-3-8q-5-4-5-13z" fill="${b}"/><path d="M20 27l7 3-6 4zM38 27l-7 3 6 4z" fill="#ffc593"/><path d="M23 41l3 4 3-4 3 4 3-4" fill="none" stroke="#fff1e4" stroke-width="2.5"/></svg>`;
const boss=()=>{const B=bosses[st.i];$('bt').textContent=B.length?'Bleed keeps hurting them while you run. Hit, back off, let it tick.':'No boss tips for this level yet. Use the Bosses combo in the Fight tab.';
 $('bl').innerHTML=B.map(([n,d,t],i)=>`<details id="bo${i}"${i?'':' open'}><summary>${face(['#a3152a','#7d3f8a','#2f6f86','#8a5a22'][i%4],['#442838','#2c1636','#123440','#3a230a'][i%4])}<span><b>${n}</b><small>${d}</small></span></summary><ol>${t.map(x=>`<li>${x}</li>`).join('')}</ol></details>`).join('')};

/* frame */
const view=v=>{st.v=v;save();tabs.forEach((_,i)=>{$('v'+i).hidden=i!==v;$('n'+i).setAttribute('aria-pressed',i===v)});loop()};
$('nav').innerHTML=tabs.map(([n,k],i)=>`<button id="n${i}">${svg(k)}${n}</button>`).join('');
tabs.forEach((_,i)=>$('n'+i).onclick=()=>view(i));
const draw=()=>{const s=stages[st.i];
 stages.forEach((_,i)=>$('m'+i).setAttribute('aria-pressed',i===st.i));
 $('sn').textContent=`Level ${s.l}: ${s.n}`;$('goal').innerHTML=w(lv<14&&!st.i?'Perforate and Rending Dash unlock at level 14. Until then use any sword skill, then start here.':s.g);
 $('todo').innerHTML=s.t.map(([id,t])=>`<li><label><input type="checkbox" id="${id}" ${val(id)?'checked':''}><span>${t}</span></label></li>`).join('');
 leg=-1;md=Math.min(md,s.c.length-1);level();task();fight();gems();route();item();need();boss();gear()};

const fix=()=>{probs.forEach((_,i)=>$('p'+i).setAttribute('aria-pressed',i===st.p));$('fixout').innerHTML=probs[st.p][1].map(t=>`<li><span>${w(t)}</span></li>`).join('')};
$('rows').innerHTML=cmp.map(([n,k,g,c])=>`<div><b>${n}<small>${k}</small></b><span>${g}</span><span>${c}</span></div>`).join('');
$('probs').innerHTML=probs.map((p,i)=>`<button id="p${i}">${p[0]}</button>`).join('');
stages.forEach((_,i)=>$('m'+i).onclick=()=>jump(i));
probs.forEach((_,i)=>$('p'+i).onclick=()=>{st.p=i;save();fix()});
$('todo').onchange=e=>{put(e.target.id,e.target.checked);task()};

$('ld').onclick=()=>setLv(lv-1);$('lu').onclick=()=>setLv(lv+1);
$('lv').onchange=e=>{setLv(e.target.value);e.target.value=lv};$('lv').onfocus=e=>e.target.select();$('lv').onkeydown=e=>{if(e.key==='Enter')e.target.blur()};
$('hi').hidden=!!st.seen;$('ok').onclick=()=>{st.seen=1;save();$('hi').hidden=true};
$('bl0').onclick=$('bn').onclick=()=>scrollTo({top:0});
const nowSeen=new IntersectionObserver(x=>$('bn').classList.toggle('on',!x[0].isIntersecting));nowSeen.observe($('next'));

/* search */
const index=()=>{const R=[],seen={},add=(t,s,f,x='')=>{const k=(t+'|'+s.replace(/level \d+/,'')).toLowerCase();if(seen[k])return;seen[k]=1;R.push({t,s,f,k:(t+' '+s+' '+x).toLowerCase()})};
 const at0=at(lv),ord=stages.map((_,i)=>i).sort((a,b)=>Math.abs(a-at0)-Math.abs(b-at0)||a-b);
 add('Check my character','Answer a few questions, see what to fix first',()=>$('ck').click(),'review help start');
 [['Compare swords',0],['Check my resistances',1],['Can I use two swords yet?',2],['Shop search text',3]].forEach(([t,i])=>add(t,'Gear tool',()=>{jump(null,3);$('t'+i).click();$('tools').scrollIntoView({block:'center'})},'gear vendor resistance fire cold lightning dps'));
 probs.forEach((p,i)=>add(p[0],'Quick fix',()=>{$('p'+i).click();jump(null,5)},p[1].join(' ')+' die death weak slow help'));
 wear.forEach((x,i)=>add(x[0],'What to wear: '+x[1].toLowerCase(),()=>{slot=i;item();jump(null,3)},x[2]));
 ord.forEach(i=>{const s=stages[i],l='level '+s.l+' step';
  s.m.forEach(([n,...g])=>{if(n==='Everything else')return;add(n,'Skill and its gems, '+l,()=>jump(i,1),g.join(' '));g.forEach(q=>{const a=q.split('|')[0];if(!a.startsWith('Keep'))add(a,'Gem for '+n+', '+l,()=>jump(i,1))})});
  swords[i].forEach(q=>add(q[0],'Sword, usable from '+q[1],()=>{slot=0;jump(i,3);item()}));
  L[i].forEach((q,j)=>add(q[0],'Passive, '+l,()=>{jump(i,2);leg=j;route()},why[q[0]]));
  bosses[i].forEach((q,j)=>add(q[0],'Boss, '+l,()=>{jump(i,4);$('bl').querySelectorAll('details').forEach((d,n)=>d.open=n===j);$('bo'+j).scrollIntoView({block:'center'})},q[1]));
  s.c.forEach(([n,k],j)=>add(n+' combo','Fight, '+l,()=>{jump(i,0);$('md'+j).click()},k.map(q=>S[q[0]][1]).join(' ')));
  s.t.forEach(q=>add(q[1],'Task, '+l,()=>{jump(i);scrollTo({top:0});$('all').open=true}))});
 WK.forEach(k=>add(k,'What it means',()=>define(k),words[k][1]));
 return R};
let IX=[];
const find=()=>{const q=$('q').value.trim().toLowerCase().split(/\s+/).filter(Boolean);
 const hit=q.length?IX.filter(x=>q.every(z=>x.k.includes(z))).sort((a,b)=>b.t.toLowerCase().startsWith(q[0])-a.t.toLowerCase().startsWith(q[0])||b.t.toLowerCase().includes(q[0])-a.t.toLowerCase().includes(q[0])).slice(0,14):['Check my character','I keep dying','Low damage','Bosses combo','Compare swords','Blood Stance'].map(t=>IX.find(x=>x.t===t)).filter(Boolean);
 $('res').innerHTML=hit.length?hit.map((x,i)=>`<button id="h${i}"><b>${x.t}</b>${x.s}</button>`).join(''):'<p>Nothing found. Try one word, like a skill, gem or boss name.</p>';
 hit.forEach((x,i)=>$('h'+i).onclick=()=>{$('find').close();x.f()})};
const openFind=()=>{IX=index();$('q').value='';find();$('find').showModal();$('q').focus()};
$('fs').onclick=openFind;$('q').oninput=find;$('q').onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();$('h0')?.click()}};
document.addEventListener('keydown',e=>{if(e.key==='/'&&!/INPUT|TEXTAREA/.test(document.activeElement.tagName)&&!$('find').open){e.preventDefault();openFind()}});

/* character check */
const base=[['Corroded Longsword',1,15],['Bastard Sword',5,21.2],['Vampiric Longsword',9,25],...swords.slice(0,5).flat().map(x=>[x[0],x[1],x[2]]),['Holy Longsword',75,131]].sort((a,b)=>a[1]-b[1]);
const legsAll=()=>{let c=0;return L.flatMap((g,i)=>g.map((l,j)=>({n:l[0],i,j,c:(c+=l[1])})))};
const ch=(k,o)=>`<div class="ch">${o.map(x=>`<button type="button" data-c="${k}" data-v="${x}" aria-pressed="${val(k)===x}">${x}</button>`).join('')}</div>`;
const Q=(t,h)=>`<fieldset><legend>${t}</legend>${h}</fieldset>`;
const nums=a=>`<div class="f" style="margin:0">${a.map(([k,t])=>`<label>${t}<input data-n="${k}" type="number" step="any" value="${val(k)??''}"></label>`).join('')}</div>`;
const form=()=>{const due=legsAll().filter(x=>x.c<=pts(lv));
 $('cf').innerHTML=`<h3>Check my character</h3><p>Level ${lv}. Skip anything you don\u2019t know.</p>`
 +Q('Which sword do you use?',`<select id="cs"><option value="">Not sure</option>${base.map(b=>`<option${val('c-sw')===b[0]?' selected':''}>${b[0]}</option>`).join('')}<option${val('c-sw')==='Something else'?' selected':''}>Something else</option></select><p style="font-size:16px;margin-top:5px">The base name is the last line of the sword\u2019s name.</p>`)
 +(lv<14?'':Q('How many support gems are on Perforate?',ch('c-su',['0','1','2','3','4','5']))
 +Q('Do you hold Bloodied Blade before you use Perforate?',ch('c-st',['Yes','No'])))
 +(due.length?Q('Tap every passive you already have',`<div class="ch">${due.map(x=>`<button type="button" data-t="c-p-${x.i}-${x.j}" aria-pressed="${!!val(`c-p-${x.i}-${x.j}`)}">${x.n==='Rage on Hit'?'Rage on Hit, all 3':x.n}</button>`).join('')}</div>`):'')
 +Q('Do you have points in places that are not on the Passives map?',ch('c-of',['Yes','No']))
 +(lv>=22?Q('Do you have Blood of the Arena?',ch('c-ba',['Yes','No'])):'')+(lv>=31?Q('Do you have Manifold Master?',ch('c-mm',['Yes','No'])):'')
 +Q('Your resistances, from the character sheet',nums([['g-fire','Fire %'],['g-cold','Cold %'],['g-light','Lightning %']]))
 +(lv>=41?Q('Your defences',nums([['c-li','Life'],['c-ar','Armour']])):'')
 +Q('What feels worst?',ch('c-fe',probs.map(p=>p[0]).concat('Nothing')))
 +'<div class="row"><button type="button" class="btn dk" id="cg">Show what to fix</button><button class="btn" style="background:#f3d9c9">Close</button></div>';
 $('cf').hidden=false;$('cr').hidden=true;$('cg').onclick=result};
$('cf').onclick=e=>{const b=e.target.closest('button');if(!b)return;
 if(b.dataset.c){const k=b.dataset.c,v=val(k)===b.dataset.v?'':b.dataset.v;put(k,v);b.parentNode.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.v===v))}
 if(b.dataset.t){const v=!val(b.dataset.t);put(b.dataset.t,v);b.setAttribute('aria-pressed',v)}};
$('cf').addEventListener('input',e=>{if(e.target.dataset.n){put(e.target.dataset.n,e.target.value);fill();gear()}if(e.target.id==='cs')put('c-sw',e.target.value)});
$('cf').onsubmit=e=>{if(e.submitter?.id==='cg')e.preventDefault()};
const result=()=>{const R=[],I=at(lv),n=k=>{const v=val(k);return v===''||v==null||!isFinite(v)?null:+v},add=(t,d,f)=>R.push([t,d,f]);
 let known=0;const did=k=>{const v=val(k);if(v!==undefined&&v!==''&&v!==false)known++;return v};
 const su=did('c-su'),want=[2,2,3,4,5,5][I];
 if(lv>=14&&su&&+su<want)add(`Put ${want-su} more support gem${want-su>1?'s':''} on Perforate`,'Free damage on your main skill. If a socket is locked, do the rest first.',()=>jump(I,1));
 const sw=did('c-sw'),me=base.find(b=>b[0]===sw),best=base.filter(b=>b[1]<=lv).sort((a,b)=>b[2]-a[2])[0];
 if(me&&best&&best[2]>me[2]*1.1)add(`Look for a ${best[0]}`,`About ${Math.round((best[2]/me[2]-1)*100)}% more base damage than your ${me[0]}. Compare both before you swap, since good stats on your sword still count.`,()=>{slot=0;jump(Math.max(I,swords.findIndex(g=>g.some(x=>x[0]===best[0]))),3);item()});
 if(lv>=14&&did('c-st')==='No')add('Hold Bloodied Blade before Perforate','It puts you in a stance, and that makes Perforate much stronger.',()=>jump(I,0));
 if(did('c-of')==='Yes')add('Refund the points that are off the map','Visit the Hooded One in Clearfell. The game shows the price first, and it rises with your level.',()=>jump(I,2));
 const all=legsAll(),due=all.filter(x=>x.c<=pts(lv)),has=x=>val(`c-p-${x.i}-${x.j}`),some=due.some(has);if(some)known++;
 const miss=due.filter(x=>!has(x));if((some||val('c-of'))&&miss.length)add(`Take ${miss[0].n} next`,`${why[miss[0].n]}. ${miss.length>1?`Then ${miss.slice(1,4).map(x=>x.n).join(', ')}${miss.length>4?' and '+(miss.length-4)+' more':''}.`:''}`,()=>{jump(miss[0].i,2);leg=miss[0].j;route()});
 if(lv>=22&&did('c-ba')==='No')add('Get Blood of the Arena','Finish the Trial of the Sekhemas. It heals you as you hit.',()=>{jump(1);scrollTo({top:0})});
 if(lv>=31&&did('c-mm')==='No')add('Get Manifold Master','Finish the Trial of Chaos. It gives you a third weapon set.',()=>{jump(2);scrollTo({top:0})});
 const rs=[['fire','g-fire'],['cold','g-cold'],['lightning','g-light']].map(([t,k])=>[t,n(k)]).filter(x=>x[1]!=null).sort((a,b)=>a[1]-b[1]);if(rs.length)known++;
 const gearJump=()=>{jump(I,3);$('t1').click()};let rz=null;
 if(rs.length&&rs[0][1]<75)rz=[`Raise ${rs[0][0]} resistance`,`It is ${rs[0][1]}%, your lowest. ${lv>=59?'You need 75% in all three now.':'Aim for 75% in all three by the end of Act 6.'}`,gearJump];
 const li=n('c-li'),ar=n('c-ar');if(li!=null||ar!=null)known++;
 if(rz&&(lv>=59||rs[0][1]<0))R.unshift(rz);else if(rz)R.push(rz);
 if(lv>=66&&li!=null&&li<2500)add('Get more life',`You have ${li}. Aim for 2,500, then 3,000.`,()=>jump(I,3));else if(lv>=41&&li!=null&&li<1200)add('Get more life',`You have ${li}. Have at least 1,200 before Tavakai, the Act 4 boss.`,()=>jump(I,3));
 if(lv>=66&&ar!=null&&ar<15000)add('Get more armour',`You have ${ar}. Aim for 15,000, then 20,000.`,()=>jump(I,3));
 const fe=did('c-fe'),pi=probs.findIndex(p=>p[0]===fe);if(pi>=0)add(`${fe}: try this`,probs[pi][1].join(' '),()=>{$('p'+pi).click();jump(null,5)});
 const row=x=>`<li><div><b>${x[0]}</b>${x[1]}</div><button>Show me</button></li>`;
 $('cr').innerHTML=!known?'<h3>Answer at least one question</h3><p>Then you will see what to fix.</p><div class="row"><button class="btn dk" id="ce">Back</button></div>':(R.length?`<h3>Fix these first</h3><ol>${R.slice(0,3).map(row).join('')}</ol>${R.length>3?`<h4>After that</h4><ol style="counter-reset:n 3">${R.slice(3).map(row).join('')}</ol>`:''}`:'<h3>Looking good</h3><p style="margin-top:8px">Nothing to fix from what you entered. Carry on with the task card.</p>')+'<div class="row"><button class="btn dk" id="cx">Done</button><button class="btn" id="ce" style="background:#f3d9c9">Change my answers</button></div>';
 $('cf').hidden=true;$('cr').hidden=false;$('chk').scrollTop=0;
 $('cr').querySelectorAll('li button').forEach((b,i)=>b.onclick=()=>{$('chk').close();R[i][2]()});
 if($('cx'))$('cx').onclick=()=>$('chk').close();$('ce').onclick=form};
$('ck').onclick=()=>{form();$('chk').showModal();$('chk').scrollTop=0};
