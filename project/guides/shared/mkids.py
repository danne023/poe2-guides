"""codes the game uses for passives, skills and supports -> one small table per guide"""
import json,re
import os;ROOT=os.environ['PROJECT']+'/'
T=json.load(open(ROOT+'guides/data/game-tree.json'))['nodes'];SK={v['skill']:v for v in T.values()}
G=json.load(open(ROOT+'guides/data/gemid.json'))
TF={c:ROOT+f'guides/{c}/skill-tree.json' for c in('duelist','shadow','dagger','witch')}
INFO={
'shadow':dict(asc='Shadow2',file='Trap Infiltrator Shadow',attr='Choose Dexterity or Intelligence, whichever is lower',
  picks=[['Expert Planning',22,[36668,58418]],['Lord.s Labyrinth',31,[56451,38263]],['Maligaro',70,[4991,29322]],['Stolen Sight',85,[1894,27091]]],
  hand=[['Weapon2',1,100,'A dagger. Shroud only works with it']]),
'dagger':dict(asc='Shadow1',file='Nightfall Assassin Shadow',attr='Choose Dexterity or Intelligence, whichever is lower',
  picks=[['First Blood',22,[10414,19530]],['Dark Fortune',31,[30998,63282]],['Reaper',70,[49159,12799]],['Prospero',85,[43404,1053]]],two=1),
'witch':dict(asc='Witch1',file='Minion Army Witch',attr='Choose Intelligence. Take Strength once or twice for red support gems',
  picks=[['Vassal',22,[23880,13174]],['Altered Flesh',31,[7793,18348]],['Beidat.s Will',70,[8854,46644]],['Beidat.s Hand',80,[46016,24039]]],
  hand=[['Offhand1',1,64,'A shield with energy shield and resistances']]),
'duelist':dict(asc='Duelist1',file='Explosive bleed Duelist',attr='Choose Strength. Take Dexterity only if a gem or sword needs it',
  picks=[['Blood of the Arena',22,[45394,[30726,'Choose Pit Fighter. It gives Blood of the Arena']]],['Manifold Master',31,[34463,[50042,'Three weapon sets']]],['Abundance',70,[1276,[57008,'Choose Abundance']]],['Vaal Artefacts',85,[27144,34566,[1718,'Choose this one']]],['Karui Artefacts',85,[27144,34566,[49874,'Choose this one']]]])}
def ids(c,page):
    t=json.load(open(TF[c]));p=[SK[n[4]]['stringId'] if n[4] in SK else '' for n in t['n']];assert all(p[1:]),c
    names={n for n in G if n in page or n.replace("'",'\\u2019') in page or n.replace("'",'\u2019') in page}
    gid={}
    for n in sorted(names):
        L=[x for x in G[n] if x[1]]
        # several versions of one skill: the plain one has the shortest code
        L.sort(key=lambda x:(len(x[1]),x[1]));gid[n]=L[0][1].replace('Metadata/Items/Gem/','~').replace('Metadata/Items/Gems/','=') if L else None
    gid={k:v for k,v in gid.items() if v}
    for n in('Vaal Guard','Plague Harvester'):gid[n]='=SkillGemSummonSpectre'
    d={k:v for k,v in INFO[c].items() if k!='picks'}
    d['picks']=[[r,l,[[SK[x if isinstance(x,int) else x[0]]['stringId'],SK[x if isinstance(x,int) else x[0]]['name'] if isinstance(x,int) else x[1]] for x in P]] for r,l,P in INFO[c]['picks']]
    d['c']=c;d['p']='|'.join(p);d['g']=gid;return json.dumps(d,ensure_ascii=False,separators=(',',':'))
if __name__=='__main__':
    for c in INFO:
        s=ids(c,open(ROOT+f'build/guides/{c}.html').read());print(c,len(s)//1024,'KB',{k:v for k,v in json.loads(s)['g'].items() if k in('Parry','Shroud','Eclipse','Detonate','Skeletal Warrior')})
