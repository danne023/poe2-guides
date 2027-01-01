exec(open('/home/claude/pob2/pob.py').read())
for f in('lib','sl','dl'):L.execute(open(f'/home/claude/pob2/{f}.lua').read())
L.execute(r'''
local function D(base,inc,a,b) return "Rarity: MAGIC\n"..base.."\nImplicits: 0\n"..inc.."% increased Physical Damage\nAdds "..a.." to "..b.." Physical Damage" end
local function q(tag,lvl,base,inc,a,b,skill,glv,part,set,je,jl) local d=D(base,inc,a,b) ssetup{asc="Assassin",level=lvl,items={["Weapon 1"]=d,["Weapon 2"]=d},skills={skill:gsub("LV",tostring(glv)),"Jagged Edge "..(jl or glv).."/0  1"},cfg={enemyIsBoss="Boss",jaggedEdgeShards=je,enemyDistance=10,customMods="40% more Damage"},ascn={}} local g=build.skillsTab.socketGroupList[1] g.mainActiveSkill=part g.mainActiveSkillCalcs=part zframe() if set then zstat("BladeOfNightPlayer",set) end local o=zout() print("Q",tag,skill:match("^[%a ]+"),"part",part,"avg",math.floor(o.AverageDamage),"spd",string.format("%.2f",o.Speed),"poison",math.floor(o.PoisonDPS or 0),"mana",o.ManaCost,"/",o.Mana) end
for _,x in ipairs{{17,"Skinning Knife",50,3,6,5,8},{31,"Engraved Knife",70,5,9,9,9},{35,"Obsidian Dagger",80,6,11,10,10},{45,"Mail Breaker",100,9,15,12,12}} do for _,je in ipairs{0,x[7]+1} do
 q("L"..x[1].." JE"..je,x[1],x[2],x[3],x[4],x[5],"Viper Strike LV/0  1\nBrutality I 1/0  1\nSwift Affliction I 1/0  1",x[6],1,nil,je)
 q("L"..x[1].." JE"..je,x[1],x[2],x[3],x[4],x[5],"Shadow Assault LV/0  1\nConcentrated Area 1/0  1\nBrutality I 1/0  1",x[6],1,nil,je)
 q("L"..x[1].." JE"..je,x[1],x[2],x[3],x[4],x[5],"Shadow Assault LV/0  1\nConcentrated Area 1/0  1\nBrutality I 1/0  1",x[6],2,nil,je)
 q("L"..x[1].." JE"..je,x[1],x[2],x[3],x[4],x[5],"Blade of Night LV/0  1\nBrutality I 1/0  1\nRapid Attacks I 1/0  1",x[6],1,2,je) end end
''')
