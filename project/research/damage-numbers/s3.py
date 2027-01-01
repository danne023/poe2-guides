from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read());L.execute(open('/home/claude/pob2/sl.lua').read())
L.execute('''
ssetup{asc="Infiltrator",items=SIT,skills={"Concussive Trap 20/0  1"},cfg=CF}
for id,n in pairs(build.spec.nodes) do if n.ascendancyName=="Infiltrator" then local k={} for _,u in ipairs(n.linkedId or {}) do local m=build.spec.nodes[u] k[#k+1]=m and m.dn or u end print("ZA",n.dn,n.type,table.concat(n.sd or {}," / "):sub(1,160),"->",table.concat(k,", ")) end end
sline("base")
local t={"Flow Like Water","Flow State","Concussive Attack","Dizzying Sweep","Tenfold Attacks","Killer Instinct","Essence of the Storm","Engineering Enigma","Catalytic Trigger","Specialty Sapper","Thin Ice","Heavy Frost","Clever Construction","Explosives Expert","Devastating Devices","Prospero's Pact","Careful Planning","Mechanical Genius","Vivisection","Torturer's Thrill","Shuriken","Lasting Anguish","Spectral Ward","Shimmering","Step Like Mist","Mindful Awareness","Beastial Skin","Moment of Truth","Weak Points","Assassinate","Nimble Hands","Essence of the Mountain","Deep Freeze","Biting Frost","Brain Freeze","Shattering","Blinding Strike","The Soul Meridian","Deep Trance","Mystic Stance","Material Solidification","Honed Blade","Conservative Casting","Distracted Target","A Debt to Darkness","Teachings of the Brotherhood","Silent Steps","Throatseeker","Throatseeker "}
for _,w in ipairs(t) do for id,n in pairs(build.spec.nodes) do if n.dn and n.dn:gsub("%s+$","")==w and not n.ascendancyName and (n.type=="Notable" or n.type=="Keystone") then print("ZN",w,id,n.x and math.floor(n.x),n.y and math.floor(n.y),"dist",n.path and #n.path,table.concat(n.sd or {}," / ")) end end end
''')
