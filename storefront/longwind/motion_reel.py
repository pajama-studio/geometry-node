"""A real 8 s tabletop loop, in four simultaneous views. Frame 193 closes."""
from photos import *
import sys
PACK=W/'motion-panes';PACK.mkdir(exist_ok=True)
SIZE=720,454
SHOTS={
 'A':('Pump', (3.729,1.401,2.443),(5.519,-10.181,6.199),9.986),
 'B':('Paddles',(.001,-.199,1.324),(9.162,-4.812,4.825),5.262),
 'C':('Farm',(-.025,-.252,2.524),(4.829,-16.758,9.998),18.746),
 'D':('Platform',(-1.983,-2.914,1.462),(-3.291,-12.218,5.771),11.628)
}
def views(name,dry=False):
 key,p,d,span=SHOTS[name]
 j=PICKS[key][0]
 reopen(j)
 if key=='Paddles':
  for obj in ctx.scene.objects:
   if obj.name.startswith(('045-','049-','053-')):obj.hide_render=True
 s=ctx.scene
 w,h=SIZE
 camera(p,d,span,w,h)
 s.render.use_persistent_data=True
 s.cycles.use_animated_seed=False
 s.cycles.seed=7419
 s.cycles.max_bounces=5
 s.render.image_settings.compression=23
 out=PACK/name if not dry else W/'preview'
 out.mkdir(exist_ok=True)
 for i in ([1,96] if dry else range(1,194)):
  s.frame_set(i)
  f=('Pane'+name if dry else '')+str(i).zfill(3)
  if not dry and (out/(f+'.png')).exists():continue
  render(f,4 if dry else 6,out,w,h)
if __name__=='__main__':
 seqs=sys.argv[sys.argv.index('--')+1:]if '--'in sys.argv else ['full']
 for n in (seqs[1:]or sorted(SHOTS)):views(n,seqs[0]=='proof')

