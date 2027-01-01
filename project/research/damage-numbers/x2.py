exec(open('/home/claude/pob2/x1.py').read().split("cost(\"Skeletal Arsonist")[0]+"''')")
L.execute('''
for _,j in ipairs{{4,11},{6,22},{9,31},{11,41}} do for _,n in ipairs{"Skeletal Arsonist","Ravenous Swarm","Raging Spirits","Skeletal Warrior","Skeletal Storm Mage","Skeletal Cleric"} do pcall(function() wsetup(n.." "..j[1].."/0  1",{items={["Weapon 1"]=SP},level=j[2]}) local v=wpick(mobj) local o=zout() print("lv"..j[2],n,"dps",math.floor(v),"life",math.floor(o.Minion.Life or 0),"spirit",o.SpiritReserved,wmain(o)) end) end end
''')
