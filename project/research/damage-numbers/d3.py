exec(open('/home/claude/pob2/pob.py').read())
for f in('lib','sl','dl'):L.execute(open(f'/home/claude/pob2/{f}.lua').read())
L.execute('''
function dash(b) local g=build.skillsTab.socketGroupList[1] g.mainActiveSkill=b and 2 or 1 g.mainActiveSkillCalcs=b and 2 or 1 zframe() end
DK="80% more Damage"
function go(sk,o) o=o or {} o.skills={sk,"Jagged Edge 20/0  1"} o.cfg=o.cfg or {} o.cfg.jaggedEdgeShards=o.cfg.jaggedEdgeShards or 21 o.cfg.customMods=o.cfg.customMods or DK dset(OK,PP,o) dash(true) end
go("Shadow Assault 20/20  1")
local function sup(tag) dl(tag) end sup("no supports")
function dobj(o) return (o.AverageDamage or 0)*(o.Speed or 0) end
local grp=build.skillsTab.socketGroupList[1] local base=dobj(zout()) local res={}
for id,g in pairs(data.gems) do local ge=g.grantedEffect if ge.support and not ge.unsupported then
 grp.gemList[2]={nameSpec=g.name,skillId=ge.id,gemId=id,level=1,quality=0,enabled=true,enableGlobal1=true,enableGlobal2=true,count=1,statSet={},statSetCalcs={},new=true}
 local ok=pcall(function() build.skillsTab:ProcessSocketGroup(grp) zframe() end) if ok then local v=dobj(zout())/base if v>1.02 then res[#res+1]={v,g.name,(g.tags and g.tags.lineage) and "LINEAGE" or ""} end end end end
table.sort(res,function(a,b) return a[1]>b[1] end) for i=1,math.min(45,#res) do print("S",string.format("%.2f",res[i][1]),res[i][2],res[i][3]) end
''')
