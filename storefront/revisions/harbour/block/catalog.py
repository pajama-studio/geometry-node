import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from compose import *

def kit():
    out=[]
    for j,i in enumerate([1,5,2,7,3,4,0,6]):
        offset=(-11.4+7.62*(j%4),5.7-11.4*(j//4))
        a=radians(23 if i==0 else 12)
        out.append(('Buildings',HOUSES[i],(offset[0]-3*(cos(a)-sin(a)),offset[1]-3*(sin(a)+cos(a)),0),math.degrees(a)))
    for key,x in zip(SURFACES,(-14.4,-9.36,-1.012,4.877,10.74)):
        out.append(('Surface tiles',key,(x,-17,0),0))
    for key,x in zip(STREET+[JULES,NELL],(-14,-10.83,-8.795,-4.15,.14,2.42,4.027,5.937,10.415,12.92,14.573)):
        out.append(('Loose pieces',key,(x,-21.0,0),0))
    assert set(x[1] for x in out)==set(ALL)
    return out

def build():
    for i,name in enumerate(HOUSES):
        ob=load_scene([('Building',name,(0,0,0),0)])[0]
        bounds=[child.matrix_world @ Vector(p) for child in ob.children for p in child.bound_box]
        height=max(v.z for v in bounds)
        delta=(-13,-16,8.3) if i==0 else (-9,-19,7.42)
        span=max(11.721,height*1.46+3.406)
        g=world((2.852,2.877,height*.46),delta,span,name)
        glow(ob)
        bpy.ops.wm.save_as_mainfile(filepath=str(D/(name+'.blend')),compress=True)
        print('HOUSE',name,round(height,3),flush=True)
    roots=load_scene(kit())
    g=world((0,-5.231,2.93),(0,-23,24),43.51,'Module library',floor_z=-.35)
    for ob in roots:
        if ob['part_code'] in HOUSES:glow(ob)
    bpy.ops.wm.save_as_mainfile(filepath=str(D/'Modules.blend'),compress=True)
    (D/'Modules.json').write_text(json.dumps(kit(),indent=1))
if __name__=='__main__':build()

