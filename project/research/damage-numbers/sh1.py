from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''newBuild()
local seen={}
for id,g in pairs(data.gems) do local ge=g.grantedEffect if not ge.support and not seen[g.name] and not ge.hidden then
 local ts=(g.tagString or "") local w={} for k in pairs(ge.weaponTypes or {}) do w[#w+1]=k end table.sort(w)
 local d=table.concat(w,",")
 if ts:find("Trap") or ts:find("Hazard") or d:find("Dagger") or ts:find("Detonator") or (ge.description or ""):find("Stealth") or (ge.description or ""):find("Darkness") or (ge.description or ""):find("Impale") then seen[g.name]=1
 print("G",g.name,"T"..tostring(g.Tier),ts,"["..d.."]",(ge.description or ""):sub(1,420)) end end end''')
