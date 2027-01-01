from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''
for v=0,5 do local w=v==0 and GS or zrune(AGN,v)
 zsetup{asc="Master at Arms",items={["Weapon 1"]=w},skills={"Eviscerate 20/0  1"},cfg={enemyIsBoss="Boss",useFrenzyCharges=true}} zline("v"..v)
 if v>0 then for _,m in ipairs(build.itemsTab.items[build.itemsTab.slots["Weapon 1"].selItemId].explicitModLines) do if m.extra then print("UNPARSED",m.line,m.extra) end end end end
''')
