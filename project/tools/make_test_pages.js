/* test pages: put together exactly like the program does it */
const P=process.env.PROJECT+'/build/',M=require(P+'program/modules.js'),fs=require('fs');const o={};for(const f of fs.readdirSync(P+'program/base')){const x=M.open(fs.readFileSync(P+'program/base/'+f));o[x.m==='app'?'app':x.id]=x}
fs.mkdirSync(P+'test-pages',{recursive:true});for(const k in o)if(k!=='app')fs.writeFileSync(P+`test-pages/${k}.html`,M.page(o[k],o.app));fs.writeFileSync(P+'test-pages/start.html',M.home(o.app));
