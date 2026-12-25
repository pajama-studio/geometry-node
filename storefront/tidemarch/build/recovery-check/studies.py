"""Three reproducible, fitted subassemblies and their separate diagram positions."""
from export_glb import *
from functools import lru_cache
@lru_cache(None)
def lift():return -machinery()[40].bounds()[0][2]
studykeys=['Great-Light','Tide-Drive','Short-Pier']
studytitles=['Tower stack','Gear train','Pier steps']
studyclip=['Watch','Turn',None]
def make_study(index,t=0,separated=False):
 parts=[]
 def add(i,x=0,y=0,z=0,a=0,offset=Z):
  co=plus((x,y,z),offset) if separated else (x,y,z)
  parts.append(node('Study_%03d_%02d'%(i,len(parts)),co,yaw(a),i,None,studytitles[index]))
 if index==0:
  add(1)
  add(2,z=HEIGHT,offset=(0,0,2.42))
  add(3,z=HEIGHT+.83,offset=(0,0,5.66))
  add(4,z=HEIGHT+.83+1.02,a=t*TAU,offset=(0,0,11.11))
  add(5,z=HEIGHT+.83+5.1,offset=(0,0,12.36))
  add(6,z=HEIGHT+.83+5.1+3.37,offset=(0,0,13.77))
 elif index==1:
  add(40,z=lift())
  add(31,z=lift(),a=t*TAU,offset=(-.312,0,1.99))
  add(32,x=2.88,z=lift(),a=pi/8-2*t*TAU,offset=(.344,0,2.88))
 else:
  add(52,z=1.2,offset=(0,.766,0))
  add(51,y=-2.25,z=1.2,offset=(0,0,1.388))
  for y in [-1.625,-2.875]:add(60,y=y)
  add(55,y=-2.997,offset=(0,-.927,0))
  add(53,y=1.355,z=1.2,offset=(0,.766,1.649))
  add(57,x=1.07,y=-2.548,z=1.2,offset=(0,0,2.591))
 return parts
def save_studies():
 lib=models();data={};scenes=[]
 for i,key in enumerate(studykeys):
  initial=make_study(i);apart=make_study(i,separated=True)
  w=Writer(key);w.attach(initial,lib)
  if studyclip[i]:w.clip(studyclip[i],[make_study(i,f/96) for f in range(97)])
  r=w.save(K/'GLB'/(key+'.glb'));scenes.append(r)
  data[key]=dict(title=studytitles[i],clip=studyclip[i],nodeOrder=[dict(name=n['name'],part=n['mesh'],location=n['at'],rotation_wxyz=n['q'],diagramLocation=d['at']) for n,d in zip(initial,apart)])
 print('Subassemblies',scenes)
 (W/'studies.json').write_text(json.dumps(scenes,indent=1)+'\n')
 records=dict(unit='metres',axes='Blender XYZ with Z up. Convert (x,y,z) to glTF (x,z,-y). Quaternions here use w,x,y,z. Locations refer to the part origin. Diagram locations are display offsets for the three studies only.',examples=data)
 for key,nd in [('Tidemarch',rig()+layout()),('Low-Water-Wharf',quay_layout()),('Walker',rig(None,True))]:
  records[key]=dict(pose='Assembled rest',nodes=[dict(name=n['name'],parent=n['parent'],part=n['mesh'] or None,location=n['at'],rotation_wxyz=n['q']) for n in nd])
 (K/'Placement.json').write_text(json.dumps(records,indent=1)+'\n')
if __name__=='__main__':save_studies()
