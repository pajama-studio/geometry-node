"""Photograph the shipped GLBs. The paper, photographic lights and camera are studio equipment."""
from produce import *
D=W/'shops'/'lamp';D.mkdir(exist_ok=True,parents=True)
source=Path(os.environ.get('PAW_BUYER',ROOT))
def bounds_pix(objects,eye):
 q=(-Vector(eye).normalized()).to_track_quat('-Z','Y')
 rot=np.eye(3) if eye==(0,0,10) else np.array(q.to_matrix())
 points=[]
 for o in objects:
  if o.type!='MESH':continue
  xyz=np.empty(len(o.data.vertices)*3,dtype='float32')
  o.data.vertices.foreach_get('co',xyz);m=np.array(o.matrix_world)
  points.append(xyz.reshape(-1,3)@m[:3,:3].T+m[:3,3])
 cloud=np.vstack(points);local=cloud@rot
 return local.min(axis=0),local.max(axis=0),rot
def paper():
 stage();s=ctx.scene
 s.render.image_settings.file_format='PNG'
 s.render.use_persistent_data=True
 s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=1
 s.render.image_settings.compression=12
 return s
def expose(s,name,samples):
 s.cycles.samples=samples
 s.render.filepath=str(D/(name+'.png'));bpy.ops.render.render(write_still=True)
def photo(plot,name,eye,quality):
 bpy.ops.wm.read_factory_settings(use_empty=True);s=ctx.scene;s.render.fps=24
 objs=[];placements=[]
 for n,x,y,a,t in plot:
  r=ROWS[n-1];k=r['key'];path=source/r['file']
  assert digest(path)==json.loads((source/r['interface']).read_text())['files'][0]['sha256']
  before=set(s.objects)
  assert bpy.ops.import_scene.gltf(filepath=str(path))=={'FINISHED'}
  parts=[ob for ob in s.objects if ob not in before]
  s.frame_set(round(t*round(timing(k)*24)));ctx.view_layer.update()
  # Keep this exact keyed pose while placing the next model.
  for o in parts:
   if o.animation_data:
    local=o.matrix_basis.copy();o.animation_data_clear();o.matrix_basis=local
  o=next(o for o in parts if not o.parent)
  o.rotation_mode='XYZ';o.rotation_euler.z=math.radians(a);ctx.view_layer.update()
  l,h,_=bounds_pix(parts,(0,0,10))
  o.location.x+=x-(h[0]+l[0])*.5;o.location.y+=y-(h[1]+l[1])*.5
  ctx.view_layer.update()
  l,h,_=bounds_pix(parts,eye);placements.append((k,l.tolist(),h.tolist()))
  objs.extend(parts)
 lo,hi,R=bounds_pix(objs,eye)
 print('FRAMING',name,np.round(hi-lo,3),'placement',[(k,np.round(v[:2],3).tolist(),np.round(z[:2],3).tolist())for k,v,z in placements],flush=True)
 aspect=2.56 if name.endswith('G') else 1.95
 scale=max(hi[0]-lo[0],aspect*(hi[1]-lo[1]))*1.142
 target=((lo+hi)*.5)@R.T
 s=paper()
 camera(target,eye,scale,(2560 if name.endswith('G') else 2340) if quality else (1024 if name.endswith('G') else 936),(1000 if name.endswith('G') else 1200) if quality else (400 if name.endswith('G') else 480))
 expose(s,name,14 if quality else 4)
def reel(n):
 r=ROWS[n-1];k=r['key']
 f=source/r['file'];assert digest(f)==json.loads((source/r['interface']).read_text())['files'][0]['sha256']
 open_glb(f)
 eye=EYES.get(k,VIEWS.get(k,((5.6,-9.74,5.69),.38)))[0]
 s=ctx.scene;allobjs=list(s.objects)
 frames=round(timing(k)*24)
 rank=[]
 for i in range(frames+1):
  s.frame_set(i);ctx.view_layer.update()
  low,high,R=bounds_pix(allobjs,eye)
  rank.append((low,high))
 lo=np.min([a for a,b in rank],axis=0);hi=np.max([b for a,b in rank],axis=0)
 aspect=1.28
 scale=max(hi[0]-lo[0],aspect*(hi[1]-lo[1]))*1.23
 target=((lo+hi)*.5)@R.T
 s=paper();camera(target,eye,scale,576,450)
 folder=D/f'Loop{n:03d}';folder.mkdir(exist_ok=True)
 for i in range(0,frames,2):
  fn=f'Loop{n:03d}/f{i//2:03d}'
  if (D/(fn+'.png')).is_file():continue
  s.frame_set(i);ctx.view_layer.update();expose(s,fn,5)
 print('PLAY',k,frames//2,flush=True)
A=[(98,.12,.95,-17,.013),(1,2.82,.48,-15,.28),(3,-2.02,1.06,23,.39),(11,-2.45,-.84,30,.48),(42,-.77,-.90,-15,.46),(37,.18,-1.34,8,.4),(8,1.25,-1.24,14,.184)]
B=[(1,-2.49,.98,19,.28),(98,.22,.85,-17,.013),(76,2.39,.93,-33,.24),(11,-1.6,-1.36,48,.465),(42,.04,-1.1,0,.47),(31,1.69,-1.03,-15,.429)]
C=[(1,-2.6,-.12,22,.39),(98,.26,1,-22,.013),(76,2.51,1.02,-31,.24),(11,-1.7,-1.49,46,.465),(18,.17,-1.05,10,.227),(31,2.16,-.91,-16,.414)]
E=[(1,-2.64,.2,22,.32),(98,.07,1.17,-24,.013),(3,1.96,1.0,18,.39),(11,-2.26,-1.81,34,.465),(42,-.37,-1.16,13,.41),(8,1.36,-1.04,6,.18),(37,2.62,-1.21,-11,.4)]
F=[(1,-2.61,.48,22,.39),(98,.26,1.05,-22,.013),(76,2.53,1.07,-31,.24),(11,-.735,-2.66,39,.465),(18,.62,-1.37,12,.227),(31,2.35,-1.57,-18,.414)]
G=F+[(42,4.46,.73,-22,.50),(23,4.52,-1.62,-17,.44),(51,-5.20,.71,20,.31),(16,-4.93,-1.86,29,.34)]
if __name__=='__main__':
 for choice in sys.argv[sys.argv.index('--')+1:]:
  if choice.isdigit():reel(int(choice))
  else:photo(dict(A=A,B=B,C=C,E=E,F=F,G=G)[choice[-1]],choice,(0,-15,7.65),'Final'in choice)
