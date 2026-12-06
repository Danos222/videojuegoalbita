// Render production geometry with the room textures captured in the original project.
const fs=require('fs');global.window=global;for(let f of ['webgl3d','character-head','character-grip','character-clothes','scene3d'])eval(fs.readFileSync('src/'+f+'.js','utf8'));
const old=JSON.parse(fs.readFileSync('capturas/3d-bedroom.json'));old.tx[10]='data:image/jpeg;base64,'+fs.readFileSync('assets/character-skin.jpg').toString('base64');
const i=old.objects.findIndex(o=>o.kind==='anatomicalPelvis');if(i<18)throw Error('Missing character');
const sc=Object.create(Bedroom3D.Scene.prototype);sc.static=old.objects.slice(0,i-18).map(o=>({...o,tex:o.tex==null?null:{k:o.tex}}));sc.headTextures={'character-skin':{k:10},'character-hair':{k:11},'character-eye':{k:12},'character-shirt':{k:13}};sc.menuTex={k:7};sc.phoneTex={k:6};sc.menuTexture=()=>{};sc.chatTexture=()=>{};sc.chatKey=0;global.HistoryMessages=[];
const cases=[['bedroom','bed',3.3,1],['phone','phoneIn',.55,.82],['release-support','store',.22,.17],['store-approach','store',.65,.50],['store-insertion','store',1.04,.80],['store-release','store',1.16,.89],['stand','stand',.7,.50],['walk','walk',1.5,.43],['chair-turn','sit',.9,.45],['sit','sit',1.54,.77],['seated','sit',2,1],['mouse','click',.15,.50]];
function serialize(objects){return objects.map(o=>({...o,m:[...o.m],tex:o.tex?.k??null,dynamic:o.dynamic?{v:[...o.dynamic.v],idx:[...o.dynamic.idx]}:undefined}));}
function write(name,objects,cam,phone,tx=old.tx){fs.writeFileSync('capturas/3d-v16-'+name+'.json',JSON.stringify({objects,cam,phone,tx}));console.log(name);}
for(let [n,ph,t,q] of cases){sc.r={stats:{},render(objects,cam,phone){let data=serialize(objects);write(n,data,cam,phone);if(n==='bedroom'){
 let m=Bedroom3D.motion(ph,q,t),head=data.find(o=>o.kind==='daniHead_sculpt_head');let target=[head.m[12],head.m[13]-.09,head.m[14]],subset=data.filter(o=>o.kind==='neckSkin'||o.kind==='daniShirt'||o.kind.startsWith('daniHead_'));
 for(let [label,off] of [['front',[0,.03,.85]],['left',[-.85,.03,0]],['right',[.85,.03,0]],['quarter-left',[-.60,.06,.60]],['quarter-right',[.60,.06,.60]],['back',[0,.03,-.85]]]){let c={p:target.map((x,j)=>x+off[j]),t:target,fov:39};write('head-'+label,subset,c,null);if(label==='front'||label==='left'||label==='back')write('head-'+label+'-clay',subset.map(o=>({...o,tex:null,color:[.72,.72,.72]})),c,null);}
 write('detail',data,{p:[-2.65,1.52,3.8],t:[-2.12,1.36,2.85],fov:36},phone);
 }}};sc.frame(ph,t,q,{},0);}
