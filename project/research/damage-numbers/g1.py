import sys
from pob import L
L.execute(open('/home/claude/pob2/lib.lua').read())
L.globals().WHICH=sys.argv[1]
L.execute('''
local J={}
if WHICH=="w" then
 for _,x in ipairs{{"Rare Greatsword x1",GS,{}},{"Makoto x2",MK,{gb=1,dual=1}},{"Sable Edge x2",SE,{gb=1,dual=1}},{"Redbeak runeforged x2",(zrune(RB,2)),{dual=1,cfg={conditionLowLife=true}}},{"Hiltless runeforged x2 (no blood bonus)",(zrune(HL,2)),{gb=1,dual=1}},{"Rare Messer x2",R1,{dual=1}},{"Oro x2",OR,{gb=1,dual=1}},{"Oro runeforged x2",(zrune(OR,2)),{gb=1,dual=1}}} do local ok,e=pcall(zrun,x[1],x[2],"Eviscerate",x[3]) if not ok then print("ERR",x[1],e) end end
else
 for _,s in ipairs{"Perforate","Cyclone","Charged Slash","Worldcutter","Rain of Steel","Blade Plunge","Earthrend","Seething Metal","Haemorrhage","Skewer","Gladiator's Prowess","Sand Scour","Bloodied Blade","Engage","Sandblast","Guillotine","Rending Dash","Blade Conduit"} do local ok,e=pcall(zrun,"Rare Greatsword x2",GS,s,{gb=1,dual=1}) if not ok then print("ERR",s,e) end end
end
''')
