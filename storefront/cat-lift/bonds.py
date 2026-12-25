"""Workshop shell topology, nonadjacent self contacts and connected supports."""
import os,subprocess,csv,sys
os.environ['TRACE']='1'
from build import *
from collections import Counter
STAGE=W/'links';STAGE.mkdir(exist_ok=True)
FMT=np.dtype([('v','<f4',(3,3)),('object','<u4')])
def compile_tool():
 target=STAGE/'joints'
 if not target.exists()or target.stat().st_mtime<Path('joints.cpp').stat().st_mtime:
  subprocess.run(['c++','-O3','-std=c++17','-I',os.getenv('SD'),'-I',os.getenv('LW'),'joints.cpp','-o',str(target)],check=True)
 return target
def flatten(b,q,d,s,open_ladder):
 atoms=[];chunks=[];errors=[]
 for library,origin,view in [(b,Z,b.resolved(d,s))]+([(q,LADDER,q.resolved())]if open_ladder else []):
  for name,data in library.layers.items():
   if name=='LadderRolled'and open_ladder:continue
   vs=np.asarray(view[name])+np.asarray(origin)
   for i,(offset,count,first,length) in enumerate(data.atom):
    idx=len(atoms)
    faces=data.f[first:first+length]
    items=np.asarray([(f[0],f[j-1],f[j])for f in faces for j in range(2,len(f))],int)
    directed=Counter(zip(items.ravel(),np.roll(items,-1,axis=1).ravel()))
    closed=all(n==1 and directed[(j,k)]==1 for (k,j),n in directed.items())
    v=vs[items]
    local=v-v[0,0]
    vol=(np.cross(local[:,0],local[:,1])*local[:,2]).sum()/6
    info=dict(layer=name,id=i,code=library.where[(name,i)],palette=data.codes[first],
       lo=v.min(axis=(0,1)).round(6).tolist(),hi=v.max(axis=(0,1)).round(6).tolist(),
       volume=float(vol),triangles=len(v))
    a=np.empty(len(v),dtype=FMT);a['v']=v;a['object']=idx
    if not closed or vol<=0:errors.append([idx,bool(closed),float(vol)])
    chunks.append(a);atoms.append(info)
 return atoms,errors,np.concatenate(chunks)
def run(b,q,d=0,s=0,unroll=False,key='read',verbose=False):
 atoms,errors,geo=flatten(b,q,d,s,unroll)
 geo.tofile(STAGE/(key+'.flat'))
 result=subprocess.run([str(compile_tool()),str(STAGE)],text=True,input=key+'\n',check=True,capture_output=True)
 ids=list(range(len(atoms)))
 def root(n):
  while ids[n]!=n:n=ids[n]
  return n
 links=[];selfhits=[];zero=-1
 for row in csv.reader((STAGE/(key+'.join')).open()):
  if row[0]=='link':
   u,v=map(int,row[1:]);ids[root(u)]=root(v);links.append((u,v))
  elif row[0]=='self':selfhits.append(list(map(int,row[1:])))
  else:zero=int(row[1])
 groups=defaultdict(list)
 for i,a in enumerate(atoms):groups[root(i)].append(i)
 groups=sorted(groups.values(),key=len,reverse=True)
 def tell(i):
  a=atoms[i]
  return str(i)+' '+a['layer']+'/'+str(a['id'])+' '+a['code']+' '+a['palette']
 if verbose:
  print(key,len(geo),len(atoms),'solids',len(errors),'errors',zero,'zero',len(selfhits),'self',len(groups),'groups')
  for i,c,v in errors[:13]:print(tell(i),c,v)
  for i,n in Counter(t[0]for t in selfhits).items():print('self',tell(i),n)
  for g in groups:print('group',len(g),tell(g[0]),dict(Counter(atoms[j]['layer']for j in g)))
 return dict(raiseMetres=d,pullMetres=s,open=unroll,closedErrors=errors,collapsed=zero,contacts=links,self=selfhits,components=groups,solids=atoms)
if __name__=='__main__':
 b,q=create()
 for d,s,open_ladder,name in [(0,0,False,'base'),(MAX_LIFT,STROKE,True,'limit')]:
  res=run(b,q,d,s,open_ladder,name,True)
  (W/('measure-'+name+'.json')).write_text(json.dumps(res))
