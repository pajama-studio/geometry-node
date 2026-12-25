"""Correlate an exported triangle pair to the original workshop solids."""
import os,sys,csv
os.environ['TRACE']='1'
from build import *
from collections import Counter
def names(b):
 lookup={}
 for k,data in b.layers.items():
  parts=defaultdict(list)
  for it,(start,count,first,l)in enumerate(data.atom):
   for i in range(first,first+l):
    typ='Bronze'if data.codes[i]in METAL else'Timber'
    code=(k,it,b.where[k,it],data.codes[i])
    parts[typ]+=[code]*(len(data.f[i])-2)
  for i,items in enumerate(parts.values()):lookup[k+'Geometry'+(''if not i else'_'+str(i))]=items
 return lookup
def explain(where,lift=True):
 rows=json.loads((where/'Report.json').read_text())['rows']
 first=next(r for r in rows if ('Lift.glb'in r['file'])==lift)
 entries=json.loads((where/first['objectFile']).read_text())
 lookup=names(create()[0 if lift else 1]);tri=[]
 for elem in entries:
  label=elem['name'].split(' / ')[-1]
  if label not in lookup and not lift:label='LadderDownGeometry'if not tri else'LadderDownGeometry_1'
  if label not in lookup and label+'Geometry'in lookup:label+='Geometry'
  items=lookup[label]
  assert len(items)==elem['faces']and len(tri)==elem['firstFace']
  tri.extend(items)
 groups=Counter()
 for row in csv.reader((where/(first['id']+'.csv')).open()):
  if not row:continue
  kind,a,b=map(int,row[:3]);groups[(kind,tri[a],tri[b])]+=1
 for (kind,a,b),count in groups.items():print(kind,count,*a,'/',*b)
if __name__=='__main__':
 explain(W/sys.argv[1])
