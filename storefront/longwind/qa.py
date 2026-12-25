"""Inspect one design or selected ranges quickly, while preserving primitive provenance."""
from parts import *
import numpy as np
import subprocess,collections,csv,argparse,os
def triangles(d):
 ixs=[];owners=[];src=[]
 for ai,(base,cv,f0,nf)in enumerate(d.atom):
  for fi in range(f0,f0+nf):
   f=d.f[fi]
   for j in range(1,len(f)-1):
    ixs.append((f[0],f[j],f[j+1]));owners.append(ai);src.append(fi)
 return np.array(ixs,np.int32),np.array(owners,np.int32),np.array(src,np.int32)
def flatten(b,destination):
 desc=[];zero=[];flips=[];top=0
 with open(destination,'wb')as out:
  for layer,d in b.layers.items():
   idx,owner,src=triangles(d);array=np.asarray(d.v,dtype=np.float32)[idx]
   p=np.empty((len(idx),10),dtype=np.float32)
   p[:,:9]=array.reshape(-1,9);p[:,9].view(np.int32)[:]=owner+len(desc);p.tofile(out)
   for i in range(d.count):
    label=b.scopes[b.labels[(layer,i)]] if (layer,i) in b.labels else (layer,'none',0,b.name)
    desc.append('%s/%s:%d/%s'%(label[0],label[1][:-3],label[2],d.codes[d.atom[i][2]]))
   normals=np.cross(array[:,1]-array[:,0],array[:,2]-array[:,0])
   tri_area=np.linalg.norm(normals,axis=1)
   for i in np.flatnonzero(tri_area<1e-10):
    zero.append((i+top,desc[len(desc)-d.count+owner[i]]))
   centres=np.zeros((len(d.atom),3))
   for q,(v0,nv,f0,nf)in enumerate(d.atom):centres[q]=np.array(d.v[v0:v0+nv]).mean(0)
   vols=np.bincount(owner,weights=np.einsum('ij,ij->i',normals,array[:,0]-centres[owner]))
   for i in np.flatnonzero(vols< -1.e-9):
    if layer.split(" | ")[-1] in ("Leaves","Needles","Fabric","Bunting"):continue
    flips.append(desc[len(desc)-d.count+i])
   top+=len(idx)
 return desc,zero,flips
def qa_build(models,where,groups='012345',details=True,name_filter=None):
 folder=W/where;folder.mkdir(exist_ok=True,parents=True);jobs=[];labels={}
 for key,b in models:
  desc,zero,flips=flatten(b,folder/(key+'.flat'))
  labels[key]=desc;jobs.append(key)
  if zero:print(key,'zero',len(zero),zero[:2])
  if flips:print(key,'negative volume',len(flips),collections.Counter(flips).most_common(4))
 tool=Path(os.environ.get('LW_FIND',D.parent/'surface-audit/build/find'))
 if not tool.exists():
  tool=W/'find'
  if not tool.exists():subprocess.run(['c++','-std=c++17','-O3',str(D/'surface-audit/find.cpp'),'-o',str(tool)],check=True)
 subprocess.run([str(tool),str(folder),str(folder)],input='\n'.join(jobs)+'\n',text=True,capture_output=True,check=True)
 for key in jobs:
  desc=labels[key];nums=[float(q)for q in (folder/(key+'.counts')).read_text().split(',')];totals=list(map(int,nums[3::4]))
  (folder/(key+'.flat')).unlink()
  if not details and not nums[1] and not sum(totals[int(q)]for q in groups):continue
  print('%s %d t %d z  %s'%(key,nums[0],nums[1],'/'.join(str(k)for k in totals)))
  if not details:continue
  groupsum=collections.defaultdict(lambda:[0,0])
  for row in csv.reader((folder/(key+'.csv')).open()):
   if not row or row[0]not in groups:continue
   a,q=sorted(desc[int(row[i])]for i in(3,4))
   if name_filter and name_filter not in a and name_filter not in q:continue
   refs=(row[0],a,q)
   groupsum[refs][0]+=1;groupsum[refs][1]+=float(row[5])
  for (cat,x,y),(ct,area) in sorted(groupsum.items(),key=lambda p:(p[0][0],-p[1][1])):
   print('%s %d %.7f %s | %s'%(cat,ct,area,x,y))
if __name__=='__main__':
 ap=argparse.ArgumentParser()
 ap.add_argument('ids',nargs='+')
 ap.add_argument('--lod',default='012')
 ap.add_argument('--find')
 ap.add_argument('--groups',default='01245')
 ap.add_argument('--quiet',action='store_true')
 args=ap.parse_args();os.environ['TRACE']=''if args.quiet else '1'
 qa_build((('%03d-%s'%(n,l),piece(n,int(l)))for n in seq(args.ids)for l in args.lod),'checks',args.groups,not args.quiet,args.find)
