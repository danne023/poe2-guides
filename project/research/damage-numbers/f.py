from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''
for _,n in pairs(build and build.spec and build.spec.nodes or {}) do end
newBuild()
for _,w in ipairs{"Blazing Arms","Guts and Glory","Armed to the Teeth","Greatsword","Sanguinic Corruption","Cross Strike","Blade Flurry","Heavy Weaponry","Unerring Impact","Combat Prowess","Mass Hysteria","Curved Weapon","Overwhelm","Untouchable","Stomped","Colossal Weapon","Singular Purpose"} do for id,n in pairs(build.spec.nodes) do if n.dn==w then print(w,id,n.type,table.concat(n.sd or {}," / ")) end end end
local AM="Rarity: RARE\\nAm\\nGold Amulet\\n+3 to Level of all Melee Skills"
zsetup{asc="Master at Arms",items={["Weapon 1"]=GS,["Amulet"]=AM},skills={"Eviscerate 20/0  1"},cfg={enemyIsBoss="Boss",useFrenzyCharges=true}}
local f=build.calcsTab:GetMiscCalculator() local b=zobj(f({}))
for id,n in pairs(build.spec.nodes) do if (n.type=="Notable" or n.type=="Keystone") then local g=zobj(f({addNodes={[n]=true}}))/b if g>1.12 then print(string.format("%.2f",g),n.dn,n.type,n.ascendancyName or "",n.pathDist,table.concat(n.sd or {}," / ")) end end end
''')
