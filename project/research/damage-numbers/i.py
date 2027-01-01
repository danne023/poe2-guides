from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''zsetup{asc="Master at Arms",items={["Weapon 1"]=GS,["Amulet"]=AM},skills={"Eviscerate 20/0  1"},cfg={enemyIsBoss="Boss",useFrenzyCharges=true}}
local w={} for id,n in pairs(build.spec.nodes) do w[n.dn]=w[n.dn] or {} table.insert(w[n.dn],n) end
print("points at 90 incl quests",build.spec:CountAllocNodes())
for _,k in ipairs{"Giant's Blood","Tempered Defences"} do build.spec:AllocNode(w[k][1]) zframe() print(k,#w[k],zpts()) end
for _,k in ipairs{"Fervour","Savagery","Vaal Pact","Voracious","Frenetic","The Frenzied Bear","Fervour","Honed Blade","Prize of the Hunt","Viridi's Will"} do for _,n in ipairs(w[k]) do local t={} for i,p in ipairs(n.path or {}) do t[i]=p.dn..(p.type=="Normal" and ":"..(p.sd[1] or "") or "") end print(k,n.pathDist,table.concat(t," < ")) end end''')
