"""Independent support and dependency checks on the reopened scenes. Units are millimetres."""
from stories import *
from spotcheck import Geo
from collections import Counter
def audit(key):
    s=loadshoot(key)
    s.frame_set(1)
    assert s.camera.name==key and s.render.fps==24 and not bpy.data.libraries
    images=[o for o in bpy.data.images if o.source=='FILE' and o.users and o.type=='IMAGE']
    missing=[im.name for im in images if not im.packed_file]
    assert not missing,(key,missing)
    cats={o['Cast'].split('-',1)[1]:Geo(o) for o in s.objects if o.type=='MESH' and o.get('Cast') and o.get('Part',o.name.split('.')[0])=='Torso'}
    assert len(cats)==len([o for o in s.objects if o.type=='ARMATURE']),(key,list(cats))
    floors={'Pip':'Bread-counter','Soot':'Bread-counter','Otis':'Bread-counter','Miso':'Bread-counter',
        'Freckle':'Reading-mat','Bramble':'Wrapping table','Maple':'Shipping-box','Ink':'Blotter',
        'Waffle':'Open-book','Sugar':'Quilted shirt | Sugar','Sprout':'Quilted shirt | Sprout'}
    supports={n:Geo(s.objects[n]) for n in set(floors[name]for name in cats)}
    test={}
    for name,geo in cats.items():
        rows=[];floor=supports[floors[name]]
        for frame in range(1,s.frame_end+1):
            s.frame_set(frame)
            geo.refresh()
            if floor.o.data.shape_keys:floor.refresh()
            mm=geo.xyz[:,2]*1000
            idx=np.where(mm<mm.min()+.19)[0]
            res=[]
            for j in idx:
                x,y,z=geo.xyz[j]
                hit=floor.bvh().ray_cast((x,y,z+.0015),(0,0,-1),.009)
                if hit[0] is not None:res.append((z-hit[0].z)*1000)
            assert res,(name,frame)
            rows.append([frame,len(idx),len(res),round(float(min(res)),5),round(float(max(res)),5)])
        lo=min(r[3]for r in rows);hi=max(r[3]for r in rows)
        print('SOLES',name,floor.o.name,lo,hi,len(rows),flush=True)
        test[name]=dict(floor=floor.o.name,lowest=lo,highestMinimum=hi,contacts=rows)
    freestanding=all(-.12<=q['lowest'] and q['highestMinimum']<=.40 for q in test.values())
    assert not (.0<=min(r['lowest']for r in test.values())+3.0<=.4)
    return dict(scene=key,frames=s.frame_end,packedImages=len(images),missing=missing,linkedLibraries=len(bpy.data.libraries),valid=freestanding,motion=test,cameras=len([c for c in s.objects if c.type=='CAMERA']))
if __name__=='__main__':
    ans=[audit(key)for key in TAKES]
    put(ST/'qa'/'Footing.json',ans)
    assert all(r['valid']for r in ans)

