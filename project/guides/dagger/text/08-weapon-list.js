const base=[...new Map(swords.flat().map(x=>[x[0],[x[0],x[1],x[2]]])).values(),['Moon Dagger',20,24],['Bloodletting Dagger',39,39.9],['Parrying Dagger',54,56.7],['Charged Dirk',58,50],['Cinquedea',61,53],['Midnight Dirk',74,60],['Plate Piercer',75,68]].sort((a,b)=>a[1]-b[1]);
const ch=(k,o)=>`<div class="ch">${o.map(x=>`<button type="button" data-c="${k}" data-v="${x}" aria-pressed="${val(k)===x}">${x}</button>`).join('')}</div>`;
const Q=(t,h)=>`<fieldset><legend>${t}</legend>${h}</fieldset>`;
const nums=a=>`<div class="f" style="margin:0">${a.map(([k,t])=>`<label>${t}<input data-n="${k}" type="number" step="any" value="${val(k)??''}"></label>`).join('')}</div>`;
const form=()=>{
 $('cf').innerHTML=`<h3>Check my character</h3><p>Level ${lv}. Skip anything you don\u2019t know.</p>`
 +Q('Which dagger do you use? If you have two types, choose the weaker one.',`<select id="cs"><option value="">Not sure</option>${base.map(b=>`<option${val('c-sw')===b[0]?' selected':''}>${b[0]}</option>`).join('')}<option${val('c-sw')==='No dagger yet'?' selected':''}>No dagger yet</option></select><p style="font-size:16px;margin-top:5px">The base name is the last line of the dagger\u2019s name.</p>`)
 +Q('Do you have a dagger in each hand?',ch('c-dg',['Yes','No']))
 +(lv<6?'':Q(`How many support gems are on ${mainSkill()}?`,ch('c-su',['0','1','2','3','4','5'])))
 +(lv>=22?Q('Do you have Bloodstalker?',ch('c-ba',['Yes','No'])):'')+(lv>=38?Q('Do you have Dark Fortune?',ch('c-mm',['Yes','No'])):'')+(lv>=45?Q('Is Impale on Blade of Night?',ch('c-im',['Yes','No'])):'')+(lv>=12?Q('Is Jagged Edge switched on?',ch('c-je',['Yes','No'])):'')
 +Q('Your resistances, from the character sheet',nums([['g-fire','Fire %'],['g-cold','Cold %'],['g-light','Lightning %']]))
 +(lv>=41?Q('Your defences',nums([['c-li','Life'],['c-es','Energy shield'],['c-ev','Evasion']])):'')
 +Q('What feels worst?',ch('c-fe',probs.map(p=>p[0]).concat('Nothing')))
 +'<div class="row"><button type="button" class="btn dk" id="cg">Show what to fix</button><button class="btn" style="background:#cfe0da">Close</button></div>';
 $('cf').hidden=false;$('cr').hidden=true;$('cg').onclick=result};
$('cf').onclick=e=>{const b=e.target.closest('button');if(!b)return;
 if(b.dataset.c){const k=b.dataset.c,v=val(k)===b.dataset.v?'':b.dataset.v;put(k,v);b.parentNode.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.v===v))}};
$('cf').addEventListener('input',e=>{if(e.target.dataset.n){put(e.target.dataset.n,e.target.value);fill();gear()}if(e.target.id==='cs')put('c-sw',e.target.value)});
$('cf').onsubmit=e=>{if(e.submitter?.id==='cg')e.preventDefault()};
const result=()=>{const R=[],I=at(lv),n=k=>{const v=val(k);return v===''||v==null||!isFinite(v)?null:+v},add=(t,d,f)=>R.push([t,d,f]);
 let known=0;const did=k=>{const v=val(k);if(v!==undefined&&v!==''&&v!==false)known++;return v};
 const sw=did('c-sw'),me=base.find(b=>b[0]===sw),best=base.filter(b=>b[1]<=lv).sort((a,b)=>b[2]-a[2])[0],gearJump=()=>toBuild(I,2);
 if(sw==='No dagger yet')add(`Get two of these: ${best[0]}`,'Your skills only work with daggers.',()=>{slot=0;gearJump();item()});
 if(did('c-dg')==='No')add('Put a dagger in your other hand','Shadow Assault hits with both daggers, and so do your Shades.',()=>{slot=0;gearJump();item()});
 const su=did('c-su'),want=Math.min([2,2,2,3,4,5,5][I],slotsAt(lv));
 if(su&&+su<want)add(`Put ${want-su} more support gem${want-su>1?'s':''} on ${mainSkill()}`,'Free damage on your main skill. If a socket is locked, do the rest first.',()=>toBuild(I,0));
 if(me&&best&&best[2]>me[2]*1.1)add(`Look for a ${best[0]}`,`About ${Math.round((best[2]/me[2]-1)*100)}% more damage than your ${me[0]}. Compare both before you swap, since good stats on your dagger still count.`,()=>{slot=0;gearJump();item()});
 {const p=plan(),u=p.con.size-1,a=pts(lv);if(u){known++;if(p.extra.length)add(`${p.extra.length} passive points are not needed`,'They are orange on the skill tree map. Take them back when you have gold.',()=>toBuild(I,1))}
 if(u<a-2&&p.nn!=null)add(u?`Spend your passive points, next is ${tn(p.nn)}`:'Mark your passive points',u?`You marked ${u}. At level ${lv} you should have about ${a}.`:'Then the guide can show your next point.',()=>toBuild(I,1))}
 if(lv>=22&&did('c-ba')==='No')add('Get Bloodstalker','Finish the Trial of the Sekhemas, choose Assassin, then First Blood. You can vanish twice as often.',()=>toZone('Trial of the Sekhemas'));
 if(lv>=38&&did('c-mm')==='No')add('Get Dark Fortune','Finish the Trial of Chaos and take Dark Fortune. Darkness then grows by itself.',()=>toZone('The Temple of Chaos'));
 if(lv>=12&&did('c-je')==='No')add('Switch on Jagged Edge','Press G, find it and turn it on. It needs 30 Spirit. It makes both daggers sharper.',()=>toBuild(I,0));
 if(lv>=45&&did('c-im')==='No')add('Put Impale on Blade of Night','Without it Jagged Edge runs empty. This is the biggest thing most builds miss.',()=>toBuild(I,0));
 const rs=[['fire','g-fire'],['cold','g-cold'],['lightning','g-light']].map(([t,k])=>[t,n(k)]).filter(x=>x[1]!=null).sort((a,b)=>a[1]-b[1]);if(rs.length)known++;
 let rz=null;if(rs.length&&rs[0][1]<75)rz=[`Raise ${rs[0][0]} resistance`,`It is ${rs[0][1]}%, your lowest. ${lv>=59?'You need 75% in all three now.':'Aim for 75% in all three by the end of Act 6.'}`,gearJump];
 const li=n('c-li'),es=n('c-es'),ea=n('c-ev'),su2=(li||0)+(es||0);if(li!=null||es!=null||ea!=null)known++;
 if(rz&&(lv>=59||rs[0][1]<0))R.unshift(rz);else if(rz)R.push(rz);
 if(li!=null&&es!=null&&su2<(lv>=66?3500:1200))add('Get more life and energy shield',`Together you have ${su2}. Aim for ${lv>=66?'3,500, then 4,000':'1,200 before Tavakai, the Act 4 boss'}.`,gearJump);
 if(lv>=66&&ea!=null&&ea<5000)add('Get more evasion',`You have ${ea}. Aim for 5,000. Your body armour gives the most.`,gearJump);
 const fe=did('c-fe'),pi=probs.findIndex(p=>p[0]===fe);if(pi>=0)add(`${fe}: try this`,probs[pi][1].join(' '),()=>pi>1?jump(I,2):gearJump());
 const row=x=>`<li><div><b>${x[0]}</b>${x[1]}</div><button>Show me</button></li>`;
 $('cr').innerHTML=!known?'<h3>Answer at least one question</h3><p>Then you will see what to fix.</p><div class="row"><button class="btn dk" id="ce">Back</button></div>':(R.length?`<h3>Fix these first</h3><ol>${R.slice(0,3).map(row).join('')}</ol>${R.length>3?`<h4>After that</h4><ol style="counter-reset:n 3">${R.slice(3).map(row).join('')}</ol>`:''}`:'<h3>Looking good</h3><p style="margin-top:8px">Nothing to fix from what you entered. Carry on with the task card.</p>')+'<div class="row"><button class="btn dk" id="cx">Done</button><button class="btn" id="ce" style="background:#cfe0da">Change my answers</button></div>';
 $('cf').hidden=true;$('cr').hidden=false;$('chk').scrollTop=0;
 $('cr').querySelectorAll('li button').forEach((b,i)=>b.onclick=()=>{$('chk').close();R[i][2]()});
 if($('cx'))$('cx').onclick=()=>$('chk').close();$('ce').onclick=form};
