// Typeset the contact sheets using complete Cycles renders. Nothing is painted in.
const sharp = require('sharp');
const path = require('path');
process.chdir(path.resolve(__dirname,'../build'));
const page='#f6f1e6', ink='#1e3a36', oxide='#9e452e', faint='#a7ada0';
const text=(x,y,size,s,options={})=>`<text x="${x}" y="${y}" font-family="${options.serif?'Georgia':'Helvetica Neue, Arial'}" font-size="${size}" fill="${options.color||ink}" font-weight="${options.bold?'bold':'normal'}" text-anchor="${options.right?'end':'start'}" letter-spacing="${options.tracking||0}">${s}</text>`;
const line=(x,y,w)=>`<path d="M ${x} ${y} h ${w}" stroke="${faint}" stroke-width="1.6"/>`;
const make=(wide,high,svg)=>sharp(Buffer.from(`<svg width="${wide}" height="${high}" xmlns="http://www.w3.org/2000/svg"><rect width="100%" height="100%" fill="${page}"/>${svg}</svg>`));
const place=async (name,left,top,width)=>({input:await sharp(name+'.png').resize({width}).png().toBuffer(),left,top});
const caps={bold:true,tracking:4};
async function compare(){
  const width=2400, height=1350;
  let drawing=text(80,98,28,'QUAYSIDE     /     MODEL BOAT WORKS',caps)+
    text(2320,98,28,'01    —    03',{right:true,tracking:4})+line(80,136,2240)+
    text(78,269,100,'Shopfront presets',{serif:true})+
    text(2320,262,32,'Each width applies to one wing.',{right:true});
  const images=[];
  const rows=[
    ['TIDAL01','Tidal','Indigo &amp; ochre','3.25 m','3 panes','0%   /   78%','Closed',['254361','b07a36','dfd0b6']],
    ['MARINA01','Marina','Laurel &amp; brick','4.20 m','5 panes','100%   /   0%','32°',['2b463b','87392e','e0c5a4']],
    ['FEN01','Fen','Oxblood &amp; teal','5.20 m','7 panes','62%   /   100%','58°',['673534','387177','d8bb97']]];
  for(const [i,[source,name,colours,w,panes,deployment,door,palette]] of rows.entries()){
    const x=80+760*i;
    images.push(await place(source,x,342,720));
    drawing+=text(x,851,66,name,{serif:true})+text(x,906,32,colours,{color:oxide});
    palette.forEach((c,j)=>drawing+=`<circle cx="${x+576+j*56}" cy="827" r="22" fill="#${c}"/>`);
    ['Wing width','Transom','Awnings  ·  left / right','Entry door'].forEach((label,k)=>{
      drawing+=line(x,959+77*k,720)+text(x,1010+77*k,32,label)+
        text(x+720,1010+77*k,32,[w,panes,deployment,door][k],{right:true,bold:true});
    });
  }
  await make(width,height,drawing).composite(images).png().toFile('Compare.png');
}
async function spread(){
  let layout=text(68,97,31,'QUAYSIDE     /     MODEL BOAT WORKS',caps)+text(2132,97,31,'WINDOW STUDIES',{right:true,tracking:4});
  layout+=text(68,1051,62,'The finished cutter',{serif:true})+text(1120,1051,62,'The hull on its jig',{serif:true});
  layout+=text(68,1115,32,'Curved sails, deck fittings and a brass-trimmed cradle.')+
    text(1120,1115,32,'Fifteen frames, a lofting plan and a green task lamp.');
  await make(2200,1200,layout).composite([await place('BARE03',68,165,1012),await place('MARINA04',1120,165,1012)]).png().toFile('Windows.png');
}
async function covers(){
  await sharp('MARINA01.png').resize(1280,720).jpeg({quality:94}).toFile('Cover-wide.jpg');
  let square=text(60,113,27,'QUAYSIDE    /    MINIATURES',caps)+text(1540,113,27,'01',{right:true,tracking:3})+
    text(58,278,110,'Model Boat Works',{serif:true})+
    text(62,1431,36,'BLENDER SCENE     /     ADD-ON     /     GLB',{bold:true,tracking:2})+line(60,1338,1480);
  await make(1600,1600,square).composite([await place('MARINA01',0,365,1600)]).jpeg({quality:95}).toFile('Cover-square.jpg');
}
Promise.resolve().then(compare).then(spread).then(covers).then(kit).catch(e=>{console.error(e);process.exit(1)});

async function kit(){
  const hdr=(p,n)=>text(76,87,26,'QUAYSIDE     /     MODEL BOAT WORKS',caps)+text(2324,87,26,p,{right:true,tracking:3})+
            line(76,124,2248)+text(73,238,84,n,{serif:true});
  let s=hdr('KIT CONTENTS','Street modules and loose pieces');
  s+=text(76,354,40,'01    /    Grid pieces',{bold:true})+text(1410,354,40,'02    /    Figures and props',{bold:true});
  s+=text(76,1121,42,'Six modular meshes',{serif:true})+text(1410,1121,42,'Eleven reusable sets',{serif:true});
  s+=line(76,1156,1280)+line(1410,1156,914);
  const left=['C6  ·  One corner with two 6 m runs','S3  ·  Shutters, pottery shop and boathouse, each 3 m','L / R  ·  Two 0.30 m end caps','The pottery bay appears twice in this layout.'];
  const right=['Two posed figures and nine prop files','The loose tender also appears in Jules’s hands.','Use the group origins to place these freely.','The figures and props have no grid interfaces.'];
  [left,right].forEach((arr,i)=>arr.forEach((t,j)=>s+=text(i?1410:76,1220+j*64,32,t,{color:j===3?oxide:ink})));
  await make(2400,1500,s).composite([await place('Street/Modules',76,398,1280),await place('Parts',1410,398,914)]).png().toFile('Kit.png');
  let a=hdr('GRID     /     BLENDER XYZ','Two layouts on a 3 m grid');
  for(const [i,name] of ['Street A','Street B'].entries()){
    const x=76+i*1144;
    a+=text(x,926,55,name,{serif:true})+line(x,965,1104);
    const lines=i?['Left    ·    Boathouse','Right  ·    Shutters, shutters, pottery, boathouse','Overall footprint    20.14 × 11.14 m']:['Left    ·    Shutters, pottery','Right  ·    Pottery, boathouse','Overall footprint    14.14 × 14.14 m'];
    lines.forEach((v,k)=>a+=text(x,1030+k*59,33,v,{color:k==2?oxide:ink}));
  }
  a+=line(76,1226,2248)+text(76,1306,34,'Start at the corner. Continue along +X at 6, 9, 12 m or along +Y at 9, 12, 15 m with a −90° Z rotation.');
  await make(2400,1380,a).composite([await place('Street/Street-A',76,296,1104),await place('Street/Street-B',1220,296,1104)]).png().toFile('Assembly.png');
  for(const [f,g] of [['MARINA01','Marina'],['Parts','Parts'],['Compare','Presets'],['Portable','Portable'],
                         ['Street/Street-A','Street-A'],['Assembly','Assembly'],['Kit','Kit']]){
    await sharp(f+'.png').resize({width:1500,withoutEnlargement:true}).jpeg({quality:90}).toFile(g+'.jpg');
  }
}

