// Label and arrange final individual renders. Each subject remains in its own frame.
const fs=require('fs'),path=require('path'),sharp=require('sharp');
const {K,W,M}=process.env;const models=JSON.parse(fs.readFileSync(path.join(W,'atlas-index.json'))).catalog;
const ink='#143b40',red='#ad402b',paper='#f8f3e5';
async function board(items,cols,cell,h,nm,title,note,sub){
 const rows=Math.ceil(items.length/cols),x0=57,y0=189,w=cols*cell+2*x0,height=rows*(h+57)+y0+84;
 const parts=[];let txt='<g fill="'+ink+'"><text x="57" y="95" font-family="Georgia,serif" font-size="81" letter-spacing="-2">'+title+'</text><text text-anchor="end" x="'+(w-x0)+'" y="87" font-family="Arial,sans-serif" font-size="26" font-weight="bold" letter-spacing="4">PAJAMA MINIATURES</text></g>';
 txt+='<text x="61" y="148" fill="'+red+'" font-family="Arial,sans-serif" font-size="26" font-weight="bold" letter-spacing="1.4">'+note+'</text>';
 for(let i=0;i<items.length;i++){
  const m=items[i];const left=x0+cell*(i%cols),y=y0+Math.floor(i/cols)*(h+57);
  const pic=await sharp(path.join(W,m.id<=100?'towers':'harbour',m.label+'.png')).resize(cell-18,h,{fit:'contain',background:'#c6c9bc'}).png().toBuffer();
  parts.push({input:pic,left:left+9,top:y});
  const text=m.name.replaceAll('&','&amp;');
  const size=text.length>16?18:21;
  txt+='<text x="'+(left+cell/2)+'" y="'+(y+h+28)+'" font-family="Arial,sans-serif" font-size="'+size+'" text-anchor="middle" fill="'+ink+'"><tspan fill="'+red+'" font-size="18" font-weight="bold">'+m.code+' · </tspan>'+text+'</text>';
 }
 txt+='<path d="M57 '+(height-81)+' H'+(w-x0)+'" fill="none" stroke="#afa994" stroke-width="2"/><text x="57" y="'+(height-32)+'" fill="'+ink+'" font-family="Arial,sans-serif" font-size="25">'+sub+'</text>';
 const plate=Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+height+'">'+txt+'</svg>');
 parts.push({input:plate,top:0,left:0});
 await sharp({create:{width:w,height,channels:3,background:paper}}).composite(parts).jpeg({quality:95,mozjpeg:true,chromaSubsampling:'4:4:4'}).toFile(path.join(M,nm+'.jpg'));
 console.log(nm,w,height)
}
(async()=>{
 await board(models.slice(0,100),10,302,338,'22-All-100','Beacon Atlas','100 LIGHTHOUSES    /    19 FAMILIES    /    ONE ISLAND','Each model is framed individually. Use Models.csv to compare actual dimensions.');
 await board(models.slice(100),10,315,274,'23-Harbour-collection','Along the waterfront','50 COMPANION PIECES    /    BUILDINGS, BOATS, PLANTS, ROCKS AND FURNITURE','Plants include five sets of three sizes. All items are available as separate GLB files.');
 await board([2,3,12,21,29,47,73,82,86,91,95,98].map(i=>models[i-1]),4,434,495,'24-Lanterns-and-keepers','Lanterns and keepers','A DOZEN STATIONS FROM BEACON HILL','All twelve are included in the island scene. The full collection has 100 lighthouses.');
})().catch(e=>{console.error(e);process.exit(1)})
