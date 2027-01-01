import sys
from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read()+open('/home/claude/pob2/wl.lua').read())
L.globals().WT=float(sys.argv[1]);L.globals().LIM=int(sys.argv[2])
L.execute('''
CM="+950 to maximum Energy Shield\\n+700 to maximum Life\\n+75% to all Elemental Resistances\\n+40 to Spirit"
wsetup("Spectre: Vaal Guard 20/0  1\\nBrutality II 1/0  1\\nFeeding Frenzy II 1/0  1\\nConcentrated Area 1/0  1\\nMultishot II 1/0  1\\nMuster 1/0  1",{cfg={conditionHitRecently=true,conditionEnemyShocked=false}})
build.configTab.input.customMods=CM build.configTab:BuildModList()
local g=build.skillsTab.socketGroupList[1].gemList[1] local id=wspec("Vaal Guard") g.skillMinion=id g.skillMinionCalcs=id g.skillMinionSkill=2 g.skillMinionSkillCalcs=2 table.insert(build.spectreList,id) zframe()
local o=zout() print(wmain(),mobj(o),"spirit",o.Spirit,o.SpiritReserved,"EHP",o.TotalEHP,"ES",o.EnergyShield,"mlife",o.Minion.Life,"mEHP",o.Minion.TotalEHP,"mana",o.Mana)
function tot(o) return mobj(o)*(o.Spirit or 1)/math.max(1,o.SpiritReserved or 1) end
local r0=zout() local M0,E0=r0.Minion.Life,r0.TotalEHP
function wobj(o) if not o.Minion then return 0 end return tot(o)*(math.max(1,o.TotalEHP or 1)/E0)^WT*(math.max(1,o.Minion.Life or 1)/M0)^0.35 end
ZBAN={["Gigantic Following"]=true,["Empowering Remains"]=true,["Mind Over Matter"]=true}
local p=zgreedy(LIM,wobj,9) o=zout()
print("RES",WT,"pts",zpts(),"army",tot(o),"per",mobj(o),"spirit",o.Spirit,o.SpiritReserved,"EHP",o.TotalEHP,"ES",o.EnergyShield,"mlife",o.Minion.Life,"mana",o.Mana) print(table.concat(p,", "))
local t={} for id,n in pairs(build.spec.allocNodes) do if n.type~="ClassStart" and n.type~="AscendClassStart" and not n.ascendancyName then t[#t+1]=id end end print("IDS",table.concat(t," "))
''')
