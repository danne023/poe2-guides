from pob import L
print(L.eval('build~=nil'),L.eval('launch and launch.versionNumber'))
L.execute('''newBuild()
for _, base in ipairs({ "Greatsword"}) do build.itemsTab:CreateDisplayItemFromRaw("New Item\\n" .. base) build.itemsTab:AddDisplayItem() end
build.skillsTab:PasteSocketGroup("Eviscerate 20/0  1")
runCallback("OnFrame")
local o=build.calcsTab.mainOutput
print(o.TotalDPS,o.AverageBurstDamage,o.AverageBurstHits,o.Speed)''')
