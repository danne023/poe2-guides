OK="Rarity: RARE\nOK\nOrnate Knife\nQuality: 20\nImplicits: 0\n150% increased Physical Damage\nAdds 25 to 42 Physical Damage\n+4 to Level of all Melee Skills\n+3% to Critical Hit Chance"
PP=OK:gsub("Ornate Knife","Plate Piercer"):gsub("OK","PP",1)
CQ=OK:gsub("Ornate Knife","Cinquedea"):gsub("OK","CQ",1)
SK=OK:gsub("Ornate Knife","Spectral Kris"):gsub("OK","SK",1)
MD=OK:gsub("Ornate Knife","Midnight Dirk"):gsub("OK","MD",1)
HD=OK:gsub("Ornate Knife","Honed Dagger"):gsub("OK","HD",1)
HEL="Rarity: RARE\nH\nSoaring Mask\nQuality: 20\n120% increased Evasion and Energy Shield\n+45 to maximum Energy Shield\n+100 to maximum Life\n+35% to Cold Resistance\n+35% to Lightning Resistance\n38% increased Critical Hit Chance"
BOD="Rarity: RARE\nB\nAssassin Garb\nQuality: 20\n140% increased Evasion and Energy Shield\n+75 to maximum Energy Shield\n+120 to maximum Life\n+35% to Fire Resistance\n+30% to Cold Resistance\n+50 to Spirit"
GLO="Rarity: RARE\nG\nElegant Wraps\nQuality: 20\n60% increased Evasion and Energy Shield\nAdds 12 to 20 Physical Damage to Attacks\n+2 to Level of all Melee Skills\n+90 to maximum Life\n+35% to Lightning Resistance"
AMU="Rarity: RARE\nA\nSolar Amulet\nImplicits: 1\n+12 to Spirit\n+3 to Level of all Melee Skills\n+45 to Spirit\n+80 to maximum Life\n35% increased Critical Damage Bonus"
BEL="Rarity: RARE\nBe\nFine Belt\n+120 to maximum Life\n+35% to Fire Resistance\n+35 to Strength"
BOO="Rarity: RARE\nBo\nCharmed Shoes\nQuality: 20\n100% increased Evasion and Energy Shield\n+45 to maximum Energy Shield\n35% increased Movement Speed\n+90 to maximum Life\n+38% to Fire Resistance\n+38% to Lightning Resistance"
RI1="Rarity: RARE\nR\nAmethyst Ring\nImplicits: 1\n+13% to Chaos Resistance\nAdds 9 to 15 Physical Damage to Attacks\n+35% to Cold Resistance\n+60 to maximum Life\n6% increased Attack Speed"
RI2=RI1:gsub("\nR\n","\nR2\n")
function dset(d1,d2,o) o=o or {} local it={["Weapon 1"]=d1,["Weapon 2"]=d2,["Helmet"]=HEL,["Body Armour"]=BOD,["Gloves"]=GLO,["Boots"]=BOO,["Ring 1"]=RI1,["Ring 2"]=RI2,["Amulet"]=AMU,["Belt"]=BEL}
 for k,v in pairs(o.items or {}) do it[k]=v end
 local c={enemyIsBoss="Pinnacle",enemyDistance=10,conditionEnemyRareOrUnique=true,conditionStealthBrokenRecently=true} for k,v in pairs(o.cfg or {}) do c[k]=v end
 ssetup{asc="Assassin",level=o.level or 92,items=it,skills=o.skills or {"Shadow Assault 20/20  1"},cfg=c,ascn=o.ascn or {"Reaper's Touch"}} end
function dl(t) local o=zout() print("Z",t,"avg",math.floor(o.AverageDamage or 0),"spd",string.format("%.2f",o.Speed or 0),"dps",math.floor(o.TotalDPS or 0),"crit",string.format("%.1f",o.CritChance or 0),"cm",o.CritMultiplier,"life",o.Life,"es",o.EnergyShield,"ev",o.Evasion,"sp",o.Spirit,"ehp",math.floor(o.TotalEHP or 0)) return o end
