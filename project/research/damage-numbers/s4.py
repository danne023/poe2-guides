from pob import L
import sys
L.execute(open('/home/claude/pob2/lib.lua').read());L.execute(open('/home/claude/pob2/sl.lua').read())
L.execute('''
CORE={"Nimble Hands","Mindful Awareness","Concussive Attack","Moment of Truth","Shimmering","Tenfold Attacks","Killer Instinct","Engineering Enigma","Specialty Sapper","Prospero's Pact","Spectral Ward","Clever Construction","Explosives Expert","Devastating Devices"}
FZ={"Thin Ice","Heavy Frost"} PH={"Vivisection","Torturer's Thrill","Shuriken","Lasting Anguish"}
function obj(o) return avg(o)*((o.TotalEHP or 1)^0.6) end
function run(t,skill,id,st,frozen,sup,force)
 CF.conditionEnemyFrozen=frozen
 ssetup{asc="Infiltrator",items=SIT,skills={skill.." 20/0  1\\n"..table.concat(sup,"\\n")},cfg=CF,ascn={"Leave No Trace","Expert Planning","Target: The Lord's Labyrinth","Stolen Sight"}}
 zstat(id,st) sline(t.." start")
 local s={} for _,l in ipairs{CORE,force} do for _,w in ipairs(l) do local c=znote(w) s[#s+1]=w.."("..c..")="..zpts() end end print("Z",t,table.concat(s,", ")) sline(t.." forced "..zpts())
 local n=zgreedy(108,obj,7) print("Z",t,"greedy",table.concat(n,", ")) sline(t.." final "..zpts())
 local ids={} for i,nd in pairs(build.spec.allocNodes) do if not nd.ascendancyName and nd.type~="ClassStart" then ids[#ids+1]=i end end print("ZIDS",t,table.concat(ids," ")) end
IC={"Elemental Penetration 1/0  1","Concentrated Area 1/0  1","Cold Attunement 1/0  1","Elemental Armament II 1/0  1","Elemental Focus 1/0  1"}
CL={"Brutality II 1/0  1","Concentrated Area 1/0  1","Heft 1/0  1","Rearm II 1/0  1","Efficiency II 1/0  1"}
''')
L.execute('run("ICE","Concussive Trap","ConcussiveTrapPlayer",2,true,IC,FZ)')
L.execute('run("CLU","Cluster Trap","ClusterTrapPlayer",1,false,CL,PH)')
L.execute('zstat("ClusterTrapPlayer",2) sline("CLU bombs")')
