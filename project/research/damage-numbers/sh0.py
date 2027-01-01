from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''newBuild() local t=build.spec.tree
for _,n in pairs(t.nodes) do if (n.ascendancyName=="Assassin" or n.ascendancyName=="Infiltrator") and n.type=="Notable" then print("ASC",n.ascendancyName,n.dn,table.concat(n.sd or {}," / ")) end end
local g={} for k,n in pairs(t.nodes) do g[k]=n end
local function dist(s) local D={[s]=0} local q={s} local i=1 while q[i] do local v=q[i] i=i+1 for _,u in ipairs(g[v] and g[v].linkedId or {}) do if g[u] and not D[u] and not g[u].ascendancyName and g[u].type~="ClassStart" then D[u]=D[v]+1 q[#q+1]=u end end end return D end
local a,b=dist(44683),dist(50986)
for _,w in ipairs{"Guts and Glory","Overwhelm","Rage on Hit","Bloodletting","Singular Purpose","Giant's Blood","Slicing Stance","Devastation"} do for k,n in pairs(g) do if n.dn==w and n.type~="Normal" then print("DIST",w,"shadow",a[k],"duelist",b[k]) end end end''')
