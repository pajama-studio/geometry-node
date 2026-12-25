"""List co-facing ties in final glTF space, grouped by layer and plane."""
from pathlib import Path
import json,collections,sys
def pairs(d,limit=12,allframes=False):
 d=Path(d)
 s=json.loads((d/'Report.json').read_text());pairs=collections.Counter();examples={};errors=collections.defaultdict(list)
 for u in s['rows']:
  if any(u[k]for k in ['bitSame','bitOpposite','zero','fullSame','fullOpposite'])or any((u['validator']or [0,0])[:2]):errors[u['file']].append((u.get('seconds'),u.get('validator')))
  if (u['clip'] and not allframes)or not (u.get('partialSame',0)+u.get('closeSame',0)):continue
  o=[i['name'].split()[0]for i in json.loads((d/u['objectFile']).read_text())]
  for x in (d/(u['id']+'.csv')).read_text().splitlines():
   t,a,b,c,f,g,h,*ctr=x.split(',')
   if t in '24':
    k=(t,o[int(c)],o[int(f)],tuple(round(float(q),2)for q in ctr[3:6]),round(sum(float(q)*float(r)for q,r in zip(ctr,ctr[3:6])),3))
    pairs[k]+=float(g)
    if k not in examples:examples[k]=(str(Path(u['file']).parent.name),Path(u['file']).name[:3],[round(float(q),3)for q in ctr[:3]])
 for k,items in list(errors.items())[:15]:print(k,len(items),items[0])
 print(len(errors),'fail',len(pairs),'planes')
 for k,v in pairs.most_common(limit):print('|'.join(map(str,k)),round(v,6),*examples[k])
if __name__=='__main__':pairs(sys.argv[1],int(sys.argv[2])if len(sys.argv)>2 else 12,len(sys.argv)>3)
