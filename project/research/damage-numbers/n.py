exec(open('/home/claude/pob2/m.py').read())
L.execute('''
for _,c in ipairs{{"page route, rare Greatswords",GS,RBOOT,1.0},{"page route, Sable Edges",SE,RBOOT,1.0},{"page route, Sable + Darkray",SE,DBOOT,1.7}} do
 zfull(c[2],c[3]) local miss=zids(IDS) zoff(c[2]) if miss>0 then print("missing",miss) end zrep(c[1],c[4]) end
print("--- same first 62 points, then best mix of damage and toughness to 113")
for _,c in ipairs{{"new route, rare Greatswords",GS,RBOOT,1.0},{"new route, Sable + Darkray",SE,DBOOT,1.7}} do
 zfull(c[2],c[3]) zids(FIRST) local k for id,n in pairs(build.spec.nodes) do if n.dn=="Giant's Blood" then k=n end end print("start",zpts(),"gb",#k.path) build.spec:AllocNode(k) zframe() zoff(c[2])
 local cy=zcycle(c[4]) local obj=function(o) return cy(o)*math.max(1,o.TotalEHP or 1)^0.7/1e4 end
 local p=zgreedy(113,obj,8) zrep(c[1],c[4]) print("  ",table.concat(p,", ")) io.flush() end
''')
