from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''
newBuild() zframe()
build.spec:SelectClass(build.spec.tree.classNameMap.Witch) build.spec:SelectAscendClass(1) build.characterLevel=90 build.characterLevelAutoMode=false
zcfg("enemyIsBoss","Boss") build.configTab:BuildModList()
zclear() build.skillsTab:PasteSocketGroup("Spectre: Plague Harvester 20/0  1\\nMuster 1/0  1") build.mainSocketGroup=1 zframe()
local gem=build.skillsTab.socketGroupList[1].gemList[1]
local f=build.calcsTab:GetMiscCalculator()
local n=0
for id,m in pairs(data.spectres) do
  local best
  for s=1,math.min(#(m.skillList or {}),10) do
   gem.skillMinion=id gem.skillMinionCalcs=id gem.skillMinionSkill=s
   if not isValueInArray(build.spectreList,id) then table.insert(build.spectreList,id) end
   local ok,o=pcall(f,{}) if ok and o.Minion and (o.Minion.CombinedDPS or 0)>0 then local d=o.Minion.CombinedDPS if gem.skillMinionSkill==s and (not best or d>best[1]) then best={d,m.skillList[s],o.Minion.TotalDPS or 0,o.Minion.Speed or 0,o.Minion.Cooldown} end end
  end
  if best then n=n+1 print(("S|%.0f|%.1f|%.2f|%s|%s|%s|life %.2f|cd %s spd %.2f|%s"):format(best[1],m.spectreReservation or 0,best[1]/math.max(1,m.spectreReservation or 1),m.name,best[2],m.monsterCategory or "",m.life or 0,tostring(best[5]),best[4],table.concat(m.spawnLocation or {}," ; "):sub(1,130))) end
end print("n",n)
''')
