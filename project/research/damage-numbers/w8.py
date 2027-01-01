from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read()+open('/home/claude/pob2/wl.lua').read())
ids=[int(x) for x in open('/home/claude/pob2/a08.log').read().split('IDS')[1].split()]
L.globals().IDS=L.table_from(ids)
L.execute('''
IT={["Weapon 1"]="Rarity: RARE\\nSc\\nRattling Sceptre\\nQuality: 20\\n+4 to Level of all Minion Skills\\nAllies in your Presence deal 90% increased Damage\\n45% increased Spirit",
["Weapon 2"]="Rarity: UNIQUE\\nPrism Guardian\\nIntricate Crest Shield\\n175% increased Armour and Energy Shield\\n+50 to Spirit\\n+15% to all Elemental Resistances",
["Body Armour"]="Rarity: RARE\\nBd\\nVile Robe\\nQuality: 20\\n+80 to maximum Energy Shield\\n90% increased Energy Shield\\n+100 to maximum Life\\n+55 to Spirit\\n+35% to Fire Resistance\\n+30% to Cold Resistance",
["Helmet"]="Rarity: RARE\\nHl\\nMagus Tiara\\nQuality: 20\\n+60 to maximum Energy Shield\\n80% increased Energy Shield\\n+80 to maximum Life\\n+2 to Level of all Minion Skills\\n+35% to Lightning Resistance",
["Gloves"]="Rarity: RARE\\nGl\\nVaal Gloves\\nQuality: 20\\n+40 to maximum Energy Shield\\n80% increased Energy Shield\\n+90 to maximum Life\\n+35% to Fire Resistance\\n+30% to Lightning Resistance",
["Boots"]="Rarity: UNIQUE\\nBones of Ullr\\nLattice Sandals\\n10% increased Movement Speed\\n50% increased Energy Shield\\n+30 to maximum Life\\n+30 to maximum Mana\\n25% increased Reservation Efficiency of Skills which create Undead Minions",
["Amulet"]="Rarity: RARE\\nAm\\nSolar Amulet\\n+2 to Level of all Minion Skills\\n+60 to maximum Life\\n40% increased maximum Energy Shield\\n+30% to Cold Resistance",
["Ring 1"]="Rarity: RARE\\nRa\\nPrismatic Ring\\n+80 to maximum Life\\n+50 to maximum Energy Shield\\n+30% to Lightning Resistance\\n+30% to Cold Resistance",
["Ring 2"]="Rarity: RARE\\nRb\\nAmethyst Ring\\n+80 to maximum Life\\n+50 to maximum Energy Shield\\n+30% to Fire Resistance\\n+30% to Cold Resistance",
["Belt"]="Rarity: RARE\\nBl\\nLinen Belt\\n+110 to maximum Life\\n+30% to Fire Resistance\\n+30% to Lightning Resistance"}
ASC={"Vassal of K'Tash","Altered Flesh","Beidat's Will","Beidat's Hand"}
function wall(skill,sel,o) o=o or {} wsetup(skill,{items=IT,cfg={conditionHitRecently=true}}) 
 local g=build.skillsTab.socketGroupList[1].gemList[1] if skill:find("Vaal Guard") then local id=wspec("Vaal Guard") g.skillMinion=id g.skillMinionCalcs=id table.insert(build.spectreList,id) end g.skillMinionSkill=sel g.skillMinionSkillCalcs=sel
 for _=1,6 do for _,id in ipairs(o.ids or IDS) do local n=build.spec.nodes[id] if n and not n.alloc and n.path and #n.path<=2 then build.spec:AllocNode(n) end end end
 for i=1,(o.asc or 4) do for id,n in pairs(build.spec.nodes) do if n.dn==ASC[i] and n.ascendancyName=="Infernalist" and n.path then build.spec:AllocNode(n) break end end end zframe() end
function wline(t) local o=zout() print(("%-34s %-17s per %.0f cost %.0f spirit %.0f | life %d ES %d EHP %d res %d/%d/%d/%d mana %d | minion life %d crit %.0f"):format(t,wmain(),mobj(o),o.SpiritReserved or 0,o.Spirit or 0,o.Life,o.EnergyShield,o.TotalEHP,o.FireResist,o.ColdResist,o.LightningResist,o.ChaosResist,o.Mana,o.Minion.Life,o.Minion.CritChance or 0)) return mobj(o),o.SpiritReserved,o.Spirit end
''')
if __name__=='__main__':
  L.execute('''
for _,j in ipairs{{"Vaal Guard","Spectre: Vaal Guard 20/0  1\\nBrutality II 1/0  1\\nFeeding Frenzy II 1/0  1\\nConcentrated Area 1/0  1\\nMuster 1/0  1\\nBleed III 1/0  1",2},{"Vaal Guard multishot","Spectre: Vaal Guard 20/0  1\\nBrutality II 1/0  1\\nFeeding Frenzy II 1/0  1\\nMultishot II 1/0  1\\nMuster 1/0  1\\nBleed III 1/0  1",2},{"Plague Harvester","Spectre: Plague Harvester 20/0  1\\nRage III 1/0  1\\nHeavy Swing 1/0  1\\nBrutality II 1/0  1\\nFeeding Frenzy II 1/0  1\\nMuster 1/0  1",1},{"Storm Mage","Skeletal Storm Mage 20/0  1\\nCommandment 1/0  1\\nBidding II 1/0  1\\nElemental Penetration 1/0  1\\nFeeding Frenzy II 1/0  1\\nMuster 1/0  1",2},{"Storm Mage shock","Skeletal Storm Mage 20/0  1\\nShock 1/0  1\\nOveramplification 1/0  1\\nElemental Penetration 1/0  1\\nFeeding Frenzy II 1/0  1",1},{"Swarm","Ravenous Swarm 20/0  1\\nRage III 1/0  1\\nHeavy Swing 1/0  1\\nBrutality II 1/0  1\\nHeft 1/0  1\\nConcentrated Area 1/0  1",1},{"Cleric","Skeletal Cleric 20/0  1\\nMeat Shield II 1/0  1",1},{"Arsonist","Skeletal Arsonist 20/0  1\\nMultishot II 1/0  1\\nElemental Armament II 1/0  1\\nFeeding Frenzy II 1/0  1\\nMuster 1/0  1\\nFire Attunement 1/0  1",1}} do local ok,e=xpcall(function() wall(j[2],j[3]) wline(j[1]) end,debug.traceback) if not ok then print("ERR",j[1],e) end end
local n=0 for id,x in pairs(build.spec.allocNodes) do if x.ascendancyName then n=n+1 end end print("asc nodes",n,zpts())
''')
