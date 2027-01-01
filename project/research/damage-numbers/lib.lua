BASES={}
function zitem(raw) build.itemsTab:CreateDisplayItemFromRaw(raw) assert(build.itemsTab.displayItem,"bad item "..raw) build.itemsTab:AddDisplayItem() end
function zcfg(k,v) build.configTab.input[k]=v end
function zframe() if __mainObject__.promptMsg then error(__mainObject__.promptMsg) end build.buildFlag=true runCallback("OnFrame") end
function zout() return build.calcsTab.mainOutput end
function zclear() for i=#build.skillsTab.socketGroupList,1,-1 do table.remove(build.skillsTab.socketGroupList,i) end end
function zsetup(o)
 newBuild() zframe()
 local spec=build.spec
 local cid for id,c in pairs(spec.tree.classes) do if c.name=="Duelist" then cid=id end end
 spec:SelectClass(cid)
 for i,a in pairs(spec.tree.classes[cid].classes) do if a.name==o.asc then spec:SelectAscendClass(i) end end
 build.characterLevel=o.level or 90 build.characterLevelAutoMode=false
 pcall(function() build.controls.characterLevel:SetText(tostring(o.level or 90)) end)
 for k,v in pairs(o.cfg or {}) do zcfg(k,v) end
 build.configTab:BuildModList()
 for slot,raw in pairs(o.items) do zitem(raw) local id=build.itemsTab.itemOrderList[#build.itemsTab.itemOrderList]
   if build.itemsTab.slots[slot].selItemId~=id then build.itemsTab.slots[slot]:SetSelItemId(id) end end
 zclear()
 for _,s in ipairs(o.skills) do build.skillsTab:PasteSocketGroup(s) end
 build.mainSocketGroup=1
 build.itemsTab:PopulateSlots() zframe()
end
function zslots() for n,s in pairs(build.itemsTab.slots) do if s.selItemId and s.selItemId>0 then local it=build.itemsTab.items[s.selItemId] print(n,it.name,it.base and it.base.weapon and "") end end end
function zalloc(id) local n=build.spec.nodes[id] if n and not n.alloc and n.path then build.spec:AllocNode(n) end end
AGN="Rarity: UNIQUE\nAgnar\nVampiric Longsword\nImplicits: 2\nGrants Skill: Level 20 Fangs of Agnar\nLeeches 10% of Physical Damage as Life\nHits with this Weapon have 3 to 6 Added Cold Damage per Player Level\n+7% to Critical Hit Chance\n+15% to Critical Damage Bonus\nHits with this Weapon Penetrate 50% Cold Resistance against Frozen Enemies\n75% increased Immobilisation Buildup\nLife Leech recovers based on your Cold damage as well as Physical damage"
function zrune(raw,k) local it=new("Item"):Item(raw) itemLib.addRuneforgingBaseVariants(it) if k and k>1 then it.selectedBase=k it:BuildAndParseRaw() end return it:BuildRaw(),it end
GS="Rarity: RARE\nBig\nGreatsword\nQuality: 20\n120% increased Physical Damage\nAdds 35 to 60 Physical Damage\n16% increased Attack Speed\n+3 to Level of all Melee Skills"
function zline(tag) local o=zout() local it=build.itemsTab.items[build.itemsTab.slots["Weapon 1"].selItemId] local w=it.weaponData[1]
 print(("%-26s %-30s P%.0f C%.0f crit%.1f | DPS %.0f hit %.0f burst %.0f x%.0f speed %.2f crit%.1f bleed %.0f"):format(tag,it.baseName,w.PhysicalDPS or 0,w.ColdDPS or 0,w.CritChance,o.TotalDPS or 0,o.AverageDamage or 0,o.AverageBurstDamage or 0,o.AverageBurstHits or 1,o.Speed or 0,o.CritChance or 0,o.BleedDPS or 0)) end
function zobj(o) return (o.CombinedDPS or 0) end
function zpts() local n=0 for id,nd in pairs(build.spec.allocNodes) do if nd.type~="ClassStart" and nd.type~="AscendClassStart" and not nd.ascendancyName then n=n+1 end end return n end
function zgreedy(limit,obj,maxd)
 obj=obj or zobj local names={}
 while true do
  local used=zpts() if used>=limit then break end
  local f=build.calcsTab:GetMiscCalculator() local b0=obj(f({}))
  local best,bg
  for id,n in pairs(build.spec.nodes) do if not n.alloc and n.path and not n.ascendancyName and (n.type=="Notable" or n.type=="Keystone") and #n.path<=(maxd or 7) and used+#n.path<=limit and not ZBAN[n.dn] then
   local add={} for _,p in ipairs(n.path) do add[p]=true end
   local g=(obj(f({addNodes=add}))-b0)/#n.path
   if not bg or g>bg then best,bg=n,g end end end
  if not best or bg<=0 then break end
  names[#names+1]=best.dn.."("..#best.path..")" build.spec:AllocNode(best) zframe()
 end
 return names
end
ZBAN={}
local fam=function(n) return (n:gsub(" I+V?$",""):gsub(" V$","")) end
function zsupports(n,obj,lineage)
 obj=obj or zobj local grp=build.skillsTab.socketGroupList[build.mainSocketGroup]
 for i=#grp.gemList,2,-1 do table.remove(grp.gemList,i) end
 local used,names={},{}
 for s=1,n do
  zframe() local f=build.calcsTab:GetMiscCalculator() local b0=obj(f({})) local best,bv=nil,b0*1.001
  for id,g in pairs(data.gems) do local ge=g.grantedEffect
   if ge.support and not ge.unsupported and not used[fam(g.name)] and (lineage or not (g.tags and g.tags.lineage)) then
    grp.gemList[s+1]={nameSpec=g.name,skillId=ge.id,gemId=id,level=1,quality=0,enabled=true,enableGlobal1=true,enableGlobal2=true,count=1,statSet={},statSetCalcs={},new=true}
    local v0 local ok=pcall(function() build.skillsTab:ProcessSocketGroup(grp) v0=obj(f({})) end)
    if ok then local v=v0 if v>bv then best,bv={id,g},v end end end end
  if not best then grp.gemList[s+1]=nil break end
  grp.gemList[s+1]={nameSpec=best[2].name,skillId=best[2].grantedEffect.id,gemId=best[1],level=1,quality=0,enabled=true,enableGlobal1=true,enableGlobal2=true,count=1,statSet={},statSetCalcs={}}
  build.skillsTab:ProcessSocketGroup(grp) used[fam(best[2].name)]=true names[#names+1]=best[2].name.." x"..string.format("%.2f",bv/b0)
 end
 zframe() return names
end
AM="Rarity: RARE\nAm\nGold Amulet\n+3 to Level of all Melee Skills"
MK="Rarity: UNIQUE\nMakoto\nCursed Blade\nImplicits: 2\nGrants Skill: Level 20 Perfect Draw\n15% increased Parried Debuff Magnitude\nQuality: 20\n335% increased Physical Damage\n20% increased Attack Speed\nSword Skills Convert 73% of Physical Damage to Chaos Damage"
SE="Rarity: UNIQUE\nSable Edge\nCovetous Blade\nImplicits: 2\nGrants Skill: Level 20 Feasting Blade\nLeeches 18% of Physical Damage as Life\nQuality: 20\n320% increased Physical Damage\n+3 to Level of all Melee Skills\n+25 to Strength and Dexterity\nBleeding you inflict deals damage 100% faster\n25% increased Attack Speed while Leeching"
OR="Rarity: UNIQUE\nOro's Sacrifice\nTwilight Longsword\nImplicits: 2\nGrants Skill: Level 20 Infernal Step\nBejewelled\nNo Physical Damage\nAdds 255 to 380 Fire Damage\n19% increased Attack Speed\nGain 12% of Damage as Extra Fire Damage per Sacrificial Flame"
RB="Rarity: UNIQUE\nRedbeak\nShortsword\nImplicits: 1\nGrants Skill: Parry\nAdds 15 to 23 Physical Damage\nQuality: 20\n+5% to Critical Hit Chance\n10% increased Attack Speed\nYou count as on Low Life if you reached Low Life in the past 20 seconds\n100% increased Damage while on Low Life"
HL="Rarity: UNIQUE\nHiltless\nArced Blade\nQuality: 20\n118% increased Physical Damage\n11% increased Attack Speed"
R1="Rarity: RARE\nSmall\nMesser\nQuality: 20\n120% increased Physical Damage\nAdds 22 to 38 Physical Damage\n16% increased Attack Speed\n+3 to Level of all Melee Skills"
function zrun(tag,raw,skill,o) o=o or {}
 local c={enemyIsBoss="Boss",useFrenzyCharges=true} for k,v in pairs(o.cfg or {}) do c[k]=v end
 zsetup{asc=o.asc or "Master at Arms",items={["Weapon 1"]=raw,["Amulet"]=AM},skills={skill.." 20/0  1"},cfg=c}
 if o.gb then local k for id,n in pairs(build.spec.nodes) do if n.dn=="Giant's Blood" then k=n end end build.spec:AllocNode(k) zframe() end
 if o.dual then zitem(raw) build.itemsTab:PopulateSlots() build.itemsTab.slots["Weapon 2"]:SetSelItemId(build.itemsTab.itemOrderList[#build.itemsTab.itemOrderList]) zframe() end
 local b=zobj(zout()) if b<=0 then print("ZERO",tag,skill) return end
 zsupports(5) local p=zgreedy(o.pts or 75) local s=zsupports(5)
 local q=zout() zline(("%s | %s | FINAL %.0f"):format(tag,skill,zobj(q))) print("   ",table.concat(s,", ")) print("   ",table.concat(p,", ")) io.flush()
 return zobj(q) end
