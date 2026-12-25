"""Native source, images of those scenes, and an appendable library."""
from layout import *
from studio import *
import numpy as np
import argparse
P.update(WarmPaper='EBDDC6',WarmSky='C7DAD3',Feather='F6E8CC',PaleSky='C7D9DA',HarbourPaper='C5D3C3')
BACKDROPS=['WarmPaper','PaleSky','Feather','WarmPaper','HarbourPaper']
VIEWS=[(6.64,-14.66,9.45),(5.38,-13.55,8.87),(6.213,-13.36,11.06),(6.11,-14.48,9.97),(6.319,-15.155,10.16)]
def range_view(points,delta,w,h,pad=1.083):
 z=unit(delta);x=unit(cross(C,z))if abs(z[2])<.999 else A;y=cross(z,x)
 basis=np.array([x,y,z])
 a=np.concatenate([pts@basis.T for pts in points])
 lo,hi=a.min(0),a.max(0)
 target=(lo+hi)*.5@basis
 span=pad*max(hi[0]-lo[0],(hi[1]-lo[1])*(w/h))
 return target.tolist(),float(span)
def points(g):
 out=[]
 ctx.view_layer.update()
 for o in g.all_objects:
  if o.type!='MESH' or o.hide_render:continue
  p=np.empty(3*len(o.data.vertices),dtype='f');o.data.vertices.foreach_get('co',p)
  m=np.array(o.matrix_world)
  out.append(p.reshape(-1,3)@m[:3,:3].T+m[:3,3])
 return out
def native_clock():
 s=ctx.scene;s.frame_start=1;s.frame_end=192;s.render.fps=24;s.frame_set(1)
 s.render.use_motion_blur=False
 ctx.view_layer.update()
def display(j,w=1600,h=1180,path=None,view=None,pad=1.075):
 clean();s=ctx.scene
 sc=Display(j)
 s.name=sc.name
 world=col('01 | '+ROUTE[j])
 cache={}
 for row in sc.rows:
  b=row['b'];g=col(row['tag'],world)
  root=install(b,g,row['at'],row['ang'],row['tag'],cache=cache)
  if getattr(b,'n',0) in [1,28,41,53,61,81,62] and 'id'in b.info:
   s0=b.n
   point(world,(-.112,-.016,1.826 if s0!=61 else 2.02),32 if s0!=61 else 56,.338,parent=root)
 native_clock()
 delta=view or VIEWS[j];target,span=range_view(points(world),delta,w,h,pad)
 studio(target,delta,span,base=sc.base-.0013,paper=BACKDROPS[j],w=w,h=h,lightsize=span*.897)
 setup_view()
 if path:write(path)
 return world
def write(path):
 path.parent.mkdir(parents=True,exist_ok=True)
 ctx.scene.render.filepath='//Render/Longwind.png'
 bpy.ops.wm.save_as_mainfile(filepath=str(path),check_existing=False,compress=True)
 print('Saved',path.name,'objects',len(ctx.scene.objects),'meshes',len(bpy.data.meshes),flush=True)
def smoke():
 for i in range(5):
  display(i,w=812,h=596)
  render('View'+str(i+1),4)

def portraits(indexes,w=588,h=588):
 for n in indexes:
  clean();b=item(n,0);g=col('Catalogue')
  root=install(b,g,move=False)
  native_clock()
  delta=(5.933,-10.211,5.933)
  if n in [4,5,8,18,23,24,27,29,30,31,32,33,34,40,44,46,48,51,55,63,66,67,68,75,78,82,84,88,93,95,98]:delta=(4.679,-9.295,8.857)
  if n in [79,89]:delta=(-6.716,-11.644,5.37)
  if n in [21,62,85,97]:delta=(6.899,-11.926,4.746)
  if n in [26,36,49,55,94]:delta=(4.177,-11.391,7.164)
  if n in [85,90,92]:delta=(7.279,-11.288,5.041)
  target,span=range_view(points(g),delta,w,h,1.167)
  studio(target,delta,span,base=b.bounds()[0][2]-min(.0022,span*.001),paper='WarmPaper',w=w,h=h,lightsize=span)
  render('%03d'%n,7,W/'plates')
  item.cache_clear()
def main():
 args=sys.argv[sys.argv.index('--')+1:]if '--'in sys.argv else ['smoke']
 if args[0]=='smoke':smoke()
 elif args[0]=='portraits':portraits(seq(args[1:]or['1-100']))
 else:
  for x in seq(args[1:]or['1-5']):
   j=x-1;display(j,path=K/'Blender'/(file_name(j)+'.blend'))
if __name__=='__main__':main()
