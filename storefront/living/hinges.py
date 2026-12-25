"""Fast contact graph across any keyframe. Each swept solid keeps a unique ID."""
from anatomy import *
from hexapod import toe_probe
import collections
def sample(b,times):
 key='hold-'+str(os.getpid())
 target=compile_tool();names=[];idx={};midx={};weights=[]
 for layer,d in b.layers.items():
  idx[layer]=np.array([(f[0],f[i],f[i+1])for f in d.f for i in range(1,len(f)-1)],dtype=np.int32)
  midx[layer]=np.repeat(np.arange(len(names),len(names)+len(d.atom)),[sum(len(q)-2 for q in d.f[u:u+l])for _,_,u,l in d.atom])
  names.extend([layer]*len(d.atom))
 data=np.empty(sum(len(q)for q in idx.values()),dtype=FMT)
 data['object']=np.concatenate(list(midx.values()))
 proc=subprocess.Popen([str(target),str(STAGE)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
 try:
  for t in times:
   v=transform(b,t)
   data['v']=np.concatenate([vs[idx[k]]for k,vs in v.items()])
   data.tofile(STAGE/(key+'.flat'))
   proc.stdin.write(key+'\n');proc.stdin.flush()
   line=proc.stdout.readline()
   assert line
   groups=list(range(len(names)))
   def cl(a):
    while a!=groups[a]:a=groups[a]
    return a
   contacts=set();trouble=[]
   for l in csv.reader((STAGE/(key+'.join')).open()):
    if l[0]=='link':
     a,c=map(int,l[1:]);groups[cl(a)]=cl(c)
     if names[a]!=names[c]:contacts.add(tuple(sorted((names[a],names[c]))))
    elif l[0]=='self':trouble.append(['self',names[int(l[1])]])
    elif int(l[1]):trouble.append(['zero',l[1]])
   parts=collections.defaultdict(list)
   for i in range(len(names)):parts[cl(i)].append(i)
   for g in sorted(parts.values(),key=len,reverse=True)[1:]:trouble.append(['loose',names[g[0]],g[0]])
   yield sorted(contacts),trouble
 finally:
  proc.stdin.close();proc.wait()
def report(i,l=0,step=2,brief=False):
 from insects import INDEX,build
 b=build(i,INDEX[i-1][2],l)
 lower=[];hits=Counter();failures=Counter();counts=0
 for pairs,fall in sample(b,[f/48 for f in range(0,49,step)]):
  counts+=1;failures.update([tuple(row)for row in fall])
  for a,c in pairs:
   if (a.startswith(('Forewing','Hindwing','FlightWing'))or c.startswith(('Forewing','Hindwing','FlightWing'))):
    if any(s.startswith(('Femur','Tibia','Tarsus','Feeler','Head','Gaster','Abdomen','TailBase','TailMiddle','TailEnd','LeafStem','TrailingProbe')) for s in (a,c))or (a.startswith(('Forewing','Hindwing','FlightWing'))and c.startswith(('Forewing','Hindwing','FlightWing'))and a[-1]!=c[-1]):hits[(a,c)]+=1
   if a.startswith('OuterCover')or c.startswith('OuterCover'):
    if any(s.startswith(('Tibia','Tarsus','Feeler','Head','OuterCover'))for s in [z for z in (a,c)if z!=next(o for o in (a,c)if o.startswith('OuterCover'))]):hits[(a,c)]+=1
   if 'LeafStem'in (a,c):hits[(a,c)]+=1
   if 'SpringJaw.L'==a and 'SpringJaw.R'==c:hits[(a,c)]+=1
 def short(a):return {','.join(map(str,p)):n for p,n in a.items()}
 if failures or hits and not brief:print(i,l,dict(failures),dict(hits),flush=True)
 return dict(id=i,lod=l,frames=counts,structural=short(failures),review=short(hits))
def full(ids,levels,step,tag,brief=False):
 results=[]
 for i in ids:
  for l in levels:
   results.append(report(i,l,step,brief))
 dump(paths(6)[0]/'Verification'/(tag+'.json'),results)
 print('Frames',sum(s['frames']for s in results),'solids and connections flagged',sum(len(s['structural'])for s in results))
if __name__=='__main__':full(parse(sys.argv[1]) or range(1,101),parse(sys.argv[2])or [0,1],int(sys.argv[3]),sys.argv[4],'brief'in sys.argv)
