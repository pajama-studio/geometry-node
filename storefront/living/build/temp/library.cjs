/* A private, self-contained local index. No remote scripts or API access. */
'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('node:assert/strict'),sharp=require('sharp');
const {join,basename}=path,base=process.env.BELL,records=join(base,'Receipts');
const staging=process.argv.includes('--proof'),active=staging?9:10;
function read(f){return fs.readFileSync(f,'utf8')}
function record(f){return JSON.parse(read(join(records,f+'.json')))}
const series=process.env.SERIES;
assert(/^https:\/\/drive\.google\.com\/drive\/folders\/[-\w]+$/.test(series));
const old=record('Earlier-ZIP-recheck'),unlinked=record('Earlier-synced-ZIPs'),recent=record('Drive-recheck-1-9');
const aliases=record('QB-200-local');
const storeChecks=staging?{items:0,archives:[]}:record('Storefront-test-copies');
const unpacked=staging?{products:[]}:record('Verified-extractions');
const actions=[record('Local-copies-1-9'),unlinked,aliases];
const ledgers=record('Original-receipts-1-9');
if(!staging)ledgers.push(...record('Original-receipts-10-10'));
if(!staging){
 recent.push(...record('Drive-recheck-10-10'));actions.push(record('Local-copies-10-10'),record('Windward-scratch'),storeChecks,unpacked);
}
assert(!old.bad.length&&actions.every(p=>p.remainingCopies===0&&p.removedAt));
function digest(x){return crypto.createHash('sha256').update(x).digest('hex')}
const zh=['万家灯火','小镇下雨了','退潮以后','深夜食堂','小镇游乐园','昆虫王国','水上人家','发条工厂','旧物修理铺','小镇的风'];
const captions=[
 '有内景的窗户，可调夜色和亮灯比例。','卷篷、积水、晾衣和躲雨的小动物。','水洼里的小生物，可自行布置潮池。','拉面、煎烤和蒸笼，从开火到出餐。','摩天轮、弹珠台、抓娃娃机和碰碰车。','带骨骼和动作的昆虫，可查看关节。','按河段组合船屋、渡船、桥梁和船闸。','拼装传送带、齿轮和分拣工位。','破损、拆解、修复三种状态，可单独取件。','布料、风车和风铃，可排出依次起风的街景。'
];
const seats=[5,3,5,3,5,5,5,5,3,3];
function file(f){
 const x={id:f.remoteId||f.id,n:f.title,b:+(f.size||f.bytes),h:f.sha256};
 assert(/^[a-f0-9]{64}$/.test(x.h)&&/^[-\w]+$/.test(x.id)&&x.b>0);
 assert(!/[\/\\]/.test(x.n));
 const source=new URL(f.url);
 assert(source.protocol==='https:'&&source.hostname==='drive.google.com'&&source.pathname==='/file/d/'+x.id+'/view');
 x.url=f.url;
 return x
}
const safeFolder=folder=>{assert(/^https:\/\/drive\.google\.com\/drive\/folders\/[-\w]+$/.test(folder));return folder};
function ledger(){
 const folders=new Map(old.folders.map(a=>[a.id,a]));
 const groups=new Map(),byId=new Map();
 for(const f of old.files){
  assert(folders.has(f.parent)&&folders.get(f.parent).name===f.folder);
  const m=f.title.match(/^(.+\.zip)(?:\.(?:part)?(\d+))?$/);
  assert(m);const name=m[1],key=f.parent+'/'+name;
  if(!groups.has(key))groups.set(key,{n:name,dir:safeFolder(folders.get(f.parent).url),section:f.folder.split('/')[1],sub:f.folder.split('/').slice(2).join(' · '),parts:[],copies:0});
  const g=groups.get(key);assert(!byId.has(f.id));byId.set(f.id,g);
  g.parts.push({...file(f),no:+(m[2]||0)})
 }
 for(const g of groups.values()){
  g.parts.sort((a,b)=>a.no-b.no);
  assert(g.parts.length===1&&g.parts[0].no===0||g.parts.every((f,i)=>f.no===i+1));
  g.size=g.parts.reduce((n,k)=>n+k.b,0);
  if(g.parts.length===1)g.h=g.parts[0].h;
 }
 for(const x of [...unlinked.archives,...aliases.archives,...storeChecks.archives]){
  let g=byId.get(x.verifiedParts[0]);assert(g&&x.folder===g.dir);
  assert.deepStrictEqual(g.parts.map(f=>f.id),x.verifiedParts);assert.equal(g.size,x.bytes);
  if(g.h)assert.equal(x.sha256,g.h);
  g.copies++;g.h=x.sha256;g.entries=x.entries;if(x.cloudArchive)assert.equal(x.cloudArchive,g.n);
  (g.savedLocations??=[]).push(x.group+'/'+x.path)
 }
 assert.equal([...groups.values()].reduce((j,x)=>j+x.copies,0),unlinked.items+aliases.items+storeChecks.items);
 for(const x of unpacked.products){
  const g=byId.get(x.verifiedParts[0]);
  assert(g&&x.cloudArchive===g.n&&g.size===x.zipped);
  assert.deepEqual(g.parts.map(t=>t.id),x.verifiedParts);
  if(g.h)assert.equal(g.h,x.archiveSha256);g.h=x.archiveSha256;
  g.tests=x.checkFolders.length;g.memberCount=x.count;g.working=x.source;
 }
 return [...groups.values()].sort((a,b)=>a.section.localeCompare(b.section,'en')||+!!b.copies-+!!a.copies||b.size-a.size)
}
async function chapter(i){
 const d=recent[i],r=record(d.id+'-Backup'),slug=d.id+'-'+d.name.replaceAll(' ','-'),dir=join(base,slug);
 const prices=seats[i];assert.equal(r.folder,d.folder);assert.equal(d.id,'LW'+String(i+1).padStart(2,'0'));
 const tr=read(join(base,'Backups',slug+'-Transfer.json'));
 assert.equal(digest(tr),d.files[2].sha256);
 let stats=JSON.parse(tr);
 assert.equal(stats.direct.sha256,d.files[0].sha256);assert.equal(stats.companion.sha256,d.files[1].sha256);
 assert(r.ownerOnly&&d.files.every((a,j)=>a.ownerOnly&&r.files[j].remoteId===a.remoteId&&a.sha256===r.files[j].sha256));
 const receipt=read(join(records,d.id+'-Publication.md'));
 const ledger=ledgers[i],link=new URL(ledger.url);
 assert(ledger.title===d.id+'-Publication.md'&&ledger.parent===r.files[0].parent&&ledger.ownerOnly&&ledger.sha256===digest(receipt));
 assert(link.protocol==='https:'&&['docs.google.com','drive.google.com'].includes(link.hostname)&&link.pathname.includes(ledger.remoteId));link.searchParams.delete('ouid');
 const urls=[...receipt.matchAll(/\]\((https:\/\/(?:pixclay\.itch\.io\/[\w-]+|2680755457248\.gumroad\.com\/l\/[\w-]+))\)/g)].map(m=>m[1]);
 assert(urls.length===2&&urls[0].includes('itch.io')&&urls[1].includes('gumroad.com'));
 assert(receipt.includes(d.files[0].sha256)&&receipt.includes('USD '+prices));
 const tag=receipt.split('\n').filter(s=>s.startsWith('- pixclay')||s.startsWith('- Pajama')).map(s=>s.split(' · [')[0].slice(2));
 const buyer=stats.direct;
 const reader=Object.keys(JSON.parse(read(join(dir,'Verification/Delivery.json')))).filter(k=>k.endsWith('/START.html'));
 assert.deepStrictEqual(reader,[slug.slice(5)+'/START.html']);assert(fs.existsSync(join(dir,'Verification/Source/README.md')));
 const cover=await sharp(join(dir,'Listing/Media/01-Itch-cover.jpg')).resize({width:480}).webp({quality:83}).toBuffer();
 return {id:d.id,receiptURL:link.href,cn:zh[i],en:i===8?'Bellwater Repair Shop':d.name,slug,price:prices,c:captions[i],urls,tag,folder:safeFolder(d.folder),thumb:'data:image/webp;base64,'+cover.toString('base64'),parts:d.files.map(file),count:buyer.items,glbs:buyer.glbs,files:buyer.files,at:d.verifiedAt};
}
async function run(){
 const rows=[];for(let i=0;i<active;i++)rows.push(await chapter(i));
 const info={rows,archive:ledger(),series,when:rows.at(-1).at,n:actions.reduce((n,a)=>n+(a.count||a.items),0),bytes:actions.reduce((n,a)=>n+a.bytes,0),old:unlinked.items+aliases.items+storeChecks.items,oldTime:old.time};
 const page=read('build/temp/library.html').replace('@@PAJAMA@@',()=>read('templates/type/Pajama.css')).replace('@@DATA@@',()=>JSON.stringify(info).replaceAll('<','\\u003c')).replace('@@LICENCES@@',()=>read('templates/type/FONT-LICENCES.txt').replaceAll('&','&amp;').replaceAll('<','&lt;'));
 assert(!/\/Users\/|@gmail\.com|@@[A-Z]+@@|ouid=|mailto:/i.test(page));
 const dest=staging?path.resolve('build/temp/Library-proof.html'):join(base,'Library.html');
 fs.writeFileSync(dest,page);console.log(dest,rows.length,info.archive.length,info.archive.filter(v=>v.copies).length,info.archive.filter(v=>v.parts.length>1).length,info.archive.reduce((n,x)=>n+x.parts.length,0),Buffer.byteLength(page))
}
run().catch(e=>{console.error(e.stack);process.exitCode=1})

