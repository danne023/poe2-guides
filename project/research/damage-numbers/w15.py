exec(open('/home/claude/pob2/w12.py').read().split("for _,m in ipairs{{")[0]+"''')")
L.execute(r'''
local J="Minions deal 11% increased Damage\nMinions have 4% increased Attack and Cast Speed\n15% increased maximum Energy Shield"
local R="Minions have 25% increased Cooldown Recovery Rate"
local A="Allies in your Presence deal 40% increased Damage"
local AS="Allies in your Presence have 16% increased Attack Speed"
local V={{"attack speed only",AS},{"ring",R},{"ring+as",R.."\n"..AS},{"ring21",R:gsub("25","21")},{"bundle1",R.."\nAllies in your Presence deal 80% increased Damage\n4% increased Spirit\n"..J},{"bundle1 no idol",R.."\nAllies in your Presence deal 40% increased Damage\n4% increased Spirit\n"..J},{"bundle2",R.."\n"..R.."\n"..AS.."\nAllies in your Presence deal 80% increased Damage\n4% increased Spirit\n"..J}}
for _,v in ipairs(V) do go(v[1],"Vaal Guard",VG,2,nil,v[2]) end
local P2={"Rapid Attacks II","Brutality II","Rage III","Feeding Frenzy II","Muster"}
go("fast+as","Plague Harvester",P2,1,nil,AS)
go("fast+as+bundle","Plague Harvester",P2,1,nil,AS.."\nAllies in your Presence deal 80% increased Damage\n4% increased Spirit\n"..J)
go("old+bundle","Plague Harvester",PH,1,nil,"Allies in your Presence deal 80% increased Damage\n4% increased Spirit\n"..J)
wall(S("Vaal Guard",VG),2) for id,k in pairs(build.spec.nodes) do if k.dn=="Profane Commander" then for _,q in ipairs(k.path) do print("PC",q.id,q.type,q.dn,table.concat(q.sd or {}," / ")) end end if id==28544 then for _,q in ipairs(k.path) do print("SO",q.id,q.type,q.dn) end end end print("PTS",zpts())
''')
