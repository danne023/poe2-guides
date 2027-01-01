/* burst clock: the same combo as in the practice, now with a moving hand */
const BCS=[['Slow',1500],['Normal',1000],['Fast',700]];
let bc=null,bcs=+val('bc-s')||0,bcf=0;
const bcSeq=()=>{const s=PR.start(),o=[];for(let i=0;i<60&&(s.hp>0||o.length<8)&&o.length<12;i++){if(s.hp<=0)s.hp=60;const k=PR.best(s);o.push(k);run(s,k)}return o};
const BCC=['#ffb37a','#9cc9ff','#c6ef9a','#f3b0e6','#ffe08a'];
const bcBtns=()=>{const B=PR.buttons(),u=new Set(bc.q);return B.filter(b=>u.has(b[0]))},bcCol=k=>BCC[bcBtns().findIndex(b=>b[0]===k)%5];
const bcPos=(i,r)=>{const a=(i+1)/(bc.q.length+1)*6.2832-1.5708;return[180+Math.cos(a)*r,180+Math.sin(a)*r]};
const bcNew=()=>{const s=X;X=null;bc={q:null,on:0,t0:0,r:[],i:0,m:'Press Start. Then press each button when the hand points at it.'};bc.q=bcSeq();X=s};
const bcUI=()=>{cancelAnimationFrame(bcf);bcNew();const nm=Object.fromEntries(PR.buttons().map(b=>[b[0],b]));
 $('bc').innerHTML=`<h2>Burst clock</h2><p class="lead">${calm?'Press the buttons in the right order, at your own speed.':'Now in real time. Press the button when the hand points at it.'}</p><div class="bcw"><svg viewBox="0 0 360 360" role="img" aria-label="A clock with your combo around it"><circle cx="180" cy="180" r="142" fill="var(--mid)"/><circle cx="180" cy="180" r="142" fill="none" stroke="var(--up)" stroke-width="6"/><g id="bch" style="transform-origin:180px 180px"><path d="M180 180V52" stroke="#ffe14d" stroke-width="7" stroke-linecap="round"/></g><g id="bcn"></g><circle cx="180" cy="180" r="56" fill="var(--deep)" stroke="var(--up)" stroke-width="4"/><g id="bcc"></g></svg>
 <div><p id="bcm" aria-live="polite"></p><div class="tk" id="bck"></div><div class="row" style="margin-top:14px"><button class="btn" id="bcg">Start</button></div>${calm?'':`<div class="seg" style="margin-top:12px" role="group" aria-label="Speed">${BCS.map(([n],i)=>`<button data-sp="${i}" aria-pressed="${i===bcs}">${n}</button>`).join('')}</div>`}<p class="note">On a keyboard you can use the numbers 1 to ${bcBtns().length}. This trains the order, not your damage.</p></div></div>`;
 $('bck').innerHTML=bcBtns().map(([k,n,i],j)=>`<button data-k="${k}" style="border-color:${bcCol(k)}">${svg(i)}<b>${n}</b><small>${j+1}</small></button>`).join('');
 $('bck').onclick=e=>{const b=e.target.closest('[data-k]');if(b)bcHit(b.dataset.k)};$('bcg').onclick=()=>bc.on?bcStop('Stopped.'):bcGo();$('bc').querySelectorAll('[data-sp]').forEach(b=>b.onclick=()=>{bcs=+b.dataset.sp;put('bc-s',bcs);bcUI();$('bc').querySelector(`[data-sp="${bcs}"]`).focus({preventScroll:true})});bcDraw(nm)};
const bcDraw=()=>{const nm=Object.fromEntries(PR.buttons().map(b=>[b[0],b])),nx=bc.q[bc.i];
 $('bcn').innerHTML=bc.q.map((k,i)=>{const[x,y]=bcPos(i,142),r=bc.r[i],c=i===bc.i&&bc.on;return `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)})" opacity="${r!=null?.55:1}"><circle r="${c?27:22}" fill="${r===1?'#4fb56b':r===0?'#c9485c':'var(--up)'}" stroke="${c?'#ffe14d':bcCol(k)}" stroke-width="4"/><svg x="-13" y="-13" width="26" height="26" viewBox="0 0 48 48" class="ic" style="color:#fff">${r===1?ico.check:ico[nm[k][2]]}</svg></g>`}).join('');
 $('bcc').innerHTML=nx?`<svg x="156" y="140" width="48" height="48" viewBox="0 0 48 48" class="ic" style="color:${bcCol(nx)}">${ico[nm[nx][2]]}</svg><text x="180" y="210" text-anchor="middle" font-size="15" font-weight="800" fill="var(--bone)">${bc.on?'Next':'First'}</text>`:`<text x="180" y="176" text-anchor="middle" font-size="30" font-weight="800" fill="var(--ice)">${bc.r.filter(Boolean).length}/${bc.q.length}</text><text x="180" y="202" text-anchor="middle" font-size="14" font-weight="700" fill="var(--bone)">on time</text>`;
 $('bcm').innerHTML=bc.m;$('bcg').textContent=bc.on?'Stop':bc.i?'Play again':'Start'};
const bcHand=a=>{$('bch').style.transform=`rotate(${a}deg)`};
const bcGo=()=>{bcNew();bc.on=1;bc.t0=performance.now();bc.m=calm?'Go. Press the first button.':'Get ready...';bcDraw();if(!calm)bcf=requestAnimationFrame(bcTick)};
const bcStop=m=>{cancelAnimationFrame(bcf);bc.on=0;bc.m=m;if($('bcm'))bcDraw()};
const bcTick=t=>{if(!bc.on)return;if($('v2').hidden||document.hidden||$('v2').classList.contains('ab'))return bcStop('Paused. Press Start to try again.');const g=BCS[bcs][1],e=(t-bc.t0)/g-1;bcHand(Math.max(0,Math.min(bc.q.length+1,e))/(bc.q.length+1)*360);
 if(bc.i<bc.q.length&&e>bc.i+1+.42){bc.r[bc.i]=0;bc.i++;bc.m='Too late. Look at the next one.';bcDraw()}
 if(bc.i>=bc.q.length)return bcEnd();bcf=requestAnimationFrame(bcTick)};
const bcHit=k=>{if(!bc.on||bc.i>=bc.q.length)return;const w0=bc.q[bc.i],nm=Object.fromEntries(PR.buttons().map(b=>[b[0],b[1]]));
 if(calm){if(k===w0){bc.r[bc.i]=bc.bad===bc.i?0:1;bc.i++;bc.m='Right.'}else{bc.bad=bc.i;bc.m=`Not yet. Now it is ${nm[w0]}.`}bcHand((bc.i+1)/(bc.q.length+1)*360);if(bc.i>=bc.q.length)return bcEnd();return bcDraw()}
 const e=(performance.now()-bc.t0)/BCS[bcs][1]-1,d=e-(bc.i+1);if(d<-.42){bc.m='Too early. Wait for the hand.';$('bcm').innerHTML=bc.m;return}
 const ok=k===w0;bc.r[bc.i]=ok?1:0;bc.i++;bc.m=ok?(Math.abs(d)<.16?'Perfect.':'Good.'):`Wrong button. It was ${nm[w0]}.`;bcDraw()};
const bcEnd=()=>{const g=bc.r.filter(Boolean).length,n=bc.q.length,K='bc-'+PR.key()+(calm?'c':bcs),o=+val(K)||0;if(g>o)put(K,g);bcStop(`<b>${g} of ${n} ${calm?'right the first time':'on time'}.</b> ${g===n?(calm||bcs===2?'You know this combo.':'Now try it faster.'):'Try again. Look at the picture in the middle, it shows the next button.'}${o?` Best: ${Math.max(o,g)}.`:''}`)};
addEventListener('keydown',e=>{if(!bc?.on||e.ctrlKey||e.metaKey||/INPUT|TEXTAREA/.test(e.target.tagName))return;const b=bcBtns()[+e.key-1];if(b){e.preventDefault();bcHit(b[0])}});
