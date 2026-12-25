from names import *
from collections import Counter,defaultdict
from pathlib import Path
from collections import defaultdict
def summarize(path):
 docs=sorted(path.glob('*.json'))
 print(path.name,len(docs))
 for key in ['self','unjoined','gaps','fruitFruit','fruitWood','fruitLeaf']:
  count=Counter();files=defaultdict(list)
  for p in docs:
   d=json.loads(p.read_text())
   if key not in d or not d[key]:continue
   ts=int(p.stem[-1])
   files[ts].append(int(p.stem[:3]))
   for rec in d[key]:count[ts,rec[1] if key in ['gaps','unjoined','self'] else key]+=1
  print(key,dict(count),[(k,v[:24]) for k,v in files.items()])
if __name__=='__main__':summarize(W/'audit')
