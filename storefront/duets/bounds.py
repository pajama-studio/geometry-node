"""Measure all 100 work takes in the six available stage directions. No prebuilt assets are bundled."""
from pathlib import Path
import sys,os,hashlib,json,time,zipfile,math
import bpy,numpy as np
sys.path.insert(0,str(Path(os.environ['D'])/'town-at-work'))
from exchange import snapshot
from math import sin,cos,radians
casts=Path(os.environ['TW'])/'Readback/Town-at-Work'
sealed=Path(os.environ['TX'])/'Town-at-Work-v1.0.0.zip'
qa=Path(os.environ['QA'])
expected='833d1208014f09ff0d9a90b5387c2f75d954739c52fb2393b52e1ffaf5e38e91'
def sha(b):return hashlib.sha256(b).hexdigest()
def orig(name):
    val=(casts/name).read_bytes()
    with zipfile.ZipFile(sealed)as z:assert z.read('Town-at-Work/'+name)==val
    return sha(val)
def scan():
    assert sha(sealed.read_bytes())==expected
    assert orig('Catalogue.json')
    roster=json.loads((casts/'Catalogue.json').read_text())['roles']
    ang=[0,24,48]
    turns=[(a*s,cos(radians(a*s)),sin(radians(a*s)))for s in [1,-1]for a in ang]
    measures=[]
    samples=0
    for i in range(0,100,10):
        roles=roster[i:i+10];file=roles[0]['motion_file'];src=orig(file)
        bpy.ops.wm.open_mainfile(filepath=str(casts/file),load_ui=False,use_scripts=False)
        scene=bpy.context.scene
        objects=sorted([r for r in scene.objects if r.type=='ARMATURE'],key=lambda r:r.name)
        assert [r.name for r in objects]==[p['code']for p in roles]
        for obj in objects:obj.location=(0,0,0);obj.rotation_euler.z=0
        low=np.full((10,6),float('inf'));high=-low
        width=np.zeros(10);z=np.zeros(10);base=np.zeros(10)
        offsets=np.asarray([[c,-s]for a,c,s in turns],dtype=np.float32).T
        for frame in range(1,97):
            scene.frame_set(frame)
            for j,r in enumerate(objects):
                points=np.concatenate(list(snapshot(r).values()))
                assert np.isfinite(points).all()
                samples+=len(points)
                for a,(_,u,v)in enumerate(turns):
                    x=points[:,0]*u-points[:,1]*v
                    low[j,a]=min(low[j,a],float(x.min()))
                    high[j,a]=max(high[j,a],float(x.max()))
                width[j]=max(width[j],float(np.sqrt(np.sum(points[:,:2]**2,axis=1)).max()))
                z[j]=max(z[j],float(points[:,2].max()))
                base[j]=min(base[j],float(points[:,2].min()))
        for j,p in enumerate(roles):
            assert abs(base[j])<.0002
            measures.append(dict(n=p['number'],model=p['model'],sha256=orig(p['model']),motion_sha256=src,
                low=np.floor(low[j]*1000).astype(int).tolist(),high=np.ceil(high[j]*1000).astype(int).tolist(),
                radius=math.ceil(width[j]*1000),height=math.ceil(z[j]*1000)))
        print('Measured',i+10,samples,flush=True)
    records={'source':expected,'directions_deg':[a for a,u,v in turns],'actors':measures,'frames_per_actor':96,'motion_vertex_samples':samples}
    (qa/'Envelope.json').write_text(json.dumps(records,indent=1))
    print('VERIFIED',len(measures),samples,min(r['radius']for r in measures),max(r['radius']for r in measures))
if __name__=='__main__':scan()
