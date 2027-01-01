const {contextBridge,ipcRenderer}=require('electron');
const OK=['close','hide','lock','full','opacity','size','copy','logoff','progress','keys','drag','edge','mode','ready','tried','anim','up','home','open','new','rename','del','undel','reset','unreset','type'];
contextBridge.exposeInMainWorld('ovApi',{send:(k,v)=>{if(OK.includes(k))ipcRenderer.send('ov',k,v)},logOn:p=>ipcRenderer.invoke('logon',!!p),scan:()=>ipcRenderer.invoke('scan'),file:id=>ipcRenderer.invoke('file',typeof id==='string'?id:''),on:f=>ipcRenderer.on('ov',(e,k,v)=>f(k,v))});
