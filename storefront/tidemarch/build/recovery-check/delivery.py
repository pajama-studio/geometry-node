from export_glb import *
import csv,zlib
LIB=K/'GLB'
from travel import small
def docked(t):
 body=rig(None)
 for n in body:
  if n['name']=='Beacon_motor':n['q']=yaw(t*TAU)
 return body
def writeparts(lib):
 table=[]
 for i,b in lib.items():
  w=Writer(b.name);w.attach([node(b.name,mesh=i)],lib)
  p=LIB/'Parts'/(b.name+'.glb');r=w.save(p)
  x=b.spec();x['path']=p.relative_to(K).as_posix()
  x['bytes']=p.stat().st_size
  table.append(x)
 (K/'Parts.json').write_text(json.dumps(table,indent=1,ensure_ascii=False)+'\n')
 with (K/'Parts.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['ID','Part','Family','Use','Origin','Width m','Depth m','Height m','Triangles','File'])
  for e in table:
   w.writerow([f"{e['id']:03}",e['title'],e['group'],e['use'],e['pivot'],*(round(b-a,4) for a,b in zip(e['min'],e['max'])),e['triangles'],e['path']])
 return table
def clips(w,solo=False):
 w.clip('Tread',[rig(i/96,solo) for i in range(97)])
 if not solo:w.clip('Watch',[docked(i/96) for i in range(97)])
def scene_file(p,lib,stations,move=0):
 w=Writer(p.stem);w.attach(stations,lib)
 if move:clips(w,move==2)
 return w.save(p)
def simple(lib,path):
 # Merged by rigid motion. Keep all original node names for animation transfers.
 sparse={i:small(b) for i,b in lib.items()}
 drop={75,76,78,84,93,96}
 fixed=[o for o in layout() if o['mesh'] not in drop]
 nodes=rig(None)
 hull=[n for n in nodes if n['mesh']==21]
 sparse[1001]=merge(fixed+hull,sparse,'Waterfront')
 sparse[1002]=merge([node('bearing',mesh=24),node('strut',mesh=25)],sparse,'Knee')
 sparse[1003]=merge([node('tread',mesh=29),*(node('toe',(1.703,k*.619,0),yaw(k*.186),30) for k in [-1,1])],sparse,'Shoe')
 for i in (26,27):
  sparse[1000+i]=merge([node('port',mesh=i),node('starboard',(0,2.442,0),mesh=i)],sparse,'Twin '+lib[i].info['title'])
 for n in nodes:
  i=n['mesh'];k=n['name']
  if i in [21,25,30] or '_Star' in k:n['mesh']=0
  elif i in (26,27):n['mesh']=1000+i
  elif i==24:n['mesh']=1002
  elif i==29:n['mesh']=1003
 nodes+=[node('Waterfront',Z,I,1001,'Hull')]
 w=Writer('Tidemarch Travel',True);w.attach(nodes,sparse);clips(w);return w.save(path)
def export_all():
 lib=models();table=writeparts(lib);reports=[]
 reports.append(scene_file(LIB/'Tidemarch.glb',lib,rig()+layout(),1))
 reports.append(simple(lib,LIB/'Tidemarch-Travel.glb'))
 reports.append(scene_file(LIB/'Low-Water-Wharf.glb',lib,quay_layout()))
 reports.append(scene_file(LIB/'Walker.glb',lib,rig(None,True),2))
 # Flat static version for viewers unable to handle transform animation.
 machine(LIB/'Tidemarch-Parked.glb',lib,static=True)
 (W/'gltf.json').write_text(json.dumps(reports,indent=1))
 print(reports)
if __name__=='__main__':export_all()
