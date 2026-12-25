"""Unmix toe pads and provide ring coordinates for the offline editor. No lookup server."""
from filing import *
from mathutils.kdtree import KDTree
def tail_order(p):
    t=np.array(cat_tail(p).v).reshape(-1,16,3)*.01
    t=t[:,:,[0,2,1]];t[:,:,2]*=-1
    kt=KDTree(t.size//3)
    for j,x in enumerate(t.reshape(-1,3)):kt.insert(x,j)
    kt.balance()
    path=K/'GLB'/(p.label+'.glb');d=glb_header(path);data=path.read_bytes()
    start=28+struct.unpack_from('<I',data,12)[0]
    a=d['accessors'][next(m for m in d['meshes'] if m['name']=='Tail')['primitives'][0]['attributes']['POSITION']]
    v=d['bufferViews'][a['bufferView']]
    pts=np.frombuffer(data,dtype='<f4',count=3*a['count'],offset=start+v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,3)
    n=[];d=[]
    for x in pts:
     _,j,s=kt.find(x);n.append(j//16);d.append(s)
    assert max(d)<.00002 and max(n)==45
    return n,t.mean(1).round(7).tolist()
def singlemap(p):
    path=W/'edit'/p.code;path.mkdir(exist_ok=True,parents=True)
    files=W/'cache'
    whole=np.frombuffer(zlib.decompress((files/(p.label+'.bin')).read_bytes()),dtype=np.uint8).reshape(1024,1024,4)[::-1].copy().reshape(-1,4)
    pack=np.zeros(len(whole),np.uint8)
    tab=layout();tx=texels(cat_body(p),tab);idx=tab['Torsopx'];sel=tx.v[:,2]<2.01*p.h
    zone=SimpleNamespace(name='Torso',v=tx.v[sel])
    flags=paint(p,zone,mask=True)
    p.isolatePads=True
    pure=paint(p,zone,mask=True)
    whole[idx[sel]]=np.uint8((pure*214+.5).clip(0,255))
    pack[idx[sel]]=np.uint8(((flags[:,3]-pure[:,3])*214+.5).clip(0,255))
    for ar in [whole,pack]:ar[tab['to']]=ar[tab['from']]
    layers=np.column_stack((whole,pack)).reshape(1024,1024,5)[::-1].tobytes()
    (path/'channels.z').write_bytes(zlib.compress(layers,7))
    seq,centroids=tail_order(p)
    data=dict(side=p.turn,earH=round(float(ear_base(p,1).z)*.01,7),eyeH=p.eye_level*.01,
              tailMap=seq,centres=centroids,family=p.f,chips=json.loads((files/(p.label+'.json')).read_text()),
              cup=json.loads((W/'cup'/(p.code+'.json')).read_text()))
    put(path/'details.json',data)
    print('Map',p.label,(path/'channels.z').stat().st_size,flush=True)
if __name__=='__main__':
 for n in sys.argv[sys.argv.index('--')+1:]:singlemap(profile(int(n)))

