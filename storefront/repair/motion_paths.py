"""Independently evaluate the authored work clips in the delivered GLBs.
Test whether two characters carry the same sampled joint trajectories under different names."""
from pathlib import Path
import sys,os,json,struct,hashlib,zipfile
import numpy as np
base=Path(os.environ['TX'])
review=Path(os.environ['TV'])/'Review'
archive=base/'Town-at-Work-v1.0.0.zip'
def fmt(data):return hashlib.sha256(data).hexdigest()
def planes(t,r,s):
    size=len(t)
    rot=np.empty((size,4,4),float)
    x,y,z,w=(r/np.linalg.norm(r,axis=1)[:,None]).T
    rot[:,0,0]=1-2*(y*y+z*z);rot[:,0,1]=2*(x*y-z*w);rot[:,0,2]=2*(x*z+y*w)
    rot[:,1,0]=2*(x*y+z*w);rot[:,1,1]=1-2*(x*x+z*z);rot[:,1,2]=2*(y*z-x*w)
    rot[:,2,0]=2*(x*z-y*w);rot[:,2,1]=2*(y*z+x*w);rot[:,2,2]=1-2*(x*x+y*y)
    rot[:,:3,:3]*=s[:,None,:]
    rot[:,:3,3]=t;rot[:,3,:]=[0.,0.,0.,1.]
    return rot
def load(b,slug):
    a=struct.unpack_from('<I',b,12)[0]
    info=json.loads(b[20:a+20])
    blob=memoryview(b)[28+a:]
    def get(i):
        obj=info['accessors'][i]
        v=info['bufferViews'][obj['bufferView']]
        assert obj['componentType']==5126 and 'byteStride'not in v
        start=v.get('byteOffset',0)+obj.get('byteOffset',0)
        count=obj['count']
        width={'VEC3':3,'VEC4':4,'SCALAR':1}[obj['type']]
        return np.frombuffer(blob,'<f4',width*count,offset=start).reshape(count,width).astype(float)
    action=next(a for a in info['animations']if a['name'].endswith(' - '+slug))
    m=97
    defaults={'rotation':[0,0,0,1],'translation':[0,0,0],'scale':[1,1,1]}
    nodes=info['nodes']
    parents={k:i for i,v in enumerate(nodes)for k in v.get('children',[])}
    xforms={(i,p):np.tile(np.array(v.get(p,d),float),(m,1)) for i,v in enumerate(nodes) for p,d in defaults.items()}
    for channel in action['channels']:
        aim=channel['target'];sm=action['samplers'][channel['sampler']]
        assert sm.get('interpolation','LINEAR')=='LINEAR'
        assert np.max(np.abs(get(sm['input']).reshape(m)-np.arange(m)/24))<1e-5
        xforms[aim['node'],aim['path']]=get(sm['output'])
    global_matrices={}
    def world(i):
        if i not in global_matrices:
            rel=planes(xforms[i,'translation'],xforms[i,'rotation'],xforms[i,'scale'])
            global_matrices[i]=(world(parents[i])@rel if i in parents else rel)
        return global_matrices[i]
    return {nodes[i]['name']:world(i)for i in info['skins'][0]['joints']}
def diff(t):return t-t[0]
def point(t):return t[:,:3,3]
def direction(t):
    m=t[:,:3,:3]
    return m/np.linalg.norm(m,axis=1)[:,None,:]
def angle(x):
    rot=direction(x)
    return np.rad2deg(np.arccos(((np.trace(rot@rot[0].T,axis1=1,axis2=2)-1)*.5).clip(-1.,1.)))
def shift(p):return np.linalg.norm(diff(p),axis=-1)
def signature(rig):
    # Compare relative movements independently of starting locations or exact height.
    h=point(rig['Head'])[0,1]
    assert 1<h<2.2,h
    points=np.stack([point(rig[k])for k in ['Hips','Chest','Head','Hand.L','Hand.R','Foot.L','Foot.R','Toe.L','Toe.R','Index.03.L','Index.03.R']],axis=1)
    turns=np.concatenate([direction(rig[k])*.131 for k in ['Head','Hand.L','Hand.R']],axis=1)
    result=np.concatenate([diff(points),diff(turns)],axis=1)*(1.5/h)
    assert np.all(np.isfinite(result)) and np.max(abs(result[-1]))<.0001
    return result[:-1]
def features(rig):
    d={}
    for name in ['Hips','Hand.L','Hand.R','Foot.L','Foot.R','Equipment','Head']:
        tr=point(rig[name])
        distance=shift(tr)
        d[name]={'max_shift_mm':round(1000*float(distance.max()),2),'max_lift_mm':round(1000*float(diff(tr)[:,1].max()),2),
                 'max_turn_degrees':round(float(angle(rig[name]).max()),2),'peak_frame':int(distance.argmax())+1}
    return d
def main():
    tokens=[];entries=[]
    with zipfile.ZipFile(archive)as z:
        roles=json.loads(z.read('Town-at-Work/Catalogue.json'))['roles']
        for p in roles:
            payload=z.read('Town-at-Work/'+p['model'])
            assert fmt(payload)==p['sha256']
            rig=load(payload,p['moment'])
            a=signature(rig)
            tokens.append(a.reshape(-1))
            entries.append(dict(code=p['code'],number=p['number'],title=p['moment'],file_sha256=p['sha256'],positions_rounded_to_1mm=fmt(np.round(a*1000).astype('<i4').tobytes()),movement=features(rig)))
    x=np.stack(tokens)
    # RMS norm of three-coordinate vectors across all frames and channels.
    g=(x@x.T)/(x.shape[1]/3)
    norms=np.diag(g)
    dist=np.sqrt((norms[:,None]+norms[None,:]-2*g).clip(0))*1000
    np.fill_diagonal(dist,np.inf)
    pairs=np.triu_indices(len(entries),1)
    i,j=np.unravel_index(dist.argmin(),dist.shape)
    for k,p in enumerate(entries):
        near=int(dist[k].argmin())
        p['nearest']=entries[near]['code']
        p['difference_mm']=round(float(dist[k,near]),4)
    unique=len(set(p['positions_rounded_to_1mm']for p in entries))
    assert unique==len(entries)==100 and len(set(p['title']for p in entries))==100
    summary=dict(count=len(entries),unique_fingerprints=unique,pairs=len(pairs[0]),minimum_scaled_rms_mm=round(float(dist[i,j]),4),median_scaled_rms_mm=round(float(np.median(dist[pairs])),4),closest=[entries[k]['code']for k in [i,j]],
          ankle_rises_over_40mm=sum(1 for p in entries if max(p['movement'][k]['max_lift_mm']for k in ['Foot.L','Foot.R'])>40),
          head_rotates_over_25deg=sum(1 for p in entries if p['movement']['Head']['max_turn_degrees']>25))
    print(summary)
    (review/'Gesture-check.json').write_text(json.dumps({'summary':summary,'scope':'Work actions only, sampled at 24 fps including all 96 distinct time steps. Encoded GLB joint motion from the ZIP. Subtract first-frame coordinates, scale to a common head-joint height of 1.5 m, and compare eleven locations and three local orientations in world space. Orientation vectors use a 131 mm lever. A millimetre-rounded fingerprint distinguishes different paths. The RMS is descriptive. It does not grade artistry, prove unique stories, or claim motion capture.','roles':entries},indent=1))
if __name__=='__main__':main()
