"""Compare every render target and recipe fingerprint against the final GLB."""
from prep import *
def check(n,temporary=False):
 out,job=paths(n);v=out/'Verification';m=json.loads((v/'Index.json').read_text())
 style=importlib.import_module('camera'+str(n));root=Path('build/shots/set'+str(n))
 jobs=[];errors=[]
 def one(id,name=None,l=0,**params):
  if isinstance(id,int):
   rec=m['items'][id-1];assert rec['id']==id
   path=job/rec['files'][str(l)]['path']
  else:path=job/'Examples'/(id+'.glb')
  piece=name or f'{id:03}'
  motion=params.get('motion',False)
  dest=root/(piece+'/frame'if motion else piece+'.png')
  sigfile=root/(piece+'.sig')
  code=hashlib.sha256(path.read_bytes()+str(params).encode()+Path('studio-photo.py').read_bytes()).hexdigest()
  frames=sorted(dest.parent.glob('frame*.png'))if motion else [dest]
  exists=(dest.is_file() if not motion else len(frames)==48)
  ok=bool(exists and sigfile.exists()and sigfile.read_text()==code)
  if not ok:errors.append(piece)
  jobs.append(dict(plate=piece,ok=ok,source=str(path.relative_to(job)),fingerprint=code,geometry=hashlib.sha256(path.read_bytes()).hexdigest(),recipe=params,frames=[hashlib.sha256(f.read_bytes()).hexdigest()for f in frames if f.exists()] if not temporary else []))
 for r in m['items']:one(r['id'],**style.card(r['id']))
 style.plates(one);style.loop(one)
 if n==9:style.trays(one,range(1,101))
 print('renders',len(jobs)-len(errors),'of',len(jobs),'missing',errors)
 if not temporary:
  assert not errors,errors
  dump(v/'Photography.json',jobs)
if __name__=='__main__':check(int(sys.argv[1]),len(sys.argv)>2)

