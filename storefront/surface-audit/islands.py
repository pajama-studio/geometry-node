"""Build the current deterministic island layout in scratch, from the read-only generator."""
import os, subprocess,hashlib
from pathlib import Path
mw=Path(os.environ['MW'])
W=Path(os.environ['W'])
text=(mw/'src/sea.rs').read_text()
portion=text[text.index('use std::f32'):text.index('// One tick')].replace('Clone, Serialize,','Clone,')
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
 }}
}
'''
file=W/'sample.rs';file.write_text(code)
subprocess.run(['rustc','--edition=2021','-O',str(file),'-o',str(W/'sample')],check=True,cwd=W)
with (W/'islands.bin').open('wb') as f:subprocess.run([str(W/'sample')],check=True,stdout=f)
print('Layout geometry only',hashlib.sha256((W/'islands.bin').read_bytes()).hexdigest())
