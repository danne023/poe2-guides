/* The guide is made of parts that can be updated alone:
   app    the screens and features (one file)
   builds one file per build: texts, skill tree, gems, gear, bosses
   Both only ever run inside the window, where they cannot reach your files, the internet or Windows. The program itself is not a part and never changes itself. */
const crypto=require('crypto'),zlib=require('zlib');
const API=1,ID=/^[a-z]{3,16}$/,sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const txt=(v,n)=>typeof v==='string'&&v.length>0&&v.length<=n&&!/[<>&\u0000-\u001f]/.test(v),ver=v=>Number.isInteger(v)&&v>0&&v<1e9;
const CSP="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; font-src data:; img-src data: blob:; base-uri 'none'; form-action 'none'";
const HEAD=`<meta http-equiv="Content-Security-Policy" content="${CSP}">\n<script>for(const k of["RTCPeerConnection","webkitRTCPeerConnection","RTCDataChannel","WebTransport"])try{delete window[k]}catch(e){}</script>\n`;
const need=(ok,t)=>{if(!ok)throw Error(t)};
const check=o=>{need(o&&typeof o==='object','empty');need(ver(o.v),'version');need(o.api===API,'made for another version of the program');
 if(o.m==='app'){need(txt(o.n,20),'name');for(const k of['js','css','start'])need(typeof o[k]==='string'&&o[k].length>200&&o[k].length<3e6,k);need(o.js.includes('__OB__')&&o.start.includes('<!--HEAD-->'),'anchors')}
 else{need(o.m==='build'&&ID.test(o.id),'id');for(const[k,n]of[['n',24],['full',60],['title',22]])need(txt(o[k],n),k);need(Array.isArray(o.cls)&&o.cls.length&&o.cls.length<20&&o.cls.every(c=>/^[A-Za-z ]{2,30}$/.test(c)),'classes');const c=o.card;need(c&&txt(c.d,160)&&txt(c.x,160)&&[c.a,c.b].every(x=>/^#[0-9a-f]{6}$/i.test(x)),'card');need(typeof c.s==='string'&&c.s.length<9000&&/^<svg[\s\S]*<\/svg>$/.test(c.s)&&!/<script|\son\w+\s*=|javascript:|foreignObject|<image|<a\b|href|<style/i.test(c.s),'picture');need(typeof o.html==='string'&&o.html.length>5000&&o.html.length<4e6,'page')}
 return o};
/* a part is one compressed file. Never bigger than 6 MB when it is open */
const open=b=>check(JSON.parse(zlib.gunzipSync(b,{maxOutputLength:6<<20}).toString('utf8')));
const one=(s,a,b)=>{const i=s.indexOf(a);need(i>=0&&s.indexOf(a,i+1)<0,'the page has no place for: '+String(a).slice(0,40));return s.slice(0,i)+b+s.slice(i+a.length)};
const last=(s,a,b)=>{const i=s.lastIndexOf(a);need(i>=0,'the page has no place for: '+a);return s.slice(0,i)+b+s.slice(i)};
/* put one build and the app together */
const page=(b,a)=>{let s=b.html;const k=s.match(/const KEY='[a-z]+-path-v1';/);need(k&&k[0]===`const KEY='${b.id}-path-v1';`,'the key');
 s=one(s,k[0],k[0].slice(0,-1)+"+((s)=>s==='first'||!s?'':'-'+s)(new URLSearchParams(location.search).get('s'));");s=one(s,'const save=()=>{try{localStorage.setItem(KEY','const save=()=>{if(window.oStop)return;try{localStorage.setItem(KEY');
 s=last(s,'}\n</script>',a.js.split('__OB__').join(JSON.stringify({g:b.id,n:b.n,c:b.cls.join('|')})));return last(s,'</head>',HEAD+'<style>'+a.css+'</style>\n')};
const home=a=>one(a.start,'<!--HEAD-->',HEAD);
module.exports={API,ID,CSP,sha,check,open,page,home,txt,ver};
