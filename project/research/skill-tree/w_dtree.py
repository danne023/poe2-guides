import json,re
from mktree import *
N,G=load('Duelist');S=50986
s=open('/home/claude/v4/last7.html').read()
near=lambda x,y:min((i for i in N if N[i]['t']!='Socket'),key=lambda i:(N[i]['x']-x)**2+(N[i]['y']-y)**2)
def rd(P,L,split):
    ids=[near(p[0],p[1]) for p in P];out=[]
    if split:L=[L[0][:2],L[0][2:]]+L[1:]
    for st,ls in enumerate(L):
        for n,c,t,hi in ls: out.append([ids[hi-2:hi+1] if n=='Rage on Hit' else [ids[hi]],st])
    return out,ids[1:]
P=json.loads(re.search(r'let P=(\[\[.*?\]\]),E=',s)[1]);L=json.loads(re.search(r',L=(\[\[\[.*?\]\]\]),BG=',s)[1])
ev=json.loads(re.search(r'const EVD=(\{.*?\}),BLD=',s)[1]);bl=json.loads(re.search(r',BLD=(\{.*?\});',s)[1])
open('T_Duelist.json','w').write(build('Duelist',S,{'b':rd(P,L,1),'e':rd(ev['P'],ev['L'],0),'s':rd(bl['P'],bl['L'],0)}))
