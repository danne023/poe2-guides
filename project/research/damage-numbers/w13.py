exec(open('/home/claude/pob2/w12.py').read().split("for _,m in ipairs{{")[0]+"''')")
L.execute(r'''
local function scan(n,t,s) go("base",n,t,s) local o=zout() local b,ar,e,cd,sp=mobj(o),army(o),o.TotalEHP,o.Minion.Cooldown,o.Minion.Speed
 local f=build.calcsTab:GetMiscCalculator() local an={}
 for id,k in pairs(build.spec.nodes) do if k.type=="Notable" and not k.ascendancyName and not k.alloc and (k.recipe or true) then local txt=table.concat(k.sd or {}," / ") if txt:find("inion") or txt:find("llies") or txt:find("Spirit") or txt:find("Reserv") or txt:find("Presence") then local r=f({addNodes={[k]=true}}) if r.Minion then an[#an+1]={(army(r)/ar-1)*100,(r.TotalEHP/e-1)*100,(r.Minion.Speed/sp-1)*100,(r.Minion.Life/o.Minion.Life-1)*100,k.dn,txt,k.recipe and table.concat(k.recipe,"+") or "-",k.path and #k.path or 99} end end end end
 table.sort(an,function(x,y) return x[1]>y[1] end) for i=1,16 do local x=an[i] print("A",n,string.format("army %.1f ehp %.1f speed %.1f life %.1f",x[1],x[2],x[3],x[4]),x[5],x[6],x[7],"path",x[8]) end
 for id,k in pairs(build.spec.nodes) do if k.type=="Socket" and k.path and #k.path<=6 then print("S",id,#k.path) end end
 for id,k in pairs(build.spec.nodes) do if k.path and not k.alloc and not k.ascendancyName then local txt=table.concat(k.sd or {}," / ") if txt:find("Minions.*Speed") or txt:find("Minions.*Cooldown") or txt:find("Allies.*Speed") then print("SP",k.type,k.dn,txt,"path",#k.path) end end end
end
scan("Vaal Guard",VG,2)
''')
