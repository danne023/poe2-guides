exec(open('/home/claude/pob2/pob.py').read())
import re,json
for f in('lib','sl','dl'):L.execute(open(f'/home/claude/pob2/{f}.lua').read())
IDS=re.search(r'IDS\t([\d ]+)',open('/home/claude/pob2/d8.log').read())[1]
L.execute('IDSTR="'+IDS+'"')
L.execute(r'''
GLO=GLO:gsub("%+90 to maximum Life","+90 to maximum Life\n+400 to Accuracy Rating") RI2=RI2:gsub("%+60 to maximum Life","+60 to maximum Life\n+350 to Accuracy Rating")
LK="\nAttack Damage is Lucky if you've Blocked in the past 10 seconds"
OUT={}
function T(tag,skill,sup,d1,d2,je,lucky,part,crit)
 dset(d1,d2,{skills={skill.." 20/20  1\n"..table.concat(sup," 1/0  1\n").." 1/0  1","Jagged Edge 20/0  1","Ghost Dance 20/0  1"},cfg={jaggedEdgeShards=je,customMods="70% increased Damage\n40% increased Critical Damage Bonus\n100% more Damage"..(lucky and LK or ""),conditionBlockedRecently=lucky,conditionEnemyBlinded=true,conditionHitRecently=true,conditionCritRecently=true}})
 local todo={} for w in IDSTR:gmatch("%d+") do todo[#todo+1]=tonumber(w) end local ch=true while ch do ch=false for _,i in ipairs(todo) do local n=build.spec.nodes[i] if n and not n.alloc and n.path and #n.path==1 then build.spec:AllocNode(n) ch=true end end end zframe()
 local g=build.skillsTab.socketGroupList[1] g.mainActiveSkill=part or 1 g.mainActiveSkillCalcs=part or 1 zframe() if skill=="Blade of Night" then zstat("BladeOfNightPlayer",2) end
 local o=zout() print("K",tag,o.AverageDamage,o.Speed,o.CritChance,zpts(),o.Mana,o.ManaCost) end
local O2=OK:gsub("OK","O2",1) local K2=SK:gsub("SK","K2",1) local H2=HD:gsub("HD","H2",1) P2=PP
local L1={z={"Rapid Attacks II","Close Combat II","Brutality II","Heavy Swing"},n={"Ancestral Crescendo","Rapid Attacks II","Close Combat II","Concentrated Area","Brutality II"},s={"Ancestral Crescendo","Rapid Attacks II","Concentrated Area","Close Combat II","Heft"},c={"Ancestral Crescendo","Concentrated Area","Rapid Attacks II","Close Combat II"},m={"Ancestral Crescendo","Close Combat II","Concentrated Area","Brutality II","Heavy Swing"},h={"Ancestral Crescendo","Close Combat II","Concentrated Area","Brutality II","Heft"}}
local W={ok={OK,O2,true},sk={SK,K2,false},op={OK,PP,true},hd={HD,H2,false}}
RYS="Rarity: UNIQUE\nRyslatha's Coil\nOrnate Belt\nImplicits: 0\n+90 to maximum Life\n35% more maximum Physical Attack Damage\n30% less minimum Physical Attack Damage" BEL0=BEL
for _,b in ipairs{"fine","coil"} do BEL=b=="coil" and RYS or BEL0 for _,x in ipairs{{"m","ok"},{"m","sk"},{"h","ok"},{"h","sk"}} do for _,je in ipairs{0,21} do local w=W[x[2]] T(x[1]..b.."/"..x[2].."/strike/"..je,"Shadow Assault",L1[x[1]],w[1],w[2],je,w[3],1) T(x[1]..b.."/"..x[2].."/dash/"..je,"Shadow Assault",L1[x[1]],w[1],w[2],je,w[3],2) end end
 for _,wn in ipairs{"sk","ok"} do local w=W[wn] for _,je in ipairs{0,21} do T("imp"..b.."/"..wn.."/bon/"..je,"Blade of Night",{"Impale","Brutality II","Close Combat II","Rapid Attacks II","Heavy Swing"},w[1],w[2],je,w[3]) end end end
''')
