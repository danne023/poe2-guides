const G=[],num=()=>null;
const SPN=()=>{const z=n=>here()>Z.findIndex(x=>x.n===n);return 100+(z('Freythorn')?30:0)+(z('The Azak Bog')?30:0)+(z('Blighted Crypt')?40:0)};
const gear=()=>{const s=+val('c-sp')||0,g=SPN();$('r-0').innerHTML=`<strong>${s?(s<g?`You are missing ${g-s}`:`You have ${s}, good`):`You should have ${g} by now`}</strong><p>100 comes from your sceptre. Freythorn gives 30, The Azak Bog gives 30 and Blighted Crypt gives 40. ${s&&s<g?'Did you skip one of them? Look at the map.':'Spirit on your body armour, amulet or sceptre comes on top.'}</p>`};
const fill=()=>{const e=$('g-sp');if(e!==document.activeElement)e.value=val('c-sp')??''};
$('g-sp').addEventListener('input',e=>{put('c-sp',e.target.value);gear()});
$('cp').onclick=async()=>{const b=$('cp');try{await navigator.clipboard.writeText($('rx').textContent);b.textContent='Copied'}catch(e){getSelection().selectAllChildren($('rx'));b.textContent='Selected, now copy it'}setTimeout(()=>b.textContent='Copy',2500)};
