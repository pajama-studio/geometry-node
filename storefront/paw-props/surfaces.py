from audit import *
from publish_local import args_subset, DEST
from collections import Counter
def identify(src,r):
 lite='Lite/'in r['file']
 key=r['name'].replace('Assembly','')
 b=KITS[key](lite).center()
 mapping=[]
 for name,m in b.layers.items():
  groups={}
  for face,c,idx in zip(m.f,m.codes,lookup(m)):
   mat=surface(c);mat='Paint'if lite and mat not in ('Brass','Glass')else mat
   groups.setdefault(mat,[]).extend([(name,b.where[name,idx],c,idx)]*(len(face)-2))
  for group in groups.values():mapping.extend(group)
 result=Counter()
 for row in csv.reader((src/(r['id']+'.csv')).open()):
  kind,a,d=map(int,row[:3]);u,v=mapping[a],mapping[d]
  result[(kind,u[:3],v[:3])]+=1
 return result
if __name__=='__main__':
 d=Path(sys.argv[1]);rows=json.loads((d/'Report.json').read_text())['rows']
 seen=set();subsets={r['key']for r in args_subset(sys.argv[2:])}
 for r in rows:
  if subsets and r['name'].replace('Assembly','')not in subsets:continue
  issues=[r[s]for s in ['fullSame','fullOpposite','partialSame','partialOpposite','closeSame','closeOpposite']]
  if any(issues):
   c=identify(d,r)
   for (k,a,b),v in c.items():
    pair=(r['file'],k,a,b)
    if pair in seen:continue
    seen.add(pair)
    print(r['file'].split('/')[-1][:3],r['file'][0],r['seconds'],k,v,*a,*b)
