// Editorial layouts for the eight locations. Every picture is a real rendered
// scene, an individual library preview or a screenshot of the offline tool.
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp');
const out=path.resolve(process.env.MD_OUT||path.join(__dirname,'Output'));
const work=path.resolve(process.env.MD_WORK||path.join(__dirname,'../build/lakeside-life'));
const proof=process.argv.includes('--proof'),coversOnly=process.argv.includes('--covers'),trial=process.argv.includes('--variants');
const media=proof?path.join(work,'Shop-proofs'):path.join(out,'Listing/Media');
const book=JSON.parse(fs.readFileSync(path.join(out,'Verification/Build.json')));
const design=JSON.parse(fs.readFileSync(path.join(out,'Verification/Recipes.json')));
const {labels,library}=book;
const locations=book.sets.slice(1),allSets=locations.concat('Common');
const opts=new Set(process.argv.slice(2).filter(x=>!x.startsWith('--')));
for (const f of [media])fs.mkdirSync(f,{recursive:true});
sharp.concurrency(3);
const paper='#f7f3e7',pale='#fff4d5',dark='#143c35',pine='#174d43',sand='#c9bd9d',rust='#9e4028',blue='#182f3a',brass='#f7bf65',silk='#e4ebdf',red='#bd5034',white='#fffdf5';
const urls=[];
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
const serif='Georgia,Times New Roman,serif',sans='Helvetica Neue,Arial,sans-serif';
const plain=s=>s.replaceAll('-',' ');
const pad=n=>('0'+n).slice(-2);
const icon=fs.readFileSync(path.join(__dirname,'index.html'),'utf8').match(/<svg[^>]*>(.*?)<\/svg>/)[1];
function source(key){
 const group=key.startsWith('@')?'icons':key.startsWith('$')?'UITest':'press';
 const rel=key.replace(/^[@$]/,'')+'.png',src=path.join(work,group,rel);
 if(!fs.existsSync(src)&&proof&&group==='press')return path.join(work,'draft',rel);
 return src;
}
function buf(w,h,body){
 return Buffer.from('<svg width="'+w+'" height="'+h+'" viewBox="0 0 '+w+' '+h+'" xmlns="http://www.w3.org/2000/svg">'+body+'</svg>');
}
class Board{
 constructor(w,h,bg=paper){this.w=w;this.h=h;this.bg=bg;this.ops=[];this.art='';this.frames=[]}
 rect(x,y,w,h,c,r=0,opacity=1){this.art+='<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+c+'" rx="'+r+'" opacity="'+opacity+'"/>';return this}
 text(x,y,s,size,c=dark,weight=500,spacing=0,align='start',face=sans,extra=''){
   this.art+='<text x="'+x+'" y="'+y+'" font-family="'+face+'" font-size="'+size+'" fill="'+c+'" font-weight="'+weight+'" letter-spacing="'+spacing+'" text-anchor="'+align+'" '+extra+'>'+esc(s)+'</text>';return this;
 }
 title(x,y,s,size,c=dark,align='start',bold=700){return this.text(x,y,s,size,c,bold,-size*.035,align,serif)}
 brand(x,y,size,invert=false){
   this.art+='<g transform="translate('+x+' '+y+') scale('+(size/50)+')">'+(invert?icon.replace('#194d45',pale).replace('#ffedc9',pine).replace('#f2b36a',rust):icon)+'</g>';return this;
 }
 async pic(key,x,y,w,h,fit='cover',position='centre',bg=this.bg){
   const sharpSrc=sharp(source(key));
   const input=await sharpSrc.resize(w,h,{fit,position,background:bg}).flatten({background:bg}).png().toBuffer();
   this.frames.push(key);
   this.ops.push({input,left:x,top:y});return this;
 }
 async save(name,q=94){
   if(opts.size&&![...opts].some(x=>name.startsWith(x)))return;
   const file=path.join(media,name+'.jpg');
   const layers=this.ops.slice();
   if(this.art)layers.push({input:buf(this.w,this.h,this.art),left:0,top:0});
   const stat=await sharp({create:{width:this.w,height:this.h,channels:3,background:this.bg}}).composite(layers)
      .jpeg({quality:q,chromaSubsampling:'4:4:4',mozjpeg:true}).toFile(file);
   urls.push({file:name+'.jpg',width:this.w,height:this.h,bytes:stat.size,frames:this.frames});
   console.log(name,this.w,this.h,stat.size);
 }
}
function heading(b,no,title,note,sub='LAKESIDE LIFE'){
 let w=b.w;
 b.brand(47,37,91).text(162,54,sub+'     /     '+no,22,rust,700,3)
   .title(159,125,title,66).text(w-56,58,'PAJAMA MINIATURES',21,pine,700,3,'end')
   .text(w-56,117,note,27,pine,500,-.22,'end');
}
function folio(b,start,end,col=pine){
 const {w,h}=b;b.rect(48,h-67,w-96,1,sand)
  .text(48,h-24,start,23,col,500,.04)
  .text(w-48,h-24,end,23,col,700,.06,'end');
}
function bar(b,night=false){
 const ink=night?pale:dark,accent=night?brass:rust;
 b.rect(0,0,1260,158,night?blue:paper)
  .brand(34,24,108,night).title(161,112,'Lakeside Life',101,ink)
  .rect(827,33,2,91,night?'#799297':sand)
  .text(867,67,'8 THEMES',39,ink,700,3)
  .text(865,119,'400 MODELS',46,accent,800,.4)
  .rect(0,157,1260,5,night?brass:rust);
}
async function ribbon(key,name,night=false){
 const b=new Board(1260,1000);
 await b.pic(key,0,157,1260,843);
 bar(b,night);await b.save(name);
}
async function mast(key,name,night=false){
 let b=new Board(1260,1000,night?blue:paper);
 await b.pic(key,0,0,1260,827);
 b.rect(0,823,1260,177,night?blue:pine)
  .rect(0,823,1260,5,brass).brand(31,851,119,true)
  .title(170,946,'Lakeside Life',100,pale)
  .text(882,902,'8 THEMES',36,white,700,3)
  .text(881,951,'400 MODELS',42,brass,800,1.25);
 await b.save(name);
}
async function trio(){
 const b=new Board(1260,1000);
 await b.pic('Harbour-Twilight',0,156,1260,544,'cover','centre');
 await b.pic('Story-Mill',0,708,414,292);
 await b.pic('Story-Tailor',422,708,415,292);
 await b.pic('Story-Railway',845,708,415,292);
 bar(b);await b.save('Test-5-trio');
}
async function paired(){
 const b=new Board(1260,1000);
 await b.pic('Set-Harbour-Walk',0,155,1260,845);
 await b.pic('Story-Glasshouse',10,713,388,277);
 b.rect(4,707,399,6,paper);b.rect(398,707,5,287,paper);
 bar(b);await b.save('Test-6-pair');
}
async function postcard(){
 const b=new Board(1260,1000);
 await b.pic('Harbour-Twilight',0,0,1260,862,'cover','centre');
 b.rect(0,856,1260,144,paper).rect(0,853,1260,6,rust)
  .title(44,963,'Lakeside Life',106,pine)
  .text(1213,921,'8 THEMES',37,rust,700,3,'end').text(1213,971,'400 MODELS',47,pine,800,.6,'end');
 await b.save('Test-7-quay');
}
async function tiny(){
 const b=new Board(1260,1000,paper);
 await b.pic('Set-Harbour-Walk',0,115,1260,785);
 b.rect(0,0,1260,137,pine).brand(234,10,115,true).title(369,107,'Lakeside Life',105,pale)
  .rect(0,892,1260,108,paper).rect(0,891,1260,6,rust)
  .text(630,967,'8 THEMES   •   400 MODELS',54,pine,750,2,'middle');
 await b.save('Test-8-type');
}
async function covers(){
 await ribbon('Harbour-Evening','01-Itch-cover-1260x1000',true);
 if(proof&&trial){
   await ribbon('Set-Harbour-Walk','Test-2-light',false);
   await mast('Harbour-Evening','Test-3-after',true);
   await mast('Set-Harbour-Walk','Test-4-sun');
   await trio();await paired();await postcard();await tiny();
 }
}
async function run(){
 await covers();
 if(coversOnly)return;
 await pages();
 if(!proof&&!opts.size){
  fs.writeFileSync(path.join(out,'Verification/Store-frames.json'),JSON.stringify(urls,null,2)+'\n');
  await smallGallery();
 }
}
if(require.main===module)run().catch(e=>{console.error(e);process.exitCode=1});
module.exports={Board,buf,media,work,out,book,locations,labels,paper,pale,dark,pine,rust,blue,brass,sand};

async function scenes(){
 const b=new Board(2120,2000,paper);
 heading(b,'01','Eight places by the lake','40 models per theme    +    80 shared pieces');
 const setOrder=['Railway','Post','Books','Glasshouse','Common','Mill','Photo','Tailor','Inn'];
 for (const [i,key] of setOrder.entries()){
   const n=locations.indexOf(key)+1;
   const x=43+682*(i%3),y=163+585*Math.floor(i/3);
   await b.pic('Set-'+key,x,y,670,510);
   b.rect(x,y+510,670,63,key==='Common'?pine:'#ede6d7')
    .text(x+17,y+552,n?pad(n):'+',26,n?rust:brass,700)
    .title(x+80,y+554,labels[key],34,n?dark:pale)
    .text(x+651,y+553,n?'40':'80',24,n?pine:pale,650,0,'end');
 }
 folio(b,'Models are counted by set. Scenes can use parts from other sets.','400 distinct models');await b.save('02-Eight-themes-and-the-green');
}
async function panorama(){
 const large=new Board(2480,2060,paper);
 await large.pic('Overview-Lakeside-Town',0,0,2480,2060);
 await large.save('03-Lakeside-Town-123m');
 const sky=new Board(2240,1595,blue);await sky.pic('Harbour-Evening',0,0,2240,1595);await sky.save('04-Harbour-Walk-evening');
 const b=new Board(2280,1600);
 heading(b,'02','Harbour Walk','8 main buildings    /    24 people    /    1 waterfront');
 await b.pic('Harbour-Quay',46,169,1088,770);
 await b.pic('Harbour-Twilight',1146,169,1088,770);
 for (const [i,k] of ['Harbour-Station','Harbour-Festival','Harbour-Music','Harbour-Night-Station'].entries()){
   await b.pic(k,46+550*i,950,538,492);
 }
 b.text(49,1497,'01    /    Daylight',31,rust,700).text(1146,1497,'02    /    Blue hour',31,rust,700);
 folio(b,'The Blender file shares objects across both lighting setups.','45 × 45 m    /    5 cameras');
 await b.save('05-Harbour-Walk-day-and-dusk');
 const plan=new Board(2240,1580);
 heading(plan,'03','Turn a district. Share a street.','3 m tiles    /    39 m between block origins');
 await plan.pic('Map-Lakeside-Town',44,167,1238,1238);
 await plan.pic('Map-Weekend-by-Rail',1298,167,896,896);
 await plan.pic('District-Railway',1298,1076,290,290);
 await plan.pic('District-Books',1601,1076,290,290);
 await plan.pic('District-Inn',1904,1076,290,290);
 plan.text(1443,1398,'Station',24,pine,600,0,'middle').text(1746,1398,'Bookshop',24,pine,600,0,'middle').text(2049,1398,'Inn',24,pine,600,0,'middle');
 plan.title(44,1469,'Lakeside Town',47).text(1221,1468,'123 × 123 m     /     2,378 placements',29,pine,500,0,'end');
 plan.title(1298,1469,'Weekend by Rail',47).text(2194,1468,'84 × 84 m     /     1,055 placements',27,pine,500,0,'end');
 folio(plan,'Build between one and nine districts in the browser or Blender.','North is up on both town maps');
 await plan.save('06-Two-town-plans');
}
async function interiors(){
 const b=new Board(2112,1652);
 heading(b,'04','Under the roofs','15 buildings    /    21 assembly presets');
 for(const [i,key] of ['Glasshouse','Photo','Inn','Books','Tailor','Guest'].entries()){
   let x=44+679*(i%3),y=164+624*Math.floor(i/3);
   await b.pic(key==='Guest'?'Guest-rooms':'Inside-'+key,x,y,666,543,'contain','centre','#ded3c6');
   b.text(x+3,y+588,key==='Guest'?'Inn · two guest rooms':key==='Inn'?'Lakeside Inn · lobby':labels[key],30,pine,650);
 }
 const list=['Telegraph office','Bindery','Bread workshop','Camera workshop','Pressing room'];
 b.rect(44,1423,2024,123,silk)
  .text(74,1471,'ONE COACH HOUSE, FIVE WORKSHOPS',24,rust,700,2)
  .text(74,1517,list.join('      /      '),30,dark,500);
 folio(b,'Furnishings are separate parts. Hide the roof to rearrange the interior.','Static miniature scenes');
 await b.save('07-Furnished-interiors');
 const c=new Board(2216,1870);
 heading(c,'05','At the Lakeside Inn','Front, back, lobby and upstairs');
 await c.pic('Set-Inn',46,165,1056,825);
 await c.pic('Rear-Inn',1114,165,1056,825);
 await c.pic('Inside-Inn',46,1004,699,584);
 await c.pic('Guest-rooms',758,1004,699,584);
 await c.pic('Focus-Landing',1470,1004,700,584);
 c.title(46,1651,'Reception',46).title(758,1651,'The guest rooms',46).title(1470,1651,'The landing',46)
 .text(46,1716,'Lift the upper level to reveal the lobby. The two bedrooms, stairs, furniture and small objects are modelled in 3D.',32,pine);
 folio(c,'The other buildings have ground-floor scenes. Their roof spaces are decorative.','Lakeside Inn    /    08');
 await c.save('08-Inn-front-back-and-open');
 const w=new Board(2154,1590);
 heading(w,'06','Five uses for one building','Furnished Coach House presets');
 await w.pic('@Coach-House',44,165,680,579);
 w.title(44,797,'Coach House',41);
 for (const [i,k] of ['Post','Books','Mill','Photo','Tailor'].entries()){
   const j=i+1,x=44+693*(j%3),y=165+664*Math.floor(j/3);
   await w.pic('Annex-'+k,x,y,680,579,'contain','centre','#d7ccc0');
   w.title(x,y+632,list[i],41);
 }
 folio(w,'Choose Building in the offline builder to export one assembly.','Six views of the same shell');
 await w.save('09-Coach-house-workshops');
}
async function contacts(){
 let b=new Board(2210,1849);
 heading(b,'07','The morning rounds','Four of the eight themed scenes');
 for(const [i,key] of ['Story-Railway','Story-Post','Story-Glasshouse','Story-Mill'].entries()){
   const x=46+1065*(i%2),y=168+803*Math.floor(i/2);
   await b.pic(key,x,y,1053,790);
 }
 folio(b,'The station, the post office, the palm house and the bakery.','Static poses    /    No rigs');
 await b.save('10-Scenes-at-work');
 b=new Board(2210,1470);
 heading(b,'08','A closer look at the hands','Separate hand meshes    /    Static poses');
 for(const [i,key] of ['Ada-Boarding','Nell-Gardener','Mai-Dressmaker','Lewis-Reader','Kit-Photographer','Joy-Walker'].entries()){
   const x=46+710*(i%3),y=168+608*Math.floor(i/3);
   await b.pic('Hands-'+key,x,y,698,538);
   b.text(x+2,y+581,['A passenger’s ticket','A gardener’s watering can grip','The dressmaker’s spools','An open book','A cable shutter release','A dog walker’s lead'][i],29,pine,600);
 }
 folio(b,'Each left and right hand has named vertex groups in Blender.','24 people    /    48 hands');
 await b.save('11-Hands-and-held-objects');
 b=new Board(2240,1840);
 heading(b,'09','Meet all 24 neighbours','Two per theme    /    Eight from the green');
 for (let i=0;i<6;i++){
    const x=44+1082*(i%2),y=163+533*Math.floor(i/2);
    await b.pic('Cast-'+(i+1),x,y,1070,479);
    let label=design.people.slice(i*4,i*4+4).map(v=>v.split('-')[0]).join('    /    ');
    b.text(x+535,y+515,label,28,pine,550,.08,'middle');
 }
 folio(b,'Each person is a separate static model with clothing and carried props.','Blender collections    /    GLB');
 await b.save('12-All-24-characters');
}
async function buildpage(){
 const b=new Board(2320,1540);
 heading(b,'10','Plan it in the browser','Local files    /    No installation or account');
 await b.pic('$Town-plan',43,159,1111,902,'contain');
 await b.pic('$Harbour-Open',1166,159,1111,902,'contain');
 b.rect(44,1087,2232,319,silk);
 for(const [i,v] of [
   ['01','Choose a starting point','Open a town, scene, building or part.','Rearrange districts with quarter turns.'],
   ['02','Inspect the model','Select Catalogue.glb once for live 3D.','Orbit, zoom or hide roofs and figures.'],
   ['03','Export the selection','Save a GLB and a placement list.','Keep a plan code to use the layout again.']
 ].entries()){
    let x=84+i*739;b.text(x,1165,v[0],27,rust,700,2).title(x,1232,v[1],44)
    .text(x,1302,v[2],31,dark,500).text(x,1352,v[3],31,dark,500);
 }
 folio(b,'Real screenshots of the included tool. Live preview needs desktop WebGL 2.','Optional Blender panel included');
 await b.save('13-Offline-town-builder');
 const t=new Board(2272,1330);
 heading(t,'11','Pack a selection','Search all 400 models and export a custom GLB');
 await t.pic('$Catalogue-picks',43,163,1086,897,'contain');
 await t.pic('$Tray-3D',1142,163,1086,897,'contain');
 t.title(52,1129,'Pick across themes',44).title(1159,1129,'Export the tray',44)
 .text(52,1191,'Find a passenger, suitcase, mail van and more.',31,pine)
 .text(1159,1191,'One copy of each pick at the original scale.',31,pine);
 folio(t,'One selection, one GLB. Objects are spaced for easy reuse.','Catalogue + builder');
 await t.save('14-Choose-your-own-GLB');
}
async function indexPage(){
 const chart=new Board(2488,2700);
 heading(chart,'12','All 400 models','Each thumbnail shows one standalone GLB');
 const rank=(k)=>{let m=library[k];return allSets.indexOf(m.group)*10+({Building:0,People:1,Vehicle:2,Furniture:3,Equipment:4}[m.category]??6)};
 const order=Object.keys(library).sort((a,b)=>rank(a)-rank(b)||a.localeCompare(b,'en'));
 for (const [i,k] of order.entries()){
    let x=45+120*(i%20),y=165+122*Math.floor(i/20);
    await chart.pic('@'+k,x,y,117,117);
 }
 folio(chart,'Two rows per theme and four rows of shared models. Thumbnails are sized to fit.','8 × 40   +   80   =   400');
 await chart.save('15-All-400-models',92);
 const veh=new Board(2150,2070);
 heading(veh,'13','From railcar to rowing skiff','20 vehicles, trolleys and carts');
 for(const [i,k] of order.filter(k=>library[k].category==='Vehicle').entries()){
    const x=41+(i%5)*416,y=164+Math.floor(i/5)*458;
    await veh.pic('@'+k,x,y,405,405,'contain','centre',silk);
    veh.text(x+202,y+439,plain(k),25,dark,550,0,'middle');
 }
 folio(veh,'The models are static and unrigged. Thumbnails are sized to fit.','Individual GLBs included');
 await veh.save('16-Vehicles-and-carts');
 const home=new Board(2210,2544);
 heading(home,'14','The building library','15 buildings and the open concert pavilion');
 const buildings=order.filter(k=>library[k].category==='Building');
 buildings.push('Concert-Pavilion');
 for (const [i,k] of buildings.entries()){
    const x=45+533*(i%4),y=168+572*Math.floor(i/4),item=library[k];
    await home.pic('@'+k,x,y,520,520);
    home.text(x,y+559,plain(k),26,pine,650).text(x+515,y+559,item.site.join(' × ')+' m',25,rust,500,0,'end');
 }
 folio(home,'Site sizes describe placement rectangles. Thumbnails are sized to fit.','Use the 3 m grid');
 await home.save('17-Architecture-and-site-dimensions');
}
async function anotherShape(){
 const b=new Board(1600,1600);
 await b.pic('Harbour-Evening',0,211,1600,1115);
 b.rect(0,0,1600,214,blue).brand(56,41,134,true).title(229,151,'Lakeside Life',126,pale)
  .text(1520,97,'8 THEMES',47,white,700,2,'end').text(1520,158,'400 MODELS',57,brass,700,.7,'end');
 await b.pic('Story-Books',0,1336,393,264);
 await b.pic('Story-Mill',402,1336,394,264);
 await b.pic('Story-Photo',805,1336,393,264);
 await b.pic('Story-Tailor',1207,1336,393,264);
 await b.save('18-Square-cover-1600x1600');
 const c=new Board(1920,1080,blue);
 await c.pic('Harbour-Twilight',619,0,1301,1080);
 c.brand(54,67,112,true).text(55,257,'PAJAMA MINIATURES',25,brass,700,3)
  .title(46,449,'Lakeside',117,pale).title(46,572,'Life',117,pale)
  .rect(53,643,490,2,'#879895').text(54,743,'8 themes',51,pale,500)
  .text(54,822,'400 models',51,pale,500)
  .text(54,901,'1 town builder',51,pale,500).text(55,1022,'BLENDER     /     GLB',26,brass,650,2);
 await c.save('19-Landscape-cover-1920x1080');
}
async function pages(){
 await scenes();await panorama();await interiors();await contacts();await buildpage();await indexPage();await anotherShape();await levels();
}

async function levels(){
 const b=new Board(2328,1790);
 heading(b,'15','Lift the roof','Export a complete, open or separated building');
 const steps=[
  ['Inn',48,165,1478],['Railway',1540,165,738],['Glasshouse',1540,918,738]
 ];
 for(const [k,x,y,n] of steps)await b.pic('Levels-'+k,x,y,n,n);
 folio(b,'Real GLB exports from the builder, lit in Blender. Level spacing is set to 4.5 m.','Inn    /    Station    /    Palm House');
 await b.save('20-Lift-the-roof');
 const u=new Board(2260,1560);
 heading(u,'16','Separate the levels','21 building presets    /    0 to 6 m spacing');
 await u.pic('$Inn-separated',44,161,1440,1218,'contain');
 await u.pic('Levels-Tailor',1493,166,716,716);
 u.title(1511,972,'A static GLB, your way',51)
  .text(1511,1052,'01    Choose a furnished building.',31,dark,550)
  .text(1511,1116,'02    Drag Separate levels.',31,dark,550)
  .text(1511,1180,'03    Export the view or reassemble.',31,dark,550)
  .text(1511,1289,'The upper rooms and their furniture',30,pine)
  .text(1511,1335,'rise together at the inn.',30,pine);
 folio(u,'Live browser preview on the left. Export from the tailor shop on the right, lit in Blender.','GLB and placement CSV');
 await u.save('21-Assembly-control');
}

// Static shop images for the more restrictive screenshot pickers.
// Keep the original store plates and buyer files untouched.
async function smallGallery(){
 const dir=path.join(out,'Listing','Web');
 const report=[],sha=file=>require('node:crypto').createHash('sha256').update(fs.readFileSync(file)).digest('hex');
 fs.mkdirSync(dir,{recursive:true});
 for(const i of [2,5,6,10,13,15,20]){
    const {file}=urls.find(s=>s.file.startsWith(pad(i)+'-'));
    const input=path.join(media,file),output=path.join(dir,file);
    const {width,height,size}=await sharp(input).resize({width:1920,height:1440,
        fit:'inside',withoutEnlargement:true}).jpeg({quality:93,chromaSubsampling:'4:4:4',mozjpeg:true}).toFile(output);
    const decoded=await sharp(output).raw().toBuffer({resolveWithObject:true});
    if(decoded.info.width!==width||decoded.info.height!==height||size>2000000)throw Error('Invalid web copy '+file);
    report.push({file,width,height,bytes:size,sha256:sha(output),source_sha256:sha(input)});
 }
 fs.writeFileSync(path.join(out,'Verification/Web-gallery.json'),JSON.stringify(report,null,2)+'\n');
}

