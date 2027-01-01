import sys
from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.globals().PART=int(sys.argv[1])
L.execute('''
function zcycle(E) return function(o) local bh=(o.AverageBurstHits or 0) if bh==0 or (o.TotalDPS or 0)<=0 then return 0 end
 local dual=ZDUAL and 2 or 1 local n=bh/dual local Te=o.AverageBurstDamage/o.TotalDPS local AS=(1+n/5.8)/Te
 return o.AverageBurstDamage/(Te+E*0.85/AS) end end
BO="Rarity: UNIQUE\\nDarkray Vectors\\nBraced Sabatons\\n+1 to Maximum Frenzy Charges"
local J={
{"META  2 rare Greatswords, 3 charges",GS,GS,{gb=1},3,1.0},
{"2 rare Greatswords, 5 charges",GS,GS,{gb=1,boots=1,ferv=1},5,1.7},
{"2 Sable Edge, 3 charges",SE,SE,{gb=1},3,1.0},
{"2 Sable Edge, 5 charges",SE,SE,{gb=1,boots=1,ferv=1},5,1.7},
{"2 Sable Edge, 4 charges",SE,SE,{gb=1,boots=1},4,1.7},
{"Sable Edge + rare Greatsword, 3 charges",SE,GS,{gb=1},3,1.0},
{"2 rare Messers, 3 charges, no Giant's Blood",R1,R1,{},3,1.0},
{"2 rare Messers, 5 charges, no Giant's Blood",R1,R1,{boots=1,ferv=1},5,1.7},
{"1 Sable Edge, 5 charges, no Giant's Blood",SE,nil,{boots=1,ferv=1},5,1.7}}
for i,x in ipairs(J) do if i%2==PART then local ok,e=xpcall(function()
 local o=x[4] ZDUAL=x[3]~=nil local obj=zcycle(x[6])
 local it={["Weapon 1"]=x[2],["Amulet"]=AM} if o.boots then it["Boots"]=BO end
 zsetup{asc="Master at Arms",items=it,skills={"Eviscerate 20/0  1"},cfg={enemyIsBoss="Boss",useFrenzyCharges=true,conditionLeeching=true,conditionLeechingLife=true}}
 local function node(nm) local b for id,n in pairs(build.spec.nodes) do if n.dn==nm and n.path and not n.alloc and (not b or #n.path<#b.path) then b=n end end build.spec:AllocNode(b) zframe() end
 if o.gb then node("Giant's Blood") end if o.ferv then node("Fervour") end
 if x[3] then zitem(x[3]) build.itemsTab:PopulateSlots() build.itemsTab.slots["Weapon 2"]:SetSelItemId(build.itemsTab.itemOrderList[#build.itemsTab.itemOrderList]) zframe() end
 local q0=zout() assert(q0.FrenzyCharges==x[5],"charges "..tostring(q0.FrenzyCharges))
 zsupports(5,obj) local p=zgreedy(88,obj,9) local s=zsupports(5,obj) local q=zout()
 print(("RES|%.0f|%s|hits %.1f burst %.0f speed %.2f pts %d str %s dex %s"):format(obj(q),x[1],q.AverageBurstHits,q.AverageBurstDamage,q.Speed,zpts(),tostring(q.ReqStr),tostring(q.ReqDex))) print("  ",table.concat(s,", ")) print("  ",table.concat(p,", ")) end,debug.traceback) if not ok then print("ERR",x[1],e) end io.flush() end end print("DONE")
''')
