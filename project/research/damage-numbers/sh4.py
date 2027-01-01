from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''newBuild()
for _,id in ipairs{"FreezingTrapPlayer","ConcussiveTrapPlayer","ClusterTrapPlayer","ShrapnelTrapPlayer","NullTrapPlayer","ElectrocutionTrapPlayer","DartTrapsPlayer","IceFragmentsFreezingTrapPlayer"} do local g=data.skills[id] if g then print("==",g.name,id) for i,ss in ipairs(g.statSets or {}) do local c={} for _,s in ipairs(ss.constantStats or {}) do c[#c+1]=s[1].."="..s[2] end for _,s in ipairs(ss.stats or {}) do c[#c+1]=s end
  local function f(l) local lv=ss.levels and (ss.levels[l] or ss.levels[1]) or {} local x={} for k,v in pairs(lv) do if type(v)~="table" then x[#x+1]=tostring(k)..":"..tostring(v) end end local gl=g.levels[l] or {} for k,v in pairs(gl) do if type(v)~="table" then x[#x+1]=tostring(k)..":"..tostring(v) end end return table.concat(x," ") end
  print("  S",i,ss.label,"| lv1:",f(1),"| lv20:",f(20),"|",table.concat(c,"; ")) end end end''')
