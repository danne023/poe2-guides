const base=[...new Map(swords.flat().map(x=>[x[0],x])).values()];
const ch=(k,o)=>`<div class="ch">${o.map(x=>`<button type="button" data-c="${k}" data-v="${x}" aria-pressed="${val(k)===x}">${x}</button>`).join('')}</div>`;
const Q=(t,h)=>`<fieldset><legend>${t}</legend>${h}</fieldset>`;
const nums=a=>`<div class="f" style="margin:0">${a.map(([k,t])=>`<label>${t}<input data-n="${k}" type="number" step="any" value="${val(k)??''}"></label>`).join('')}</div>`;
const form=()=>{
 $('cf').innerHTML=`<h3>Check my character</h3><p>Level ${lv}. Skip anything you don\u2019t know.</p>`
 +Q('Are all your minions switched on? Press G to look',ch('c-on',['Yes','No']))
 +Q('Do you use a sceptre that gives Skeletal Warriors?',ch('c-dg',['Yes','No']))
 +Q('How much Spirit do you have in total?',nums([['c-sp','Spirit']]))
 +(lv<8?'':Q(`How many support gems are on ${mainSkill()}?`,ch('c-su',['0','1','2','3','4','5'])))
 +(lv>=22?Q('Do you have the demon, Vassal of K\u2019Tash?',ch('c-ba',['Yes','No'])):'')+(lv>=43&&mainSkill()==='Vaal Guard'?Q('Do your Vaal Guards throw grenades?',ch('c-mm',['Yes','No'])):'')
 +Q('Your resistances, from the character sheet',nums([['g-fire','Fire %'],['g-cold','Cold %'],['g-light','Lightning %']]))
 +(lv>=41?Q('Your defences',nums([['c-li','Life'],['c-es','Energy shield']])):'')
 +Q('What feels worst?',ch('c-fe',probs.map(p=>p[0]).concat('Nothing')))
 +'<div class="row"><button type="button" class="btn dk" id="cg">Show what to fix</button><button class="btn" style="background:#dccfe8">Close</button></div>';
 $('cf').hidden=false;$('cr').hidden=true;$('cg').onclick=result};
$('cf').onclick=e=>{const b=e.target.closest('button');if(!b)return;
 if(b.dataset.c){const k=b.dataset.c,v=val(k)===b.dataset.v?'':b.dataset.v;put(k,v);b.parentNode.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.v===v))}};
$('cf').addEventListener('input',e=>{if(e.target.dataset.n){put(e.target.dataset.n,e.target.value);fill();gear()}});
$('cf').onsubmit=e=>{if(e.submitter?.id==='cg')e.preventDefault()};
const result=()=>{const R=[],I=at(lv),n=k=>{const v=val(k);return v===''||v==null||!isFinite(v)?null:+v},add=(t,d,f)=>R.push([t,d,f]);
 let known=0;const did=k=>{const v=val(k);if(v!==undefined&&v!==''&&v!==false)known++;return v};
 const gearJump=()=>toBuild(I,2),spn=SPN(),sp=n('c-sp');if(sp!=null)known++;
 if(did('c-on')==='No')add('Switch on your minions','Press G, click each minion and switch it on. If one will not go on, you do not have enough Spirit.',()=>toBuild(I,0));
 if(did('c-dg')==='No')add('Get a sceptre with Skeletal Warriors','They are free and stand in front of you. Pain Offering also needs a skeleton.',()=>{slot=0;gearJump();item()});
 if(sp!=null&&sp<spn)add('Find your missing Spirit',`You have ${sp}. By now you should have ${spn}. Freythorn, The Azak Bog and Blighted Crypt each give some.`,()=>{act=null;trail();view(1)});
 const su=did('c-su'),want=Math.min([1,2,2,3,3,5,5][I],slotsAt(lv));
 if(su&&+su<want)add(`Put ${want-su} more support gem${want-su>1?'s':''} on ${mainSkill()}`,'Free damage for your whole army. If a socket is locked, do the rest first.',()=>toBuild(I,0));
 {const p=plan(),u=p.con.size-1,a=pts(lv);if(u){known++;if(p.extra.length)add(`${p.extra.length} passive points are not needed`,'They are orange on the skill tree map. Take them back when you have gold.',()=>toBuild(I,1))}
 if(u<a-2&&p.nn!=null)add(u?`Spend your passive points, next is ${tn(p.nn)}`:'Mark your passive points',u?`You marked ${u}. At level ${lv} you should have about ${a}.`:'Then the guide can show your next point.',()=>toBuild(I,1))}
 if(lv>=22&&did('c-ba')==='No')add('Get your demon','Finish the Trial of the Sekhemas, choose Infernalist, then Vassal of K\u2019Tash.',()=>toZone('Trial of the Sekhemas'));
 if(lv>=43&&did('c-mm')==='No')add('Bind the right Vaal Guard','Three enemies in Utzaal share that name. Watch for the one that throws grenades. An NPC can empty your gem so you can try again.',()=>toZone('Utzaal'));
 const rs=[['fire','g-fire'],['cold','g-cold'],['lightning','g-light']].map(([t,k])=>[t,n(k)]).filter(x=>x[1]!=null).sort((a,b)=>a[1]-b[1]);if(rs.length)known++;
 let rz=null;if(rs.length&&rs[0][1]<75)rz=[`Raise ${rs[0][0]} resistance`,`It is ${rs[0][1]}%, your lowest. ${lv>=59?'You need 75% in all three now.':'Aim for 75% in all three by the end of Act 6.'}`,gearJump];
 const li=n('c-li'),es=n('c-es'),ea=null,su2=(li||0)+(es||0);if(li!=null||es!=null||ea!=null)known++;
 if(rz&&(lv>=59||rs[0][1]<0))R.unshift(rz);else if(rz)R.push(rz);
 if(li!=null&&es!=null&&(lv>=66?es<4000:su2<1200))add(lv>=66?'Get more energy shield':'Get more life and energy shield',lv>=66?`Your energy shield is ${es}. Aim for 4,000, then 5,500.`:`Together you have ${su2}. Aim for 1,200 before Tavakai, the Act 4 boss.`,gearJump);
 const fe=did('c-fe'),pi=probs.findIndex(p=>p[0]===fe);if(pi>=0)add(`${fe}: try this`,probs[pi][1].join(' '),()=>pi===2?toBuild(I,0):pi>2?jump(I,2):gearJump());
 const row=x=>`<li><div><b>${x[0]}</b>${x[1]}</div><button>Show me</button></li>`;
 $('cr').innerHTML=!known?'<h3>Answer at least one question</h3><p>Then you will see what to fix.</p><div class="row"><button class="btn dk" id="ce">Back</button></div>':(R.length?`<h3>Fix these first</h3><ol>${R.slice(0,3).map(row).join('')}</ol>${R.length>3?`<h4>After that</h4><ol style="counter-reset:n 3">${R.slice(3).map(row).join('')}</ol>`:''}`:'<h3>Looking good</h3><p style="margin-top:8px">Nothing to fix from what you entered. Carry on with the task card.</p>')+'<div class="row"><button class="btn dk" id="cx">Done</button><button class="btn" id="ce" style="background:#dccfe8">Change my answers</button></div>';
 $('cf').hidden=true;$('cr').hidden=false;$('chk').scrollTop=0;
 $('cr').querySelectorAll('li button').forEach((b,i)=>b.onclick=()=>{$('chk').close();R[i][2]()});
 if($('cx'))$('cx').onclick=()=>$('chk').close();$('ce').onclick=form};
