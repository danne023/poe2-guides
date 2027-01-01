from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''newBuild()
local function dump(w) for id,g in pairs(data.skills) do if g.name==w then print("==",w,id) print("  D",g.description) for i,ss in ipairs(g.statSets or {}) do local c={} for _,s in ipairs(ss.constantStats or {}) do c[#c+1]=s[1].."="..s[2] end for _,s in ipairs(ss.stats or {}) do c[#c+1]=s end
  local lv=ss.levels and (ss.levels[20] or ss.levels[1]) or {} local gl=g.levels[20] or g.levels[1] or {} local x={} for k,v in pairs(lv) do if type(v)~="table" then x[#x+1]=tostring(k)..":"..tostring(v) end end local y={} for k,v in pairs(gl) do if type(v)~="table" then y[#y+1]=tostring(k)..":"..tostring(v) end end
  print("  S",i,ss.label,"| lv20:",table.concat(x," "),"| gl:",table.concat(y," "),"|",table.concat(c,"; ")) end end end end
for _,w in ipairs{"Curtain Call","Shroud","Bloodstalker","Into The Shadows","Freezing Mark","Icy Blast","Release Freezing Trap","Release Concussive Trap","Scapegoat","Ghost Dance"} do dump(w) end
for id,g in pairs(data.skills) do local d=(g.description or "") if d:find("Stealth") or d:find("Trap") or id:find("Trap") then print("K",id,g.name,g.support and "SUPPORT" or "") end end''')
