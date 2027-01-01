function ssetup(o)
 newBuild() zframe() local spec=build.spec local cid for id,c in pairs(spec.tree.classes) do if c.name=="Shadow" then cid=id end end
 spec:SelectClass(cid) for i,a in pairs(spec.tree.classes[cid].classes) do if a.name==o.asc then spec:SelectAscendClass(i) end end
 build.characterLevel=o.level or 90 build.characterLevelAutoMode=false pcall(function() build.controls.characterLevel:SetText(tostring(o.level or 90)) end)
 for k,v in pairs(o.cfg or {}) do zcfg(k,v) end build.configTab:BuildModList()
 for slot,raw in pairs(o.items) do zitem(raw) local id=build.itemsTab.itemOrderList[#build.itemsTab.itemOrderList] if build.itemsTab.slots[slot].selItemId~=id then build.itemsTab.slots[slot]:SetSelItemId(id) end end
 zclear() for _,s in ipairs(o.skills) do build.skillsTab:PasteSocketGroup(s) end build.mainSocketGroup=1 build.itemsTab:PopulateSlots() zframe()
 for _,w in ipairs(o.ascn or {}) do for id,n in pairs(build.spec.nodes) do if n.dn==w and n.ascendancyName==o.asc then zalloc(id) end end end zframe()
end
function zset(i) local g=build.skillsTab.socketGroupList[1].gemList[1] g.statSet=g.statSet or {} g.statSetCalcs=g.statSetCalcs or {} for k in pairs(g.statSet) do end
 local sk=build.skillsTab.socketGroupList[1].displaySkillList or {} for _,s in ipairs(sk) do end end
TRAP="Rarity: RARE\nTr\nMechanised Trap\nQuality: 20\nImplicits: 2\nGrants Skill: Shrapnel Trap\nSkills which Throw Traps have +1 Cooldown use\n150% increased Physical Damage\nAdds 25 to 42 Physical Damage\n+4 to Level of all Trap Skills\n20% increased Cooldown Recovery Rate"
HEL="Rarity: UNIQUE\nFidelio\nShaded Mask\nEvasion: 300\n110% increased Evasion and Energy Shield\n+15 to Dexterity and Intelligence"
BOD="Rarity: RARE\nB\nReckoner Jacket\nQuality: 20\n150% increased Evasion and Energy Shield\n+80 to maximum Energy Shield\n+100 to maximum Life\n+35% to Fire Resistance\n+35% to Cold Resistance"
GLO="Rarity: RARE\nG\nEmbroidered Gloves\nAdds 12 to 20 Physical Damage to Attacks\nAdds 10 to 18 Cold Damage to Attacks\n+80 to maximum Life\n+30% to Lightning Resistance"
BOO="Rarity: RARE\nBo\nLattice Sandals\n30% increased Movement Speed\n+80 to maximum Life\n+35% to Fire Resistance\n+35% to Lightning Resistance"
RI1="Rarity: RARE\nR\nTopaz Ring\nAdds 9 to 15 Physical Damage to Attacks\n+30% to Lightning Resistance\n+30% to Cold Resistance\n+60 to maximum Life"
RI2="Rarity: RARE\nR2\nSapphire Ring\nAdds 9 to 15 Physical Damage to Attacks\n+30% to Fire Resistance\n+30% to Cold Resistance\n+60 to maximum Life"
AMU="Rarity: RARE\nA\nStellar Amulet\n+3 to Level of all Trap Skills\n30% increased Critical Damage Bonus\n+80 to maximum Life"
BEL="Rarity: RARE\nBe\nFine Belt\n+100 to maximum Life\n+30% to Fire Resistance\n+20 to Strength"
SIT={["Weapon 1"]=TRAP,["Helmet"]=HEL,["Body Armour"]=BOD,["Gloves"]=GLO,["Boots"]=BOO,["Ring 1"]=RI1,["Ring 2"]=RI2,["Amulet"]=AMU,["Belt"]=BEL}

function zstat(id,i) local g=build.skillsTab.socketGroupList[1].gemList[1] g.statSet=g.statSet or {} g.statSetCalcs=g.statSetCalcs or {} g.statSet[id]=i g.statSetCalcs[id]=i zframe() end
CF={enemyIsBoss="Pinnacle",conditionEnemyFrozen=true,conditionEnemyRareOrUnique=true,conditionStealthBrokenRecently=true,enemyDistance=20}
function avg(o) return o.AverageDamage or 0 end
function sline(t) local o=zout() print("Z",t,"avg",math.floor(avg(o)),"crit",o.CritChance,"cm",o.CritMultiplier,"hit%",o.AccuracyHitChance or o.HitChance,"life",o.Life,"es",o.EnergyShield,"eva",o.Evasion,"ehp",math.floor(o.TotalEHP or 0),"spd",o.Speed) end
BOD="Rarity: RARE\nB\nReckoner Jacket\nQuality: 20\n180% increased Evasion and Energy Shield\n+75 to maximum Energy Shield\n+150 to Evasion Rating\n+120 to maximum Life\n+35% to Fire Resistance\n+30% to Cold Resistance"
GLO="Rarity: RARE\nG\nBarbed Bracers\nQuality: 20\n90% increased Evasion and Energy Shield\nAdds 12 to 20 Physical Damage to Attacks\n+300 to Accuracy Rating\n+90 to maximum Life\n+35% to Lightning Resistance"
BOO="Rarity: RARE\nBo\nThreaded Shoes\nQuality: 20\n100% increased Evasion and Energy Shield\n+45 to maximum Energy Shield\n30% increased Movement Speed\n+90 to maximum Life\n+38% to Fire Resistance\n+38% to Lightning Resistance"
RI1="Rarity: RARE\nR\nTopaz Ring\nImplicits: 1\n+30% to Lightning Resistance\nAdds 9 to 15 Physical Damage to Attacks\nAdds 9 to 14 Cold Damage to Attacks\n+200 to Accuracy Rating\n+35% to Cold Resistance\n+70 to maximum Life"
RI2="Rarity: RARE\nR2\nSapphire Ring\nImplicits: 1\n+30% to Cold Resistance\nAdds 9 to 15 Physical Damage to Attacks\n+200 to Accuracy Rating\n+35% to Fire Resistance\n+30% to Dexterity\n+70 to maximum Life"
SIT={["Weapon 1"]=TRAP,["Helmet"]=HEL,["Body Armour"]=BOD,["Gloves"]=GLO,["Boots"]=BOO,["Ring 1"]=RI1,["Ring 2"]=RI2,["Amulet"]=AMU,["Belt"]=BEL}
function znote(w,cap) for id,n in pairs(build.spec.nodes) do if n.dn and n.dn:gsub("%s+$","")==w and not n.ascendancyName and (n.type=="Notable" or n.type=="Keystone") then if n.alloc then return 0 end if n.path then local c=#n.path build.spec:AllocNode(n) zframe() return c end return -1 end end return -2 end
