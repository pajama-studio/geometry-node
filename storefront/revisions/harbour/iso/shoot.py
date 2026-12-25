"""Orthographic cutouts for the licensed product. One cell = 3 m = 256 x 128 px."""
from pathlib import Path
from math import sqrt, pi, ceil, radians
import sys,os,json,time
root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/'ops'),str(root/'block')]
from market_views import bpy,ctx,eye,gpu,light,Vector
from district import Matrix,ALL,HOUSES,SURFACES,ROAD,JUNCTION
import numpy as np
SOURCE=Path(os.environ['BLOCK'])/'Quayside-Block'
OUT=Path(os.environ['LAUNCH'])/'Lab'/'Iso'
OUT.mkdir(exist_ok=True,parents=True)
masters=root/'build/experiments/iso'
masters.mkdir(exist_ok=True,parents=True)
tile=256
unit=tile/(3*sqrt(2))
rise=unit*sqrt(.75)
def part_dim(name):
    if name=='Ferry-Stop':return (3,3)
    if name in HOUSES:return (6,6)
    if name in SURFACES:return (6 if name==JUNCTION else 3,6 if name in [ROAD,JUNCTION] else 3)
    return (0,0)
def frame(obj,center):
    # Capture all orientations at the same scale, on a shared whole-pixel registration point.
    bounds=[]
    for child in obj.children:
        if child.type!='MESH':continue
        v=child.data.vertices
        pts=np.empty(len(v)*3,dtype='f')
        v.foreach_get('co',pts)
        loc=np.asarray(child.matrix_basis)
        bounds.append(pts.reshape(-1,3)@loc[:3,:3].T + loc[:3,3]-np.array(center))
    pts=np.vstack(bounds)
    xy=np.abs(pts[:,:2]).sum(axis=1)*tile/12
    halfw=8*ceil((2*xy.max()+10)/8)
    high=8*ceil(((xy+pts[:,2]*rise).max()+10)/8)
    low=8*ceil(((xy-pts[:,2]*rise).max()+10)/8)
    return int(halfw*2),int(high+low),int(high)
def environment(name):
    bpy.ops.wm.open_mainfile(filepath=str(SOURCE/'Scenes'/'Modules.blend'),load_ui=False,use_scripts=False)
    s=ctx.scene
    gpu(s)
    s.render.use_persistent_data=True
    s.render.image_settings.file_format='PNG'
    s.render.image_settings.color_mode='RGBA'
    s.render.image_settings.color_depth='8'
    s.render.film_transparent=True
    s.render.resolution_percentage=100
    s.cycles.samples=int(os.getenv('N','24'))
    s.cycles.transparent_max_bounces=12
    s.objects['Infinite paper'].hide_render=True
    if name=='dusk':light(s,'dusk')
    for ob in s.objects:
        if ob.parent and ob.parent.get('part_code'):ob.hide_render=True
        if ob.type=='LIGHT' and not ob.parent and ob.data.type=='AREA':
            ob.location-=Vector((0,-5.231,2.93))
    return s
def shoot(code,s,ob,name):
    w,d=part_dim(code)
    c=(w/2,d/2,0)
    width,height,pivot=frame(ob,c)
    s.render.resolution_x=width
    s.render.resolution_y=height
    eye(s.camera,(0,0,(pivot-height/2)/rise),(-22,-22,22*sqrt(2/3)),max(width,height)/unit)
    result=[]
    for rot in range(4):
        mat=Matrix.Rotation(pi*rot/2,4,'Z')
        ob.matrix_world=mat @ Matrix.Translation(-Vector(c))
        ctx.view_layer.update()
        for cut in ([False,True] if code in HOUSES or code=='Ferry-Stop' else [False]):
            for child in ob.children:
                child.hide_render=cut and (child.get('layer') in ('Roof','Lantern glass') or child.type=='LIGHT')
            v='open' if cut else 'full'
            path=masters/name/code/(str(rot)+'-'+v+'.png')
            path.parent.mkdir(exist_ok=True,parents=True)
            if os.environ.get('REBUILD') or not path.exists():
                s.render.filepath=str(path)
                bpy.ops.render.render(write_still=True)
            result.append(dict(piece=code,style=name,turn=rot,view=v,filename=path.relative_to(masters).as_posix(),
                        width=width,height=height,pivot=[width//2,pivot],footprint_cells=[round((d if rot%2 else w)/3),round((w if rot%2 else d)/3)]))
    for child in ob.children:child.hide_render=True
    return result
def main():
    start=time.monotonic()
    for look in os.environ.get('LIGHT','day dusk').split():
        scene=environment(look)
        objects={o['part_code']:o for o in scene.objects if o.get('part_code')}
        records=[]
        subset=os.environ.get('PARTS','').split()
        for index,code in enumerate(ALL):
            if subset and str(index) not in subset:continue
            records+=shoot(code,scene,objects[code],look)
            print('READY',look,index,code,len(records),round(time.monotonic()-start,1),flush=True)
        if not subset:assert len(records)==128
        (masters/(look+('-partial' if subset else '')+'.json')).write_text(json.dumps(records,indent=2))
if __name__=='__main__':main()
