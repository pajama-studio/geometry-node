"""Workshop shell topology, nonadjacent self contacts and connected supports."""
import os,subprocess,csv,sys
os.environ['TRACE']='1'
from tree import *
from collections import defaultdict
from collections import Counter
STAGE=W/'links';STAGE.mkdir(exist_ok=True)
FMT=np.dtype([('v','<f4',(3,3)),('object','<u4')])
def compile_tool():
 target=STAGE/'joints'
 if not target.exists()or target.stat().st_mtime<Path('joints.cpp').stat().st_mtime:
  subprocess.run(['c++','-O3','-std=c++17','-I',str(BASE.parent/'surface-audit'),'-I',str(BASE.parent/'longwind'),'joints.cpp','-o',str(target)],check=True)
 return target
def flatten(b,q,d,s,open_ladder):
 atoms=[];chunks=[];errors=[]
 for library,origin,view in [(b,Z,q)]:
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
def move(b,lift=0,pull=0,unlock=0):
 v={n:np.asarray(m.v)+np.array(b.origins[n]) for n,m in b.layers.items()}
 for n,off in [('Shuttle',lift),('Counterweight',-lift),('ScratchPad',-pull)]:
  v[n][:,2]+=off
 for n,ratio in [('LoadLine',1-lift/(WZ-STUD)),('ReturnLine',1+lift/(WZ-HOOK))]:
  v[n][:,2]=WZ+(v[n][:,2]-WZ)*ratio
 for n,angle in [('Pawl',unlock),('Sheave',-lift/WR)]:
  a=np.array(b.origins[n]);v[n]=(v[n]-a)@np.asarray(axisx(angle))+a
 return v
def debug(b,view,detail=1):
 row=run(b,view,verbose=True)
 atoms=row['solids']
 for i,j in row['contacts']:
  if atoms[i]['layer']==atoms[j]['layer']:continue
  def lab(k):
   a=atoms[k];return a['layer']+'/'+a['code'].split(':')[1]+'·'+a['palette']
  if detail:print(lab(i),lab(j))
def ties(src,lib):
 for item in json.loads((src/'Report.json').read_text())['rows']:
  lite='-Lite' in item['file']
  b=lib(lite).center()
  mapid=[]
  for name,m in b.layers.items():
   groups={}
   for face,c,idx in zip(m.f,m.codes,lookup(m)):
    mat=surface(c);mat='Paint' if lite and mat!='Brass' else mat
    groups.setdefault(mat,[]).extend([(name,b.where[name,idx],c,idx)]*(len(face)-2))
   for group in groups.values():mapid.extend(group)
  ct=Counter()
  for row in csv.reader((src/(item['id']+'.csv')).open()):
   kind,a,d=map(int,row[:3]);u,v=mapid[a],mapid[d]
   ct[(kind,u[:3],v[:3])]+=1
  print('depth ties',item['file'],len(ct))
  for k,n in ct.items():print(n,k)
if __name__=='__main__':
 for l in (False,True):
  b=tree(l).center()
  debug(b,move(b))
  debug(b,move(b,.78,.08,-.61),1)
 ties(W/'lasers',tree)
