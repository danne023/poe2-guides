/* fight */
let md=0,cur=0,tm=0,play=!matchMedia('(prefers-reduced-motion:reduce)').matches;
const frames=k=>{let n=1,h=100,buf=0,mk=0;return k.map(([a,d])=>{
 if(a==='O')h-=8;if(a==='U'){h-=8;n=Math.min(3,n+1)}if(a==='F'){h-=12;n=3}if(a==='P'||a==='L'){buf=1;if(a==='L')n=1}if(a==='V')mk=1;
 if(a==='A'){h-=10+n*6+(buf?10:0)+(mk?6:0);if(n<3)n++}if(a==='C'){h-=34;n=Math.min(3,n+1)}
 return{a,d,n,h:Math.max(6,h),buf,mk}})};
const keyFor=a=>slotOf()[{L:'Pain Offering',C:'Skeletal Storm Mage'}[a]||S[a][1]]||'';
const show=()=>{const k=stages[st.i].c[md][1],F=frames(k),x=F[cur];
 $('scene').dataset.a=looks[x.a]||x.a;$('mk').style.opacity=x.mk?1:0;document.querySelectorAll('.sk0').forEach((e,i)=>e.style.opacity=i<x.n?1:0);
 $('cn').innerHTML=`${cur+1}. ${S[x.a][1]} ${keyTag(keyFor(x.a))}`;$('cd').innerHTML=w(x.d);$('stn').textContent=x.buf?'Your army is stronger now':'';
 const m=(n,v,c)=>`<div class="mt">${n}<div><i style="width:${v}%;background:${c}"></i></div></div>`;
 $('mts').innerHTML=m('Enemy life',x.h,'#f6efe0')+m('Your army',x.n*33.4,'#b9f27c');
 k.forEach((_,i)=>$('s'+i)?.setAttribute('aria-pressed',i===cur))};
