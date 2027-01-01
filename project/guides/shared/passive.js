/* passives: starts from the points you own and gives one point at a time */
const TN=T.n,TX={},ADJ=TN.map(()=>[]);TN.forEach((n,i)=>TX[n[4]]=i);T.e.forEach(([a,b])=>{ADJ[a].push(b);ADJ[b].push(a)});
const tn=i=>T.s[TN[i][3]][0],ts=i=>T.s[TN[i][3]][1];
const enc=s=>[...s].filter(i=>i).map(i=>TN[i][4].toString(36)).join('.'),dec=k=>new Set((val(k)||'').split('.').filter(Boolean).map(x=>TX[parseInt(x,36)]).filter(x=>x!==undefined));
const quest=v=>pts(v)-v+1,ekey=()=>st.i>4?(val('end')||'b'):'b';
let pk=0,mark=false,cam=null,sel=null;
/* cheapest way from a set of points to a goal; points on the planned route are slightly cheaper */
const way=(from,goal,pref,no)=>{const D=new Map(),P={},Q=[];from.forEach(i=>{if(!no.has(i)){D.set(i,0);Q.push([0,i])}});
 while(Q.length){let m=0;for(let j=1;j<Q.length;j++)if(Q[j][0]<Q[m][0])m=j;const[d,v]=Q.splice(m,1)[0];if(v===goal)break;if(d>D.get(v))continue;
  for(const u of ADJ[v]){if(no.has(u)&&u!==goal)continue;const c=d+(pref.has(u)?1:1.4);if(c<(D.get(u)??1e9)){D.set(u,c);P[u]=v;Q.push([c,u])}}}
 if(!D.has(goal))return null;const r=[];let v=goal;while(P[v]!==undefined&&!(from.has(v)&&!no.has(v))){r.push(v);v=P[v]}return{r:r.reverse(),P}};
const plan=()=>{const own=dec('tr'),tw=dec('tw'),pref=new Set(T.r[ekey()]);own.add(0);
 const con=new Set([0]),par={},q=[0];for(let h=0;h<q.length;h++)for(const u of [...ADJ[q[h]]].sort((a,b)=>pref.has(b)-pref.has(a)))if(own.has(u)&&!con.has(u)){con.add(u);par[u]=q[h];q.push(u)}
 const have=new Set(con),seq=[],G=[];
 T.g[ekey()].forEach(([ids,s])=>{let n=0;ids.forEach(g=>{if(have.has(g))return;const w=way(have,g,pref,new Set());if(!w)return;w.r.forEach(v=>{par[v]=w.P[v];have.add(v);seq.push(v);n++})});G.push({ids,s,n,done:!n,last:seq.length})});
 /* which points sit at the end of a branch: only those can take weapon set points */
 const need=new Set([0]),kids={};T.g[ekey()].forEach(([ids])=>ids.forEach(g=>{let v=g;while(v!==undefined&&!need.has(v)){need.add(v);v=par[v]}}));need.forEach(v=>{if(par[v]!==undefined)(kids[par[v]]??=[]).push(v)});
 const W=new Set();let cap=Math.max(0,quest(lv)-tw.size);
 const F=new Set(tw);seq.forEach(v=>{if(F.has(par[v])){F.add(v);W.add(v);cap--}});
 for(const g of G)for(const id of [...g.ids].reverse()){let v=id;while(cap>0&&v&&!con.has(v)&&TN[v][2]<2&&!W.has(v)&&(kids[v]||[]).every(k=>W.has(k)||tw.has(k))){W.add(v);cap--;v=par[v]}}
 const extra=[...con].filter(i=>!need.has(i));
 const ready=v=>con.has(par[v]);
 const nn=seq.find(v=>ready(v)&&!W.has(v))??seq.find(v=>ready(v)&&!F.has(v)),nw=seq.find(v=>ready(v)&&W.has(v));
 return{own,tw,con,par,seq,G,W,extra,nn,nw,need}};
let PLN=null;
const dirs=[['right',0],['down and right',45],['down',90],['down and left',135],['left',180],['up and left',225],['up',270],['up and right',315]];
const dirOf=(a,b)=>{const d=(Math.atan2(TN[b][1]-TN[a][1],TN[b][0]-TN[a][0])*180/Math.PI+360)%360;return dirs[Math.round(d/45)%8]};
const isAt=i=>tn(i)==='Attribute';
const nextP=()=>pk?PLN.nw:PLN.nn;
const focusOn=i=>{const p=PLN.par[i]??0,x=(TN[i][0]+TN[p][0])/2,y=(TN[i][1]+TN[p][1])/2;cam={x,y,w:Math.max(3000,Math.hypot(TN[i][0]-TN[p][0],TN[i][1]-TN[p][1])*3)}};
const whole=()=>{const a=[0,...PLN.con,...PLN.seq].map(i=>TN[i]),X=a.map(n=>n[0]),Y=a.map(n=>n[1]),x0=Math.min(...X),x1=Math.max(...X),y0=Math.min(...Y),y1=Math.max(...Y),r=ratio();cam={x:(x0+x1)/2,y:(y0+y1)/2,w:Math.max(x1-x0,(y1-y0)*r)*1.18}};
const ratio=()=>{const b=$('map').getBoundingClientRect();return b.height&&b.width?b.width/b.height:1.5};
const vb=()=>{const h=cam.w/ratio();$('map').setAttribute('viewBox',`${cam.x-cam.w/2} ${cam.y-h/2} ${cam.w} ${h}`)};
const paint=()=>{if(!cam)return;const r=ratio(),u=cam.w/100,h=cam.w/r,near=cam.w<5200,big=near?Math.max(34,u*1.5):Math.max(40,u*.62),nx=mark?null:nextP(),up=mark?[]:PLN.seq,ord=new Map(up.map((v,i)=>[v,i+1])),ex=new Set(PLN.extra);
 const inV=n=>Math.abs(n[0]-cam.x)<cam.w*1.1&&Math.abs(n[1]-cam.y)<h*1.1;
 let s='';T.e.forEach(([a,b])=>{if(!inV(TN[a])&&!inV(TN[b]))return;const o=PLN.con.has(a)&&PLN.con.has(b),n=!o&&!mark&&(PLN.par[a]===b||PLN.par[b]===a);s+=`<path d="M${TN[a][0]} ${TN[a][1]}L${TN[b][0]} ${TN[b][1]}" stroke="${o?'#fff1e4':n?'#7fb9c9':'#4a2a34'}" stroke-width="${u*(o||n?.7:.35)}"/>`});
 TN.forEach((n,i)=>{if(!i||!inV(n))return;const o=PLN.con.has(i),p=ord.has(i),k=n[2],R=(o||p||near?big:Math.min(big,40))*(k===2?1.9:k===1?1.55:1);
  s+=`<circle cx="${n[0]}" cy="${n[1]}" r="${R}" fill="${o?(ex.has(i)?'#ff9d5c':'#fff1e4'):p?'#2a5f6e':'#2a151b'}" stroke="${o?(ex.has(i)?'#ff9d5c':'#fff1e4'):p?'#bdeefb':'#6b4450'}" stroke-width="${o||p?u*.35:Math.min(u*.35,14)}"/>`;
  if(near&&p&&ord.get(i)<100&&i!==nx)s+=`<text x="${n[0]}" y="${n[1]+R*.36}" text-anchor="middle" font-size="${R*1.05}" font-weight="800" fill="#fff">${ord.get(i)}</text>`});
 /* names, nearest goals first; a name that would cover another one is left out */
 const fs=u*(near?2.35:2.2),box=[],put1=(i,must)=>{const n=TN[i],t=tn(i),W2=t.length*fs*.27,y=n[1]+(near?big*1.55:big)+fs*1.05;if(!inV(n))return;if(!must&&box.some(b=>Math.abs(b[0]-n[0])<b[2]+W2+u&&Math.abs(b[1]-y)<fs*1.15))return;box.push([n[0],y,W2]);
  s+=`<text x="${n[0]}" y="${y}" text-anchor="middle" font-size="${fs}" font-weight="700" fill="${ord.has(i)||PLN.con.has(i)?'#fff':'#cfaeb4'}" stroke="#120508" stroke-width="${u*.5}" paint-order="stroke">${t}</text>`};
 if(nx!=null)box.push([TN[nx][0],TN[nx][1],u*7]);box.push([TN[0][0],TN[0][1]-big*2.6,u*5]);
 PLN.G.forEach(g=>{if(!mark)put1(g.ids[g.ids.length-1])});if(cam.w<9000)TN.forEach((n,i)=>{if(n[2]&&n[2]<3&&!PLN.G.some(g=>!mark&&g.ids[g.ids.length-1]===i))put1(i)});
 s+=`<circle cx="${TN[0][0]}" cy="${TN[0][1]}" r="${big*2}" fill="#e01e3c" stroke="#fff" stroke-width="${u*.4}"/><text x="${TN[0][0]}" y="${nx!=null&&TN[nx][1]<TN[0][1]&&Math.hypot(TN[nx][0]-TN[0][0],TN[nx][1]-TN[0][1])<u*22?TN[0][1]+big*2+u*3.6:TN[0][1]-big*2.6}" text-anchor="middle" font-size="${u*3}" font-weight="800" fill="#fff">Start</text>`;
 if(nx!=null){const n=TN[nx];s+=`<circle class="pu" cx="${n[0]}" cy="${n[1]}" r="${big*2.6}" fill="none" stroke="#ffe14d" stroke-width="${u*.9}"/><circle cx="${n[0]}" cy="${n[1]}" r="${big*1.5}" fill="#ffe14d"/><text x="${n[0]}" y="${TN[PLN.par[nx]??0][1]<n[1]?n[1]+big*2.6+u*3.2:n[1]-big*3.2}" text-anchor="middle" font-size="${u*3}" font-weight="800" fill="#ffe14d" stroke="#120508" stroke-width="${u*.6}" paint-order="stroke">Take this</text>`}
 $('map').innerHTML=s;vb()};
const attr=()=>ATTR;
const take=(i,w)=>{const o=dec('tr');o.add(i);last=['p',i,w];put('tr',enc(o));if(w){const t=dec('tw');t.add(i);put('tw',enc(t))}put('tq',1);cam=null;route()};
const undoP=()=>{const[,i,w]=last,o=dec('tr');o.delete(i);put('tr',enc(o));if(w){const t=dec('tw');t.delete(i);put('tw',enc(t))}last=null;cam=null;route()};
const route=()=>{PLN=plan();const P=PLN,used=P.con.size-1,all=pts(lv),q=quest(lv),nx=nextP(),fresh=!used&&!val('tq')&&lv>2;
 $('pkind').hidden=mark||fresh||!q;$('pkind').innerHTML=['Normal point','Weapon set point'].map((t,i)=>`<button id="pk_${i}" aria-pressed="${pk===i}">${t}</button>`).join('');[0,1].forEach(i=>$('pk_'+i).onclick=()=>{pk=i;cam=null;route();$('pk_'+i).focus()});
 $('ph').textContent=mark?'Mark the points you have':'Your next passive point';
 let h;
 if(mark)h=`<h3>${used} of about ${all} marked</h3><p>Tap the <b>last point on each branch</b> you took in the game. The guide fills in the way there. Tap a point again to remove it.</p><div class="row"><button class="btn" id="mdone">Done, show my next point</button><button class="lnk" id="mclr">Clear all</button></div>`;
 else if(fresh)h=`<h3>Have you spent any points yet?</h3><p>If you have, mark them first. Then the route starts from your own tree, whichever way you went.</p><div class="row"><button class="btn" id="q1">Yes, let me mark them</button><button class="lnk" id="q0">No, my tree is empty</button></div>`;
 else if(nx==null)h=pk?`<h3>Save this point for now</h3><p>Weapon set points only fit at the end of a branch. Take a few more normal points first, then come back.</p>`:`<h3>Your tree is finished</h3><p>Every point on this route is taken.</p>`;
 else{const p=P.par[nx],[t,a]=dirOf(p,nx),g=P.G.find(g=>!g.done&&P.seq.indexOf(nx)<g.last),left=P.seq.slice(P.seq.indexOf(nx),g.last).length;
  h=`<small>${used} point${used===1?'':'s'} taken, about ${all} at level ${lv}</small><h3>${tn(nx)}</h3>${why[tn(nx)]?`<p><b>${why[tn(nx)]}</b></p>`:''}<p>${isAt(nx)?attr():ts(nx).split(' / ').join('. ')+'.'}</p><div class="way"><svg class="ic" viewBox="0 0 48 48" aria-hidden="true"><g transform="rotate(${a} 24 24)"><path d="M6 24h36M28 10l14 14-14 14"/></g></svg><span>${p?(last&&last[0]==='p'&&last[1]===p?'From the point you just took':isAt(p)?'From the point next to it':`From <b>${tn(p)}</b>`):'From your starting circle'}, go <b>${t}</b>.${left>1?`<br>${left} more to reach ${tn(g.ids[g.ids.length-1])}.`:''}</span></div>${pk?'<p style="margin-top:10px">At the top of the tree, choose Weapon Set 1, then click it. If you use more weapon sets, click it for those too.</p>':''}<div class="row"><button class="btn" id="pn">Got it, next point</button>${last&&last[0]==='p'?'<button class="lnk" id="pu">Undo</button>':''}</div>`}
 $('pcard').innerHTML=h;
 const on=(i,f)=>{if($(i))$(i).onclick=f};on('pn',()=>{take(nx,pk);$('pn')?.focus({preventScroll:true})});on('pu',undoP);on('q0',()=>{put('tq',1);route()});
 const mk=()=>{mark=true;put('tq',1);cam=null;route()};on('q1',mk);on('mdone',()=>{mark=false;pk=0;cam=null;route()});on('mclr',()=>{put('tr','');put('tw','');cam=null;route()});
 $('pmk').onclick=()=>{mark=!mark;put('tq',1);cam=null;route()};$('pmk').setAttribute('aria-pressed',mark);
 $('pinfo').innerHTML=P.extra.length&&!mark?`<b>${P.extra.length} of your points ${P.extra.length===1?'is':'are'} not needed here</b> (orange on the map). Keep them for now, or take them back at the Hooded One when you have gold.`:'';
 $('pkey').innerHTML=[['#fff1e4','You have it'],['#ffe14d','Take this now'],['#2a5f6e;box-shadow:0 0 0 2px #bdeefb','Coming up'],...(P.extra.length?[['#ff9d5c','Not needed']]:[])].map(([c,t])=>`<span><i style="background:${c}"></i>${t}</span>`).join('');
 $('ptip').innerHTML=`<b>Can\u2019t find it in the game?</b><p>This map points the same way as the game. Press P, zoom out, and find your starting circle ${START}. You can also type the point\u2019s name in the search box on the passive tree, and it lights up.</p><b>The game won\u2019t let you take it?</b><p>It has to touch a point you already have. If it doesn\u2019t, tap \u201cMark my points\u201d so the guide matches your tree.</p>${q?`<b>What are weapon set points?</b><p>Some quests give these instead of normal points. You have about ${q} by level ${lv}. Tap \u201cWeapon set point\u201d above the card to see where they go.</p>`:''}`;
 $('legs').innerHTML=P.G.filter(g=>g.s<=st.i||!g.done&&g===P.G.find(x=>!x.done)).map((g,i)=>{const id=g.ids[g.ids.length-1];return `<li><button data-g="${id}" class="${g.done?'dn':''}"><i>${g.done?'\u2713':i+1}</i><span><b>${tn(id)}</b>${why[tn(id)]||ts(id).split(' / ')[0]}</span><em>${g.done?'':g.n+' pt'+(g.n>1?'s':'')}</em></button></li>`}).join('');
 if(!cam){if(mark){const c=[...P.con].map(i=>TN[i]),X=c.map(n=>n[0]),Y=c.map(n=>n[1]);cam={x:(Math.min(...X)+Math.max(...X))/2,y:used?(Math.min(...Y)+Math.max(...Y))/2:TN[0][1]+DOWN*1700,w:Math.max(6500,(Math.max(...X)-Math.min(...X))*1.5)}}else nx!=null?focusOn(nx):whole()}paint()};
$('legs').onclick=e=>{const b=e.target.closest('[data-g]');if(b){focusOn(+b.dataset.g);paint();$('pmap').scrollIntoView({block:'center'})}};
$('pgo').onclick=()=>{const n=nextP();if(mark){mark=false;cam=null;route()}else if(n!=null){focusOn(n);paint()}};$('pall').onclick=()=>{whole();paint()};
const zoom=f=>{cam.w=Math.max(1300,Math.min(26000,cam.w*f));paint()};$('zi').onclick=()=>zoom(.68);$('zo').onclick=()=>zoom(1.47);
{const M=$('map'),pt=new Map();let moved=0,d0=0;const sz=()=>M.getBoundingClientRect();
 M.addEventListener('pointerdown',e=>{pt.set(e.pointerId,[e.clientX,e.clientY]);M.setPointerCapture(e.pointerId);if(pt.size===1)moved=0;else d0=0});
 M.addEventListener('pointermove',e=>{const p=pt.get(e.pointerId);if(!p)return;const k=cam.w/sz().width;if(pt.size===1){const dx=e.clientX-p[0],dy=e.clientY-p[1];moved+=Math.abs(dx)+Math.abs(dy);if(moved>8){cam.x-=dx*k;cam.y-=dy*k;vb()}}
  pt.set(e.pointerId,[e.clientX,e.clientY]);if(pt.size===2){moved=99;const[a,b]=[...pt.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(d0){cam.w=Math.max(1300,Math.min(26000,cam.w*d0/d));vb()}d0=d}});
 const end=e=>{if(!pt.has(e.pointerId))return;pt.delete(e.pointerId);if(pt.size)return;if(moved>8){paint();return}if(e.type==='pointercancel')return;tap(e)};M.addEventListener('pointerup',end);M.addEventListener('pointercancel',end);
 const tap=e=>{const b=sz(),k=cam.w/b.width,x=cam.x+(e.clientX-b.left-b.width/2)*k,y=cam.y+(e.clientY-b.top-b.height/2)*k;let m=null,md=(26*k)**2;TN.forEach((n,i)=>{const d=(n[0]-x)**2+(n[1]-y)**2;if(i&&d<md){md=d;m=i}});if(m==null)return;
  if(!mark){$('pinfo').innerHTML=`<b>${tn(m)}:</b> ${ts(m).split(' / ').join('. ')}`;return}
  const o=dec('tr');if(o.has(m)){o.delete(m);const c=new Set([0]),q=[0];for(const v of q)for(const u of ADJ[v])if(o.has(u)&&!c.has(u)){c.add(u);q.push(u)}put('tr',enc(c))}
  else{const f=new Set([0,...PLN.con]),w=way(f,m,new Set(T.r[ekey()]),new Set());if(w){w.r.forEach(v=>o.add(v));put('tr',enc(o))}}
  const c=cam;route();cam=c;paint()}}
addEventListener('resize',()=>{if(!$('g1').hidden&&!$('v3').hidden&&cam)paint()});
