/* endings */
const looks={};
const BASE5=stages.slice(5);
const ev=()=>val('end')==='s',bld=()=>false;
const setPath=()=>{stages.splice(5,2,...(ev()?EN:BASE5))};
const mainSkill=()=>lv>=14?'Shadow Assault':'Viper Strike';
const SK={Shroud:'dash','Ethereal Knives':'knives','Viper Strike':'fang','Blade of Night':'night','Shadow Assault':'shades',Bloodstalker:'prey',Eclipse:'ecl','Jagged Edge':'edge','Ghost Dance':'mask','Grim Bargain':'more'};
