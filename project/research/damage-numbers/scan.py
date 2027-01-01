import sys
from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''
W={["Two Hand Sword"]={"Greatsword",2},["One Hand Sword"]=1,["Two Hand Mace"]=2,["One Hand Mace"]=1,["Two Hand Axe"]=2,["Quarterstaff"]=2,["Spear"]=1,["Bow"]=2,["Crossbow"]=2,["Dagger"]=1,["Talisman"]=2}
local best={}
for n,b in pairs(data.itemBases) do if b.weapon and b.weapon.PhysicalMin and W[b.type] and not b.hidden then local d=(b.weapon.PhysicalMin+b.weapon.PhysicalMax)/2*b.weapon.AttackRateBase if not best[b.type] or d>best[b.type][1] then best[b.type]={d,n} end end end
for k,v in pairs(best) do print("BASE",k,v[2],v[1]) end
local gems={} for id,g in pairs(data.gems) do local ge=g.grantedEffect if ge and not ge.support and ge.skillTypes[SkillType.Attack] and ((g.reqStr or 0)+(g.reqDex or 0)+(g.reqInt or 0))>0 then gems[#gems+1]=g end end
for wt,b in pairs(best) do
 newBuild()
 build.configTab.input.enemyIsBoss="Boss"
 local two=(W[wt]~=1)
 item(("Rarity: RARE\\nTest\\n%s\\nQuality: 20\\n170%% increased Physical Damage\\nAdds %s Physical Damage\\n20%% increased Attack Speed\\n+4 to Level of all Attack Skills"):format(b[2],two and "45 to 75" or "30 to 50"))
 build.itemsTab:AddUndoState() frame()
 if W[wt]==1 then local id=build.itemsTab.itemOrderList[1] pcall(function() build.itemsTab.slots["Weapon 2"]:SetSelItemId(id) end) end
 for _,g in ipairs(gems) do local ge=g.grantedEffect
  if not next(ge.weaponTypes or {}) or ge.weaponTypes[wt] then
   for i=#build.skillsTab.socketGroupList,1,-1 do table.remove(build.skillsTab.socketGroupList,i) end
   local ok,e=pcall(function() build.skillsTab:PasteSocketGroup("skillId:"..ge.id.." "..g.name.." 20/0  1") build.mainSocketGroup=1 frame() end)
   local o=out()
   if ok and o then print(("R|%s|%s|%.0f|%.0f|%.2f|%.0f|%s"):format(g.name,wt,o.TotalDPS or 0,o.CombinedDPS or 0,o.Speed or 0,o.AverageDamage or 0,tostring(o.Cooldown))) end
  end end end
''')
