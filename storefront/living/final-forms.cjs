const path=require('path'),fs=require('fs'),{batch,board,paper,ink,purple,lime}=require('./jacket.cjs');
(async()=>{
 const p=batch(3),b=board(1544,2335,paper),root=path.resolve('build/shots/roundcheck');
 b.words('Low Tide',42,82,72,ink);b.words('MODEL REVIEW   /   SAME ANGLE & FRAME',1498,75,24,purple,'Mono','right');
 b.words('First pass',44,147,36,ink);b.fill(777,101,204,54,lime,8);b.words('Final mesh',790,139,31,ink);
 for(const [i,[key,text]]of [['Claw','001   /   Fiddler at noon'],['Lid','053   /   Coconut cabin'],['Cup','023   /   Broken china']].entries()){
  const y=167+i*713;
  await b.image(path.join(root,key+'-before.png'),44,y,721,645,'contain');
  await b.image(p.file(key),777,y,721,645,'contain');
  b.words(text,771,y+686,24,purple,'Mono','center');
 }
 await p.jpeg(b.data(),path.join(p.root,'Verification','Forms-final.jpg'),1544,95)
})()
