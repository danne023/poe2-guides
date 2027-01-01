exec(open('/home/claude/pob2/m.py').read())
import json
for n in('evis','blood'):L.globals()['ID_'+n]=L.table_from(json.load(open(f'/home/claude/pob2/pageids_{n}.json')))
L.execute('''
BP="Rarity: UNIQUE\\nBlood Price\\nFierce Greathelm\\nQuality: 20\\n90% increased Armour\\n+200 to maximum Life\\nAttacks gain added Physical damage equal to 17% of their Life Cost\\nEnemies in your Presence have at least 10% of Life Reserved\\nBlood Magic"
KAR="+200 to maximum Life\\nAttacks gain added Physical damage equal to 15% of their Life Cost"
VA="" local rare=GEAR["Helmet"]
local V="Close Combat II;Heightened Charges;Vampirism;Heavy Swing;Brutality II" local M="Close Combat II;Heightened Charges;Vampirism;Heavy Swing;Momentum" local H="Close Combat II;Heightened Charges;Heft;Heavy Swing;Brutality II"
for _,c in ipairs{{"Eviscerate page route, old gems",GS,rare,"",ID_evis,M},{"Eviscerate page route, new gems",GS,rare,"",ID_evis,V},{"Eviscerate page route, all-damage gems",GS,rare,"",ID_evis,H},{"Blood page route, base helmet",SE,(zrune(BP,1)),KAR,ID_blood,H},{"Blood page route",SE,(zrune(BP,3)),KAR,ID_blood,H},{"Blood page route, not leeching",SE:gsub("\\n25%% increased Attack Speed while Leeching",""),(zrune(BP,3)),KAR,ID_blood,H},{"Blood on Eviscerate route",SE,(zrune(BP,3)),KAR,ID_evis,H}} do
 GEAR["Helmet"]=c[3] zfull(c[2],RBOOT) build.configTab.input.customMods=c[4] build.configTab:BuildModList()
 zclear() local s="Eviscerate 20/0  1" for g in c[6]:gmatch("[^;]+") do s=s.."\\n"..g.." 1/0  1" end build.skillsTab:PasteSocketGroup(s) build.mainSocketGroup=1 zframe()
 local m=zids(c[5]) m=zids(c[5]) zoff(c[2]) zrep(c[1].." miss"..m,1.0) local o=zout() print("     mana cost",o.ManaCost,"of",o.Mana,"life cost",o.LifeCost,"leech/s",o.LifeLeechGainRate,"cycle",o.AverageBurstDamage/zcycle(1.0)(o)) end
''')
