"""turn the Duelist page into another class: shared steps"""
import re,colorsys,os
R=lambda f:open(f).read()
class P:
    def __init__(s): s.s=R(os.environ['PROJECT']+'/build/guides/duelist.html')
    def r(s,a,b,c=1):
        n=s.s.count(a);assert (n==c if c else n),(n,a[:110]);s.s=s.s.replace(a,b)
    def cut(s,a,b,new,after=0,incl=False):
        i=s.s.index(a,after);j=s.s.index(b,i+len(a))+(len(b) if incl else 0);s.s=s.s[:i]+new+s.s[j:]
    def recolor(s,hue,sat=.9,keep=()):
        out=[]
        def f(m):
            h=m[1];r,g,b=[int(h[i:i+2],16)/255 for i in(0,2,4)];H,Lz,S=colorsys.rgb_to_hls(r,g,b);d=H*360
            if S>.12 and (d>=325 or d<=8):
                r,g,b=colorsys.hls_to_rgb(hue/360,Lz,min(1,S*sat));return '#%02x%02x%02x'%tuple(round(x*255) for x in(r,g,b))
            return m[0]
        for l in s.s.split('\n'):
            out.append(l if l.startswith('const gc=') or 'const C=[[' in l or l.startswith('const T=') else re.sub(r'#([0-9a-fA-F]{6})\b',f,l))
        s.s='\n'.join(out)
def common(p,c):
    """c: dict of class parts"""
    p.recolor(c['hue'],c.get('sat',.9))
    p.cut(':root{','}',c['root'],incl=True)
    p.r('#bdeefb',c['hi'],None)
    p.r('<title>Explosive bleed Duelist</title>','<title>%s</title>'%c['title']);p.cut('<meta name="claude:search" content="','">','<meta name="claude:search" content="%s">'%c['search'],incl=True)
    p.r('<h1>Explosive Bleed Duelist</h1>','<h1>%s</h1>'%c['h1'])
    p.cut('<svg id="sky"','</svg>',c['sky'],incl=True)
    i=p.s.index('<div id="sword">');p.cut('<svg viewBox="0 0 1000 170"','</svg>',c['bar'],after=i,incl=True)
    p.cut('<svg id="scene"','</svg>',c['scene'],incl=True)
    p.cut('#pl,#sw1,#en{transition','#cap{display:grid',c['scss'])
    # data
    p.cut('const S={\n','const bosses=[',c['d1']);p.cut('let P=[],E=[],L=','const KEY=',c['d2']);p.r("const KEY='duelist-path-v1'","const KEY='%s'"%c['key'])
    p.cut('/* second ending: Eviscerate','ico.drop=',c['d3'])
    p.cut('/* split the first passives','const BT=','')
    p.cut('const words={','const WR=',R(c['words'])+'\n')
    p.r("const old17=()=>!val('lv')&&Object.keys(st.k).some(k=>/^[ab]\\d$/.test(k)&&val(k));",'const old17=()=>false;')
    p.cut('const go={z2:','const met=',c['go']+c['art']);p.cut('const hows=[','$(\'how\').innerHTML',c['hows'])
    p.cut('/* fight */','const loop=()=>',c['fight'])
    p.cut('const T={"n"',',DOWN=1,','const T='+c['T']+',DOWN=1,',incl=True)
    i=p.s.index("order=[0,2,6,3,1,5,4,7,8],needs=");j=p.s.index('\n',i);p.s=p.s[:i]+'order=[0,2,6,3,1,5,4,7,8];'+p.s[j:]
    p.r('let slot=0;const NE=needs.slice(5);BL.w=swords.slice(5);','let slot=0;')
    p.cut('const blade=d=>',"$('doll').innerHTML",c['blade'])
    p.cut('const need=()=>','\n','',incl=True);p.cut("const G=['a1'",'/* what each skill',c['gear']);p.r('need();gear();','gear();')
    p.cut('/* what each skill','/* build window: step picker',c['d4'])
    p.cut('const base=[...swords','$(\'ck\').onclick',c['check']);p.cut('const RD=[','const ready=',c['rd'])
    p.r("L[i].forEach((q,j)=>add(q[0],'Passive, '+l,()=>{toBuild(i,1);const n=T.g[ekey()].flatMap(g=>g[0]).find(n=>tn(n)===q[0]);if(n!=null){focusOn(n);paint()}},why[q[0]]));","T.g[ekey()].filter(g=>g[1]===i).forEach(g=>{const n=g[0][g[0].length-1];add(tn(n),'Passive, '+l,()=>{toBuild(i,1);focusOn(n);paint()},why[tn(n)])});")
    p.r("add(q[0],'Sword, usable from level '","add(q[0],'%s, usable from level '"%c['weapon'])
    p.cut(",DOWN=1,START='",'\n',",DOWN=%d,START='%s',ATTR='%s';\n"%(c['down'],c['start'],c['attr']),incl=True) if ",DOWN=1,START='" in p.s else None
    p.cut('<p>Nobody has published','<div id="rows">',c['why']);p.r('Why this build and not another?','Why this build and not another?')
    for a,b in c['acts']: p.r(a,b)
    p.cut('Checked December 29, 2026, patch 1.0.1.','trust the game.</p>',c['foot'],incl=True)
    p.cut('<p style="margin-top:8px">Sources:','</p>',c['src'],incl=True)
    p.cut('<details class="fold"><summary>Is this sword better than mine?','<details class="fold"><summary>Find good gear in shops faster',c['tool'])
    p.r('<div id="need"></div>','')
    p.cut('<code id="rx">','</code>','<code id="rx">%s</code>'%c['rx'],incl=True)
