import sys
from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''newBuild() zframe()
for _,c in ipairs{"Duelist","Witch"} do build.spec:SelectClass(build.spec.tree.classNameMap[c]) zframe()
 local f=io.open("/home/claude/w/nodes_"..c..".tsv","w") local t={}
 for id,n in pairs(build.spec.nodes) do if n.x and not n.ascendancyName and n.type~="Mastery" and n.dn then local l={} for _,o in ipairs(n.linked or {}) do if not o.ascendancyName then l[#l+1]=o.id end end
  t[#t+1]=('%d\\t%s\\t%s\\t%.0f\\t%.0f\\t%s\\t%s'):format(id,(n.dn:gsub("[\\t\\n]"," ")),n.type,n.x,n.y,table.concat(l,","),(table.concat(n.sd or {}," / "):gsub("[\\t\\n]"," "))) end end f:write(table.concat(t,"\\n")) f:close() end''')
