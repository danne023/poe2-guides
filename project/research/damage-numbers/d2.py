exec(open('/home/claude/pob2/pob.py').read())
for f in('lib','sl','dl'):L.execute(open(f'/home/claude/pob2/{f}.lua').read())
L.execute('''
dset(OK,PP) local g=build.skillsTab.socketGroupList[1] g.mainActiveSkill=2 g.mainActiveSkillCalcs=2 zframe()
local ae=build.calcsTab.mainEnv.player.mainSkill.activeEffect print(ae.grantedEffect.id,ae.grantedEffect.name) dl("dash")
for k,v in pairs(ae.grantedEffect.levels[20]) do print("L20",k,tostring(v)) end
function dash(b) g=build.skillsTab.socketGroupList[1] g.mainActiveSkill=b and 2 or 1 g.mainActiveSkillCalcs=b and 2 or 1 zframe() end
local J={[0]="none",[21]="21 shards"}
for s,n in pairs(J) do dset(OK,PP,{skills={"Shadow Assault 20/20  1","Jagged Edge 20/0  1"},cfg={jaggedEdgeShards=s}}) dl("strike JE "..n) dash(true) dl("dash JE "..n) end
print(build.calcsTab.mainOutput.TotalDPS)
''')
