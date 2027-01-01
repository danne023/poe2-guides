from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read()+open('/home/claude/pob2/wl.lua').read())
L.execute('''newBuild() for _,w in ipairs{"Heavy Buffer","Empowering Remains","Living Death","Grip of Evil","Licking Wounds","Melding","Pure Energy","Dampening Shield","Gigantic Following"} do for id,n in pairs(build.spec.nodes) do if n.dn==w then print(w,id,table.concat(n.sd or {}," / ")) end end end
for _,t in ipairs{"Beidat's Will","Beidat's Hand","Altered Flesh","Vassal of K'Tash"} do for id,n in pairs(build.spec.nodes) do if n.dn==t then print(t,id) end end end
for _,it in pairs(__mainObject__.main.uniqueDB.list) do for _,n in ipairs{"Bones of Ullr","Prism Guardian","Enfolding Dawn","Bonemeld","Trenchtimbre","Carrion Call","Pale Sovereign","Sanguis Heroum","Arakaali's Gift","Lavianga"} do if it.name:find(n,1,true) then local l={} for _,m in ipairs(it.explicitModLines) do l[#l+1]=m.line end for _,m in ipairs(it.implicitModLines) do l[#l+1]="["..m.line.."]" end print("U",it.name,it.requirements.level,it.requirements.str,it.requirements.dex,it.requirements.int,table.concat(l," / ")) end end end
''')
