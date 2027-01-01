"""make the parts: app.gz and one file per build -> build/program/base (inside the exe) and build/site/app (for GitHub)"""
import json,re,gzip,hashlib,os,sys,shutil
W=os.environ['PROJECT']+'/';V=json.load(open(W+'overlay/versions.json'))
B={'dagger':('Nightfall Assassin Shadow','Nightfall','Nightfall Assassin','Nightfall Assassin Shadow'),'shadow':('Trap Infiltrator Shadow','Trap Shadow','Trap Infiltrator','Trap Infiltrator Shadow'),'witch':('Minion Army Witch','Army Witch','Minion Army','Minion Army Witch'),'duelist':('Explosive bleed Duelist','Bleed Duelist','Bleed Duelist','Explosive Bleed Duelist')}
C={'shadow':'Shadow|Infiltrator|Assassin','dagger':'Shadow|Assassin|Infiltrator','witch':'Witch|Infernalist|Blood Mage|Lich|Abyssal Lich','duelist':'Duelist|Master at Arms|Knight'}
X=json.load(open(W+'overlay/screens/build-cards.json'))
css=open(W+'overlay/screens/window.css').read()+'@keyframes flx{to{stroke-dashoffset:-34}}.flx{animation:flx 1s linear infinite}@media(prefers-reduced-motion:reduce){.flx{animation:none}}'
import base64
fonts=''.join("@font-face{font-family:'Source Sans 3';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}"%(w,base64.b64encode(open(W+f'guides/fonts/source-sans-3-latin-{w}-normal.woff2','rb').read()).decode()) for w in(400,600,700))
mods={'app':dict(m='app',api=1,v=V['app']['v'],n=V['app']['n'],js=open(W+'overlay/screens/window.js').read(),css=css.replace('/*FONTS*/',fonts),start=open(W+'overlay/screens/home.html').read().replace('/*FONTS*/',fonts))}
for g,(f,n,t,full) in B.items():mods[g]=dict(m='build',api=1,id=g,o=list(B).index(g)+1,v=V[g]['v'],n=n,title=t,full=full,cls=C[g].split('|'),card=X[g],html=open(W+f'build/site/{g}.html').read())
def pack(o):return gzip.compress(json.dumps(o,ensure_ascii=False,separators=(',',':')).encode(),9,mtime=0)
pub=sys.argv[1] if len(sys.argv)>1 else W+'build/site/app';shutil.rmtree(pub,ignore_errors=True);os.makedirs(pub)
L=dict(v=1,core=V['core'],app=None,builds=[])
for k,o in mods.items():
    b=pack(o);fn=f"{k}-{o['v']}.gz";open(f'{pub}/{fn}','wb').write(b);e=dict(v=o['v'],n=V[k]['n'] if k=='app' else o['full'],file=fn,sha=hashlib.sha256(b).hexdigest(),size=len(b),api=1,note=V[k].get('note',[]))
    if k=='app':L['app']=e
    else:L['builds'].append(dict(id=k,**e))
    if len(sys.argv)<2:os.makedirs(W+'build/program/base',exist_ok=True);open(W+f'build/program/base/{k}.gz','wb').write(b)
json.dump(L,open(f'{pub}/list.json','w'),indent=1,ensure_ascii=False)
print({k:len(open(f"{pub}/{k}-{o['v']}.gz",'rb').read())//1024 for k,o in mods.items()},'KB')
