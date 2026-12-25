"""Workshop shell topology, nonadjacent self contacts and connected supports."""
import os,subprocess,csv,sys
os.environ['TRACE']='1'
from prep import *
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

def transform(b,t):
 b.center()
 A={};frames=b.sample(t)
 def matrix(k):
  if k not in A:
   f=frames.get(k,{})
   node=b.nodes[k]
   x,y,z,w=f.get('rotation',(0,0,0,1))
   R=np.asarray([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
   M=np.eye(4);M[:3,:3]=R@np.diag(f.get('scale',(1.,1.,1.)));M[:3,3]=f.get('translation',gl(node['p']))
   A[k]=matrix(node['par'])@M if node['par'] else M
  return A[k]
 conv=np.array([[1.,0.,0.],[0.,0.,1.],[0.,-1.,0.]])
 def trans(v,m):
  return (np.asarray(v)@conv.T@m[:3,:3].T+m[:3,3])@conv
 if hasattr(b,'deformed'):return {k:b.deformed(k,mesh,matrix,trans)for k,mesh in b.layers.items()}
 return {k:trans(mesh.v,matrix(k))for k,mesh in b.layers.items()}
def qa(n=1,ids=None,levels=(0,1,2),samples=(0,.25,.5,.75),label='source',detail=False):
 d,sts,fun=coords(n);out,job=paths(n);raw=[]
 dest=out/'Verification'/'Geometry'
 for i,g,story in sts:
  if ids and i not in ids:continue
  for l in range(d['levels']):
   if levels and l not in levels:continue
   b=fun(i,story,l);records=[]
   for t in samples:
    v=transform(b,t);r=run(b,v,key=str(os.getpid()),verbose=detail)
    source=r['solids']
    def who(a):
     m=source[a];return m['layer']+'/'+m['code']+'/'+m['palette']
    errors=[who(a) for a,_,_ in r['closedErrors']]
    hits=Counter(who(a) for a,_,_ in r['self'])
    other=Counter(who(j[0])for j in r['components'][1:])
    rec=dict(t=t,openOrReversed=errors,zeroArea=r['collapsed'],selfContacts=hits,separate=other,solids=len(source))
    records.append(rec)
   model=job/f'Models/LOD{l}' if d['levels']>1 else job/'Models'
   filename=next(model.glob(f'{i:03}-*.glb'),None)
   raw.append(dict(id=i,lod=l,filename=filename.name if filename else '',sha256=hashlib.sha256(filename.read_bytes()).hexdigest() if filename else '',samples=records))
   marker=set()
   for k in ['openOrReversed','selfContacts','separate','zeroArea']:
    c=Counter()
    for fr in records:
     r=fr[k]
     if r:c|=Counter(r if k!='zeroArea'else {'zero':r})
    if c:marker.add(k+' '+','.join(f'{a}({v})'for a,v in c.items()))
   if marker: print(i,l,' '.join(sorted(marker)),flush=True)
   dump(dest/f'{i:03}--{l}.json',raw[-1])
 return raw
if __name__=='__main__':qa(int(sys.argv[1]),parse(sys.argv[2])if len(sys.argv)>2 else None,parse(sys.argv[3])if len(sys.argv)>3 else None,[j/100 for j in parse(sys.argv[4])]if len(sys.argv)>4 else (0,.25,.50,.75),detail=os.environ.get('DEBUG'))
