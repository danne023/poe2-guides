const G=['a1','a2','a3','b1','b2','b3'].map(x=>'g-'+x);
const num=k=>{const v=val('g-'+k);return v===''||v==null||!isFinite(v)?null:+v};
const bar=(n,v,max,t)=>`<div class="bar">${n}: ${t}<div><i style="width:${Math.max(0,Math.min(100,v/max*100))}%"></i></div></div>`;
const gear=()=>{const av=c=>{const[l,h,s]=[1,2,3].map(x=>num(c+x));return l==null||h==null||s==null?null:Math.round((l+h)/2*s)},A=av('a'),B=av('b'),m=Math.max(A||0,B||0,1);
 $('r-0').innerHTML=(A==null&&B==null?'<strong>Type in a dagger</strong>':`<strong>${A==null||B==null?'Damage per second':B>A?`Use the new one, +${A?Math.round((B/A-1)*100)+'%':B}`:B===A?'Same damage':'Keep your current dagger'}</strong>`)+(A!=null?bar('Now',A,m,A):'')+(B!=null?bar('Found',B,m,B):'')+'<p>Use only the physical damage line. If they are close, take the one with more critical hit chance.</p>'};
const fill=()=>G.forEach(id=>{const e=$(id);if(e!==document.activeElement)e.value=val(id)??''});
G.forEach(id=>$(id).addEventListener('input',e=>{put(id,e.target.value);gear()}));
$('cp').onclick=async()=>{const b=$('cp');try{await navigator.clipboard.writeText($('rx').textContent);b.textContent='Copied'}catch(e){getSelection().selectAllChildren($('rx'));b.textContent='Selected, now copy it'}setTimeout(()=>b.textContent='Copy',2500)};
