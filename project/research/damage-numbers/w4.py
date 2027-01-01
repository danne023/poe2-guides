from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read()+open('/home/claude/pob2/wl.lua').read())
L.execute('''
local J={{"Skeletal Sniper",30},{"Skeletal Arsonist",39},{"Skeletal Reaver",30},{"Skeletal Storm Mage",39},{"Skeletal Frost Mage",39},{"Skeletal Brute",48},{"Skeletal Warrior",20},{"Raging Spirits",30},{"Ravenous Swarm",30},{"VG",50},{"Spectre: Plague Harvester",84}}
for _,j in ipairs(J) do local ok,e=xpcall(function()
 local nm=j[1]=="VG" and "Spectre: Vaal Guard" or j[1] wsetup(nm.." 20/0  1") local g=build.skillsTab.socketGroupList[1].gemList[1]
 if j[1]=="VG" then for id,m in pairs(data.spectres) do if m.name=="Vaal Guard" and table.concat(m.skillList,","):find("Grenade") then g.skillMinion=id g.skillMinionCalcs=id for s,k in ipairs(m.skillList) do if k:find("Grenade") then g.skillMinionSkill=s end end print(m.spectreReservation,table.concat(m.skillList,",")) end end zframe() end
 if j[1]~="VG" then local b=0 local bs=1 for s=1,6 do g.skillMinionSkill=s zframe() if g.skillMinionSkill==s and mobj(zout())>b then b=mobj(zout()) bs=s end end g.skillMinionSkill=bs zframe() end
 local o=zout() local b=mobj(o) local s=zsupports(5,mobj) o=zout() local sk=build.calcsTab.mainEnv.minion and build.calcsTab.mainEnv.minion.mainSkill
 print(("%-28s %s base %.0f -> %.0f per minion | per spirit %.1f | limit %s spd %.2f | %s"):format(j[1],sk and sk.activeEffect.grantedEffect.name or "?",b,mobj(o),mobj(o)/j[2],tostring(o.ActiveMinionLimit),o.Minion and o.Minion.Speed or 0,table.concat(s,", "))) end,debug.traceback) if not ok then print("ERR",j[1],e) end end
''')
