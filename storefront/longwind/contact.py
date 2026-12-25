from qa import *
from pathlib import Path
import os
SD=Path(os.environ.get('SD',D/'surface-audit'))
def tool():
 name=W/'support'
 if not name.exists() or name.stat().st_mtime < (D/'support.cpp').stat().st_mtime:
  subprocess.run(['c++','-O3','-std=c++17','-I',str(SD),str(D/'support.cpp'),'-o',str(name)],check=True)
 return str(name)
def test(b):
 folder=W/'links';folder.mkdir(exist_ok=True,parents=True)
 key='%03d-%s'%(b.n,b.lod)
 dst=folder/(key+'.flat')
 desc,zero,flips=flatten(b,dst)
 subprocess.run([tool(),str(folder)],input=key+'\n',text=True,check=True)
 dst.unlink()
 groups={};flags=[]
 for row in csv.reader((folder/(key+'.link')).open()):
  ai,comp=map(int,row[:2]);lo=list(map(float,row[2:5]));hi=list(map(float,row[5:8]))
  if comp not in groups:groups[comp]=[lo,hi,[]]
  a,e,u=groups[comp]
  u.append((ai,desc[ai]))
  groups[comp][0]=list(map(min,zip(a,lo)))
  groups[comp][1]=list(map(max,zip(e,hi)))
 minimum=min(g[0][2]for g in groups.values())
 def rnd(t):return [round(i,5)for i in t]
 report=[]
 for comp,(lo,hi,parts) in groups.items():
  s=sorted(parts)
  q=dict(component=comp,lo=rnd(lo),hi=rnd(hi),count=len(parts),members=s)
  report.append(q)
  if lo[2]>minimum+.00002:
   flags.append((q['lo'],len(parts),s[0][1]))
 (folder/(key+'.json')).write_text(json.dumps(report))
 if flags:
  print(key,len(flags),collections.Counter(t[2]for t in flags).most_common(),flush=True)
 return dict(ref=key,groups=len(groups),solids=len(desc),unchecked=len(flags))
if __name__=='__main__':
 os.environ['TRACE']='1'
 rows=[]
 for n in seq(sys.argv[1:] or ['1-100']):
  for lod in os.environ.get('LODS','012'):rows.append(test(piece(n,int(lod))))
 (W/'links/report.json').write_text(json.dumps(rows))
