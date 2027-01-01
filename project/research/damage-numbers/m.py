import sys,json
from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
d=json.load(open('/home/claude/tree/ids.json'))
first=[i for i,s in zip(d['ids'][1:],d['sg'][1:]) if s<=4]
L.globals().IDS=L.table_from(d['ids'][1:]);L.globals().FIRST=L.table_from(first)
L.execute('''
GEAR={["Amulet"]="Rarity: RARE\\nAm\\nGold Amulet\\n+3 to Level of all Melee Skills\\n+90 to maximum Life\\n+30 to Strength\\n+25% to all Elemental Resistances",
["Body Armour"]="Rarity: RARE\\nBd\\nAbyssal Cuirass\\nQuality: 20\\n+150 to Armour\\n100% increased Armour\\n+140 to maximum Life\\n+30% of Armour also applies to Elemental Damage\\n+35% to Fire Resistance\\n+30% to Cold Resistance",
["Helmet"]="Rarity: RARE\\nHl\\nImperial Greathelm\\nQuality: 20\\n+80 to Armour\\n90% increased Armour\\n+110 to maximum Life\\n+15% of Armour also applies to Elemental Damage\\n+35% to Lightning Resistance\\n+30% to Cold Resistance",
["Gloves"]="Rarity: RARE\\nGl\\nMassive Mitts\\nQuality: 20\\n90% increased Armour\\n+100 to maximum Life\\nAdds 10 to 16 Physical Damage to Attacks\\n+35% to Fire Resistance\\n12% increased Attack Speed",
["Belt"]="Rarity: RARE\\nBl\\nHeavy Belt\\n+130 to maximum Life\\n+30 to Strength\\n+35% to Lightning Resistance\\n+30% to Fire Resistance",
["Ring 1"]="Rarity: RARE\\nRa\\nPrismatic Ring\\nAdds 9 to 15 Physical Damage to Attacks\\n+80 to maximum Life\\n+30% to Lightning Resistance\\n+30% to Cold Resistance",
["Ring 2"]="Rarity: RARE\\nRb\\nAmethyst Ring\\nAdds 9 to 15 Physical Damage to Attacks\\n+80 to maximum Life\\n+30% to Fire Resistance\\n+30% to Cold Resistance"}
RBOOT="Rarity: RARE\\nBt\\nTasalian Greaves\\nQuality: 20\\n80% increased Armour\\n+110 to maximum Life\\n30% increased Movement Speed\\n+30% to Lightning Resistance\\n+20% to Chaos Resistance"
DBOOT="Rarity: UNIQUE\\nDarkray Vectors\\nBraced Sabatons\\nQuality: 20\\n75% increased Armour and Evasion\\n+25% to Lightning Resistance\\n5% increased Movement Speed per Frenzy Charge\\n+1 to Maximum Frenzy Charges"
function zcycle(E) return function(o) local bh=(o.AverageBurstHits or 0) if bh==0 or (o.TotalDPS or 0)<=0 then return 0 end
 local n=bh/2 local Te=o.AverageBurstDamage/o.TotalDPS local AS=(1+n/5.8)/Te return o.AverageBurstDamage/(Te+E*0.85/AS) end end
SUPS={"Brutality II","Heavy Swing","Close Combat II","Heightened Charges","Vampirism"}
function zfull(sw,boots) local it={} for k,v in pairs(GEAR) do it[k]=v end it["Boots"]=boots it["Weapon 1"]=sw
 zsetup{asc="Master at Arms",items=it,skills={"Eviscerate 20/0  1\\nBrutality II 1/0  1\\nHeavy Swing 1/0  1\\nClose Combat II 1/0  1\\nHeightened Charges 1/0  1\\nHeft 1/0  1"},cfg={enemyIsBoss="Boss",useFrenzyCharges=true,conditionLeeching=true,conditionLeechingLife=true}} end
function zids(t) for _=1,4 do for _,id in ipairs(t) do local n=build.spec.nodes[id] if n and not n.alloc and n.path and #n.path<=2 then build.spec:AllocNode(n) end end end zframe() local m=0 for _,id in ipairs(t) do if not build.spec.nodes[id].alloc then m=m+1 end end return m end
function zoff(sw) zitem(sw) build.itemsTab:PopulateSlots() build.itemsTab.slots["Weapon 2"]:SetSelItemId(build.itemsTab.itemOrderList[#build.itemsTab.itemOrderList]) zframe() end
function zrep(tag,E) local o=zout() print(("%-44s pts %d | DPS %.0f | life %d armour %d res %d/%d/%d/%d EHP %d | str %d dex %d frenzy %d crit %.0f hit%% %.0f"):format(tag,zpts(),zcycle(E)(o),o.Life,o.Armour,o.FireResist,o.ColdResist,o.LightningResist,o.ChaosResist,o.TotalEHP or 0,o.Str,o.Dex,o.FrenzyCharges,o.CritChance,o.AccuracyHitChance or 0)) end
''')
