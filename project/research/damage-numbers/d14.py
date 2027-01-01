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

RYS="Rarity: UNIQUE\nRyslatha's Coil\nOrnate Belt\nImplicits: 0\n+90 to maximum Life\n35% more maximum Physical Attack Damage\n30% less minimum Physical Attack Damage"
SOR="Rarity: UNIQUE\nSorrowshroud\nAscetic Garb\nQuality: 20\nImplicits: 0\n210% increased Evasion and Energy Shield\n+25 to Dexterity\n40% increased Critical Hit chance with Ambushing Skills"
local K2=SK:gsub("SK","K2",1)
SUP={"Ancestral Crescendo","Close Combat II","Concentrated Area","Brutality II","Heavy Swing"}
function B(o) o=o or {} dset(SK,K2,{items=o.items,skills={"Shadow Assault 20/20  1\n"..table.concat(SUP," 1/0  1\n").." 1/0  1","Jagged Edge 20/0  1","Grim Bargain 20/0  1"},cfg={jaggedEdgeShards=21,customMods="70% increased Damage\n40% increased Critical Damage Bonus\n100% more Damage"..(o.mods and "\n"..o.mods or ""),conditionEnemyBlinded=true,conditionHitRecently=true,conditionCritRecently=true}})
 if not o.notree then local todo={} for w in IDSTR:gmatch("%d+") do todo[#todo+1]=tonumber(w) end local ch=true while ch do ch=false for _,i in ipairs(todo) do local n=build.spec.nodes[i] if n and not n.alloc and n.path and #n.path==1 then build.spec:AllocNode(n) ch=true end end end end
 local g=build.skillsTab.socketGroupList[1] g.mainActiveSkill=2 g.mainActiveSkillCalcs=2 zframe() return zout() end
local function D(o) return o.AverageDamage*o.Speed end
local o=B() local b,e=D(o),o.TotalEHP
local function P(t,o) print("R",t,string.format("dmg %+5.1f%%  ehp %+5.1f%%",(D(o)/b-1)*100,(o.TotalEHP/e-1)*100),"life",o.Life,"es",o.EnergyShield,"ev",o.Evasion,"physmax",math.floor(o.PhysicalMaximumHitTaken or 0),"fire",math.floor(o.FireMaximumHitTaken or 0),"chaos",math.floor(o.ChaosMaximumHitTaken or 0),o.FireResist,o.ColdResist,o.LightningResist,o.ChaosResist) end
P("base",o)
local J="11% increased Damage with Daggers\n6% increased Attack Speed with Daggers\n15% increased Critical Damage Bonus\n15% increased maximum Energy Shield"
P("2 jewels",B{mods=J.."\n"..J})
P("2 jewels+yourface",B{mods=J.."\n"..J.."\n40% increased Melee Damage"})
P("2 jewels+yourface+coil",B{items={Belt=RYS},mods=J.."\n"..J.."\n40% increased Melee Damage"})
P("cheap jewel",B{mods="9% increased Damage with Daggers\n12% increased Critical Damage Bonus"})
''')
