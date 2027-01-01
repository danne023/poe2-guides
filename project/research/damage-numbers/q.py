exec(open('/home/claude/pob2/m.py').read())
src=open('/home/claude/pob2/p1.3.log').read();ids=[int(x) for x in src.split('IDS')[1].split()]
L.globals().EXTRA=L.table_from(ids)
L.execute('''
BP="Rarity: UNIQUE\\nBlood Price\\nFierce Greathelm\\nQuality: 20\\n90% increased Armour\\n+200 to maximum Life\\nAttacks gain added Physical damage equal to 17% of their Life Cost\\nEnemies in your Presence have at least 10% of Life Reserved\\nBlood Magic"
KAR="+200 to maximum Life\\nAttacks gain added Physical damage equal to 15% of their Life Cost"
local rare=GEAR["Helmet"] local SL=SE:gsub("320%%","260%%"):gsub("%+3 to","+2 to") local SN=SE:gsub("\\n25%% increased Attack Speed while Leeching","")
local G2=GS:gsub("120%% increased","150%% increased"):gsub("35 to 60","45 to 75"):gsub("%+3 to","+4 to")
for _,c in ipairs{{"new build",SE,(zrune(BP,3)),SE},{"low-roll Sable Edges",SL,(zrune(BP,3)),SL},{"Sable speed bonus never active",SN,(zrune(BP,3)),SN},{"greatswords, same everything",GS,(zrune(BP,3)),GS},{"greatswords, rare helmet",GS,rare,GS},{"mirror-class greatswords, rare helmet",G2,rare,G2},{"new build, only one sword",SE,(zrune(BP,3)),nil}} do
 GEAR["Helmet"]=c[3] zfull(c[2],RBOOT) build.configTab.input.customMods=KAR build.configTab:BuildModList() zids(FIRST) for _=1,3 do for _,id in ipairs(EXTRA) do local n=build.spec.nodes[id] if not n.alloc and n.path and #n.path<=2 then build.spec:AllocNode(n) end end end if c[4] then zoff(c[4]) else zframe() end
 local o=zout() local bh=o.AverageBurstHits local n=bh/(c[4] and 2 or 1) local Te=o.AverageBurstDamage/o.TotalDPS local AS=(1+n/5.8)/Te
 print(("%-40s pts %d DPS %.0f weapon %.0f EHP %d req %s/%s"):format(c[1],zpts(),o.AverageBurstDamage/(Te+.85/AS),build.itemsTab.items[build.itemsTab.slots["Weapon 1"].selItemId].weaponData[1].PhysicalDPS,o.TotalEHP,tostring(o.ReqStr),tostring(o.ReqDex))) end
''')
