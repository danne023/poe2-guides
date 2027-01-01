SC="Rarity: RARE\nSc\nRattling Sceptre\nQuality: 20\n+4 to Level of all Minion Skills\nAllies in your Presence deal 100% increased Damage\n40% increased Spirit"
function wsetup(skill,o) o=o or {}
 newBuild() zframe()
 build.spec:SelectClass(build.spec.tree.classNameMap.Witch) build.spec:SelectAscendClass(1) build.characterLevel=o.level or 90 build.characterLevelAutoMode=false
 zcfg("enemyIsBoss","Boss") for k,v in pairs(o.cfg or {}) do zcfg(k,v) end build.configTab:BuildModList()
 for slot,raw in pairs(o.items or {["Weapon 1"]=SC}) do zitem(raw) local id=build.itemsTab.itemOrderList[#build.itemsTab.itemOrderList] if build.itemsTab.slots[slot].selItemId~=id then build.itemsTab.slots[slot]:SetSelItemId(id) end end
 zclear() build.skillsTab:PasteSocketGroup(skill) build.mainSocketGroup=1 build.itemsTab:PopulateSlots() zframe() end
function mobj(o) return o.Minion and (o.Minion.CombinedDPS or 0) or 0 end
function wspec(name) local best for id,m in pairs(data.spectres) do if m.name==name then local gr=table.concat(m.skillList,","):find("Grenade") if name~="Vaal Guard" or gr then best=id end end end return best end
function wpick(obj) local g=build.skillsTab.socketGroupList[1].gemList[1] local bs,bv=1,0 for s=1,12 do g.skillMinionSkill=s g.skillMinionSkillCalcs=s zframe() if g.skillMinionSkill~=s then break end local v=obj(zout()) if v>bv then bs,bv=s,v end end g.skillMinionSkill=bs g.skillMinionSkillCalcs=bs zframe() return bv end
function wmain(o) return build.calcsTab.mainEnv.minion.mainSkill.activeEffect.grantedEffect.name end
