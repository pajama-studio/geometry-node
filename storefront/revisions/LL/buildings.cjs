// Contact sheet for construction review, using actual Blender studies.
const sharp=require('sharp'),path=require('node:path');
async function main(){
 const files=['Clockwater-Station','Parcel-Post','Ink-and-Paper','Palm-House','Mill','Silverlight','Needle-and-Thread','Lakeside-Inn'];
 const rows=['Clockwater Station','Parcel Post','Ink and Paper','Palm House','Mill and Oven','Silverlight Studio','Needle and Thread','Lakeside Inn'];
 const w=544, h=439,items=[];
 const line=(text,x,y,pt,face='Georgia',color='#244941',space=0)=>items.push({
   input:Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="2200" height="1150"><text x="'+x+'" y="'+y+'" font-family="'+face+'" font-size="'+pt+'" letter-spacing="'+space+'" fill="'+color+'">'+text+'</text></svg>'),left:0,top:0});
 line('LAKESIDE LIFE',31,39,20,'Helvetica','#994F37',5);
 line('Eight places by the lake',27,103,52);
 line('PAJAMA MINIATURES      /      ARCHITECTURE STUDIES',1515,88,18,'Helvetica','#805844',3.1);
 for (let i=0;i<8;i++){
   let left=28+i%4*w,top=141+Math.floor(i/4)*h;
   let input=await sharp(path.join(process.env.W,'studies',files[i]+'.png')).resize(w-17,h-65,{fit:'cover',position:'centre'}).png().toBuffer();
   items.push({input,left,top});
   line('0'+(i+1),left+2,top+h-25,22,'Helvetica','#A35E48',2.2);
   line(rows[i],left+58,top+h-24,30);
 }
 line('Exterior studies before furnishing and figures. Rendered from the models.',28,1078,23,'Helvetica','#59726E');
 await sharp({create:{width:2213,height:1150,channels:3,background:'#f5efe3'}}).composite(items).extract({left:0,top:0,width:2213,height:1150}).jpeg({quality:94,chromaSubsampling:'4:4:4'}).toFile(path.join(process.env.O,'Verification','Studies','Eight-places.jpg'));
}
main().catch(e=>{console.error(e);process.exit(1)})
