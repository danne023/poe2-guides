exec(open('/home/claude/pob2/pob.py').read())
for f in('lib','sl','dl'):L.execute(open(f'/home/claude/pob2/{f}.lua').read())
L.execute('''
local ok,e=pcall(function() dset(OK,PP) end) print(ok,e) dl("SA bare")
for i,s in ipairs(build.skillsTab.socketGroupList[1].displaySkillList or {}) do print("ds",i,s.activeEffect.grantedEffect.name) end
print(build.calcsTab.mainEnv.player.mainSkill.activeEffect.grantedEffect.id)
for _,t in ipairs{"Damage with Hits is Lucky","50% more Damage","+15% to Critical Hit Chance"} do dset(OK,PP,{cfg={customMods=t}}) dl(t) end
dset(OK,PP,{skills={"Blade of Night 20/20  1"}}) dl("BoN default") zstat("BladeOfNightPlayer",2) dl("BoN ambush") zstat("BladeOfNightPlayer",3) dl("BoN 3")
dset(OK,PP,{skills={"Shadow Extraction 20/20  1"}}) dl("SE")
dset(OK,PP,{skills={"Viper Strike 20/20  1"}}) dl("VS") print("poison",zout().PoisonDPS,zout().TotalPoisonDPS)
for _,x in ipairs{{"OK+OK",OK,OK:gsub("OK","O2",1)},{"PP+PP",PP,PP:gsub("PP","P2",1)},{"CQ+CQ",CQ,CQ:gsub("CQ","C2",1)},{"SK+SK",SK,SK:gsub("SK","S2",1)},{"MD+MD",MD,MD:gsub("MD","M2",1)},{"HD+HD",HD,HD:gsub("HD","H2",1)}} do dset(x[2],x[3]) dl(x[1]) dset(x[2],x[3],{cfg={customMods="Damage with Hits is Lucky"}}) dl(x[1].." lucky") end
''')
