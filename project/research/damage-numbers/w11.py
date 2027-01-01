from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read());L.execute(open('/home/claude/pob2/wl.lua').read())
L.execute('''
local function t(tag,sk,sup) wsetup(sk.." 20/0  1\\n"..table.concat(sup," 1/0  1\\n").." 1/0  1") for s=1,8 do local g=build.skillsTab.socketGroupList[1].gemList[1] g.skillMinionSkill=s g.skillMinionSkillCalcs=s zframe() if g.skillMinionSkill~=s then break end local ok,n=pcall(wmain) local o=zout().Minion or {} print("W",tag,s,ok and n,"dps",math.floor(o.CombinedDPS or 0),"avg",math.floor(o.AverageDamage or 0),"spd",o.Speed,"cd",o.Cooldown) end end
local ST={"Bidding II","Elemental Penetration","Feeding Frenzy II","Muster","Shock"}
t("storm","Skeletal Storm Mage",ST) t("storm+Cmd","Skeletal Storm Mage",{"Bidding II","Elemental Penetration","Feeding Frenzy II","Muster","Commandment"})
''')
