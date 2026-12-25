"""Reopen all 100 independent one-metre clips downloaded through the workshop."""
from motionaudit import *
def run():
 base=R/'Checks'
 results={};files=json.loads((base/'All-exports.json').read_text())
 for q in BOOK:
  meta=files['models'][q.ident]
  path=W/'live-downloads'/meta['file']
  assert hashlib.sha256(path.read_bytes()).hexdigest()==meta['sha256']
  r=roll(path,expected=[q.ident]);r.pop('tracks')
  found=roots();ctx.scene.frame_set(0)
  root=found[q.ident];ws={k:o for k,o in parts(root).items() if 'wheel' in k}
  start={k:o.matrix_world.to_quaternion() for k,o in ws.items()}
  diff_motion=0;root_error=0
  for fr in range(48):
   ctx.scene.frame_set(fr,subframe=.5)
   progress=(fr+.5)/48
   delta=(Vector((0,progress,0))-root.matrix_world.translation).length*1000
   root_error=max(root_error,delta)
   for k,o in ws.items():
    expected=Quaternion((1,0,0),-progress*2000/q.dia)@start[k]
    theta=expected.rotation_difference(o.matrix_world.to_quaternion()).angle
    diff_motion=max(diff_motion,abs(min(theta,2*pi-theta)))
  assert root_error<.003 and diff_motion<.002,(q.ident,root_error,diff_motion)
  r.update(mid_frame_samples=48,max_midframe_mm=root_error,max_midframe_rad=diff_motion,download_sha256=meta['sha256'])
  results[q.ident]=r
 assert len(results)==100
 (base/'All-motion.json').write_text(json.dumps(results,indent=1))
 print('Accepted all browser animations and 4,800 intermediate samples',flush=True)
if __name__=='__main__':run()
