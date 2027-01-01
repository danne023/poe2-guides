exec(open('/home/claude/pob2/pob.py').read())
for f in('lib','sl','wl'):
    try:L.execute(open(f'/home/claude/pob2/{f}.lua').read())
    except Exception as e:print(f,str(e)[:200])
L.execute('''
BO="Rarity: UNIQUE\\nBones of Ullr\\nLattice Sandals\\n25% increased Reservation Efficiency of Skills which create Undead Minions"
SP="Rarity: RARE\\nSc\\nRattling Sceptre\\n"
local function lord() for id,n in pairs(build.spec.nodes) do if n.dn=="Lord of Horrors" and not n.alloc then build.spec:AllocNode(n) end end zframe() end
function cost(sk,name,lvl,spect) for k=0,2 do local it={["Weapon 1"]=SP} if k>0 then it.Boots=BO end
  wsetup(sk,{items=it,level=lvl or 60}) if spect then local g=build.skillsTab.socketGroupList[1].gemList[1] g.skillMinion=spect g.skillMinionCalcs=spect build.skillsTab:ProcessSocketGroup(build.skillsTab.socketGroupList[1]) zframe() end if k==2 then lord() end
  local o=zout() print(name,({"plain","boots","boots+lord"})[k+1],"Spirit",o.Spirit,"reserved",o.SpiritReserved,"dps",math.floor(mobj(o))) end end
cost("Skeletal Arsonist 6/0  1","arsonist g6 x1",22) cost("Raging Spirits 6/0  1","raging",22) cost("Ravenous Swarm 6/0  1","swarm",22)
local ok,e=pcall(function() cost("Spectre: Vaal Guard 11/0  1","guard",45,wspec("Vaal Guard")) end) print(ok,e)
''')
