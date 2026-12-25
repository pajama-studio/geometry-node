"""Verify source, listing manifest and shipped bytes agree even after related family edits."""
from prep import *
def inspect(n):
 v,job=paths(n);d,st,fn=coords(n)
 doc=v/'Verification';m=json.loads((doc/'Index.json').read_text())
 dst=W/'temp'/'copy.glb';dst.parent.mkdir(parents=True,exist_ok=True)
 changed=[]
 for i,g,story in st:
  for l in range(d['levels']):
   b=fn(i,story,l);r=b.save(dst)
   old=m['items'][i-1]['files'][str(l)]
   if old['sha256']!=r['sha256'] or (job/old['path']).read_bytes()!=dst.read_bytes():
    print(i,l,old['sha256'][:14],r['sha256'][:14],flush=True);changed.append((i,l))
 dst.unlink()
 dump(doc/'Canonical.json',dict(attempts=len(st)*d['levels'],differences=changed))
 print('recreated',len(st)*d['levels'],'differences',changed,flush=True)
 assert not changed
if __name__=='__main__':inspect(int(sys.argv[1]))
