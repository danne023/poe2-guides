import sys,re;sys.path.insert(0,'/home/claude/w')
import os;os.chdir('/home/claude/w')
from mktree import *
N,G=load('Shadow');S=44683
ids=[int(x) for x in re.search(r'ZIDS\tCLU\t([\d ]+)',open('/home/claude/pob2/s10.log').read())[1].split()]
ST=[["Nimble Hands"],["Mindful Awareness","Concussive Attack"],["Engineering Enigma","Specialty Sapper","Shimmering","Moment of Truth"],["Tenfold Attacks","Killer Instinct","Spectral Ward"],["Clever Construction","Explosives Expert","Prospero's Pact","Devastating Devices","Vivisection","Torturer's Thrill","Honed Blade","Shuriken","Lasting Anguish"],["Stylebender","Material Solidification","Chakra of Impact","First Principle of the Hollow"],["Assassinate","Blinding Strike","Immaterial"]]
g=[]
for k,l in enumerate(ST):
    for w in l:
        m=[i for i in ids if N[i]['n'].strip()==w and N[i]['t']!='Normal'];assert len(m)==1,(w,m);g.append([m,k])
print(len(ids),'left notables',[N[i]['n'] for i in ids if N[i]['t']!='Normal' and i not in [x[0][0] for x in g]])
open('/home/claude/s/T.json','w').write(build('Shadow',S,{'b':(g,ids),'s':(g,ids)}))
