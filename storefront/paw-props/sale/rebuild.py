"""Reproduce Full GLB, Lite GLB and interface data using the delivered scripts only."""
from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sale.buyer import *
def rebuild():
 with tempfile.TemporaryDirectory(dir=work,prefix='generator-proof-')as td:
  td=Path(td)
  with zipfile.ZipFile(commercial)as z:
   for name in z.namelist():
    if name.startswith('Paw-Island/Generator/')or name=='Paw-Island/index.json':
     z.extract(name,td)
  data=td/'Paw-Island'
  subprocess.run([sys.executable,'-I','-B','-c',"import sys,runpy;sys.path.insert(0,'.');sys.argv=['make_props.py','all'];runpy.run_path('make_props.py',run_name='__main__')"],cwd=data/'Generator',check=True)
  pairs=[]
  for r in load(data/'index.json'):
   for kind in ('file','lite','interface'):
    target=data/'Rebuilt'/r[kind];sha=digest(target)
    assert sha==digest(box/r[kind])
    pairs.append({'file':r[kind],'sha256':sha})
  assert len(pairs)==300
  dump(v/'Clean-rebuild.json',dict(command='make_props.py all',files=pairs,binaryMatches=len(pairs)))
  print('Exact rebuild',len(pairs),flush=True)
if __name__=='__main__':rebuild()
