exec(open('/home/claude/pob2/w8.py').read().split("if __name__")[0])
L.execute(r'''
VG={"Brutality II","Feeding Frenzy II","Muster","Concentrated Area","Heft"}
PH={"Heavy Swing","Brutality II","Rage III","Feeding Frenzy II","Muster"}
function S(n,t) return "Spectre: "..n.." 20/0  1\n"..table.concat(t," 1/0  1\n").." 1/0  1" end
function army(o) return mobj(o)*o.Spirit/math.max(1,o.SpiritReserved) end
function go(tag,n,t,sel,items,mods) local keep=IT if items then IT=setmetatable({},{__index=keep}) local x={} for k,v in pairs(keep) do x[k]=v end for k,v in pairs(items) do x[k]=v end IT=x end
 wall(S(n,t),sel) IT=keep if mods then zcfg("customMods",mods) build.configTab:BuildModList() zframe() end local o=zout() print("R",n,tag,string.format("per %.0f army %.0f",mobj(o),army(o)),"spd",o.Minion.Speed,"cd",o.Minion.Cooldown,"hit",math.floor(o.Minion.AverageDamage or 0),"spirit",o.SpiritReserved,o.Spirit,"ES",o.EnergyShield,"EHP",math.floor(o.TotalEHP),"mlife",o.Minion.Life,"mv",o.Minion.EffectiveMovementSpeedMod or o.Minion.MovementSpeedMod,"lvl",wmain()) return o end
local function rep(t,a,b) local r={} for _,x in ipairs(t) do r[#r+1]=x==a and b or x end return r end
for _,m in ipairs{{"Vaal Guard",VG,2,"Heft"},{"Plague Harvester",PH,1,"Heavy Swing"}} do local n,t,s=m[1],m[2],m[3] go("base",n,t,s)
 for _,x in ipairs{"Rapid Attacks II","Minion Mastery","Impale","Heavy Swing","Heft","Multishot II","Bleed III","Magnified Area II","Close Combat II"} do for _,rm in ipairs{t[1],m[4],t[4],t[5]} do if x~=rm then local has=false for _,q in ipairs(t) do if q==x then has=true end end if not has then go(rm.." -> "..x,n,rep(t,rm,x),s) end end end end
end''')
