from binary import *
from collections import Counter,defaultdict
def tally(p):
 t=defaultdict(Counter)
 for a in (W/p).glob('*.json'):
  for j,v in json.loads(a.read_text()).items():
   if isinstance(v,list) and v:
    t[(a.stem[-1],j)].update([r[1]for r in v]if j in ['gaps','unjoined']else [0]*len(v))
 for k,v in t.items():print(k,v.most_common(9))
 print(p,len(list((W/p).glob('*.json'))),len(t))
if __name__=='__main__':tally('field-audit')
