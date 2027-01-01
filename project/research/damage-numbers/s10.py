from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read());L.execute(open('/home/claude/pob2/sl.lua').read())
L.execute('''
LT="Rarity: RARE\\nTr\\nLethal Trap\\nQuality: 20\\nImplicits: 1\\nGrants Skill: Shrapnel Trap\\n150% increased Physical Damage\\nAdds 25 to 42 Physical Damage\\n+4 to Level of all Trap Skills\\n20% increased Cooldown Recovery Rate"
SIT["Weapon 1"]=LT SIT["Amulet"]="Rarity: RARE\\nA\\nStellar Amulet\\n+3 to Level of all Trap Skills\\n35% increased Critical Hit Chance\\n30% increased Critical Damage Bonus\\n+80 to maximum Life"
CL={"Brutality II 1/0  1","Magnified Area II 1/0  1","Heft 1/0  1","Short Fuse I 1/0  1","Efficiency II 1/0  1"}
CORE={"Nimble Hands","Mindful Awareness","Concussive Attack","Engineering Enigma","Specialty Sapper","Shimmering","Moment of Truth","Tenfold Attacks","Killer Instinct","Spectral Ward","Clever Construction","Explosives Expert","Prospero's Pact","Devastating Devices","Vivisection","Torturer's Thrill","Honed Blade","Shuriken","Lasting Anguish"}
function go(t,extra,ob,asc)
 CF.conditionEnemyFrozen=false ssetup{asc="Infiltrator",items=SIT,skills={"Cluster Trap 20/0  1\\n"..table.concat(CL,"\\n")},cfg=CF,ascn=asc} zstat("ClusterTrapPlayer",2)
 for _,l in ipairs{CORE,extra} do for _,w in ipairs(l) do local c=znote(w) print("ZG",t,w,c,zpts()) end end sline(t.." forced")
 local n=zgreedy(108,ob,7) print("Z",t,"greedy",table.concat(n,", ")) sline(t.." final "..zpts())
 local ids={} for i,nd in pairs(build.spec.allocNodes) do if not nd.ascendancyName and nd.type~="ClassStart" then ids[#ids+1]=i end end print("ZIDS",t,table.concat(ids," "))
 for _,w in ipairs(n) do for i,nd in pairs(build.spec.allocNodes) do if (nd.type=="Notable") and w:find(nd.dn,1,true)==1 then print("ZG2",t,nd.dn,i,table.concat(nd.sd," / ")) end end end
 zstat("ClusterTrapPlayer",1) sline(t.." trap") end
local Y={"Expert Planning","Target: The Lord's Labyrinth","Target: Maligaro's Workshop","Stolen Sight"}
go("CLU",{"Material Solidification"},function(o) return avg(o)*((o.TotalEHP or 1)^0.6) end,Y)
go("ENC",{},function(o) local p=(o.CritChance or 0)/100 return avg(o)*(1-(1-p)^12)*((o.TotalEHP or 1)^0.6) end,Y)
''')
