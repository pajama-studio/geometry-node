"""Proof photos and catalogue screens. Cameras capture the models only."""
from studio import *
def batch(i,what,source=None,starts=None,path=None,count=5):
 ids=BOOK[i-1:i-1+count];count=len(ids)
 size=max(p.L for p in ids)*.001*1.136
 w=max(.285,max(max(p.W,p.track+p.breadth+6) for p in ids)*.001*1.37)
 side=what=='side'
 if side:w=max(.201,.00136*max(board(p).bounds()[1][2] for p in ids))
 height=1100 if not side else 1360
 if what=="alpha":height=1360
 width=int(height*w/size);w=size*width/height
 clean()
 g=col('Studio sample')
 for j,p in enumerate(ids):
  h=board(p)
  root=install(h,g) if source is None else source(p,g)
  u=(j-(count-1)*.5)*w
  if not side:
   root.location=(u,0,h.bounds()[1][2]*.001+.0003 if what in ('under','alpha') else 0)
   root.rotation_euler=(0,pi if what in ('under','alpha') else 0,0)
  else:
   root.rotation_euler=(0,-pi/2,0)
   root.location=(u+h.bounds()[1][2]*.00049,0,.156)
 studio((0,0,.068),(0,0,1.74),w*count,base=0 if not side else -.28,paper='Ceramic',w=width*count,h=height)
 # Broad, near-vertical studio light for consistent crops and legible embossing.
 lamps=[o for o in ctx.scene.objects if o.type=='LIGHT']
 for o in lamps:
  if o.data.type=='SUN':
   o.rotation_euler=Vector((3,-1.4,-6)).to_track_quat('-Z','Y').to_euler()
   o.data.angle=.25
  else:o.data.energy*=.53
 ctx.scene.view_settings.exposure=-.15
 if what=='alpha':
  ctx.scene.render.film_transparent=True
  ctx.scene.render.image_settings.color_mode='RGBA'
  bpy.data.objects['Paper floor'].hide_render=True
 folder=path or W/'strips';folder.mkdir(exist_ok=True,parents=True)
 render(f'{what}-{ids[0].ident}',8,folder=folder)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 for j in range(int(args[0]),int(args[1])+1,5):
  for view in args[2:] or ['under','grip','side']:batch(j,view)
