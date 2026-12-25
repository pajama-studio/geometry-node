"""Measure depth ties at every baked sample, including both ends, from real GLTFLoader scene data.
Re-use the studio's pair tests untouched and run both LODs in a low priority process.
"""
import os,json,sys
from pathlib import Path
import subprocess
from publish_local import *
src=BASE.parent/'surface-audit'
s=(src/'inspect-glb.cjs').read_text()
def swap(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
swap("path.join(__dirname,name+'.cpp')","path.join("+json.dumps(str(src))+",name+'.cpp')")
swap("execFileSync(compiler,['-O3'","if(!exists(bin)||fs.statSync(bin).mtimeMs<fs.statSync(src).mtimeMs)execFileSync(compiler,['-O3'")
swap("const m=new T.AnimationMixer(scene);m.clipAction(clip).play()","const m=new T.AnimationMixer(scene),action=m.clipAction(clip);action.setLoop(T.LoopOnce,1);action.clampWhenFinished=true;action.play();samples=Math.round(clip.duration*24)")
swap('for(let k=0;k<samples;k++){const seconds=clip.duration*k/samples;','for(let k=0;k<=samples;k++){const seconds=k===samples?clip.duration:k/24;')
swap(" write(base+'-'+out.length+'.objects.json',objects)",""" if(series.some(k=>results.get(id)[k])||results.get(id).zero){
   write(base+'-'+out.length+'.objects.json',objects)
   console.log('CANDIDATE',meta.file,meta.seconds,id,series.map(k=>results.get(id)[k]).join('/'))
 }else{
   for(const suffix of ['.csv','.counts'])if(exists(base+suffix))fs.unlinkSync(base+suffix)
 }""")
swap("  if(out.length%50===0)console.log('Inspected',out.length)","""  console.log('VERIFIED',file,out.length,results.size)
  write(path.join(dest,sha(b)+'.json'),out.filter(x=>x.sourceSHA256===sha(b)))""")
s=s[:s.index('function inspect(T,scene,meta)')]+(BASE/'gates.js.in').read_text()+'\n'+s[s.index('async function main()'):]
swap("  console.log('VERIFIED'","  commit()\n  console.log('VERIFIED'")
target=W/os.environ.get("DEPTH_LOG",'keys')
target.mkdir(exist_ok=True)
file=target/'full.cjs';file.write_text(s)
rows=args_subset(sys.argv[1:] or ['all'])
files=[DEST/r[k]for r in rows for k in ('file','lite')]
def verified(path):
 f=target/(digest(path)+'.json')
 if not f.exists():return False
 data=json.loads(f.read_text())
 return len(data)>60 and all(x['sourceSHA256']==f.stem for x in data)
paths=[p for p in files if not verified(p)]
if paths:subprocess.run(['node',str(file),*map(str,paths),'--out',str(target),'--frames','7','--strict'],check=True)
print('Files checked',len(files),'unique model variants',len(set(digest(p)for p in files)))
