from pack import *
import zlib
out,job=paths(6);q=out/'Verification'
m=load(q/'Index.json')
meta={}
for r in m['items']:
 for l,b in r['files'].items():
  f=job/b['path']
  g=load(q/f"Geometry/{r['id']:03}--{l}.json")
  assert g['sha256']==b['sha256']and not any(any(a[k]for k in ['openOrReversed','selfContacts','separate','zeroArea']) for a in g['samples'])
  checked(f,b)
for f in (job/'Examples').glob('*.glb'):checked(f)
for f in job.rglob('*'):
 if f.is_file():
  inspect_text(f)
  meta.setdefault(f.suffix,0)
  meta[f.suffix]+=len(zlib.compress(f.read_bytes(),level=6)) if f.suffix not in ['.blend','.jpg','.png']else f.stat().st_size
print('preliminary',meta,sum(meta.values()))
