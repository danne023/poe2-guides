exec(open('/home/claude/pob2/m.py').read())
L.execute('''
BP="Rarity: UNIQUE\\nBlood Price\\nFierce Greathelm\\nQuality: 20\\n90% increased Armour\\n+200 to maximum Life\\nAttacks gain added Physical damage equal to 17% of their Life Cost\\nEnemies in your Presence have at least 10% of Life Reserved\\nBlood Magic"
print("rune variants of Blood Price:") for i=1,4 do local r,it=zrune(BP,i) print(i,it.baseName,it.armourData and it.armourData.Armour,it.requirements and it.requirements.level) end
KAR="+200 to maximum Life\\nAttacks gain added Physical damage equal to 15% of their Life Cost"
function zcost(tag) local o=zout() print(("   %s cost mana %s life %s | leech life/s %s inst %s maxrate %s | regen %s | mana %s | hits/s"):format(tag,tostring(o.ManaCost),tostring(o.LifeCost),tostring(o.LifeLeechGainRate or o.LifeLeechRate),tostring(o.LifeLeechGainPerHit),tostring(o.MaxLifeLeechRate),tostring(o.LifeRegenRecovery),tostring(o.Mana))) end
local rare=GEAR["Helmet"]
for _,c in ipairs{{"Greatswords",GS,rare,""},{"Greatswords + Blood Price + Karui",GS,(zrune(BP,2)),KAR},{"Sable",SE,rare,""},{"Sable + Karui",SE,rare,KAR},{"Sable + Blood Price",SE,(zrune(BP,2)),""},{"Sable + Blood Price + Karui",SE,(zrune(BP,2)),KAR}} do
 GEAR["Helmet"]=c[3] zfull(c[2],RBOOT) build.configTab.input.customMods=c[4] build.configTab:BuildModList() zids(IDS) zoff(c[2]) zrep(c[1],1.0) zcost("") end
for _,m in ipairs(build.itemsTab.items[build.itemsTab.slots["Helmet"].selItemId].explicitModLines) do if m.extra then print("UNPARSED",m.line) end end
''')
