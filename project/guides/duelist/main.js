/* split the first passives and swords into a level 1 step and a level 14 step */
{const n=L[0][0][1]+L[0][1][1];P.forEach((p,i)=>{p[2]=i?(i<=n?0:p[2]+1):-1});L.unshift(L[0].splice(0,2))}
swords.unshift([['Corroded Longsword',1,15,'Your starter'],['Bastard Sword',5,21.2,''],['Vampiric Longsword',9,25,'Heals you a little when you hit']]);
const BT=Object.fromEntries(bosses.flat().map(b=>[b[0],b[2]]));
Object.assign(ico,{home:'<path d="M6 24L24 8l18 16M12 20v20h24V20M20 40V28h8v12"/>',map:'<path d="M5 12l12-5 14 5 12-5v29l-12 5-14-5-12 5zM17 7v29M31 12v29"/>',find:'<circle cx="20" cy="20" r="13"/><path d="M30 30l13 13"/>',road:'<path d="M10 42L20 6M38 42L28 6M24 8v6M24 21v6M24 34v7"/>',gift:'<path d="M7 20h34v22H7zM4 12h40v8H4zM24 12v30M24 12Q10 10 14 4q6-2 10 8 4-10 10-8 4 6-10 8z"/>',check:'<path d="M8 25l11 11L41 12"/>',key:'<circle cx="15" cy="24" r="9"/><path d="M24 24h20M36 24v9M43 24v7"/>'});
/* zones: name, level, kind (r road, g gift, b act boss, t trial), what to do, reward, boss with tips */
const acts=[
{n:'Act 1',t:'Clearfell',l:'Levels 1 to 15',skip:'Mud Burrow',z:[
['The Riverbank',1,'r','Follow the shore and beat the Bloated Miller. The town is right after.'],
['Clearfell',2,'g','Find and beat Beira of the Rotten Pack, then use what she drops.','+10% cold resistance'],
['The Grelwood',4,'r','Find the exit to The Red Vale first. You come back here after it.'],
['The Red Vale',5,'r','Beat the Rust King and collect the Runed Spikes. Kick over weapon stands for a better sword.'],
['The Grelwood again',5,'r','Use the Runed Spikes on the seals at the Tree of Souls.'],
['The Grim Tangle',6,'r','Beat Ervig, the Rotten Druid.'],
['Cemetery of the Eternals',7,'r','Clear the Tomb of the Consort and the Mausoleum of the Praetor, then beat Lachlann.'],
['Hunting Grounds',10,'g','Find and beat The Crowbell, then use the book it drops.','2 passive points'],
['Freythorn',11,'g','Use the ritual altars, then beat the King in the Mists.','+30 Spirit, needed for Herald of Blood'],
['Ogham Farmlands',12,'g','Find Una\u2019s lute and give it back to Una in town.','2 passive points'],
['Ogham Village',13,'g','Beat the Executioner. Take Renly\u2019s tools back to town.','Salvage bench'],
['The Manor Ramparts',14,'r','Cross the walls to the manor.'],
['Ogham Manor',15,'b','Beat Candlemass on the way, then Count Geonor. He turns into a wolf halfway.','+20 life from Candlemass']]},
{n:'Act 2',t:'The desert',l:'Levels 16 to 31',skip:'Lightless Passage and The Well of Souls',z:[
['Vastiri Outskirts',16,'r','Beat Rathbreaker and reach the caravan town.','','Rathbreaker'],
['Mawdun Quarry and Mine',17,'r','Go down through both and beat Rudja.','','Rudja, the Dread Engineer'],
['Traitor\u2019s Passage',19,'g','Beat Balbala. She drops the key to your first trial.','Key to the first trial','Balbala, the Traitor'],
['The Halani Gates',20,'r','Beat Jamanra, the Risen King.','','Jamanra, the Risen King'],
['Trial of the Sekhemas',22,'t','Use the key from Balbala. Finish the trial to choose Master at Arms.','Your special class and 2 class points'],
['Keth',21,'g','Beat Kabala. The next four places can be done in any order.','2 passive points','Kabala, Constrictor Queen'],
['The Lost City and Buried Shrines',22,'r','Go through both and beat Azarian.'],
['Mastodon Badlands and The Bone Pits',21,'r','Go through both and beat Ekbab.'],
['Valley of the Titans',21,'g','Put the relics on the altar. Choose more charm charges.','An extra charm slot'],
['The Titan Grotto',22,'r','Beat Zalmarath, the Colossus.','','Zalmarath, the Colossus'],
['Deshar',28,'g','Find the Final Letter and give it to Shambrin.','2 passive points'],
['Path of Mourning',29,'r','Walk through to the Spires.'],
['The Spires of Deshar',30,'g','Beat Tor Gul. Touch the Sisters of Garukhan shrine.','+10% lightning resistance'],
['Dreadnought',31,'b','Beat Jamanra, the Abomination.','','Jamanra, the Abomination']]},
{n:'Act 3',t:'The jungle',l:'Levels 33 to 45',skip:'The Molten Vault',z:[
['Sandswept Marsh',33,'r','Cross the marsh to the new town.'],
['Jungle Ruins',34,'g','Find and beat Mighty Silverfist.','2 passive points'],
['The Venom Crypts',35,'g','Get the venom, bring it to Servi and choose stun threshold.','Harder to stun, forever'],
['Infested Barrens',35,'r','Walk through to the wetlands.'],
['Chimeral Wetlands',36,'r','Beat Xyclucian. He drops the key to your second trial.'],
['The Temple of Chaos',38,'t','Use the key and finish the Trial of Chaos. Take Manifold Master.','2 more class points'],
['Jiquani\u2019s Machinarium',37,'g','Use Soul Cores to open doors. Beat Blackjaw.','+10% fire resistance'],
['Jiquani\u2019s Sanctum',38,'r','Beat Zicoatl.'],
['The Matlan Waterways',39,'r','Walk through. The bog is a side path from here.'],
['The Azak Bog',40,'g','Beat Ignagduk, the Bog Witch.','+30 Spirit, needed for Combat Frenzy'],
['The Drowned City',40,'r','Walk through to the Apex.'],
['Apex of Filth',41,'r','Beat the Queen of Filth.'],
['Temple of Kopec',42,'r','Climb up and beat Ketzuli.'],
['Utzaal',43,'r','Beat Viper Napuatzi.'],
['Aggorat',44,'g','Carry the Sacrificial Heart to the altar and use it.','2 passive points'],
['The Black Chambers',45,'b','Beat Doryani, then the machine he rides.','','Doryani']]},
{n:'Act 4',t:'The islands',l:'Levels 46 to 53',skip:'',z:[
['Kingsmarch',46,'r','This is the town. Talk to Makoru at the ship to sail. You can do the islands in any order.'],
['Isle of Kin and Volcanic Warrens',46,'r','Beat the Blind Beast, then Krutog.'],
['Kedge Bay and Journey\u2019s End',46,'g','Beat Captain Hartlin. Go back, free Freya at the totems and beat Omniphobia.','2 passive points'],
['Whakapanu Island and Singing Caverns',46,'g','Beat the Great White One and choose Rakiata\u2019s Lesson.','Armour also cuts elemental damage'],
['Eye of Hinekora',46,'g','Pay respects at Navali\u2019s Rest.','5% more mana'],
['Halls of the Dead',47,'g','Pass the three tests, then beat Yama. Choose Strength and the resistances you lack.','2 passive points and 3 tattoos'],
['Abandoned Prison and Solitary Confinement',46,'g','Use the Goddess of Justice shrine and choose life. Beat the Prisoner.','Life flasks heal 30% more'],
['Shrike Island',46,'r','Beat Scourge of the Skies.'],
['Arastas and The Excavation',52,'r','Beat Torvian, then Benedictus.'],
['Ngakanu and Heart of the Tribe',53,'b','Beat Tavakai.','','Tavakai']]},
{n:'Act 5',t:'Oriath, the city',l:'Levels 54 to 60',skip:'',z:[
['Oriath Harbour',54,'r','Beat Odyg and reach the Hideaway, your new town.'],
['Slums of Theopolis',54,'r','Beat Ursea.'],
['The Cisterns',55,'g','Destroy the nests at the waterwheel, then drink the Mysterious Vial. The road never comes back here.','5% more life'],
['Plaza of Patrons',55,'r','Beat the Profane Colossus.'],
['The Grand Arena',56,'g','Side door off the Plaza. Beat Thrax and bring Veronica back.','2 passive points'],
['Eternal Pantheon',56,'r','Beat Phanos.'],
['The Hallowed Tombs',56,'r','Beat Caelus.'],
['Blighted Crypt',58,'g','Side path off the Tombs. Beat the Heart of the Blight.','+40 Spirit, the biggest in the story'],
['Gardens of Cecilia and Fallen Estates',57,'r','Walk through both.'],
['Estate of the High Templar',58,'r','Beat Siro, then go down to the Undercroft.'],
['Den of Pleasure',59,'g','Side path near the Undercroft. Beat Armando and read his book.','2 passive points'],
['Cradle of the Nine',59,'r','Beat Paulius.'],
['The Procession Hall',59,'r','Beat Nero.'],
['Noble Terraces',60,'r','Beat Magnus.'],
['Square of the Saviour',60,'b','Beat Lumerius.','','Lumerius']]},
{n:'Act 6',t:'The nightmare',l:'Levels 61 to 64',skip:'',z:[
['Corrupted Expanse',61,'r','Talk to the Hooded One. Each door is a dream.'],
['Asala\u2019s, Doryani\u2019s and Tavakai\u2019s Dreams',61,'r','Rescue all three, in any order.'],
['Oriana\u2019s Dream',63,'g','Opens after the three rescues. Beat Oriana and read her book.','2 passive points'],
['Domain of the Beast',64,'r','Walk through. Get all three resistances to 75% before the next fight.'],
['Nexus of Nightmare',64,'b','Beat The Beast. The story is done.','','The Beast'],
['The Ziggurat Refuge',65,'g','Talk to Doryani.','2 passive points and your first Waystone']]},
{n:'After',t:'Maps, the endgame',l:'Level 65 and up',skip:'',z:[
['Your first map',65,'r','Put the Waystone in the Map Device and clear the map.'],
['The nearest tower',65,'r','Report to Doryani. Clear the closest Precursor Tower and turn on its beacon.'],
['Climb the maps',66,'r','Use better Waystones as you get stronger. Drop back down if you keep dying.'],
['Third and fourth trials',70,'t','Do harder trials when you find their keys.','4 more class points'],
['Finish the build',85,'b','Two giant swords. Follow the build card on Home.']]}];
const Z=acts.flatMap((a,i)=>a.z.map(z=>({a:i,n:z[0],l:z[1],k:z[2],d:z[3],r:z[4],b:z[5]})));
//SPLIT
/* level */
const pos=i=>21+i*11.8;
const at=v=>Math.max(0,stages.findLastIndex(s=>s.l<=v));
const soon=[[6,'Intimidate'],[10,'Herald of Blood'],[14,'Perforate and Rending Dash'],[16,'Rippled Longsword'],[22,'Skewer, Blood Rage and your first trial'],[23,'Ritual Sword'],[27,'Arced Blade'],[33,'Flourished Longsword'],[37,'Saw Blade'],[45,'Arming Longsword'],[51,'Claymore'],[52,'Sandblast'],[58,'Regalia Longsword and Berserk'],[67,'Hungering Longsword'],[73,'Greatsword'],[75,'Holy Longsword'],[85,'Two giant swords']];
const old17=()=>!val('lv')&&Object.keys(st.k).some(k=>/^[ab]\d$/.test(k)&&val(k));
let lv=+val('lv')||(old17()?17:1);
const spot=v=>{const i=at(v),a=stages[i],b=stages[i+1];return b?pos(i)+(v-a.l)/(b.l-a.l)*(pos(i+1)-pos(i)):Math.min(97,pos(i)+(v-85)*.3)};
/* skill points: one for each level, and 2 for each of 12 quests. A quest counts when you ticked it, or when you are past its place on the road.
   Then the number is the same as in the game. It used to be a guess from the level alone */
let bkL=null;const bkZ=()=>bkL||(bkL=Z.map((z,i)=>({i,l:z.l,n:z.n})).filter(({i})=>/^2 passive points/.test(Z[i].r||''))),bkN=['The Crowbell','Una\u2019s lute','Kabala','The Final Letter','Mighty Silverfist','The Sacrificial Heart','Omniphobia','The three tests','Thrax','Armando\u2019s book','Oriana\u2019s book','Doryani\u2019s gift'];
const bkOn=j=>{const s=(val('bk')||'')[j];return s==='1'||s!=='0'&&bkZ()[j].i<here()},bkDone=()=>bkZ().reduce((n,q,j)=>n+bkOn(j),0);
const bkTap=j=>{const s=[...String(val('bk')||'').padEnd(12,'-')];s[j]=bkOn(j)?'0':'1';put('bk',s.join(''))};
/* the plan for any character: every quest done at its level */
const pts0=v=>v-1+2*bkZ().filter(q=>q.l<=v).length;
const pts=v=>v<lv?Math.min(pts0(v),v-1+2*bkDone()):v-1+2*(bkDone()+(v>lv?bkZ().filter((q,j)=>!bkOn(j)&&q.l<=v&&q.l>lv).length:0));
const bkShow=()=>{const a=Z[Math.min(here(),Z.length-1)].a;return bkZ().map((q,j)=>({...q,j,on:bkOn(j)})).filter(q=>Z[q.i].a<=a||q.on)};
const bkHtml=()=>bkShow().map(q=>`<button data-bk="${q.j}" aria-pressed="${q.on}"><i></i><span><b>${bkN[q.j]}</b>${acts[Z[q.i].a].n}, ${q.n}</span></button>`).join('');
$('marks').innerHTML=stages.map((s,i)=>`<span style="left:${pos(i)}%">${s.l}</span>`).join('');
const setLv=(v,keep)=>{v=Math.max(1,Math.min(100,Math.round(+v)||1));lv=v;if(!keep)put('lv',v);st.i=at(v);save();draw()};
const jump=(i,v)=>{if(i!=null&&i!==st.i){st.i=i;save();draw()}if(v!=null){view(v);document.querySelector('nav').scrollIntoView({block:'start'})}};
const toBuild=(i,b)=>{jump(i,3);seg(b)};

/* map */
const here=()=>{const s=val('pos'),i=s?Z.findIndex(z=>z.n===s):-1;if(s==='end')return Z.length;if(i>=0)return i;const j=Z.findIndex(z=>z.l>=lv);return j<0?Z.length-1:j};
const setPos=i=>{put('pos',i>=Z.length?'end':Z[i].n);act=null;home();trail()};
let act=null,last=null;
const leave=(skip)=>{const i=here();if(i>=Z.length)return;last=['z',val('pos')||'',skip?Z[i].n:''];if(skip)put('sk-'+Z[i].n,true);setPos(i+1)};
Object.assign(SK,{Engage:'boom',Parry:'parry',Intimidate:'shout'});
const zi={r:'road',g:'gift',b:'horn',t:'key'};
const scene=a=>{const C=[['#5b7f73','#2f4f49','#183230'],['#e9a35f','#b5693a','#6e3a26'],['#4f8a5b','#235a3f','#10342a'],['#5fb3c4','#2a7488','#123f52'],['#a9a2b8','#5f5877','#2e2944'],['#8b2f5a','#4c163b','#200a1e'],['#c98a3f','#7d3f2a','#331a1c']][a];
 const rep=(n,f)=>Array.from({length:n},(_,i)=>f(i*800/n+(i%2)*14,i)).join('');
 const sh=[rep(16,(x,i)=>`<path d="M${x+22} ${28+i%3*14}l26 60h-10l18 44H${x-12}l18-44h-10z"/>`),
 '<path d="M0 96Q140 40 300 92T620 84 800 60V160H0z"/><path d="M560 92l70-62 70 62z"/>',
 '<path d="M250 120h300v-22h-34V76h-34V54h-34V34h-96v20h-34v22h-34v22h-34z"/>'+rep(10,(x,i)=>i>2&&i<7?'':`<path d="M${x+30} 130V${60+i%3*10}q-30-14-44 8 22-12 40-2-18 4-22 24 14-16 28-20 16 4 28 20-4-20-22-24 18-10 40 2-14-22-40-8V130z"/>`),
 '<path d="M80 120q60-74 130 0zM330 120q90-104 190 0zM600 120q60-60 130 0z"/>',
 rep(13,(x,i)=>`<path d="M${x+6} 130V${44+i%4*15}l20-${i%3?14:36} 20 ${i%3?14:36}V130z"/>`),
 rep(9,(x,i)=>`<path d="M${x+40} 160Q${x-20} 90 ${x+34} ${20+i%3*22} ${x+30} 90 ${x+74} 160z"/>`),
 '<circle cx="400" cy="80" r="56"/><circle cx="170" cy="96" r="34"/><circle cx="630" cy="96" r="34"/><path d="M170 92h460v8H170z"/>'][a];
 return `<rect width="800" height="160" fill="${C[0]}"/><circle cx="650" cy="44" r="25" fill="#fff1e4" opacity=".85"/><g fill="${C[1]}">${sh}</g><path d="M0 128Q200 106 420 126T800 116V160H0z" fill="${C[2]}"/><path d="M0 154Q260 122 420 142T800 132" fill="none" stroke="#fff1e4" stroke-width="5" stroke-dasharray="3 15" stroke-linecap="round"/>`};
const tips=z=>z.b&&BT[z.b]?`<details${z.o?' open':''}><summary>How to beat ${z.b}</summary><ol>${BT[z.b].map(t=>`<li>${t}</li>`).join('')}</ol></details>`:'';
const trail=()=>{const p=here(),cur=p<Z.length?Z[p].a:6,a=act??cur,A=acts[a];
 $('acts').innerHTML=acts.map((x,i)=>`<button id="ac${i}" class="${i===cur?'here':''}" aria-pressed="${i===a}">${x.n.replace('Act ','')==='After'?'After':x.n.replace('Act ','')}</button>`).join('');
 acts.forEach((_,i)=>$('ac'+i).onclick=()=>{act=i;trail();$('ac'+i).focus()});
 $('ascene').innerHTML=scene(a);$('ainfo').innerHTML=`<b>${A.n==='After'?A.t:A.n+': '+A.t}</b>${A.l}.${A.skip?' You can skip '+A.skip+'.':''}`;
 const M=Z.filter((z,i)=>i<p&&val('sk-'+z.n));$('miss').hidden=!M.length;$('miss').innerHTML='<b>Go back for these when you can</b><br>'+M.map((z,i)=>`<button id="mi${i}">${z.n}: ${z.r}. Got it</button>`).join('');
 M.forEach((z,i)=>$('mi'+i).onclick=()=>{put('sk-'+z.n,false);trail();home()});
 $('trail').innerHTML=Z.map((z,i)=>[z,i]).filter(([z])=>z.a===a).map(([z,i])=>{const d=i<p,c=i===p,sk=d&&val('sk-'+z.n);
  const cls=(d&&!sk?'dn':'')+(c?'cu':'')+(z.r?' gi':''),lab=`Level ${z.l}${z.k==='b'&&z.a<6?', act boss':z.k==='t'?', trial':''}`;
  return `<li id="z${i}" class="${cls}"><div class="nd">${svg(d&&!sk?'check':zi[z.k])}</div><div class="zn">`+(c?`<b>${z.n}</b><em>You are here. ${lab}</em><p>${z.d}</p>${z.r?`<span class="gift">Reward: ${z.r}</span>`:''}${tips({...z,o:1})}<div class="row"><button class="btn dk" data-z="n">Done, next place</button>${z.r?'<button class="btn" style="background:#f3d9c9" data-z="s">Skip for now</button>':''}</div>`
   :`<details class="zf"><summary><span><b>${z.n}</b><em>${sk?'Skipped. ':''}${lab}</em>${z.r&&(!d||sk)?`<span class="rw">${z.r}</span>`:''}</span></summary><p>${z.d}</p>${tips(z)}<button class="im" data-i="${i}">I am here</button></details>`)+'</div></li>'}).join('')};
$('trail').onclick=e=>{const b=e.target.closest('[data-z],[data-i]');if(!b)return;if(b.dataset.i)setPos(+b.dataset.i);else leave(b.dataset.z==='s');const n=$('z'+here());if(n)n.scrollIntoView({block:'center'})};
const toZone=n=>{const z=Z.find(x=>x.n===n);act=z.a;trail();view(1);$('z'+Z.indexOf(z)).scrollIntoView({block:'center'})};

/* home */
const go={z2:[2],z3:[3,2],z4:[2],z5:[3,0],a8:[2],a1:[3,0],a5:[3,2],b2:[2],b5:[3,0],c4:[3,0],c5:[3,0],d1:[3,2],d2:[3,2],d6:[3,1],e1:[3,0],e2:[3,0],e3:[3,2],e4:[3,2],e6:[3,2],f1:[3,2],f2:[3,2],f3:[3,1],f5:[2],f6:[2]};
const art=()=>`<rect width="800" height="160" fill="#7d1525"/><path d="M0 128Q400 96 800 128V160H0z" fill="#4b0c17"/><g transform="translate(80 38) scale(.95)"><path d="M60 24H540L600 44 540 64H60z" fill="#f4f7f8"/><path d="M60 44H600L540 64H60z" fill="#8b9aa3"/><path d="M42 0h20v88H42z" fill="#ffc593"/><path d="M-20 32h64v24h-64z" fill="#5b2a2c"/><circle cx="-28" cy="44" r="16" fill="#bdeefb"/></g><g fill="#e01e3c"><path d="M690 40q16 24 0 38-16-14 0-38zM724 70q12 18 0 29-12-11 0-29z"/></g>`;
const home=()=>{const s=stages[st.i],mine=at(lv),t=s.t,left=t.filter(x=>!val(x[0])),c=left[0],p=here(),z=Z[p];
 $('sl').textContent=`Step ${st.i+1} of ${stages.length}, from level ${s.l}`;$('sn').textContent=s.n;$('goal').innerHTML=w(s.g);
 $('sp').disabled=!st.i;$('sq').disabled=st.i===stages.length-1;
 $('peek').hidden=st.i===mine;$('pk').textContent=`Your step is ${mine+1}. You are looking at step ${st.i+1}.`;
 const un=k=>last&&last[0]===k?'<button class="lnk" data-u>Undo</button>':'';
 $('cz').innerHTML=`<svg viewBox="0 0 800 160" preserveAspectRatio="xMidYMax slice" aria-hidden="true">${scene(z?z.a:6)}</svg><div><small>${z?'Go here next, '+(z.a<6?acts[z.a].n:'endgame'):'Where to go'}</small>`+(z?`<h3>${z.n}</h3><p>${z.d}</p>${z.r?`<span class="gift">Reward: ${z.r}</span>`:''}<div class="row"><button class="btn" id="zd">Done</button><button class="lnk" id="zm">${z.b?'Boss tips and map':'See the map'}</button>${un('z')}</div>`:`<h3>You finished the route</h3><p>Keep clearing harder maps.</p><div class="row">${un('z')}</div>`)+'</div>';
 if(z){$('zd').onclick=()=>leave();$('zm').onclick=()=>{act=null;trail();view(1);$('z'+p).scrollIntoView({block:'center'})}}
 const m=stages[st.i+1];
 $('cb').innerHTML=`<svg viewBox="0 0 800 160" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${art()}</svg><div><small>${c?`Change your build, ${t.length-left.length+1} of ${t.length}`:'Your build'}</small>`+(c?`<h3 style="font-family:inherit;font-weight:800;font-size:23px;line-height:1.22">${w(c[1])}</h3><div class="row"><button class="btn" id="did">Done</button>${go[c[0]]?'<button class="lnk" id="show">Show me</button>':''}${un('b')}</div>`:`<h3>All done for now</h3><p>${m?(lv>=m.l?'You are ready for the next step.':`The next change comes at level ${m.l}.`):'Your build is complete. Look for better gear.'}</p><div class="row">${m&&lv>=m.l?'<button class="btn" id="nx">Next step</button>':''}${un('b')}</div>`)+'</div>';
 if($('did'))$('did').onclick=()=>{last=['b',c[0]];put(c[0],true);home()};
 if($('show'))$('show').onclick=()=>{const g=go[c[0]];g[0]===3?toBuild(st.i,g[1]):jump(st.i,g[0])};
 if($('nx'))$('nx').onclick=()=>jump(st.i+1);
 document.querySelectorAll('[data-u]').forEach(b=>b.onclick=()=>{if(last[0]==='b')put(last[1],false);else{put('pos',last[1]);if(last[2])put('sk-'+last[2],false);trail()}last=null;home()});
 $('todo').innerHTML=t.map(([id,x])=>`<li><label><input type="checkbox" id="${id}" ${val(id)?'checked':''}><span>${x}</span></label></li>`).join('');
 const n=soon.find(x=>x[0]>lv);$('soon').innerHTML=n?`Next unlock, <b>level ${n[0]}</b>: ${n[1]}`:'You have unlocked everything in this build.';
 $('you').textContent='You: '+lv;$('you').style.left=Math.max(9,spot(lv))+'%';$('fill').style.width=(spot(lv)*10-150)+'px';if(document.activeElement!==$('lv'))$('lv').value=lv};
const task=()=>{home();trail()};
$('todo').onchange=e=>{put(e.target.id,e.target.checked);home()};
$('sp').onclick=()=>jump(st.i-1);$('sq').onclick=()=>jump(st.i+1);$('bk').onclick=()=>jump(at(lv));
$('ld').onclick=()=>setLv(lv-1);$('lu').onclick=()=>setLv(lv+1);
$('lv').onchange=e=>{setLv(e.target.value);e.target.value=lv};$('lv').onfocus=e=>e.target.select();$('lv').onkeydown=e=>{if(e.key==='Enter')e.target.blur()};

/* help */
const hows=[['Make a new skill',['Right-click an <b>Uncut Skill Gem</b> in your bag.','Pick the skill you want.','Drag it to a button on your skill bar.']],
['Make a skill stronger',['Right-click an <b>Uncut Support Gem</b>.','Pick the support this guide shows in Build, Gems.','Press <kbd>G</kbd> to see your skills and put it on the right one.']],
['Spend passive points',['Press <kbd>P</kbd> to open the tree.','Open Build, Passives in this guide.','Take the points in the order shown.']],
['Take points back',['Go to the Hooded One in Clearfell.','Choose Refund Passives.','Refund only points that are not on the Passives map. The price is shown first.']],
['Lock a skill to a weapon set',['Press <kbd>G</kbd> to see your skills.','Open the skill.','Tick only the weapon set you want it to use.']],
['Get two weapon sets ready',['Open your bag with <kbd>I</kbd>.','Press <kbd>X</kbd> to swap sets.','Put weapons in each one.']],
['Stay alive',['Press <kbd>Space</kbd> to roll away from big attacks.','Use your life flask early, not at the last second.','Still dying? Tap Check my character on Home.']],
['Find my way',['Press <kbd>Tab</kbd> to show the map over the game.','Touch every waypoint you pass, so you can travel back.','Open Map in this guide and tap \u201cI am here\u201d.']],
['Start my first trial',['Beat Balbala in Act 2, Traitor\u2019s Passage.','Take the key she drops to the Trial of the Sekhemas.','Choose Master at Arms at the end.']]];
$('how').innerHTML=hows.map(([t,s],i)=>`<details class="fold" id="hw${i}"><summary>${t}</summary><ol>${s.map(x=>`<li>${x}</li>`).join('')}</ol></details>`).join('')+'<p style="grid-column:1/-1;margin-top:12px;color:var(--soft)">These are the usual PC keys. Yours may be different if you changed them.</p>';
$('rows').innerHTML=cmp.map(([n,k,g,c])=>`<div><b>${n}<small>${k}</small></b><span>${g}</span><span>${c}</span></div>`).join('');
arches('arch',15,80,235,95);arches('arch2',11,59,128,62);
