exec(open('/home/claude/pob2/pob.py').read())
for f in('lib','sl','dl'):L.execute(open(f'/home/claude/pob2/{f}.lua').read())
L.execute(r'''
function dash(b) local g=build.skillsTab.socketGroupList[1] g.mainActiveSkill=b and 2 or 1 g.mainActiveSkillCalcs=b and 2 or 1 zframe() end
GLO=GLO:gsub("%+90 to maximum Life","+90 to maximum Life\n+400 to Accuracy Rating") RI2=RI2:gsub("%+60 to maximum Life","+60 to maximum Life\n+350 to Accuracy Rating")
LK="\nAttack Damage is Lucky if you've Blocked in the past 10 seconds"
local function sk(l) return "Shadow Assault 20/20  1\n"..table.concat(l," 1/0  1\n").." 1/0  1" end
function run(d1,d2,l,je,lk,dk,ex) dset(d1,d2,{skills={sk(l),"Jagged Edge 20/0  1"},cfg={conditionBlockedRecently=lk,jaggedEdgeShards=je,customMods=("%d%% more Damage"):format(dk or 80)..(lk and LK or "")..(ex or "")}}) dash(true) local o=zout() return o.AverageDamage*2,o.Speed end
local B={"Ancestral Crescendo","Close Combat II","Concentrated Area","Brutality II","Heavy Swing"}
local H={"Ancestral Crescendo","Close Combat II","Concentrated Area","Brutality II","Heft"}
local R={"Ancestral Crescendo","Close Combat II","Concentrated Area","Brutality II","Rapid Attacks II"}
for n,l in pairs{HeavySwing=B,Heft=H,Rapid=R} do for _,lk in ipairs{false,true} do for _,je in ipairs{0,21} do local a,s=run(OK,OK:gsub("OK","O2",1),l,je,lk) print("OKx2",n,"lucky",lk,"JE",je,math.floor(a),string.format("%.2f",s),"=",math.floor(a*s)) end end end
for _,x in ipairs{{"Ornate",OK,"OK",true},{"Honed",HD,"HD",false},{"Spectral Kris",SK,"SK",false},{"Plate Piercer",PP,"PP",false},{"Midnight Dirk",MD,"MD",false},{"Cinquedea",CQ,"CQ",false}} do for _,je in ipairs{0,21} do for n,l in pairs{HeavySwing=B,Heft=H,Rapid=R} do local dk=x[1]=="Spectral Kris" and 80+12*2.4*1 or 80 local a,s=run(x[2],x[2]:gsub(x[3],"Q2",1),l,je,x[4],dk) print("W",x[1],"JE",je,n,"=",math.floor(a*s)) end end end
''')
