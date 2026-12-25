// Remove Blender's source filename from internal PNG metadata. Preserve IDAT chunks exactly.
const fs=require('fs'),path=require('path'),assert=require('node:assert/strict'),crypto=require('crypto');
const {R}=process.env,base=path.join(R,'Checks/Matches');
function chunks(raw){
 const a=[];
 assert.equal(raw.subarray(0,8).toString('hex'),'89504e470d0a1a0a');
 for(let n=8;n<raw.length;){
  const end=n+12+raw.readUInt32BE(n);assert(end<=raw.length);
  a.push({kind:raw.toString('ascii',n+4,n+8),bytes:raw.subarray(n,end),field:raw.subarray(n+8,end-4)});
  n=end;
 }
 assert.equal(a.at(-1).kind,'IEND');
 return a;
}
function payload(a){
 const s=crypto.createHash('sha256');
 for(const c of a)if(c.kind==='IDAT')s.update(c.bytes);
 return s.digest('hex');
}
let files={};
for(const name of fs.readdirSync(base).sort()){
 if(!name.endsWith('.png'))continue;
 const f=path.join(base,name),bytes=fs.readFileSync(f),before=chunks(bytes);
 const clean=before.filter(c=>!(c.kind==='tEXt'&&c.field.subarray(0,5).toString()==='File\0'));
 const packed=Buffer.concat([bytes.subarray(0,8),...clean.map(c=>c.bytes)]);
 const tag=payload(before);assert.equal(tag,payload(chunks(packed)));
 assert(!packed.includes('/Users/')&&!packed.includes('/home/'));
 if(!packed.equals(bytes))fs.writeFileSync(f,packed);
 files[name]={payload_sha256:tag,unchanged_idat:true,source_file_tag:false};
}
assert.equal(Object.keys(files).length,8);
fs.writeFileSync(path.join(R,'Checks/Image-metadata.json'),JSON.stringify(files,null,2));
console.log('All eight paired images have unchanged encoded pixels and no source file tag.');
