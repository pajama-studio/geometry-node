"""Mesh-level checks for the FK and IK controls, including both palms and the soles."""
from pathlib import Path
import os,sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from exchange import *
from controls import *
from inspect_model import inspect
def with_vector(root,key,v):
    tip=root.pose.bones[key]
    tip.location=tip.bone.matrix_local.to_3x3().inverted()@Vector(v)
def measure_motion(root,p,full=True):
    clear_pose(root)
    turn_keys=['Arm IK.L','Arm IK.R','Leg IK.L','Leg IK.R']
    for prop in turn_keys:set_switch(root,prop,0)
    changes()
    labels=['Shoes','Trousers','Coat','Sleeves','Left hand','Right hand','Face','Neck','Hair and hat']
    if full:labels+=['Equipment']
    start=snapshot(root)
    s=root.matrix_world.to_3x3()
    lengths=lambda x:np.linalg.norm(x,axis=1)
    mm=lambda x:round(float(np.max(lengths(x)))*1000,7)
    checks={}
    checks.update(probe(root,p))
    before=snapshot(root)
    checks['reset_error']=max(mm(start[k]-before[k]) for k in labels)
    activate(root)
    switched=snapshot(root)
    checks['bind_surface_mm']=max(mm(switched[k]-before[k]) for k in labels)
    with_vector(root,'Hips',(0,.018,-.069))
    changes()
    squat=snapshot(root)
    a=start['Shoes'];b=squat['Shoes']
    footbase=a[:,2]<np.min(a[:,2])+.033
    checks['outsole_mm']=mm((a-b)[footbase])
    checks['belt_drop_mm']=round((np.max(start['Trousers'][:,2])-np.max(squat['Trousers'][:,2]))*1000,5)
    checks['squat_lowest_mm']=round(np.min(b[:,2])*1000,5)
    s0=inspect(root,True)
    checks['squat_folds']=s0['folds'];checks['squat_gaps']=s0['loose'];checks['squat_at']=s0['first_fold']
    checks['squat_contacts']=[k for k in s0['contact_pairs'] if any(z in k for z in ['hand','Equipment']) and 'Sleeves' not in k]
    clear_pose(root);changes()
    lever='Carry' if p.fit=='B' else 'Hand.IK'+side(p.hand)
    d=Vector((.009,.027,.035)) if p.fit!='D' else Vector((.002,.016,.034))
    with_vector(root,lever,d)
    changes()
    lifted=snapshot(root)
    move=np.array(s@d)
    if full:checks['gear_mesh_mm']=mm(lifted['Equipment']-start['Equipment']-move)
    hands=['Left hand','Right hand'] if p.fit=='B' else ['Left hand' if p.hand==1 else 'Right hand']
    def fingermask(name):
        o=next(c for c in root.children if c['tw_layer']==name)
        mask=np.zeros(len(o.data.vertices),bool)
        for face in o.data.polygons:
            if face.material_index==1:mask[list(face.vertices)]=True
        assert mask.sum()>85
        return mask
    checks['nails_mesh_mm']=max(mm((lifted[k]-start[k])[fingermask(k)]-move) for k in hands)
    sh=inspect(root,True)
    checks['hand_folds']=sh['folds'];checks['hand_gaps']=sh['loose']
    checks['lift_contacts']=[k for k in sh['contact_pairs'] if ('hand' in k or 'Equipment' in k) and 'Sleeves' not in k]
    clear_pose(root)
    activate(root,value=0)
    turn(root,'Hand.L',(0,1,0),31);turn(root,'Hand.R',(0,1,0),-31);changes()
    tr=inspect(root,True)
    checks['twist_folds']=tr['folds']
    checks['twist_gaps']=[g for g in tr['loose'] if p.fit!='B']
    clear_pose(root);changes()
    return checks
if __name__=='__main__':
    ids=sys.argv[sys.argv.index('--')+1:] or list(range(1,101))
    out={}
    name=os.getenv('RUN','test')
    full=not os.getenv('BARE')
    for k in ids:
        p=entries[int(k)-1];clean()
        root=person(p,col(p.code),rigged=True,gear=full)
        row=out[p.code]=measure_motion(root,p,full)
        failures=[key for key,c in row.items() if (key.endswith('_folds') or key.endswith('_gaps')) and c]
        print('MOTION',p.code,row['outsole_mm'],row['bind_surface_mm'],row['nails_mesh_mm'],row.get('gear_mesh_mm'),failures,flush=True)
        if p.id%10==9:(WORK/'logs'/f'{name}.json').write_text(json.dumps(out,indent=1))
    (WORK/'logs'/f'{name}.json').write_text(json.dumps(out,indent=1))
