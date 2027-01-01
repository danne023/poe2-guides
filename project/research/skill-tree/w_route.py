import json,re,itertools
N={}
for l in open('nodes.json').read().split('\n'):
    i,n,t,x,y,k,s=l.split('\t');N[int(i)]=dict(n=n,t=t,x=int(float(x)),y=int(float(y)),k=[int(a) for a in k.split(',') if a],s=s)
G={i:set() for i in N}
for i,n in N.items():
    for k in n['k']:
        if k in N:G[i].add(k);G[k].add(i)
S=54447
t=open('/home/claude/pob2/a08.log').read();ex={int(x) for x in t.split('IDS')[1].split()}
names=re.findall(r"([A-Z][^(,]+)\(\d+\)",[l for l in t.split('\n') if 'Emboldening Lead(' in l][0])
print(len(ex),names)
pts=lambda v:v-1+(0 if v<10 else 2 if v<12 else 4 if v<18 else 8 if v<31 else 12 if v<45 else 16 if v<53 else 20 if v<59 else 24)
LV=[1,10,22,31,41,66,80];cap=[pts(v) for v in LV[1:]]+[108];print(cap)
have={S};st=[[] for _ in LV];k=0;tot=0
ban={v['k'][0] for v in N.values() if 0}
def leg(goal):
    q=[goal];P={goal:None}
    while q:
        v=q.pop(0)
        if v in have:break
        for u in G[v]:
            if u in ex|{S} and u not in P:P[u]=v;q.append(u)
    else:return None
    L=[];u=P[v]
    while u is not None:L.append(u);u=P[u]
    return L
for w in names:
    g=[i for i in ex if N[i]['n']==w and N[i]['t']!='Normal']
    if not g:print('?',w);continue
    if g[0] in have:continue
    l=leg(g[0])
    while tot+len(l)>cap[k]:k+=1
    st[k].append((w,l));have|=set(l);tot+=len(l)
left=ex-have;print('left',[(N[i]['n'],N[i]['s']) for i in left],tot)
ids=[S];sg=[-1];L=[];why=set()
for k,s in enumerate(st):
    LL=[]
    for w,l in s:
        ids+=l;sg+=[k]*len(l);nn=[N[x]['n'] for x in l[:-1]]
        LL.append([w,len(l),', '.join(f"{len(list(g))} {a}" for a,g in itertools.groupby(nn)),len(ids)-1]);why.add((w,N[l[-1]]['s']))
    L.append(LL);print(k,LV[k],sum(len(l) for _,l in s),[(w,len(l)) for w,l in s])
assert len(set(ids))==len(ids);ix={v:k for k,v in enumerate(ids)}
P=[[N[i]['x'],N[i]['y'],s] for i,s in zip(ids,sg)]
xs=[p[0] for p in P];ys=[p[1] for p in P];b=(min(xs)-500,max(xs)+500,min(ys)-400,max(ys)+400);print(b)
BG=[[n['x'],n['y'],int(n['t']!='Normal')] for i,n in N.items() if i not in ix and n['t'] in('Normal','Notable','Keystone') and G[i] and b[0]<n['x']<b[1] and b[2]<n['y']<b[3]]
print('bg',len(BG))
json.dump(dict(P=P,E=[[ix[a],ix[c]] for a in ids for c in G[a] if c in ix and ix[a]<ix[c]],L=L,BG=BG),open('route.json','w'),separators=(',',':'))
for w in why:print(w)
