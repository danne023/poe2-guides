from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''
local H2={["Two Hand Sword"]=1,["Two Hand Mace"]=1,["Two Hand Axe"]=1,["Quarterstaff"]=1,["Bow"]=1,["Crossbow"]=1,["Talisman"]=1,["Spear"]=0,["Dagger"]=0,["One Hand Mace"]=0,["One Hand Sword"]=0}
local best={}
for id,b in pairs(data.itemBases) do if b.weapon and b.weapon.PhysicalMin and H2[b.type] and not b.hidden and not b.name:find("^Rune") and not b.name:find("Energy") and (b.req.level or 0)<=80 then local d=(b.weapon.PhysicalMin+b.weapon.PhysicalMax)/2*b.weapon.AttackRateBase if not best[b.type] or d>best[b.type][1] then best[b.type]={d,b.name} end end end
local seen={}
for id,g in pairs(data.gems) do local ge=g.grantedEffect
 if ge and not ge.support and ge.skillTypes[SkillType.Attack] and ((g.reqStr or 0)+(g.reqDex or 0)+(g.reqInt or 0))>0 and next(ge.weaponTypes or {}) and not seen[g.name] then seen[g.name]=1
  local bw for wt in pairs(ge.weaponTypes) do if best[wt] and (not bw or best[wt][1]*(H2[wt]==1 and 1 or 0.8)>best[bw][1]) then bw=wt end end
  if bw then
   local raw=("Rarity: RARE\\nT\\n%s\\nQuality: 20\\n120%% increased Physical Damage\\nAdds %s Physical Damage\\n16%% increased Attack Speed\\n+3 to Level of all Attack Skills"):format(best[bw][2],H2[bw]==1 and "35 to 60" or "22 to 38")
   local ok,e=pcall(function() zsetup{asc="Master at Arms",items={["Weapon 1"]=raw},skills={g.name.." 20/0  1"},cfg={enemyIsBoss="Boss",useFrenzyCharges=true,usePowerCharges=true,useEnduranceCharges=true}} if zobj(zout())>0 then local b=zobj(zout()) local s=zsupports(3) local o=zout() print(("R|%.0f|%.0f|%s|%s|x%.0f spd%.2f|%s"):format(zobj(o),b,g.name,best[bw][2],o.AverageBurstHits or 1,o.Speed or 0,table.concat(s,", "))) end end) io.flush()
  end end end print("DONE")
''')
