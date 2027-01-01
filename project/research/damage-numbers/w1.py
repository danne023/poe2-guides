from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''newBuild()
for id,c in pairs(build.spec.tree.classes) do if c.name=="Witch" then print("WITCH",id,c.startNodeId,c.base_str,c.base_dex,c.base_int) for i,a in pairs(c.classes) do print(i,a.name) end end end
for _,n in pairs(build.spec.nodes) do if (n.ascendancyName=="Infernalist" or n.ascendancyName=="Lich" or n.ascendancyName=="Blood Mage" or n.ascendancyName=="Abyssal Lich") and n.type=="Notable" then print("A",n.ascendancyName,n.dn,table.concat(n.sd or {}," / ")) end end
local t={} for id,g in pairs(data.gems) do local ge=g.grantedEffect if ge and not ge.support and (g.reqInt or 0)>=50 and next(ge.weaponTypes or {})==nil then t[#t+1]=g.name.." ["..(g.tagString or "").."] int"..g.reqInt.." tier"..tostring(g.Tier) end end table.sort(t) print(table.concat(t,"\\n"))
''')
