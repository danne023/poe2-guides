import json,re,sys
def load(c):
    N={}
    for l in open(f'/home/claude/w/nodes_{c}.tsv').read().split('\n'):
        i,n,t,x,y,k,s=l.split('\t');N[int(i)]=dict(n=n,t=t,x=int(float(x)),y=int(float(y)),k=[int(a) for a in k.split(',') if a],s=s)
    G={i:set() for i in N}
    for i,n in N.items():
        for k in n['k']:
            if k in N:G[i].add(k);G[k].add(i)
    return N,G
def build(cls,S,routes,pad=1000):
    """routes: {key:(goals [[ids],step], route ids)}"""
    N,G=load(cls)
    allr={i for g,r in routes.values() for i in r}|{S}
    xs=[N[i]['x'] for i in allr];ys=[N[i]['y'] for i in allr];b=(min(xs)-pad,max(xs)+pad,min(ys)-pad,max(ys)+pad)
    # everything reachable from the start inside the box, never through another class start or odd nodes
    ok={i for i,n in N.items() if n['t'] in('Normal','Notable','Keystone','Socket') and b[0]<=n['x']<=b[1] and b[2]<=n['y']<=b[3]}|{S}
    seen={S};q=[S]
    for v in q:
        for u in G[v]:
            if u in ok and u not in seen:seen.add(u);q.append(u)
    miss=allr-seen;assert not miss,miss
    ids=[S]+sorted(seen-{S});ix={v:k for k,v in enumerate(ids)}
    st=[];si={};nodes=[]
    for i in ids:
        n=N[i];key=(n['n'] if i!=S else 'Start',n['s'])
        if key not in si:si[key]=len(st);st.append(list(key))
        nodes.append([n['x'],n['y'],{'Notable':1,'Keystone':2,'Socket':3}.get(n['t'],0),si[key],i])
    e=[[ix[a],ix[c]] for a in ids for c in G[a] if c in ix and ix[a]<ix[c]]
    g={k:[[[ix[i] for i in x],s] for x,s in gl] for k,(gl,r) in routes.items()}
    r={k:sorted(ix[i] for i in rr if i!=S) for k,(gl,rr) in routes.items()}
    print(cls,'nodes',len(nodes),'edges',len(e),'strings',len(st))
    return json.dumps(dict(n=nodes,e=e,s=st,g=g,r=r),separators=(',',':'),ensure_ascii=False)
