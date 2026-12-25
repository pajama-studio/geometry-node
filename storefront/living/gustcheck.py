"""Trace every wind key with the final bind weights and inspect moving joints."""
from anatomy import *
from itertools import groupby
from windlimits import up
def run_check(ids,levels,gain=100):
 out,job=paths(10);v=out/'Verification'/('Wind'if gain==100 else 'Wind-'+str(gain));exe=compile_tool();tmp='gust'+str(os.getpid())
 _,stories,make=coords(10)
 try:
  for i in ids:
   for l in levels:
    item=next((job/f'Models/LOD{l}').glob(f'{i:03}-*.glb'))
    stamp=hashlib.sha256(item.read_bytes()).hexdigest()
    output=v/f'{i:03}-{l}.json'
    if output.exists():
     cached=json.loads(output.read_text())
     if cached['sha256']==stamp and not cached['issues']:continue
    a=make(i,stories[i-1][2],l)
    if gain!=100:
     if not a.flexible:continue
     sample=a.sample
     a.sample=lambda t:{k:up(f,gain/100)if k in a.flexible else f for k,f in sample(t).items()}
    pose=transform(a,0)
    atoms,errors,block=flatten(a,pose,0,0,False)
    assert not errors,(i,l,errors[:2])
    faces=[];off=0
    for name,m in a.layers.items():
     for f in m.f:
      for k in range(2,len(f)):faces.append((off+f[0],off+f[k-1],off+f[k]))
     off+=len(m.v)
    idx=np.asarray(faces)
    assert np.allclose(block['v'],np.concatenate(list(pose.values()))[idx])
    contact=defaultdict(list);problems=[];samples=[]
    def label(k):
     z=atoms[k]
     return str(k)+' '+z['layer']+' '+z['code']+' '+z['palette']
    for key in range(a.steps+1):
     verts=transform(a,key/a.steps)
     flat=np.concatenate(list(verts.values()));block['v']=flat[idx];block.tofile(STAGE/(tmp+'.flat'))
     subprocess.run([str(exe),str(STAGE)],text=True,input=tmp+'\n',capture_output=True,check=True)
     u=list(range(len(atoms)));zero=-1
     def owner(x):
      while u[x]!=x:x=u[x]
      return x
     self_count=0
     for row in csv.reader((STAGE/(tmp+'.join')).open()):
      if row[0]=='link':
       p,q=map(int,row[1:]);u[owner(p)]=owner(q)
       if atoms[p]['layer']!=atoms[q]['layer']:contact[label(p)+' / '+label(q)].append(key)
      elif row[0]=='self':
       if self_count<=3:problems.append([key,'self',label(int(row[1]))])
       self_count+=1
      else:zero=int(row[1])
     groups=defaultdict(list)
     for j in range(len(atoms)):groups[owner(j)].append(j)
     tips=sorted(groups.values(),key=len,reverse=True)[1:]
     if tips:problems.append([key,'gap',[label(c[0]) for c in tips]])
     z=flat[:,2].min()
     if abs(z)>.00006:problems.append([key,'floor',float(z)])
     if zero:problems.append([key,'zero',zero])
     samples.append([key,round(float(z),7),len(groups),self_count,zero])
    print(i,l,len(samples),'samples',len(atoms),'solids',len(problems),'issues',problems[:2],flush=True)
    compress=lambda a:[[g[0],g[-1]]for _,r in groupby(enumerate(a),key=lambda x:x[1]-x[0])for g in [[j for i,j in r]]]
    dump(output,dict(subject=i,lod=l,gain=gain,sha256=stamp,keys=samples,issues=problems,contacts={k:compress(q)for k,q in contact.items()}))
 finally:
  for ext in ['flat','join']:(STAGE/(tmp+'.'+ext)).unlink(missing_ok=True)
if __name__=='__main__':run_check((parse(sys.argv[1])if len(sys.argv)>1 else None) or range(1,26),parse(sys.argv[2])if len(sys.argv)>2 else [0,1])
