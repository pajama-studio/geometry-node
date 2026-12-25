from craft import *
import subprocess,re
from collections import Counter
import struct
import numpy as np
def inspect(root):
 results=[];gls=json.loads((W/'gltf-tests.json').read_text());stats={g['file']:g for g in gls}
 for n,p in enumerate(sorted(root.rglob('*.glb'))):
  proc=subprocess.run(['assimp','info',str(p),'-r'],capture_output=True,text=True,timeout=180)
  t=proc.stdout;assert proc.returncode==0 and 'Importing file' in t,p.name
  rows={}
  for key in ['Nodes','Meshes','Materials','Vertices','Faces']:
   rows[key]=int(re.search('^'+key+r':\s*(\d+)',t,re.M).group(1))
  s=stats[p.name]
  assert rows['Faces']==s['unique_triangles'],(p.name,rows,s)
  results.append(dict(name=p.name,**rows))
  if n%20==0:print('Assimp',n+1,rows,flush=True)
 assert len(results)==151
 d=W/'reopened';d.mkdir(exist_ok=True)
 version=subprocess.check_output(['assimp','version'],text=True)
 version=next((r for r in version.splitlines() if 'Version 'in r),'Assimp')
 (d/'Independent-reader.json').write_text(json.dumps(dict(version=version,files=results,expected='raw triangle count before instancing'),indent=1))
if __name__=='__main__':inspect(Path(sys.argv[1]))
