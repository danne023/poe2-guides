import sys
exec(open('/home/claude/pob2/m.py').read())
L.globals().WT=float(sys.argv[1]);L.globals().META=len(sys.argv)>2
L.execute('''
BP="Rarity: UNIQUE\\nBlood Price\\nFierce Greathelm\\nQuality: 20\\n90% increased Armour\\n+200 to maximum Life\\nAttacks gain added Physical damage equal to 17% of their Life Cost\\nEnemies in your Presence have at least 10% of Life Reserved\\nBlood Magic"
KAR="+200 to maximum Life\\nAttacks gain added Physical damage equal to 15% of their Life Cost"
if not META then GEAR["Helmet"]=(zrune(BP,3)) else SE=GS KAR="+200 to maximum Life\\nAttacks gain added Physical damage equal to 15% of their Life Cost" end GEAR["Ring 1"]=GEAR["Ring 1"]:gsub("Lightning Resistance\\n%+30%% to Cold","Lightning Resistance\\n+45%% to Cold")
zfull(SE,RBOOT) build.configTab.input.customMods=KAR build.configTab:BuildModList() zids(FIRST)
local k for id,n in pairs(build.spec.nodes) do if n.dn=="Giant's Blood" then k=n end end build.spec:AllocNode(k) zframe() zoff(SE)
local cy=zcycle(1.0) local obj=function(o) return cy(o)*math.max(1,o.TotalEHP or 1)^WT/1e4 end
zrep("start",1.0)
if false then print("SUP",table.concat(zsupports(5,cy),", ")) zrep("best supports",1.0) end
ORDER={} local a0={} for id in pairs(build.spec.allocNodes) do a0[id]=1 end
local p=zgreedy(108,obj,8) zrep("w="..WT,1.0) print("  ",table.concat(p,", "))
local o=zout() print("cost",o.LifeCost,"leech",o.LifeLeechGainRate,"cycle s",o.AverageBurstDamage/zcycle(1.0)(o),"burst s",o.AverageBurstDamage/o.TotalDPS)
local t={} for id in pairs(build.spec.allocNodes) do if not a0[id] then t[#t+1]=id end end print("IDS",table.concat(t," "))
''')
