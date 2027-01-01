/* the pretend GitHub for the Windows test */
const X=require('../program/pretend-github.js'),W={};X.start(W,'x');X.pub([X.mod('dagger',o=>{o.v=2;o.html=o.html.replaceAll('Nimble Hands','Nimble Fingers')}),X.mod('app',o=>{o.v=501;o.n='0.5.1'})],null,{dagger:['New boss combo'],app:['Bigger buttons']});console.log('up');setTimeout(()=>process.exit(),400000);
