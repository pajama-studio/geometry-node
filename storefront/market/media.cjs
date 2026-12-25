// Assemble real Cycles frames into compact shop images and the offline guide.
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp')
const root=path.resolve(process.env.MD_OUT||path.join(__dirname,'Output'))
const work=path.resolve(process.env.MD_WORK||path.join(__dirname,'../build/market'))
const src=path.join(work,'press')
const media=path.join(root,'Listing/Media')
const guide=path.join(root,'Market-Day/Guide')
const thumbs=path.join(guide,'Index')
const checks=path.join(root,'Verification')
const files=JSON.parse(fs.readFileSync(path.join(checks,'Build.json'),'utf8'))
for (const d of [guide,thumbs,media])fs.mkdirSync(d,{recursive:true})
const pin='#143f3a',forest='#184a45',teal='#427165',ink='#3f584f',paper='#f8f2e4',leaf='#91b9a0',brick='#a33b29',gold='#efb753'
const style='font-family="Helvetica Neue, Arial, sans-serif"'
const pic=k=>k.startsWith('grip/')?path.join(checks,'Details',k.slice(5)+'.png'):path.join(src,k+'.png')
// Blender can stamp a project path into PNG text chunks. Discard only the
// metadata chunks. The original pixel data and colour management stay intact.
function cleanRender(file){
  const source=fs.readFileSync(file)
  const pieces=[source.subarray(0,8)]
  let pos=8, finished=false
  if(source.toString('ascii',1,4)!=='PNG')throw Error('Unexpected image format')
  while(pos<source.length){
    const length=source.readUInt32BE(pos)
    const tag=source.toString('ascii',pos+4,pos+8)
    const end=pos+12+length
    if(end>source.length)throw Error('Truncated PNG')
    if(!['tEXt','zTXt','iTXt','eXIf','tIME'].includes(tag))pieces.push(source.subarray(pos,end))
    if(tag==='IEND')finished=true
    pos=end
  }
  if(!finished)throw Error('Missing end of PNG')
  const safe=Buffer.concat(pieces)
  if(safe.length!==source.length)fs.writeFileSync(file,safe)
}
function cleanRenders(){
  for(const folder of [src,path.join(checks,'Details'),checks]){
    for(const q of fs.readdirSync(folder)){
      if(!q.endsWith('.png'))continue
      if(folder===checks&&!['Shared-street.png','Street-joint.png'].includes(q))continue
      cleanRender(path.join(folder,q))
    }
  }
}
const jpeg=(obj,q=93)=>obj.jpeg({quality:q,mozjpeg:true,chromaSubsampling:'4:4:4'})
function label(x,y,s,size,color=pin,bold=600,spacing=0,other=''){
  return '<text x="'+x+'" y="'+y+'" font-size="'+size+'" fill="'+color+'" font-weight="'+bold+'" letter-spacing="'+spacing+'" '+other+'>'+s+'</text>'
}
function rect(x,y,width,height,color) {
  return '<rect x="'+x+'" y="'+y+'" width="'+width+'" height="'+height+'" fill="'+color+'"/>'
}
function page(w,h) {
  const cells=[]
  let design=''
  return {
    place:async function(k,left,top,width,height){
      const input=await sharp(pic(k)).resize(width,height,{fit:'fill'}).png().toBuffer()
      cells.push({input,left,top})
    },
    put:s=>design+=s,
    head:(title,caption)=>{
      design+=rect(0,0,w,147,pin)+rect(0,143,w,4,gold)
      design+=label(54,47,'PAJAMA MINIATURES     /     002      +      MARKET DAY',21,'#d2e1d5',600,3.2)
      design+=label(53,112,title,51,paper,500,.05,'font-family="Georgia, serif"')
      design+=label(w-53,108,caption,23,'#efd39d',600,.4,'text-anchor="end"')
    },
    save:async function(name){
      const svg='<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'"><g '+style+'>'+design+'</g></svg>'
      cells.push({input:Buffer.from(svg),left:0,top:0})
      return await jpeg(sharp({create:{width:w,height:h,channels:3,background:paper}}).composite(cells),94).toFile(path.join(media,name+'.jpg'))
    }
  }
}
async function stands(){
  const p=page(1812,1740)
  p.head('Set the stall for the day','Same camera  /  Four starting points')
  const data=[
    ['Orchard','2.76 m   /   4 crates   /   83% stock   /   Scale'],
    ['Roots','2.28 m   /   3 crates   /   100% stock   /   Scale'],
    ['Florist','2.53 m   /   4 pails   /   94% stock'],
    ['Packing','1.95 m   /   3 crates   /   0% stock']
  ]
  for (let i=0;i<data.length;i++){
    let [id,caption]=data[i],x=48+i%2*870,y=183+Math.floor(i/2)*775
    await p.place('Stand-'+id,x,y,846,663)
    p.put(label(x,y+711,['Orchard','Root cellar','Flower shop','Closing time'][i],31,pin,700))
    p.put(label(x,y+748,caption,24,ink,500))
  }
  await p.save('05-Four-stand-presets')
}
async function shops(){
  const p=page(1884,2310)
  p.head('Four shops, all the way around','6 × 6 m lots  /  Removable roofs')
  const names=['Cider-House','Dairy','Flower-House','Bakehouse']
  for (let j=0;j<3;j++){
    let x=220+551*j
    p.put(label(x,203,['STREET FRONT','BACK AND SIDE','ROOF AND GABLES HIDDEN'][j],22,brick,700,2))
    for(let i=0;i<4;i++){
      let y=229+i*518
      await p.place(names[i]+'-'+['front','back','inside'][j],x,y,533,496)
      if (!j) {
        p.put(label(38,y+205,'0'+(i+1),22,teal,600,2))
        p.put(label(38,y+257,['Cider','Dairy','Flower','Bakehouse'][i],28,pin,700))
        p.put(label(38,y+291,['House','','House',''][i],28,pin,700))
      }
    }
  }
  await p.save('06-Shops-front-rear-interior')
}
async function plans(){
  const p=page(2024,1250)
  p.head('Two ways through the market','45 × 45 m  /  3 m grid  /  North up')
  for (let i=0;i<2;i++){
    let x=46+976*i
    await p.place(['Hall-Square-plan','Open-Street-plan'][i],x,184,952,952)
    p.put(label(x,1183,['Hall Square','Open Street'][i],34,pin,700))
    p.put(label(x,1220,['The hall runs north to south. Enter from the pennants.','The hall runs east to west. Shop along the central lane.'][i],25,ink,500))
  }
  await p.save('10-Two-block-plans')
}
async function hall(){
  const p=page(1920,1650)
  p.head('Inside the exchange','9 × 12 m  /  Eight vendor bays')
  await p.place('hall',40,184,910,732)
  await p.place('hall-open',970,184,910,741)
  p.put(label(42,976,'Copper roofs and glazed lights',30))
  p.put(label(972,976,'Roof hidden',30))
  await p.place('aisle',40,1010,790,594)
  await p.place('canopy',1051,1010,790,594)
  p.put(label(889,1207,'08',49,brick,700))
  p.put(label(885,1257,'BAYS',19,ink,700,2))
  p.put(label(873,1386,'3 m',39,brick,700))
  p.put(label(874,1428,'GRID',19,ink,700,2))
  await p.save('09-Covered-hall')
}
async function people(){
  const p=page(1920,1150)
  p.head('The morning crew','Four static figures  /  Separate GLB files')
  await p.place('people',32,178,1856,851)
  for(let k=0;k<4;k++){
    let x=282+k*452
    p.put(label(x,1080,['Ada','Theo','Viola','Tom'][k],33,pin,700,0,'text-anchor="middle"'))
    p.put(label(x,1122,['Greengrocer','Cook','Florist','Porter'][k],23,ink,500,0,'text-anchor="middle"'))
  }
  await p.save('07-Market-crew')
}
async function handPlate(){
  const p=page(1860,1854)
  p.head('Hands at work','Four static figures  /  Eight posed hands')
  await p.place('grip/story',48,184,872,547)
  await p.place('grip/handoff',940,184,872,538)
  p.put(label(48,779,'Ada offers a sample',30))
  p.put(label(940,779,'Theo reaches for the apple',30))
  const images=[
    ['offer-side','Fingertips support the fruit'],
    ['towel','Folded cotton cloth'],
    ['basket','Curved basket handle'],
    ['flowers','Wrapping a bouquet'],
    ['carry','A crate of pears'],
    ['grip','Support under the base']
  ]
  for(let i=0;i<images.length;i++){
    let x=48+i%3*595,y=821+Math.floor(i/3)*505
    await p.place('grip/'+images[i][0],x,y,574,427)
    p.put(label(x,y+469,images[i][1],26,pin,600))
  }
  await p.save('19-Hands-at-work')
}
async function catalogue(){
  let required=[
    ['02-Market-morning','focus'],['03-Hall-Square','Hall-Square'],['04-Open-Street','Open-Street'],
    ['08-Carts-tools-goods','wares'],['11-First-Sale','first'],['12-Module-library','modules'],
    ['13-Square-1500','square-at-market'],['14-Fruit-and-weights','fruit'],['15-Farm-stand','exchange'],
    ['16-Street-market','promenade'],['17-Apple-press','press-inside'],['18-Dairy-counter','cheese-inside'],['20-Apple-for-the-cook','grip/story']
  ]
  for (let [name,input] of required){
    await jpeg(sharp(pic(input)),94).toFile(path.join(media,name+'.jpg'))
  }
  fs.copyFileSync(pic(process.env.MD_HERO||'together'),path.join(media,'01-Itch-cover-1260x1000.png'))
  const id=await sharp(path.join(media,'01-Itch-cover-1260x1000.png')).metadata()
  if(id.width!==1260||id.height!==1000)throw Error('Unexpected cover dimensions')
  for(const name of ['first','focus','people','fruit','hall','hall-open','canopy','Hall-Square','Open-Street','Hall-Square-plan','Open-Street-plan','modules','wares','stall-at-hall','press-inside','cheese-inside','Stand-Orchard','Stand-Roots','Stand-Florist','Stand-Packing']){
    const w=name.endsWith('plan')?900:name.startsWith('Stand-')?842:name==='people'?1336:1216
    await jpeg(sharp(pic(name)).resize({width:w,withoutEnlargement:true}),89).toFile(path.join(guide,name+'.jpg'))
  }
  for (const [input,label] of [['06-Shops-front-rear-interior','shops'],['10-Two-block-plans','plans'],['19-Hands-at-work','hands']]){
    await jpeg(sharp(path.join(media,input+'.jpg')).resize({width:1420}),91).toFile(path.join(guide,label+'.jpg'))
  }
  await jpeg(sharp(pic('grip/diagram')).resize({width:930}),91).toFile(path.join(guide,'grip-map.jpg'))
  for(const k of Object.keys(files.library)){
    await jpeg(sharp(path.join(work,'icons',k+'.png')).resize(210,210),87).toFile(path.join(thumbs,k+'.jpg'))
  }
  fs.copyFileSync(path.join(__dirname,'Listing-EN.md'),path.join(root,'Listing/Listing-EN.md'))
  fs.copyFileSync(path.join(__dirname,'Seller-notes.md'),path.join(root,'Listing/Seller-notes.md'))
  const names=fs.readdirSync(media).sort().filter(n=>/\.(jpg|png)$/.test(n))
  const index={}
  for(const f of names){
    let file=path.join(media,f), m=await sharp(file).metadata()
    index[f]=[m.width,m.height,fs.statSync(file).size]
  }
  fs.writeFileSync(path.join(checks,'Media.json'),JSON.stringify(index,null,2))
  console.log('Prepared',names.length,'listing frames and',Object.keys(files.library).length,'guide thumbnails')
}
;(async()=>{cleanRenders();await stands();await shops();await people();await plans();await hall();await handPlate();await catalogue()})().catch(e=>{console.error(e);process.exitCode=1})
