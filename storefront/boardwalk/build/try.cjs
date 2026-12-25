const {chromium}=require('playwright'),{W,K}=process.env, url=require('url'),fs=require('fs');
(async()=>{const br=await chromium.launch({headless:true,executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--disable-background-networking','--enable-unsafe-swiftshader']});
try{
 const pg=await br.newPage({offline:true,acceptDownloads:true,viewport:{width:1440,height:930}});pg.setDefaultTimeout(8500);
 let count=0;pg.on('pageerror',e=>console.log('pageerror',e.message));pg.on('console',m=>{if(count++<6) console.log(m.type(),m.text().slice(0,180))})
 await pg.goto(url.pathToFileURL(K+'/START.html').href,{waitUntil:'domcontentloaded'});
 await pg.waitForSelector('#rendering[hidden]',{state:'attached',timeout:15000});
 const screenshot=async n=>{await pg.waitForTimeout(330);await pg.screenshot({path:W+'/'+n+'.jpg',quality:90})};
 await screenshot('early');
 console.log(await pg.evaluate(()=>[document.title,document.querySelectorAll('canvas').length,document.querySelector('#download').disabled,document.querySelector('#orbitHint').textContent]));
 await pg.click('[data-view=parts]');await screenshot('early-parts');
 await pg.click('[data-view=detail]');await screenshot('early-close');
 await pg.click('#tabIndex');await screenshot('early-index');
}finally{await br.close()}})().catch(e=>{console.error(e);process.exit(1)})
