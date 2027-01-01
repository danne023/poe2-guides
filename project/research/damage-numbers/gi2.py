from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''for _,b in ipairs{"Sanctuary Sword","Covetous Blade","Fierce Greathelm","Lattice Sandals","Crescent Targe","Prism Guardian","Rattling Sceptre","Rippled Longsword","Hallowed Sceptre"} do local x=data.itemBases[b] if x then print(b,x.type,x.req and x.req.level,x.req and x.req.str,x.req and x.req.dex,x.req and x.req.int) end end
for t,l in pairs(data.uniques) do if type(l)=="table" then for _,r in pairs(l) do if type(r)=="string" then for _,n in ipairs{"Greentusk","Sable Edge","Blood Price","Prism Guardian","Bones of Ullr","Enezun","Leopold's Applause"} do if r:sub(1,#n)==n then print("U",t,(r:gsub("\\n"," / "))) end end end end end end''')
