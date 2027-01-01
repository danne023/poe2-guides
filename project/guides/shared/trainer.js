/* practice: press the buttons, see what happens */
const PBR=(c1,c2,c3)=>`<svg viewBox="336 36 206 210" aria-hidden="true"><path d="M362 236Q352 150 392 124 440 100 484 124 522 152 514 236z" fill="${c1}"/><path d="M438 108Q470 106 484 124 522 152 514 236H462Q486 160 438 108z" fill="${c2}"/><path d="M398 112Q396 74 438 72 480 74 478 112 474 142 438 146 402 142 398 112z" fill="${c3}"/><path d="M402 88Q370 84 362 46 388 66 412 72zM474 88Q506 84 514 46 488 66 464 72z" fill="#ddd6c8"/><path d="M412 102l18 8-16 6zM464 102l-18 8 16 6z" fill="#ffd27a"/><path d="M364 170Q340 176 336 210l24 6q4-20 14-24zM512 170q24 6 28 40l-24 6q-4-20-14-24z" fill="${c1}"/>PBX</svg>`;
let X=null;const mineUI=()=>{},mineHome=()=>{$('mh').innerHTML=''};
const run=(s,k)=>{const r=PR.press(s,k);if(r.ok){s.n++;s.hp=Math.max(0,s.hp-(r.d||0))}s.msg=r.m;s.good=r.g;s.last=r.d||0;return r};
const par=()=>{const s=PR.start();for(let i=0;i<60&&s.hp>0;i++)run(s,PR.best(s));return s.hp>0?0:s.n};
const tryUI=(fresh)=>{const on=PR.on();$('try').hidden=!on;if(!on)return;if(!X||fresh||X.key!==PR.key()){X=PR.start();X.key=PR.key();X.msg=PR.intro();X.good=null}
 const B=PR.buttons(),p=par(),done=X.hp<=0,bk='best-'+PR.key(),bs=+val(bk)||0;
 $('try').innerHTML=`<h2>Now you try</h2><p class="lead">Press the buttons in any order and see what happens. The damage is made up. The rules are real.</p>
 <div class="tb"><div class="te">${PR.pic(X)}<div class="hpb"><i style="width:${X.hp}%"></i></div><b>${done?'Beaten':`Enemy life ${Math.ceil(X.hp)}`}</b></div>
 <div class="tm"><div class="tc">${PR.chips(X).map(([t,o])=>`<span class="${o?'on':''}">${t}</span>`).join('')}</div>
 <p class="${X.good===true?'gd':X.good===false?'bd2':''}" aria-live="polite">${done?`<b>You did it in ${X.n} presses.</b> ${p&&X.n<=p?'That is as good as the guide.':p?`The guide needs ${p}. ${PR.tip()}`:''}${bs?` Your best: ${bs}.`:''}`:(X.last?`<b>${Math.round(X.last)} damage.</b> `:'')+X.msg}</p>
 <div class="tk">${B.map(([k,n,ic,left])=>`<button data-k="${k}" ${done?'disabled':''} class="${left===0?'mt0':''}">${svg(ic)}<b>${n}</b>${left!=null?`<small>${left===0&&PR.nr?'Not ready':left+' left'}</small>`:''}${keyTag(slotOf()[n]||'')}</button>`).join('')}</div>
 <button class="btn go2" data-k="new">${done?'Try again':'Start over'}</button></div></div>`};
$('try').addEventListener('click',e=>{const b=e.target.closest('[data-k]');if(!b)return;const k=b.dataset.k;if(k==='new')tryUI(true);else{run(X,k);if(X.hp<=0){const bk='best-'+PR.key(),o=+val(bk)||0;if(!o||X.n<o)put(bk,X.n)}tryUI()}$('try').querySelector(`[data-k="${X.hp<=0?'new':k}"]`)?.focus({preventScroll:true})});
$('pb2').hidden=!PRAC;
