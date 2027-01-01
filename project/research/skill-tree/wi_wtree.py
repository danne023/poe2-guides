import sys,re,json,os;sys.path.insert(0,'/home/claude/w');os.chdir('/home/claude/w')
from mktree import *
N,G=load('Witch');S=54447
ids=[28544,53675,59498,54814]+[int(x) for x in open('/home/claude/pob2/a08.log').read().split('IDS')[1].split()]
g=[]
for k,l in enumerate(json.load(open('route.json'))['L']):
    for x in l:
        m=[i for i in ids if N[i]['n'].strip()==x[0] and N[i]['t']!='Normal'];assert len(m)==1,(x,m);g.append([m,k])
at=next(i for i,x in enumerate(g) if x[1]==5);g.insert(at,[[28544],5]);at=next(i for i,x in enumerate(g) if x[1]==6);g.insert(at,[[54814],6])
print(len(ids),'uncovered',[N[i]['n'] for i in ids if N[i]['t']!='Normal' and i not in [a[0][0] for a in g]])
open('/home/claude/wi/T.json','w').write(build('Witch',S,{'b':(g,ids),'e':(g,ids),'s':(g,ids)}))
