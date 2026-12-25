const path=require("path"),{batch,board,paper,ink,purple,lime}=require('./jacket.cjs');
(async()=>{
 let p=batch(3),b=board(1616,887,paper);
 const root=path.resolve('build/shots/roundcheck');
 b.words('Coconut cabin',35,71,53,ink);
 b.words('053    /    MATCHED CAMERA    +    LIGHTS',1577,65,23,purple,'Mono','right');
 for(const [i,key]of ['before','after'].entries()){
  let x=35+i*779;
  await b.image(path.join(root,'Lid-'+key+'.png'),x,100,766,706);
  b.dot(x+16,842,11,i?purple:ink);b.words(i?'Curved paths and rounded suckers':'First pass',x+37,854,30,ink,'Display')
 }
 await p.jpeg(b.data(),path.join(p.root,'Verification','Contour-study.jpg'),1616,94)
})()

