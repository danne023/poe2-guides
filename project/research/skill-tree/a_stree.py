import sys,re;sys.path.insert(0,'/home/claude/w')
import os;os.chdir('/home/claude/w')
from mktree import *
N,G=load('Shadow');S=44683
ids=[25809,32671]+[int(x) for x in re.search(r'IDS\t([\d ]+)',open('/home/claude/pob2/d8.log').read())[1].split()]
ST=[["Nimble Hands"],["From the Shadows","Mindful Awareness","Weak Points"],["Concussive Attack","Distracted Target","Conservative Casting"],["Pocket Sand","Chakra of Thought","Tenfold Attacks"],["A Debt to Darkness","Dissimulation","Stylebender","Deceptive Coin","Material Solidification"],["Honed Blade","Spectral Ward","Silent Steps","Disorientation"],["First Principle of the Hollow","Assassinate","Staggering Palm","Shatter Palm","Blinding Strike","Agile Succession","Shimmering","First Teachings of the Keeper","Oath of the Brotherhood"]]
g=[]
for k,l in enumerate(ST):
    for w in l:
        m=[i for i in ids if N[i]['n'].strip()==w and N[i]['t']!='Normal'];assert len(m)==1,(w,m);g.append([m,k])
at=next(i for i,x in enumerate(g) if N[x[0][0]]['n'].strip()=='Honed Blade');g.insert(at,[[32671],5])
at=next(i for i,x in enumerate(g) if N[x[0][0]]['n'].strip()=='Silent Steps');g.insert(at+1,[[25809],5])
open('/home/claude/a/T.json','w').write(build('Shadow',S,{'b':(g,ids),'s':(g,ids)}))
