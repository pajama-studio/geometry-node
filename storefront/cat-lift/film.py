"""One unbroken camera. Render the actual returned GLB matrices. The cat is only a yardstick."""
from inspect_photo import *
def film(start=0,end=133):
 dest=W/'film';dest.mkdir(exist_ok=True)
 live=(W/'pip-motion.bin')
 info=json.loads((W/'pip-motion.json').read_text())
 frames=np.memmap(live,dtype='<f4',mode='r').reshape(info['n'],-1)
 import_lift()
 lights()
 s=ctx.scene
 camera((-.072,.03,1.94),(-3.18,-11.2,4.77),4.434,864,992)
 s.cycles.samples=6;s.render.use_persistent_data=True
 s.cycles.adaptive_threshold=.035;s.cycles.max_bounces=5
 s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2
 prop=bpy.data.objects
 passenger=place_cat('Pip',(0.,.008,0.),.091)
 passenger.location=(0.,.008,0.)
 passenger.parent=prop['Passenger']
 targets=[prop['Pip '+x].data for x in info['names']]
 assert sum(len(m.vertices)*3 for m in targets)==frames.shape[1]
 for i in range(start,end):
  s.frame_set(min(i,108))
  ladder_state(i>=114)
  at=0
  for md in targets:
   n=len(md.vertices)*3
   md.vertices.foreach_set('co',frames[i%len(frames),at:at+n].copy())
   md.update();at+=n
  ctx.view_layer.update()
  expected=FLOOR+sample(min(i,108))[0]
  assert abs(passenger.matrix_world.translation[2]-expected)<2e-6
  assert prop['LadderRolled'].hide_render==(i>=114)
  s.render.filepath=str(dest/('%03d.png'%i))
  bpy.ops.render.render(write_still=True)
  if i%10==0:print('Exposed',i,s.render.filepath,flush=True)
if __name__=='__main__':
 a=sys.argv[sys.argv.index('--')+1:] if '--'in sys.argv else []
 film(*[int(v)for v in a])

