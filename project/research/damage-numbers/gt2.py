from pob import L
import re,json
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''newBuild() OUT={} for id,g in pairs(data.gems) do local ge=g.grantedEffect if ge.support and g.Tier and g.Tier>0 and not (g.tags and g.tags.lineage) then OUT[#OUT+1]=g.name.."\\t"..g.Tier end end''')
T=dict((x.split('\t')[0],int(x.split('\t')[1])) for x in L.globals().OUT.values())
used=set()
for f in('duelist-path','shadow-path','witch-path'):
    s=open(f'/home/claude/{f}/index.html').read().replace('\u2019',"'").replace('\\u2019',"'")
    for m in re.finditer(r"'([A-Z][A-Za-z' ]+?)\|(?:STR|DEX|INT)'",s): used.add(m[1])
miss=[u for u in used if u not in T];print('not plain:',miss)
out={}
for u in sorted(used):
    b=re.sub(r' (I|II|III|IV|V)$','',u)
    for n,t in T.items():
        if n==u or (b!=u and re.sub(r' (I|II|III|IV|V)$','',n)==b): out[n]=t
print(len(out),json.dumps(out,separators=(',',':')))
json.dump(out,open('/home/claude/w/gt.json','w'),separators=(',',':'))
