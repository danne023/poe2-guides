from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read());L.execute(open('/home/claude/pob2/sl.lua').read())
L.execute('''
local J={{"Concussive Trap","ConcussiveTrapPlayer",2,true},{"Concussive Trap","ConcussiveTrapPlayer",2,false},{"Cluster Trap","ClusterTrapPlayer",2,false},{"Cluster Trap","ClusterTrapPlayer",1,false},{"Null Trap","NullTrapPlayer",1,false}}
for _,j in ipairs(J) do for _,asc in ipairs{"Infiltrator","Assassin"} do CF.conditionEnemyFrozen=j[4]
 ssetup{asc=asc,items=SIT,skills={j[1].." 20/0  1"},cfg=CF} zstat(j[2],j[3]) sline(asc.." "..j[1]..j[3]..(j[4] and " frozen" or ""))
 if asc=="Infiltrator" then local s=zsupports(5,avg) print("Z  sup",type(s)=="table" and table.concat(s,", ") or s) sline("  +sup")
 local n=zgreedy(107,avg,6) print("Z  tree",table.concat(n,", ")) sline("  +tree") end end end''')
