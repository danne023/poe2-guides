from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''newBuild()
for id,g in pairs(data.skills) do if (g.description or ""):find("Mark") and not g.support then local gl=g.levels[20] or g.levels[1] local c={} for _,ss in ipairs(g.statSets or {}) do for _,x in ipairs(ss.constantStats or {}) do c[#c+1]=x[1].."="..x[2] end end print("M",g.name,id,"cast",g.castTime,"cd",gl and gl.cooldown,"cost",gl and gl.cost and (gl.cost.Mana),"|",g.description,"|",table.concat(c,"; ")) end end
for id,g in pairs(data.gems) do local ge=g.grantedEffect if (ge.description or ""):find("Mark") or g.name:find("Mark") then print("MG",g.name,"T",g.Tier,g.reqStr,g.reqDex,g.reqInt,ge.support and ge.description or "") end end
for _,id in ipairs{"ClusterTrapThrowPlayer","ShrapnelTrapThrowPlayer","ShroudPlayer","DetonatePlayer","FreezingTrapThrowPlayer"} do local g=data.skills[id] print("C",id,"cast",g.castTime,g.levels[20].attackSpeedMultiplier,"mana1",g.levels[1].cost and g.levels[1].cost.Mana,"mana20",g.levels[20].cost and g.levels[20].cost.Mana) end''')
