import sys
from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''
local AM="Rarity: RARE\\nAm\\nGold Amulet\\n+3 to Level of all Melee Skills"
for _,x in ipairs{{"GS",GS},{"AGN2",(zrune(AGN,2))}} do
 for _,dual in ipairs{true} do local t=os.clock()
 zsetup{asc="Master at Arms",items={["Weapon 1"]=x[2],["Amulet"]=AM},skills={"Eviscerate 20/0  1"},cfg={enemyIsBoss="Boss",useFrenzyCharges=true}}
 if dual then local k for id,n in pairs(build.spec.nodes) do if n.dn=="Giant's Blood" then k=n end end print("gb path",k.path and #k.path) build.spec:AllocNode(k) zframe()
  zitem(x[2]) build.itemsTab:PopulateSlots() build.itemsTab.slots["Weapon 2"]:SetSelItemId(build.itemsTab.itemOrderList[#build.itemsTab.itemOrderList]) zframe() end
 zline(x[1]..(dual and " dual" or ""))
 local s=zsupports(5) zline("+supports "..table.concat(s,", "))
 local p=zgreedy(75) zline("+75 passives") print(table.concat(p,", "))
 s=zsupports(5) zline("+supports "..table.concat(s,", ")) print("sec",os.clock()-t) io.flush()
 end end
''')
