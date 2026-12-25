"""Render the actual game triangle stream with its unlit paint and restored normals."""
from report import *
import sys,os,bpy,math
sys.path.insert(1,os.environ['GS'])
import studio as s
from mathutils import Vector
lib={(a,r['level']):r for r in data('game')for a in r['aliases']}
def install(g,r,where=(0,0,0),size=1,turn=0,colour=None,hide=None):
 key=r['id']
 pos=np.fromfile(W/'meshes'/(key+'.flat'),dtype='<f4').reshape(-1,10)[:,:9].reshape(-1,3,3)
 pigment=np.fromfile(W/'colors'/(key+'.paint'),dtype='u1').reshape(-1,3,10).astype('f4')
 if hide is not None:
  m=np.ones(len(pos),dtype=bool);m[hide]=False;pos=pos[m];pigment=pigment[m]
 y=pos.reshape(-1,3)[:,[0,2,1]].copy();y[:,1]*=-1
 N=pigment[:,:,7:].reshape(-1,3)[:,[0,2,1]]-128.;N[:,1]*=-1
 N/=np.maximum(1e-7,np.linalg.norm(N,axis=1,keepdims=True))
 c=(pigment[:,:,:3].reshape(-1,3)/255)**2
 c*=.53+.47*pigment[:,:,3].reshape(-1,1)/255.
 if colour:c=np.repeat(np.asarray([colour],dtype='f4'),len(y),axis=0)
 col=np.column_stack([c,np.ones(len(c),dtype='f4')])
 lab=r['aliases'][0]+' '+r['level']
 me=bpy.data.meshes.new(lab)
 me.from_pydata(y.tolist(),[],np.arange(len(y)).reshape(-1,3).tolist())
 me.polygons.foreach_set('use_smooth',np.ones(len(pos),dtype='?'))
 ca=me.color_attributes.new(name='Color',type='BYTE_COLOR',domain='POINT')
 ca.data.foreach_set('color',col.astype('f4').ravel());me.color_attributes.active_color=ca
 me.materials.append(s.paint());me.update()
 me.normals_split_custom_set_from_vertices(N.tolist())
 o=s.put(g,lab,me,(where[0],-where[2],where[1]));o.rotation_euler[2]=turn;o.scale=(size,)*3
 return o
def lane(level='Near'):
 s.clean();s.setup(9,False,False,2.7)
 g=s.col('Game placement');t='garden/Arch-Trellis'
 for entry in json.load(open(W/'harbour.json')):
  n=entry['key']
  if n in ['rail/Tea-House','house/06-*'] or n=='qb/Pavement-3x3' and -33<=entry['x']<-15 and -6<=entry['z']<=3 or n=='rail/Straight' and -33<=entry['x']<-15 and -9<=entry['z']<=-6:
   install(g,lib[n,level],(entry['x'],entry['y'],entry['z']),entry['scale'],entry['turn'])
 tr=install(g,lib[t,level],(-25.4,0,-2.6))
 if 'save' in sys.argv:
  s.fit((-24,2.7,1.3),(3,-11,12),14,1300,850)
  bpy.ops.wm.save_as_mainfile(filepath=str(QA/'Candidates'/'Tea-House-Lane'/('Original-'+level+'.blend')),compress=True,relative_remap=False)
 for name,v,c,width,w,h in [('Street',(3.3,-13.5,13.3),(-24.16,2.96,1.36),14.78,1248,828),('Plan',(0,-.0001,20),(-24.,3.,1.),13.6,1092,812)]:
  for revision in [False,True]:
   tr.location=(-25.45,3,0) if revision else (-25.4,2.6,0)
   tr.rotation_euler.z=math.pi*.5 if revision else 0;tr.scale=(.84,)*3 if revision else (1.,)*3
   s.fit(c,v,width,w,h)
   s.shot(QA/'Evidence'/'Tea-House-Lane'/(level+'-'+name+('-revised.png' if revision else '-original.png')))
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 for l in args:
  if l in ('Near','Far'):lane(l)
