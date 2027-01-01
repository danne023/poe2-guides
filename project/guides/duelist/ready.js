/* ready for harder maps */
const RD=[['r1','Fire, cold and lightning resistance are 75%','Swap rings, boots and belt for ones with the resistance you lack.'],
['r2','2,500 life or more','Get life on every piece of armour.'],
['r3','15,000 armour or more','Start with your body armour. It gives the most.'],
['r4','My body armour says \u201cArmour also applies to Elemental Damage\u201d','Look for that line on body armour, helmet and gloves.'],
['r5','I have Abundance from the third trial','Finish the third trial and choose Abundance. Healing can then go above your full life.'],
['r6','3,000 life and 20,000 armour','Improve your weakest piece first.']];
const PK=['b','e','s'];
const ready=()=>{const on=st.i>4;$('rdy').hidden=$('pick').hidden=!on;if(!on)return;

 PK.forEach((k,i)=>$('pk'+i).setAttribute('aria-pressed',(val('end')||'b')===k));
 const n=RD.findIndex(x=>!val(x[0])),a=n<0?2:n===5?1:0;
 $('rv').textContent=['Stay on easy maps for now','Ready for harder maps, not tier 15 yet','Ready for tier 15 maps'][a];
 $('rn').textContent=n<0?'Some bosses can still kill you in one hit, so keep dodging.':'Fix this next: '+RD[n][2];
 $('rb').className='a'+a;$('rb').innerHTML=RD.map(x=>`<i class="${val(x[0])?'on':''}"></i>`).join('');
 $('rl').innerHTML=RD.map(([id,x])=>`<li><label><input type="checkbox" id="${id}" ${val(id)?'checked':''}><span>${x}</span></label></li>`).join('')};
$('rl').onchange=e=>{const id=e.target.id;put(id,e.target.checked);ready();$(id).focus()};
PK.forEach((k,i)=>$('pk'+i).onclick=()=>{if((val('end')||'b')===k)return;put('end',k);last=null;draw();$('pk'+i).focus()});
