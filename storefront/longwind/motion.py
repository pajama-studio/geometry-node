"""Check 193 poses per mechanism. Explicitly review all non-bearing contacts."""
from fit import *
def test_turns(sc):
 work=W/'swing';work.mkdir(exist_ok=True,parents=True)
 exe=W/'swing-test'
 if not exe.exists() or any((D/src).stat().st_mtime>exe.stat().st_mtime for src in ['support.cpp','swing.cpp']):
  subprocess.run(['c++','-std=c++17','-O3','-I',str(SD),str(D/'swing.cpp'),'-o',str(exe)],check=True)
 for target in sc.rows:
  b=target['b']
  for key,pivot in b.axes.items():
   if not pivot.get('motion'):continue
   job='%03d-%d'%(b.n,b.lod);path=work/(job+'.flat');static=work/(job+'-env.flat')
   moving=[];fixed=[]
   with path.open('wb')as actor,static.open('wb')as room:
    for row in sc.rows:
     other=row['b']
     for k,d in other.layers.items():
      dyn=target is row and k==key
      f,dsc=(actor,moving)if dyn else (room,fixed)
      atoms,owner,src=triangles(d)
      v=element(row,k,0)
      q=np.empty((len(v),10),np.float32)
      q[:,:9]=v.reshape(-1,9)
      q[:,9].view(np.int32)[:]=owner+len(dsc);q.tofile(f)
      for ai,(v0,nv,f0,nf)in enumerate(d.atom):
       scope=other.scopes[other.labels[(k,ai)]]
       dsc.append('%s/%s/%s.%d/%s'%(other.info.get('id','site'),k,scope[1][:-3],scope[2],d.codes[f0]))
   center=plus(xf(pivot['at'],frame(target['ang'])),target['at'])
   axis=xf({'X':A,'Y':B,'Z':C}[pivot['axis']],frame(target['ang']))
   track=angles(pivot['motion'])
   poses=np.interp(np.arange(193)/24,*zip(*track))
   args=[job+'-env',job,*center,*axis,len(poses),*poses]
   subprocess.run([str(exe),str(work)],input=' '.join(map(str,args))+'\n',text=True,check=True)
   contacts=collections.defaultdict(set);frames=0
   for line in csv.reader((work/(job+'.csv')).open()):
    number=int(line[0]);frames+=1
    for p in line[1:]:
     u,v=map(int,p.split('/'))
     contacts[(fixed[u],moving[v])].add(number)
   assert frames==193
   hits=[dict(body=a,moving=e,frames=len(tt),start=min(tt)+1,last=max(tt)+1)for (a,e),tt in sorted(contacts.items())]
   print(job,'contacts',len(hits),flush=True)
   if not b.lod:
    for hit in hits:print(' ',hit['body'],hit['moving'],hit['frames'],flush=True)
   path.unlink();static.unlink()
   yield dict(display=sc.name,part=b.n,detail=LEVELS[b.lod],layer=key,pivot=list(center),axis=list(axis),frames=frames,contacts=hits)
if __name__=='__main__':
 os.environ['TRACE']='1';rows=[]
 for j in seq(sys.argv[1:]or['2-5']):
  for l in os.environ.get('LODS','012'):
   rows.extend(test_turns(Display(j-1,int(l))))
 (W/'swing/checks.json').write_text(json.dumps(rows,indent=1))
