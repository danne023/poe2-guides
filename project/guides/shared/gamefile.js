/* game file: this build in the format of the game's own Build Planner (pathofexile.com/developer/docs/game) */
const IDS=__IDS__;
const plainT=t=>String(t||'').replace(/<[^>]*>/g,'').replace(/[{}]/g,'').replace(/[\u2018\u2019]/g,"'").replace(/[\u201c\u201d]/g,'"');
const gcode=n=>{const c=IDS.g[n.replace(/\u2019/g,"'")];return c&&c.replace(/^~/,'Metadata/Items/Gem/').replace(/^=/,'Metadata/Items/Gems/')};
const pointLv=(n,f=pts)=>{for(let v=1;v<100;v++)if(f(v)>=n)return v;return 100};
/* look at the guide as if you were another level, then put everything back */
const asIf=(end,v,f,own)=>{const K=st.k,I=st.i,L=lv;st.k={...K,end:[end,1],tw:['',1],bk:['1'.repeat(12),1],tr:[own||'',1]};lv=v;st.i=at(v);setPath();try{return f()}finally{st.k=K;st.i=I;lv=L;setPath()}};
const gameBuild=end=>{const S=IDS.p.split('|'),out=[],add=(i,a,b,n)=>{const t=tn(i),y=isAt(i)?IDS.attr:why[t];out.push({id:S[i],level_interval:[a,b],additional_text:plainT(`Point ${n}`+(y?`: ${y}`:''))})};
 /* passives: the order of the guide, with the level at which you can have each point */
 const s0=asIf('b',65,()=>plan().seq),n0=Math.min(pts0(65),s0.length),own=new Set(s0.slice(0,n0)),P1=asIf(end,100,()=>{const p=plan();return{seq:p.seq,ex:new Set(p.extra)}},enc(own)),ex=[...own].filter(i=>P1.ex.has(i)).length;
 s0.slice(0,n0).forEach((i,k)=>add(i,pointLv(k+1,pts0),P1.ex.has(i)?65:100,k+1));P1.seq.forEach((i,k)=>add(i,Math.max(n0<pts0(65)?pointLv(n0+k+1,pts0):66,pointLv(n0-ex+k+1,pts0)),100,n0-ex+k+1));
 const ST=asIf(end,100,()=>stages.map(s=>({l:s.l,t:s.t.map(x=>x[1]).join(' ')}))),all=ST.map(s=>s.t).join(' ');
 IDS.picks.forEach(([r,l,L])=>{if(new RegExp(r).test(all))L.forEach(([id,t])=>out.push({id,level_interval:[l,100],additional_text:plainT(t)}))});
 /* skills: one entry each, and every support gem with the levels where you want it */
 const M=new Map();ST.forEach((s,i)=>{const b=i+1<ST.length?ST[i+1].l-1:100;asIf(i>4?end:'b',s.l,()=>setup(i).map(x=>({n:x.n,g:x.g,l:x.l}))).forEach(x=>{if(!gcode(x.n))return;const a=Math.max(s.l,x.l||1);if(a>b)return;let m=M.get(x.n);if(!m)M.set(x.n,m={a,b,g:new Map()});m.b=b;x.g.forEach(y=>{const n=y.split('|')[0],A=Math.max(a,GT[n.replace(/\u2019/g,"'")]?DA.U[GT[n.replace(/\u2019/g,"'")]-1]:1);if(A>b||!gcode(n))return;const o=m.g.get(n);if(o)o[1]=b;else m.g.set(n,[A,b])})})});
 const skills=[...M].map(([n,m])=>{const e={id:gcode(n),level_interval:[m.a,m.b],additional_text:plainT((/^(Vaal Guard|Plague Harvester)$/.test(n)?`Bind a ${n}. `:'')+(SKI[n]||''))};if(!e.additional_text)delete e.additional_text;if(m.g.size)e.support_skills=[...m.g].map(([g,r])=>({id:gcode(g),level_interval:r,...(GMI[g]?{additional_text:plainT(GMI[g])}:{})}));return e});
 /* gear */
 const inv=[],put1=(id,a,b,t,u,x=0)=>{if(a<=b)inv.push({inventory_id:id,slot_x:x,slot_y:0,level_interval:[a,b],...(u?{unique_name:plainT(u)}:{}),additional_text:plainT(t)})},U=UNIQ.filter(u=>!u.e||u.e.includes(end)),
  OFF=u=>u.n==='Prism Guardian'?['Offhand1']:u.n==='Sable Edge'?['Weapon1','Offhand1']:u.n==='Greentusk'?[end==='s'?'Weapon2':'Weapon1']:null,SN=['Weapon1','BodyArmour1','Helm1','Gloves1','Boots1','Ring1','Amulet1','Belt1','Flask1'],
  from=u=>Math.max(u.l,ST[u.st]?.l||1),lim={};U.forEach(u=>(OFF(u)||[SN[u.s]]).forEach(s=>{const f=from(u);lim[s]=Math.min(lim[s]||999,f);put1(s,f,100,u.d,u.n)}));
 const W=asIf(end,100,()=>swords.flat()).filter((x,i,a)=>a.findIndex(y=>y[0]===x[0])===i&&!/^Two /.test(x[0])).sort((a,b)=>a[1]-b[1]),hi=s=>Math.min(100,(lim[s]||101)-1);
 W.forEach((x,i)=>{const b=(W[i+1]?.[1]||101)-1,t=`${x[0]}. ${wear[0][1]}`;put1('Weapon1',x[1],Math.min(b,hi('Weapon1')),t);if(IDS.two)put1('Offhand1',x[1],Math.min(b,hi('Offhand1')),t)});
 (IDS.hand||[]).forEach(([s,a,b,t])=>put1(s,a,Math.min(b,hi(s)),t));
 wear.slice(1).forEach((x,i)=>{const s=SN[i+1];put1(s,1,hi(s),x[1],null,s==='Flask1'?2:0);if(s==='Ring1')put1('Ring2',1,100,x[1])});
 const E=ENDS.find(e=>e[0]===end);
 return{name:IDS.file+(end==='b'?'':`: ${E[1]}`),author:'PoE2 guides',link:`https://danne023.github.io/poe2-guides/${IDS.c}.html`,description:plainT(`${E[1]}. ${E[2]} Calculated, not play-tested. The link has the full guide with pictures.`),ascendancy:IDS.asc,passives:out,skills,inventory_slots:inv}};
const gfEnd=()=>val('end')||'b',gfName=()=>IDS.file+(gfEnd()==='b'?'':' '+ENDS.find(e=>e[0]===gfEnd())[1])+'.build',gfText=()=>JSON.stringify(gameBuild(gfEnd()),null,1);
let DLS=null;try{window.claude?.use?.('downloads').then(d=>DLS=d,()=>{})}catch(e){}
const gfSay=t=>$('gfm').textContent=t;
const gfOpen=()=>{const e=ENDS.find(e=>e[0]===gfEnd());$('gfe').innerHTML=`Your file: <b>${e[1]}</b>, level 1 to 100.`;gfSay('');$('gfd').showModal();$('gfd').scrollTop=0};
$('gf').onclick=gfOpen;$('gfx').onclick=()=>$('gfd').close();$('gfd').onclick=e=>{if(e.target===$('gfd'))$('gfd').close()};
$('gfs').onclick=async()=>{const data=gfText(),filename=gfName();
 if(window.claude?.use){if(!DLS)return gfSay('Saving is not possible here. Use the copy button below.');try{await DLS.save({filename,data});gfSay('Saved. Now go to step 2.')}catch(e){gfSay('Not saved. Try again, or use the copy button below.')}return}
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([data],{type:'application/octet-stream'}));a.download=filename;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),9000);gfSay('Saved to your downloads. Now go to step 2.')};
const gfCopy=(t,m)=>{const ok=()=>gfSay(m),no=()=>{const a=document.createElement('textarea');a.value=t;$('gfd').append(a);a.select();let k=false;try{k=document.execCommand('copy')}catch(e){}a.remove();gfSay(k?m:'Copying is blocked here.')};navigator.clipboard?.writeText?navigator.clipboard.writeText(t).then(ok,no):no()};
$('gfc').onclick=()=>gfCopy(gfText(),`Copied. Paste it into Notepad and save it as ${gfName()}`);$('gfp').onclick=()=>gfCopy('%USERPROFILE%\\Documents\\My Games\\Path of Exile 2','Copied. Paste it in the address bar of a folder window.');
