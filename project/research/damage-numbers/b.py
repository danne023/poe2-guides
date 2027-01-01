from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''newBuild()
local t={}
for id,g in pairs(data.gems) do local ge=g.grantedEffect if ge and not ge.support and ge.skillTypes[SkillType.Attack] then
 local w={} for k in pairs(ge.weaponTypes or {}) do w[#w+1]=k end table.sort(w)
 t[#t+1]=g.name.."|"..table.concat(w,",").."|"..tostring(g.reqStr)..","..tostring(g.reqDex)..","..tostring(g.reqInt) end end
table.sort(t) print(#t) print(table.concat(t,"\\n"))
local wt={} for n,b in pairs(data.itemBases) do if b.weapon then wt[b.type]=wt[b.type] or {} local d=(b.weapon.PhysicalMin+b.weapon.PhysicalMax)/2*b.weapon.AttackRateBase table.insert(wt[b.type],{d,n,b.req.level or 0}) end end
for k,v in pairs(wt) do table.sort(v,function(a,b) return a[1]>b[1] end) print(k,v[1][2],v[1][1],v[1][3],v[2] and v[2][2],v[2] and v[2][1]) end
''')
