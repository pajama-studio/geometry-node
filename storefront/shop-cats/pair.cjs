const {plate,guide,ink,paper,cream,lime,plum,dust}=require('./plates.cjs')
const {K,F,W,M}=process.env,join=require('path').join
;(async()=>{
 const {mark,txt,head,image,jpg,box}=plate(1980,1160,paper)
 await mark(1428,108,49)
 head('Two ways to play Pip',76,136,104)
 const refs=[['default','Original','Pip  /  Marmalade'],['browser','Studio export','Blue smoke  /  Wider face  /  Shorter ears']]
 for(const [i,[name,line,edits]]of refs.entries()){
    const x=77+923*i
    await image(join(W,'study',name+'-cup-0-56.png'),x,212,904,730,'contain',18)
    txt(line,x,1029,53,'Fat',ink,'left',-1.1)
    txt(edits,x,1084,28,'Mono',plum)
 }
 const path=await jpg('19-Same-frame-two-looks')
 for(const r of [F,K])await guide(path,join(r,'Guide'),'Comparison',1490)
 await guide(join(W,'study','default-cup-0-36.png'),join(F,'Guide'),'Paw',980)
})().catch(e=>{console.error(e);process.exitCode=1})
