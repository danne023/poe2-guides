/* endings */
const looks={L:'P'};
const BASE5=stages.slice(5);
const ev=()=>false,bld=()=>false;
const setPath=()=>{const e=val('end');stages.splice(5,2,...(e==='e'?EH:e==='s'?ESG:BASE5));const i=ON.indexOf('Skeletal Storm Mage');if(i>=0)ON.splice(i,1);if(e==='s')SLOT['Skeletal Storm Mage']=0;else{delete SLOT['Skeletal Storm Mage'];ON.push('Skeletal Storm Mage')}};
const mainSkill=()=>lv>=66?(val('end')==='s'?'Skeletal Storm Mage':val('end')==='e'?'Plague Harvester':'Vaal Guard'):lv>=43?'Vaal Guard':'Skeletal Arsonist';
const SK={Unearth:'bone',Contagion:'skull','Flame Wall':'flame','Raging Spirits':'flame','Pain Offering':'spike','Skeletal Arsonist':'army','Demon Magus':'demon','Ravenous Swarm':'bug',Vulnerability:'mark','Vaal Guard':'army','Plague Harvester':'demon','Skeletal Storm Mage':'bolt','Skeletal Cleric':'ward','Skeletal Warrior':'army',Convalescence:'ward'};
