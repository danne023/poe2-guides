import random
def sim(enc,cdr,secs=40,atk=.565,crit=.95,eternal=0,clu_max=3,shr_max=6,mk_max=2,seed=1,fid=True):
    R=random.Random(seed);t=0
    cd={'C':8/cdr,'S':3/cdr,'M':6/cdr,'H':9/cdr};mx={'C':clu_max,'S':shr_max,'M':mk_max,'H':2}
    u=dict(mx);pr={k:0 for k in cd};st=False;marked=0;cl=0;sh=0;amb=0;ent=0;placed=[]
    def adv(d):
        nonlocal t
        t+=d
        if st:return            # cooldowns pause in Stealth
        for k in cd:
            if u[k]<mx[k]:
                pr[k]+=d
                while pr[k]>=cd[k] and u[k]<mx[k]:pr[k]-=cd[k];u[k]+=1
                if u[k]==mx[k]:pr[k]=0
    def enter():
        nonlocal st,ent
        st=True;ent+=1
        for k in('C','S'):u[k]=min(mx[k],u[k]+1)
    def hit():
        nonlocal marked
        if enc and marked and R.random()<crit:
            marked-=1;enter();return True
    while t<secs:
        if st:
            if enc and not marked and u['M']:u['M']-=1;marked=1+eternal;adv(.5);continue
            n=0;c=0
            while u['C'] and n<5:u['C']-=1;adv(atk);cl+=1;c+=1;n+=1
            while u['S'] and n<5 and c<1 or (u['S'] and n<3):u['S']-=1;adv(atk);sh+=1;n+=1
            adv(.5);st=False;amb+=n;hit();adv(.3);continue
        if enc and not marked and u['M']:u['M']-=1;marked=1+eternal;adv(.5);continue
        if u['C'] and enc and marked:u['C']-=1;adv(atk);cl+=1;adv(.2);hit();continue
        if u['H'] and u['C']<mx['C']:u['H']-=1;adv(.7);enter();continue
        if u['C']:u['C']-=1;adv(atk);cl+=1;hit();continue
        if u['S']:u['S']-=1;adv(atk);sh+=1;hit();continue
        adv(.1)
    return cl,sh,ent
for cdr in(1.3,1.6,1.9):
    for enc,et,cr in((0,0,0),(1,0,.95),(1,0,.7),(1,1,.95)):
        r=[sim(enc,cdr,crit=cr,eternal=et,seed=s) for s in range(60)]
        print('cdr',cdr,'encore' if enc else 'proven',f'eternal{et} crit{cr}','cluster %.1f shrapnel %.1f stealth %.1f in 40s'%tuple(sum(x[i] for x in r)/60 for i in range(3)))
