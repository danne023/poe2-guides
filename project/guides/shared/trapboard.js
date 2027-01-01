/* trap board: seen from above. Every press is one turn, and the boss moves once per turn */
const TBX=[90,205,320,435,550],TBY=[75,200,325];
const TBK={R:['Shrapnel Trap','trap',112,'#c9b48f'],F:['Freezing Trap','snow',98,'#9fe0ff'],C:['Concussive Trap','shat',84,'#ffb37a'],U:['Cluster Trap','bombs',150,'#ff8f7a']};
let tb=null,tsel='R',thint=null;
const tbKit=()=>lv<6?['R','F']:lv<52?['R','F','C']:['R','F','U'],tbMax=()=>{const m=lv>=22?1:0;return{R:2+m,F:2+m,C:2+m,U:2+m}},tbRel=()=>lv<31?'Step out':'Detonate';
const tbNew=()=>({y:[90,200],b:[550,200],hp:100,tr:[],u:tbMax(),hid:0,c:null,cl:0,ice:0,fz:0,mt:0,hr:3,cd:0,n:0,bl:[],m:'He walks to you. Press Shroud first, so he walks to your copy.',g:null});
const tdist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
const tbHit=(s,t,bonus)=>{const ok=tdist(t.p,s.b)<=TBK[t.k][2];let d=0,x='';s.bl.push({p:t.p,k:t.k,ok});if(!ok)return 0;
 if(t.k==='R'){d=8;s.mt=Math.min(6,s.mt+2)}if(t.k==='U'){d=17;s.mt=Math.min(6,s.mt+2)}
 if(t.k==='F'){d=6+s.mt*3;s.mt=0;s.fz++;if(s.fz>1){s.fz=0;s.ice=3}}
 if(t.k==='C'){d=s.ice?34:3;s.ice=0}
 d*=bonus;s.hp=Math.max(0,s.hp-d);return d};
const tbBoss=s=>{if(s.hp<=0)return;if(s.cd)s.cd--;if(s.ice){s.ice--;return}
 const T=s.hid?s.c:s.y;if(T){const d=tdist(T,s.b),k=Math.min(100,Math.max(0,d-46));if(d>0){s.b=[s.b[0]+(T[0]-s.b[0])/d*k,s.b[1]+(T[1]-s.b[1])/d*k]}}
 if(s.hid){if(s.c&&tdist(s.c,s.b)<60&&--s.cl<0){s.c=null;s.hid=0;s.m+=' Your copy broke, and he sees you again.'}}
 else{const i=s.tr.findIndex(t=>tdist(t.p,s.b)<62);if(i>=0){const t=s.tr.splice(i,1)[0],d=tbHit(s,t,1);s.m+=` He stepped on your ${TBK[t.k][0]}. ${Math.round(d)} damage.`}
  if(s.hp>0&&tdist(s.y,s.b)<60){s.hr--;s.g=false;s.m=s.hr>0?'He hit you. Use Shroud to get away.':'You died. Vanish before he reaches you.'}}};
const tbAct=(s,a,p)=>{if(s.hp<=0||s.hr<=0)return false;s.bl=[];
 if(a==='H'){if(s.cd){s.m=`Shroud is ready in ${s.cd} turn${s.cd>1?'s':''}.`;s.g=false;return false}
  let far=null;for(const x of[90,550])for(const y of TBY){const q=[x,y];if(!far||tdist(q,s.b)>tdist(far,s.b))far=q}
  s.n++;s.c=s.y;s.cl=3;s.y=far;s.hid=1;s.cd=6;const M=tbMax();for(const k in s.u)s.u[k]=Math.min(M[k],s.u[k]+1);s.m='You are hidden. He goes for your copy. Put traps around it.';s.g=true;tbBoss(s);return true}
 if(a==='D'){if(!s.tr.length){s.m='There are no traps on the floor yet.';s.g=false;return false}
  s.n++;const n=s.tr.length,bon=s.hid?1.4:1,had=s.hid;let d=0;s.tr.forEach(t=>d+=tbHit(s,t,bon));const hit=s.bl.filter(b=>b.ok).length;s.tr=[];if(lv<31)s.hid=0;
  s.m=hit?`${hit} of ${n} traps hit. ${Math.round(d)} damage${had?', more because you were hidden':''}.`:'All traps missed. Wait until he stands in the circles.';s.g=hit>n/2;
  if(hit&&!had)s.m+=' From hiding it does more.';if(s.bl.some(b=>b.k==='C'&&b.ok)&&d<12)s.m+=' Concussive Trap needs ice. Freeze him with two Freezing Traps first.';tbBoss(s);return true}
 if(!s.u[a]){s.m=`No ${TBK[a][0]} left. Shroud gives every trap one use back.`;s.g=false;return false}
 s.n++;s.u[a]--;s.tr.push({k:a,p});const at=s.hid&&s.c?s.c:s.b;s.g=s.hid?true:null;s.m=s.hid?`${TBK[a][0]} waits. Nobody can set it off while you are hidden.`:`${TBK[a][0]} is down. You are not hidden, so he can set it off early.`;tbBoss(s);return true};
/* what the guide would do next */
const tbBest=s=>{const near=(q,ex)=>{let m=null;for(const x of TBX)for(const y of TBY){const p=[x,y],d=tdist(p,q);if(!m||d<m[0])m=[d,p]}return m[1]};
 if(!s.hid){if(!s.cd)return['H'];if(s.tr.some(t=>tdist(t.p,s.b)<TBK[t.k][2]))return['D'];const k=tbKit().find(k=>s.u[k]);return k&&!s.ice?[k,near([(s.b[0]+s.y[0])/2,(s.b[1]+s.y[1])/2])]:['W']}
 const there=!s.c||tdist(s.c,s.b)<60,order=lv<6?['R','F','R','F']:lv<52?['R','F','F','C','C','C','R']:['R','U','U','U','F','F','R'],left=[...s.tr.map(t=>t.k)],nx=order.find(k=>{const i=left.indexOf(k);if(i>=0){left.splice(i,1);return false}return s.u[k]>0});
 if(there&&(s.cl<=0||!nx)&&s.tr.length)return['D'];if(!nx||(there&&s.cl<=0))return['W'];const c=s.c||s.b;return[nx,near([c[0]+(s.b[0]-c[0])*.18,c[1]+(s.b[1]-c[1])*.18])]};
const tbPar=()=>{const s=tbNew();for(let i=0;i<60&&s.hp>0&&s.hr>0;i++){const[a,p]=tbBest(s);if(a==='W'){tbWait(s);continue}if(!tbAct(s,a,p))tbWait(s)}return s.hp>0?0:s.n};
const tbWait=s=>{s.n++;s.bl=[];s.m='You wait one turn.';s.g=null;tbBoss(s)};
const TIC={R:'<path d="M-9 6L0-10 9 6z"/><path d="M-4 11h8"/>',F:'<path d="M0-11v22M-9.500-5.500l19 11M9.500-5.500l-19 11"/>',C:'<path d="M0-11l3 7 7-2-4 6 4 6-7-2-3 7-3-7-7 2 4-6-4-6 7 2z"/>',U:'<circle cx="-5" cy="4" r="4"/><circle cx="5" cy="4" r="4"/><circle cy="-5" r="4"/>'};
const mineUI=()=>{if($('tbs')&&tb&&tb.key===lv)return tbDraw();tb=tbNew();tb.key=lv;tsel='R';thint=null;
 $('mine').innerHTML=`<div class="tbd"><svg id="tbs" viewBox="0 0 640 400" role="group" aria-label="The fight seen from above. Choose a spot for your trap"><rect width="640" height="400" rx="14" fill="#15323a"/><path d="M0 137h640M0 262h640M147 0v400M262 0v400M377 0v400M492 0v400" stroke="#1d4049" stroke-width="2"/><g id="tbz"></g><g id="tbt"></g><g id="tbc"><circle r="21" fill="#9fe0ff" fill-opacity=".18" stroke="#bdeefb" stroke-width="3" stroke-dasharray="6 5"/><path d="M-10 12Q-10-12 0-14 10-12 10 12z" fill="#bdeefb" opacity=".55"/></g>
 <g id="tbb"><circle r="62" fill="none" stroke="#ff9a9a" stroke-opacity=".5" stroke-width="2" stroke-dasharray="4 7"/><circle r="28" fill="#5a3a62" stroke="#f3e6d6" stroke-width="4"/><path d="M-21-20l-10-20 22 8zM21-20l10-20-22 8z" fill="#f3e6d6"/><circle cx="-10" cy="-3" r="5" fill="#ffd27a"/><circle cx="10" cy="-3" r="5" fill="#ffd27a"/><path d="M-9 12h18" stroke="#f3e6d6" stroke-width="4"/><g id="tbi"><path d="M-34 28l10-44 14 22 12-40 14 38 10-26 10 50z" fill="#9fe4ff" opacity=".75"/></g></g>
 <g id="tby"><circle r="19" fill="#0f6b66" stroke="#fff" stroke-width="4"/><path d="M-9 9Q-10-11 0-13 10-11 9 9z" fill="#08171a"/></g><g id="tbp"></g></svg></div>
 <div class="hpb"><i id="tbh"></i></div><p id="tbm" aria-live="polite"></p><div class="tk" id="tbk"></div>
 <div class="row" style="margin-top:12px"><button class="btn" id="tbg">Show me a good move</button><button class="lnk" id="tbw">Wait one turn</button><button class="lnk" id="tbr">Start over</button></div>
 <p class="note">Pick a trap, then tap a spot. The circle shows how far it reaches. Damage and distances are made up. The rules are real.</p>`;
 $('tbp').innerHTML=TBX.flatMap(x=>TBY.map(y=>`<g class="tsp" role="button" tabindex="0" data-p="${x},${y}" aria-label="Spot ${TBX.indexOf(x)+1}, row ${TBY.indexOf(y)+1}"><rect x="${x-57}" y="${y-62}" width="114" height="124" fill="transparent"/><circle cx="${x}" cy="${y}" r="6"/></g>`)).join('');
 const go=e=>{const g=e.target.closest('[data-p]');if(!g||tb.hp<=0||tb.hr<=0)return;thint=null;tbAct(tb,tsel,g.dataset.p.split(',').map(Number));if(!tb.u[tsel])tsel=tbKit().find(k=>tb.u[k])||tsel;tbDraw()};
 $('tbp').onclick=go;$('tbp').onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();go(e)}};
 $('tbk').onclick=e=>{const b=e.target.closest('[data-k]');if(!b)return;const k=b.dataset.k;thint=null;if(k==='H'||k==='D')tbAct(tb,k);else tsel=k;tbDraw();$('tbk').querySelector(`[data-k="${k}"]`)?.focus({preventScroll:true})};
 $('tbr').onclick=()=>{tb=null;mineUI()};$('tbw').onclick=()=>{thint=null;if(tb.hp>0&&tb.hr>0){tbWait(tb);tbDraw()}};
 $('tbg').onclick=()=>{if(tb.hp<=0||tb.hr<=0){tb=null;return mineUI()}const[a,p]=tbBest(tb);thint=p||null;if(TBK[a])tsel=a;tb.m=a==='H'?'Press Shroud. Your copy keeps him busy.':a==='D'?`Press ${tbRel()} now. He stands in your circles.`:a==='W'?'Wait one turn. He is still walking to your copy.':`Put ${TBK[a][0]} on the yellow spot.`;tb.g=null;tb.pk=a;tbDraw()};
 tbDraw()};
const tbDraw=()=>{const s=tb,mv=(id,p,o=1)=>{$(id).style.transform=`translate(${p[0]}px,${p[1]}px)`;$(id).style.opacity=o},done=s.hp<=0,dead=s.hr<=0,T=TBK[tsel];
 mv('tbb',s.b);mv('tby',s.y,s.hid?.5:1);mv('tbc',s.c||s.y,s.c?1:0);$('tbi').style.opacity=s.ice?1:0;$('tbh').style.width=s.hp+'%';
 const by={};$('tbt').innerHTML=s.tr.map(t=>{const k=t.p.join(),n=by[k]=(by[k]||0)+1,x=t.p[0]+[-19,19,-19,19,0,0,-34,34][(n-1)%8],y=t.p[1]+[-19,-19,19,19,-36,36,0,0][(n-1)%8];return `<g transform="translate(${x} ${y})"><circle r="17" fill="#08171a" stroke="${TBK[t.k][3]}" stroke-width="3"/><g fill="none" stroke="${TBK[t.k][3]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">${TIC[t.k]}</g></g>`}).join('');
 $('tbz').innerHTML=s.bl.map(b=>`<circle class="tbo" cx="${b.p[0]}" cy="${b.p[1]}" r="${TBK[b.k][2]}" fill="${b.ok?TBK[b.k][3]:'#8a8f92'}" fill-opacity="${b.ok?.34:.1}" stroke="${b.ok?TBK[b.k][3]:'#8a8f92'}" stroke-width="3"/>`).join('')+(s.bl.length?'':[...new Map(s.tr.map(t=>[t.p.join()+t.k,t])).values()].map(t=>`<circle cx="${t.p[0]}" cy="${t.p[1]}" r="${TBK[t.k][2]}" fill="none" stroke="${TBK[t.k][3]}" stroke-opacity=".6" stroke-width="2" stroke-dasharray="5 7"/>`).join(''))+(thint?`<circle cx="${thint[0]}" cy="${thint[1]}" r="30" fill="#ffe14d" fill-opacity=".3" stroke="#ffe14d" stroke-width="4"/>`:'');
 const par=done?tbPar():0;if(done&&!s.sv){s.sv=1;const o=+val('tb-best')||0;if(!o||s.n<o)put('tb-best',s.n)}
 $('tbm').className=done||s.g?'gd':dead||s.g===false?'bd2':'';$('tbm').innerHTML=done?`<b>Beaten in ${s.n} turns.</b> ${par?(s.n<=par?'As good as the guide.':`The guide needs ${par}.`):''} Your best: ${val('tb-best')}.`:s.m;
 $('tbk').innerHTML=[['H','Shroud','dash',s.cd?`Ready in ${s.cd}`:'Vanish'],...tbKit().map(k=>[k,TBK[k][0],TBK[k][1],`${s.u[k]} left`]),['D',tbRel(),'boom',s.tr.length?`${s.tr.length} on the floor`:'No traps yet']].map(([k,n,i,x])=>`<button data-k="${k}" ${done||dead?'disabled':''} ${TBK[k]?`aria-pressed="${k===tsel}"`:''} class="${(k==='H'&&s.cd)||(TBK[k]&&!s.u[k])||(k==='D'&&!s.tr.length)?'mt0':''}${s.pk===k?' pk':''}">${svg(i)}<b>${n}</b><small>${x}</small></button>`).join('');s.pk=null;$('tbg').textContent=done||dead?'Play again':'Show me a good move'};
