exec(open('/home/claude/pob2/pob.py').read())
for f in('lib','sl','dl'):L.execute(open(f'/home/claude/pob2/{f}.lua').read())
L.execute(r'''
dset(SK,OK)
local W={"Nimble Hands","Mindful Awareness","Shadewalk","From the Shadows","Eye for Trouble","Weak Points","Concussive Attack","Flow Like Water","Killer Instinct","Tenfold Attacks","Stylebender","Conservative Casting","Siphon","Silent Steps","Oath of the Brotherhood","A Debt to Darkness","Dissimulation","Deceptive Coin","Honed Blade","Spectral Ward","Deep Trance","The Soul Meridian","The Hollowkeeper","Everlasting Glory","Thrill of the Fight","Torturer's Thrill","Perandus Heirloom","Vivisection","Shuriken","Distracted Target","Teachings of the Brotherhood","Prospero's Due","Blinding Strike","Dizzying Sweep","Subterfuge Mask","Material Solidification","Crushing Verdict","Whispers from the Dark","Substitution","Glorious Anticipation","Agile Succession","Proficiency"}
for _,w in ipairs(W) do local f=false for id,n in pairs(build.spec.nodes) do if n.dn and n.dn:gsub("%s+$","")==w and not n.ascendancyName and (n.type=="Notable" or n.type=="Keystone") then f=true print("T",w,n.path and #n.path or -1,id,table.concat(n.sd or {}," / ")) end end if not f then print("T?",w) end end
''')
