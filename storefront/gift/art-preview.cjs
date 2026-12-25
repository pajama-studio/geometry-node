const fs=require('node:fs'),{createCanvas}=require('../build/art-deps/node_modules/@napi-rs/canvas');
const src=['logic','scenery','water','board'].map(n=>fs.readFileSync(__dirname+'/'+n+'.js','utf8')).join('\n');
const draw=Function('ctx','height','index','cover','time','scale',src+'\nctx.scale(scale,scale);paintStatic(ctx,height,index);vignette(time,height,index,ctx);let r=routes[index];if(cover)drawTitleArt(time,index);else drawBoard(time,r,r.state,trace(r.state),{held:-1,hover:-1,hint:0});dynamicFinish(time,index)');
for(let [name,h,s,cover] of [['Gift-front',700,0,true],['Gift-map',700,1,false],['Gift-mobile',1290,2,false]]){
  const canv=createCanvas(1000,h);
  draw(canv.getContext('2d'),h,s,cover,4.355,1);
  fs.writeFileSync(process.env.LAUNCH+'/Gift/'+name+'.png',canv.toBuffer('image/png'));
}
