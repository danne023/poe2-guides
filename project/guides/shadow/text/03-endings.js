/* endings */
const looks={P:'M',X:'H',G:'T'};
const BASE5=stages.slice(5);
const ev=()=>val('end')==='s',bld=()=>false;
const setPath=()=>{stages.splice(5,2,...(ev()?EN:BASE5))};
const mainSkill=()=>lv>=52?'Cluster Trap':'Concussive Trap';
const SK={Shroud:'dash','Ethereal Knives':'knives','Freezing Trap':'snow','Concussive Trap':'shat','Shrapnel Trap':'trap','Freezing Mark':'mark','Sniper\u2019s Mark':'mark',Detonate:'boom','Cluster Trap':'bombs','Dart Traps':'knives','Herald of Ice':'snow','Scrap Collector':'more','Wind Dancer':'dash','Ghost Dance':'mask','Contingency Plan':'more'};
