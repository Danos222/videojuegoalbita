const fs=require('fs');const assert=require('node:assert/strict');global.window=global;for(let f of ['webgl3d','character-head','character-grip','character-clothes','scene3d'])eval(fs.readFileSync('src/'+f+'.js','utf8'));
const {pt,geometry}=History3D;let violations=[],count=0,all={};const meshes={};
// Interior volumes, excluding soft seat contact and ordinary surface touching.
function box(name,center,half){return {name,center,half};}
for(let phase of ['stand','walk','sit','first','monitor','click'])for(let i=0;i<=40;i++){
 let q=i/40,m=Bedroom3D.motion(phase,q,q*8),scene=Object.create(Bedroom3D.Scene.prototype);scene.objects=[];scene.headTextures={};scene.character(m.p,m.yaw,m.seat,m.walk,!!m.phone,m.desk>0,phase==='click'?q:0,false,m.time,m);
 let boxes=[box('desk-top',[1.98,1.03,.82],[1.015,.043,.58]),...[[1.06,.30],[1.06,1.33],[2.88,.30],[2.88,1.33]].map(([x,z])=>box('desk-leg',[x,.51,z],[.042,.50,.042])),box('chair-back',[1.98,.99,m.chair+.29],[.375,.39,.066]),...[-1,1].map(k=>box('chair-arm'+k,[1.98+k*.43,.88,m.chair],[.058,.026,.17]))];
 let hits=new Set();for(let o of scene.objects){if(o.kind==='plane'||o.hide)continue;let g=o.dynamic||(meshes[o.kind]??=geometry(o.kind));for(let j=0;j<g.v.length;j+=8){let p=pt(o.m,[g.v[j],g.v[j+1],g.v[j+2]]);for(let b of boxes){if(b.half.every((h,k)=>Math.abs(p[k]-b.center[k])<h)){hits.add(b.name+':'+o.kind);}}}}
 for(let k of hits){all[k]=(all[k]||0)+1;violations.push([phase,q,k]);}count++;
}
console.log(JSON.stringify({poses:count,violations:violations.length,types:all,examples:violations.slice(0,40)},null,2));
if(violations.length)process.exitCode=1;
