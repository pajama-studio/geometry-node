// Contact sheets made from released meshes in the team files. No hand-painted repairs.
const sharp=require('sharp'),fs=require('fs'),path=require('path'),p=path.join
const root=process.env.MD_OUT,work=process.env.MD_WORK,kit=p(root,'Town-at-Work'),vf=p(root,'Verification','Visual'),icons=p(kit,'Portraits')
for(const u of [vf,icons])fs.mkdirSync(u,{recursive:true})
const list=JSON.parse(fs.readFileSync(p(kit,'Catalogue.json'))).roles
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;')
const text=(x,y,size,fill,str,weight=400)=>'<text x="'+x+'" y="'+y+'" font-size="'+size+'" font-weight="'+weight+'" fill="'+fill+'" font-family="Avenir Next,Helvetica Neue,Arial,sans-serif">'+esc(str)+'</text>'
const paper='#fbf6ea',ink='#17382f',dark='#7d3924'
async function draw(group,mode){
 let people=list.slice((group-1)*10,group*10),hand=mode=='palms',w=hand?626:838,h=hand?470:665
 let cols=2,rows=5,m=44,g=24,header=125,pitch=h+72,W=2*m+cols*w+(cols-1)*g,H=header+rows*pitch+24
 let svg='<svg xmlns="http://www.w3.org/2000/svg" width="'+W+'" height="'+H+'"><rect width="100%" height="100%" fill="'+paper+'"/>'
 svg+=text(m,43,21,dark,'TOWN AT WORK     /     PAJAMA MINIATURES     /     '+(hand?'GRIP CONTACTS':'FRONT + REVERSE'),600)
 svg+=text(m,92,37,ink,String(group).padStart(2,'0')+'   '+people[0].team,700)
 let images=[]
 for(let i=0;i<10;i++){
   let o=people[i],src=p(work,mode,o.code+'.png'),left=m+i%2*(w+g),top=header+Math.floor(i/2)*pitch
   let im=sharp(src)
   images.push({input:await im.clone().resize(w,h,{fit:'fill'}).png().toBuffer(),left,top})
   svg+=text(left,top+h+37,hand?23:28,ink,o.code.slice(0,3)+'    '+(hand?o.kit:o.job),600)
   if(!hand) await im.extract({top:0,left:0,width:528,height:838}).resize(414).jpeg({quality:91,mozjpeg:true}).toFile(p(icons,o.code+'.jpg'))
 }
 svg+='</svg>'
 await sharp(Buffer.from(svg)).composite(images).jpeg({quality:93,mozjpeg:true}).toFile(p(vf,(hand?'Hands-':'Views-')+String(group).padStart(2,'0')+'.jpg'))
 console.log(group,mode)
}
;(async()=>{let groups=process.argv.slice(2).map(Number)
for(let j of groups.length?groups:Array.from({length:10},(_,i)=>i+1))for(let k of ['duets','palms'])await draw(j,k)})().catch(e=>{console.error(e);process.exit(1)})

