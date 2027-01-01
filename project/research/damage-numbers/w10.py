from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''newBuild() for _,n in ipairs{"Skeletal Arsonist","Skeletal Storm Mage","Skeletal Cleric","Skeletal Sniper"} do for id,x in pairs(data.gems) do if x.name==n then local t={} for i=1,20 do local l=x.grantedEffect.levels[i] t[#t+1]=l.levelRequirement..":"..l.spiritReservationFlat end print(n,table.concat(t," ")) end end end
for _,n in ipairs{"Flame Wall","Fireball","Living Bomb","Detonate Dead","Pain Offering","Unearth","Contagion","Vulnerability","Raging Spirits","Ravenous Swarm","Convalescence"} do for id,x in pairs(data.gems) do if x.name==n and x.Tier and x.Tier>0 then print(n,"tier",x.Tier,x.reqStr,x.reqDex,x.reqInt) end end end
for id,n in pairs(build.spec.nodes) do if n.ascendancyName=="Infernalist" then print(n.dn,n.type,table.concat(n.sd or {}," / ")) end end''')
