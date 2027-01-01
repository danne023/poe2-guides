from pob import L
s=open('/home/claude/pob2/s6.py').read()
a=s.index("L.execute('''")
L.execute(open('/home/claude/pob2/lib.lua').read());L.execute(open('/home/claude/pob2/sl.lua').read())
import re
ids=dict(re.findall(r'ZIDS\t(\w+)\t([\d ]+)',open('/home/claude/pob2/s6.log').read()))
L.execute('''
HV="Rarity: RARE\\nTr\\nHeavy Trap\\nQuality: 20\\nImplicits: 3\\nGrants Skill: Shrapnel Trap\\nTrap Rearm time is 4 seconds\\nTraps have 100% Surpassing Chance to Rearm\\n150% increased Physical Damage\\nAdds 25 to 42 Physical Damage\\n+4 to Level of all Trap Skills\\n20% increased Cooldown Recovery Rate"
SIT["Weapon 1"]=HV
function chk(t,skill,id,sets,fr,sup,ids,asc,boss)
 CF.conditionEnemyFrozen=fr CF.enemyIsBoss=boss ssetup{asc="Infiltrator",items=SIT,skills={skill.." 20/0  1\\n"..table.concat(sup,"\\n")},cfg=CF,ascn=asc}
 local n=0 for r=1,40 do for x in ids:gmatch("%d+") do local nd=build.spec.nodes[tonumber(x)] if nd and not nd.alloc and nd.path and #nd.path==1 then build.spec:AllocNode(nd) end end end zframe()
 for _,s in ipairs(sets) do zstat(id,s) sline(t.." set"..s.." pts"..zpts()) end end
IC={"Elemental Penetration 1/0  1","Concentrated Area 1/0  1","Cold Attunement 1/0  1","Elemental Armament II 1/0  1","Elemental Focus 1/0  1"}
CL={"Brutality II 1/0  1","Concentrated Area 1/0  1","Heft 1/0  1","Rearm II 1/0  1","Efficiency II 1/0  1"}
FR={"Freeze 1/0  1","Ice Bite II 1/0  1","Elemental Armament II 1/0  1","Cold Attunement 1/0  1","Rapid Attacks II 1/0  1"}
''')
L.globals().I1=ids['ICE'];L.globals().I2=ids['CLU']
L.execute('''local X={"Expert Planning","Target: The Lord's Labyrinth","Leave No Trace","Stolen Sight"} local Y={"Expert Planning","Target: The Lord's Labyrinth","Target: Maligaro's Workshop","Stolen Sight"}
for _,b in ipairs{"Pinnacle","Boss"} do chk("ICE blast "..b,"Concussive Trap","ConcussiveTrapPlayer",{2},true,IC,I1,X,b) chk("ICE freeze "..b,"Freezing Trap","FreezingTrapPlayer",{1,2},false,FR,I1,X,b)
chk("CLU "..b,"Cluster Trap","ClusterTrapPlayer",{1,2},false,CL,I2,Y,b) end''')
