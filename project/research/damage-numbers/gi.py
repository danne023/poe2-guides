from pob import L
import re,json
L.execute(open('/home/claude/pob2/lib.lua').read())
s=open('/home/claude/v4/stages.js').read()+open('/home/claude/v4/evis7.js').read()
gc=json.load(open('/home/claude/tree/gc.json'))
used={n for n in gc if re.search(r"'"+re.escape(n).replace("'",".{1,6}")+r"(\||')",s)}
W=['Brutality I','Prolonged Duration I','Unleash','Magnified Area I','Multishot I','Last Gasp','Rapid Attacks I','Fire Attunement','Minion Splash I','Feeding Frenzy I','Multishot II','Elemental Armament I','Meat Shield I','Meat Shield II','Rapid Casting I','Rapid Casting II','Muster','Brutality II','Feeding Frenzy II','Concentrated Area','Bleed III','Rage III','Heavy Swing','Heft','Shock','Overamplification','Elemental Penetration','Danse Macabre','Magnified Area II','Cooldown Recovery II','Commandment','Bidding II','Sacrificial Lamb I','Heightened Curse','Efficiency I']
used|=set(W)
L.globals().U=L.table_from(sorted(used))
L.execute('''newBuild() for _,w in ipairs(U) do for id,g in pairs(data.gems) do if g.name==w then local ge=g.grantedEffect local st={} for _,ss in ipairs(ge.statSets or {}) do for _,c in ipairs(ss.constantStats or {}) do st[#st+1]=c[1].."="..c[2] end end print("#",w,"::",(ge.description or ""):sub(1,190),"::",table.concat(st,"; ")) break end end end
for _,w in ipairs{"Perforate","Rending Dash","Bloodied Blade","Engage","Skewer","Blood Rage","Sandblast","Gladiator's Prowess","Eviscerate","Infernal Cry","Slicing Winds","Intimidate","Combat Frenzy","Berserk","Herald of Blood","Unearth","Contagion","Flame Wall","Pain Offering","Raging Spirits","Ravenous Swarm","Convalescence","Vulnerability","Fireball","Skeletal Arsonist","Skeletal Storm Mage","Skeletal Cleric"} do for id,g in pairs(data.gems) do if g.name==w and g.Tier then print("@",w,g.Tier,(g.grantedEffect.description or ""):sub(1,420)) break end end end''')
