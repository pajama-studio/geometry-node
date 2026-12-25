// Compose the contact sheets entirely from delivered Cycles views.
const fs=require('fs'),path=require('path'),s=require('sharp')
const base=path.resolve(__dirname,'../build/block'),raw=base+'/views',out=base+'/gallery',pics=out+'/Guide'
for (let folder of [out,pics]) fs.mkdirSync(folder,{recursive:true})
const paper='#f7f3e8',ink='#153e37',rust='#a64225'
function title(x,y,size,t,caption=false,color=ink,extra="") {
  t=t.replace(/&(?!amp;)/g,'&amp;')
  return '<text x="'+x+'" y="'+y+'" font-size="'+size+'" fill="'+color+'" font-family="'+(caption?'Helvetica Neue,Arial,sans-serif':'Georgia,serif')+'" '+extra+'>'+t+'</text>'
}
const svg=(w,h,src)=>Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'">'+src+'</svg>')
const padded=i=>String(i).padStart(2,'0')
const match=(k,d=raw)=>path.join(d,fs.readdirSync(d).find(f=>f.startsWith(padded(k)+'-')&&f.endsWith('.png')))
const make=(w,h)=>s({create:{width:w,height:h,channels:3,background:paper}})
async function card(n,t,src,captions,cols,cw,ch,footer=''){
  const gap=20,pad=52,rows=Math.ceil(src.length/cols),w=cw*cols+gap*(cols-1)+pad*2,h=148+rows*(ch+67)+32+(footer?46:0)
  let text=title(pad,53,23,'QUAYSIDE     /     MODEL BOAT WORKS     /     THE BLOCK',true,rust,'font-weight="bold" letter-spacing="2"')+title(pad,117,53,t)
  const layers=[]
  for(let i=0;i<src.length;i++){
    const left=pad+(i%cols)*(cw+gap),top=148+Math.floor(i/cols)*(ch+67)
    let input=await s(typeof src[i]==='number'?match(src[i]):src[i]).resize(cw,ch,{fit:'contain',background:'#98a19d'}).png().toBuffer()
    layers.push({input,left,top})
    text+=title(left,top+ch+39,26,captions[i],true,ink,'font-weight="500"')
  }
  if(footer)text+=title(pad,h-34,24,footer,true,rust)
  layers.push({input:svg(w,h,text),left:0,top:0})
  await make(w,h).composite(layers).jpeg({quality:93,chromaSubsampling:'4:4:4'}).toFile(out+'/'+n+'.jpg')
}
async function compare(){
  await card('Glass-proof','The workshop windows',[match(7,base+'/before'),7],['First pass    /    workshop side','Revised    /    glass, gathered curtains and task lighting'],2,828,736)
}
async function main(){
  if(process.argv.includes('--comparison'))return compare()
  if(process.argv.includes('--window'))return card('Window-before-after','Beyond the balcony',[match(24,base+'/v2a'),24],['Early test    /    flat backing','Final room    /    windows open into the bedroom'],2,864,630)
  await card('31-Boat-Works','The Model Boat Works',[5,6,7,8],['Street entrance & displays','Service door & rear transom','Workshop windows','Copper lantern & sail vane'],2,850,756,'6 m lot   /   The awning projects over the pavement. The roof and glass lift off as separate layers.')
  await card('32-Streets','A walk around the block',[13,14,15,16],['01    South','02    East','03    North','04    West'],2,1006,520,'Block A   /   Four 3 m entrances lead to the courtyard.')
  await card('33-Plans','One grid, two arrangements',[3,22],['Block A    /    Boat Works at the southwest corner','Block B    /    Boat Works at the northeast corner'],2,896,896,'North is up   /   45 m across with the roads   /   27 m inner square   /   15 m courtyard')
  await card('34-Panes','Light at the window',[23,24,25,26],['The workshop    /    a view to the bench','Blue Rowhouse    /    gathered linen','The display    /    a hull under construction','Sail Loft    /    a green copper collar'],2,826,610)
  await card('35-Studio','Behind the shopfront',[9,10],['Roof and lantern glass hidden','Entrance, displays and front glass also hidden'],2,892,798,'The workbench, shelf, stool and timber stay in place when the roof and front displays lift off.')
  await card('36-Formats','The same shop in two formats',[5,30],['Blender    /    studio and workshop lights','Reimported GLB    /    studio light only'],2,836,732,'Portable files use flat colour materials with blended window transparency. Lighting varies by viewer.')
  await card('55-Behind-the-curtains','The room behind the curtains',[24,53,54,43],['At an angle    /    Blue Rowhouse','Straight through the upper windows','Two floors with the front removed','Roof lifted    /    desk, bed and stair opening'],2,847,662,'Toggle Roof, Frontage, Street wall and Glass in the Outliner for the cutaway. Hide Upper room for the lower level.')
  await card('56-Interiors','Inside all eight buildings',[10,46,47,48,49,50,51,52],['01   Model Boat Works','02   Clock House','03   Ferry Inn','04   Bakehouse','05   Potter’s Cottage','06   Blue Rowhouse','07   Sail Loft','08   Garden Villa'],4,540,508,'Ground floors from the model. The shop also has the display walls hidden.')
  await card('57-Upstairs','Upstairs, under the eaves',[39,40,43,45],['02   Clock House    /    study','03   Ferry Inn    /    guest room','06   Blue Rowhouse    /    bedroom','08   Garden Villa    /    dining room'],2,773,725,'Each of these four houses has a stair, an opening in the floor and a separate Upper room mesh.')
  const stamps={1:'Block',2:'Boat',12:'Court',18:'Modules',19:'Pieces',11:'Flashing',21:'Bench',17:'Houses',37:'Join'}
  for(const [key,filename] of Object.entries(stamps))
      await s(match(key)).resize(1440,null,{withoutEnlargement:true}).jpeg({quality:88}).toFile(pics+'/'+filename+'.jpg')
  for(const n of [31,32,33,34,35,36,55,56,57]){
    const f=fs.readdirSync(out).find(k=>k.startsWith(n+'-'))
    await s(out+'/'+f).resize({width:1510}).jpeg({quality:90}).toFile(pics+'/'+f.substring(3))
  }
  await s(match(2)).resize(1600,1600,{fit:'contain',background:ink}).composite([{input:svg(1600,1600,
    title(70,129,75,'Quayside    /    The Boat Works',false,paper)+title(70,1511,35,'8 BUILDINGS      +      2 LAYOUTS      /      BLENDER  &amp;  GLB',true,paper,'letter-spacing="3"'))}]).jpeg({quality:95}).toFile(out+'/Cover-square-1600.jpg')
  await s(match(1)).resize(1280,720,{fit:'contain',background:ink}).jpeg({quality:94}).toFile(out+'/Cover-wide-1280x720.jpg')
}
main().catch(e=>{console.error(e);process.exitCode=1})
