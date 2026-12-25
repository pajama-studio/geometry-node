"""Upgrade draft custom-attribute layouts while checking every original vertex and face."""
from binary import *
import hashlib
from travel import multi,encode_game,generate
def digest(x):return hashlib.sha256(x).hexdigest()
def promote(k):
 rec=json.loads(track(k).read_text())
 for layer in range(3):
  path=destination(k,layer)
  old,doc=decode(path)
  d=encode(k,layer,old,rec['cuts'])
  path.write_bytes(d)
  again,doc=decode(path)
  assert all(np.array_equal(old[name],v) for name,v in again.items())
  rec['byteSizes'][layer]=len(d);rec['sha256'][layer]=digest(d)
 write(track(k),rec)
 p=I/'Trees'/(code(k)+'.glb')
 st,ix=multi(p)
 data=encode_game(k,st,ix);p.write_bytes(data)
 after,ix2=multi(p)
 assert all(np.array_equal(st[key],v) for key,v in after.items())and all(np.array_equal(x,y)for x,y in zip(ix,ix2))
 where=W/'field'/(code(k)+'.json');entry=json.loads(where.read_text())
 entry.update(bytes=len(data),sha256=digest(data))
 write(where,entry)
 return entry
if __name__=='__main__':
 entries=[promote(k)for k in range(1,101)]
 write(I/'manifest.json',entries)
 print('Repacked exactly',len(entries),'families of streams')
