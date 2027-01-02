/* the small window for the browser: the same screens as the program, without the program -> build/site/play/ */
const P=process.env.PROJECT+'/build/',M=require(P+'program/modules.js'),fs=require('fs'),o={};for(const f of fs.readdirSync(P+'program/base')){const x=M.open(fs.readFileSync(P+'program/base/'+f));o[x.m==='app'?'app':x.id]=x}
const api=`<script>
/* stands in for the program. Everything stays in this browser */
window.ovApi={web:true,on(f){this.f=f;const go=()=>{const s=parent!==window?{s:0}:{};this.m='small';f('mode','small');f('start',{a:true})};setTimeout(go,0)},logOn:()=>Promise.resolve(false),scan:()=>Promise.resolve(null),file:()=>Promise.resolve(''),
 send(k,v){if(k==='mode'){const m=v||(this.m==='big'?'small':'big');this.m=m;const[w,h]={small:[460,740],big:[1000,760],mini:[460,120]}[m];try{top.resizeTo(w,h)}catch(e){}this.f('mode',m)}
  if(k==='copy'){try{(navigator.clipboard||top.navigator.clipboard).writeText(v)}catch(e){}}}};
</script>
`;
fs.rmSync(P+'site/play',{recursive:true,force:true});fs.mkdirSync(P+'site/play',{recursive:true});
for(const k in o)if(k!=='app'){let s=M.page(o[k],o.app);const i=s.indexOf('<meta http-equiv="Content-Security-Policy"'),j=s.indexOf('\n',i)+1;s=s.slice(0,j)+api+s.slice(j);fs.writeFileSync(P+`site/play/${k}.html`,s)}
