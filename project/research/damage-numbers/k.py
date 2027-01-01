from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.execute('''newBuild() for _,ty in ipairs{"Body Armour","Helmet","Gloves","Boots"} do local b={} for id,x in pairs(data.itemBases) do if x.type==ty and x.armour and (x.armour.Armour or x.armour.ArmourBase or 0)>0 and not x.armour.Evasion and not x.hidden and not x.name:find("Rune") then b[#b+1]={x.armour.Armour or 0,x.name,x.req.level,x.req.str} end end table.sort(b,function(a,c) return a[1]>c[1] end) for i=1,3 do if b[i] then print(ty,b[i][1],b[i][2],b[i][3],b[i][4]) end end end''')
