const {chromium}=require('playwright'),url=require('url');
(async()=>{let b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--enable-unsafe-swiftshader']});
try{let p=await b.newPage({viewport:{width:320,height:568},offline:true});
await p.goto(url.pathToFileURL(process.env.K+'/START.html').href+'#explore');await p.locator('.stage.ready').waitFor();
for(let h of ['#explore','#town/065','#map','#catalogue','#guide']){
 await p.evaluate(x=>location.hash=x,h);await p.waitForTimeout(180);
 console.log(h, await p.evaluate(()=>[document.body.scrollWidth,document.documentElement.scrollWidth,[...document.querySelectorAll('body *')].filter(x=>x.getBoundingClientRect().right>320).map(x=>[x.id,x.className,Math.round(x.getBoundingClientRect().right)]).slice(0,9)]));
 if(h==='#explore')await p.screenshot({path:process.env.W+'/small.jpg'})
 }
}finally{await b.close()}})()
