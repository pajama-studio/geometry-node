"""Add one baked joint clip to an unmodified glTF bind mesh.

Blender 5 exports the static bind, mesh palettes and four-weight skin. This
step samples only deform bones and writes standard glTF TRS channels, so no
Blender drivers, widget animation or control rigs are required at playback.
"""
import sys,os,time,json,hashlib,struct
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from timeline import *
from motion_test import sha
from walk import load_walks,travel,WALKS,LENGTH
from mathutils import Matrix,Quaternion,Vector
import numpy as np
C=Matrix.Rotation(-math.pi*.5,4,'X')
IC=C.inverted()
def load_glb(path):
    data=path.read_bytes()
    signature,v,total,json_length,kind=struct.unpack_from('<4s3I4s',data)
    assert signature==b'glTF' and kind==b'JSON' and v==2 and total==len(data)
    gltf=json.loads(data[20:20+json_length])
    n,b=struct.unpack_from('<I4s',data,20+json_length)
    blob=data[28+json_length:]
    assert b==b'BIN\0' and len(blob)==n and len(gltf['buffers'])==1
    return gltf,bytearray(blob)
def save_glb(path,d,blob):
    while len(blob)%4:blob+=b'\0'
    d['buffers'][0]['byteLength']=len(blob)
    meta=json.dumps(d,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode()
    meta+=b' '*((-len(meta))%4)
    total=len(meta)+len(blob)+28
    path.parent.mkdir(exist_ok=True,parents=True)
    path.write_bytes(struct.pack('<4s3I4s',b'glTF',2,total,len(meta),b'JSON')+meta+struct.pack('<I4s',len(blob),b'BIN\0')+blob)
def transform(node):
    assert 'matrix' not in node
    x,y,z,w=node.get('rotation',[0.,0.,0.,1.])
    return Matrix.LocRotScale(Vector(node.get('translation',[0.,0.,0.])),Quaternion((w,x,y,z)),Vector(node.get('scale',[1.,1.,1.])))
class Bank:
    def __init__(self,r):
        self.r=r
        self.n=r['tw_number']
        self.src=WORK/'static/Characters'/(r.name+'.glb')
        self.out=KIT/'Characters'/(r.name+'.glb') if not os.getenv('TRIAL')else WORK/'try'/(r.name+'.glb')
        d,self.buf=load_glb(self.src)
        self.d=d
        nodes=d['nodes'];joints=d['skins'][0]['joints']
        assert len(joints)==57 and not d.get('animations')
        self.parent={}
        self.bind={}
        self.offset={}
        self.pose={}
        for i in joints:
            for c in nodes[i].get('children',[]):self.parent[c]=i
        for i in joints:
            self.pose[i]=r.pose.bones[nodes[i]['name']]
            assert self.pose[i].bone.use_deform
            self.bind[i]=transform(nodes[i])
            self.offset[i]=self.pose[i].bone.matrix_local.inverted()
        self.nodes=nodes
        self.data={i:[]for i in joints}
        self.rot={i:[]for i in joints}
        self.scales={i:[]for i in joints}
        self.ids=joints
        self.global_bind={}
        for i in joints:
            local=self.bind[i]
            if i in self.parent:local=self.global_bind[self.parent[i]]@local
            self.global_bind[i]=local
            self.offset[i]=self.offset[i]@IC@local
        self.ref={}
    def sample(self):
        world={}
        for i in self.ids:
            global_mat=C@self.pose[i].matrix@self.offset[i]
            world[i]=global_mat
            parent=self.parent.get(i)
            m=world[parent].inverted()@global_mat if parent is not None else global_mat
            t,q,s=m.decompose()
            assert max(abs(x-1)for x in s)<.002,(i,s)
            self.scales[i].append(tuple(s))
            if i in self.ref and q.dot(self.ref[i])<0:q.negate()
            self.ref[i]=q
            self.rot[i].append((q.x,q.y,q.z,q.w))
            self.data[i].append(tuple(t))
    def add(self,values,kind):
        array=np.asarray(values,dtype='<f4')
        assert np.isfinite(array).all()
        dims={'SCALAR':1,'VEC3':3,'VEC4':4}[kind]
        d=self.d
        start=len(self.buf);assert start%4==0
        self.buf.extend(array.tobytes())
        view=len(d['bufferViews'])
        d['bufferViews'].append(dict(buffer=0,byteOffset=start,byteLength=len(self.buf)-start))
        result=len(d['accessors'])
        acc=dict(bufferView=view,componentType=5126,count=len(values),type=kind)
        if dims==1:acc.update(min=[float(np.min(array))],max=[float(np.max(array))])
        d['accessors'].append(acc)
        return result
    def finish(self,walk=False):
        sam=[];channels=[]
        count=(LENGTH+1 if walk else 97)
        time=self.add([i/24.0 for i in range(count)],'SCALAR')
        for i in self.ids:
            node=self.nodes[i]
            for path,typ,values,default in [
              ('translation','VEC3',self.data[i],[0.,0.,0.]),
              ('scale','VEC3',self.scales[i],[1.,1.,1.]),
              ('rotation','VEC4',self.rot[i],[0.,0.,0.,1.])]:
                a=np.asarray(values)
                assert len(a)==count
                if path=='rotation':
                    a/=np.linalg.norm(a,axis=1).reshape(-1,1)
                    ref=np.asarray(node.get(path,default))
                    if np.dot(a[0],ref)<0:a=-a
                    assert np.all(np.sum(a[1:]*a[:-1],axis=1)>0)
                ref=np.array(node.get(path,default))
                if float(np.max(np.abs(a-ref)))<.00000145:continue
                assert float(np.max(np.abs(a[-1]-a[0])))<.00002,(self.n,self.nodes[i]['name'],path,a[0],a[-1])
                a[-1]=a[0]
                out=self.add(a,typ)
                ck=len(sam)
                sam.append(dict(input=time,output=out,interpolation='LINEAR'))
                channels.append(dict(sampler=ck,target=dict(node=i,path=path)))
        assert channels
        card=cards[self.n]
        anim=dict(name='%03d - '%self.n+card.title,channels=channels,samplers=sam,extras={'fps':24,'moment':card.note})
        if walk:
            anim['name']='%03d - Walk'%self.n
            anim['extras']={'fps':24,'strideMeters':round(travel(entries[self.n-1]),7),'direction':'Local +Z in glTF. Add forward travel in your own scene.'}
        self.d.setdefault('animations',[]).append(anim)
        if not walk:
            self.rot={i:[]for i in self.ids}
            self.data={i:[]for i in self.ids}
            self.scales={i:[]for i in self.ids}
            self.ref={}
            return
        root=self.nodes[self.d['scenes'][0]['nodes'][0]]
        # Native switch settings have no meaning in a baked, joint-only file.
        for key in list(root.get('extras',{})):
            if ' IK.' in key:del root['extras'][key]
        save_glb(self.out,self.d,self.buf)
        return dict(static_sha256=sha(self.src),sha256=sha(self.out),bytes=self.out.stat().st_size,
            clips=[dict(name=a['name'],channels=len(a['channels']),nodes=len({t['target']['node']for t in a['channels']}),count=n,seconds=(n-1)/24) for a,n in zip(self.d['animations'],[97,33])])
def bake(n):
    roots=read_clip(n)
    pick=os.getenv('PICK','').split()
    banks=[Bank(r)for r in roots if not pick or str(r['tw_number']) in pick]
    for i in range(1,98):
        ctx.scene.frame_set(i)
        for job in banks:job.sample()
    results={}
    for k in banks:k.finish(False)
    load_walks([k.r for k in banks])
    for f in range(1,LENGTH+2):
        ctx.scene.frame_set(f)
        for k in banks:k.sample()
    for k in banks:
        item=k.finish(True)
        print('BAKED',k.n,len(item['clips']),item['bytes'],flush=True)
        results[k.r.name]=item
    target=WORK/'try' if os.getenv('TRIAL') else CHECK/'Bakes'
    path=KIT/'Motions'/(team(n)+'.blend')
    target.mkdir(exist_ok=True,parents=True)
    (target/(team(n)+'.json')).write_text(json.dumps(dict(source=path.name,sha256=sha(path),walks=sha(WALKS),characters=results),indent=1))
if __name__=='__main__':
    for n in list(map(int,sys.argv[sys.argv.index('--')+1:]))or range(1,11):bake(n)

