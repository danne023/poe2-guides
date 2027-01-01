from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''newBuild()
for _,w in ipairs{"Shrapnel Trap","Freezing Trap","Concussive Trap","Cluster Trap","Null Trap","Weaver's Trap","Electrocution Trap","Dart Traps","Detonate","Eclipse","Grim Bargain","Contingency Plan","Assassin's Mark"} do for id,g in pairs(data.gems) do if g.name==w and not g.grantedEffect.support then local ge=g.grantedEffect
 print("==",w,"T"..tostring(g.Tier),g.tagString,"req",g.reqStr,g.reqDex,g.reqInt) print("  D",ge.description)
 for i,ss in ipairs(ge.statSets or {}) do local c={} for _,s in ipairs(ss.constantStats or {}) do c[#c+1]=s[1].."="..s[2] end for _,s in ipairs(ss.stats or {}) do c[#c+1]=s end
  local lv=ss.levels and (ss.levels[20] or ss.levels[1]) or {} local gl=ge.levels[20] or ge.levels[1] or {} local x={} for k,v in pairs(lv) do if type(v)~="table" then x[#x+1]=tostring(k)..":"..tostring(v) end end local y={} for k,v in pairs(gl) do if type(v)~="table" then y[#y+1]=tostring(k)..":"..tostring(v) end end
  print("  S",i,ss.label,"| lv20:",table.concat(x," "),"| gl:",table.concat(y," "),"|",table.concat(c,"; ")) end break end end end
''')
