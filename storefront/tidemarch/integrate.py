from form import *
from shutil import copyfile
root=H/'Integration'
for key in ['Tidemarch','Tidemarch-Travel','Walker']:
 for suffix in ['-three.json','-stance.json','.glb']:
  fn=key+suffix
  src=(K/'GLB' if suffix=='.glb' else W)/fn
  tmp=(root/(fn+'.part'))
  copyfile(src,tmp)
  tmp.replace(root/fn)
(root/'README.md').write_text((D/'integration.md').read_text())
(root/'SHA256.txt').write_text(''.join(hashlib.sha256((root/name).read_bytes()).hexdigest()+'  '+name+'\n' for name in ['Tidemarch-Travel.glb','Tidemarch.glb','Walker.glb']))
