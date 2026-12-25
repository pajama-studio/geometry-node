// Assemble real Cycles frames into compact shop images and the offline guide.
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp')
const root=path.resolve(process.env.MD_OUT||path.join(__dirname,'Output'))
const work=path.resolve(process.env.MD_WORK||path.join(__dirname,'../build/market-1.1'))
const preview=process.argv.includes('--proof')
const src=path.join(work,preview?'draft':'press')
const media=preview?path.join(work,'media-proof'):path.join(root,'Listing/Media')
const guide=preview?path.join(work,'guide-proof'):path.join(root,'Market-Day/Guide')
const thumbs=path.join(guide,'Index')
const checks=path.join(root,'Verification')
const files=JSON.parse(fs.readFileSync(path.join(checks,'Build.json'),'utf8'))
for (const d of [guide,thumbs,media])fs.mkdirSync(d,{recursive:true})
const pin='#143f3a',forest='#184a45',teal='#427165',ink='#3f584f',paper='#f8f2e4',leaf='#91b9a0',brick='#a33b29',gold='#efb753'
const style='font-family="Helvetica Neue, Arial, sans-serif"'
const pic=k=>k.startsWith('icon/')?path.join(work,'icons',k.slice(5)+'.png'):k.startsWith('grip/')?path.join(checks,'Details',k.slice(5)+'.png'):path.join(src,k+'.png')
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
const escape=v=>String(v).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
const buildings=['Honey-House','Cider-House','Dairy','Bakehouse','Coffee-Mill','Tea-Garden','Flower-House','Fish-Exchange','Potter-Studio']
const toys=Object.entries(files.library)
const blocks=['Hall-Square','Canal-Market','Honey-Gardens','Open-Street']
const stages=['First-Sale','Honey-Kiosk','Tea-Lane','Kiln-Yard','Ferry-Landing','Stocked-Hall']
const tentNames=toys.filter(([name])=>name.startsWith('Stand-')&&name!=='Stand-Hall').map(([key,d])=>[key,d.description.split(' / ')[0],Number(d.extent[0]).toFixed(2)+' m'])
const centre='text-anchor="middle"'
const end='text-anchor="end"'
const plain=name=>name.replaceAll('-',' ')
const id=n=>String(n).padStart(3,'0')
const register={}
async function save(name,obj,quality=93){
  const file=path.join(media,name+'.jpg')
  const meta=await jpeg(obj,quality).toFile(file)
  register[path.basename(file)]=[meta.width,meta.height,meta.size]
}
async function copyPng(key,name){
  const file=path.join(media,name+'.png')
  fs.copyFileSync(pic(key),file)
  cleanRender(file)
  const m=await sharp(file).metadata()
  register[path.basename(file)]=[m.width,m.height,fs.statSync(file).size]
}
async function grid(name,title,caption,items,cols,cellW,cellH,opts={}){
  const px=opts.outer||36,gap=opts.gap||19,rows=Math.ceil(items.length/cols)
  const labelH=opts.small?54:(opts.labels||72)
  const width=2*px+cols*(cellW+gap)-gap
  const height=176+rows*(cellH+labelH+gap)-gap+px
  const cells=[]
  let design=rect(0,0,width,142,pin)+rect(0,138,width,4,gold)
  design+=label(px,44,'PAJAMA MINIATURES     /     002      +      MARKET DAY',20,'#cbded0',600,3.6)
  design+=label(px-2,108,escape(title),50,paper,500,.1,'font-family="Georgia, serif"')
  design+=label(width-px,105,escape(caption),24,'#efdcaf',600,.3,end)
  let j=0
  for(const it of items){
    const [k,text,value]=it
    const x=px+(j%cols)*(cellW+gap),y=176+Math.floor(j/cols)*(cellH+labelH+gap)
    const obj=sharp(pic(k))
    const input=await obj.resize(cellW,cellH,{fit:'contain',background:paper,position:'centre'}).png().toBuffer()
    cells.push({input,left:x,top:y})
    if(opts.small){
      design+=label(x+1,y+cellH+32,id(opts.start+j),19,brick,600,.2)
      design+=label(x+46,y+cellH+32,escape(text),21,pin,600,.06)
    }else{
      const size=opts.size||28
      design+=label(x+3,y+cellH+44,escape(text),size,pin,600)
      if(value)design+=label(x+cellW-2,y+cellH+43,escape(value),22,brick,500,.25,end)
      design+=rect(x,y+cellH+labelH-1,cellW,1,'#d4cebb')
    }
    j++
  }
  const svg='<svg xmlns="http://www.w3.org/2000/svg" width="'+width+'" height="'+height+'"><g '+style+'>'+design+'</g></svg>'
  cells.push({input:Buffer.from(svg),left:0,top:0})
  await save(name,sharp({create:{width,height,channels:3,background:paper}}).composite(cells),opts.q||93)
  console.log('Assembled',name,width,height)
}
async function editorial(){
  await copyPng('market-cover','01-Itch-cover-1260x1000')
  await copyPng('square-at-market','02-Square-1500')
  await save('03-Market-Town',sharp(pic('Market-Town')),95)
  await grid('04-Four-blocks','A different market on each corner','Four separate 45 × 45 m scenes',
    blocks.map((key,i)=>[key,plain(key),['Eight hall pitches','Canal and landing','Gardens and bandstand','Outdoor stall rows'][i]]),2,936,728)
  await grid('05-Furnished-shops','Nine shops with working spaces','6 × 6 m sites   /   Roofs hidden',
    buildings.map(k=>[k+'-inside',plain(k)]),3,615,573)
  await grid('06-Stall-presets','Choose a trade','Twelve presets   /   One camera',tentNames,4,500,390,{size:24})
  await grid('07-Hands-at-work','Small gestures','Six close views of the posed figures',[
    ['grip/offer','Ada offers an apple'],['grip/brush','Noor paints a vase'],['grip/comb','Rosa shows the comb'],
    ['grip/tray','Mara balances a tray'],['grip/grip','Tom steadies a crate'],['grip/pail','Eli carries the catch']],3,678,517,{size:27})
  await grid('08-Make-a-town','Turn a block and move the canal','Town planner   /   84 × 84 m',[
    ['town-plan','Supplied scene','Market Town'],['new-plan','From a planner code','C1-S2-G0-H3']],2,1108,1108)
  await grid('09-Start-small','Six scenes to open first','Standalone files   /   Ground dimensions',
    stages.map((k,i)=>[k,plain(k),['6 × 6 m','9 × 9 m','9 × 12 m','12 × 12 m','15 × 12 m','9 × 12 m'][i]]),3,668,530)
  await grid('10-Shopfronts','From bread to ceramics','Nine furnished shops   /   Street side',
    buildings.map(k=>[k+'-front',plain(k)]),3,615,573)
  await grid('11-Kiosk-builder','Build a timber kiosk','Three presets   /   One to six bays',[
    ['shell-hatch','Hatch','3 × 3 m'],['shell-cafe','Café','3 × 6 m'],['shell-arcade','Arcade','3 × 12 m']],3,696,569)
  await grid('12-People','Meet the market','Eight static figures   /   Front and back',[
    ['people-0','Ada, Theo, Viola and Tom'],['people-1','Rosa, Eli, Mara and Noor'],
    ['people-rear-0','Porter, florist, cook and greengrocer'],['people-rear-1','Potter, barista, fishmonger and beekeeper']],2,1036,458)
  await grid('13-Rear-elevations','The back of the shops','Rear doors, service windows and roofs',
    buildings.map(k=>[k+'-back',plain(k)]),3,615,573)
  const room=k=>k==='Cider-House'?'press-inside':k==='Dairy'?'cheese-inside':k+'-room'
  await grid('14-Inside-the-shops','From behind the counter','One storey   /   Interior camera views',
    buildings.map(k=>[room(k),plain(k)]),3,696,503)
  await grid('15-Open-hall','The Exchange Hall','Eight indoor pitches on a 9 × 12 m site',[
     ['Stocked-Hall','Stocked Hall','Complete scene'],['hall-open','Ironwork and stall layout','Roof hidden']],2,982,799)
  await grid('16-Animals-and-deliveries','Between the stalls','Eight animals   /   A selection of delivery pieces',[
    ['animals','Small visitors'],['delivery','Delivery round']],2,1054,671)
  await grid('17-Honey-kiosk','From seven parts to a shop','Exploded view and dressed scene',[
    ['hatch-parts','Kiosk shell','Hatch preset'],['honey-scene','Honey Kiosk','With separate models']],2,1035,864)
  const singleShots=[
    ['18-Town-street','town-close'],['19-At-the-landing','quay'],['20-Honey-trade','honey-deal'],
    ['21-Under-the-awning','barista'],['22-Pottery-yard','potter'],['23-Canal-Market','canal-view'],
    ['24-Exchange-Hall','market-lane'],['25-Garden-bandstand','gardens-street'],['26-By-the-stalls','porter'],
    ['27-Shared-crossing','town-boulevard'],['28-Town-overhead','town-plan'],['29-Alternate-town','new-town'],
    ['30-Market-platform','modules'],['31-Ferry-Landing','Ferry-Landing'],['32-Kiosk-parts','hatch-parts']
  ]
  for(const [name,file] of singleShots)await save(name,sharp(pic(file)))
  for(let i=0;i<4;i++){
    const start=64*i+1
    await grid((33+i)+'-Index-'+id(start)+'-'+id(start+63),'The parts library  /  '+(i+1)+' of 4',
      'Separate GLB files   /   Individual scales',
      toys.slice(start-1,start+63).map(([k])=>['icon/'+k,k]),8,279,279,{small:true,start,gap:17,outer:32,q:92})
  }
  await copyPng('honey-cover','37-Honey-cover-1260x1000')
  await copyPng('town-itch','38-Town-cover-1260x1000')
  await copyPng('canal-cover','39-Canal-cover-1260x1000')
  await save('40-Overview-from-north',sharp(pic('town-back')))
}
async function pages(){
  for(const [code] of toys){
    await jpeg(sharp(pic('icon/'+code)).resize(256,256),86).toFile(path.join(thumbs,code+'.jpg'))
  }
  async function thumb(k,w=1000,target=k){
    const source=pic(k)
    await jpeg(sharp(source).resize({width:w,withoutEnlargement:true}),89).toFile(path.join(guide,target+'.jpg'))
  }
  for(const k of [...blocks,...stages,'Market-Town','modules'])await thumb(k,k==='Market-Town'?1560:720)
  for(const k of blocks)await thumb(k+'-plan',860)
  for(const k of ['market-cover','market-lane','hatch-parts','shells','hall-open','honey-hands','aisle','new-town','town-plan','new-plan','canal-view','potter','press-inside']){
    await thumb(k,['market-lane','new-town'].includes(k)?1510:1096)
  }
  for(const k of ['diagram','handoff','comb','basket','tray','brush'])await thumb('grip/'+k,800,'grip-'+k)
  for(const [k] of tentNames)await thumb(k,678)
  for(const k of buildings)await thumb(k+'-inside',584)
  for(const k of ['people-0','people-1'])await thumb(k,1200)
  console.log('Guide',fs.readdirSync(guide).length-1,'frames +',toys.length,'thumbnails')
}
async function main(){
  if(!preview)cleanRenders()
  await editorial()
  await pages()
  if(!preview){
    for(const q of ['Listing-EN.md','Seller-notes.md'])fs.copyFileSync(path.join(__dirname,q),path.join(root,'Listing',q))
    fs.copyFileSync(path.join(__dirname,'Seller-check.md'),path.join(checks,'Seller-check.md'))
    fs.writeFileSync(path.join(checks,'Media.json'),JSON.stringify(register,null,2))
  }
  console.log('Real-render gallery',Object.keys(register).length,'images')
}
main().catch(e=>{console.error(e);process.exit(1)})
