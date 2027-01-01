from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''newBuild()
for id,n in pairs(build.spec.nodes) do local t=table.concat(n.sd or {}," / ") if t:find("aximum Frenzy") or n.dn=="Vaal Pact" or n.dn=="Voracious" or t:find("Frenzy Charge") and n.type~="Normal" or t:find("Leech") and n.type=="Keystone" then print(n.dn,n.type,n.ascendancyName or "",t) end end
for _,it in pairs(__mainObject__.main.uniqueDB.list) do for _,m in ipairs(it.explicitModLines) do if m.line:find("aximum Frenzy") or m.line:find("maximum number of Frenzy") then print("U",it.name,it.baseName,m.line) end end end
for n,g in pairs(data.gems) do if g.grantedEffect.support and (g.grantedEffect.description or ""):find("Charge") then print("S",g.name,g.grantedEffect.description:sub(1,220)) end end
''')
