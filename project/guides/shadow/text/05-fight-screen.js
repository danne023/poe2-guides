/* fight */
let md=0,cur=0,tm=0,play=!matchMedia('(prefers-reduced-motion:reduce)').matches;
const frames=k=>{let z=0,m=0,h=100,hid=0,laid=0,mk=0;return k.map(([a,d],i)=>{let nz=0;
 if(a==='H'||a==='X'){hid=1;if(a==='X')mk=0}
 if(a==='K'){m=Math.min(20,m+5)}
 if(a==='R'){laid=1;if(!hid){m=Math.min(20,m+8);h-=5}}
 if(a==='F'){laid=1;if(hid&&k[i+1]?.[0]!=='T'){hid=0}z=100;h-=8+m;m=Math.max(0,m-6)}
 if(a==='C'){laid=1;const t=k[i+1]?.[0]==='T';if(!t){h-=z?52:6;z=0;hid=0;nz=1}}
 if(a==='U'){laid=1;if(!hid){h-=22;m=Math.min(20,m+10)}}
 if(a==='M'||a==='P')mk=1;
 if(a==='T'){const c=k.some(x=>x[0]==='U');h-=c?34:58;if(c)m=Math.min(20,m+14);z=0;hid=0;laid=0}
 return{a,d,z,m,h:Math.max(6,h),hid,laid,mk}})};
const keyFor=a=>slotOf()[S[a][1]]||'';
const show=()=>{const k=stages[st.i].c[md][1],F=frames(k),x=F[cur];
 $('scene').dataset.a=x.a==='G'?'M':x.a;$('scene').setAttribute('class',(x.hid?'hid ':'')+(x.laid?'laid':''));$('ice').style.opacity=x.z&&x.a!=='C'?1:0;$('imp').style.opacity=x.m?Math.min(1,.4+x.m/20):0;$('mk').style.opacity=x.mk?1:0;
 $('cn').innerHTML=`${cur+1}. ${S[x.a][1]} ${keyTag(keyFor(x.a))}`;$('cd').innerHTML=w(x.d);$('stn').textContent=x.hid?'You are hidden':'';
 const m=(n,v,c)=>`<div class="mt">${n}<div><i style="width:${v}%;background:${c}"></i></div></div>`;
 $('mts').innerHTML=m('Enemy life',x.h,'#eef7f1')+(k.some(q=>q[0]==='C')||k.some(q=>q[0]==='F')?m('Freeze',x.z,'#7fd6f7'):'')+m('Stuck metal',x.m*5,'#a9bcc4');
 k.forEach((_,i)=>$('s'+i)?.setAttribute('aria-pressed',i===cur))};
