/* Duelist data for the build window */
const DROP={1:['Engage','Parry'],2:['Intimidate'],5:['Skewer'],6:['Bloodied Blade']};
const GONE={e:['Perforate','Bloodied Blade','Skewer','Blood Rage','Herald of Blood'],s:['Perforate','Bloodied Blade','Skewer','Blood Rage','Herald of Blood','Berserk']};
const EXTRA=i=>[['Parry',1,0,0],['Intimidate',6,0,1],['Combat Frenzy',40,3,9],['Berserk',58,4,9],['Slicing Winds',1,5,9,1]].filter(x=>i>=x[2]&&i<=x[3]&&(!x[4]||ekey2(i)!=='b')&&!(GONE[ekey2(i)]||[]).includes(x[0]));
const ON=['Herald of Blood','Combat Frenzy','Berserk'];
const SLOT={Perforate:0,Engage:0,'Bloodied Blade':1,'Gladiator\u2019s Prowess':1,Eviscerate:1,'Rending Dash':2,Parry:2,'Blood Rage':3,'Slicing Winds':3,Skewer:4,Intimidate:4,'Infernal Cry':4,Sandblast:5};
Object.assign(SKI,{Parry:'Block a hit with it. It comes free with some one-handed swords.'});
Object.assign(SK,{'Combat Frenzy':'spear',Berserk:'rage'});
const CAPT='What each skill does, which key it goes on, and which gems to put in it.';
const SETS=x=>`<h2>Your weapon sets</h2><ol>${x.map(([a,b],i)=>`<li>${upSword(/^Two|and any/.test(b)?2:1)}<b>Set ${i+1}: ${a}</b><span>${b.replace(/\. Mastery/,'<br>Mastery')}</span></li>`).join('')}</ol>`;
const wearOf=i=>bld()&&st.i>4&&BW[i]||(i||!swords[st.i]?wear[i]:[wear[0][0],(b=>`${b[0]}, from level ${b[1]}. Highest physical damage wins`)(swords[st.i].filter(x=>x[1]<=Math.max(lv,stages[st.i].l)).pop()||swords[st.i][0]),wear[0][2]]);
const UNIQ=[
{n:'Greentusk',s:0,st:5,e:['e','s'],l:10,b:'Sanctuary Sword',d:'With it, Engage gives Frenzy Charges without blocking first.',p:'It cost about 20 Exalted Orbs in mid December.'},
{n:'Sable Edge',s:0,st:5,e:['s'],l:65,b:'Covetous Blade',d:'You need two. They heal you as you hit. Look for high physical damage and +3 melee levels.',p:'Prices move a lot. Sites showed about 14 Chaos Orbs, or 117 Exalted Orbs, in late December.'},
{n:'Blood Price',s:2,st:5,e:['s'],l:51,b:'Fierce Greathelm',d:'Skills cost life instead of mana, and it gives about 200 life. Needs 73 Strength.',p:'Check the price in the Market.'}];
const lifeMin=()=>lv<33?30:lv<46?50:lv<65?70:80;
const RES='<b>Missing a resistance?</b> Use an Essence on a blue item: Insulation adds fire, Thawing adds cold, Grounding adds lightning.';
const RARE=i=>{if(bld()&&st.i>4&&(i===0||i===2))return null;const L2=lifeMin(),me=base.filter(b=>b[1]<=lv).sort((a,b)=>b[2]-a[2])[0],nx=base.filter(b=>b[1]>lv&&b[2]>me[2]).sort((a,b)=>a[1]-b[1])[0],T2=[0,0,0,0,300,500,550][st.i],ms=lv<16?10:lv<33?15:lv<46?20:lv<65?25:30;
 return[{t:`Best sword type at level ${lv}: ${me[0]}`,d:`It has the most base damage you can use now.${nx?` The next better one is <b>${nx[0]}</b> at level ${nx[1]}.`:''}`,c:`<b>Make a plain one strong.</b> Orb of Transmutation, then Orb of Augmentation. If you got physical damage, finish with ${lv<54?'a Lesser Essence of Abrasion':'a Greater Essence of Abrasion'} or a Regal Orb.${T2?` Aim for ${T2} damage per second.`:''}`,m:`search <b>${me[0]}</b>${T2?`, set physical damage per second to at least ${T2}`:' and pick the highest physical damage you can afford'}`},
 {t:'A body armour with lots of armour',d:'Take the plate kind that needs only Strength. It has the most armour.',c:RES,m:`pick body armour, add maximum life ${L2} or more`},
 {t:'A helmet with armour, life and resistance',d:'Take the kind that needs only Strength.',c:RES,m:`pick helmets, add maximum life ${L2} or more and the resistance you lack`},
 {t:'Gloves with life',d:`${lv<60?'Life first. Added physical damage is a bonus.':'Look for mana leech too. Your skills use a lot of mana.'}`,c:RES,m:`pick gloves, add maximum life ${L2} or more`},
 {t:`Boots with ${ms}% movement speed`,d:`${ms}% is the best you can find around level ${lv}. Speed first, then life and resistance.`,c:RES,m:`pick boots, add movement speed ${ms}% or more`},
 {t:'Two rings',d:'An Iron Ring already adds physical damage. If your resistances are low, take rings with resistance instead.',c:'<b>Early game:</b> use your first Orb of Transmutation on a ring or weapon, not on armour.',m:'pick rings, add the resistance you lack or physical damage to attacks'},
 {t:'An amulet',d:`${lv<41?'Life or Strength is great now.':'Melee skill levels is the best line, then life and Strength.'}`,m:`pick amulets, add ${lv<41?'maximum life or Strength':'level of all melee skills'}`},
 {t:'A belt with life',d:'Life first, then Strength and resistances.',c:RES,m:`pick belts, add maximum life ${L2} or more`},
 {t:'Charms',d:`They work by themselves in danger. ${lv<12?'Thawing Charm (stops freezing) starts at level 12.':lv<18?'You can use a Thawing Charm now. It stops freezing. Staunching (stops bleeding) starts at level 18.':lv<24?'You can use Thawing (stops freezing) and Staunching (stops bleeding) now.':'You can use Thawing (stops freezing), Staunching (stops bleeding) and Antidote (stops poison) now.'}`,m:'type <b>Thawing Charm</b>'}][i]};
