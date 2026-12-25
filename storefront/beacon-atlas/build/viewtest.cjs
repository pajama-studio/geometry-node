const {chromium}=require('playwright');const path=require('path');
(async()=>{
const browser=await chromium.launch({headless:true,executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--allow-file-access-from-files','--disable-background-networking','--enable-unsafe-swiftshader']});
try{
const pg=await browser.newPage({viewport:{width:1050,height:742},offline:true});
pg.on('pageerror',err=>console.log('ERROR',err.message));pg.on('console',msg=>console.log(msg.type(),msg.text().slice(0,350)));
await pg.goto('file://'+process.env.W+'/viewtest.html');
await pg.waitForFunction(()=>window.done===true,null,{timeout:22000});
for(const [id,solo]of [[0,false],[2,false],[2,true],[117,true]]){
 const metrics=await pg.evaluate(([id,solo])=>{world.see(id,solo);world.render();let a=performance.now();let result=world.render([525,371]);let t=performance.now()-a;world.render();return {time:t,pick:result,gl:world.gl.getError()};},[id,solo]);
 console.log(id,solo,metrics);await pg.screenshot({path:process.env.W+'/viewer'+id+solo+'.jpg',quality:91});}
}finally{await browser.close()}
})();
