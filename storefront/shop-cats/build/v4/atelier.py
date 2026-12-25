"""Procedural pigment atlas. All markings originate in three-dimensional coat coordinates."""
from unwrap import *
import zlib,struct,functools
def png(array):
    assert array.dtype==np.uint8
    h,w,c=array.shape
    def chunk(k,raw):return struct.pack('>I',len(raw))+k+raw+struct.pack('>I',zlib.crc32(k+raw))
    lines=b''.join(b'\0'+line.tobytes() for line in array[::-1])
    return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>2I5B',w,h,8,{3:2,4:6}[c],0,0,0))+chunk(b'IDAT',zlib.compress(lines,7))+chunk(b'IEND',b'')
@functools.lru_cache(None)
def layout():
    data=dict(np.load(W/'cache'/'layout.npz',allow_pickle=False))
    for name in MAJOR:data[name+'faces']=json.loads((W/'cache'/(name+'.json')).read_text())
    return data
def texels(g,tab):
    n=g.name
    pts=tab[n+'at'];ws=tab[n+'mix']
    def sample(v):
      return np.einsum('ijk,ij->ik',np.array(v,dtype='f')[pts],ws)
    obj=SimpleNamespace(name=g.name,v=sample(g.v))
    if n=='Tail':
     a=tau*np.arange(len(g.v))/16
     parts=sample(np.column_stack((g.block,np.sin(a),np.cos(a))))
     obj.block=parts[:,0];obj.phase=np.arctan2(parts[:,1],parts[:,2])*16/tau
    return obj
def baked(p,gs,force=False):
    path=W/'cache'/(p.label+'.png')
    masks=W/'cache'/(p.label+'.bin')
    tab=layout();draw=force or not (path.is_file() and masks.is_file())
    if draw:
     alb=np.full((SIZE*SIZE,3),.54,dtype=np.float32)
     mixmap=np.zeros((SIZE*SIZE,4),dtype=np.float32)
     palette=np.array(list(map(rgb,p.colors[:4])),np.float32)
    # Small features use a compact editable set of samples along the top edge.
    chips={}
    for g in gs:
     if g.name in MAJOR:
      g.f=tab[g.name+'faces']
      g.uv=tab[g.name+'uv']
      if draw:
       tx=texels(g,tab);idx=tab[g.name+'px']
       coat=paint(p,tx,mask=True)
       mixmap[idx]=coat
       alb[idx]=np.einsum('ij,jk->ik',coat,palette)
       if g.name=='Torso':
        select=tx.v[:,2]<2*p.h
        zone=SimpleNamespace(name=g.name,v=tx.v[select])
        alb[idx[select]]=paint(p,zone)
        mixmap[idx[select]]=0
     else:
      uv=[];colors=paint(p,g)
      for face in g.f:
       k=tuple(g.tone[i] for i in face)
       if len(set(k))==1:k=k[:1]
       assert len(k)<=4
       chip=chips.setdefault(k,len(chips))
       x=(chip%51)*20;y=H+2+(chip//51)*20
       assert y+20<=SIZE
       if draw:
        # Each quad has its own tiny gradient with a wide gutter.
        c=np.array([colors[i] for i in face]);q=np.arange(20,dtype='f')
        t=np.clip((q-5)/9,0,1)
        if len(k)==1:tile=np.broadcast_to(c[0],(20,20,3))
        else:
         A,B,C,D=c[0],c[1],c[2],c[-1]
         left=mix(A,D,t[:,None]);right=mix(B,C,t[:,None])
         tile=mix(left[:,None,:],right[:,None,:],t[None,:,None])
        alb.reshape(SIZE,SIZE,3)[y:y+20,x:x+20]=tile
       for i in range(len(face)):
        a,b=[(5.5,5.5),(14.5,5.5),(14.5,14.5),(5.5,14.5)][i if len(k)>1 else 0]
        uv.append(((x+a)/SIZE,(y+b)/SIZE))
      g.uv=np.array(uv,dtype='f')
    if draw:
     alb[tab['to']]=alb[tab['from']];mixmap[tab['to']]=mixmap[tab['from']]
     alb[alb<0]=0
     tex=np.uint8(np.clip(np.where(alb>.0031308,1.055*alb**(1/2.4)-.055,alb*12.92),0,1)*255+.5)
     path.write_bytes(png(tex.reshape((SIZE,SIZE,3))))
     packed=np.uint8(np.clip(mixmap*214+.5,0,255)).reshape(SIZE,SIZE,4)
     masks.write_bytes(zlib.compress(packed[::-1].tobytes(),6))
     put(W/'cache'/(p.label+'.json'),[list(x) for x in chips])
    return path

def image_data(path):
    name=path.name
    im=bpy.data.images.get(name)
    if im:return im
    data=path.read_bytes()
    im=bpy.data.images.new(name,width=1,height=1,alpha=False);im.source='FILE'
    loc='//'+name
    im.filepath_raw='//'+' '*1021;im.filepath_raw=loc
    im.pack(data=data,data_len=len(data))
    for e in im.packed_files:e.filepath='//'+' '*1021;e.filepath=loc
    im.colorspace_settings.name='sRGB'
    assert im.size[0]==SIZE,tuple(im.size)
    return im
def cat_objects(p,force=False):
    c=col(p.label);gs=character(p)
    im=image_data(baked(p,gs,force))
    out=[]
    for g in gs:
     o=install(g,c,p);out.append(o)
     me=o.data
     # bmesh has recalculated winding. Match every face corner by the original vertex.
     v=me.uv_layers.new(name='Coat');indices=[];i=0
     for f,t in zip(g.f,me.polygons):
       newv=t.vertices[:];indices.extend(i+f.index(k) for k in newv);i+=len(f)
     assert len(indices)==len(v.data)
     v.data.foreach_set('uv',g.uv[indices].astype('f').ravel())
     me.color_attributes.remove(me.color_attributes[0]);me.update()
     old=me.materials[0];key=p.label+' | '+old.name
     m=bpy.data.materials.get(key)
     if not m:
      m=old.copy();m.name=key
      nodes=m.node_tree.nodes;bs=nodes.get('Principled BSDF')
      for node in list(nodes):
       if node.type=='VERTEX_COLOR':nodes.remove(node)
      co=nodes.new('ShaderNodeTexImage');co.image=im;co.location=(-421,373);co.label='Painted coat and trim';co.name='Pigment'
      m.node_tree.links.new(co.outputs['Color'],bs.inputs['Base Color'])
     me.materials[0]=m
    return out
if __name__=='__main__':
 for n in sys.argv[sys.argv.index('--')+1:]:
    p=profile(int(n));s=fresh();o=cat_objects(p,True);lights(color='d9dac9')
    for j,a in enumerate([(.73,-1,.29),(-1.2,-.22,.23),(0,-1,.04)]):
     cam((0,0,.24*p.h),a,.78 if j!=2 else .63,764,700)
     photo(W/'study'/f'coat-{p.code}-{j}.png',10)

