/* home: one thing at a time */
const met=c=>c==null||(typeof c==='number'?lv>=c:here()>Z.findIndex(z=>z.n===c));
const split=t=>{const i=t.search(/\. (?=[A-Z])/);return i<0?[t,'']:[t.slice(0,i),t.slice(i+2)]};
const pic=k=>`<svg viewBox="0 0 800 210" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${ART(k)}</svg>`;
const queue=()=>{const Q=[],me=at(lv),s=stages[me];
 if(me>4&&!val('end'))Q.push({k:'end',t:'Choose your ending'});
 s.t.forEach(([id,x])=>{if(!val(id)&&met(WHEN[id])&&!(val('sn-'+id)>=lv))Q.push({k:'b',id,t:split(x)[0],d:split(x)[1]})});
 const P=plan(),u=P.con.size-1,n=pts(lv)-u;if(val('tq')&&n>0&&P.nn!=null&&!(val('sn-pp')>=lv))Q.push({k:'p',id:'pp',t:n>1?`Spend ${n} passive points`:'Spend 1 passive point',d:`Next is <b>${tn(P.nn)}</b>.`});
 else if(!val('tq')&&lv>2&&!(val('sn-pp')>=lv))Q.push({k:'p',id:'pp',t:'Set up your passive tree',d:'Mark the points you have once. After that, the guide tells you the next one.'});
 const p=here(),z=Z[p];if(z)Q.push({k:'z',z,p,t:z.n,d:z.d});return Q};
const TL=()=>{const o=[];stages.forEach((s,i)=>s.t.forEach(([id,x],k)=>{if(o.some(e=>e.id===id))return;const c=WHEN[id];let p=typeof c==='string'?Z.findIndex(z=>z.n===c)+.5:Z.findIndex(z=>z.l>=(c||s.l));if(p<0)p=Z.length;o.push({k:'b',id,t:split(x)[0],d:split(x)[1],step:i,p:Math.max(p,i?Z.findIndex(z=>z.l>=s.l)-.001:0),o:i*10+k})}));
 Z.forEach((z,p)=>o.push({k:'z',z,p,t:z.n,d:z.d,o:999}));return o.sort((a,b)=>Math.floor(a.p*2)-Math.floor(b.p*2)||a.o-b.o)};
const skipped=()=>{const me=at(lv),q=queue()[0];return stages.slice(0,me+1).flatMap((s,i)=>s.t.filter(([id])=>!val(id)&&met(WHEN[id])&&id!==q?.id&&(i<me||val('sn-'+id)>0)).map(([id,x])=>({id,x})))};
let bi=null;
const showMe=q=>{if(q.k==='p')return toBuild(at(lv),1);const ng=needG(q.t+'. '+(q.d||''));if(ng.length){toBuild(q.step??at(lv),0);const c=[...document.querySelectorAll('.sk2')].find(c=>c.dataset.n===ng[0]);if(c)c.scrollIntoView({block:'center'});return}const g=go[q.id];jump(q.step??at(lv));g[0]===3?toBuild(st.i,g[1]):jump(st.i,g[0])};
const picks=()=>`<div id="picks">${ENDS.map(([k,n,d])=>`<button data-end="${k}" aria-pressed="${(val('end')||'')===k}"><strong>${n}</strong>${d}</button>`).join('')}</div>`;
const home=()=>{const T0=TL(),Q=queue(),live=Q[0],li=Math.max(0,T0.findIndex(e=>live&&(e.k==='b'?e.id===live.id:live.k==='z'?e.p===live.p&&e.k==='z':e.k==='z'&&e.p===here())));
 if(bi!=null&&(bi===li||!T0[bi]))bi=null;const look=bi!=null,q=look?T0[bi]:live,r=look?null:Q[1],me=at(lv),un=last?'<button data-u>Undo</button>':'';

 const lab={b:'Change your build',p:'Passive tree',z:q?.z?(q.z.a<6?'Go here, '+acts[q.z.a].n:'Go here'):'',end:'Big choice'};
 if(!q)$('now').innerHTML=pic('z')+'<div class="bd"><span class="tag">All done</span><h2>You finished the guide</h2><p>Keep clearing harder maps and look for better gear.</p></div>';
 else $('now').innerHTML=`<div class="nav2"><button id="bb" ${(look?bi:li)?'':'disabled'} aria-label="Look at the one before">&lsaquo; Before</button><button id="bf" ${(look?bi:li)<T0.length-1?'':'disabled'} aria-label="Look at the one after">After &rsaquo;</button></div>`+(q.k==='z'?`<svg viewBox="0 0 800 160" preserveAspectRatio="xMidYMax slice" aria-hidden="true">${scene(q.z.a)}</svg>`:pic(q.k==='b'?(go[q.id]?(go[q.id][0]===2?'fight':['gem','tree','gear'][go[q.id][1]]||'gem'):'trial'):q.k==='p'?'tree':'trial'))
  +`<div class="bd"><span class="tag">${look?(q.k==='z'?(q.p<here()?'Already past':q.p===here()?'You are here':'Later'):val(q.id)?'Done':q.step>me?'Later':'Not done')+', '+(q.k==='z'?acts[q.z.a].n:'step '+(q.step+1)):lab[q.k]}</span><h2>${q.t}</h2>${q.d?`<p>${q.k==='p'?q.d:w(q.d)}</p>`:''}${q.z?.r?`<span class="gift">You get: ${q.z.r}</span>`:''}${q.k==='b'?needG(q.t+'. '+(q.d||'')).slice(0,3).map(n=>`<span class="ng">${raw(kindOf(GS[n]),GS[n],46)}<span><b>${n}</b>${KN[kindOf(GS[n])]}, level ${GS[n]} or higher. ${where(kindOf(GS[n]),GS[n])}</span></span>`).join(''):''}`
  +(q.k==='end'?'<p>You can change this later in the whole plan. It never costs you your character.</p>'+picks():q.k==='p'?'<div class="go"><button class="big" id="shw">Show me</button><div class="sm"><button id="ltr">Later</button>'+un+'</div></div>'
  :`<div class="go">${look?`<button class="big" id="bset">${q.k==='z'?'I am here now':val(q.id)?'Mark as not done':'Mark as done'}</button>`:`<button class="big" id="did">${q.k==='z'?'I did this':'Done'}</button>`}<div class="sm">${q.k==='z'?`<button id="shw">${q.z.b?'How to beat the boss':'See the map'}</button>`:(go[q.id]||needG(q.t+'. '+(q.d||'')).length?'<button id="shw">Show me how</button>':'')+(look?'':'<button id="ltr">I can\u2019t yet</button>')}${look?'<button id="bnow">Back to now</button>':un}</div></div>`)+'</div>';
 $('then').innerHTML=r?`After this: <b>${r.k==='z'?'go to '+r.t:r.t}</b>`:q?.k==='z'&&Z[q.p+1]?`After this: <b>${Z[q.p+1].n}</b>`:'';
 const sk=skipped();$('miss2').hidden=!sk.length||look;$('miss2').textContent=`Did you miss something? (${sk.length})`;
 const on=(i,f)=>{if($(i))$(i).onclick=f};
 on('did',()=>{if(q.k==='z')leave();else{last=['b',q.id];put(q.id,true);home()}$('did')?.focus({preventScroll:true})});on('bb',()=>{bi=(bi??li)-1;home();$('bb')?.focus({preventScroll:true})});on('bf',()=>{bi=(bi??li)+1;home();$('bf')?.focus({preventScroll:true})});on('bnow',()=>{bi=null;home()});on('bset',()=>{if(q.k==='z'){bi=null;setPos(q.p)}else{put(q.id,!val(q.id));home()}});on('ltr',()=>{last=['s','sn-'+q.id];put('sn-'+q.id,lv);home()});
 on('shw',()=>{if(q.k==='z'){act=null;trail();view(1);$('z'+q.p).scrollIntoView({block:'center'})}else showMe(q)});
 document.querySelectorAll('[data-u]').forEach(b=>b.onclick=()=>{if(last[0]==='p')return undoP(),home();if(last[0]==='b')put(last[1],false);else if(last[0]==='s')put(last[1],0);else{put('pos',last[1]);if(last[2])put('sk-'+last[2],false);trail()}last=null;home()});
 bindEnds();$('you').textContent=`Step ${me+1} of ${stages.length}`;$('you').style.left=Math.min(88,Math.max(12,spot(lv)))+'%';$('fill').style.width=(spot(lv)*10-150)+'px';if(document.activeElement!==$('lv'))$('lv').value=lv};
const bindEnds=()=>document.querySelectorAll('[data-end]').forEach(b=>b.onclick=()=>{put('end',b.dataset.end);last=null;draw();if($('plan').open)planUI()});
const task=()=>{home();trail()};
const planUI=()=>{const me=at(lv);const sk=skipped();$('pls').innerHTML=(sk.length?`<details open><summary>From earlier, not ticked yet<em>${sk.length}</em></summary><ul class="tl">${sk.map(({id,x})=>`<li><label><input type="checkbox" data-id="${id}"><span>${x}</span></label></li>`).join('')}</ul></details>`:'')+(me>4?'<p style="margin:12px 0 0;font-weight:800;font-size:19px">Your ending</p>'+picks():'')+stages.map((s,i)=>{const d=s.t.filter(x=>val(x[0])).length;return `<details class="${i===me?'cur':''}"${i===me?' open':''}><summary>${i+1}. ${s.n}<em>${i===me?'You are here':d===s.t.length?'Done':'Level '+s.l}</em></summary><ul class="tl">${s.t.map(([id,x])=>`<li><label><input type="checkbox" data-id="${id}" ${val(id)?'checked':''}><span>${x}</span></label></li>`).join('')}</ul><button class="lk" data-st="${i}">See the gems and gear for this step</button></details>`}).join('');bindEnds()};
$('pls').onchange=e=>{if(e.target.dataset.id){put(e.target.dataset.id,e.target.checked);home()}};$('pls').onclick=e=>{const b=e.target.closest('[data-st]');if(b){$('plan').close();toBuild(+b.dataset.st,0)}};
$('pl').onclick=()=>{planUI();$('plan').showModal();$('plan').scrollTop=0};
$('pb2').onclick=()=>{jump(at(lv),2);$('try').scrollIntoView({block:'start'})};
$('fb').onclick=()=>toBuild(at(lv),5);
$('miss2').onclick=()=>$('pl').click();
$('ld').onclick=()=>setLv(lv-1);$('lu').onclick=()=>setLv(lv+1);
$('lv').onchange=e=>{setLv(e.target.value);e.target.value=lv};$('lv').onfocus=e=>e.target.select();$('lv').onkeydown=e=>{if(e.key==='Enter')e.target.blur()};
