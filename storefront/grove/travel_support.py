from travel import *
from support import verify
for k in which(sys.argv):
 path=I/'Trees'/(code(k)+'.glb')
 st,ix=multi(path)
 lists=json.loads((W/'game-pieces'/(code(k)+'.json')).read_text())
 for i,ind in enumerate(ix):
  check=verify(st['POSITION'],ind.astype('i4'),lists[i])
  write(W/'field-audit'/(code(k)+'-'+str(i)+'.json'),check)
  issues=[(a,len(b),b[:1]) for a,b in check.items() if type(b)==list and len(b)]
  if issues:print('NEEDS',k,i,issues,flush=True)
