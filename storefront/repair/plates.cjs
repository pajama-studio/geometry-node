const f=require('fs'),path=require('path'),sharp=require('sharp')
const W=process.env.WORKQC, R=process.env.R+'/Review'
const prefix=key=>({RT:'Room to Talk',LL:'Lakeside Life',MX:'Market Day · 1.1',MD:'Market Day · 1.0',QB:'Quayside Block',Q1:'Quayside'}[key]||key);
function label(s,x,y,size,fill='#163c36',b=false){return '<text x="'+x+'" y="'+y+'" font-family="Helvetica Neue,Helvetica,Arial,sans-serif" font-size="'+size+'" fill="'+fill+'" font-weight="'+(b?700:400)+'">'+s.replaceAll('&','&amp;').replaceAll('<','&lt;')+'</text>'}
function text(svg,w,h){return {input:Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'">'+svg+'</svg>'),left:0,top:0}}
async function put(w,h,items,target){
 await sharp({create:{width:w,height:h,channels:3,background:'#f7f5ef'}}).composite(items).jpeg({quality:95,chromaSubsampling:'4:4:4'}).toFile(target)
}
async function tile(name,w,h,x,y){return {input:await sharp(name).resize(w,h,{fit:'contain',background:'#eeeae1'}).png().toBuffer(),left:x,top:y}}
async function compare(ed,k,subject,title,caption,stem){
 const w=1760,h=914,imgs=[]
 let s=label(title,38,54,36,'#173730',true)+label(caption,40,95,22,'#495952')
 for(let i=0;i<2;i++){
  const x=i*851+39
  imgs.push(await tile(W+'/'+(i?ed:'before')+'/portraits/'+k+'/'+subject+'.png',831,697,x,148))
  s+=label(i?'REVISED':'RELEASED',x+1,133,18,i?'#096553':'#9a462c',true)
 }
 s+=label('PAJAMA MINIATURES     /     '+prefix(k)+'     /     '+subject+'     /     Blender Cycles    ·    Reopened GLB    ·    Identical camera and lighting',40,h-27,18,'#52645d')
 imgs.push(text(s,w,h));await put(w,h,imgs,R+'/'+stem+'.jpg')
}
async function sheets(ed,key){
 const dir=W+'/'+ed+'/portraits/'+key
 if(!f.existsSync(dir))return
 const names=f.readdirSync(dir).filter(n=>n.endsWith('.png')&&!['Knee.png','Front.png','Rear.png','Sleeve.png'].includes(n)&&!n.includes('-side'))
 for(let i=0;i<names.length;i+=6){
  let imgs=[],s=label(prefix(key)+'    /    '+(ed==='before'?'Original files':'Revised files')+'    /    '+(i+1)+'–'+Math.min(i+6,names.length),28,41,26,'#173730',true)
  let w=1800,h=60+Math.min(3,Math.ceil((names.length-i)/2))*726
  for(const [j,n] of names.slice(i,i+6).entries()){
   const x=26+884*(j%2),y=65+Math.floor(j/2)*726
   imgs.push(await tile(dir+'/'+n,863,669,x,y))
   s+=label(n.slice(0,-4).replaceAll('-',' '),x+3,y+700,22)
  }
  imgs.push(text(s,w,h));await put(w,h,imgs,R+'/'+ed+'-'+key+'-'+(1+(i/6))+'.jpg')
 }
}
async function main(){
 const [ed,mode]=process.argv.slice(2)
 if(mode==='sheets'){
  for(const key of process.argv.slice(4))await sheets(ed,key)
 }else if(mode==='actor'){
  const [k,subject,title,caption,stem]=process.argv.slice(4)
  await compare(ed,k,subject,title,caption,stem)
 }else{
  for(const name of ['Knee','Front','Rear','Sleeve']){
   if(name==='Sleeve'&&ed==='trial')continue
   await compare(ed,'RT',name,'Room to Talk    /    '+(name==='Sleeve'?'Shoulder, elbow and cuff':'Seated knee · '+({Knee:'side',Front:'front',Rear:'back'})[name]),name==='Sleeve'?'A single sleeve surface follows the turn of the arm. The cuff border shares its vertices.':'The old thigh and shin intersected. The new trousers form one continuous mesh from both hems through the seat.',(ed==='trial'?'First-fit-':'')+name)
  }
 }
}
main().catch(e=>{console.error(e);process.exitCode=1})

