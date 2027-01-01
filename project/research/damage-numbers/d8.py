exec(open('/home/claude/pob2/pob.py').read())
for f in('lib','sl','dl'):L.execute(open(f'/home/claude/pob2/{f}.lua').read())
L.execute(r'''
function dash(b) local g=build.skillsTab.socketGroupList[1] g.mainActiveSkill=b and 2 or 1 g.mainActiveSkillCalcs=b and 2 or 1 zframe() end
K2=SK:gsub("SK","K2",1)
SA="Shadow Assault 20/20  1\nAncestral Crescendo 1/0  1\nClose Combat II 1/0  1\nConcentrated Area 1/0  1\nBrutality II 1/0  1\nHeavy Swing 1/0  1"
dset(SK,K2,{skills={SA,"Jagged Edge 20/0  1","Ghost Dance 20/0  1","Grim Bargain 20/0  1"},cfg={jaggedEdgeShards=21,customMods="109% more Damage",conditionEnemyBlinded=true,conditionHitRecently=true,conditionCritRecently=true}}) dash(true)
local E0,D0
function OB(o) return (o.AverageDamage*o.Speed)*(o.TotalEHP or 1)^0.6 end
dl("start")
for _,w in ipairs{"Nimble Hands","From the Shadows","Mindful Awareness","Weak Points","Concussive Attack","Distracted Target","Conservative Casting","A Debt to Darkness","Dissimulation","Deceptive Coin","Silent Steps","Honed Blade","Spectral Ward"} do local c=znote(w) print("F",w,c,zpts()) end
dl("forced")
ZBAN={["Crushing Verdict"]=true,["Careful Planning"]=true,["Immaterial"]=true,["Proficiency"]=true,["Prospero's Pact"]=true}
local n=zgreedy(113,OB,7) print("G",table.concat(n,", ")) dl("tree")
-- value per notable: remove test
local f=build.calcsTab:GetMiscCalculator() local b=OB(f({})) local bd=zout().AverageDamage*zout().Speed
for id,nd in pairs(build.spec.allocNodes) do if (nd.type=="Notable" or nd.type=="Keystone") and not nd.ascendancyName then local o=f({removeNodes={[nd]=true}}) print("V",string.format("%5.1f%% dmg %5.1f%% all",(1-o.AverageDamage*o.Speed/bd)*100,(1-OB(o)/b)*100),nd.dn) end end
print("MANA",zout().Mana,zout().ManaRegen,zout().ManaCost,zout().ManaPerSecondCost,zout().Str,zout().Dex,zout().Int,"acc",zout().AccuracyHitChance,"res",zout().FireResist,zout().ColdResist,zout().LightningResist,zout().ChaosResist,"Deflect",zout().DeflectChance,"evade",zout().EvadeChance)
for id,nd in pairs(build.spec.allocNodes) do if (nd.type=="Notable" or nd.type=="Keystone") then print("N",nd.dn,"|",table.concat(nd.sd or {}," / ")) end end
local t={} for id,nd in pairs(build.spec.allocNodes) do if nd.type~="ClassStart" and nd.type~="AscendClassStart" and not nd.ascendancyName then t[#t+1]=id end end print("IDS",table.concat(t," "))
''')
