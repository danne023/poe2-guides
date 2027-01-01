from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read());L.execute(open('/home/claude/pob2/sl.lua').read())
L.execute('''
for _,w in ipairs{"Concussive Trap","Freezing Trap","Cluster Trap","Shrapnel Trap","Null Trap"} do
 local ok,e=pcall(function() ssetup{asc="Infiltrator",items=SIT,skills={w=="Shrapnel Trap" and "Shrapnel Trap 20/0  1" or w.." 20/0  1"},cfg={enemyIsBoss="Pinnacle",conditionEnemyFrozen=true,conditionEnemyRareOrUnique=true}}
 local g=build.skillsTab.socketGroupList for i,gr in ipairs(g) do local d={} for k,s in ipairs(gr.displaySkillList or {}) do d[#d+1]=s.activeEffect.grantedEffect.name..":"..#(s.activeEffect.grantedEffect.statSets or {}) end print("GRP",i,gr.label,gr.source,gr.gemList and gr.gemList[1] and gr.gemList[1].nameSpec,table.concat(d,",")) end
 for sk=1,3 do g[1].mainActiveSkill=sk zframe() local a=build.calcsTab.mainEnv.player.mainSkill if a then local ge=a.activeEffect.grantedEffect for st=1,#ge.statSets do g[1].gemList[1].statSet=g[1].gemList[1].statSet or {} if a.activeEffect.srcInstance and a.activeEffect.srcInstance.statSet then a.activeEffect.srcInstance.statSet[ge.id]={index=st} a.activeEffect.srcInstance.statSet.index=st end zframe() local o=zout() local b=build.calcsTab.mainEnv.player.mainSkill.activeEffect print("R",w,sk,st,ge.name,b.level,b.statSet and b.statSet.label,"avg",math.floor(o.AverageDamage or 0),"hit",math.floor(o.TotalDPS or 0),"crit",o.CritChance,"cd",o.Cooldown) end end end end) if not ok then print("ERR",w,e) end end
''')
