/* fight */
let md=0,cur=0,tm=0,play=!matchMedia('(prefers-reduced-motion:reduce)').matches;
const frames=k=>{let n=0,m=0,h=100,hid=0,en=0,ec=0,dk=0,gl=0;const ie=k.findIndex(x=>x[0]==='E'),kn=k.some(x=>x[0]==='K'),mx=st.i>4?(st.i>5?6:5):st.i>3?5:3,R=k.map(([a,d],i)=>{let nz=0;const am=hid||ec;
 if(a!=='E')dk=Math.min(100,dk+(st.i>3?18:0));if(ie>=0&&i<ie)gl=100;else if(ie>=0&&'HP'.includes(a))gl=Math.min(100,gl+30);else if(ie>=0&&i>ie+1)gl=Math.min(100,gl+8);if(ec&&a==='H')ec=0;
 if(a==='H'||a==='P'){hid=1;n=Math.min(mx,n+1);dk=Math.min(100,dk+33)}
 if(a==='K')m=Math.min(20,m+8);
 if(a==='V'){h-=am?26:12;hid=0;dk=0}
 if(a==='B'){en=1;if(!kn&&ie>=0)m=Math.min(20,m+8);h-=am?22:8;if(am&&!ec){hid=0;dk=0}}
 if(a==='A'){if(am||k[i-1]?.[0]==='A'||ie>=0)n=Math.min(mx,n+1);h-=(am?12+n*4:8)*(ec?1.5:1);m=Math.max(0,m-10);hid=0;if(!ec)dk=0;nz=am}
 if(a==='E'){ec=1;gl=0;dk=100}
 return{a,d,n,m,h,hid,en,ec,dk,gl,am:nz}});
 const z=100-R[R.length-1].h;return R.map(x=>({...x,h:100-(100-x.h)*94/z}))};
const keyFor=a=>slotOf()[S[a][1]]||'';
const show=()=>{const k=stages[st.i].c[md][1],F=frames(k),x=F[cur];
 $('scene').dataset.a=x.a;$('scene').setAttribute('class',(x.hid?'hid ':'')+(x.en?'eng ':'')+(x.ec?'ecl':''));$('imp').style.opacity=x.m?Math.min(1,.4+x.m/20):0;
 document.querySelectorAll('#shd>g').forEach((g,i)=>g.style.opacity=i<x.n?(x.a==='A'?1:.75):0);
 $('cn').innerHTML=`${cur+1}. ${S[x.a][1]} ${keyTag(keyFor(x.a))}`;$('cd').innerHTML=w(x.d);$('stn').textContent=x.ec?'Eclipse':x.hid?'You are hidden':'';
 const m=(n,v,c)=>`<div class="mt">${n}<div><i style="width:${v}%;background:${c}"></i></div></div>`;
 $('mts').innerHTML=m('Enemy life',x.h,'#f1eef7')+m('Darkness',x.dk,'#9d8cff')+(k.some(q=>q[0]==='E')?m('Glory',x.gl,'#ffb37a'):m('Stuck metal',x.m*5,'#a9b0c4'));
 k.forEach((_,i)=>$('s'+i)?.setAttribute('aria-pressed',i===cur))};
