from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read());L.execute(open('/home/claude/pob2/sl.lua').read())
L.execute('''
function obj(o) return avg(o)*((o.TotalEHP or 1)^0.6) end
IC={"Elemental Penetration 1/0  1","Concentrated Area 1/0  1","Cold Attunement 1/0  1","Elemental Armament II 1/0  1","Elemental Focus 1/0  1"}
CL={"Brutality II 1/0  1","Concentrated Area 1/0  1","Heft 1/0  1","Rearm II 1/0  1","Efficiency II 1/0  1"}
function go(t,skill,id,st,fr,sup,list,asc)
 CF.conditionEnemyFrozen=fr ssetup{asc="Infiltrator",items=SIT,skills={skill.." 20/0  1\\n"..table.concat(sup,"\\n")},cfg=CF,ascn=asc} zstat(id,st)
 local s={} for _,w in ipairs(list) do local c=znote(w) local ni for i,n in pairs(build.spec.nodes) do if n.alloc and not n.ascendancyName and n.dn and n.dn:gsub("%s+$","")==w and n.type=="Notable" then ni=i end end print("ZG",t,w,ni,c,zpts(),math.floor(avg(zout())),math.floor(zout().TotalEHP)) end sline(t.." forced")
 local n=zgreedy(108,obj,7) print("Z",t,"greedy",table.concat(n,", ")) sline(t.." final "..zpts()) local ids={} for i,nd in pairs(build.spec.allocNodes) do if not nd.ascendancyName and nd.type~="ClassStart" then ids[#ids+1]=i end end print("ZIDS",t,table.concat(ids," ")) for _,w in ipairs(n) do for i,nd in pairs(build.spec.allocNodes) do if nd.type=="Notable" and w:find(nd.dn,1,true)==1 then print("ZG2",t,nd.dn,i,table.concat(nd.sd," / ")) end end end end
A={"Nimble Hands","Mindful Awareness","Concussive Attack","Engineering Enigma","Specialty Sapper","Shimmering","Moment of Truth","Tenfold Attacks","Killer Instinct","Thin Ice","Heavy Frost","Spectral Ward","Clever Construction","Explosives Expert","Prospero's Pact","Devastating Devices","Honed Blade","Biting Frost","Beastial Skin","Brain Freeze"}
B={"Nimble Hands","Mindful Awareness","Concussive Attack","Engineering Enigma","Specialty Sapper","Shimmering","Moment of Truth","Tenfold Attacks","Killer Instinct","Spectral Ward","Clever Construction","Explosives Expert","Prospero's Pact","Devastating Devices","Vivisection","Torturer's Thrill","Honed Blade","Shuriken","Lasting Anguish","Material Solidification"}
local X={"Expert Planning","Target: The Lord's Labyrinth","Leave No Trace","Stolen Sight"} local Y={"Expert Planning","Target: The Lord's Labyrinth","Target: Maligaro's Workshop","Stolen Sight"}
go("ICE","Concussive Trap","ConcussiveTrapPlayer",2,true,IC,A,X) go("CLU","Cluster Trap","ClusterTrapPlayer",1,false,CL,B,Y)

''')
