exec(open('/home/claude/pob2/w8.py').read().split("if __name__")[0])
import json,re
L.execute('''
function expo() local f=io.open("/home/claude/w/nodes.json","w") local t={}
 for id,n in pairs(build.spec.nodes) do if n.x and not n.ascendancyName and n.type~="Mastery" and n.dn then local l={} for _,o in ipairs(n.linked or {}) do if not o.ascendancyName then l[#l+1]=o.id end end
  t[#t+1]=('%d\\t%s\\t%s\\t%.0f\\t%.0f\\t%s\\t%s'):format(id,n.dn:gsub("[\\t\\n]"," "),n.type,n.x,n.y,table.concat(l,","),(table.concat(n.sd or {}," / "):gsub("[\\t\\n]"," "))) end end f:write(table.concat(t,"\\n")) f:close() end
-- storm: keep generic part, drop the physical branches, then add what helps Death Storm
wall("Skeletal Storm Mage 20/0  1\\nCommandment 1/0  1\\nBidding II 1/0  1\\nElemental Penetration 1/0  1\\nFeeding Frenzy II 1/0  1\\nMuster 1/0  1",2) expo() wline("storm on guard tree")
for _,w in ipairs{"Entropic Incarnation","Armed Force"} do for id,n in pairs(build.spec.nodes) do if n.dn==w and n.alloc then build.spec:DeallocNode(n) end end end zframe()
-- prune useless leftovers of those branches
local function leafprune() local again=true while again do again=false for id,n in pairs(build.spec.allocNodes) do if n.type=="Normal" and not n.ascendancyName then local k=0 for _,o in ipairs(n.linked) do if o.alloc then k=k+1 end end local s=table.concat(n.sd or {}," ") if k==1 and (s:find("Physical") or s:find("Chaos") or n.dn:find("Attribute")) then build.spec:DeallocNode(n) again=true break end end end end end leafprune() zframe()
wline("pruned") print("pts",zpts())
local r0=zout() local M0,E0=r0.Minion.Life,r0.TotalEHP
function wobj(o) if not o.Minion then return 0 end return mobj(o)*(o.Spirit/math.max(1,o.SpiritReserved))*(math.max(1,o.TotalEHP or 1)/E0)^0.8*(math.max(1,o.Minion.Life or 1)/M0)^0.35 end
ZBAN={["Gigantic Following"]=true,["Mind Over Matter"]=true,["Empowering Remains"]=true}
print(table.concat(zgreedy(110,wobj,9),", ")) wline("storm tree") print("pts",zpts())
local t={} for id,n in pairs(build.spec.allocNodes) do if n.type~="ClassStart" and n.type~="AscendClassStart" and not n.ascendancyName then t[#t+1]=id end end print("IDS",table.concat(t," "))
''')
