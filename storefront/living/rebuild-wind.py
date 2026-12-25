"""Verify restoration from an isolated copy of the files selected for the private source bundle."""
from seal import *
from tempfile import TemporaryDirectory
def main():
 output,job=paths(10);v=output/'Verification'
 delivery=load(v/'Delivery.json')
 with TemporaryDirectory(prefix='windward-proof-',dir=W)as tmp:
  root=Path(tmp);source(10,root);work=root/'Source'/'living'
  env={**os.environ,'BELL':str(root/'output'),'PYTHONDONTWRITEBYTECODE':'1','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
  for k in ('PYTHONPATH','READER','HANDOFF'):env.pop(k,None)
  env['NODE_PATH']=os.pathsep.join(os.path.abspath(p)for p in env['NODE_PATH'].split(os.pathsep))
  choices=[]
  for p in sorted((root/'Source').rglob('*')):
   if p.is_file():choices.append([str(p.relative_to(root/'Source')),sha(p)])
  def run(*args):
   print('Checking',args[1:],flush=True)
   subprocess.run(args,cwd=work,env=env,check=True,stdout=subprocess.DEVNULL)
  fresh=root/'output'/output.name
  run(sys.executable,'prep.py','10')
  run(sys.executable,'platforms.py','10')
  run('node','arrange.cjs','10')
  results={}
  for f in sorted((fresh/job.name).rglob('*.glb')):
   name=str(f.relative_to(fresh));ident=sha(f)
   results[name]=ident
   assert delivery[name]['sha256']==ident,name
  assert len(results)==54
  print('Rebuilt 54 exact GLBs',flush=True)
  # Reuse only the verified measurement tables while rebuilding the viewer.
  for s in ('Index.json','Wind-limits.json'):
   shutil.copyfile(v/s,fresh/'Verification'/s)
  run('node','bundle.cjs','10','ui')
  matches=[]
  for f in sorted((fresh/job.name).rglob('*')):
   if f.is_file()and f.suffix in {'.html','.js','.css'}:
    key=str(f.relative_to(fresh))
    assert delivery[key]['sha256']==sha(f),key
    matches.append(key)
  run('node','-e','require("./jacket10.cjs");require("./windrow.cjs");require("./wind-shell.cjs")')
  run(sys.executable,'-c','import notes10,windlimits,stage10,gustcheck,camera10,baycheck,pack,seal; from anatomy import compile_tool; compile_tool()')
  assert len(matches)>=5
  dump(v/'Private-restoration.json',dict(geometry=results,library=matches,sources=choices,files=len(choices),measurementTablesReused=['Index.json','Wind-limits.json']))
  print('Restored',len(results),'animated models and scenes,',len(matches),'interface files,',len(choices),'private source entries',flush=True)
if __name__=='__main__':main()

