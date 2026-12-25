"""Find readable preview angles for the paired moments and measure real prop-to-face clearance.
Projection is only for staging. It is a separate question from physical contact in the model.
"""
from pathlib import Path
import sys,os,json,math,time
import bpy,numpy as np
from mathutils.bvhtree import BVHTree
sys.path.insert(0,str(Path(__file__).resolve().parent))
from native import *
from math import cos,sin,radians
def axes(yaw,pitch):
    a,b=radians(yaw),radians(pitch)
    return np.asarray(((cos(a),sin(a),0),(-sin(a)*sin(b),cos(a)*sin(b),cos(b)),(sin(a)*cos(b),-cos(a)*cos(b),sin(b))),dtype=np.float64)
def faceinfo(r):
    m=next(o.data for o in r.children if o['tw_layer']=='Face')
    groups={}
    for p in m.polygons:
        k=m.materials[p.material_index].get('tw_key')
        if k in ('CocoaEye','Chocolate','MouthSoft'):
            groups.setdefault(k,set()).update(p.vertices)
    eyes=sorted(groups['CocoaEye'])
    assert len(eyes)%2==0
    l,r=np.split(np.array(eyes,dtype=int),2)
    mouth=np.array(sorted(groups.get('MouthSoft',groups.get('Chocolate'))),dtype=int)
    return (l,r,mouth)
def tree(raw,frames,key):
    me=next(o.data for o in raw.children if o['tw_layer']==key)
    return BVHTree.FromPolygons(frames[key],[tuple(p.vertices) for p in me.loop_triangles],all_triangles=True)
def inspect_frame(r,face,ps):
    eyes=[ps['Face'][i].mean(axis=0)for i in face[:2]]
    mouth=ps['Face'][face[-1]].mean(axis=0)
    centre=(eyes[0]+eyes[1])*.33+mouth*.34
    assert .11<np.linalg.norm(eyes[0]-eyes[1])<.17
    assert .042<np.linalg.norm((eyes[0]+eyes[1])*.5-mouth)<.118,(r.name,mouth,eyes)
    prop=ps['Equipment']
    region=np.vstack([np.asarray(eyes),mouth[None,:],centre[None,:]])
    return (region,prop,ps['Left hand'],ps['Right hand'])
def project(person,view):
    region,prop,a,b=person
    focus=region@view.T
    gaze=min(float(np.linalg.norm((focus[0]-focus[1])[:2]))/.134,1.)
    pc=prop@view.T
    def metric(pc):
        h=pc[pc[:,2]>focus[3,2]-.014]
        if not len(h):return .5
        xy=h[:,:2]-focus[3,:2]
        xy[:,1]*=1.22
        return float(np.sqrt(np.min(np.einsum('ij,ij->i',xy,xy))))
    dist=metric(pc)
    hands=metric(np.concatenate((a,b))@view.T)
    return (dist,hands,gaze)
def survey(n,step=3):
    row=scenes[n-1]
    s=ctx.window.scene=bpy.data.scenes[name(n,row)]
    roles2=[roles[row[k]-1]for k in ('left','right')]
    f1=roles2[0]['frame'];f2=(roles2[1]['frame']+row['delay']-1)%96+1
    still=round(f1*.37+f2*.63)
    rigs=[s.objects[v['code']]for v in roles2]
    data=[faceinfo(r)for r in rigs]
    frames=sorted(set(list(range(1,97,step))+[f1,f2,still]))
    records=[]
    for f in frames:
        s.frame_set(f)
        items=[inspect_frame(r,t,snapshot(r)) for r,t in zip(rigs,data)]
        records.append(items)
    scores=[]
    for yaw in range(-36,37,3):
        view=axes(yaw,9)
        values=np.asarray([[project(person,view)for person in rec]for rec in records])
        m0=values[:,:,0];m1=values[:,:,1];facing=values[:,:,2]
        close=m0.min();soft=m1.min();target=m0[frames.index(still)].min()
        # Keep the cue readable, avoid crossing the face on approach and retain the glance at a partner.
        cost=2.1*max(0,.136-target)+max(0,.12-close)+np.maximum(.121-m0,0).mean()*4.5
        cost+=1.7*max(0,.123-soft)+2*np.maximum(.115-m1,0).mean()
        cost+=.52*np.maximum(0,.68-facing).mean()+.11*np.maximum(0,.54-facing.min())
        cost+=.0018*abs(yaw)
        scores.append(dict(yaw=yaw,score=round(float(cost),5),closest=round(1000*float(close),2),cue=round(1000*float(target),2),
            hand=round(1000*float(soft),2),facing=round(float(facing.min()),3)))
    top=sorted(scores,key=lambda p:p['score'])[0]
    print('ANGLE',n,row['title'],scores[12]['closest'],scores[12]['cue'],'>>',top['yaw'],top['closest'],top['cue'],top['facing'],flush=True)
    return dict(n=n,frames=frames,choice=top,options=scores)
if __name__=='__main__':
    bpy.ops.wm.open_mainfile(filepath=str(dest),use_scripts=False,load_ui=False)
    output=[]
    for n in range(1,17):
        output.append(survey(n,int(os.environ.get('SIGHT_STEP','6'))))
    (qa/'Sightlines.json').write_text(json.dumps(output,indent=1))

