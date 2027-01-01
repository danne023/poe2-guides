exec(open('/home/claude/pob2/w12.py').read().split("for _,m in ipairs{{")[0]+"''')")
L.execute(r'''
local J="Minions deal 11% increased Damage\nMinions have 4% increased Attack and Cast Speed\n15% increased maximum Energy Shield"
local V={{"base"},{"ring cdr 25 x1",nil,"Minions have 25% increased Cooldown Recovery Rate"},{"ring cdr 25 x2",nil,"Minions have 50% increased Cooldown Recovery Rate"},{"warlord",nil,"Allies in your Presence deal 40% increased Damage"},{"jewel",nil,J},{"ralakesh",nil,"8% increased Reservation Efficiency of Minion Skills"},{"profane",nil,"4% increased Spirit"},{"warlord+primate+jewel+profane",nil,"Allies in your Presence deal 80% increased Damage\n4% increased Spirit\n"..J},{"all+2 rings",nil,"Allies in your Presence deal 80% increased Damage\n4% increased Spirit\n"..J.."\nMinions have 50% increased Cooldown Recovery Rate"}}
for _,v in ipairs(V) do go(v[1],"Vaal Guard",VG,2,v[2],v[3]) end
local P2={"Rapid Attacks II","Brutality II","Rage III","Feeding Frenzy II","Muster"}
local P3={"Rapid Attacks II","Heavy Swing","Rage III","Feeding Frenzy II","Muster"}
go("base","Plague Harvester",PH,1) go("fast","Plague Harvester",P2,1) go("fast no brut","Plague Harvester",P3,1)
go("fast+sceptre16+jewel","Plague Harvester",P2,1,nil,"Allies in your Presence have 16% increased Attack Speed\n"..J)
go("fast+all","Plague Harvester",P2,1,nil,"Allies in your Presence deal 80% increased Damage\nAllies in your Presence have 16% increased Attack Speed\n4% increased Spirit\n"..J)
''')
