import random
random.seed(7)
def sim(M,perp=0,hei=0,prof=.3,extra=0,thr=None,n=60000,te=.85):
    best=(0,)
    for th in ([thr] if thr else range(1,M+1)):
        c=0;d=t=0;eng=0;S=0
        for _ in range(n):
            while c<th:
                g=3+(random.random()<prof);g+=sum(random.random()<extra for _ in range(g)) if extra else 0
                c=min(M,c+g);t+=te;eng+=1
            eff=sum(2 if random.random()<hei else 1 for _ in range(c))   # doubling rolled per charge
            k=3*eff;d+=k*(1+.05*(k-1)/2);t+=1+k/5.8;S+=k
            c=sum(random.random()<perp for _ in range(c))
        if d/t>best[0]:best=(d/t,th,eng/n,S/n)
    return best
b=sim(3)[0]
for M in(3,4,5,6,7):
    print(M,*(f"{l}: {sim(M,p,h)[0]/b:.2f} (engage {sim(M,p,h)[2]:.2f}, wait for {sim(M,p,h)[1]})" for l,p,h in(('plain',0,0),('heightened',0,.25),('perpetual',.25,0),('both',.25,.25))),sep=' | ')
