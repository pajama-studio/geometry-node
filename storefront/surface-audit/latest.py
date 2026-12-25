"""Deterministic fresh pass, including mainland tiles. Only builds in the audit scratch directory."""
import os,subprocess,hashlib,re,json,datetime
from pathlib import Path
mw=Path(os.environ['MW']);W=Path(os.environ['W'])
files=['src/sea.rs']+['web/'+f for f in 'reach.json country.js joinery.js reach.js meadow.js wind.js land.js day.js scenery.js trees.js arboretum.js ports.js library.json quay.json'.split()]
hashes={p:hashlib.sha256((mw/p).read_bytes()).hexdigest() for p in files}
(W/'latest-source.json').write_text(json.dumps(dict(time=datetime.datetime.now(datetime.timezone.utc).isoformat(),sha256=hashes),indent=2))
text=(mw/'src/sea.rs').read_text()
region=json.loads((mw/'web/reach.json').read_text())
portion=text[text.index('use std::f32'):text.index('// One tick')].replace('Clone, Serialize,','Clone,')
portion=re.sub(r'^ *#\[serde\(.*?\)\]\s*\n','',portion,flags=re.M)
portion+=text[text.index('pub struct Region'):text.index('pub static REGION:')]
portion+='pub static REGION: std::sync::LazyLock<Region> = std::sync::LazyLock::new(||Region{'+','.join('%s:%d'%(k,region[k]) for k in ['west','north','width','height'])+'});\n'
portion+=text[text.index('pub fn mainland'):]
code='type Point = [f32; 2];\n'+portion+'''
use std::io::Write;
fn main(){
 let mut out=std::io::BufWriter::new(std::io::stdout());
 for i in -LIMIT..=LIMIT {for j in -LIMIT..=LIMIT{
  if (i,j)==(0,0)||!inside((i,j)){continue;}
  let island=generate((i,j));
  let mut store=|a:f32|out.write_all(&a.to_le_bytes()).unwrap();
  for f in island.center{store(f)}
  store(island.tower as f32);store(island.biome as f32);store(island.lots.len() as f32);
  for f in island.coast{store(f)}
  for lot in island.lots{store(lot.at[0]);store(lot.at[1]);store(lot.radius);store(lot.asset as f32);}
  store(match island.province{None=>0.,Some("farm")=>1.,Some("fir")=>2.,Some("glen")=>3.,Some("salt")=>4.,Some("rail")=>5.,_=>panic!()});
  if let Some(edges)=island.upland{
    store(1.);for row in edges {store(row.len() as f32);for item in row{store(item)}}
  }else{store(0.);}
 }}
}
'''
file=W/'land.rs';file.write_text(code)
subprocess.run(['rustc','--edition=2021','-O',str(file),'-o',str(W/'land')],check=True,cwd=W)
with (W/'latest.bin').open('wb') as f:subprocess.run([str(W/'land')],check=True,stdout=f)
print('Deterministic placement stream',hashlib.sha256((W/'latest.bin').read_bytes()).hexdigest(),region)
