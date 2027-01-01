/* PoE2 Guide Overlay. Small on purpose, so that you can read all of it.
   What this program does: shows the guide in a small window on top of other windows.
   What it never does: press keys or click for you, change or open game files for writing, read game memory,
   look at your screen or your other programs, read your clipboard or ask for a login.
   Internet: only update.js, and only to read new versions of the guide from one GitHub address. You can switch that off. The window itself has no internet at all.
   Log follow is OFF until you switch it on. Then it reads new lines of Client.txt and uses only: your level, your area and its level,
   a skill point, a respec and a death. "Find my character" reads the older lines of the same file once, for the same kinds.
   Every other line, chat included, is thrown away at once. */
const {app,BrowserWindow,globalShortcut,ipcMain,Tray,Menu,nativeImage,session,dialog,screen,clipboard,protocol,shell}=require('electron');
const fs=require('fs'),path=require('path'),{StringDecoder}=require('string_decoder');
const {parse}=require('./log.js');
/* the one page this program can open in your browser, for a new version of the program itself */
const PAGE='https://github.com/danne023/poe2-guides/releases/latest';
const NAME='PoE2 Guide Overlay',HOME='guide://app/',CORE=500;
const M=require('./modules.js'),UP=require('./update.js');
/* the folder of the first versions, so that nobody loses progress */
app.setPath('userData',path.join(app.getPath('appData'),'Nightfall Guide Overlay'));

/* ---- the window has no internet: three walls. Names lead nowhere, every connection goes to a door that does not exist, and every request that is not our own page is stopped */
app.commandLine.appendSwitch('host-resolver-rules','MAP * ~NOTFOUND');
app.commandLine.appendSwitch('proxy-server','127.0.0.1:1');app.commandLine.appendSwitch('proxy-bypass-list','<-loopback>');app.commandLine.appendSwitch('force-webrtc-ip-handling-policy','disable_non_proxied_udp');
['disable-background-networking','disable-component-update','disable-domain-reliability','no-pings','disable-sync'].forEach(s=>app.commandLine.appendSwitch(s));
/* the graphics card stays free for your game */
app.disableHardwareAcceleration();
/* nobody can open a back door into this program when it starts */
if(app.isPackaged&&['remote-debugging-port','remote-debugging-pipe','inspect','inspect-brk','load-extension','js-flags','disable-web-security'].some(x=>app.commandLine.hasSwitch(x)))app.exit(1);
if(!app.requestSingleInstanceLock())app.exit(0);
/* no window, page or frame can be added or sent somewhere else */
app.on('web-contents-created',(e,c)=>{c.setWindowOpenHandler(()=>({action:'deny'}));for(const n of['will-navigate','will-frame-navigate','will-redirect','will-attach-webview'])c.on(n,x=>x.preventDefault())});
protocol.registerSchemesAsPrivileged([{scheme:'guide',privileges:{standard:true,secure:true}}]);

let win=null,tray=null,locked=false,full=false,small=null,busy=false,fails=0,asking=false,keysOk={},grab=null;
/* ---- your settings and progress. Written beside the old file first, then swapped, so a crash never leaves half a file */
const U=n=>path.join(app.getPath('userData'),n);
const write=(f,t)=>{try{fs.writeFileSync(f+'.new',t);if(fs.existsSync(f))fs.copyFileSync(f,f+'.old');fs.renameSync(f+'.new',f);return true}catch(e){return false}};
let S={b:{width:460,height:740},B:null,c:null,m:'big',a:true,o:1,log:'',on:false,k:'Control+Alt'},P=null,pages={},typing=false,cur=null;/* cur: the character that is open. Nothing open = the home screen */
const page=()=>HOME+(cur?cur.g+'?s='+cur.id:''),isPage=u=>{u=String(u).split(/[?#]/)[0];return u===HOME||isB(u.slice(HOME.length))&&u.startsWith(HOME)},isB=g=>typeof g==='string'&&M.ID.test(g)&&!!P&&Object.hasOwn(P.builds,g);
/* the finished page: one build and the app put together */
const pageOf=u=>{const g=u.split(/[?#]/)[0].slice(HOME.length);return pages[g]??=Buffer.from(g?M.page(P.builds[g],P.app):M.home(P.app))};
const save=()=>write(U('window.json'),JSON.stringify(S));
/* only a file with this exact name, on a drive of this PC. Never a network address */
const good=f=>typeof f==='string'&&f.length<400&&!/^[\\/]{2}/.test(f)&&path.isAbsolute(f)&&/^(Latest)?Client\.txt$/i.test(path.basename(f));
const num=(v,a,b,d)=>Number.isFinite(v)?Math.min(b,Math.max(a,Math.round(v))):d,KEYS=['Control+Alt','Control+Shift','off'];
const LIM={big:[340,400],small:[340,400],mini:[340,76]},KEY={big:'B',small:'b',mini:'c'};
const box=(b,w,h,lo=400)=>({width:num(b.width,340,2600,w),height:num(b.height,lo,1800,h),...(Number.isFinite(b.x)&&Number.isFinite(b.y)?{x:num(b.x,-20000,20000,0),y:num(b.y,-20000,20000,0)}:{})});
const load=()=>{for(const f of[U('window.json'),U('window.json.old')])try{const o=JSON.parse(fs.readFileSync(f,'utf8')),b=o.b||{},first=o.m===undefined;S={b:first?{...box(b,460,740),width:Math.max(460,num(b.width,340,2600,460)),height:Math.max(740,num(b.height,400,1800,740))}:box(b,460,740),B:o.B&&typeof o.B==='object'?box(o.B,1080,800):null,c:o.c&&typeof o.c==='object'?box(o.c,520,92,76):null,m:o.m===false||o.m==='small'||o.m==='mini'?'small':'big',a:o.a!==false,o:Number.isFinite(o.o)?Math.min(1,Math.max(.4,o.o)):1,log:good(o.log)?o.log:'',on:o.on===true&&good(o.log),k:KEYS.includes(o.k)?o.k:KEYS[0]};return}catch(e){}};
/* three sizes: big for planning, small for playing, mini for only the next step. Each keeps its own place */
const where=(a,m)=>{const o=S[KEY[m]];if(o&&o.x!==undefined)return{...o};if(m==='mini'){const w=Math.min(540,a.width);return{width:w,height:92,x:a.x+Math.round((a.width-w)/2),y:a.y+12}}const big=m==='big',w=big?Math.min(1080,Math.round(a.width*.66)):Math.min(o.width,a.width),h=big?Math.min(820,Math.round(a.height*.86)):Math.min(o.height,a.height);return{width:w,height:h,x:a.x+a.width-w-20,y:a.y+Math.max(0,Math.round((a.height-h)/2.6))}};
const okP=t=>{if(typeof t!=='string'||t.length>200000)return false;try{const o=JSON.parse(t);return!!o&&typeof o==='object'&&!!o.k&&typeof o.k==='object'&&!Array.isArray(o.k)}catch(e){return false}};
/* ---- save files: one file per character, each with everything inside. A broken one can never harm another one */
const ID=/^[a-z0-9]{1,12}$/,SF=id=>U('save-'+id+'.json'),nameOk=n=>typeof n==='string'&&/^[\p{L}\p{N}][\p{L}\p{N} '\u2019_-]{0,23}$/u.test(n.trim())?n.trim():'';
const TITLE=g=>P.builds[g]?.title||'Character';
const int=(v,a,b)=>Number.isInteger(v)&&v>=a&&v<=b?v:a;
const readS=id=>{if(!ID.test(id))return null;for(const f of[SF(id),SF(id)+'.old'])try{const t=fs.readFileSync(f,'utf8');if(!okP(t))continue;const o=JSON.parse(t);if(!M.ID.test(o.g))continue;return{id,g:o.g,n:nameOk(o.n)||TITLE(o.g),l:int(o.l,1,100),p:int(o.p,0,200),t:int(o.t,0,9e15),d:int(o.d,0,9e15),u:o.u==='all'||o.u==='tree'?o.u:'',i:int(o.i,0,999),k:sane(o.k)}}catch(e){}return null};
/* a value of the wrong kind is left out, so a damaged file still opens */
const STR=['tr','tw','pos','end','ov-h','ov-t'],sane=k=>{const o={};for(const x in k){const y=k[x];if(Array.isArray(y)&&y.length===2&&Number.isFinite(y[1])&&(y[0]===null||typeof y[0]!=='object')&&!(STR.includes(x)&&typeof y[0]!=='string')&&!(x==='lv'&&!Number.isFinite(+y[0])))o[x]=y}return o};
const putS=o=>write(SF(o.id),JSON.stringify(o));
const listS=()=>{let L=[];try{L=[...new Set(fs.readdirSync(app.getPath('userData')).map(f=>(f.match(/^save-([a-z0-9]{1,12})\.json(\.old)?$/)||[])[1]).filter(Boolean))].map(readS).filter(Boolean)}catch(e){}return L.sort((a,b)=>b.t-a.t)};
const view=()=>listS().map(({id,g,n,l,p,t,d,u})=>({id,g,n,l,p,t,d,u}));
const freeName=g=>{const N=new Set(listS().filter(x=>!x.d).map(x=>x.n));let n=TITLE(g),i=2;while(N.has(n))n=TITLE(g)+' '+i++;return n};
const newS=(g,n,k,l,p)=>{if(listS().length>=40)return null;let id;do id=Math.random().toString(36).slice(2,9)+'x';while(fs.existsSync(SF(id)));const o={id,g,n:n||freeName(g),l:l||1,p:p||0,t:Date.now(),d:0,u:'',i:0,k:k||{}};return putS(o)?o:null};
/* the progress of the first versions becomes a save file. The old file stays where it is */
const moveOld=()=>{if(readS('first'))return;for(const f of[U('progress.json'),U('progress.json.old')])try{const t=fs.readFileSync(f,'utf8');if(!okP(t))continue;const k=JSON.parse(t).k,l=Array.isArray(k.lv)?int(+k.lv[0],1,100):1;putS({id:'first',g:'dagger',n:'Nightfall Assassin',l,p:Array.isArray(k.tr)&&typeof k.tr[0]==='string'?int(k.tr[0].split('.').filter(Boolean).length,0,200):0,t:Date.now(),d:0,u:'',i:0,k});return}catch(e){}};
/* start over keeps the old state in a second file. Undo swaps the two, so undo can be undone too */
const TREE=['tr','tw','tq','ov-h'],LOOK=['ov-k','ov-o','ov-b'],BF=id=>U('before-'+id+'.json');
const reset=(id,kind)=>{const o=readS(id);if(!o||!write(BF(id),JSON.stringify(o)))return false;const k={};for(const x in o.k)if(kind==='tree'?!TREE.includes(x):LOOK.includes(x))k[x]=o.k[x];return putS({...o,k,u:kind,p:0,i:kind==='tree'?o.i:0,l:kind==='tree'?o.l:1,t:Date.now()})};
const unreset=id=>{const o=readS(id);if(!o)return false;try{const t=fs.readFileSync(BF(id),'utf8');if(!okP(t))return false;const b=JSON.parse(t);if(b.g!==o.g||b.id!==id)return false;fs.writeFileSync(BF(id),JSON.stringify(o));return putS({...b,n:o.n,d:0,u:o.u||'all',t:Date.now()})}catch(e){return false}};
/* deleted characters can come back. Only the sixth-oldest deleted one is really removed */
const clean=()=>{for(const o of listS().filter(x=>x.d).sort((a,b)=>b.d-a.d).slice(5))for(const f of[SF(o.id),SF(o.id)+'.old',SF(o.id)+'.new',BF(o.id),BF(o.id)+'.old'])try{fs.unlinkSync(f)}catch(e){}};
/* a save file from a friend is checked item by item: only plain short values get in */
const cleanK=k=>{const o={};let n=0;for(const x in k){const y=k[x];if(!/^[\w.' \u2019:,()-]{1,90}$/.test(x)||!Array.isArray(y)||y.length!==2||!Number.isFinite(y[1]))continue;const v=y[0];if(!(v===null||typeof v==='boolean'||Number.isFinite(v)||(typeof v==='string'&&v.length<8000&&!/[<>&"`]/.test(v))))continue;if(++n>3000)break;o[x]=[v,Math.min(y[1],Date.now())]}return o};

/* ---- the window */
const tell=(k,v)=>{if(win&&!win.isDestroyed()&&!win.webContents.isDestroyed())win.webContents.send('ov',k,v)};
/* asked for once each time it is shown. Never again and again, because that can push a game out of the way */
const top=()=>win.setAlwaysOnTop(true,'screen-saver');
const fresh=()=>{for(const t of[40,250,700])setTimeout(()=>{if(win&&!win.isDestroyed())win.webContents.invalidate()},t)};
const show=()=>{fit();top();win.showInactive();fresh()};
const showHide=()=>win.isVisible()?win.hide():show();
const setLock=v=>{if(v&&!cur)return;if(v&&!keysOk[5]){tell('say','Lock needs the key for unlocking, and another program uses it. Choose other keys in the settings.');return}locked=!!v&&!full;win.setIgnoreMouseEvents(locked);tell('lock',locked)};
/* always inside a screen that exists, and never bigger than it */
const fit=()=>{if(full)return;const b=win.getBounds(),a=screen.getDisplayMatching(b).workArea,w=Math.min(b.width,a.width),h=Math.min(b.height,a.height),x=Math.min(Math.max(b.x,a.x),a.x+a.width-w),y=Math.min(Math.max(b.y,a.y),a.y+a.height-h);if(x!==b.x||y!==b.y||w!==b.width||h!==b.height)win.setBounds({x,y,width:w,height:h})};
const setFull=v=>{v=!!v;if(v===full)return;if(v){small=win.getBounds();setLock(false)}full=v;win.setFocusable(v);top();win.moveTop();
 if(v){const a=screen.getDisplayMatching(small).workArea,w=Math.min(1080,a.width),h=Math.min(820,a.height);win.setBounds({x:a.x+Math.round((a.width-w)/2),y:a.y+Math.round((a.height-h)/2),width:w,height:h});win.focus()}else{win.setBounds(small);fit()}tell('full',v);fresh()};
const setMode=m=>{if(full||!KEY[m]||m===S.m)return;S[KEY[S.m]]=win.getBounds();const a=screen.getDisplayMatching(win.getBounds()).workArea;if(S.m!=='mini')S.r=S.m;S.m=m;win.setMinimumSize(...LIM[m]);win.setBounds(where(a,m));fit();save();tell('mode',m);top();fresh()};
/* typing is only possible while you search or rename. After that the keyboard belongs to the game again */
const setType=v=>{if(full)return;typing=!!v;win.setFocusable(typing);top();if(typing)win.focus()};
const keys=()=>{globalShortcut.unregisterAll();keysOk={};if(S.k!=='off'){const K={1:showHide,2:()=>tell('key','next'),3:()=>tell('key','back'),4:()=>tell('key','tab'),5:()=>setLock(!locked),6:()=>{if(!win.isVisible())show();setMode(S.m==='big'?'small':'big')},7:()=>{if(!win.isVisible())show();if(cur)setMode(S.m==='mini'?(S.r||'small'):'mini')}};for(const k in K)try{keysOk[k]=globalShortcut.register(S.k+'+'+k,K[k])}catch(e){keysOk[k]=false}}if(locked&&!keysOk[5])setLock(false);tell('keys',{k:S.k,bad:[1,2,3,4,5,6,7].filter(k=>!keysOk[k])})};

/* ---- the game log: open, read only what is new, close at once. The file is never held open and never written */
let timer=null,pos=0,rest='',dec=null;
const stopLog=()=>{clearInterval(timer);timer=null;rest='';fails=0};
const look=async()=>{if(busy||!timer)return;busy=true;const me=timer;let h;try{const n=(await fs.promises.stat(S.log)).size;if(fails>4)tell('log',{on:true,f:S.log});fails=0;if(n<pos){pos=0;rest='';dec=new StringDecoder('utf8')}
  if(n>pos){const from=Math.max(pos,n-(1<<20)),b=Buffer.alloc(n-from);if(from>pos)rest='';h=await fs.promises.open(S.log,'r');const r=await h.read(b,0,b.length,from);if(me===timer){pos=from+r.bytesRead;const L=(rest+dec.write(b.subarray(0,r.bytesRead))).split(/\r?\n/);rest=L.pop().slice(-2000);for(const x of L){const e=parse(x);if(e)tell('game',e)}}}}
 catch(e){if(++fails===5)tell('log',{on:true,f:S.log,err:'I cannot read Client.txt right now. I keep trying.'})}finally{if(h)await h.close().catch(()=>{});busy=false}};
const startLog=async()=>{stopLog();if(!good(S.log))return tell('log',{on:false,err:'That is not Client.txt on this PC.'});try{const s=await fs.promises.stat(S.log);if(!s.isFile())throw 0;pos=s.size;dec=new StringDecoder('utf8')}catch(e){return tell('log',{on:false,err:'I cannot find Client.txt there. Start the game once, or choose the file.'})}timer=setInterval(look,1000);tell('log',{on:true,f:S.log})};
/* only when you press the button: read the older lines once, for the same kinds. Nothing is kept */
const scan=async()=>{const E=[];let h;try{h=await fs.promises.open(S.log,'r');const n=(await h.stat()).size,d=new StringDecoder('utf8');let at=Math.max(0,n-(200<<20)),r='';const b=Buffer.alloc(1<<20);while(at<n){const x=await h.read(b,0,Math.min(b.length,n-at),at);if(!x.bytesRead)break;at+=x.bytesRead;const L=(r+d.write(b.subarray(0,x.bytesRead))).split(/\r?\n/);r=L.pop().slice(-2000);for(const l of L){const e=parse(l);if(e&&e.t!=='dead'&&e.t!=='gen'){if(e.t==='area'&&E.length&&E[E.length-1].t==='area')E.pop();E.push(e)}}if(E.length>60000)E.splice(0,20000)}}catch(e){return null}finally{if(h)await h.close().catch(()=>{})}return E};
const guess=async()=>{for(const d of'CDEFGH')for(const p of['Program Files (x86)/Steam/steamapps/common','Program Files/Steam/steamapps/common','SteamLibrary/steamapps/common','Steam/steamapps/common','Games/Steam/steamapps/common','Program Files (x86)/Grinding Gear Games','Program Files/Grinding Gear Games','Grinding Gear Games','Program Files/Epic Games','Epic Games']){const f=path.normalize(`${d}:/${p}/Path of Exile 2/logs/Client.txt`);try{if((await fs.promises.stat(f)).isFile())return f}catch(e){}}return''};

const ok=e=>win&&!win.isDestroyed()&&e.sender===win.webContents&&e.senderFrame&&isPage(e.senderFrame.url);
const problem=t=>{dialog.showErrorBox(NAME,t+'\n\nYour progress is safe. Try to start it again. If this comes back, extract the zip again into a new folder.')};
/* the same walls for the window and for the trial runs */
const guard=(ses,get)=>{const head={'content-type':'text/html; charset=utf-8','x-content-type-options':'nosniff','content-security-policy':M.CSP+"; frame-ancestors 'none'"};
 ses.protocol.handle('guide',q=>{let b=null;try{b=get(q.url)}catch(e){}return b?new Response(b,{headers:head}):new Response('',{status:404})});
 ses.setSpellCheckerEnabled(false);ses.setPermissionRequestHandler((w,p,cb)=>cb(false));ses.setPermissionCheckHandler(()=>false);ses.setDevicePermissionHandler(()=>false);
 ses.webRequest.onBeforeRequest((d,cb)=>cb({cancel:!(get.any?d.url.startsWith(HOME):isPage(d.url))&&!d.url.startsWith('data:')&&!d.url.startsWith('blob:guide:')&&!(!app.isPackaged&&d.url.startsWith('devtools:'))}))};
const PREF=()=>({preload:path.join(__dirname,'preload.js'),contextIsolation:true,sandbox:true,nodeIntegration:false,webSecurity:true,webviewTag:false,navigateOnDragDrop:false,spellcheck:false,enableWebSQL:false,devTools:!app.isPackaged,backgroundThrottling:false});
/* ---- updates */
let upS={busy:false,p:0,msg:'',news:[],core:null,done:[]},trial=null,trialHtml='',trialSes=null,readyT=0;
const upView=()=>({...upS,on:P.st.on,auto:P.st.auto,t:P.st.t,app:P.app.n,builds:Object.values(P.builds).map(b=>({id:b.id,full:b.full,v:b.v})),back:['app',...Object.keys(P.builds)].filter(k=>P.canBack(k))});
const upTell=()=>{if(!cur)tell('up',upView());else tell('news',upS.news.length+(upS.core?1:0))};
/* a hidden window runs every screen of the new version once. Only then it may replace the old one */
const tryIt=h=>new Promise(res=>{trialHtml=Buffer.from(h);if(!trialSes){trialSes=session.fromPartition('trial');const g=()=>trialHtml;g.any=true;guard(trialSes,g);trialSes.on('will-download',e=>e.preventDefault())}
 const w=new BrowserWindow({width:1000,height:760,show:false,focusable:false,skipTaskbar:true,webPreferences:{...PREF(),session:trialSes}});let over=false;const end=bad=>{if(over)return;over=true;clearTimeout(t);trial=null;if(!w.isDestroyed())w.destroy();res(bad)};const t=setTimeout(()=>end('too slow'),45000);trial={w,end};
 w.webContents.on('render-process-gone',()=>end('stopped'));w.webContents.on('did-fail-load',()=>end('did not open'));w.webContents.on('did-finish-load',()=>w.webContents.send('ov','trial',1));w.loadURL(HOME+'trial?s=trial').catch(()=>{})});
const upCheck=async me=>{if(upS.busy||(!P.st.on&&!me))return;upS={...upS,busy:true,msg:me?'Looking on GitHub':'',p:0};upTell();try{const L=await UP.fetchList();P.st.t=Date.now();P.save();const N=P.news(L);upS={...upS,busy:false,news:N.filter(x=>x.fits),core:L.core&&L.core.v>CORE?L.core:N.some(x=>!x.fits)?{v:0,n:'',note:[]}:null,msg:''};if(me&&!upS.news.length&&!upS.core)upS.msg='You have the newest version.'}
 catch(e){upS={...upS,busy:false,msg:me?(e.message==='none'?'There are no updates on GitHub yet.':'I cannot reach GitHub right now. Your guide works without it.'):''}}upTell();if(P.st.auto&&upS.news.length&&!cur)upGet()};
const upGet=async()=>{if(upS.busy||cur||!upS.news.length)return;const N=upS.news;upS={...upS,busy:true,p:.02,msg:'',done:[]};upTell();let lp=0;try{await UP.install(P,N,tryIt,p=>{upS.p=p;if(p-lp>.03||p>=1){lp=p;upTell()}});pages={};upS={...upS,busy:false,p:0,news:[],done:N.map(x=>({n:x.n,note:x.note,id:x.id}))};if(!cur)go(null)}catch(e){upS={...upS,busy:false,p:0,msg:/^The /.test(e.message)?e.message:'The download did not work. Nothing was changed. Try again later.'};upTell()}};
const upBack=k=>{if(upS.busy||cur||!P.back(k))return;pages={};upS={...upS,news:[],done:[],msg:'You are back on the version before.'};go(null)};
/* a screen that does not answer after an update: back to the version before, by itself */
const watch=()=>{clearTimeout(readyT);readyT=setTimeout(()=>{if(!win||win.isDestroyed())return;const k=cur&&P.canBack(cur.g)?cur.g:P.canBack('app')?'app':'';if(k&&P.back(k)){pages={};upS={...upS,msg:'The new version did not start, so I went back to the one before.'};go(null)}},12000)};
const make=()=>{
 load();P=new UP.Parts(path.join(__dirname,'base'),U('updates'));try{P.load();if(!P.app||!Object.keys(P.builds).length)throw 0}catch(e){problem('A guide file is missing.');return app.exit(1)}
 moveOld();clean();const ses=session.defaultSession;guard(ses,u=>isPage(u)?pageOf(u):null);
 /* the only file you can save from here is your own build file, and you choose where */
 ses.on('will-download',(e,d)=>{const n=d.getFilename();if(!/^blob:guide:/.test(d.getURL())||!/^[\w .-]{1,80}\.build$/.test(n)){e.preventDefault();return}d.setSaveDialogOptions({title:'Save your build file',defaultPath:n,filters:[{name:'Build file',extensions:['build']}]})});
 const a=screen.getPrimaryDisplay().workArea,b=where(a,S.m)
 win=new BrowserWindow({...b,minWidth:LIM[S.m][0],minHeight:LIM[S.m][1],frame:false,show:false,focusable:false,alwaysOnTop:true,maximizable:false,minimizable:false,fullscreenable:false,backgroundColor:'#0a0c1c',title:NAME,icon:path.join(__dirname,'icon.png'),
  webPreferences:PREF()});
 win.webContents.setWebRTCIPHandlingPolicy('disable_non_proxied_udp');win.setMenu(null);win.setOpacity(S.o);win.setTitle(NAME);win.on('page-title-updated',e=>e.preventDefault());
 /* if the page is slow, breaks or stops, you always see something */
 let shown=false,tries=0;const first=()=>{if(!shown){shown=true;show()}};win.once('ready-to-show',first);setTimeout(()=>{if(win&&!win.isDestroyed())first()},6000);
 const again=why=>{if(win.isDestroyed())return;if(++tries===2){const k=cur&&P.canBack(cur.g)?cur.g:P.canBack('app')?'app':'';if(k&&P.back(k)){pages={};upS={...upS,msg:'The new version stopped, so I went back to the one before.'}}}if(tries>3){problem('The guide stopped: '+why+'.');return app.exit(1)}setTimeout(()=>{if(!win.isDestroyed())win.loadURL(page()).catch(()=>{})},500)};
 win.webContents.on('render-process-gone',(e,d)=>{if(d.reason!=='clean-exit')again(d.reason)});win.webContents.on('did-fail-load',(e,c,d,u,m)=>{if(m&&c!==-3)again(d)});win.on('unresponsive',()=>{win.webContents.forcefullyCrashRenderer()});
 win.webContents.on('did-finish-load',()=>{watch();if(cur){const o=readS(cur.id);tell('start',{o:S.o,on:S.on,a:S.a,s:o,p:o?JSON.stringify({i:o.i,k:o.k}):''})}else tell('start',{o:S.o,a:S.a,L:view(),B:Object.values(P.builds).sort((a,b)=>(a.o||99)-(b.o||99)).map(b=>({id:b.id,full:b.full,...b.card}))});upTell();tell('mode',S.m);if(full)tell('full',true);if(locked)tell('lock',true);keys();if(cur&&S.on&&S.log)startLog();setTimeout(()=>tries=0,60000)});
 win.loadURL(page()).catch(()=>{});
 let t;const keep=()=>{clearTimeout(t);t=setTimeout(()=>{if(win&&!win.isDestroyed()&&!full){S[KEY[S.m]]=win.getBounds();save()}},400)};win.on('move',keep);win.on('resize',keep);
 screen.on('display-removed',()=>setTimeout(()=>!win.isDestroyed()&&fit(),500));screen.on('display-metrics-changed',()=>setTimeout(()=>!win.isDestroyed()&&fit(),500));
 win.on('closed',()=>{win=null;if(trial)trial.end('closed');app.quit()});win.on('blur',()=>{if(typing&&!full){setType(false);tell('typed',false)}});
 setTimeout(()=>upCheck(),4000);setInterval(()=>upCheck(),6*36e5);
 try{tray=new Tray(nativeImage.createFromPath(path.join(__dirname,'icon.png')).resize({width:16,height:16}));tray.setToolTip(NAME);tray.setContextMenu(Menu.buildFromTemplate([{label:'Show or hide',click:showHide},{label:'Unlock the window',click:()=>setLock(false)},{label:'Put it in the middle',click:()=>{setFull(false);const d=screen.getPrimaryDisplay().workArea;S.m='small';win.setMinimumSize(...LIM.small);S.b={x:d.x+80,y:d.y+40,width:460,height:Math.min(740,d.height-60)};win.setBounds(S.b);save();tell('mode','small');show()}},{type:'separator'},{label:'Close the guide',click:()=>app.quit()}]));tray.on('click',showHide)}catch(e){tray=null}};

/* go to a character or to the home screen */
const list=m=>{tell('list',{L:view(),m:m||''});fresh()},go=o=>{setFull(false);setLock(false);stopLog();typing=false;win.setFocusable(false);top();if(o&&!isB(o.g))return list('This build is not on your PC yet. Press Look for updates.');if(!o&&S.m==='mini')setMode(S.r||'small');cur=o?{id:o.id,g:o.g,n:o.n,l:o.l,p:o.p,t:o.t,i:o.i}:null;win.loadURL(page()).catch(()=>{})};
ipcMain.on('ov',(e,k,v)=>{if(trial&&!trial.w.isDestroyed()&&e.sender===trial.w.webContents){if(k==='tried')trial.end(v===''?'':String(v).slice(0,200)||'error');return}if(!ok(e))return;
 if(k==='progress'){if(cur&&v&&v.id===cur.id&&okP(v.t)){const o=readS(cur.id)||{...cur,d:0,u:''},q=JSON.parse(v.t);putS({...o,k:q.k,i:int(q.i,0,999),l:int(v.l,1,100),p:int(v.p,0,200),t:Date.now()})}}
 else if(k==='home')go(null);
 else if(k==='open'){const o=readS(v);if(o&&!o.d&&!cur){putS({...o,t:Date.now()});go(o)}}
 else if(k==='new'){if(isB(v)&&!cur){const o=newS(v);if(o)go(o);else list('There is no room for more characters. Delete one first.')}}
 else if(k==='rename'){const o=v&&readS(v.id),n=v&&nameOk(v.n);if(o&&!cur){if(n)putS({...o,n});list(n?'':'Use letters and numbers, up to 24.')}}
 else if(k==='del'){const o=readS(v);if(o&&!cur){putS({...o,d:Date.now()});clean();list()}}
 else if(k==='undel'){const o=readS(v);if(o&&!cur){putS({...o,d:0,t:Date.now()});list()}}
 else if(k==='reset'){if(v&&['all','tree'].includes(v.k)&&typeof v.id==='string'&&(!cur||cur.id===v.id)){const y=reset(v.id,v.k);if(cur)go(cur);else list(y?'':'That did not work. Nothing was changed.')}}
 else if(k==='unreset'){if(typeof v==='string'&&(!cur||cur.id===v)){const y=unreset(v);if(cur)go(cur);else list(y?'':'That did not work. Nothing was changed.')}}
 else if(k==='type')setType(v===true);
 else if(k==='ready')clearTimeout(readyT);
 else if(k==='anim'){S.a=v===true;save()}
 else if(k==='up'){if(v==='check')upCheck(true);else if(v==='get')upGet();else if(v==='on'||v==='off'){P.st.on=v==='on';if(!P.st.on)P.st.auto=false;P.save();upTell();if(P.st.on)upCheck(true)}else if(v==='auto'||v==='ask'){P.st.auto=v==='auto';P.save();upTell()}else if(v==='page')shell.openExternal(PAGE);else if(v==='seen'){upS.done=[];upS.msg=''}else if(typeof v==='string'&&v.startsWith('back:'))upBack(v.slice(5))}
 else if(k==='close')app.quit();else if(k==='hide')win.hide();else if(k==='lock')setLock(true);else if(k==='full')setFull(v===true);
 else if(k==='drag'){const c=screen.getCursorScreenPoint();if(v==='start'){const b=win.getBounds();grab={x:c.x-b.x,y:c.y-b.y,w:b.width,h:b.height}}else if(v==='move'&&grab&&!grab.e)win.setBounds({x:c.x-grab.x,y:c.y-grab.y,width:grab.w,height:grab.h});else if(v==='end'){grab=null;fit()}}
 else if(k==='edge'){const c=screen.getCursorScreenPoint();if(['w','e','s','sw','se'].includes(v))grab={e:v,x:c.x,y:c.y,b:win.getBounds()};else if(v==='move'&&grab&&grab.e){const{b,e}=grab,a=screen.getDisplayMatching(b).workArea,dx=c.x-grab.x,dy=c.y-grab.y;let w=b.width+(e.includes('e')?dx:e.includes('w')?-dx:0),h=b.height+(e.includes('s')?dy:0);w=Math.min(a.width,Math.max(LIM[S.m][0],w));h=Math.min(S.m==='mini'?170:a.height,Math.max(LIM[S.m][1],h));win.setBounds({x:e.includes('w')?b.x+b.width-w:b.x,y:b.y,width:w,height:h})}else if(v==='end'){grab=null;fit();fresh()}}
 else if(k==='mode'){if(v!=='mini'||cur)setMode(KEY[v]?v:S.m==='big'?'small':'big')}
 else if(k==='opacity'){if(Number.isFinite(v)){S.o=Math.min(1,Math.max(.4,v));win.setOpacity(S.o);save()}}
 else if(k==='keys'){if(KEYS.includes(v)){S.k=v;save();keys()}}
 else if(k==='size'){if(S.m==='mini')return;const b=win.getBounds(),d=v>0?1:-1,a=screen.getDisplayMatching(b).workArea,w=Math.min(a.width,num(b.width+d*70,340,2600,460)),h=Math.min(a.height,num(b.height+d*80,400,1800,740));win.setBounds({x:b.x+b.width-w,y:b.y,width:w,height:h});fit();fresh()}
 else if(k==='copy'){if(typeof v==='string'&&/^[\w '\u2019,:-]{1,60}$/.test(v))clipboard.writeText(v)}
 else if(k==='logoff'){S.on=false;save();stopLog();tell('log',{on:false})}});
ipcMain.handle('logon',async(e,pick)=>{if(!ok(e)||asking)return false;asking=true;try{
 let f=pick===true?'':(S.log||await guess());
 if(!f){win.setFocusable(true);const r=await dialog.showOpenDialog(win,{title:'Choose Client.txt in the logs folder of Path of Exile 2',properties:['openFile'],filters:[{name:'Client.txt',extensions:['txt']}]});win.setFocusable(full);top();if(r.canceled||!r.filePaths.length)return false;f=r.filePaths[0]}
 if(!good(f)){tell('log',{on:!!timer,err:'That is not Client.txt on this PC.'});return false}
 S.log=f;S.on=true;save();await startLog();return true}finally{asking=false}});
ipcMain.handle('scan',async e=>{if(!ok(e)||asking||!cur||!good(S.log)||!S.on)return null;asking=true;try{return await scan()}finally{asking=false}});
/* save a character to a file you choose, or open one */
ipcMain.handle('file',async(e,id)=>{if(!ok(e)||asking||cur)return'';asking=true;const F=[{name:'Guide save',extensions:['poe2save']}];win.setFocusable(true);try{
 if(id){const o=readS(id);if(!o)return'';const r=await dialog.showSaveDialog(win,{title:'Save a copy of '+o.n,defaultPath:o.n.replace(/[^\w -]/g,'')+'.poe2save',filters:F});if(r.canceled||!r.filePath)return'';const f=/\.poe2save$/i.test(r.filePath)?r.filePath:r.filePath+'.poe2save';fs.writeFileSync(f,JSON.stringify({poe2guide:1,g:o.g,n:o.n,l:o.l,p:o.p,k:o.k}));return'Saved a copy of '+o.n+'.'}
 const r=await dialog.showOpenDialog(win,{title:'Open a saved character',properties:['openFile'],filters:F});if(r.canceled||!r.filePaths.length)return'';const f=r.filePaths[0],bad='That is not a save file of this guide.';if(!/\.poe2save$/i.test(f)||fs.statSync(f).size>300000)return bad;
 const t=fs.readFileSync(f,'utf8');if(!okP(t))return bad;const o=JSON.parse(t);if(o.poe2guide!==1||!M.ID.test(o.g))return bad;if(!isB(o.g))return'You do not have this build yet. Press Look for updates first.';const N=new Set(listS().map(x=>x.n)),n=nameOk(o.n),m=newS(o.g,n&&!N.has(n)?n:'',cleanK(o.k),int(o.l,1,100),int(o.p,0,200));list();return m?'Added '+m.n+'.':'There is no room for more characters. Delete one first.'}
 catch(x){return'That did not work. Try another folder.'}finally{asking=false;if(win&&!win.isDestroyed()){win.setFocusable(false);top()}}});
process.on('uncaughtException',e=>{try{write(U('problem.txt'),String(e&&e.stack||e).slice(0,4000))}catch(x){}});
app.on('second-instance',()=>{if(win){setLock(false);show()}});app.on('will-quit',()=>{globalShortcut.unregisterAll();stopLog()});app.on('window-all-closed',()=>app.quit());
app.whenReady().then(make);
