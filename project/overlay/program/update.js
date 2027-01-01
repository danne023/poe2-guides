/* Updates. This is the only part of the program that uses the internet, and it can only read from one address:
   https://danne023.github.io/poe2-guides/app/   (see where.json)
   It sends nothing about you. It asks for the list of versions, and downloads a part when there is a newer one.
   Every download is checked: size, fingerprint (sha256), structure, and a full trial run in a hidden window before it is used.
   The version before stays on your PC, so you can always go back. */
const https=require('https'),tls=require('tls'),fs=require('fs'),path=require('path');
const M=require('./modules.js'),W=require('./where.json');
const FILE=/^[a-z0-9-]{1,40}\.gz$/;
let CA;const roots=()=>{if(CA)return CA;CA=[...tls.rootCertificates];if(W.ca)CA.push(W.ca);/* also the ones Windows trusts, because some virus scanners check https with their own */try{for(const c of tls.getCACertificates('system'))if(!CA.includes(c))CA.push(c)}catch(e){}return CA};
const get=(name,max,on)=>new Promise((res,rej)=>{let n=0,B=[];const q=https.request({host:W.host,port:W.port||443,path:W.dir+name,method:'GET',agent:false,ca:roots(),rejectUnauthorized:true,servername:W.host,minVersion:'TLSv1.2',headers:{'user-agent':'PoE2-Guide-Overlay','accept':'*/*','cache-control':'no-cache'}},r=>{
  if(r.statusCode!==200){r.destroy();return rej(Error(r.statusCode===404?'none':'answer '+r.statusCode))}r.on('data',c=>{n+=c.length;if(n>max){r.destroy();return rej(Error('too big'))}B.push(c);on&&on(c.length)});r.on('end',()=>r.complete?res(Buffer.concat(B)):rej(Error('cut off')));r.on('error',rej)});
 const t=setTimeout(()=>q.destroy(Error('too slow')),90000);q.setTimeout(15000,()=>q.destroy(Error('no answer')));q.on('error',rej);q.on('close',()=>clearTimeout(t));q.end()});
const note=a=>Array.isArray(a)?a.filter(x=>typeof x==='string').slice(0,8).map(x=>x.replace(/[<>&\u0000-\u001f]/g,'').slice(0,180)):[];
const entry=(o,id)=>{if(!o||!M.ver(o.v)||!FILE.test(o.file)||!/^[0-9a-f]{64}$/.test(o.sha)||!Number.isInteger(o.size)||o.size<100||o.size>3<<20||!M.txt(o.n,60))throw Error('list');return{id,v:o.v,n:o.n,file:o.file,sha:o.sha,size:o.size,api:o.api,note:note(o.note)}};
const readList=b=>{const o=JSON.parse(b.toString('utf8'));if(o.v!==1||!Array.isArray(o.builds)||o.builds.length>40)throw Error('list');const seen=new Set();return{app:o.app?entry(o.app,'app'):null,builds:o.builds.map(x=>{if(!M.ID.test(x.id)||x.id==='app'||seen.has(x.id))throw Error('list');seen.add(x.id);return entry(x,x.id)}),core:o.core&&M.ver(o.core.v)?{v:o.core.v,n:M.txt(o.core.n,20)?o.core.n:'',note:note(o.core.note)}:null}};
/* ---- the parts on this PC */
class Parts{
 constructor(base,dir){this.base=base;this.dir=dir;this.st={on:true,auto:false,t:0,bad:{},have:{}};this.app=null;this.builds={};this.src={}}
 f(n){return path.join(this.dir,n)}
 put(n,b){fs.writeFileSync(this.f(n+'.new'),b);fs.renameSync(this.f(n+'.new'),this.f(n))}
 save(){try{this.put('state.json',JSON.stringify(this.st));return true}catch(e){return false}}
 load(){this.st={on:true,auto:false,t:0,bad:{},have:{}};this.builds={};this.src={};try{fs.mkdirSync(this.dir,{recursive:true})}catch(e){}
  try{const o=JSON.parse(fs.readFileSync(this.f('state.json'),'utf8')),H={};for(const k in o.have||{})if(k==='app'||M.ID.test(k)){const h=o.have[k],ok=x=>x&&M.ver(x.v)&&/^[0-9a-f]{64}$/.test(x.sha);if(ok(h))H[k]={v:h.v,sha:h.sha,old:ok(h.old)?{v:h.old.v,sha:h.old.sha}:null}}const bad={};for(const k in o.bad||{})if(k==='app'||M.ID.test(k))bad[k]=[].concat(o.bad[k]).filter(M.ver).slice(-20);this.st={on:o.on!==false,auto:o.auto===true,t:Number.isFinite(o.t)?o.t:0,bad,have:H}}catch(e){}
  const B={};for(const n of fs.readdirSync(this.base)){const o=M.open(fs.readFileSync(path.join(this.base,n)));B[o.m==='app'?'app':o.id]=o}
  this.baseV=Object.fromEntries(Object.entries(B).map(([k,o])=>[k,o.v]));
  for(const k of new Set([...Object.keys(B),...Object.keys(this.st.have)])){const o=this.pick(k,B[k]);if(!o)continue;k==='app'?this.app=o:this.builds[k]=o}
  for(const k in this.builds)try{M.page(this.builds[k],this.app)}catch(e){if(B[k]){this.builds[k]=B[k];this.src[k]='base'}else delete this.builds[k]}
  this.B=B}
 /* the newest good one: downloaded, the one before it, or the one that came with the program */
 pick(k,b){const h=this.st.have[k];if(h)for(const x of[h,h.old])if(x&&(!b||x.v>b.v))for(const n of[k+'.gz',k+'.old.gz'])try{const d=fs.readFileSync(this.f(n));if(M.sha(d)!==x.sha)continue;const o=M.open(d);if(o.v!==x.v||(k==='app'?o.m!=='app':o.id!==k))continue;this.src[k]=x===h?'new':'old';return o}catch(e){}this.src[k]='base';return b||null}
 cur(k){return k==='app'?this.app:this.builds[k]}
 news(L){const N=[];for(const e of[L.app,...L.builds])if(e){const c=this.cur(e.id);if((!c||e.v>c.v)&&!(this.st.bad[e.id]||[]).includes(e.v))N.push({...e,kind:e.id==='app'?'app':c?'build':'new',fits:e.api===M.API})}return N}
 commit(list){/* list: [{id,o,buf}] The list of what is installed is written last, so a power cut never leaves a mix */
  for(const{id,buf}of list){const h=this.st.have[id];if(h&&this.src[id]==='new'&&fs.existsSync(this.f(id+'.gz')))fs.copyFileSync(this.f(id+'.gz'),this.f(id+'.old.gz'));this.put(id+'.gz',buf)}
  for(const{id,o,buf}of list){const h=this.st.have[id];this.st.have[id]={v:o.v,sha:M.sha(buf),old:h&&this.src[id]==='new'?{v:h.v,sha:h.sha}:null}}
  if(!this.save())throw Error('cannot save');for(const{id,o}of list){this.src[id]='new';id==='app'?this.app=o:this.builds[id]=o}}
 canBack(k){return this.src[k]==='new'&&!!(this.st.have[k]?.old||this.B[k])}
 back(k){const h=this.st.have[k];if(!this.canBack(k))return false;(this.st.bad[k]??=[]).push(h.v);if(h.old)this.st.have[k]={...h.old,old:null};else delete this.st.have[k];this.save();const o=this.pick(k,this.B[k]);if(!o)return false;k==='app'?this.app=o:this.builds[k]=o;return true}
}
/* get everything on the list, check it, try it, then keep all of it or nothing */
const fetchList=async()=>readList(await get('list.json',200000));
const install=async(P,N,tryIt,on)=>{const tot=N.reduce((a,e)=>a+e.size,0);let got=0;const R=[];for(const e of N){const buf=await get(e.file,e.size,n=>{got+=n;on(Math.min(.9,got/tot*.9))});if(buf.length!==e.size||M.sha(buf)!==e.sha)throw Error('The download was not complete. Try again.');const o=M.open(buf);if(o.v!==e.v||(e.id==='app'?o.m!=='app':o.id!==e.id))throw Error('The file does not fit the list.');R.push({id:e.id,o,buf})}
 const A=R.find(r=>r.id==='app')?.o||P.app,Bs={...P.builds};R.forEach(r=>{if(r.id!=='app')Bs[r.id]=r.o});const T=R.some(r=>r.id==='app')?[['home',M.home(A)],...Object.values(Bs).map(b=>[b.id,M.page(b,A)])]:R.map(r=>[r.id,M.page(r.o,A)]);
 let i=0;for(const[k,h]of T){const bad=await tryIt(h,k);if(bad)throw Error('The new version did not pass its trial run ('+k+'), so I kept the old one.');on(.9+.1*(++i/T.length))}P.commit(R);return R.map(r=>r.id)};
module.exports={Parts,fetchList,install,readList,get};
