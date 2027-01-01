from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read()+open('/home/claude/pob2/wl.lua').read())
L.execute('''
ZBANS={}
for _,j in ipairs{{"Spectre: Vaal Guard",50},{"Spectre: Plague Harvester",84},{"Skeletal Storm Mage",39},{"Ravenous Swarm",30},{"Raging Spirits",30},{"Skeletal Arsonist",39},{"Skeletal Sniper",30}} do local ok,e=xpcall(function()
 for _,skill in ipairs{1,2,3,4} do
 wsetup(j[1].." 20/0  1") local g=build.skillsTab.socketGroupList[1].gemList[1]
 if j[1]:find("Vaal Guard") then local id=wspec("Vaal Guard") g.skillMinion=id g.skillMinionCalcs=id table.insert(build.spectreList,id) end
 g.skillMinionSkill=skill g.skillMinionSkillCalcs=skill zframe() if g.skillMinionSkill~=skill then break end
 local b=mobj(zout()) if b>0 then local s=zsupports(5,mobj) local o=zout()
 print(("%-26s #%d %-18s base %.0f -> %.0f /spirit %.0f hit %.0f spd %.2f cd %s limit %s| %s"):format(j[1],skill,wmain(),b,mobj(o),mobj(o)/j[2],o.Minion.AverageDamage or 0,o.Minion.Speed or 0,tostring(o.Minion.Cooldown),tostring(o.ActiveMinionLimit),table.concat(s,", "))) end io.flush() end end,debug.traceback) if not ok then print("ERR",j[1],e) end end
for _,w in ipairs{"Commandment","Bidding II","Muster","Feeding Frenzy II","Romira's Requital","Uruk's Smelting","Skittering Stone I","Last Gasp","Sacrificial Lamb I","Meat Shield II","Danse Macabre","Overamplification","Rage III","Minion Mastery","Loyalty","Multishot II","Potent Exposure","Essence Harvest","Elemental Army","Burgeon I"} do for id,g in pairs(data.gems) do if g.name==w then local ge=g.grantedEffect local st={} for _,ss in ipairs(ge.statSets or {}) do for _,c in ipairs(ss.constantStats or {}) do st[#st+1]=c[1].."="..c[2] end end print("SUP",w,g.tagString,"STR"..g.reqStr.." DEX"..g.reqDex.." INT"..g.reqInt,(ge.description or ""):sub(1,200),table.concat(st,"; ")) end end end
''')
