exec(open('/home/claude/pob2/pob.py').read())
for f in('lib','sl','dl'):L.execute(open(f'/home/claude/pob2/{f}.lua').read())
L.execute(r'''
function dash(b) local g=build.skillsTab.socketGroupList[1] g.mainActiveSkill=b and 2 or 1 g.mainActiveSkillCalcs=b and 2 or 1 zframe() end
NACC=GLO GLO=GLO:gsub("%+90 to maximum Life","+90 to maximum Life\n+400 to Accuracy Rating") RI2=RI2:gsub("%+60 to maximum Life","+60 to maximum Life\n+350 to Accuracy Rating")
dset(OK,PP,{skills={"Shadow Assault 20/20  1","Jagged Edge 20/0  1"},cfg={jaggedEdgeShards=21,customMods="80% more Damage\nLucky"}}) dash(true)
local grp=build.skillsTab.socketGroupList[1]
print("hit",zout().HitChance,zout().AccuracyHitChance)
local byn={} for id,g in pairs(data.gems) do byn[g.name]=byn[g.name] or {id,g} end
local C={"Close Combat II","Concentrated Area","Brutality II","Pure Brutality","Heavy Swing","Heft","Rapid Attacks II","Heightened Accuracy II","Chaos Attunement"}
local function put(l) for i=#grp.gemList,2,-1 do table.remove(grp.gemList,i) end for i,n in ipairs(l) do local x=byn[n] grp.gemList[i+1]={nameSpec=n,skillId=x[2].grantedEffect.id,gemId=x[1],level=1,quality=0,enabled=true,enableGlobal1=true,enableGlobal2=true,count=1,statSet={},statSetCalcs={},new=true} end build.skillsTab:ProcessSocketGroup(grp) zframe() local o=zout() return o.AverageDamage*o.Speed end
local b=put({}) local r={}
for i=1,#C do for j=i+1,#C do for k=j+1,#C do for l=k+1,#C do local s={C[i],C[j],C[k],C[l]} r[#r+1]={put(s)/b,table.concat(s,", ")} end end end end
table.sort(r,function(a,b) return a[1]>b[1] end) for i=1,12 do print("R",string.format("%.2f",r[i][1]),r[i][2]) end
for _,s in ipairs{{"Rapid Attacks II","Close Combat II","Brutality II","Heavy Swing"},{"Rapid Attacks II","Close Combat II","Concentrated Area","Brutality II"},{"Rapid Attacks II","Concentrated Area","Close Combat II","Heft"},{"Concentrated Area","Rapid Attacks II","Close Combat II"}} do print("POP",string.format("%.2f",put(s)/b),table.concat(s,", ")) end
local o=zout() for k,v in pairs(o.MainHand or {}) do if type(v)=="number" and (k:find("Min") or k:find("Max")) and k:find("Phys") then print("MH",k,v) end end
''')
