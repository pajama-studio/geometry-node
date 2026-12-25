"""Sample a complete motion after opening the saved source and reimporting glTF."""
from roundtrip import *
def roll(pth,expected=None):
 read(pth);d=ctx.scene
 found=roots()
 if not expected:expected=['001','070','090']
 assert sorted(found)==sorted(expected)
 assert d.render.fps==24
 start=0 if pth.suffix=='.glb' else 1
 d.frame_set(start);startpose={k:r.matrix_world.copy() for k,r in found.items()}
 wheels={k:{s:o for s,o in parts(r).items() if 'wheel' in s} for k,r in found.items()}
 initial={(k,s):o.matrix_world.to_quaternion() for k,dct in wheels.items() for s,o in dct.items()}
 errors=[];dist=[];height=[];contact=[];poses=[]
 for frame in range(49):
  d.frame_set(start+frame);delta=frame/48
  for k,root in found.items():
   p=BOOK[int(k)-1]
   rootpos=root.matrix_world.translation
   meters=rootpos-startpose[k].translation
   dist.append((meters-Vector((0,delta,0))).length)
   for part,o in wheels[k].items():
    expected_rotation=Quaternion((1,0,0),-delta*2000/p.dia)@initial[k,part]
    mat=o.matrix_world
    true=mat.to_quaternion();rot=true.rotation_difference(expected_rotation).angle
    errors.append(abs(min(rot,2*pi-rot)))
    height.append(abs(mat.translation.z*1000-p.dia/2))
    vv,tt=geo(o,True)
    contact.append(abs(float(np.min(vv[:,2]))))
    if frame%12==0:
     poses.append(dict(frame=frame,board=k,part=part,centre_m=list(mat.translation),quat_wxyz=list(true)))
 # A faceted wheel alternating between vertices and edges may vary by less than its sagitta.
 r=dict(file=pth.name,samples=49,wheels=len(wheels)*4,frames=[start,start+48],duration_s=2,travel_m=1,
  root_error_mm=max(dist)*1000,axle_error_mm=max(height),orientation_error_rad=max(errors),
  max_faceted_tread_gap_mm=max(contact),tracks=poses)
 print('Animation',pth.name,'max errors',r['root_error_mm'],r['axle_error_mm'],max(errors),max(contact))
 assert max(dist)<.00001 and max(height)<.001 and max(errors)<.002 and max(contact)<.26
 return r
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 base=Path(args[0]);folder=Path(args[1]);folder.mkdir(parents=True,exist_ok=True)
 results=[roll(base/'Blender/Roll-Study.blend'),roll(base/'Roll-Study.glb')]
 for path in args[2:]:results.append(roll(Path(path),[Path(path).name[:3]]))
 (folder/'Motion.json').write_text(json.dumps(results,indent=1))
