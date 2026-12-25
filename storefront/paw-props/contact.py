from preview import *
from catalog import KITS
targets={
'Hammock':((0,0,.398),(4.6,-10.9,5.),2.50),
'SpringBoard':((0,0,.282),(7.4,-6.5,6.05),2.52),
'SlidePad':((0,0,.14),(5.4,-7.86,8.4),1.67),
'RopePost':((.078,0,.81),(3.28,-10.7,4.25),2.26),
'ScratchTree':((0,1.45,1.074),(6.55,-9.56,5.7),4.85),
}
def capture(key,fast=True,lite=False,values=None,name=None):
 tag=key+('-Lite'if lite else'')
 load(tag)
 if values:
  from controls import motion
  from mathutils import Quaternion
  m=motion(KITS[key]().center(),values)
  for who,what in m.items():
   o=bpy.data.objects[who]
   for t,v in what.items():
    if t=='translation':o.location=yz(v)
    if t=='rotation':
     o.rotation_mode='QUATERNION';o.rotation_quaternion=Quaternion((v[3],v[0],-v[2],v[1]))
    if t=='scale':o.scale=(v[0],v[2],v[1])
  ctx.view_layer.update()
 stage()
 n=734 if fast else 1456
 snap(name or tag,*targets[key],n,n,5 if fast else 18)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 for k in args:
  if k in KITS:capture(k,'full'not in args,'lite'in args)
