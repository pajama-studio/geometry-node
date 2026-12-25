/* Alternate proof sheet for a store with a 2160 px vertical limit. */
const {batch,board}=require('./jacket.cjs'),path=require('path');
(async()=>{
 const p=batch(3),n=204,w=n*10+80,ink='#0d3843',c=board(w,w,ink);
 c.words('Low Tide',41,53,43,'#fff2d3');c.words('100 MOVING MINIATURES   /   001 TO 100',w-40,51,26,'#9bdbcc','Mono','right');
 for(let i=0;i<100;i++){
  let x=40+n*(i%10),y=69+n*Math.floor(i/10),k=String(i+1).padStart(3,'0');
  await c.image(p.file(k),x,y,n-5,n-5);c.fill(x,y,46,28,ink);c.words(k,x+21,y+21,17,'#fff2d3','Mono','center')
 }
 let q=await p.jpeg(c.data(),path.join(process.env.BELL,'Receipts','LW03-Itch-100.jpg'),w,90);
 console.log(q.width,q.height,q.size)
})()
