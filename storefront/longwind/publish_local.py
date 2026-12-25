"""Build the independent files and examples on disk. No network or storefront operations."""
from glb import *
from layout import *
import csv,shutil
def example(j,lod):
 sc=Display(j,lod)
 w=Writer(sc.name)
 where=K/('GLB/Displays/'+LEVELS[lod]+'/'+sc.name+'.glb')
 where.parent.mkdir(exist_ok=True,parents=True)
 for row in sc.rows:w.attach(**row)
 record=w.save(where)
 record.update(file=where.relative_to(K).as_posix(),detail=LEVELS[lod],triangles=sum(r['b'].ntri() for r in sc.rows),sha256=hashlib.sha256(where.read_bytes()).hexdigest())
 return record,sc.ledger()
def main():
 project={'name':'Longwind','subtitle':'The Fourth Harbour Post Road','version':'1.0.0','units':'m','displayFiles':[],'library':[]}
 integration={'revision':'1.0.0','basis':'source XYZ, +Z vertical, GLB xyz=(X,Z,-Y)','resolution':'Use filenames relative to Longwind, select one representation per instance.','rows':[]}
 placements=[]
 for j in range(5):
  for n in range(j*20+1,j*20+21):
   levels=[make_glb(item(n,lod)) for lod in range(3)]
   native=levels[0];meta=dict(id=str(n).zfill(3),key=key(n),name=entries[n-1][0],description=entries[n-1][2],region=ROUTE[j],blender=slug(n),base=native['base'],bounds=[native['min'],native['max']],pivots=native['pivots'])
   links=[dict(detail=LEVELS[k],url=partpath(n,k),triangles=v['triangles'],bytes=v['bytes'],sha256=v['sha256'],bounds=[v['min'],v['max']]) for k,v in enumerate(levels)]
   meta['levels']=links
   meta['extras']={k:v for k,v in native.items()if k not in {'name','vertices','triangles','solids','detail','min','max','pivots','bytes','file','id','sha256','base','front'}}
   project['library'].append(meta)
   integration['rows'].append({**meta,'cn':entries[n-1][1],'zone':ZONES[j],'plot':PLOTS[j]})
  for l in range(3):
   rec,placement=example(j,l)
   project['displayFiles'].append(rec)
   if l==0:placements.append(placement)
  print('Finished',scname(j),flush=True)
  item.cache_clear()
 (R/'Engineering').mkdir(exist_ok=True)
 (R/'Engineering/catalogue.json').write_text(json.dumps(project,ensure_ascii=False,indent=1))
 (H/'Integration/manifest.json').write_text(json.dumps(integration,ensure_ascii=False,indent=1))
 (K/'Route-layouts.json').write_text(json.dumps(placements,ensure_ascii=False,indent=1))
 with (K/'Parts.csv').open('w',newline='')as out:
  c=csv.writer(out)
  c.writerow(['ID','Region','Model','Anchor','X metres','Y metres','Z metres','Near triangles','Mid triangles','Far triangles','Near file','Mid file','Far file','Independent roof','Looping action','Assembly'])
  for q in project['library']:
   low,high=q['bounds'];piv=q['pivots']
   c.writerow([q['id'],q['region'],q['name'],q['base'],*[round(b-a,5)for a,b in zip(low,high)],*[r['triangles']for r in q['levels']],*[r['url']for r in q['levels']],'yes' if 'Roof'in piv else'no',','.join(k for k,r in piv.items()if r.get('motion')) or 'static',q['description']])
 print('Models',len(project['library']),'samples',len(project['displayFiles']),'parts by detail',[sum(q['levels'][k]['triangles']for q in project['library'])for k in range(3)])
def scname(j):return file_name(j)
if __name__=='__main__':main()
