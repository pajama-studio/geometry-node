const {chromium}=require("playwright");const path=require("path"),url=require("url");
(async()=>{
let b=await chromium.launch({headless:true,executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--disable-background-networking','--enable-unsafe-swiftshader']});
try{
let page=await b.newPage({offline:true,viewport:{width:1350,height:820}});
page.on('pageerror',err=>console.log('ERROR',err.message));page.on('console',m=>console.log(m.type(),m.text().slice(0,230)));
await page.goto(url.pathToFileURL(process.env.K+'/START.html').href);
const grab=async (tag)=>{await page.waitForTimeout(480);let data=await page.evaluate(()=>[document.querySelector("#place").textContent,document.querySelector(".stage").className,document.body.scrollWidth,document.body.scrollHeight]);console.log(tag,data);await page.screenshot({path:process.env.W+'/ui-'+tag+'.jpg',quality:92})};
await page.locator('.stage.ready,.stage.no3d').waitFor({timeout:25000});await grab('01');
await page.locator('[data-id="2"]').click();await grab('02');
await page.locator('#solo').click();await grab('03');await page.locator("#night").click();await grab('04');
await page.locator('#nav-catalogue').click();await grab('05');await page.setViewportSize({width:390,height:844});await grab('06');await page.locator('#nav-explore').click();await grab('07');await page.locator('[data-id="12"]').click();await grab('08');
}finally{await b.close()}
})();
