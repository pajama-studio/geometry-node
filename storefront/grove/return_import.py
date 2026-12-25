"""Import the delivered files through Blender's own glTF importer in a fresh process."""
from binary import *
import bpy,hashlib,sys
def read(items,key,n,dtype='f4'):
 arr=np.empty(len(items)*n,dtype=dtype)
 items.foreach_get(key,arr)
 return arr.reshape(-1,n)
def rgb(v):
 tiny=v<.04045
 return np.where(tiny,v/12.92,((v+.055)/1.055)**2.4)
def one(path,base):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 result=bpy.ops.import_scene.gltf(filepath=str(path),merge_vertices=False)
 assert result=={'FINISHED'},path
 obs=[o for o in bpy.context.scene.objects if o.type=='MESH']
 rec=dict(file=path.relative_to(base).as_posix(),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),objects=len(obs))
 if path.stem=='Reading-Pool':
  n=0;bounds=[]
  for o in obs:
   m=o.data;m.calc_loop_triangles();n+=len(m.loop_triangles)
   v=read(m.vertices,'co',3)
   assert np.isfinite(v).all()and len(m.color_attributes)>=1
  assert n==331448 and len(obs)==216,(n,len(obs))
  rec['triangles']=n
  return rec
 assert len(obs)==1,path
 o=obs[0];mesh=o.data
 a,doc=decode(path)
 v=read(mesh.vertices,'co',3);v=v[:,[0,2,1]].copy();v[:,2]*=-1
 mesh.calc_loop_triangles();t=read(mesh.loop_triangles,'vertices',3,'i4')
 assert np.array_equal(v,a['POSITION'])and np.array_equal(t,a['INDICES']),(path,len(v),len(t))
 assert not mesh.validate(verbose=False,clean_customdata=False),path
 for key,arr in portable(a).items():
  if not key.startswith('_'):continue
  attr=mesh.attributes[key]
  assert attr.domain=='POINT'and attr.data_type=='FLOAT_VECTOR'
  out=read(attr.data,'vector',3)
  assert np.array_equal(out,arr),(path,key,np.abs(out-arr).max())
 col=mesh.color_attributes[0]
 c=read(col.data,'color',4)
 src=a['COLOR_0'].astype('f4')/255.
 if col.domain=='CORNER':src=src[t.ravel()]
 diff=float(np.abs(src-c).max())
 assert diff<.0049,(path,diff,col.data_type)
 assert len(mesh.materials)==1 and not mesh.materials[0].use_backface_culling
 rec.update(triangles=len(t),vertices=len(v),wind=True,exactFaces=True,exactPositions=True,colourError=diff)
 return rec
if __name__=='__main__':
 base=Path(os.environ.get('EXTRACT')or K)
 label='archive' if base!=K else 'master'
 cmd=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
 paths=[*sorted((base/'GLB').glob('*/*.glb')),base/'Examples'/'Reading-Pool.glb']
 if 'sample' in cmd:
  paths=[paths[212],paths[13],paths[126],paths[273],paths[-1]]
  label='trial'
 if 'edited' in cmd:
  base=W/('editor-extracted' if os.environ.get('EXTRACT') else 'editor-pilot')/'models';paths=sorted(base.glob('**/*.glb'));label='editor'
  assert len(paths)>=300
 out=[]
 for p in paths:out.append(one(p,base))
 write(W/'reopened'/('blender-imports-'+label+'.json'),dict(files=out,blender=bpy.app.version_string,amount=len(out),totalTriangles=sum(x['triangles'] for x in out),maxColourDelta=max(e.get('colourError',0)for e in out)))
 print('RETURNED',label,len(out),sum(e['triangles'] for e in out),flush=True)
