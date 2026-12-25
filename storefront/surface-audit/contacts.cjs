const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas')
const fs=require('fs'),sharp=require('sharp'),{W,QA}=process.env,root=W+'/gpu/',out=QA+'/Evidence/Draw-order/'
const mode=process.argv[2]||'restore',tests=JSON.parse(fs.readFileSync(root+mode+'-test.json'))
for(let [name,key] of [['nunito-950','Head'],['nunito-820','Label'],['jetbrains-mono-750','Type']])GlobalFonts.registerFromPath('../shop-cats/build/temp/'+name+'.ttf',key)
async function sheet(name,caption){
 const list=tests.filter(t=>t.model===name)
 const token=name.replace(/[^a-zA-Z0-9-]/g,'-'),prefix=token+'-'+list[0].lod
 const c=createCanvas(1968,1570),q=c.getContext('2d')
 function rect(x,y,w,h,k){q.fillStyle=k;q.fillRect(x,y,w,h)}
 function type(x,y,t,n,f='Label',ink='#121212'){q.fillStyle=ink;q.font=n+'px '+f;q.fillText(t,x,y)}
 rect(0,0,1968,1570,'#f4f3ed');rect(54,44,14,20,'#c4db22')
 type(83,62,'PAJAMA MINIATURES    /    BELLWATER    /    SURFACE REVIEW',20,'Type')
 type(53,133,caption,59,'Head')
 type(1492,120,'WEBGL 2    /    '+list[0].lod.toUpperCase()+' LEVEL',23,'Type','#6f3db4')
 rect(54,160,1860,2,'#121212')
 for(let [i,s]of ['Original order','Reversed order','Changed pixels'].entries())type(55+i*625,208,s,27,'Head')
 for(let [i,t] of list.entries()){
  const k=prefix+'-'+t.mode
  const row=234+i*604
  for(let [j,b]of ['forward','reverse','marked'].entries())q.drawImage(await loadImage(root+k+'-'+b+'.png'),54+625*j,row,608,544)
  rect(54,row+540,1860,1.3,'#dedbd2')
  type(54,row+576,(i?'Revised':'Original')+'     /     '+t.faces.toLocaleString('en-US')+' triangles',20,'Type')
  type(1304,row+576,t.views[0].different.toLocaleString('en-US')+' pixels in this view',20,'Type',i?'#6f3db4':'#121212')
 }
 rect(54,1438,1860,2,'#121212')
 type(54,1490,'Each pair uses the same camera and mesh. Purple marks pixels that shifted by over 5 of 255 in any colour channel.',25)
 type(54,1530,'Offline WebGL test on the decoded game geometry. Unlit vertex colour, no antialiasing. The live game is unchanged.',23,'Label','#4e4b55')
 await sharp(c.toBuffer('image/png')).jpeg({quality:95,chromaSubsampling:'4:4:4'}).toFile(out+token+'.jpg')
}
async function main(){
 fs.mkdirSync(out,{recursive:true})
 for(let [n,title]of [['market/Stand-Tea','Tea stall awning'],['market/Stand-Orchard','Orchard stall awning'],['d2','A shop at a distance'],['market/Coffee-Mill','Coffee mill'],['rail/Post','Postal carriage'],['qb/Pavement-3x3','Quayside paving'],['d15','Root vegetable stall'],['bell/Lake-Bay','Rescue station'],['house/07-*','Hillside house'],['boat','Harbour boat']])await sheet(n,title)
 fs.copyFileSync(root+mode+'-test.json',out+'WebGL.json')
}
main().catch(e=>{console.error(e);process.exitCode=1})
