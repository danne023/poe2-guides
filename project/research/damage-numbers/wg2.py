from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''newBuild() for id,g in pairs(data.gems) do for _,w in ipairs{"Bleed III","Commandment","Muster"} do if g.name==w then local t={} for k in pairs(g.tags or {}) do t[#t+1]=k end print("Q",w,id,g.Tier,g.naturalMaxLevel,g.gemType,table.concat(t,","),g.tagString,g.grantedEffect.isLineage) end end end
for id,n in pairs(build.spec.tree.nodes) do if n.ascendancyName=="Infernalist" then local k={} for _,u in ipairs(n.linkedId or {}) do local m=build.spec.nodes[u] k[#k+1]=m and m.dn or u end print("I",n.dn,"->",table.concat(k,", ")) end end''')
