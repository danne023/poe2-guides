import re
K={}
EKR=.79/1.45
for l in open('/home/claude/pob2/d9.log'):
    if l.startswith('K\t'):
        p=l.rstrip().split('\t');K[p[1]]=(float(p[2])/2,float(p[3]))   # calc used 100% more: divide back to "no darkness"
def sim(sa,bon,wk,N=5,D0=35,DF=True,imp=False,anc=0.0,ancStrike=True,glory=1.5,rage=False,weave=6,T=60,impcap=20,gb=1.22,rt=1,trace=False,echo=True,ek=0,ekn=10,life=7.2,G0=0):
    s0,sp=K[f'{sa}/{wk}/strike/0'];s1,_=K[f'{sa}/{wk}/strike/21'];d0,_=K[f'{sa}/{wk}/dash/0'];d1,_=K[f'{sa}/{wk}/dash/21'];b0,bs=K[f'{bon}/{wk}/bon/0'];b1,_=K[f'{bon}/{wk}/bon/21']
    t=0;D=D0;G=G0;ecl=None;sh=[];sd=0;sdt=0;im=[];eng=-9;cdS=cdB=0;dmg=0;up=0;log=[];hid=False;n1=0;mana=0
    reg=3+(3 if DF else 0)
    def gain(x):
        nonlocal D,G
        if ecl is not None:x*=.2
        a=min(x,D0-D);a=max(a,0);D+=a;G+=a*glory
    def adv(dt):
        nonlocal t,D,ecl,up,sd
        steps=max(1,int(dt/.02));h=dt/steps
        for _ in range(steps):
            t+=h;gain(reg*h)
            if ecl is not None:
                up+=h;e=t-ecl['t']
                k=int(e-3) if e>=3 else -1
                if e>=3 and k>ecl['k']:
                    ecl['k']=k;D-=7.3*(1+k)
                    if D<=0:D=0;ecl=None
    def shades():
        nonlocal sh
        if ecl is None:sh=[x for x in sh if x>t]
        return len(sh)
    def addsh():
        sh.append(t+life)
        while len(sh)>N:sh.pop(0)
    def more(d):return 1+.02*gb*d
    while t<T:
        je=lambda:min(sd,21)/21 if t-sdt<8 else 0
        if ecl is None and G>=100:
            adv(.55);ecl={'t':t,'k':-1};G=0;sh=[t+7]*len(sh);log.append(('E',round(t,1)));continue
        amb=ecl is not None or hid
        wantB=(t-eng>5.5) or (imp and len(im)<weave)
        if not amb and (cdS<=t or cdB<=t) and not(wantB and imp and len(im)<weave):
            if cdS<=t:cdS=t+9/1.4
            else:cdB=t+9/1.4
            adv(.35);addsh();hid=True;gain(10);continue
        n=shades();dk=more(D0 if ecl is not None else D) if amb else 1
        if wantB:
            sp2=bs if amb else bs*.93;adv(1/sp2);j=je();h=(b0+(b1-b0)*j)
            hits=2*(1+(n*.5 if amb else 0)) if amb else 1.6
            dmg+=h*hits*dk;eng=t
            if imp:
                k=int(2*(1+n)) if amb else 1
                gain(min(k,50/bs))
                for _ in range(k):
                    if len(im)<impcap:im.append(h*.3*dk)
            if hid and ecl is None:D=0 if not amb else 0
            if hid:
                hid=False
            continue
        if ek and amb and len(im)<ek and dk>0:
            eks=bs*.75/.8*(1.0);adv(1/eks);j=je();h=(b0+(b1-b0)*j)*EKR
            en=t-eng<6
            k=int(ekn)
            if en:gain(min(k,50/eks))
            for _ in range(k):
                if len(im)<impcap:im.append(h*.6)
            if not hid:pass
            continue
        # shadow assault
        if amb:
            adv(1/sp);addsh();n=shades();j=je();s=s0+(s1-s0)*j;d=d0+(d1-d0)*j
            a=1+anc
            dmg+=(2*s*(2 if ancStrike else 1)+2*n*d*a)*dk;hits=2+2*n
            mana+=102
        else:
            adv(1/sp);n1+=1;j=je();s=s0+(s1-s0)*j;d=d0+(d1-d0)*j;hits=2 if n1%3 else 2
            if n1%3==0:addsh();n=shades();dmg+=2*s*(2 if ancStrike else 1)+2*n*d*(1+anc);hits=2+2*n
            else:dmg+=1.5*s
        ex=min(hits,len(im))
        for _ in range(ex):dmg+=im.pop(0)*rt;sd=min(21,sd+1);sdt=t
        if hid and ecl is None:D=0;hid=False
    return dmg/T,up/T*100,len([1 for x in log]),mana/T,log[:6]
if __name__=='__main__':
    R=[('Ziggy links, Dark Fortune',dict(sa='z',bon='pop',wk='op',ancStrike=False)),
     ('9sky links, Soul Collector',dict(sa='n',bon='pop',wk='op',DF=False)),
     ('Scorpius links + Dark Fortune',dict(sa='s',bon='pop',wk='op')),
     ('ConquestCapped links + Dark Fortune',dict(sa='c',bon='pop',wk='op')),
     ('mine: +impale on BoN, 9sky links',dict(sa='n',bon='imp',wk='op',imp=True)),
     ('mine: impale + heavy swing, Ornate x2',dict(sa='m',bon='imp',wk='ok',imp=True)),
     ('mine: impale + heft, Ornate x2',dict(sa='h',bon='imp',wk='ok',imp=True)),
     ('mine: impale + heavy swing, Kris x2',dict(sa='m',bon='imp',wk='sk',imp=True,D0=47)),
     ('mine: Kris x2, 6 shades',dict(sa='m',bon='imp',wk='sk',imp=True,D0=47,N=6)),
     ('mine: Ornate x2, 6 shades',dict(sa='m',bon='imp',wk='ok',imp=True,N=6)),
     ('mine: Kris x2, 6 shades, no impale',dict(sa='m',bon='pop',wk='sk',D0=47,N=6)),
     ('mine: Kris 6 shades, no Dark Fortune',dict(sa='m',bon='imp',wk='sk',imp=True,D0=47,N=6,DF=False))]
    for n,k in R:
        for a in(0,):
            r=sim(anc=a,**k);print(f'{n:44s} dps {r[0]/1e6:6.2f}M  eclipse {r[1]:4.0f}% casts {r[2]} mana/s {r[3]:.0f} {r[4][:4]}')
    print('weave')
    for w in(0,2,4,6,8,10,12,14,16):print(w,round(sim('m','imp','sk',imp=True,D0=47,N=6,weave=w)[0]/1e6,2))
